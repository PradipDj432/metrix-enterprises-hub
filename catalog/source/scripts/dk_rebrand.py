"""Rebrand + re-layout DK Engineer's editable PPTX into the Metrix Enterprises catalogue.
Run: python3 dk_rebrand.py  ->  /tmp/b/metrix-catalogue.pptx"""
import os, io, sys, copy, math, glob, json
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..')
SRC = ROOT + '/references/dk-engineers/dk-engineers-catalogue-editable.pptx'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/b/metrix-catalogue.pptx'
LOGOS = ROOT + '/catalog/assets/logos/'; BRAND = ROOT + '/brand/01-logos/'
CM = 360000
NAVY, BLUE, GREY = RGBColor(0x0A, 0x2D, 0x6B), RGBColor(0x00, 0x7B, 0xFF), RGBColor(0x6B, 0x72, 0x80)
FONT = 'Montserrat'
sys.path.insert(0, HERE)
import data
CAT = {c['id']: c for c in data.CATS}
TMP = '/tmp/b/img'; os.makedirs(TMP, exist_ok=True)

CO = dict(addr='Shop No. 202, 2nd Floor, R.B. House, Khatri Pole, Opp. Pada Pole, Gandhi Road, Ahmedabad – 380001, Gujarat, India',
          phone='+91 63524 71043', email='themetrixenterprises@gmail.com', web='www.metrixenterprises.com',
          gstin='24COGPJ9918E1ZU', owner='Mahesh Jaliya', desc='Industrial Supplies and Engineering Solutions')
ABOUT = ('Metrix Enterprises is an Ahmedabad-based supplier of industrial products, engineering components and maintenance supplies. '
         'From a single hose fitting to a full project list, we source what plants, workshops and contractors need from '
         'established brands, and supply it with clear quotes and quick replies.')

# section title -> (brand list, category id for the Material line)
SEC = {
 'HOSES & HOSE ACCESSORIES': (['Parker', 'Dunlop', 'RealOn', 'Polyhose'], 'hoses'),
 'PIPES, TUBES & PIPE FITTINGS': (['Astral', 'APL Apollo', 'Finolex'], 'pipes'),
 'VALVES & FLOW CONTROL': (['Kranti', 'Racer', 'L&T Valves'], 'valves'),
 'PNEUMATIC PRODUCTS': (['Festo', 'Janatics', 'SMC', 'Indfos'], 'pneumatic'),
 'HYDRAULIC PRODUCTS': (['Parker', 'Polyhose', 'Janatics', 'Indfos'], 'hydraulic'),
 'GASKETS, SEALING & RUBBER PRODUCTS': (['Champion', 'Parker', 'Dunlop', 'Fenner'], 'gaskets'),
 'MOUNTING, FIXING & FASTENERS': (['Unbrako', 'Stanley', 'Bosch'], 'fasteners'),
 'POWER TRANSMISSION PRODUCTS': (['SKF', 'Rathi', 'Fenner'], 'power'),
 'BEARINGS & LINEAR MOTION': (['SKF', 'Rathi', 'Fenner'], 'bearings'),
 'LIFTING PRODUCTS – SPECIFICATION': (['Usha Martin', 'Indef', 'Karam'], None),
 'CASTOR WHEELS & INDUSTRIAL WHEELS': (['Dunlop', 'Fenner', 'Rathi'], None),
 'HAND TOOLS': (['Stanley', 'Norton', 'CUMI'], 'handtools'),
 'ABRASIVES': (['Norton', 'CUMI', 'Bosch'], None),
 'CUTTING TOOLS': (['Addison', 'JK Files', 'Totem'], 'cutting'),
 'WELDING PRODUCTS': (['Ador', 'Superon', 'ESAB', 'Mangalam'], 'welding'),
 'POWER TOOLS': (['Bosch', 'Hitachi', 'Chicago Pneumatic'], 'powertools'),
 'AIR TOOLS': (['Chicago Pneumatic', 'Bosch', 'Hitachi'], None),
 'SAFETY PRODUCTS & PPE': (['Karam', 'ESAB', 'Stanley'], None),
 'LUBRICANTS & MAINTENANCE PRODUCTS': (['SKF', 'Parker', 'Chicago Pneumatic'], 'lubricants'),
 'MEASURING INSTRUMENTS': (['Mitutoyo', 'Baumer', 'Stanley', 'Bosch'], 'measuring'),
}
WALL = ['Mitutoyo','SKF','Janatics','Festo','Baumer','Unbrako','Champion','Racer','Kranti','L&T Valves',
        'Fenner','Lovejoy','Stanley','Finolex','Norton','Parker','Diamond','Bosch','Karam','SMC']
