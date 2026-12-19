"""Rebuild the brother's flattened Word catalogue as a clean, editable, brand-kit PPTX (A4, Montserrat, brand grid).
Needs /tmp/bro/model.json, items.json, texts.json and /tmp/bro/x (unzipped docx) -- see references/brother-catalogue/.
Run: python3 bro_rebuild.py  -> /tmp/bro/out/metrix-catalogue-v5-5.pptx"""
import os, sys, json
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import dk_rebrand as D
from dk_rebrand import *
SRCD = os.environ.get('BRO', '/tmp/bro'); OUTF = SRCD + '/out/metrix-catalogue-v5-5.pptx'; os.makedirs(SRCD + '/out', exist_ok=True)
M = 36000
def mm(v): return int(v * M)
MODEL = json.load(open(SRCD + '/model.json')); I = json.load(open(SRCD + '/items.json')); T = json.load(open(SRCD + '/texts.json'))
G7 = RGBColor(0x30, 0x33, 0x3A); STEEL = RGBColor(0xC9, 0xD3, 0xE6); LABEL = RGBColor(0x4B, 0x50, 0x5A); MIST = RGBColor(0xEA, 0xF2, 0xFF); WHITE = RGBColor(255, 255, 255)
MX = 12; CW = 186; PW = 210; PH = 297
def L(o): return ''.join(r['t'] for r in o['runs'])

_cache = {}
def img(f, mx=560):
    p = f'{SRCD}/img/{f.replace("/", "_")}'
    if not os.path.exists(p):
        im = Image.open(f'{SRCD}/x/word/{f}'); im.thumbnail((mx, mx)); im.save(p)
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
    rect(s, 0, 289, PW, 8, NAVY, name='Footer band')
    icon_pic(s, 'web', 'white', mm(MX), mm(291), mm(4))
    txt(s, MX + 5.4, 289, 70, 8, CO['web'], 8, WHITE, True, PP_ALIGN.LEFT, MSO_ANCHOR.MIDDLE, 'Footer web', link=WEB)
    txt(s, PW / 2 - 10, 289, 20, 8, f'{n:02d}', 8, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 'Page number')
    g = 'GSTIN ' + CO['gstin']; gw = tw(g, 8)
    txt(s, PW - MX - gw - 2, 289, gw + 2, 8, g, 8, WHITE, True, PP_ALIGN.RIGHT, MSO_ANCHOR.MIDDLE, 'Footer GSTIN')
    icon_pic(s, 'gst', 'white', mm(PW - MX - gw - 1.4 - 4), mm(291), mm(4))

def h1(s, t, y=29, size=20):
    txt(s, MX, y, CW, 9, t, size, NAVY, True, name='Page title')
    rect(s, MX, y + 9.2, 14, 0.8, BLUE, name='Title accent')

def logos_row(s, brands, x, y, h=7, w=16, gap=2, right=False):
    n = len(brands); x0 = x - (n * w + (n - 1) * gap) if right else x
    for i, b in enumerate(brands):
        add_logo(s, b, mm(x0 + i * (w + gap)), mm(y), mm(w), mm(h), pad=mm(0.8), fill=WHITE, line=STEEL)

def tiles(s, tl, x, y, cw, cols, th, gap, lab_h, lsize):
    """tl = list of dict(label,file). returns y after."""
    tw = (cw - gap * (cols - 1)) / cols
    for i, t in enumerate(tl):
        c, r = i % cols, i // cols; tx = x + c * (tw + gap); ty = y + r * (th + lab_h + gap)
        rect(s, tx, ty, tw, th, WHITE, STEEL, r=1.2, name='Tile')
        if t.get('file'): fit(s, img(t['file']), tx + 1, ty + 1, tw - 2, th - 2).name = 'Product ' + t['label']
        txt(s, tx - 0.5, ty + th + 0.8, tw + 1, lab_h, fixname(t['label']), lsize, LABEL, True, PP_ALIGN.CENTER, name='Label')
    rows = (len(tl) + cols - 1) // cols
    return y + rows * (th + lab_h + gap) - gap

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

def fixname(t):
    return t.replace('arrestor', 'arrester')
TITLE_FIX = {'Castor & Industrial Wheels': 'Castors, Wheels & Material Handling', 'Lifting & Rigging': 'Lifting & Rigging Equipment'}

