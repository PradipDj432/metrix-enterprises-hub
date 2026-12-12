"""Cut chosen DK pictures: white background -> transparent (flood fill from edges), trim. In: /tmp/dk/img, out: assets/dk-photos/."""
import os, glob, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from dk_photos import DK
SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/dk/img'
OUT = os.path.join(os.path.dirname(__file__), '../../assets/dk-photos'); os.makedirs(OUT, exist_ok=True)
keys = sorted({k for v in DK.values() for _, k in v})
for k in keys:
    f = glob.glob(f'{SRC}/{k}.*')[0]
    im = Image.open(f)
    if im.mode == 'RGBA' and np.array(im)[..., 3].min() < 250:
        a = im
    else:
        rgb = np.array(im.convert('RGB')).astype(int)
        dist = 255 - rgb.min(axis=2)            # 0 = pure white
        bg = dist < 14
        lab, _ = ndi.label(bg)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        mask = np.isin(lab, list(edge))
        mask = ndi.binary_erosion(mask, iterations=1)  # keep a soft rim
        alpha = np.where(mask, 0, 255).astype(np.uint8)
        alpha = np.array(Image.fromarray(alpha).filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(0.8)))
        a = Image.fromarray(np.dstack([rgb.astype(np.uint8), alpha]), 'RGBA')
    a = a.crop((4, 4, a.size[0]-4, a.size[1]-4))
    arr = np.array(a)
    if k == 's03_02': arr[:112, :112, 3] = 0; a = Image.fromarray(arr, 'RGBA')
    lab, n = ndi.label(arr[..., 3] > 20)
    if n > 1:
        sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1)); keep = [i + 1 for i, z in enumerate(sizes) if z > 0.04 * sizes.max()]
        arr[..., 3] = np.where(np.isin(lab, keep), arr[..., 3], 0); a = Image.fromarray(arr, 'RGBA')
    bb = a.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    if bb: a = a.crop(bb)
    a.save(f'{OUT}/{k}.png', optimize=True)
    print(k, a.size)
