"""Metrix Enterprises visiting card, FINAL (owner chose version 2 on 21 Dec 2026).
Size: 3.5 x 2 in = 89 x 51 mm (standard Indian / Gujarat printer size), 3 mm bleed, 5 mm safe area.
One layout model drives every output, so the PDF and the PPTX always match:
  final/print/  CMYK + bleed, CMYK + crop marks, RGB + bleed
  final/screen/ RGB trimmed PDF (WhatsApp / email)
  final/editable/ PPTX with bleed (open in PowerPoint, Montserrat fonts in brand/04-typography/fonts)
  final/images/ Full HD PNGs (front, back, both sides) + 600 dpi PNGs
usage: python3 visiting-card/source/final_card.py
Helpers (QR, logos, brand logos, hardware line art, CMYK conversion, crop marks) come from build_card.py."""
import os, sys, subprocess, math, shutil, json
sys.argv = [sys.argv[0]]                      # build_card reads argv at import
sys.path.insert(0, os.path.dirname(__file__))
import build_card as bc
from PIL import Image, ImageFilter, ImageDraw

W, H, B = 89, 51, 3
PW, PH = W + 2 * B, H + 2 * B
for k, v in dict(W=W, H=H, B=B, PW=PW, PH=PH).items(): setattr(bc, k, v)
ROOT = bc.ROOT
OUT = os.path.join(ROOT, 'visiting-card', 'final')
TMP = '/tmp/vcard-final'; os.makedirs(TMP, exist_ok=True)
NAVY, BLUE, LIGHT, GREY, LINE, DECO = '#0A2D6B', '#007BFF', '#C9D3E6', '#6B7280', '#3B5687', '#1D4486'

# ---- content: business.md (address 19 Dec, domain .in confirmed by the owner 21 Dec 2026) ----
C = dict(name='Mahesh Jaliya', phone='+91 63524 71043', email='themetrixenterprises@gmail.com',
         web='metrixenterprises.in', gstin='24COGPJ9918E1ZU',
         addr=['Shop No. 202, 2nd Floor,', 'R.B. House, Khatri Pole,', 'Opp. Pada Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat'])
TAG = ['Industrial Hardware Supplies &', 'Engineering Solutions']
WHATSAPP = 'https://wa.me/916352471043'
PHOTOS = bc.PHOTOS

def hq(src):
    """Print-quality copy of a raster logo/photo: 2x Lanczos upscale + gentle unsharp mask (look unchanged,
    edges crisper). Source files in the repo are left as they are."""
    dst = f'{TMP}/hq_{os.path.basename(src)}'
    if not os.path.exists(dst):
        im = Image.open(src); mode = im.mode
        im = im.convert('RGBA'); a = im.getchannel('A')
        big = im.convert('RGB').resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.6, percent=70, threshold=2))
        big.putalpha(a.resize(big.size, Image.LANCZOS)); big.save(dst)
    return dst

# ---------------- layout model ----------------
# every element: dict(t=kind, ...) in mm on the page WITH bleed (origin = bleed corner)
def R(x, y, w, h, fill, r=0, name='Shape'): return dict(t='rect', x=x, y=y, w=w, h=h, fill=fill, r=r, name=name)
def P(pts, fill, name='Shape'): return dict(t='poly', pts=pts, fill=fill, name=name)
def I(src, x, y, w, h, name='Picture', svg=None): return dict(t='img', src=src, svg=svg, x=x, y=y, w=w, h=h, name=name)
def T(x, y, w, h, text, size, weight=500, color='#fff', align='l', anchor='m', track=0, lh=None, name='Text'):
    return dict(t='text', x=x, y=y, w=w, h=h, text=text if isinstance(text, list) else [text], size=size, weight=weight,
                color=color, align=align, anchor=anchor, track=track, lh=lh, name=name)

def svg_png(svg, wmm, hmm, name, dpi=1200):
    """Rasterise an SVG (logo, QR, line art) to a transparent PNG for the PPTX."""
    p = f'{TMP}/{name}.png'
    pxw, pxh = round(wmm / 25.4 * dpi), round(hmm / 25.4 * dpi)
    html = f'{TMP}/{name}.html'
    open(html, 'w').write(f'<html><body style="margin:0;background:transparent"><img src="{bc.data_uri(svg)}" style="width:{pxw}px;height:{pxh}px;display:block"></body></html>')
    subprocess.run(['node', f'{TMP}/shot.js', html, p, str(pxw), str(pxh)], check=True, cwd='/tmp')
    return p