def page_two_col(prs, pg, n):
    s = new_slide(prs); d = MODEL[str(pg)]; header(s, n); h1(s, d['title'])
    y0 = 43; colw = 90; gx = CW - 2 * colw; secs = d['secs']
    SH = 116
    for k, sc in enumerate(secs):
        x = MX + (k % 2) * (colw + gx); y = y0 + (k // 2) * (SH + 6)
        txt(s, x, y, colw, 6, sc['title'], 11, NAVY, True, name='Section title'); rect(s, x, y + 6.3, colw, 0.25, STEEL)
        yt = tiles(s, sc["tiles"], x, y + 9, colw, 6, 13.6, 1.6, 8.8, 6.5)
        ya = yt + 4
        over(s, x, ya, colw, 'Additional products')
        add = sc['add']; half = (len(add) + 1) // 2
        for j, a in enumerate(add):
            c, r = divmod(j, half) if half else (0, 0)
            txt(s, x + c * 45, ya + 4.2 + r * 3.4, 44, 3.4, '• ' + a, 7, G7, name='Additional product')
        ym = ya + 4.2 + 5 * 3.4 + 3
        over(s, x, ym, colw, 'Materials'); txt(s, x, ym + 4, colw, 6.5, sc['mat'], 7, G7, name='Materials')
        yb = ym + 12; over(s, x, yb, colw, 'Brands we supply'); logos_row(s, brands_for(sc['title']), x, yb + 4, 8.4, 19.5, 2)
    txt(s, MX, 281, CW, 4, 'Product images are for illustration. Actual products, specifications, brands and models may vary with requirement and availability.', 6.5, G7, name='Note')
    return s

def page_full(prs, pg, n):
    s = new_slide(prs); d = MODEL[str(pg)]; header(s, n); h1(s, d['title'])
    secs = d['secs']; y0 = 43; avail = 282 - y0; k = len(secs); pitch = avail / k
    lab = 6.4 if k == 4 else 3.8
    th = min((pitch - 9.2 - 2 * lab - 1.8 - 3.5) / 2, 19)
    for i, sc in enumerate(secs):
        y = y0 + i * pitch
        txt(s, MX, y, 110, 6, TITLE_FIX.get(sc['title'], sc['title']), 11, NAVY, True, name='Section title')
        bl = brands_for(sc['title'])
        if bl: logos_row(s, bl, PW - MX, y - 0.3, 6.4, 15, 2, right=True)
        rect(s, MX, y + 6.8, CW, 0.25, STEEL)
        tiles(s, sc['tiles'], MX, y + 9.2, CW, 6, th, 1.8, lab, 6.5)
    txt(s, MX, 284, CW, 4, 'Product images are for illustration. Actual products, specifications, brands and models may vary with requirement and availability.', 6.5, G7, name='Note')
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
    poly(s, [(150, 0), (210, 0), (210, 46)], NAVY); poly(s, [(188, 0), (210, 0), (210, 24)], BLUE)
    s.shapes.add_picture(f'{D.TMP}/hlogo.png', mm(MX), mm(15), height=mm(26)).name = 'Logo'
    txt(s, MX, 49, 170, 20, 'Industrial Hardware Supplies &\nEngineering Solutions', 20, NAVY, True, name='Cover title', ls=1.1)
    pc = txt(s, MX, 72, 170, 7, 'PRODUCT CATALOGUE', 14, BLUE, True, name='Product catalogue')
    for r_ in pc.text_frame.paragraphs[0].runs: r_._r.get_or_add_rPr().set('spc', '200')
    f = [i for i in I if i['page'] == 0 and i['file'] and 'image2' in i['file']][0]
    s.shapes.add_picture(img(f['file'], 2400), 0, mm(88), mm(PW), mm(132)).name = 'Cover products'
    strip(s, 223)
    rect(s, 0, 240, PW, 57, NAVY, name='Contact band')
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
    txt(s, MX, 29, 90, 10, 'ABOUT US', 20, NAVY, True, name='Page title'); rect(s, MX, 38.2, 14, 0.8, BLUE)
    txt(s, MX, 43, 88, 40, 'Metrix Enterprises is an Ahmedabad-based supplier of industrial products. We serve factories, manufacturing units, workshops and contractors, sourcing hoses, pipes, valves, fasteners, bearings, tools, safety and maintenance supplies from established manufacturers and suppliers. Share your BOQ, drawing, sample or specification, and we reply with a clear quotation.', 9, G7, name='About text', ls=1.3)
    over(s, 108, 29.5, 90, 'Brands we supply', NAVY)
    txt(s, 108, 76.5, 90, 7, 'Products sourced from established manufacturers and suppliers, subject to availability.', 6.5, G7, name='Brand note')
    for i, b in enumerate(WALL):
        c, r = i % 5, i // 5; add_logo(s, b, mm(108 + c * 18.1), mm(35 + r * 10.2), mm(16.4), mm(8.6), pad=mm(0.8), fill=WHITE, line=STEEL)
    over(s, MX, 84.5, 90, 'How we work', NAVY)
    steps = [('Share your BOQ', 'Purchase list, drawing or sample'), ('Get a clear quote', 'Brand, size and price in writing'), ('Confirm your order', 'We source the exact product'), ('Receive supply', 'We arrange the supply')]
    sw = (CW - 3 * 4) / 4
    for i, (t, sub) in enumerate(steps):
        x = MX + i * (sw + 4); rect(s, x, 89, sw, 14, MIST, r=2, name='Step card')
        c = rect(s, x + 3, 92, 8, 8, NAVY, r=4, name='Step number'); txt(s, x + 3, 92, 8, 8, str(i + 1), 9, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, 'Step no.')
        txt(s, x + 13.5, 90.8, sw - 14.5, 4.5, t, 8, NAVY, True); txt(s, x + 13.5, 95.6, sw - 14.5, 6, sub, 6.5, G7, ls=1.1)
    txt(s, MX, 106, CW, 8, 'OUR PRODUCT RANGE', 14, NAVY, True, name='Section title')
    txt(s, MX, 114, CW, 4, 'Available in various sizes, materials and specifications as per requirement.', 7, G7)
    labs = ['Industrial hoses & accessories', 'Pipes & pipe fittings', 'Valves & flow control', 'Pneumatic products & components', 'Fasteners & fixings', 'Gaskets, seals & jointing solutions', 'Bearings & linear motion', 'Lifting & rigging equipment',
            'Hand tools & sets', 'Welding products & consumables', 'Power tools', 'Air tools', 'Castors, wheels & material handling', 'Safety products & PPE', 'Lubricants & maintenance products', 'Measuring instruments & gauges',
            'Power transmission', 'Hydraulic components', 'Cutting tools', 'Rubber & PTFE products']
    ims = sorted([i for i in I if i['page'] == 1 and 110 < i['y'] < 230 and i['name'].startswith('Product')], key=lambda i: (round(i['y'] / 25), i['x']))
    assert len(ims) == 20, len(ims)
    tl = [dict(label=l, file=i['file']) for l, i in zip(labs, ims)]
    yb = tiles(s, tl, MX, 119.5, CW, 5, 21.5, 3.6, 6.5, 7)
    txt(s, MX, 252, CW, 8, 'INDUSTRIES WE SERVE', 14, NAVY, True, name='Section title')
    inds = ['Chemical', 'Pharmaceutical', 'Food & Dairy', 'Engineering', 'Manufacturing', 'Fabrication', 'Construction', 'Maintenance']
    for i, t in enumerate(inds):
        c, r = i % 4, i // 4; x = MX + c * 47; y = 264 + r * 10
        rect(s, x, y + 1.2, 2.2, 2.2, BLUE, name='Marker'); txt(s, x + 4, y, 40, 4.6, t, 8, NAVY, True, anchor=MSO_ANCHOR.MIDDLE, name='Industry')
    return s

def contact(prs, n):
    s = new_slide(prs); header(s, n)
    txt(s, MX, 29, CW, 18, 'OTHER INDUSTRIAL PRODUCTS\nAVAILABLE ON REQUEST', 20, NAVY, True, name='Page title', ls=1.05); rect(s, MX, 49.2, 14, 0.8, BLUE)
    txt(s, MX, 53, CW, 5, 'Specialised, customised and hard-to-find products as per your requirements.', 9, G7)
    ims = sorted([i for i in I if i['page'] == 7 and i['name'].startswith('Product') and i['w'] < 43], key=lambda i: (round(i['y'] / 30), i['x']))
    cards = [('Custom engineering', 'Machined components'), ('Special fasteners', 'Non-standard hardware'), ('Pipe fittings & flanges', 'Special sizes and fittings'), ('Gaskets & sealing', 'Custom sealing solutions'),
             ('Special hoses', 'Custom hose assemblies'), ('Industrial spare parts', 'Pump and machine spares'), ('Machine components', 'Linear motion and accessories'), ('MRO consumables', 'Maintenance supplies')]
    cw = (CW - 3 * 4) / 4
    for i, ((a, b), im) in enumerate(zip(cards, ims)):
        c, r = i % 4, i // 4; x = MX + c * (cw + 4); y = 63 + r * 44
        rect(s, x, y, cw, 40, WHITE, STEEL, r=2, name='Card'); fit(s, img(im['file']), x + 1.5, y + 1.5, cw - 3, 24).name = 'Card image'
        txt(s, x + 2.5, y + 27.5, cw - 5, 4, a, 9, NAVY, True); txt(s, x + 2.5, y + 32.5, cw - 5, 4, b, 7, G7)
    rect(s, MX, 153, CW, 26, NAVY, r=2, name='Banner')
    txt(s, MX + 6, 157, CW - 12, 8, 'Need an industrial product quotation?', 14, WHITE, True)
    txt(s, MX + 6, 166, CW - 12, 10, 'Share your BOQ, purchase list, drawing, sample or technical specification with us.\nWe review your requirement and send a quotation based on specification, brand and availability.', 9, WHITE, ls=1.3)
    txt(s, MX, 184, 80, 8, 'CONTACT US', 14, NAVY, True, name='Section title')
    rows = [('user', 'CONTACT PERSON', CO['owner']), ('phone', 'PHONE / WHATSAPP', CO['phone']), ('mail', 'EMAIL', CO['email']), ('web', 'WEBSITE', CO['web']), ('gst', 'GSTIN', CO['gstin']),
            ('pin', 'ADDRESS', 'Shop No. 202, 2nd Floor, R.B. House, Khatri Pole,\nOpp. Pada Pole, Gandhi Road, Ahmedabad – 380001, Gujarat, India.')]
    y = 192
    for ic, lab, v in rows:
        over(s, MX + 7, y, 90, lab, BLUE); lines = v.count('\n') + 1
        icon_pic(s, ic, 'blue', mm(MX), mm(y + 3.8), mm(4.6))
        txt(s, MX + 7, y + 3.6, 135, 5 * lines, v, 10, NAVY, True, link=link_for(ic)); rect(s, MX + 7, y + 3.6 + 5.2 * lines + 0.4, 122, 0.2, STEEL)
        y += 5.2 * lines + 7
    import qrcode
    from urllib.parse import quote
    q = qrcode.QRCode(border=1, box_size=20, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(WA + '?text=' + quote('Hello Metrix Enterprises, I would like a quotation for the following products:')); q.make(fit=True)
    q.make_image(fill_color='#0A2D6B', back_color='white').save(f'{D.TMP}/qr2.png')
    qp = s.shapes.add_picture(f'{D.TMP}/qr2.png', mm(148), mm(196), mm(44), mm(44)); qp.name = 'WhatsApp QR'; qp.click_action.hyperlink.address = WA
    txt(s, 148, 241.5, 44, 4, 'Scan to send your BOQ on WhatsApp', 7, G7, False, PP_ALIGN.CENTER)
    strip(s, 272)
    return s

def build():
    prs = Presentation(); prs.slide_width = mm(PW); prs.slide_height = mm(PH)
    cover(prs); about(prs, 2)
    page_two_col(prs, 2, 3); page_two_col(prs, 3, 4)
    for k, pg in enumerate((4, 5, 6)): page_full(prs, pg, 5 + k)
    contact(prs, 8)
    cp = prs.core_properties; cp.title = 'Metrix Enterprises – Product Catalogue'; cp.author = 'Metrix Enterprises'; cp.subject = 'Industrial Hardware Supplies & Engineering Solutions'
    prs.save(OUTF); print('saved', OUTF)
if __name__ == '__main__': build()
