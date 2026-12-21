"""Rebuild the brother's flattened Word catalogue as a clean, editable, brand-kit PPTX (A4, Montserrat, brand grid).
Needs /tmp/bro/model.json, items.json, texts.json and /tmp/bro/x (unzipped docx) -- see references/brother-catalogue/.
Run: python3 bro_rebuild.py  -> /tmp/bro/out/metrix-catalogue-v5-7-review.pptx"""
import os, sys, json
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dk_rebrand as D
from dk_rebrand import *
BLEED = bool(os.environ.get('BLEED')); BL = 3; PHOTOFIX = bool(os.environ.get('PHOTOFIX'))
SRCD = os.environ.get('BRO', '/tmp/bro'); OUTF = SRCD + '/out/metrix-catalogue-v5-7-review' + ('-photo-test' if PHOTOFIX else '') + ('-print' if BLEED else '') + '.pptx'; os.makedirs(SRCD + '/out', exist_ok=True)
M = 36000
def mm(v): return int(v * M)
MODEL = json.load(open(SRCD + '/model.json')); I = json.load(open(SRCD + '/items.json')); T = json.load(open(SRCD + '/texts.json'))
G7 = RGBColor(0x30, 0x33, 0x3A); STEEL = RGBColor(0xC9, 0xD3, 0xE6); LABEL = RGBColor(0x4B, 0x50, 0x5A); MIST = RGBColor(0xEA, 0xF2, 0xFF); WHITE = RGBColor(255, 255, 255)
MX = 12; CW = 186; PW = 210; PH = 297
def L(o): return ''.join(r['t'] for r in o['runs'])

_cache = {}
CROP_BOTTOM = {}   # file -> fraction of height to cut (lettering etc.)
def img(f, mx=2400):
    import numpy as np
    p = f'{SRCD}/img/t_{f.replace("/", "_")}'
    if not p.lower().endswith('.png'): p += '.png'
    if not os.path.exists(p):
        im = Image.open(f if f.startswith('/') else f'{SRCD}/x/word/{f}').convert('RGBA')
        if f in CROP_BOTTOM: im = im.crop((0, 0, im.size[0], int(im.size[1] * (1 - CROP_BOTTOM[f]))))
        a = np.array(im); rgb = a[..., :3].astype(int); op = a[..., 3] > 20
        ink = op & (rgb.min(axis=2) < 238)
        if im.size[0] < 1200 and ink.mean() < 0.55 and ink.any():      # product on white/transparent: trim to the product
            ys, xs = np.where(ink); w, h = im.size
            padx, pady = int(0.04 * w), int(0.04 * h)
            box = (max(0, xs.min() - padx), max(0, ys.min() - pady), min(w, xs.max() + padx), min(h, ys.max() + pady))
            im = im.crop(box)
        im.thumbnail((mx, mx)); im.save(p)
    return p

def fit(s, path, x, y, w, h):
    im = Image.open(path); sc = min(w / im.size[0], h / im.size[1]); iw, ih = im.size[0] * sc, im.size[1] * sc
    return s.shapes.add_picture(path, mm(x + (w - iw) / 2), mm(y + (h - ih) / 2), mm(iw), mm(ih))

def rect(s, x, y, w, h, fill=WHITE, line=None, r=0, name=None):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE, mm(x), mm(y), mm(w), mm(h))
    if r: sh.adjustments[0] = min(0.5, r / min(w, h))
    if fill is None: sh.fill.background()
    else: sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line is not None: sh.line.color.rgb = line; sh.line.width = Pt(0.5)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    st = sh._element.find(qn('p:style'))
    if st is not None: sh._element.remove(st)
    if name: sh.name = name
    return sh

def poly(s, pts, fill):
    fb = s.shapes.build_freeform(mm(pts[0][0]), mm(pts[0][1]))
    fb.add_line_segments([(mm(a), mm(b)) for a, b in pts[1:]], close=True)
    sh = fb.convert_to_shape(); sh.fill.solid(); sh.fill.fore_color.rgb = fill; sh.line.fill.background(); sh.shadow.inherit = False; return sh

def txt(s, x, y, w, h, t, size=7, color=G7, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None, ls=None, link=None):
    tb = add_text(s, mm(x), mm(y), mm(w), mm(h), [(t, {})], size=size, color=color, bold=bold, align=align, anchor=anchor, name=name)
    if ls: tb.text_frame.paragraphs[0].line_spacing = ls
    if link: tb.click_action.hyperlink.address = link
    return tb