SHOT = r'''const {chromium} = require('playwright');
(async () => { const [, , html, png, w, h] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({viewport: {width: +w, height: +h}});
  await p.goto('file://' + html); await p.screenshot({path: png, omitBackground: true}); await b.close(); })();'''

def front():
    o = B; E = []
    pt = o + 23.4                                     # Navy panel top (trim mm 23.4)
    E.append(P([(PW - 29, 0), (PW, 0), (PW, o + 19.5)], NAVY, 'Corner Navy'))
    E.append(P([(PW - 11.5, 0), (PW, 0), (PW, o + 6.5)], BLUE, 'Corner Blue'))
    E.append(R(0, pt, PW, PH - pt, NAVY, name='Contact panel'))
    E.append(R(0, pt, PW, .6, BLUE, name='Panel rule'))
    gear = bc.hardware([('gear', o + 86, o + 49, 7, 0)], DECO, .3)
    E.append(I(None, o + 76, o + 39, 16, 16, 'Gear line art', svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{o+76} {o+39} 16 16"><g>{gear}</g></svg>'))
    two, ta = bc.trimmed_svg(f'{ROOT}/brand/01-logos/horizontal-two-line/svg/metrix-horizontal-two-line-primary.svg')
    lw = 30; lh = lw / ta
    E.append(I(None, o + 5, o + 5, lw, lh, 'Logo (two-line, master file)', svg=two))
    ty = o + 5 + lh + 2.4
    E.append(T(o + 5, ty, 50, 6.0, TAG, 6.3, 700, NAVY, anchor='t', lh=3.0, name='Tagline'))
    qi = 12; qx = o + 84 - qi; qy = o + 5
    wa, _ = bc.qr_svg(WHATSAPP)
    E.append(R(qx - .7, qy - .7, qi + 1.4, qi + 1.4, '#FFFFFF', r=.6, name='QR tile'))
    E.append(I(None, qx, qy, qi, qi, 'WhatsApp QR', svg=wa))
    E.append(T(qx - .7, qy + qi + 1.0, qi + 1.4, 1.8, 'WHATSAPP', 3.8, 700, NAVY, align='c', track=.08, name='QR label'))
    # contacts: two columns on one row grid
    Pt = 4.15; y1 = pt + 5.2; ic = 2.8; rh = 3.6
    def row(x, y, k, text, size=5.8, weight=500, h=rh, color='#fff', name='Contact'):
        if k: E.append(I(bc.cic(k).replace('file://', ''), x, y + (h - ic) / 2, ic, ic, f'Icon {k}'))
        E.append(T(x + 4.6, y, 40, h, text, size, weight, color, name=name))
    row(o + 5, y1, 'user', C['name'], 6.4, 700, name='Name')
    for i, (k, t) in enumerate((('phone', C['phone']), ('mail', C['email']), ('web', C['web']))):
        row(o + 5, y1 + (i + 1) * Pt, k, t, name=k.title())
    xr = o + 48.6
    E.append(R(o + 46.2, y1 + .3, .12, Pt * 3 + 3.0, LINE, name='Divider'))
    E.append(I(bc.cic('gst').replace('file://', ''), xr, y1 + (rh - ic) / 2, ic, ic, 'Icon gst'))
    E.append(T(xr + 4.6, y1, 9, rh, 'GSTIN', 4.8, 700, LIGHT, track=.12, name='GSTIN label'))
    E.append(T(xr + 13.2, y1, 25, rh, C['gstin'], 5.8, 500, name='GSTIN'))
    ay = y1 + Pt
    E.append(I(bc.cic('pin').replace('file://', ''), xr, ay + (3.1 - ic) / 2, ic, ic, 'Icon pin'))
    E.append(T(xr + 4.6, ay, 36, 3.1 * 4, C['addr'], 5.6, 500, anchor='t', lh=3.1, name='Address'))
    return E

def back():
    o = B; E = [R(0, 0, PW, PH, NAVY, name='Background')]
    gear = bc.hardware([('gear', o + 87, o - 1, 7, 0)], '#1C4183', .32)
    E.append(I(None, o + 77, 0, PW - o - 77, o + 8, 'Gear line art', svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{o+77} 0 {PW-o-77} {o+8}">{gear}</svg>'))
    mk, ma = bc.trimmed_svg(f'{ROOT}/brand/01-logos/mark/svg/metrix-mark-reversed-colour.svg')
    E.append(I(None, o + 5, o + 4.6, 3.6 * ma, 3.6, 'Logo mark (master file)', svg=mk))
    E.append(T(o + 5 + 3.6 * ma + 2, o + 4.6, 40, 3.6, 'BRANDS WE DEAL IN', 6, 700, '#fff', track=.14, name='Heading'))
    E.append(T(o + 44, o + 4.6, 40, 3.6, 'AND MANY MORE', 6, 600, LIGHT, align='r', track=.1, name='Heading right'))
    # brand tiles: 5 x 4, equal optical area per logo
    gx, gy, gw, gh, cols, rows, gap = o + 4.4, o + 10.0, 80.2, 25.6, 5, 4, 1.2
    cw, ch = gw / cols, gh / rows; bw, bh = cw - 3.2, ch - 1.9; area = .62 * bw * bh
    for i, n in enumerate(bc.BRANDS):
        tx = gx + (i % cols) * cw + gap / 2; ty = gy + (i // cols) * ch + gap / 2
        E.append(R(tx, ty, cw - gap, ch - gap, '#FFFFFF', r=.8, name=f'Tile {n}'))
        f = f'{ROOT}/catalog/assets/logos/{n}.png'; im = Image.open(f); a = im.width / im.height
        h = math.sqrt(area / a); w = a * h
        if w > bw: w, h = bw, bw / a
        if h > bh: w, h = bh * a, bh
        cx, cy = gx + (i % cols) * cw + cw / 2, gy + (i // cols) * ch + ch / 2
        E.append(I(hq(f), cx - w / 2, cy - h / 2, w, h, f'Logo {n}'))
    # product photos from the catalogue
    n = len(PHOTOS); pw = gw / n; ty, th = o + 36.6, 6.2
    for i, (f, t) in enumerate(PHOTOS):
        x = gx + i * pw + .6; w = pw - 1.2
        src = f'{ROOT}/visiting-card/assets/products/{f}.png'; im = Image.open(src); a = im.width / im.height
        iw, ih = (w - 1.0, (w - 1.0) / a) if a > (w - 1.0) / (th - 1.0) else ((th - 1.0) * a, th - 1.0)
        E.append(R(x, ty, w, th, '#FFFFFF', r=.8, name=f'Photo tile {f}'))
        E.append(I(hq(src), x + (w - iw) / 2, ty + (th - ih) / 2, iw, ih, f'Photo {f}'))
        E.append(T(x - .6, ty + th + .9, pw, 1.6, t, 3.6, 700, LIGHT, align='c', track=.06, name=f'Label {f}'))
    return E

# ---------------- HTML (for the PDF) ----------------
def html(pages):
    css = bc.font_face() + f'''@page{{size:{PW+1}mm {PH+1}mm;margin:0}} *{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:M;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:{PW}mm;height:{PH}mm;overflow:hidden;page-break-after:always;background:#fff}} .a{{position:absolute;display:block}}'''
    out = ''
    for E in pages:
        out += '<div class="pg">'
        for e in E:
            if e['t'] == 'rect':
                out += f'<div class="a" style="left:{e["x"]:.3f}mm;top:{e["y"]:.3f}mm;width:{e["w"]:.3f}mm;height:{e["h"]:.3f}mm;background:{e["fill"]};border-radius:{e["r"]}mm"></div>'
            elif e['t'] == 'poly':
                pts = ' '.join(f'{x:.3f},{y:.3f}' for x, y in e['pts'])
                out += f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg"><polygon points="{pts}" fill="{e["fill"]}"/></svg>'
            elif e['t'] == 'img':
                src = bc.data_uri(e['svg']) if e['svg'] else 'file://' + e['src']
                out += f'<img class="a" src="{src}" style="left:{e["x"]:.3f}mm;top:{e["y"]:.3f}mm;width:{e["w"]:.3f}mm;height:{e["h"]:.3f}mm">'
            else:
                al = {'l': 'flex-start', 'c': 'center', 'r': 'flex-end'}[e['align']]
                lh = f'{e["lh"]}mm' if e['lh'] else '1'
                va = 'center' if e['anchor'] == 'm' else 'flex-start'
                out += (f'<div class="a" style="left:{e["x"]:.3f}mm;top:{e["y"]:.3f}mm;width:{e["w"]:.3f}mm;height:{e["h"]:.3f}mm;display:flex;'
                        f'flex-direction:column;justify-content:{va};align-items:{al};font:{e["weight"]} {e["size"]}pt/{lh} M;color:{e["color"]};'
                        f'letter-spacing:{e["track"]}em;white-space:nowrap;text-align:{ {"l": "left", "c": "center", "r": "right"}[e["align"]] }">'
                        + ''.join(f'<div>{t.replace("&", "&amp;")}</div>' for t in e['text']) + '</div>')
        out += '</div>'
    p = f'{TMP}/card.html'; open(p, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{out}</body></html>')
    return p

def exact_page(src, dst):
    """Chromium rounds the page to whole points, so we render 1 mm larger and cut the page to exactly
    PW x PH mm from the top-left corner (content is laid out from the top-left)."""
    import pikepdf
    k = 72 / 25.4
    with pikepdf.open(src) as pdf:
        for pg in pdf.pages:
            mb = [float(v) for v in pg.MediaBox]; y0 = mb[3] - PH * k
            pg.contents_add(pikepdf.Stream(pdf, f'q 1 0 0 1 0 {-y0:.4f} cm\n'.encode()), prepend=True)
            pg.contents_add(pikepdf.Stream(pdf, b'\nQ'))
            pg.MediaBox = pg.CropBox = [0, 0, PW * k, PH * k]
        pdf.save(dst)

# ---------------- PPTX (editable) ----------------
def pptx(pages, dst):
    from pptx import Presentation
    from pptx.util import Emu, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
    from pptx.oxml.ns import qn
    mm = lambda v: Emu(int(round(v * 36000)))
    rgb = lambda h: RGBColor.from_string((lambda x: ''.join(c * 2 for c in x) if len(x) == 3 else x)(h.lstrip('#')).upper())
    def nostyle(sh):
        st = sh._element.find(qn('p:style'))
        if st is not None: sh._element.remove(st)
    prs = Presentation(); prs.slide_width, prs.slide_height = mm(PW), mm(PH)
    for si, E in enumerate(pages):
        s = prs.slides.add_slide(prs.slide_layouts[6])
        for k, e in enumerate(E):
            if e['t'] == 'rect':
                sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if e['r'] else MSO_SHAPE.RECTANGLE, mm(e['x']), mm(e['y']), mm(e['w']), mm(e['h']))
                if e['r']: sh.adjustments[0] = e['r'] / min(e['w'], e['h'])
                sh.fill.solid(); sh.fill.fore_color.rgb = rgb(e['fill']); sh.line.fill.background(); sh.shadow.inherit = False; sh.name = e['name']; nostyle(sh)
            elif e['t'] == 'poly':
                pts = e['pts']; fb = s.shapes.build_freeform(mm(pts[0][0]), mm(pts[0][1]), scale=1.0)
                fb.add_line_segments([(mm(x), mm(y)) for x, y in pts[1:]], close=True); sh = fb.convert_to_shape()
                sh.fill.solid(); sh.fill.fore_color.rgb = rgb(e['fill']); sh.line.fill.background(); sh.shadow.inherit = False; sh.name = e['name']; nostyle(sh)
            elif e['t'] == 'img':
                src = e['src'] or svg_png(e['svg'], e['w'], e['h'], f's{si}_{k}')
                pic = s.shapes.add_picture(src, mm(e['x']), mm(e['y']), mm(e['w']), mm(e['h'])); pic.name = e['name']
            else:
                tb = s.shapes.add_textbox(mm(e['x']), mm(e['y']), mm(e['w']), mm(e['h'])); tb.name = e['name']
                tf = tb.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
                tf.word_wrap = True; tf.auto_size = MSO_AUTO_SIZE.NONE; tf.vertical_anchor = MSO_ANCHOR.MIDDLE if e['anchor'] == 'm' else MSO_ANCHOR.TOP
                for j, line in enumerate(e['text']):
                    para = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
                    para.alignment = {'l': PP_ALIGN.LEFT, 'c': PP_ALIGN.CENTER, 'r': PP_ALIGN.RIGHT}[e['align']]
                    if e['lh']: para.line_spacing = Pt(e['lh'] / 25.4 * 72)
                    r = para.add_run(); r.text = line
                    f = r.font; f.size = Pt(e['size']); f.color.rgb = rgb(e['color'])
                    f.name = {500: 'Montserrat Medium', 600: 'Montserrat SemiBold', 700: 'Montserrat'}[e['weight']]
                    f.bold = e['weight'] == 700
                    if e['track']: r._r.get_or_add_rPr().set('spc', str(int(e['track'] * e['size'] * 100)))
        # trim and safe-area guides as notes
        s.notes_slide.notes_text_frame.text = (f'{"Front" if si == 0 else "Back"}. Page = {PW} x {PH} mm incl. 3 mm bleed. '
                                               f'Trim = {W} x {H} mm (3 mm in from each edge). Keep text 5 mm inside the trim (8 mm from page edge). Font: Montserrat.')
    prs.core_properties.title = 'Metrix Enterprises visiting card'; prs.core_properties.author = 'Metrix Enterprises'
    prs.save(dst)

# ---------------- images ----------------
def pngs(pdf, prefix):
    dpi = 1200
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', pdf, f'{TMP}/p'], check=True)
    px = dpi / 25.4; sides = []
    for i, side in ((1, 'front'), (2, 'back')):
        full = Image.open(f'{TMP}/p-{i}.png').convert('RGB')
        t = full.crop((round(B * px), round(B * px), round((B + W) * px), round((B + H) * px)))
        t.save(f'{OUT}/images/{prefix}-{side}-HQ-1200dpi.png', dpi=(dpi, dpi))
        t.save(f'{OUT}/images/{prefix}-{side}-HQ-1200dpi.jpg', quality=100, subsampling=0, dpi=(dpi, dpi))
        full.crop((0, 0, round(PW * px), round(PH * px))).save(f'{OUT}/images/{prefix}-{side}-with-3mm-bleed-1200dpi.png', dpi=(dpi, dpi))
        t.resize((3840, round(3840 * H / W)), Image.LANCZOS).save(f'{OUT}/images/{prefix}-{side}-4K.png')
        t.resize((1920, round(1920 * H / W)), Image.LANCZOS).save(f'{OUT}/images/{prefix}-{side}-FHD.png')
        sides.append(t)
    for tag, (Wd, Hd) in (('4K', (3840, 2160)), ('FHD', (1920, 1080))):
        k = Wd / 1920
        bg = Image.new('RGB', (Wd, Hd), '#E9EDF4'); cw = round(860 * k); ch = round(cw * H / W); gap = round(80 * k)
        x0 = (Wd - 2 * cw - gap) // 2; y0 = (Hd - ch) // 2
        for j, im in enumerate(sides):
            x = x0 + j * (cw + gap)
            sh = Image.new('L', bg.size, 0); ImageDraw.Draw(sh).rectangle([x + 8 * k, y0 + 14 * k, x + cw + 8 * k, y0 + ch + 14 * k], fill=90)
            sh = sh.filter(ImageFilter.GaussianBlur(18 * k)); bg.paste(Image.new('RGB', bg.size, '#9AA6BB'), (0, 0), sh)
            bg.paste(im.resize((cw, ch), Image.LANCZOS), (x, y0))
        bg.save(f'{OUT}/images/{prefix}-both-sides-{tag}.png')

if __name__ == '__main__':
    for d in ('print', 'screen', 'editable', 'images'): os.makedirs(f'{OUT}/{d}', exist_ok=True)
    open(f'{TMP}/shot.js', 'w').write(SHOT); open(f'{TMP}/render.js', 'w').write(bc.RENDER)
    pages = [front(), back()]
    name = 'metrix-visiting-card-89x51mm'
    rgb = f'{TMP}/card-rgb.pdf'
    subprocess.run(['node', f'{TMP}/render.js', html(pages), rgb + '.raw.pdf', '', '', str(PW + 1), str(PH + 1)], check=True, cwd='/tmp')
    exact_page(rgb + '.raw.pdf', rgb)
    bc.to_cmyk(rgb, f'{OUT}/print/{name}-PRINT-CMYK-3mm-bleed.pdf')
    bc.crop_marks(f'{OUT}/print/{name}-PRINT-CMYK-3mm-bleed.pdf', f'{OUT}/print/{name}-PRINT-CMYK-cropmarks.pdf')
    # RGB with bleed: same file before CMYK conversion, with trim/bleed boxes
    import pikepdf
    with pikepdf.open(rgb) as pdf:
        mm = 72 / 25.4
        for pg in pdf.pages:
            pg.obj.TrimBox = [B * mm, B * mm, (B + W) * mm, (B + H) * mm]; pg.obj.BleedBox = [0, 0, PW * mm, PH * mm]
        pdf.save(f'{OUT}/print/{name}-PRINT-RGB-3mm-bleed.pdf')
    bc.screen_pdf(rgb, f'{OUT}/screen/{name}-SCREEN.pdf')
    pptx(pages, f'{OUT}/editable/{name}-EDITABLE.pptx')
    pngs(f'{OUT}/print/{name}-PRINT-CMYK-3mm-bleed.pdf', name)
    json.dump({'size_mm': [W, H], 'bleed_mm': B, 'web': C['web']}, open(f'{TMP}/meta.json', 'w'))
    print('done', OUT)