def logo_path(b): return LOGOS + b.lower().replace(' ', '-').replace('&', 'and') + '.png'

# ---------- image helpers ----------
def clean_cut(im):
    """white background -> transparent, drop specks, trim."""
    if im.mode == 'RGBA' and np.array(im)[..., 3].min() < 250: a = im
    else:
        rgb = np.array(im.convert('RGB')).astype(int); bg = (255 - rgb.min(axis=2)) < 14
        lab, _ = ndi.label(bg)
        edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
        mask = ndi.binary_erosion(np.isin(lab, list(edge)), iterations=1)
        alpha = np.array(Image.fromarray(np.where(mask, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)))
        a = Image.fromarray(np.dstack([rgb.astype(np.uint8), alpha]), 'RGBA')
    if min(a.size) > 40: a = a.crop((3, 3, a.size[0] - 3, a.size[1] - 3))
    arr = np.array(a); lab, n = ndi.label(arr[..., 3] > 20)
    if n > 1:
        sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1)); keep = [i + 1 for i, z in enumerate(sizes) if z > 0.04 * sizes.max()]
        arr[..., 3] = np.where(np.isin(lab, keep), arr[..., 3], 0); a = Image.fromarray(arr, 'RGBA')
    bb = a.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    return a.crop(bb) if bb else a

def set_pic(slide, pic, im_or_path, box=None, fit=True):
    """replace a picture's image, optionally fit (contain, centred) in box=(x,y,w,h) EMU."""
    if isinstance(im_or_path, str): path = im_or_path; im = Image.open(path)
    else:
        im = im_or_path; path = f'{TMP}/{abs(hash((id(pic), im.size, pic.shape_id, slide.slide_id)))}.png'; im.save(path)
    ip, rid = slide.part.get_or_add_image_part(path)
    pic._element.blipFill.blip.set(qn('r:embed'), rid)
    pic.crop_left = pic.crop_right = pic.crop_top = pic.crop_bottom = 0
    if box:
        x, y, w, h = box
        if fit:
            sc = min(w / im.size[0], h / im.size[1]); iw, ih = im.size[0] * sc, im.size[1] * sc
            pic.left, pic.top, pic.width, pic.height = int(x + (w - iw) / 2), int(y + (h - ih) / 2), int(iw), int(ih)
        else: pic.left, pic.top, pic.width, pic.height = int(x), int(y), int(w), int(h)

def rm(shape): shape._element.getparent().remove(shape._element)