def over(s, x, y, w, t, color=BLUE, align=PP_ALIGN.LEFT):
    tb = txt(s, x, y, w, 3, t.upper(), 6.5, color, True, align)
    for r in tb.text_frame.paragraphs[0].runs: r._r.get_or_add_rPr().set('spc', '90')
    return tb

WEB = 'https://' + CO['web']; TEL = 'tel:+916352471043'; MAIL = 'mailto:' + CO['email']
WA = 'https://wa.me/916352471043'
def link_for(ic):
    return {'phone': WA, 'mail': MAIL, 'web': WEB}.get(ic)

def new_slide(prs): return prs.slides.add_slide(prs.slide_layouts[6])

def tw(t, pt): return D._FB.getlength(t) * pt / 100 * 0.3528

def header(s, n):
    s.shapes.add_picture(f'{D.TMP}/hlogo.png', mm(MX), mm(8), height=mm(12.5)).name = 'Logo'
    items = [('user', CO['owner']), ('phone', CO['phone']), ('mail', CO['email'])]
    xr = PW - MX
    for k, (ic, t) in enumerate(items):
        y = 7.5 + k * 5; w = tw(t, 8)
        txt(s, xr - w - 2, y, w + 2, 4.4, t, 8, NAVY, True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE, 'Header contact', link=link_for(ic))
        icon_pic(s, ic, 'blue', mm(xr - w - 1.4 - 4), mm(y + 0.2), mm(4))
    rect(s, MX, 23.5, CW, 0.3, STEEL, name='Header rule')
    footer(s, n)

def footer(s, n):
    rect(s, -BL if BLEED else 0, 286.5, PW + (2 * BL if BLEED else 0), 10.5 + (BL if BLEED else 0), NAVY, name='Footer band')
    cy = 290.6
    icon_pic(s, 'web', 'white', mm(MX), mm(cy - 2), mm(4))
    txt(s, MX + 5.4, cy - 3, 70, 6, CO['web'], 8, WHITE, True, PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, 'Footer web', link=WEB)
    txt(s, PW / 2 - 10, cy - 3, 20, 6, f'{n:02d}', 8, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 'Page number')
    g = 'GSTIN ' + CO['gstin']; gw = tw(g, 8)
    txt(s, PW - MX - gw - 2, cy - 3, gw + 2, 6, g, 8, WHITE, True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE, 'Footer GSTIN')
    icon_pic(s, 'gst', 'white', mm(PW - MX - gw - 1.4 - 4), mm(cy - 2), mm(4))

def h1(s, t, y=29, size=17):
    txt(s, MX, y, CW, 9, t, size, NAVY, True, name='Page title')
    rect(s, MX, y + 8.2, 14, 0.8, BLUE, name='Title accent')

def logos_row(s, brands, x, y, h=7, w=16, gap=2, right=False):
    n = len(brands); x0 = x - (n * w + (n - 1) * gap) if right else x
    for i, b in enumerate(brands):
        add_logo(s, b, mm(x0 + i * (w + gap)), mm(y), mm(w), mm(h), pad=mm(0.8), fill=WHITE, line=STEEL)

def nlines(label, width, pt=6.5):
    words = fixname(label).split(); lines = 1; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tw(t, pt) <= width - 1.2 or not cur: cur = t
        else: lines += 1; cur = w
    return lines

def row_labs(tl, cols, cwid, gap, pt=6.5):
    tw_ = (cwid - gap * (cols - 1)) / cols; rows = (len(tl) + cols - 1) // cols
    return [0.9 + 2.9 * max(nlines(t['label'], tw_ + 1, pt) for t in tl[r * cols:(r + 1) * cols]) for r in range(rows)]

