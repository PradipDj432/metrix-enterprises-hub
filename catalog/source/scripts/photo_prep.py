"""Turn source product photos into matching catalogue cut-outs.

For each assets/photos/src/<cat>.jpg:
  1. optional crop (CROP, fractions of the image),
  2. background removal (rembg, isnet-general-use),
  3. alpha clean-up: drop faint ghosts and small specks,
  4. one shared grade: levels stretch, gentle saturation, slight cool balance,
  5. soft baked shadow, trimmed to the object,
  6. saved to assets/photos/cut/<cat>.png (max 1800 px) and meta.json
     (which edges the object touches, so the layout can anchor it there).

Usage: python3 photo_prep.py [cat ...]
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from scipy import ndimage
from rembg import remove, new_session

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, '..', '..', 'assets', 'photos')
SRC, OUT = os.path.join(A, 'src'), os.path.join(A, 'cut')

# l, t, r, b as fractions of the source image
CROP = {
    'measuring': (0.0, 0.0, 1.0, 0.62),
}
SHADOW = 0.16  # opacity of the baked shadow (Navy)


def clean_alpha(a):
    a = a.astype(np.float32) / 255
    a[a < 0.18] = 0
    lab, n = ndimage.label(a > 0.5)
    if n:
        sizes = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
        keep = np.isin(lab, [i + 1 for i, s in enumerate(sizes) if s >= 0.03 * sizes.max()])
        keep = ndimage.binary_dilation(keep, iterations=3)
        a = a * keep
    return (np.clip(a, 0, 1) * 255).astype(np.uint8)


def grade(rgb, alpha):
    arr = np.asarray(rgb).astype(np.float32)
    m = alpha > 128
    if m.sum() > 100:
        lum = arr[m].mean(axis=1)
        lo, hi = np.percentile(lum, 1), np.percentile(lum, 99.5)
        if hi - lo > 40:
            arr = np.clip((arr - lo) * (250.0 / (hi - lo)), 0, 255)
    arr[..., 2] = np.clip(arr[..., 2] * 1.02 + 2, 0, 255)   # slight cool balance
    img = Image.fromarray(arr.astype(np.uint8))
    img = ImageEnhance.Color(img).enhance(0.92)
    return ImageEnhance.Contrast(img).enhance(1.04)


def edges_touched(alpha, tol=3):
    h, w = alpha.shape
    e = []
    if alpha[:tol, :].max() > 128: e.append('top')
    if alpha[-tol:, :].max() > 128: e.append('bottom')
    if alpha[:, :tol].max() > 128: e.append('left')
    if alpha[:, -tol:].max() > 128: e.append('right')
    return e


def process(cat, session):
    im = Image.open(os.path.join(SRC, cat + '.jpg')).convert('RGB')
    if cat in CROP:
        l, t, r, b = CROP[cat]
        W, H = im.size
        im = im.crop((int(l * W), int(t * H), int(r * W), int(b * H)))
    im.thumbnail((2000, 2000), Image.LANCZOS)
    cut = remove(im, session=session)
    alpha = clean_alpha(np.asarray(cut)[..., 3])
    edges = edges_touched(alpha)
    rgb = grade(im, alpha)
    ys, xs = np.where(alpha > 8)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    # shadow: blurred alpha, nudged down, only where the object is not
    pad = int(0.04 * max(im.size))
    W, H = im.size
    canvas_a = Image.new('L', (W + 2 * pad, H + 2 * pad), 0)
    canvas_a.paste(Image.fromarray(alpha), (pad, pad + int(pad * 0.35)))
    sh = canvas_a.filter(ImageFilter.GaussianBlur(pad * 0.45))
    sh = (np.asarray(sh).astype(np.float32) * SHADOW).astype(np.uint8)
    out = Image.new('RGBA', canvas_a.size, (10, 45, 107, 0))
    out.putalpha(Image.fromarray(sh))
    obj = rgb.convert('RGBA'); obj.putalpha(Image.fromarray(alpha))
    out.alpha_composite(obj, (pad, pad))
    # trim: object box plus shadow margin, but no margin on touched edges
    l, t, r, b = box
    l = pad + l - (0 if 'left' in edges else pad // 2)
    t = pad + t - (0 if 'top' in edges else pad // 3)
    r = pad + r + (0 if 'right' in edges else pad // 2)
    b = pad + b + (0 if 'bottom' in edges else pad)
    out = out.crop((l, t, r, b))
    out.thumbnail((1800, 1800), Image.LANCZOS)
    out.save(os.path.join(OUT, cat + '.png'), optimize=True)
    return dict(w=out.size[0], h=out.size[1], edges=edges)


def main(cats):
    os.makedirs(OUT, exist_ok=True)
    mp = os.path.join(OUT, 'meta.json')
    meta = json.load(open(mp)) if os.path.exists(mp) else {}
    s = new_session('isnet-general-use')
    fills = json.load(open(os.path.join(A, 'fill.json'))) if os.path.exists(os.path.join(A, 'fill.json')) else []
    for c in cats:
        if c in fills:  # texture-type product: used full-frame, graded, not cut out
            im = Image.open(os.path.join(SRC, c + '.jpg')).convert('RGB'); im.thumbnail((1800, 1800), Image.LANCZOS)
            im = grade(im, np.full(im.size[::-1], 255, np.uint8)); im.save(os.path.join(OUT, c + '.jpg'), quality=88)
            meta[c] = dict(w=im.size[0], h=im.size[1], edges=[], fill=True)
            json.dump(meta, open(mp, 'w'), indent=1, sort_keys=True); print(c, 'fill', flush=True); continue
        try:
            meta[c] = process(c, s)
        except Exception as e:
            print('SKIP', c, e, flush=True); continue
        print(c, meta[c], flush=True)
        json.dump(meta, open(mp, 'w'), indent=1, sort_keys=True)


if __name__ == '__main__':
    cats = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(SRC) if f.endswith('.jpg'))
    main(cats)