def add_tile(slide, x, y, w, h, fill=RGBColor(255, 255, 255), line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, int(x), int(y), int(w), int(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line: s.line.color.rgb = line; s.line.width = Pt(0.5)
    else: s.line.fill.background()
    s.shadow.inherit = False
    return s

def add_logo(slide, brand, x, y, w, h, pad=0.07 * CM, **kw):
    t = add_tile(slide, x, y, w, h, **kw)
    p = slide.shapes.add_picture(logo_path(brand), int(x), int(y), int(w), int(h)); p.name = 'Brand ' + brand
    im = Image.open(logo_path(brand)); set_pic(slide, p, logo_path(brand), (x + pad, y + pad, w - 2 * pad, h - 2 * pad)); t.name = 'Brand tile ' + brand
    return t

def add_text(slide, x, y, w, h, runs, size=8, color=NAVY, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None, spacing=None):
    tb = slide.shapes.add_textbox(int(x), int(y), int(w), int(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = anchor
    if isinstance(runs, str): runs = [(runs, {})]
    p = tf.paragraphs[0]; p.alignment = align
    for t, o in runs:
        r = p.add_run(); r.text = t; f = r.font; f.name = FONT; f.size = Pt(o.get('size', size)); f.bold = o.get('bold', bold)
        f.color.rgb = o.get('color', color)
    if name: tb.name = name
    return tb

def set_text(shape, text):
    """replace text keeping the first run's formatting (single paragraph/run result)."""
    tf = shape.text_frame; p = tf.paragraphs[0]; runs = p.runs
    runs[0].text = text
    for r in runs[1:]: r._r.getparent().remove(r._r)
    for extra in tf.paragraphs[1:]: extra._p.getparent().remove(extra._p)

def shape_by(slide, name, nth=0):
    m = [s for s in slide.shapes if s.name == name]; return m[nth] if m else None

# ---------- contact lines with icons ----------
from PIL import ImageFont
ICON_DIR = ROOT + '/catalog/assets/icons/'
_FM = ImageFont.truetype(os.path.expanduser('~/.fonts/Montserrat-Medium.ttf'), 100)
_FB = ImageFont.truetype(os.path.expanduser('~/.fonts/Montserrat-Bold.ttf'), 100)
def text_w(t, pt, bold=False):   # EMU
    return int((_FB if bold else _FM).getlength(t) * pt / 100 * 12700 * 1.04)
def icon_pic(slide, name, col, x, y, size):
    p = slide.shapes.add_picture(ICON_DIR + f'{name}-{col}.png', int(x), int(y), int(size), int(size)); p.name = f'Icon {name}'; return p
def contact_items():
    return [('user', CO['owner'], True), ('phone', CO['phone'], False), ('mail', CO['email'], False), ('web', CO['web'], False)]
def header_contact(slide):
    items = [('phone', CO['phone']), ('mail', CO['email']), ('web', CO['web'])]
    xr, y0, rh, pt = int(20.2 * CM), int(0.55 * CM), int(0.55 * CM), 8.5
    for k, (ic, t) in enumerate(items):
        y = y0 + k * rh; w = text_w(t, pt)
        add_text(slide, xr - w - int(0.1 * CM), y, w + int(0.2 * CM), int(0.5 * CM), [(t, {'size': pt, 'color': NAVY, 'bold': True})], align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, name='Header contact')
        icon_pic(slide, ic, 'blue', xr - w - int(0.75 * CM), y + int(0.06 * CM), int(0.38 * CM))

# ---------- assets ----------
def trim_png(path):
    im = Image.open(path).convert('RGBA'); return im.crop(im.getbbox())
HLOGO = trim_png(BRAND + 'horizontal-two-line/png/metrix-horizontal-two-line-primary-4000w.png')
SLOGO = trim_png(BRAND + 'stacked/png/metrix-stacked-primary-4000w.png')
for n, im in (('hlogo', HLOGO), ('slogo', SLOGO)): im.thumbnail((2400, 2400)); im.save(f'{TMP}/{n}.png')

def make_qr_png():
    import qrcode
    q = qrcode.QRCode(border=1, box_size=20, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data('https://wa.me/916352471043'); q.make(fit=True)
    q.make_image(fill_color='#0A2D6B', back_color='white').save(f'{TMP}/qr.png'); return f'{TMP}/qr.png'

def make_strip_png():
    """promise strip (20 x 1.6 cm) in brand colours, 4 items."""
    from PIL import ImageDraw, ImageFont
    W, H = 2362, 189; im = Image.new('RGBA', (W, H), (255, 255, 255, 0)); d = ImageDraw.Draw(im)
    fb = ImageFont.truetype(os.path.expanduser('~/.fonts/Montserrat-Bold.ttf'), 38); fr = ImageFont.truetype(os.path.expanduser('~/.fonts/Montserrat-Medium.ttf'), 27)
    items = [('Genuine products', 'From established brands', 'shield'), ('One supplier', 'A wide range from one source', 'net'),
             ('Quick quotes', 'Clear quotes, fast replies', 'chart'), ('Right part, first time', 'Help with size and material', 'dia')]
    cw = W / 4
    for i, (t, s, ic) in enumerate(items):
        x0 = i * cw + 20; cy = H // 2
        d.rectangle([x0, cy - 58, x0 + 116, cy + 58], outline=(0, 123, 255, 255), width=5)
        cx, cyy = x0 + 58, cy
        if ic == 'shield': d.polygon([(cx, cyy - 40), (cx + 34, cyy - 26), (cx + 34, cyy + 6), (cx, cyy + 42), (cx - 34, cyy + 6), (cx - 34, cyy - 26)], outline=(10, 45, 107, 255), width=6); d.line([(cx - 14, cyy), (cx - 3, cyy + 12), (cx + 17, cyy - 12)], fill=(0, 123, 255, 255), width=6)
        if ic == 'net': d.rectangle([cx - 36, cyy - 38, cx - 12, cyy - 14], outline=(10, 45, 107, 255), width=5); d.rectangle([cx + 12, cyy - 38, cx + 36, cyy - 14], outline=(10, 45, 107, 255), width=5); d.rectangle([cx - 12, cyy + 14, cx + 12, cyy + 38], outline=(0, 123, 255, 255), width=5); d.line([(cx - 24, cyy - 14), (cx, cyy + 14), (cx + 24, cyy - 14)], fill=(10, 45, 107, 255), width=5)
        if ic == 'chart': d.line([(cx - 36, cyy - 38), (cx - 36, cyy + 36), (cx + 38, cyy + 36)], fill=(10, 45, 107, 255), width=6); d.line([(cx - 24, cyy + 18), (cx - 6, cyy), (cx + 8, cyy + 12), (cx + 34, cyy - 22)], fill=(0, 123, 255, 255), width=6)
        if ic == 'dia': d.polygon([(cx, cyy - 42), (cx + 42, cyy), (cx, cyy + 42), (cx - 42, cyy)], outline=(10, 45, 107, 255)); d.polygon([(cx, cyy - 42), (cx + 42, cyy), (cx, cyy + 42), (cx - 42, cyy)], outline=(10, 45, 107, 255), width=6); d.polygon([(cx, cyy - 18), (cx + 18, cyy), (cx, cyy + 18), (cx - 18, cyy)], outline=(0, 123, 255, 255), width=5)
        d.text((x0 + 136, cy - 42), t, font=fb, fill=(10, 45, 107, 255)); d.text((x0 + 136, cy + 8), s, font=fr, fill=(107, 114, 128, 255))
        if i: d.line([(i * cw - 6, cy - 55), (i * cw - 6, cy + 55)], fill=(201, 211, 230, 255), width=3)
    im.save(f'{TMP}/strip.png'); return f'{TMP}/strip.png'

def tint_navy(im):
    """shift DK's dark navy towards the Metrix Navy #0A2D6B (other colours untouched)."""
    a = np.array(im.convert('RGBA')).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    w = np.clip((b - r - 35) / 30, 0, 1) * (r < 90) * (b < 170)
    for ch, d in ((0, 6), (1, 10), (2, 22)): a[..., ch] = np.clip(a[..., ch] + w * d, 0, 255)
    out = Image.fromarray(a.astype(np.uint8), 'RGBA')
    return out if im.mode == 'RGBA' else out.convert('RGB')

INDUSTRY = ('Chemical', 'Pharmaceutical', 'Food & Dairy', 'Engineering', 'Manufacturing', 'Fabrication', 'Construction', 'Maintenance')
def brand_pass(prs):
    G900, G700 = RGBColor(0x30, 0x33, 0x3A), RGBColor(0x4B, 0x50, 0x5A)
    def fmt(shape, size=None, bold=None, color=None, spc=None, keep_caps_bold=False):
        frames = []
        if shape.has_text_frame: frames.append(shape.text_frame)
        for tf in frames:
            for p in tf.paragraphs:
                for r in p.runs:
                    was = r.font.bold
                    if size: r.font.size = Pt(size)
                    if bold is not None: r.font.bold = True if (keep_caps_bold and r.text.strip().isupper() and was) else bold
                    if color is not None: r.font.color.rgb = color
                    if spc is not None: r._r.get_or_add_rPr().set('spc', str(spc))
    for sl in prs.slides:
        for el in sl._element.iter(qn('a:effectRef')): el.set('idx', '0')
        for el in sl._element.iter(qn('a:buChar')): el.set('char', '\u25a0')
        for el in sl._element.iter(qn('a:buClr')):
            for c_ in list(el): el.remove(c_)
            el.append(el.makeelement(qn('a:srgbClr'), {'val': '007BFF'}))
        for el in list(sl._element.iter(qn('a:pPr'))):
            bc = el.find(qn('a:buChar'))
            if bc is not None and el.find(qn('a:buSzPct')) is None: bc.addprevious(el.makeelement(qn('a:buSzPct'), {'val': '70000'}))
        for sh in sl.shapes:
            n = sh.name
            if n == 'Section title': fmt(sh, 12.5, True, spc=60)
            elif n.startswith('Caption '): fmt(sh, 6.5, False, NAVY)
            elif n in ('Bullets 1', 'Bullets 2'): fmt(sh, 8, False, G900, keep_caps_bold=True)
            elif n.startswith('TextBox') or n == 'Info head text': fmt(sh, 7, True, spc=90)
            elif n == 'Card title': fmt(sh, 7, True, spc=60)
            elif n == 'Card text': fmt(sh, 7.5, False, G700)
            elif n in ('About text', 'Intro'): fmt(sh, 9, False, G900)
            elif n == 'Heading': fmt(sh, 16, True, NAVY)
            elif n == 'Banner title': fmt(sh, 13, True)
            elif n == 'Banner text': fmt(sh, 7.5, False)
            elif n == 'Page number': fmt(sh, 14, True)
            elif n.startswith('Label '): fmt(sh, 7, False, NAVY)
            elif n == 'Chip text': fmt(sh, 7.5, True)
            elif n == 'Note text': fmt(sh, 7, False, NAVY)
            elif n == 'Material': fmt(sh, 8, False, NAVY)
            elif sh.shape_type == 19:
                for ri, row in enumerate(sh.table.rows):
                    for c in row.cells:
                        c.margin_left = c.margin_right = int(0.08 * CM)
                        for p in c.text_frame.paragraphs:
                            for r in p.runs:
                                r.font.size = Pt(5.8); r.font.bold = (ri == 0)
                                if ri: r.font.color.rgb = G900
            elif sh.shape_type == 13 and n.startswith('Icon ') and n[5:] in INDUSTRY:
                set_pic(sl, sh, tint_navy(Image.open(io.BytesIO(sh.image.blob))), (sh.left, sh.top, sh.width, sh.height), fit=False)
    s0 = prs.slides[0]
    for nm in ('Corner', 'Cover photo'):
        sh = shape_by(s0, nm); set_pic(s0, sh, tint_navy(Image.open(io.BytesIO(sh.image.blob))), (sh.left, sh.top, sh.width, sh.height), fit=False)

def build():
    prs = Presentation(SRC); S = prs.slides
    qr = make_qr_png(); strip = make_strip_png()
    # ---- colours: swap DK blues for brand colours across the XML tree
    cmap = {'666677': '6B7280', '4A5B7D': '4B505A', '25804A': '007BFF', '08295A': '0A2D6B', '1B2F5E': '0A2D6B', '2A4A9A': '007BFF', 'C9D2E3': 'C9D3E6', 'F2F6FC': 'EAF2FF', 'E3ECFA': 'EAF2FF', 'F6F9FE': 'F4F8FF'}
    for s in S:
        for el in s._element.iter(qn('a:srgbClr')):
            v = el.get('val').upper()
            if v in cmap: el.set('val', cmap[v])
    for si, s in enumerate(S, 1):
        # ---- fonts
        for sh in s.shapes:
            frames = []
            if sh.has_text_frame: frames.append(sh.text_frame)
            if sh.shape_type == 19:
                for r in sh.table.rows:
                    for c in r.cells: frames.append(c.text_frame)
            for tf in frames:
                for p in tf.paragraphs:
                    for r in p.runs:
                        r.font.name = FONT
                        if r.font.size: r.font.size = Pt(round(r.font.size.pt * 0.93 * 4) / 4)
        if si == 1: continue
        # ---- header / footer
        lg = shape_by(s, 'Logo') if si != 10 else shape_by(s, 'Logo', 0)
        set_pic(s, lg, f'{TMP}/hlogo.png', (int(0.9 * CM), int(0.45 * CM), int(4.4 * CM), int(1.75 * CM)))
        rm(shape_by(s, 'Tagline')); header_contact(s)
        # footer: website left, page number centre, GSTIN right
        fa, fc, pn = shape_by(s, 'Footer address'), shape_by(s, 'Footer contact'), shape_by(s, 'Page number')
        rm(fa); rm(fc)
        icon_pic(s, 'web', 'white', 1.0 * CM, 28.7 * CM, 0.5 * CM)
        add_text(s, 1.7 * CM, 28.2 * CM, 8 * CM, 1.5 * CM, [(CO['web'], {'size': 9.5, 'color': RGBColor(255, 255, 255), 'bold': True})], anchor=MSO_ANCHOR.MIDDLE, name='Footer web')
        add_text(s, 11.2 * CM, 28.2 * CM, 8.8 * CM, 1.5 * CM, [('GSTIN  ' + CO['gstin'], {'size': 9.5, 'color': RGBColor(255, 255, 255), 'bold': True})], align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, name='Footer GSTIN')
        pn.left, pn.width = int(8.5 * CM), int(4.0 * CM)
        for p_ in pn.text_frame.paragraphs: p_.alignment = PP_ALIGN.CENTER
        pn.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
        rm(shape_by(s, 'Value strip'))
        hr2 = shape_by(s, 'Header rule 2'); 
        for hr in (shape_by(s, 'Header rule 2'), shape_by(s, 'Top bar')):
            hr.fill.solid(); hr.fill.fore_color.rgb = BLUE
        # ---- tiles: clean photos and lay them out uniformly
        shs = list(s.shapes); trip = []
        for i_, sh in enumerate(shs):
            if sh.name.startswith('Tile ') and i_ + 2 < len(shs) and shs[i_ + 1].name.startswith('Photo ') and shs[i_ + 2].name.startswith('Caption '):
                trip.append((sh, shs[i_ + 1], shs[i_ + 2]))
        for t, ph, cp in trip:
            key = t.name
            ip = ph.image; im = clean_cut(Image.open(io.BytesIO(ip.blob)))
            x, y, w = t.left + int(0.18 * CM), t.top + int(0.12 * CM), t.width - int(0.36 * CM)
            h = cp.top - t.top - int(0.24 * CM)
            if h < 0.4 * CM: print('skip tile', si, key, round(h / CM, 2)); continue
            set_pic(s, ph, im, (x, y, w, h))
            cp.left, cp.width = t.left, t.width
            for p in cp.text_frame.paragraphs: p.alignment = PP_ALIGN.CENTER
        # ---- section bars: blue accent + brand logos
        bars = [sh for sh in s.shapes if sh.name == 'Section bar']
        titles = {sh.top: sh for sh in s.shapes if sh.name == 'Section title'}
        for b in bars:
            tt = titles.get(b.top); name = tt.text_frame.text.strip() if tt else ''
            acc = add_tile(s, b.left, b.top, int(0.22 * CM), b.height, fill=BLUE)
            if name in SEC and si not in (2,):
                brands = SEC[name][0]; bw, bh, gap = int(1.55 * CM), int(0.64 * CM), int(0.14 * CM)
                x = b.left + b.width - int(0.2 * CM) - len(brands) * bw - (len(brands) - 1) * gap
                for k, br in enumerate(brands): add_logo(s, br, x + k * (bw + gap), b.top + (b.height - bh) // 2, bw, bh)
        # ---- spec filler tables / notes / brand text -> Material line
        for sh in list(s.shapes):
            if sh.name == 'Brands': rm(sh)
        infos = [sh for sh in s.shapes if sh.name == 'Info box']
        for tb in [sh for sh in s.shapes if sh.name == 'Spec table']:
            rm(tb)
        for nt in [sh for sh in s.shapes if sh.name in ('Note', 'Note text') and sh.left == int(1.0 * CM) or (sh.name in ('Note', 'Note text') and sh.width < 7.5 * CM)]:
            if nt.width < 9 * CM and nt.left < 2 * CM: rm(nt)
        # material per info box / per slide-8 row
        for b in bars:
            tt = titles.get(b.top); name = tt.text_frame.text.strip() if tt else ''
            cid = SEC.get(name, (None, None))[1]
            if not cid or CAT[cid]['moc'] == '-': continue
            box = next((i for i in infos if abs(i.top - (b.top + b.height + int(0.2 * CM))) < int(0.6 * CM)), None)
            if box:
                add_text(s, box.left + int(0.2 * CM), box.top + box.height - int(1.35 * CM), box.width - int(0.4 * CM), int(1.15 * CM),
                         [('MATERIAL', {'size': 6.5, 'color': BLUE, 'bold': True})], name='Material label')
                add_text(s, box.left + int(0.2 * CM), box.top + box.height - int(0.95 * CM), box.width - int(0.4 * CM), int(0.8 * CM),
                         [(CAT[cid]['moc'], {'size': 8, 'color': NAVY, 'bold': True})], name='Material')
        for n_ in [sh for sh in s.shapes if sh.name in ('Note', 'Note text') and sh.left > 10 * CM]:
            n_.left, n_.width = int(0.8 * CM), int(19.4 * CM)
            if n_.has_text_frame:
                for p_ in n_.text_frame.paragraphs: p_.alignment = PP_ALIGN.CENTER
        notes = []
        for b in bars:
            tt = titles.get(b.top); name = tt.text_frame.text.strip() if tt else ''
            cid = SEC.get(name, (None, None))[1]
            if not cid or CAT[cid]['moc'] == '-': continue
            nt = next((n_ for n_ in notes if b.top < n_.top < b.top + 10 * CM), None)
            if nt:
                add_text(s, int(0.8 * CM), nt.top, int(10.3 * CM), nt.height, [('MATERIAL   ', {'size': 6.5, 'color': BLUE, 'bold': True}), (CAT[cid]['moc'], {'size': 8, 'color': NAVY, 'bold': True})], anchor=MSO_ANCHOR.MIDDLE, name='Material')
    # ---- slide 2
    s = S[1]
    set_text(shape_by(s, 'About text'), ABOUT)
    for n, t in zip([sh for sh in s.shapes if sh.name == 'Chip text'], ['Industrial\nSupplies', 'Engineering\nSolutions', 'Maintenance\nSupplies']):
        tf = n.text_frame; ps = tf.paragraphs
        ps[0].runs[0].text = t.split('\n')[0]
        if len(ps) > 1: ps[1].runs[0].text = t.split('\n')[1]
    fp = shape_by(s, 'Factory photo'); x0, y0, W0, H0 = fp.left, fp.top, fp.width, fp.height
    rm(fp)
    add_text(s, x0, y0 - int(0.05 * CM), W0, int(0.4 * CM), [('BRANDS WE SUPPLY', {'size': 6.5, 'color': BLUE, 'bold': True})], name='Brands heading')
    cols, rows = 5, 4; g = int(0.12 * CM); tw = (W0 - g * (cols - 1)) // cols; th = (H0 - int(0.4 * CM) - g * (rows - 1)) // rows
    for k, br in enumerate(WALL):
        r, c = divmod(k, cols)
        add_logo(s, br, x0 + c * (tw + g), y0 + int(0.4 * CM) + r * (th + g), tw, th, line=RGBColor(0xC9, 0xD3, 0xE6))
    # ---- slide 10: contact
    s = S[9]
    cl = [sh for sh in s.shapes if sh.name == 'Logo'][1]
    set_pic(s, cl, f'{TMP}/hlogo.png', (int(1.4 * CM), int(21.8 * CM), int(5.0 * CM), int(2.8 * CM)))
    box = shape_by(s, 'Contact box'); box.top, box.height = int(20.9 * CM), int(6.2 * CM)
    for nm in ('Contact tab', 'Contact heading'): shape_by(s, nm).top = int(20.5 * CM)
    rm(shape_by(s, 'Role'))
    cl.left, cl.top = int(1.3 * CM), int(22.4 * CM); set_pic(s, cl, f'{TMP}/hlogo.png', (int(1.3 * CM), int(22.3 * CM), int(5.0 * CM), int(3.4 * CM)))
    rows = [('Name', 'user', CO['owner'], 22.2, 0.7, 13), ('Phone', 'phone', CO['phone'], 23.35, 0.6, 10.5), ('Email', 'mail', CO['email'], 24.15, 0.6, 10.5),
            ('Web', 'web', CO['web'], 24.95, 0.6, 10.5), ('Address', 'pin', CO['addr'], 25.75, 1.2, 8.5)]
    for nm, ic, val, y, h, pt in rows:
        sh = shape_by(s, nm); set_text(sh, val)
        sh.left, sh.top, sh.width, sh.height = int(8.3 * CM), int(y * CM), int(7.0 * CM), int(h * CM)
        for p_ in sh.text_frame.paragraphs:
            for r_ in p_.runs: r_.font.size = Pt(pt); r_.font.bold = (nm == 'Name'); r_.font.color.rgb = NAVY
        icon_pic(s, ic, 'blue', 7.35 * CM, (y + (0.05 if nm != 'Address' else 0.02)) * CM, 0.6 * CM if nm == 'Name' else 0.5 * CM)
    for xdiv in (6.75, 15.45): add_tile(s, int(xdiv * CM), int(22.1 * CM), int(0.03 * CM), int(4.5 * CM), fill=RGBColor(0xC9, 0xD3, 0xE6))
    q = shape_by(s, 'WhatsApp QR'); set_pic(s, q, qr, (int(16.4 * CM), int(22.9 * CM), int(3.1 * CM), int(3.1 * CM)), fit=False)
    qh = shape_by(s, 'QR heading'); qh.top = int(22.2 * CM); qh.left, qh.width = int(15.7 * CM), int(4.5 * CM)
    qc = shape_by(s, 'QR caption'); qc.top = int(26.1 * CM); qc.left, qc.width = int(15.7 * CM), int(4.5 * CM)
    # ---- cover
    s = S[0]
    cov = shape_by(s, 'Cover photo'); im = Image.open(io.BytesIO(cov.image.blob)).convert('RGB'); w, h = im.size
    import cv2
    bgr = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR); g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    x0_, y0_, x1_, y1_ = 1630, 1140, 1885, 1245   # engraved 'DK ENGINEER'S' on the spanner
    reg = g[y0_:y1_, x0_:x1_].astype(np.int32); med = cv2.medianBlur(g, 25)[y0_:y1_, x0_:x1_].astype(np.int32)
    mk = cv2.dilate(((med - reg) > 28).astype(np.uint8) * 255, np.ones((5, 5), np.uint8)); full = np.zeros(g.shape, np.uint8); full[y0_:y1_, x0_:x1_] = mk
    im = Image.fromarray(cv2.cvtColor(cv2.inpaint(bgr, full, 5, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB))
    ImageDraw = __import__('PIL.ImageDraw', fromlist=['x']); d = ImageDraw.Draw(im)
    d.rectangle([int(w * .03), int(h * .905), int(w * .97), int(h * .995)], fill=(1, 33, 82))
    set_pic(s, cov, im, (cov.left, cov.top, cov.width, cov.height), fit=False)
    lg = shape_by(s, 'Logo')
    set_pic(s, lg, f'{TMP}/slogo.png', (int(4.6 * CM), int(0.6 * CM), int(11.8 * CM), int(6.6 * CM)))
    pill = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, int(4.0 * CM), int(8.2 * CM), int(13.0 * CM), int(0.85 * CM)); pill.adjustments[0] = 0.5
    pill.fill.solid(); pill.fill.fore_color.rgb = NAVY; pill.line.fill.background(); pill.shadow.inherit = False
    tf = pill.text_frame; tf.margin_top = tf.margin_bottom = 0; p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = CO['desc']; r.font.name = FONT; r.font.size = Pt(12); r.font.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
    def cover_row(items, y, pt):
        gap, ic = int(0.9 * CM), int(0.5 * CM)
        while True:
            ws = [text_w(t, pt, b_) for _, t, b_ in items]; tot = sum(ws) + len(items) * (ic + int(0.2 * CM)) + (len(items) - 1) * gap
            if tot < 19.2 * CM or pt < 7: break
            pt -= 0.25
        x = (prs.slide_width - tot) // 2
        for (icn, t, b_), w_ in zip(items, ws):
            icon_pic(s, icn, 'white', x, y + int(0.04 * CM), ic)
            add_text(s, x + ic + int(0.2 * CM), y, w_ + int(0.1 * CM), int(0.6 * CM), [(t, {'size': pt, 'color': RGBColor(255, 255, 255), 'bold': b_})], anchor=MSO_ANCHOR.MIDDLE, name='Cover contact')
            x += ic + int(0.2 * CM) + w_ + gap
    cover_row([('user', CO['owner'], True), ('phone', CO['phone'], False), ('mail', CO['email'], False)], int(27.95 * CM), 10)
    cover_row([('web', CO['web'], False), ('pin', CO['addr'], False)], int(28.8 * CM), 9)
    # same small corner radius everywhere
    for sl in S:
        for sh in sl.shapes:
            if sh.shape_type == 1:
                try:
                    if sh.auto_shape_type == 5:
                        m_ = min(sh.width, sh.height); sh.adjustments[0] = min(sh.adjustments[0], 0.14 * CM / m_)
                except Exception: pass
    brand_pass(prs)
    prs.save(OUT); print('saved', OUT)
if __name__ == '__main__':
    build()