def tiles(s, tl, x, y, cw, cols, th, gap, lab_h, lsize, lab_rows=None):
    """tl = list of dict(label,file). returns y after."""
    tw = (cw - gap * (cols - 1)) / cols
    lr = lab_rows or [lab_h] * ((len(tl) + cols - 1) // cols)
    for i, t in enumerate(tl):
        c, r = i % cols, i // cols; tx = x + c * (tw + gap); ty = y + sum(th + lr[k] + gap for k in range(r)); lab_h = lr[r]
        rect(s, tx, ty, tw, th, WHITE, STEEL, r=1.2, name='Tile')
        if t.get('file'): fit(s, img(t['file']), tx + 1, ty + 1, tw - 2, th - 2).name = 'Product ' + t['label']
        txt(s, tx - 0.5, ty + th + 0.8, tw + 1, lab_h, fixname(t['label']), lsize, LABEL, True, PP_ALIGN.CENTER, name='Label')
    return y + sum(th + l + gap for l in lr) - gap

BR = {'hoses': ['Parker', 'Dunlop', 'RealOn', 'Polyhose'], 'pipes': ['Astral', 'APL Apollo', 'Finolex'], 'valves': ['Kranti', 'Racer', 'L&T Valves'],
      'pneumatic': ['Festo', 'Janatics', 'SMC', 'Indfos'], 'hydraulic': ['Parker', 'Polyhose', 'Janatics', 'Indfos'], 'rubber': ['Parker', 'Dunlop', 'Champion', 'SKF'],
      'gaskets': ['Champion', 'Parker', 'Fenner'], 'ptfe': ['Parker', 'Polyhose', 'Champion', 'Fenner'], 'fasteners': ['Unbrako', 'Stanley', 'Bosch'],
      'bearings': ['SKF', 'Rathi', 'Fenner'], 'power': ['SKF', 'Rathi', 'Fenner'], 'lifting': ['Usha Martin', 'Indef', 'Karam'], 'castors': ['Dunlop', 'Fenner', 'Rathi'],
      'hand': ['Stanley', 'Norton', 'CUMI'], 'powert': ['Bosch', 'Hitachi', 'Chicago Pneumatic'], 'air': ['Chicago Pneumatic', 'Bosch', 'Hitachi'], 'cutting': ['Addison', 'JK Files', 'Totem'],
      'abr': ['Norton', 'CUMI', 'Bosch'], 'welding': ['Ador', 'Superon', 'ESAB', 'Mangalam'], 'safety': ['Karam', 'ESAB', 'Stanley'], 'measuring': ['Mitutoyo', 'Baumer', 'Stanley', 'Bosch'],
      'lube': ['SKF', 'Parker', 'Chicago Pneumatic']}
KEY = [('hose', 'hoses'), ('pipes', 'pipes'), ('valves', 'valves'), ('pneumatic', 'pneumatic'), ('hydraulic', 'hydraulic'), ('rubber', 'rubber'), ('gasket', 'gaskets'), ('ptfe', 'ptfe'),
       ('fasteners', 'fasteners'), ('bearings', 'bearings'), ('power transmission', 'power'), ('lifting', 'lifting'), ('castor', 'castors'), ('hand tools', 'hand'), ('power tools', 'powert'),
       ('air tools', 'air'), ('cutting', 'cutting'), ('abrasives', 'abr'), ('welding', 'welding'), ('safety', 'safety'), ('measuring', 'measuring'), ('lubricants', 'lube')]
def brands_for(title):
    t = title.lower()
    for k, v in KEY:
        if k in t: return BR[v]
    return []

RENAME = {'Hydraulic hose assemblies': 'Hydraulic hoses', 'Allen cap screws': 'Socket head cap screws', 'Deep groove ball': 'Deep groove ball bearing', 'Cylindrical roller': 'Cylindrical roller bearing',
 'Taper roller': 'Tapered roller bearing', 'Spherical roller': 'Spherical roller bearing', 'Pillow block': 'Pillow block bearing unit', 'Taper lock bushes': 'Taper-lock bushes',
 'Coupling spider': 'Jaw coupling spider', 'Chain block': 'Manual chain pulley block', 'Heavy duty castor': 'Heavy-duty castor', 'Brake castor': 'Castor with brake',
 'Twin wheel castor': 'Twin-wheel castor', 'Open end spanners': 'Open-end spanners', 'Fiber discs': 'Fibre discs', 'Welding holder': 'Electrode holder', 'Earth clamp': 'Welding earth clamp',
 'Ceramic nozzles': 'TIG ceramic nozzles', 'Ear plugs': 'Earplugs', 'Ear muffs': 'Earmuffs', 'Safety harness': 'Full-body safety harness', 'Lubricant oil': 'Lubricating oil',
 'Red thread locker': 'Red threadlocker', 'Blue thread locker': 'Blue threadlocker', 'Ferrule fittings': 'Hose ferrules', 'SS 304 / 316 pipes': 'SS 304 / 316 pipes & tubes',
 'Fall arrestor': 'Fall arrester'}
def fixname(t):
    t = ' '.join(t.replace('\n', ' ').split())
    return RENAME.get(t, t.replace('arrestor', 'arrester'))
TITLE_FIX = {'Castor & Industrial Wheels': 'Castors, Wheels & Material Handling', 'Lifting & Rigging': 'Lifting & Rigging Equipment', 'Air Tools': 'Air Tools & Accessories'}

DKP = ROOT + '/references/dk-engineers/extracted-pictures/'
PHOTO_SWAP = {'Hammer': ('s07_27', 0), 'Slideway oil': ('s09_46', 0), 'Temperature gauge': ('s09_74', 0.15)}
def dk_file(k):
    import glob
    return glob.glob(DKP + k + '.*')[0]

def adjust_model():
    if PHOTOFIX:
        for d in MODEL.values():
            for sc in d['secs']:
                for t in sc['tiles']:
                    k = ' '.join(t['label'].split())
                    if k in PHOTO_SWAP:
                        f = dk_file(PHOTO_SWAP[k][0]); t['file'] = f
                        if PHOTO_SWAP[k][1]: CROP_BOTTOM[f] = PHOTO_SWAP[k][1]
    def sec(pg, name): return [c for c in MODEL[str(pg)]['secs'] if c['title'].startswith(name)][0]
    h = sec(2, 'Hoses'); h['add'] = [a for a in h['add'] if a.strip() != 'SS corrugated hose'] + ['Camlock couplings']
    pn = sec(2, 'Pneumatic'); pn['add'] = [a for a in pn['add'] if 'Camlock' not in a]
    pp = sec(2, 'Pipes'); out = []
    for a in pp['add']: out += ['Hex nipples', 'Hose nipples'] if a.strip().lower() == 'hex and hose nipples' else [a]
    pp['add'] = out
    hy = sec(3, 'Hydraulic'); hy['add'] = [a for a in hy['add'] if 'gauge' not in a.lower()]
    MODEL['3']['title'] = 'HYDRAULICS, SEALING, RUBBER & PTFE'
    MV = {'Hoses': (['Blue industrial hose', 'Red industrial hose'], ['Blue / red industrial hose'], None),
          'Pipes': (['Elbow', 'Tee'], ['Elbows and tees'], None),
          'Valves': (['Y-strainer', 'Pneumatic actuated valve'], ['Y-strainers', 'Pneumatic actuated valves', 'Float valves'], None),
          'Pneumatic': (['Solenoid valve', 'Air preparation unit'], ['Air preparation units'], None),
          'Hydraulic': (['Hose assemblies', 'Pressure gauge'], ['Hydraulic hose assemblies', 'Hydraulic power packs', 'Hand pumps', 'Hydraulic accumulators'], 'CS, SS, brass, alloy steel, aluminium'),
          'Rubber': (['Rubber bellows', 'Moulded rubber parts'], ['Rubber bellows', 'Moulded rubber parts'], None),
          'Gaskets': (['Square gasket', 'Square ring gasket'], ['Square gaskets', 'Square ring gaskets'], 'Compressed fibre, rubber, graphite, PTFE, metal (SS / CS)'),
          'PTFE': (['PTFE sticks', 'Filled PTFE rod'], ['PTFE sticks', 'Filled PTFE rods'], 'Virgin PTFE, glass-filled, carbon-filled, bronze-filled, graphite-filled')}
    for pg in ('2', '3'):
        for sc in MODEL[pg]['secs']:
            for k, (rm, ad, mat) in MV.items():
                if sc['title'].startswith(k):
                    sc['tiles'] = [t for t in sc['tiles'] if ' '.join(t['label'].split()) not in rm]
                    assert len(sc['tiles']) == 10, (k, len(sc['tiles']))
                    sc['add'] = sc['add'] + [a for a in ad if a not in sc['add']]
                    if mat: sc['mat'] = mat
    BR['pipes'] = ['Finolex', 'Astral', 'APL Apollo']
    CROP_BOTTOM.update({f: 0.36 for sc in MODEL['6']['secs'] for t in sc['tiles'] if ' '.join(t['label'].split()) == 'Digital temperature gauge' for f in [t['file']]})

def page_two_col(prs, pg, n):
    s = new_slide(prs); d = MODEL[str(pg)]; header(s, n); h1(s, d['title'])
    y0 = 43; colw = 90; gx = CW - 2 * colw; secs = d['secs']
    SH = 116; cols = 5; lr = [min(6.7, max(row_labs(sc['tiles'], cols, colw, 1.6)[r] for sc in secs)) for r in range(2)]; nr = max((len(sc['add']) + 1) // 2 for sc in secs)
    TH = min(17.5, (113.5 - (9 + sum(lr) + 1.6 + 4.5 + 4.2 + nr * 3.4 + 4 + 13 + 4 + 8.4)) / 2); SH = 113.5 + 3.5; print('TH', TH, lr, nr)
    for k, sc in enumerate(secs):
        x = MX + (k % 2) * (colw + gx); y = y0 + (k // 2) * (SH + 6)
        txt(s, x, y, colw, 6, sc['title'], 11, NAVY, True, name='Section title'); rect(s, x, y + 6.3, colw, 0.25, STEEL)
        yt = tiles(s, sc["tiles"], x, y + 9, colw, cols, TH, 1.6, 0, 6.5, lab_rows=lr)
        ya = yt + 4.5
        add = sc['add']
        if add: over(s, x, ya, colw, 'Additional products')
        add = sc['add']; half = (len(add) + 1) // 2
        for j, a in enumerate(add):
            c, r = divmod(j, half) if half else (0, 0)
            txt(s, x + c * 45, ya + 4.2 + r * 3.4, 44, 3.4, '• ' + a, 7, G7, True, name='Additional product')
        ym = ya + 4.2 + nr * 3.4 + 4
        over(s, x, ym, colw, 'Materials'); txt(s, x, ym + 4, colw, 6.5, sc['mat'], 7, G7, True, name='Materials')
        yb = ym + 13; over(s, x, yb, colw, 'Brands we supply'); logos_row(s, brands_for(sc['title']), x, yb + 4, 8.4, 19.5, 2)
    txt(s, MX, 281.5, CW, 4, 'Product images are for illustration. Actual products, specifications, brands and models may vary with requirement and availability.', 6.5, G7, name='Note')
    return s

def page_full(prs, pg, n):
    s = new_slide(prs); d = MODEL[str(pg)]; header(s, n); h1(s, d['title'])
    secs = d['secs']; y0 = 43; k = len(secs); end = 278.3; G = 3.5; RG = 1.8
    lab1 = [max(row_labs(sc['tiles'], 6, CW, 1.8)[r] for sc in secs) for r in range(2)]; labs = [lab1 for sc in secs]
    th = min((end - y0 + G - sum(9.2 + sum(l) + RG + G for l in labs)) / (2 * k), 19)
    y = y0
    for sc, lr in zip(secs, labs):
        txt(s, MX, y, 110, 6, TITLE_FIX.get(sc['title'], sc['title']), 11, NAVY, True, name='Section title')
        bl = brands_for(sc['title'])
        if bl: logos_row(s, bl, PW - MX, y - 0.3, 6.4, 15, 2, right=True)
        rect(s, MX, y + 6.8, CW, 0.25, STEEL)
        tiles(s, sc['tiles'], MX, y + 9.2, CW, 6, th, 1.8, 0, 6.5, lab_rows=lr)
        y += 9.2 + 2 * th + sum(lr) + RG + G
    txt(s, MX, 281.5, CW, 4, 'Product images are for illustration. Actual products, specifications, brands and models may vary with requirement and availability.', 6.5, G7, name='Note')
    return s

def make_promises_png():
    from PIL import ImageDraw, ImageFont
    W, H = 2362, 189; im = Image.new('RGBA', (W, H), (255, 255, 255, 0)); d = ImageDraw.Draw(im)
    fb = ImageFont.truetype(os.path.expanduser('~/.fonts/Montserrat-Bold.ttf'), 40)
    items = [('Quality\nProducts', 'award'), ('Established\nBrands', 'star'), ('Reliable\nSupply', 'truck'), ('Customer\nSatisfaction', 'hand')]
    cw = W / 4
    for i, (t, ic) in enumerate(items):
        x0 = i * cw + 16; cy = H // 2; r = 54
        d.ellipse([x0, cy - r, x0 + 2 * r, cy + r], outline=(0, 123, 255, 255), width=6)
        g = Image.open(ROOT + f'/catalog/assets/icons/promises/{ic}-navy.png').convert('RGBA').resize((70, 70), Image.LANCZOS)
        im.paste(g, (int(x0 + r - 35), int(cy - 35)), g)
        d.multiline_text((x0 + 2 * r + 16, cy - 47), t, font=fb, fill=(10, 45, 107, 255), spacing=6)
        if i: d.line([(i * cw - 6, cy - 55), (i * cw - 6, cy + 55)], fill=(201, 211, 230, 255), width=3)
    p = f'{D.TMP}/promises.png'; im.save(p); return p

def strip(s, y):
    s.shapes.add_picture(make_promises_png(), mm(MX), mm(y), mm(CW), mm(CW * 189 / 2362)).name = 'Four promises'

def cover(prs):
    s = new_slide(prs)
    if BLEED:
        poly(s, [(146.1, -3), (213, -3), (213, 48.3)], NAVY); poly(s, [(185.25, -3), (213, -3), (213, 27.3)], BLUE)
    else:
        poly(s, [(150, 0), (210, 0), (210, 46)], NAVY); poly(s, [(188, 0), (210, 0), (210, 24)], BLUE)
    s.shapes.add_picture(f'{D.TMP}/hlogo.png', mm(MX), mm(15), height=mm(26)).name = 'Logo'
    txt(s, MX, 49, 170, 20, 'Industrial Hardware Supplies &\nEngineering Solutions', 20, NAVY, True, name='Cover title', ls=1.1)
    pc = txt(s, MX, 72, 170, 7, 'PRODUCT CATALOGUE', 14, BLUE, True, name='Product catalogue')
    for r_ in pc.text_frame.paragraphs[0].runs: r_._r.get_or_add_rPr().set('spc', '200')
    f = [i for i in I if i['page'] == 0 and i['file'] and 'image2' in i['file']][0]
    if BLEED: s.shapes.add_picture(img(f['file'], 2400), mm(-3), mm(88 - 1.886), mm(216), mm(135.77)).name = 'Cover products'
    else: s.shapes.add_picture(img(f['file'], 2400), 0, mm(88), mm(PW), mm(132)).name = 'Cover products'
    strip(s, 223)
    rect(s, -BL if BLEED else 0, 240, PW + (2 * BL if BLEED else 0), 57 + (BL if BLEED else 0), NAVY, name='Contact band')
    rows = [('user', 'CONTACT', CO['owner']), ('phone', 'PHONE', CO['phone']), ('mail', 'EMAIL', CO['email']), ('web', 'WEB', CO['web']), ('gst', 'GSTIN', CO['gstin']),
            ('pin', 'ADDRESS', 'Shop No. 202, 2nd Floor, R.B. House, Khatri Pole,\nOpp. Pada Pole, Gandhi Road, Ahmedabad – 380001, Gujarat, India.')]
    y = 245.5
    for ic, lab, val in rows:
        lines = val.count('\n') + 1
        icon_pic(s, ic, 'white', mm(MX), mm(y + 0.2), mm(4.8)); txt(s, MX + 7.5, y, 24, 5.5, lab, 10, STEEL, True, name=lab.title() + ' label'); txt(s, MX + 32, y, 150, 5.5 * lines, val, 10, WHITE, True, name=lab.title(), link=link_for(ic))
        y += 7.0 if lines == 1 else 12
    return s

def about(prs, n):
    s = new_slide(prs); header(s, n)
    txt(s, MX, 29, 90, 10, 'ABOUT US', 17, NAVY, True, name='Page title'); rect(s, MX, 37.2, 14, 0.8, BLUE)
    txt(s, MX, 43, 88, 34, 'Metrix Enterprises is an Ahmedabad-based supplier of industrial products. We serve factories, manufacturing units, workshops and contractors, sourcing hoses, pipes, valves, fasteners, bearings, tools, safety and maintenance supplies from established manufacturers and suppliers. Share your purchase list (BOQ), drawing, sample or specification, and we reply with a clear quotation.', 9, G7, True, name='About text', ls=1.3)
    over(s, 108, 29.5, 90, 'Selected brands we supply', NAVY)
    for i, b in enumerate(WALL):
        c, r = i % 5, i // 5; add_logo(s, b, mm(108 + c * 18.1), mm(35 + r * 10.2), mm(16.4), mm(8.6), pad=mm(0.8), fill=WHITE, line=STEEL)
    txt(s, 108, 76.5, 90, 7, 'Products sourced from established manufacturers and suppliers, subject to availability.', 6.5, G7, name='Brand note')
    over(s, MX, 90, 90, 'How we work', NAVY)
    steps = [('Share your purchase list (BOQ)', 'Send a list, drawing or sample'), ('Get a clear quote', 'Brand, size and price in writing'), ('Confirm your order', 'We source products as per approved specifications.'), ('Receive supply', 'We arrange the supply')]
    sw = (CW - 3 * 4) / 4
    for i, (t, sub) in enumerate(steps):
        x = MX + i * (sw + 4); rect(s, x, 94, sw, 19, MIST, r=2, name='Step card')
        rect(s, x + 3, 97, 7, 7, NAVY, r=3.5, name='Step number'); txt(s, x + 3, 97, 7, 7, str(i + 1), 9, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 'Step no.')
        txt(s, x + 12, 96.4, sw - 14, 8, t, 8, NAVY, True, anchor=MSO_ANCHOR.MIDDLE)
        txt(s, x + 3, 105.6, sw - 6, 6.5, sub, 6.5, G7, True, ls=1.1)
    txt(s, MX, 121, CW, 8, 'OUR PRODUCT RANGE', 14, NAVY, True, name='Section title')
    txt(s, MX, 129, CW, 4, 'Available in various sizes, materials and specifications as per requirement.', 7, G7, True)
    labs = ['Industrial hoses & accessories', 'Pipes & pipe fittings', 'Valves & flow control', 'Pneumatic products & components', 'Fasteners & fixings', 'Gaskets, seals & jointing solutions', 'Bearings & linear motion', 'Lifting & rigging equipment',
            'Hand tools & sets', 'Welding products & consumables', 'Power tools', 'Air tools', 'Castors, wheels & material handling', 'Safety products & PPE', 'Lubricants & maintenance products', 'Measuring instruments & gauges',
            'Power transmission', 'Hydraulic components', 'Cutting tools', 'Rubber & PTFE products']
    ims = sorted([i for i in I if i['page'] == 1 and 110 < i['y'] < 230 and i['name'].startswith('Product')], key=lambda i: (round(i['y'] / 25), i['x']))
    assert len(ims) == 20, len(ims)
    tl = [dict(label=l, file=i['file']) for l, i in zip(labs, ims)]
    tiles(s, tl, MX, 134, CW, 5, 18.5, 3.6, 6.5, 7, lab_rows=[6.9] * 4)
    txt(s, MX, 251, CW, 8, 'INDUSTRIES WE SERVE', 14, NAVY, True, name='Section title')
    inds = ['Chemical', 'Pharmaceutical', 'Food & Dairy', 'Engineering', 'Manufacturing', 'Fabrication', 'Construction', 'Maintenance']
    for i, t in enumerate(inds):
        c, r = i % 4, i // 4; x = MX + c * 47; y = 262 + r * 9.5
        rect(s, x, y + 1.2, 2.2, 2.2, BLUE, name='Marker'); txt(s, x + 4, y, 40, 4.6, t, 8, NAVY, True, anchor=MSO_ANCHOR.MIDDLE, name='Industry')
    return s

def contact(prs, n):
    s = new_slide(prs); header(s, n)
    txt(s, MX, 29, CW, 18, 'OTHER INDUSTRIAL PRODUCTS\nAVAILABLE ON REQUEST', 17, NAVY, True, name='Page title', ls=1.05); rect(s, MX, 44.2, 14, 0.8, BLUE)
    txt(s, MX, 48.5, CW, 5, 'Specialised, customised and hard-to-find products as per your requirements.', 9, G7, True)
    ims = sorted([i for i in I if i['page'] == 7 and i['name'].startswith('Product') and i['w'] < 43], key=lambda i: (round(i['y'] / 30), i['x']))
    cards = [('Machined parts', 'Sourced to your drawing'), ('Special fasteners', 'Non-standard hardware'), ('Pipe fittings & flanges', 'Special sizes and fittings'), ('Gaskets & sealing', 'Custom sealing solutions'),
             ('Special hoses', 'Custom hose assemblies'), ('Industrial spare parts', 'Pump and machine spares'), ('Machine components', 'Linear motion and accessories'), ('MRO consumables', 'Maintenance supplies')]
    cw = (CW - 3 * 4) / 4
    for i, ((a, b), im) in enumerate(zip(cards, ims)):
        c, r = i % 4, i // 4; x = MX + c * (cw + 4); y = 62 + r * 42
        rect(s, x, y, cw, 38, WHITE, STEEL, r=2, name='Card'); fit(s, img(im['file']), x + 1.5, y + 1.5, cw - 3, 22).name = 'Card image'
        txt(s, x + 2.5, y + 25.5, cw - 5, 4, a, 9, NAVY, True); txt(s, x + 2.5, y + 30.5, cw - 5, 4, b, 7, G7, True)
    rect(s, MX, 148, CW, 25, NAVY, r=2, name='Banner')
    txt(s, MX + 6, 152, CW - 12, 8, 'Need an industrial product quotation?', 14, WHITE, True)
    txt(s, MX + 6, 161, CW - 12, 10, 'Share your purchase list (BOQ), drawing, sample or technical specification with us.\nWe review your requirement and send a quotation based on specification, brand and availability.', 9, WHITE, True, ls=1.3)
    txt(s, MX, 181, 80, 8, 'CONTACT US', 14, NAVY, True, name='Section title')
    rows = [('user', 'CONTACT PERSON', CO['owner']), ('phone', 'PHONE / WHATSAPP', CO['phone']), ('mail', 'EMAIL', CO['email']), ('web', 'WEBSITE', CO['web']), ('gst', 'GSTIN', CO['gstin']),
            ('pin', 'ADDRESS', 'Shop No. 202, 2nd Floor, R.B. House, Khatri Pole,\nOpp. Pada Pole, Gandhi Road, Ahmedabad – 380001, Gujarat, India.')]
    y = 190.5
    for ic, lab, v in rows:
        over(s, MX + 7, y, 90, lab, BLUE); lines = v.count('\n') + 1
        icon_pic(s, ic, 'blue', mm(MX), mm(y + 3.8), mm(4.6))
        txt(s, MX + 7, y + 3.6, 135, 5 * lines, v, 10, NAVY, True, link=link_for(ic)); rect(s, MX + 7, y + 3.6 + 5.2 * lines + 0.4, 122, 0.2, STEEL)
        y += 5.2 * lines + 6.9
    import qrcode
    from urllib.parse import quote
    q = qrcode.QRCode(border=1, box_size=20, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(WA + '?text=' + quote('Hello Metrix Enterprises, I would like a quotation for the following products:')); q.make(fit=True)
    q.make_image(fill_color='#0A2D6B', back_color='white').save(f'{D.TMP}/qr2.png')
    qp = s.shapes.add_picture(f'{D.TMP}/qr2.png', mm(148), mm(192), mm(44), mm(44)); qp.name = 'WhatsApp QR'; qp.click_action.hyperlink.address = WA
    txt(s, 148, 237.5, 44, 8, 'Scan to send your purchase list on WhatsApp', 7, G7, False, PP_ALIGN.CENTER)
    strip(s, 269.5)
    return s

def build():
    adjust_model()
    prs = Presentation(); prs.slide_width = mm(PW); prs.slide_height = mm(PH)
    cover(prs); about(prs, 2)
    page_two_col(prs, 2, 3); page_two_col(prs, 3, 4)
    for k, pg in enumerate((4, 5, 6)): page_full(prs, pg, 5 + k)
    contact(prs, 8)
    cp = prs.core_properties; cp.title = 'Metrix Enterprises – Product Catalogue'; cp.author = 'Metrix Enterprises'; cp.subject = 'Industrial Hardware Supplies & Engineering Solutions'
    if BLEED:
        for sl in prs.slides:
            for sh in sl.shapes: sh.left += mm(BL); sh.top += mm(BL)
        prs.slide_width = mm(PW + 2 * BL); prs.slide_height = mm(PH + 2 * BL)
    prs.save(OUTF); print('saved', OUTF)
if __name__ == '__main__': build()
