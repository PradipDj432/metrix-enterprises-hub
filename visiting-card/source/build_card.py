"""Metrix Enterprises visiting card, 90 x 55 mm, 3 mm bleed, double sided.
Builds: pdf/ print PDF (CMYK, bleed), print PDF with crop marks, screen PDF (RGB, trim), png/ previews.
usage: python3 visiting-card/source/build_card.py [--email gmail|domain]
Contact details come from business.md. Logo: brand/01-logos/horizontal-two-line (clear space trimmed only).
Brand logos: catalog/assets/logos (D-013)."""
import os, re, sys, subprocess, base64, math, zlib
from PIL import Image
import numpy as np
import pikepdf
from pikepdf import Operator, Name

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'visiting-card')
TMP = '/tmp/vcard'; os.makedirs(TMP, exist_ok=True)

EMAIL_MODE = 'gmail'
if '--email' in sys.argv: EMAIL_MODE = sys.argv[sys.argv.index('--email') + 1]
FRONT = sys.argv[sys.argv.index('--front') + 1] if '--front' in sys.argv else 'g'   # a..g (see fronts()); g = current (D-026)
SLOGANS = {1: 'Right Parts. Right Brands. Right Time.', 2: 'Your Trusted Industrial Supply Partner',
           3: 'Quality Brands. Reliable Supply.', 4: 'Industrial Supplies and Engineering Solutions'}
BACK = sys.argv[sys.argv.index('--back') + 1] if '--back' in sys.argv else 'a'   # a = logos + web/phone band; b, c = with products and industries
PRODUCTS = 'Valves • Bearings • Pneumatics • Hydraulics • Hoses • Fasteners • Tools'
INDUSTRIES = 'Pharma • Chemical • Manufacturing • Engineering'
# from the catalogue (catalog/source/scripts/data.py CATS and INDUSTRIES)
PRODUCT_LINES = ['Hoses &amp; Fittings • Pipes &amp; Fittings • Valves • Pneumatics • Hydraulics',
                 'Gaskets &amp; PTFE • Bearings • Power Transmission • Fasteners • Tools • Safety']
INDUSTRY_LINE = 'Chemical • Pharma • Food &amp; Dairy • Engineering • Manufacturing'
DESCS = {1: 'INDUSTRIAL SUPPLIES<br>&amp; ENGINEERING SOLUTIONS', 2: 'INDUSTRIAL &amp;<br>ENGINEERING SUPPLIER',
         3: 'INDUSTRIAL HARDWARE<br>&amp; ENGINEERING SUPPLIER', 4: 'INDUSTRIAL AUTOMATION<br>&amp; ENGINEERING SUPPLIER'}
DESC = DESCS[int(sys.argv[sys.argv.index('--desc') + 1]) if '--desc' in sys.argv else 1]
SLOGAN = SLOGANS[int(sys.argv[sys.argv.index('--slogan') + 1]) if '--slogan' in sys.argv else 1]

# ---- content (business.md) ----
C = dict(
    name='Mahesh Jaliya', role='Proprietor',
    descriptor='Industrial Supplies and Engineering Solutions',
    phone='+91 63524 71043',
    email='themetrixenterprises@gmail.com' if EMAIL_MODE == 'gmail' else 'info@metrixenterprises.in',
    web='metrixenterprises.com',  # as in the final catalogue (no www), business.md 2026-12-12
    addr=['Shop No. 202, 2nd Floor,', 'R.B. House, Khatri Pole,', 'Opp. Pada Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat'],  # business.md 2026-12-19
    gstin='24COGPJ9918E1ZU',
    products='Hoses · Valves · Pneumatics · Hydraulics · Power Transmission · Tools',
)
VCARD = ('BEGIN:VCARD\nVERSION:3.0\nN:Jaliya;Mahesh;;;\nFN:Mahesh Jaliya\nORG:Metrix Enterprises\n'
         'TEL;TYPE=CELL:+916352471043\nEMAIL:{email}\nURL:https://{web}\nEND:VCARD')
WHATSAPP = 'https://wa.me/916352471043'
TAGLINE = 'Industrial Hardware Supplies &amp; Engineering Solutions'   # final catalogue cover (21 Dec 2026)
def cic(kind, col='white'):
    """Contact icons used in the final catalogue (catalog/assets/icons): user, phone, mail, web, gst, pin."""
    return f'file://{ROOT}/catalog/assets/icons/{kind}-{col}.png'
PHOTOS = [('hoses', 'HOSES'), ('fittings', 'FITTINGS'), ('valves', 'VALVES'), ('pneumatics', 'PNEUMATICS'),
          ('fasteners', 'FASTENERS'), ('bearings', 'BEARINGS'), ('tools', 'TOOLS'), ('safety', 'SAFETY')]   # catalogue page 2 photos

def qr_svg(data, fg='#0A2D6B'):
    import qrcode
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = ''.join(f'M{x} {y}h1v1h-1z' for y, r in enumerate(m) for x, v in enumerate(r) if v)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {n} {n}" shape-rendering="crispEdges"><path fill="{fg}" d="{d}"/></svg>', n
BRANDS = ['mitutoyo', 'skf', 'janatics', 'festo', 'baumer',          # order set by the owner, 10 Dec 2026
          'unbrako', 'champion', 'racer', 'kranti', 'landt-valves',
          'fenner', 'lovejoy', 'stanley', 'finolex', 'norton',
          'parker', 'diamond', 'bosch', 'karam', 'smc']
TEXT_STANDIN = {'lovejoy': 'LOVEJOY', 'yuri': 'YURI'}   # used only until the real logo file is in catalog/assets/logos

NAVY, BLUE, GREY, LIGHT = '#0A2D6B', '#007BFF', '#6B7280', '#C9D3E6'
W, H, B = 90, 55, 3            # trim and bleed, mm
PW, PH = W + 2 * B, H + 2 * B  # page with bleed

def trimmed_svg(path):
    """Master logo SVG with its built-in 2X clear space cropped from the viewBox (geometry untouched)."""
    s = open(path).read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    pad = float(re.search(r'translate\(([\d.]+) ', s).group(1))
    w, h = vb[2] - 2 * pad, vb[3] - 2 * pad
    s = re.sub(r'viewBox="[^"]+" width="[^"]+" height="[^"]+"', f'viewBox="{pad} {pad} {w} {h}"', s, count=1)
    return s, w / h

def data_uri(s, mime='image/svg+xml'):
    if isinstance(s, str): s = s.encode()
    return f'data:{mime};base64,' + base64.b64encode(s).decode()

def icon(kind):
    p = {'phone': '<path d="M7 2.5 H17 V21.5 H7 Z"/><path d="M10.5 18 H13.5"/>',
         'mail': '<path d="M2.5 5 H21.5 V19 H2.5 Z"/><path d="M2.5 6 L12 13.5 L21.5 6"/>',
         'web': None, 'pin': None}[kind]
    if p is None:  # use the kit icons as drawn
        f = {'web': 'global', 'pin': 'location'}[kind]
        s = open(f'{ROOT}/brand/05-graphic-elements/icons/svg/metrix-icon-{f}.svg').read()
    else:
        s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#0A2D6B" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter">{p}</svg>'
    s = re.sub(r'<title>.*?</title>', '', s).replace('#0A2D6B', BLUE)
    return data_uri(s)

def font_face():
    out = ''
    for wt, nm in [(400, 'Regular'), (500, 'Medium'), (600, 'SemiBold'), (700, 'Bold')]:
        out += f"@font-face{{font-family:M;font-weight:{wt};src:url('file://{ROOT}/brand/04-typography/fonts/Montserrat-{nm}.ttf')}}\n"
    return out

def brand_tiles(x0, y0, gw, gh, cols, rows, tiles=None, gap=1.2, pad=(3.2, 2.6)):
    """tiles=None: hairline grid; tiles=colour: a rounded tile of that colour behind each logo, gap mm apart."""
    cw, ch = gw / cols, gh / rows
    bw, bh = cw - pad[0], ch - pad[1]          # logo box inside each cell
    area = 0.62 * bw * bh                 # equal optical area for every logo
    html = ''
    if tiles:
        for i in range(len(BRANDS)):
            tx = x0 + (i % cols) * cw + gap / 2; ty = y0 + (i // cols) * ch + gap / 2
            html += f'<div class="a" style="left:{tx:.3f}mm;top:{ty:.3f}mm;width:{cw-gap:.3f}mm;height:{ch-gap:.3f}mm;background:{tiles};border-radius:.8mm"></div>'
    for i, n in enumerate(BRANDS):
        f = f'{ROOT}/catalog/assets/logos/{n}.png'
        cx = x0 + (i % cols) * cw + cw / 2; cy = y0 + (i // cols) * ch + ch / 2
        if not os.path.exists(f):
            html += (f'<div class="a" style="left:{cx - bw/2:.3f}mm;top:{cy - 2:.3f}mm;width:{bw:.3f}mm;height:4mm;display:flex;align-items:center;'
                     f'justify-content:center;font:700 7.5pt/1 M;color:{GREY};letter-spacing:.06em">{TEXT_STANDIN[n]}</div>')
            continue
        im = Image.open(f); a = im.width / im.height
        h = math.sqrt(area / a); w = a * h
        if w > bw: w, h = bw, bw / a
        if h > bh: w, h = bh * a, bh
        cx = x0 + (i % cols) * cw + cw / 2; cy = y0 + (i // cols) * ch + ch / 2
        src = 'file://' + f'{ROOT}/catalog/assets/logos/{n}.png'
        html += f'<img class="a" src="{src}" style="left:{cx - w/2:.3f}mm;top:{cy - h/2:.3f}mm;width:{w:.3f}mm;height:{h:.3f}mm">'
    if tiles: return html
    # hairline grid
    for c in range(1, cols):
        html += f'<div class="a" style="left:{x0 + c*cw - 0.05:.3f}mm;top:{y0 + 1.2}mm;width:0.1mm;height:{gh - 2.4}mm;background:{LIGHT}"></div>'
    for r in range(1, rows):
        html += f'<div class="a" style="left:{x0 + 1.2}mm;top:{y0 + r*ch - 0.05:.3f}mm;width:{gw - 2.4}mm;height:0.1mm;background:{LIGHT}"></div>'
    return html

def gear(cx, cy, r, teeth, color, sw):
    """Outline gear (background art only)."""
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        rr = r if (i % 4) in (0, 1) else r * 0.82
        pts.append(f'{cx + rr*math.cos(a):.3f},{cy + rr*math.sin(a):.3f}')
    return (f'<polygon points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*0.42:.3f}" fill="none" stroke="{color}" stroke-width="{sw}"/>')

def skyline(x0, base, color):
    """Simple industrial plant silhouette (chimneys, tanks, pipe rack), background art only."""
    e = []
    def R(x, y, w, h, rx=0):
        e.append(f'<rect x="{x0+x:.2f}" y="{base-y-h:.2f}" width="{w}" height="{h}" rx="{rx}" fill="{color}"/>')
    R(2, 0, 1.6, 16); R(1.6, 15.2, 2.4, .8)
    R(5.2, 0, 1.3, 12.5); R(4.9, 11.8, 1.9, .7)
    R(8, 0, 6.5, 6.5, .6); R(8.6, 6.5, 5.3, 1.6, .8)
    R(15.5, 0, 4.2, 9, .4); R(16.5, 9, 2.2, 1.5)
    R(20.5, 0, 9, 4.2); R(21.5, 4.2, 1, 3); R(24, 4.2, 1, 5); R(26.5, 4.2, 1, 3.5)
    R(0, 3.2, 31, .45); R(0, 5.4, 15, .35)
    R(-1, -0.2, 33, .6)
    return ''.join(e)

def hardware(items, color, sw):
    """Line-art industrial hardware for backgrounds: (kind, cx, cy, size, angle) in mm."""
    out = []
    for kind, cx, cy, r, ang in items:
        g = f'<g transform="translate({cx} {cy}) rotate({ang})" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">'
        if kind == 'nut':
            hexp = ' '.join(f'{r*math.cos(math.radians(60*i)):.3f},{r*math.sin(math.radians(60*i)):.3f}' for i in range(6))
            g += f'<polygon points="{hexp}"/><circle r="{r*.5:.3f}"/><circle r="{r*.36:.3f}"/>'
        elif kind == 'washer':
            g += f'<circle r="{r:.3f}"/><circle r="{r*.45:.3f}"/>'
        elif kind == 'flange':
            g += f'<circle r="{r:.3f}"/><circle r="{r*.42:.3f}"/>' + ''.join(
                f'<circle cx="{r*.72*math.cos(math.radians(45*i)):.3f}" cy="{r*.72*math.sin(math.radians(45*i)):.3f}" r="{r*.09:.3f}"/>' for i in range(8))
        elif kind == 'bolt':   # head at origin, shank along +x, length r*4
            h = r; L = r * 4.2; d = r * .55
            g += f'<rect x="{-h*.9:.3f}" y="{-h:.3f}" width="{h*.9:.3f}" height="{2*h:.3f}"/><line x1="{-h*.9:.3f}" y1="0" x2="0" y2="0" stroke-width="{sw*.6}"/>'
            g += f'<rect x="0" y="{-d:.3f}" width="{L:.3f}" height="{2*d:.3f}"/>'
            g += ''.join(f'<line x1="{L*.4 + i*r*.32:.3f}" y1="{-d:.3f}" x2="{L*.4 + i*r*.32 + r*.2:.3f}" y2="{d:.3f}"/>' for i in range(int(L*.6/(r*.32))))
        elif kind == 'spanner':  # open-end spanner, length r*6
            L = r * 6; w = r * .55
            g += (f'<path d="M {r*.9:.3f} {-w:.3f} L {L:.3f} {-w:.3f} L {L:.3f} {w:.3f} L {r*.9:.3f} {w:.3f}"/>'
                  f'<path d="M {r*.9:.3f} {-w:.3f} A {r} {r} 0 1 0 {r*.9:.3f} {w:.3f}"/>'
                  f'<path d="M {-r*1.1:.3f} {-r*.42:.3f} L {-r*.2:.3f} {-r*.42:.3f} L {-r*.2:.3f} {r*.42:.3f} L {-r*1.1:.3f} {r*.42:.3f}"/>'
                  f'<circle cx="{L+r*.9:.3f}" cy="0" r="{r*.95:.3f}"/><circle cx="{L+r*.9:.3f}" cy="0" r="{r*.5:.3f}"/>')
        elif kind == 'gear':
            pts = []
            for i in range(10 * 4):
                a = 2 * math.pi * i / 40; rr = r if (i % 4) in (0, 1) else r * .82
                pts.append(f'{rr*math.cos(a):.3f},{rr*math.sin(a):.3f}')
            g += f'<polygon points="{" ".join(pts)}"/><circle r="{r*.42:.3f}"/><circle r="{r*.18:.3f}"/>'
        elif kind == 'elbow':  # pipe elbow 90 deg
            a1, a2 = r * .55, r * 1.45
            g += (f'<path d="M 0 {-a2:.3f} A {a2} {a2} 0 0 1 {a2:.3f} 0"/><path d="M 0 {-a1:.3f} A {a1} {a1} 0 0 1 {a1:.3f} 0"/>'
                  f'<line x1="0" y1="{-a2:.3f}" x2="0" y2="{-a1:.3f}"/><line x1="{a1:.3f}" y1="0" x2="{a2:.3f}" y2="0"/>'
                  f'<rect x="{-r*.3:.3f}" y="{-a2-r*.12:.3f}" width="{r*.3:.3f}" height="{a2-a1+r*.24:.3f}"/>'
                  f'<rect x="{a1-r*.12:.3f}" y="0" width="{a2-a1+r*.24:.3f}" height="{r*.3:.3f}"/>')
        out.append(g + '</g>')
    return ''.join(out)

def product_icon(kind, color, sw=.32):
    """Simple line icons for product groups, drawn in a 10 x 10 box."""
    g = f'<g fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
    if kind == 'hose':
        g += '<path d="M1.5 8.5 C1.5 3 8.5 7 8.5 1.5"/><path d="M3 8.5 C3 4.6 8.5 8.6 8.5 3"/><rect x=".6" y="8.2" width="3.3" height="1.3" rx=".2"/><rect x="7.6" y=".5" width="1.8" height="1.6" rx=".2"/>'
    elif kind == 'valve':
        g += '<rect x=".8" y="5" width="2" height="3.2"/><rect x="7.2" y="5" width="2" height="3.2"/><path d="M2.8 5.6 L4 5.6 L5 4.6 L6 5.6 L7.2 5.6 M2.8 7.6 L4 7.6 L5 8.6 L6 7.6 L7.2 7.6"/><line x1="5" y1="4.6" x2="5" y2="2"/><line x1="3" y1="1.6" x2="7" y2="1.6"/><circle cx="5" cy="1.6" r=".35"/>'
    elif kind == 'cylinder':
        g += '<rect x=".8" y="3.4" width="5.8" height="3.2" rx=".3"/><line x1="2" y1="3.4" x2="2" y2="6.6"/><line x1="6.6" y1="5" x2="9.2" y2="5"/><rect x="9" y="4.2" width=".5" height="1.6"/><line x1="1.6" y1="3.4" x2="1.6" y2="2.4"/><line x1="5.6" y1="3.4" x2="5.6" y2="2.4"/>'
    elif kind == 'bearing':
        g += '<circle cx="5" cy="5" r="4.2"/><circle cx="5" cy="5" r="2"/>' + ''.join(
            f'<circle cx="{5+3.1*math.cos(math.radians(45*i)):.2f}" cy="{5+3.1*math.sin(math.radians(45*i)):.2f}" r=".55"/>' for i in range(8))
    elif kind == 'bolt':
        g += '<path d="M3 .8 H7 L7.8 2.3 H2.2 Z"/><rect x="2.2" y="2.3" width="5.6" height="1.2"/><rect x="3.9" y="3.5" width="2.2" height="5.7"/>' + ''.join(
            f'<line x1="3.9" y1="{4.8+i*.9:.2f}" x2="6.1" y2="{4.3+i*.9:.2f}"/>' for i in range(5))
    elif kind == 'tools':
        g += '<path d="M2 8 L6.2 3.8"/><path d="M6.2 3.8 A1.9 1.9 0 1 1 8.6 1.4 L7.5 2.5 L7.6 2.5"/><path d="M1.2 7.2 L2.8 8.8"/><path d="M8.2 8.2 L4.8 4.8 M3.6 3.6 L1.6 1.6 L1.2 2.6 L2.6 1.2"/><rect x="6.8" y="6.8" width="2.6" height="1.2" transform="rotate(45 8.1 7.4)"/>'
    elif kind == 'gasket':
        g += '<circle cx="5" cy="5" r="4.2"/><circle cx="5" cy="5" r="2.3"/>' + ''.join(
            f'<circle cx="{5+3.25*math.cos(math.radians(90*i+45)):.2f}" cy="{5+3.25*math.sin(math.radians(90*i+45)):.2f}" r=".4"/>' for i in range(4))
    return g + '</g>'

def fronts(o, logo, la):
    rev, _ = trimmed_svg(f'{ROOT}/brand/01-logos/horizontal-two-line/svg/metrix-horizontal-two-line-reversed-colour.svg')
    qr, qn = qr_svg(VCARD.format(email=C['email'], web=C['web'].replace('www.', '')))
    def rows(color='#fff', ic=BLUE, gst_lb=LIGHT, items=('phone', 'mail', 'web', 'gst')):
        h = ''
        for i, k in enumerate(items):
            mt = '' if i == 0 else 'margin-top:1.3mm;'
            if k == 'gst':
                h += f'<div class="ln" style="{mt}color:{color}"><span style="width:2.6mm;margin-right:1.8mm"></span><span class="lb" style="color:{gst_lb}">GSTIN&nbsp;&nbsp;</span><span style="letter-spacing:.03em">{C['gstin']}</span></div>'
            else:
                v = {'phone': C['phone'], 'mail': C['email'], 'web': C['web']}[k]
                h += f'<div class="ln" style="{mt}color:{color}"><img src="{icon(k)}">{v}</div>'
        return h
    def addr(color, lines, top, left, lh=4.8):
        return (f'<div class="a" style="left:{left}mm;top:{top}mm;display:flex"><img src="{icon('pin')}" style="width:2.6mm;height:2.6mm;margin:{(lh-2.6)/2:.2f}mm 1.8mm 0 0;flex:none">'
                f'<div class="ad" style="color:{color};line-height:{lh}mm">{'<br>'.join(lines)}</div></div>')
    qrimg = lambda x, y, sz: f'<img class="a" src="{data_uri(qr)}" style="left:{x}mm;top:{y}mm;width:{sz}mm;height:{sz}mm">'
    F = {}
    # A: full Navy front, reversed logo, QR on a white tile, contacts below
    F['a'] = f'''<div class="pg" style="background:{NAVY}">
<img class="a" src="{data_uri(rev)}" style="left:{o+5}mm;top:{o+5}mm;width:33mm;height:{33/la:.3f}mm">
<div class="a" style="left:{o+70.5}mm;top:{o+4.5}mm;width:14.5mm;height:14.5mm;background:#fff;border-radius:.8mm"></div>
{qrimg(o+71.5, o+5.5, 12.5)}
<div class="a" style="left:{o+5}mm;top:{o+19.2}mm"><div class="nm" style="color:#fff">{C['name']}</div><div class="rl" style="color:{LIGHT}">{C['role']}</div></div>
<div class="a" style="left:{o+5}mm;top:{o+28.2}mm;width:10mm;height:.6mm;background:{BLUE}"></div>
<div class="a" style="left:{o+5}mm;top:{o+31.6}mm">{rows()}</div>
{addr('#fff', C['addr'], o+31.6-0.65, o+49.5)}
<div class="a" style="right:{o+5}mm;top:{o+20.6}mm;font:600 4.6pt/1 M;color:{LIGHT};letter-spacing:.1em;width:14.5mm;text-align:center">SCAN TO SAVE</div>
</div>'''
    # B: white left with logo, name and QR; Navy right panel with every contact
    px = 38
    F['b'] = f'''<div class="pg">
<img class="a" src="{data_uri(logo)}" style="left:{o+5}mm;top:{o+5.5}mm;width:30mm;height:{30/la:.3f}mm">
<div class="a" style="left:{o+5}mm;top:{o+19.5}mm"><div class="nm" style="font-size:9.5pt">{C['name']}</div><div class="rl">{C['role']}</div></div>
{qrimg(o+5, o+36.5, 13.5)}
<div class="a" style="left:{o+20.5}mm;top:{o+40.6}mm;font:600 4.6pt/1.45 M;color:{GREY};letter-spacing:.1em">SCAN TO<br>SAVE<br>CONTACT</div>
<div class="a" style="left:{o+px}mm;top:0;width:{PW}mm;height:{PH}mm;background:{NAVY}"></div>
<div class="a" style="left:{o+px}mm;top:0;width:.7mm;height:{PH}mm;background:{BLUE}"></div>
<div class="a" style="left:{o+px+4.2}mm;top:{o+6.2}mm" class="bp">{rows(items=('phone','mail','web'))}</div>
{addr('#fff', ['201, 2nd Floor, G.R. Complex,', 'Khatri Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat'], o+22.6, o+px+4.2, 3.6)}
<div class="a" style="left:{o+px+4.2}mm;top:{o+38.6}mm;width:{90-px-9.2}mm;height:.1mm;background:#3B5687"></div>
<div class="a" style="left:{o+px+4.2}mm;top:{o+41.2}mm"><div class="ln" style="color:#fff"><span class="lb">GSTIN&nbsp;&nbsp;</span><span style="letter-spacing:.03em">{C['gstin']}</span></div></div>
<div class="a" style="left:{o+px+4.2}mm;top:{o+46.4}mm;font:600 4.6pt/1.5 M;color:{LIGHT};letter-spacing:.08em;width:{90-px-9.2}mm">INDUSTRIAL SUPPLIES AND<br>ENGINEERING SOLUTIONS</div>
</div>'''
    # C: clean white, contacts + QR, product range line, Navy address strip
    F['c'] = f'''<div class="pg">
<img class="a" src="{data_uri(logo)}" style="left:{o+5}mm;top:{o+5}mm;width:33mm;height:{33/la:.3f}mm">
<div class="a" style="right:{o+5}mm;top:{o+5.8}mm;text-align:right"><div class="nm">{C['name']}</div><div class="rl">{C['role']}</div></div>
<div class="a" style="left:{o+5}mm;top:{o+18.2}mm;width:80mm;height:.25mm;background:{BLUE}"></div>
<div class="a" style="left:{o+5}mm;top:{o+21.6}mm">{rows(color=NAVY, gst_lb=GREY)}</div>
{qrimg(o+71.5, o+21.6, 13.5)}
<div class="a" style="left:{o+57.5}mm;top:{o+27.6}mm;font:600 4.6pt/1.45 M;color:{GREY};letter-spacing:.1em;text-align:right;width:12.5mm">SCAN TO<br>SAVE<br>CONTACT</div>
<div class="a" style="left:0;top:{o+43.6}mm;width:{PW}mm;height:{PH}mm;background:{NAVY}"></div>
<div class="a" style="left:0;top:{o+43.6}mm;width:{PW}mm;height:.6mm;background:{BLUE}"></div>
<div class="a" style="left:{o+5}mm;top:{o+46.2}mm;display:flex;align-items:center"><img src="{icon('pin')}" style="width:2.4mm;height:2.4mm;margin-right:1.6mm">
<span style="font:500 5.5pt/1 M;color:#fff;white-space:nowrap">201, 2nd Floor, G.R. Complex, Khatri Pole, Gandhi Road, Ahmedabad – 380001</span></div>
<div class="a" style="left:{o+5}mm;top:{o+50.6}mm;font:600 4.6pt/1 M;color:{LIGHT};letter-spacing:.04em;white-space:nowrap">{C['products'].upper()}</div>
</div>'''
    # D: owner's reference style: stacked logo on white, slogan, plant skyline; diagonal Navy panel, blue stripe, gears
    st, sa = trimmed_svg(f'{ROOT}/brand/01-logos/stacked/svg/metrix-stacked-primary.svg')
    wa, _ = qr_svg(WHATSAPP)
    tx, bx = 41, 33   # diagonal: x at top and bottom of trim
    k = (tx - bx) * o / H
    art = (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
           f'<g transform="translate({o+1} {o+H+0.3}) scale(.62) translate({-(o+1)} {-(o+H+0.3)})">{skyline(o+1, o+H+0.3, "#E4E9F1")}</g>'
           f'<polygon points="{o+tx-2.3+k:.3f},0 {o+tx+k:.3f},0 {o+bx-k:.3f},{PH} {o+bx-2.3-k:.3f},{PH}" fill="{BLUE}"/>'
           f'<polygon points="{o+tx+0.9+k:.3f},0 {PW},0 {PW},{PH} {o+bx+0.9-k:.3f},{PH}" fill="{NAVY}"/>'
           f'{gear(o+83, o+47, 9, 10, "#1C4183", .35)}{gear(o+70.5, o+53.5, 5.5, 8, "#1C4183", .35)}</svg>')
    SW = 23.5; SH = SW / sa; lx = o + 17.6 - SW / 2
    rx = o + 45
    slog = SLOGAN.replace('. ', '.<br>', 1) if SLOGAN.count('.') > 1 else SLOGAN
    F['d'] = f'''<div class="pg">
{art}
<img class="a" src="{data_uri(st)}" style="left:{lx:.3f}mm;top:{o+5.2}mm;width:{SW}mm;height:{SH:.3f}mm">
<div class="a" style="left:{o+2}mm;width:31.2mm;top:{o+5.2+SH+3.4:.3f}mm;text-align:center">
  <div style="width:7mm;height:.45mm;background:{BLUE};margin:0 auto 2mm"></div>
  <div style="font:600 6pt/1.4 M;color:{NAVY}">{slog}</div></div>
<div class="a nm" style="left:{rx}mm;top:{o+6.6}mm;color:#fff;font-size:9.6pt">{C['name']}</div>
<div class="a" style="left:{rx}mm;top:{o+11.6}mm;width:9mm;height:.5mm;background:{BLUE}"></div>
<div class="a" style="left:{o+73.5}mm;top:{o+4.6}mm;width:11.5mm;height:11.5mm;background:#fff;border-radius:.6mm"></div>
<img class="a" src="{data_uri(wa)}" style="left:{o+74.3}mm;top:{o+5.4}mm;width:9.9mm;height:9.9mm">
<div class="a" style="left:{o+71.5}mm;width:13.5mm;top:{o+17}mm;text-align:right;font:600 4.3pt/1.3 M;color:{LIGHT};letter-spacing:.07em">SCAN TO<br>WHATSAPP</div>
<div class="a bp" style="left:{rx}mm;top:{o+21.4}mm">{rows(items=('phone','mail','web'))}</div>
{addr('#fff', ['201, 2nd Floor, G.R. Complex,', 'Khatri Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat'], o+36.6, rx, 3.55)}
</div>'''
    # E: layout B (owner's choice) with only the owner's changes: stacked logo, no title, WhatsApp QR,
    # background art (plant skyline on white, gears on Navy), slogan
    pe = 38
    sw_ = 22; sh_ = sw_ / sa
    bgart = (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
             f'<g transform="translate({o+19.5} {o+H+0.3}) scale(.48) translate({-(o+19.5)} {-(o+H+0.3)})">{skyline(o+19.5, o+H+0.3, "#E6EBF2")}</g>'
             f'<rect x="{o+pe}" y="0" width="{PW}" height="{PH}" fill="{NAVY}"/>'
             f'{gear(o+84, o+47.5, 8.5, 10, "#1C4183", .35)}{gear(o+72.5, o+54, 5.2, 8, "#1C4183", .35)}'
             f'<rect x="{o+pe}" y="0" width=".7" height="{PH}" fill="{BLUE}"/></svg>')
    sl = SLOGAN.upper().replace('. ', '.<br>', 1) if SLOGAN.count('.') > 1 else SLOGAN.upper()
    F['e'] = f'''<div class="pg">
{bgart}
<img class="a" src="{data_uri(st)}" style="left:{o+5}mm;top:{o+4.8}mm;width:{sw_}mm;height:{sh_:.3f}mm">
<div class="a nm" style="left:{o+5}mm;top:{o+4.8+sh_+3.6:.3f}mm;font-size:9.5pt">{C['name']}</div>
<div class="a" style="left:{o+5}mm;top:{o+4.8+sh_+8.2:.3f}mm;width:8mm;height:.45mm;background:{BLUE}"></div>
<div class="a" style="left:{o+5}mm;top:{o+39.5}mm;width:11.5mm;height:11.5mm;background:#fff"></div>
<img class="a" src="{data_uri(wa)}" style="left:{o+5}mm;top:{o+39.5}mm;width:10.5mm;height:10.5mm">
<div class="a" style="left:{o+17.6}mm;top:{o+40.2}mm;font:600 4.6pt/1.45 M;color:{GREY};letter-spacing:.1em">SCAN TO<br>WHATSAPP</div>
<div class="a bp" style="left:{o+pe+4.2}mm;top:{o+6.2}mm">{rows(items=('phone','mail','web'))}</div>
{addr('#fff', ['201, 2nd Floor, G.R. Complex,', 'Khatri Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat'], o+22.6, o+pe+4.2, 3.6)}
<div class="a" style="left:{o+pe+4.2}mm;top:{o+38.6}mm;width:{90-pe-9.2}mm;height:.1mm;background:#3B5687"></div>
<div class="a" style="left:{o+pe+4.2}mm;top:{o+41.2}mm"><div class="ln" style="color:#fff"><span class="lb">GSTIN&nbsp;&nbsp;</span><span style="letter-spacing:.03em">{C['gstin']}</span></div></div>
<div class="a" style="left:{o+pe+4.2}mm;top:{o+46.4}mm;font:600 4.6pt/1.5 M;color:{LIGHT};letter-spacing:.08em;width:{90-pe-9.2}mm">{sl}</div>
</div>'''
    # F (D-025): layout B grid; name on the Navy panel above the phone; QR without label; no slogan;
    # industrial hardware line art as background
    pe = 38; cx = o + pe / 2; rx = o + pe + 5
    sw2 = 22; sh2 = sw2 / sa; q = 13
    hw_navy = hardware([('gear', o+85, o+49, 8.5, 0), ('nut', o+75.5, o+55.5, 4.2, 12), ('elbow', o+82, o+8.5, 4.2, 0), ('bolt', o+71, o+3.2, 1.5, 0),
                        ('flange', o+93, o+33, 5, 0), ('washer', o+68.5, o+52.5, 1.7, 0)], '#1D4486', .32)
    hw_white = hardware([('spanner', o-3, o+54, 2.4, -18), ('nut', o+33.5, o+54.5, 3, 0), ('washer', o+2.2, o+2, 2.2, 0)], '#E3E8F0', .35)
    bgf = (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
           f'{hw_white}<rect x="{o+pe}" y="0" width="{PW}" height="{PH}" fill="{NAVY}"/>{hw_navy}'
           f'<rect x="{o+pe}" y="0" width=".7" height="{PH}" fill="{BLUE}"/></svg>')
    F['f'] = f'''<div class="pg">
{bgf}
<img class="a" src="{data_uri(st)}" style="left:{cx-sw2/2:.3f}mm;top:{o+5}mm;width:{sw2}mm;height:{sh2:.3f}mm">
<div class="a" style="left:{cx-q/2-.6:.3f}mm;top:{o+50-q-.6:.3f}mm;width:{q+1.2}mm;height:{q+1.2}mm;background:#fff"></div>
<img class="a" src="{data_uri(wa)}" style="left:{cx-q/2:.3f}mm;top:{o+50-q:.3f}mm;width:{q}mm;height:{q}mm">
<div class="a nm" style="left:{rx}mm;top:{o+5}mm;height:3.6mm;display:flex;align-items:center;color:#fff;font-size:10pt">{C['name']}</div>
<div class="a" style="left:{rx}mm;top:{o+10.3}mm;width:8mm;height:.45mm;background:{BLUE}"></div>
<div class="a bp" style="left:{rx}mm;top:{o+13.6}mm">{rows(items=('phone','mail','web'))}</div>
{addr('#fff', ['201, 2nd Floor, G.R. Complex,', 'Khatri Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat'], o+28.9, rx, 3.6)}
<div class="a" style="left:{rx}mm;top:{o+43.1}mm;width:{85-pe-5}mm;height:.1mm;background:#3B5687"></div>
<div class="a" style="left:{rx}mm;top:{o+46.5}mm"><div class="ln" style="color:#fff"><span style="width:2.6mm;margin-right:1.8mm"></span><span class="lb">GSTIN&nbsp;&nbsp;</span><span style="letter-spacing:.03em">{C['gstin']}</span></div></div>
</div>'''
    # G (D-026): F with a strict grid on the Navy panel and the descriptor under the logo.
    # Navy panel grid: icon column 4.4 mm, one text size (6 pt), rows 3.6 mm tall, 1.2 mm between rows,
    # 3 mm between groups. Top line 5 mm, bottom line 50 mm (trim).
    TXT = 'font:500 6pt/1 M;color:#fff;white-space:nowrap'
    IC = 4.4; RH = 3.6; P = 4.2   # every line on a 4.2 mm pitch
    def row(y, k, text, x=rx):
        ic = f'<img class="a" src="{icon(k)}" style="left:{x}mm;top:{y + (RH-2.6)/2:.2f}mm;width:2.6mm;height:2.6mm">' if k else ''
        return ic + f'<div class="a" style="left:{x+IC}mm;top:{y}mm;height:{RH}mm;display:flex;align-items:center;{TXT}">{text}</div>'
    y0 = o + 5
    g = ''
    g += f'<div class="a" style="left:{rx}mm;top:{y0}mm;height:4mm;display:flex;align-items:center;font:700 10pt/1 M;color:#fff">{C["name"]}</div>'
    g += f'<div class="a" style="left:{rx}mm;top:{y0+5.4}mm;width:8mm;height:.45mm;background:{BLUE}"></div>'
    yc = y0 + 8.9
    for i, (k, t) in enumerate((('phone', C['phone']), ('mail', C['email']), ('web', C['web']))):
        g += row(yc + i * P, k, t)
    ya = yc + 3 * P + 2.4
    g += f'<img class="a" src="{icon("pin")}" style="left:{rx}mm;top:{ya + (RH-2.6)/2:.2f}mm;width:2.6mm;height:2.6mm">'
    for i, t in enumerate(['201, 2nd Floor, G.R. Complex,', 'Khatri Pole, Gandhi Road,', 'Ahmedabad – 380001, Gujarat']):
        g += row(ya + i * P, None, t)
    yg = o + 50 - RH
    ydiv = (ya + 2 * P + RH + yg) / 2
    g += f'<div class="a" style="left:{rx}mm;top:{ydiv:.2f}mm;width:{85-pe-5}mm;height:.12mm;background:#3B5687"></div>'
    g += row(yg, None, f'<span><span style="font:700 5pt/1 M;color:{LIGHT};letter-spacing:.12em;margin-right:2.2mm">GSTIN</span><span style="letter-spacing:.03em">{C["gstin"]}</span></span>')
    sw3 = 20; sh3 = sw3 / sa; q3 = 12
    F['g'] = f'''<div class="pg">
{bgf}
<img class="a" src="{data_uri(st)}" style="left:{cx-sw3/2:.3f}mm;top:{y0}mm;width:{sw3}mm;height:{sh3:.3f}mm">
<div class="a" style="left:{cx-16}mm;width:32mm;top:{y0+sh3+3.2:.3f}mm;text-align:center;font:700 4.8pt/2.3mm M;color:{NAVY};letter-spacing:.06em">{DESC}</div>
<div class="a" style="left:{cx-q3/2-.6:.3f}mm;top:{o+50-q3-.6:.3f}mm;width:{q3+1.2}mm;height:{q3+1.2}mm;background:#fff"></div>
<img class="a" src="{data_uri(wa)}" style="left:{cx-q3/2:.3f}mm;top:{o+50-q3:.3f}mm;width:{q3}mm;height:{q3}mm">
{g}
</div>'''
    # H (21 Dec): layout G brought in line with the final catalogue: catalogue icons (white on Navy),
    # new address (4 lines), website without www, GSTIN with its icon, catalogue tagline under the logo.
    TXT = 'font:500 6pt/1 M;color:#fff;white-space:nowrap'
    rxh = o + 42.5
    def rowh(y, k, text, rh=3.6):
        ic = f'<img class="a" src="{cic(k)}" style="left:{rxh}mm;top:{y + (rh-2.8)/2:.2f}mm;width:2.8mm;height:2.8mm">' if k else ''
        return ic + f'<div class="a" style="left:{rxh+4.6}mm;top:{y}mm;height:{rh}mm;display:flex;align-items:center;{TXT}">{text}</div>'
    h = f'<div class="a" style="left:{rxh}mm;top:{o+5}mm;height:4mm;display:flex;align-items:center;font:700 10pt/1 M;color:#fff">{C["name"]}</div>'
    h += f'<div class="a" style="left:{rxh}mm;top:{o+10.4}mm;width:8mm;height:.45mm;background:{BLUE}"></div>'
    for i, (k, t) in enumerate((('phone', C['phone']), ('mail', C['email']), ('web', C['web']))):
        h += rowh(o + 13.6 + i * 4.2, k, t)
    for i, t in enumerate(C['addr']):
        h += rowh(o + 27.4 + i * 3.4, 'pin' if i == 0 else None, t, 3.4)
    h += f'<div class="a" style="left:{rxh}mm;top:{o+44.2}mm;width:{85-42.5}mm;height:.12mm;background:#3B5687"></div>'
    h += rowh(o + 46.4, 'gst', f'<span style="font:700 5pt/1 M;color:{LIGHT};letter-spacing:.12em;margin-right:2mm">GSTIN</span><span style="letter-spacing:.03em">{C["gstin"]}</span>')
    peh = 37.5; cxh = o + peh / 2
    hw_navy = hardware([('gear', o+86, o+50, 8.5, 0), ('nut', o+76, o+56, 4.2, 12), ('elbow', o+83, o+7.5, 4.2, 0),
                        ('flange', o+94, o+33, 5, 0)], '#1D4486', .32)
    hw_white = hardware([('spanner', o-3, o+54, 2.4, -18), ('nut', o+33, o+55, 3, 0), ('washer', o+2.2, o+2, 2.2, 0)], '#E3E8F0', .35)
    bgh = (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
           f'{hw_white}<rect x="{o+peh}" y="0" width="{PW}" height="{PH}" fill="{NAVY}"/>{hw_navy}'
           f'<rect x="{o+peh}" y="0" width=".7" height="{PH}" fill="{BLUE}"/></svg>')
    q3 = 12; sw3 = 20; sh3 = sw3 / sa
    F['h'] = f'''<div class="pg">
{bgh}
<img class="a" src="{data_uri(st)}" style="left:{cxh-sw3/2:.3f}mm;top:{o+5}mm;width:{sw3}mm;height:{sh3:.3f}mm">
<div class="a" style="left:{cxh-16}mm;width:32mm;top:{o+5+sh3+2.8:.3f}mm;text-align:center;font:700 4.4pt/2.2mm M;color:{NAVY};letter-spacing:.04em">INDUSTRIAL HARDWARE SUPPLIES<br>&amp; ENGINEERING SOLUTIONS</div>
<div class="a" style="left:{cxh-q3/2-.6:.3f}mm;top:{o+50-q3-.6:.3f}mm;width:{q3+1.2}mm;height:{q3+1.2}mm;background:#fff"></div>
<img class="a" src="{data_uri(wa)}" style="left:{cxh-q3/2:.3f}mm;top:{o+50-q3:.3f}mm;width:{q3}mm;height:{q3}mm">
{h}
</div>'''
    # I (21 Dec): the catalogue cover in miniature: two-line logo + title-case tagline on white,
    # blue/Navy corner with the WhatsApp QR, Navy contact panel in two columns with catalogue icons.
    two, ta = trimmed_svg(f'{ROOT}/brand/01-logos/horizontal-two-line/svg/metrix-horizontal-two-line-primary.svg')
    lw = 31; lh = lw / ta; pt = o + 25.6   # panel top
    def rowi(x, y, k, text, rh=3.6, bold=False, sz=5.8):
        ic = f'<img class="a" src="{cic(k)}" style="left:{x}mm;top:{y + (rh-2.8)/2:.2f}mm;width:2.8mm;height:2.8mm">' if k else ''
        return ic + f'<div class="a" style="left:{x+4.6}mm;top:{y}mm;height:{rh}mm;display:flex;align-items:center;font:{700 if bold else 500} {6.4 if bold else sz}pt/1 M;color:#fff;white-space:nowrap">{text}</div>'
    P = 4.15; y1 = pt + 5.6
    left = rowi(o+5, y1, 'user', C['name'], bold=True) + ''.join(rowi(o+5, y1 + (i+1)*P, k, t) for i, (k, t) in enumerate((('phone', C['phone']), ('mail', C['email']), ('web', C['web']))))
    xr = o + 49.6
    right = rowi(xr, y1, 'gst', f'<span style="font:700 4.8pt/1 M;color:{LIGHT};letter-spacing:.12em;margin-right:1.6mm">GSTIN</span>{C["gstin"]}')
    right += ''.join(rowi(xr, y1 + P + i * 3.1, 'pin' if i == 0 else None, t, 3.1, sz=5.6) for i, t in enumerate(C['addr']))
    cor = (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
           f'<polygon points="{PW-30},0 {PW},0 {PW},{o+22}" fill="{NAVY}"/><polygon points="{PW-12},0 {PW},0 {PW},{o+7}" fill="{BLUE}"/>'
           f'<rect x="0" y="{pt}" width="{PW}" height="{PH}" fill="{NAVY}"/><rect x="0" y="{pt}" width="{PW}" height=".6" fill="{BLUE}"/>'
           f'{hardware([("gear", o+87, o+53, 7, 0)], "#1D4486", .3)}</svg>')
    qi = 12.4
    F['i'] = f'''<div class="pg">
{cor}
<img class="a" src="{data_uri(two)}" style="left:{o+5}mm;top:{o+5}mm;width:{lw}mm;height:{lh:.3f}mm">
<div class="a" style="left:{o+5}mm;top:{o+5+lh+2.6:.3f}mm;font:700 6.6pt/3.1mm M;color:{NAVY}">Industrial Hardware Supplies &amp;<br>Engineering Solutions</div>
<div class="a" style="left:{o+85-qi-.7:.3f}mm;top:{o+5-.7}mm;width:{qi+1.4}mm;height:{qi+1.4}mm;background:#fff;border-radius:.6mm"></div>
<img class="a" src="{data_uri(wa)}" style="left:{o+85-qi:.3f}mm;top:{o+5}mm;width:{qi}mm;height:{qi}mm">
<div class="a" style="left:{o+85-qi-.7:.3f}mm;width:{qi+1.4}mm;top:{o+5+qi+1.6:.3f}mm;text-align:center;font:700 3.9pt/1 M;color:{NAVY};letter-spacing:.08em">WHATSAPP</div>
<div class="a" style="left:{o+47.0}mm;top:{y1+.3:.2f}mm;width:.12mm;height:{P*3+3.0:.2f}mm;background:#3B5687"></div>
{left}{right}
</div>'''
    return F

def build_html():
    logo, la = trimmed_svg(f'{ROOT}/brand/01-logos/horizontal-two-line/svg/metrix-horizontal-two-line-primary.svg')
    mark, ma = trimmed_svg(f'{ROOT}/brand/01-logos/mark/svg/metrix-mark-primary.svg')
    o = B  # trim offset
    LW = 37  # logo width mm (min for two-line logo is 25 mm)
    panel = 25.5  # navy panel top, from trim top
    css = f'''{font_face()}
@page{{size:{PW}mm {PH}mm;margin:0}} *{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{PW}mm;background:#fff}} body{{font-family:M;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:{PW}mm;height:{PH}mm;overflow:hidden;page-break-after:always;background:#fff}}
.a{{position:absolute;display:block}}
.nm{{font:700 10pt/1 M;color:{NAVY};letter-spacing:.01em}} .rl{{font:500 6.5pt/1 M;color:{GREY};margin-top:1.4mm;letter-spacing:.04em}}
.ds{{font:600 5.6pt/1 M;color:{GREY};letter-spacing:.11em;text-transform:uppercase}}
.ln{{font:500 6.4pt/1 M;color:#fff;display:flex;align-items:center;white-space:nowrap;height:3.5mm}}
.ln img{{width:2.6mm;height:2.6mm;margin-right:1.8mm;flex:none}}
.ad{{font:500 6.1pt/4.8mm M;color:#fff;white-space:nowrap}} .lb{{font:700 5.4pt/1 M;color:{LIGHT};letter-spacing:.11em}}
.bp .ln{{font-size:5.6pt}} .hd{{font:700 6pt/1 M;color:{NAVY};letter-spacing:.14em}}
'''
    front = f'''<div class="pg">
<img class="a" src="{data_uri(logo)}" style="left:{o+5}mm;top:{o+5.2}mm;width:{LW}mm;height:{LW/la:.3f}mm">
<div class="a" style="right:{o+5}mm;top:{o+6.2}mm;text-align:right"><div class="nm">{C['name']}</div><div class="rl">{C['role']}</div></div>
<div class="a ds" style="left:{o+5}mm;top:{o+19.4}mm">{C['descriptor']}</div>
<div class="a" style="left:0;top:{o+panel}mm;width:{PW}mm;height:{PH}mm;background:{NAVY}"></div>
<div class="a" style="left:0;top:{o+panel}mm;width:{PW}mm;height:0.7mm;background:{BLUE}"></div>
<div class="a" style="left:{o+5}mm;top:{o+panel+4.1}mm">
  <div class="ln"><img src="{icon('phone')}">{C['phone']}</div>
  <div class="ln" style="margin-top:1.3mm"><img src="{icon('mail')}">{C['email']}</div>
  <div class="ln" style="margin-top:1.3mm"><img src="{icon('web')}">{C['web']}</div>
  <div class="ln" style="margin-top:1.3mm"><span class="lb" style="width:2.6mm;margin-right:1.8mm"></span><span class="lb">GSTIN&nbsp;&nbsp;</span><span style="letter-spacing:.03em">{C['gstin']}</span></div>
</div>
<div class="a" style="left:{o+49.5}mm;top:{o+panel+3.45}mm;display:flex">
  <img src="{icon('pin')}" style="width:2.6mm;height:2.6mm;margin:1.1mm 1.8mm 0 0;flex:none">
  <div class="ad">{'<br>'.join(C['addr'])}</div>
</div>
</div>'''
    front = fronts(o, logo, la)[FRONT]
    gx, gy, gw, gh = o + 5, o + 11.2, 80, 33.4
    by = o + 45.6   # bottom band top
    band = (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
            f'<rect x="0" y="{by}" width="{PW}" height="{PH-by}" fill="{NAVY}"/>'
            f'<polygon points="{o+80.6},{PH} {o+84.6},{by} {o+86.6},{by} {o+82.6},{PH}" fill="{BLUE}"/>'
            f'<polygon points="{o+83.8},{PH} {o+87.8},{by} {PW},{by} {PW},{PH}" fill="#1C4183"/>'
            f'<rect x="0" y="{by}" width="{PW}" height=".5" fill="{BLUE}"/></svg>')
    back = f'''<div class="pg">
<img class="a" src="{data_uri(mark)}" style="left:{o+5}mm;top:{o+4.6}mm;width:{3.6*ma:.3f}mm;height:3.6mm">
<div class="a hd" style="left:{o+5+3.6*ma+2}mm;top:{o+5.45}mm">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+5.45}mm;font:600 6pt/1 M;color:{GREY};letter-spacing:.1em">AND MANY MORE</div>
{brand_tiles(o + 5, o + 10.8, 80, 33.6, 5, 4)}
{band}
<div class="a" style="left:{o+5}mm;top:{by+.5}mm;height:{H+o-by-.5}mm;display:flex;align-items:center;font:600 6.2pt/1 M;color:#fff;letter-spacing:.06em;white-space:nowrap">{C['web']}</div>
<div class="a" style="right:{o+11.5}mm;top:{by+.5}mm;height:{H+o-by-.5}mm;display:flex;align-items:center;font:600 6.2pt/1 M;color:#fff;letter-spacing:.06em;white-space:nowrap">{C['phone']}</div>
</div>'''
    LB = f'font:700 4.4pt/1 M;color:{LIGHT};letter-spacing:.12em;white-space:nowrap'
    TX = 'font:500 5.3pt/1 M;color:#fff;white-space:nowrap;letter-spacing:.01em'
    def bandsvg(by):
        return (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
                f'<rect x="0" y="{by}" width="{PW}" height="{PH-by}" fill="{NAVY}"/>'
                f'<polygon points="{o+80.6},{PH} {o+84.6},{by} {o+86.6},{by} {o+82.6},{PH}" fill="{BLUE}"/>'
                f'<polygon points="{o+83.8},{PH} {o+87.8},{by} {PW},{by} {PW},{PH}" fill="#1C4183"/>'
                f'<rect x="0" y="{by}" width="{PW}" height=".5" fill="{BLUE}"/></svg>')
    head = f'''<img class="a" src="{data_uri(mark)}" style="left:{o+5}mm;top:{o+4.6}mm;width:{3.6*ma:.3f}mm;height:3.6mm">
<div class="a hd" style="left:{o+5+3.6*ma+2}mm;top:{o+5.45}mm">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+5.45}mm;font:600 6pt/1 M;color:{GREY};letter-spacing:.1em">AND MANY MORE</div>'''
    def lrow(y, label, text, lw=15.5):
        return (f'<div class="a" style="left:{o+5}mm;top:{y}mm;height:3mm;display:flex;align-items:center;{LB}">{label}</div>'
                f'<div class="a" style="left:{o+5+lw}mm;top:{y}mm;height:3mm;display:flex;align-items:center;{TX}">{text}</div>')
    if BACK == 'b':   # both lines in a taller Navy band; web/phone already on the front
        by = o + 41.6
        back = f'''<div class="pg">{head}
{brand_tiles(o + 5, o + 10.4, 80, 30.2, 5, 4)}
{bandsvg(by)}
{lrow(by + 2.9, 'PRODUCTS', PRODUCTS)}
{lrow(by + 7.6, 'INDUSTRIES', INDUSTRIES)}
</div>'''
    elif BACK == 'c':  # products as a light strip under the header, industries in the band
        by = o + 47.2
        back = f'''<div class="pg">{head}
<div class="a" style="left:{o+5}mm;top:{o+10.2}mm;width:80mm;height:4.4mm;background:#EEF2F8;display:flex;align-items:center;justify-content:center;font:600 5.2pt/1 M;color:{NAVY};white-space:nowrap">{PRODUCTS}</div>
{brand_tiles(o + 5, o + 15.4, 80, 30.6, 5, 4)}
{bandsvg(by)}
<div class="a" style="left:{o+5}mm;top:{by+.5}mm;height:{H+o-by-.5}mm;display:flex;align-items:center;white-space:nowrap"><span style="{LB};margin-right:2.4mm">INDUSTRIES WE SERVE</span><span style="{TX}">{INDUSTRIES}</span></div>
</div>'''
    if BACK == 'd':   # three sections on one left edge: products (Mist strip), brands, industries (Navy band)
        SL = 'font:700 4.5pt/1 M;letter-spacing:.14em;white-space:nowrap'
        PL = f'font:600 5pt/1 M;color:{NAVY};white-space:nowrap'
        by = o + 47.4
        strip = f'<div class="a" style="left:0;top:0;width:{PW}mm;height:{o+12.6}mm;background:#EEF2F8"></div>'
        back = f'''<div class="pg">{strip}
<div class="a" style="left:{o+5}mm;top:{o+3.6}mm;{SL};color:{GREY}">PRODUCTS WE SUPPLY</div>
<div class="a" style="left:{o+5}mm;top:{o+6.3}mm;{PL}">{PRODUCT_LINES[0]}</div>
<div class="a" style="left:{o+5}mm;top:{o+9.2}mm;{PL}">{PRODUCT_LINES[1]}</div>
<div class="a" style="left:{o+5}mm;top:{o+15.2}mm;{SL};color:{GREY}">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+15.2}mm;{SL};color:{GREY}">AND MANY MORE</div>
{brand_tiles(o + 5, o + 17.6, 80, 28.8, 5, 4)}
{bandsvg(by)}
<div class="a" style="left:{o+5}mm;top:{by+.5}mm;height:{H+o-by-.5}mm;display:flex;align-items:center;white-space:nowrap"><span style="{SL};color:{LIGHT};margin-right:2.4mm">INDUSTRIES</span><span style="font:500 5pt/1 M;color:#fff">{INDUSTRY_LINE}</span></div>
</div>'''
    PROD6 = [('hose', 'Hoses &amp;<br>Fittings'), ('valve', 'Valves &amp;<br>Flow Control'), ('cylinder', 'Pneumatics &amp;<br>Hydraulics'),
             ('gasket', 'Gaskets &amp;<br>PTFE'), ('bearing', 'Bearings &amp;<br>Transmission'), ('bolt', 'Fasteners'), ('tools', 'Tools &amp;<br>Safety')]
    hwbg = lambda items, col: (f'<svg class="a" style="left:0;top:0;width:{PW}mm;height:{PH}mm" viewBox="0 0 {PW} {PH}" xmlns="http://www.w3.org/2000/svg">'
                               f'{hardware(items, col, .32)}</svg>')
    if BACK == 'e':   # E: full Navy, logos on white tiles, products line at the foot
        back = f'''<div class="pg" style="background:{NAVY}">
{hwbg([('gear', o+88, o+-1, 7, 0), ('nut', o-1.5, o+54, 3.6, 10)], '#1C4183')}
<img class="a" src="{data_uri(trimmed_svg(f'{ROOT}/brand/01-logos/mark/svg/metrix-mark-reversed-colour.svg')[0])}" style="left:{o+5}mm;top:{o+4.6}mm;width:{3.6*ma:.3f}mm;height:3.6mm">
<div class="a hd" style="left:{o+5+3.6*ma+2}mm;top:{o+5.45}mm;color:#fff">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+5.45}mm;font:600 6pt/1 M;color:{LIGHT};letter-spacing:.1em">AND MANY MORE</div>
{brand_tiles(o + 4.4, o + 10.6, 81.2, 34.4, 5, 4, tiles='#fff', gap=1.3, pad=(3.6, 2.8))}
<div class="a" style="left:{o+5}mm;top:{o+46.6}mm;width:80mm;height:.12mm;background:#3B5687"></div>
<div class="a" style="left:{o+5}mm;top:{o+48.4}mm;width:80mm;height:3.2mm;display:flex;align-items:center;justify-content:space-between;font:600 4.9pt/1 M;color:{LIGHT};letter-spacing:.06em;white-space:nowrap">
<span>HOSES</span><span style="color:{BLUE}">•</span><span>VALVES</span><span style="color:{BLUE}">•</span><span>PNEUMATICS</span><span style="color:{BLUE}">•</span><span>HYDRAULICS</span><span style="color:{BLUE}">•</span><span>BEARINGS</span><span style="color:{BLUE}">•</span><span>FASTENERS</span><span style="color:{BLUE}">•</span><span>TOOLS</span></div>
</div>'''
    elif BACK == 'j':  # J (21 Dec): E with real product photos from the catalogue on white tiles
        n = len(PHOTOS); cw = 81.2 / n; ty = o + 40.0; th = 7.0
        ph = ''
        for i, (f, t) in enumerate(PHOTOS):
            x = o + 4.4 + i * cw + .6; w = cw - 1.2
            im = Image.open(f'{ROOT}/visiting-card/assets/products/{f}.png'); a = im.width / im.height
            iw, ih = (w - 1.0, (w - 1.0) / a) if a > (w - 1.0) / (th - 1.0) else ((th - 1.0) * a, th - 1.0)
            ph += (f'<div class="a" style="left:{x:.3f}mm;top:{ty}mm;width:{w:.3f}mm;height:{th}mm;background:#fff;border-radius:.8mm"></div>'
                   f'<img class="a" src="file://{ROOT}/visiting-card/assets/products/{f}.png" style="left:{x + (w-iw)/2:.3f}mm;top:{ty + (th-ih)/2:.3f}mm;width:{iw:.3f}mm;height:{ih:.3f}mm">'
                   f'<div class="a" style="left:{x-.6:.3f}mm;width:{cw:.3f}mm;top:{ty+th+1.1:.2f}mm;text-align:center;font:700 3.6pt/1 M;color:{LIGHT};letter-spacing:.06em">{t}</div>')
        back = f'''<div class="pg" style="background:{NAVY}">
{hwbg([('gear', o+88, o+-1, 7, 0)], '#1C4183')}
<img class="a" src="{data_uri(trimmed_svg(f'{ROOT}/brand/01-logos/mark/svg/metrix-mark-reversed-colour.svg')[0])}" style="left:{o+5}mm;top:{o+4.6}mm;width:{3.6*ma:.3f}mm;height:3.6mm">
<div class="a hd" style="left:{o+5+3.6*ma+2}mm;top:{o+5.45}mm;color:#fff">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+5.45}mm;font:600 6pt/1 M;color:{LIGHT};letter-spacing:.1em">AND MANY MORE</div>
{brand_tiles(o + 4.4, o + 10.2, 81.2, 28.8, 5, 4, tiles='#fff', gap=1.2, pad=(3.4, 2.2))}
{ph}
</div>'''
    elif BACK == 'h':  # H: E + a row of product icons at the foot
        P7 = [('hose', 'HOSES'), ('valve', 'VALVES'), ('cylinder', 'PNEUMATICS'), ('gasket', 'GASKETS'),
              ('bearing', 'BEARINGS'), ('bolt', 'FASTENERS'), ('tools', 'TOOLS')]
        n = len(P7); iw = 80 / n; cy = o + 42.4; d = 5.2
        icons = ''.join(
            f'<div class="a" style="left:{o+5+i*iw+iw/2-d/2:.3f}mm;top:{cy}mm;width:{d}mm;height:{d}mm;border-radius:50%;background:#1C4183;border:.15mm solid {BLUE};box-sizing:border-box"></div>'
            f'<svg class="a" style="left:{o+5+i*iw+iw/2-1.75:.3f}mm;top:{cy+d/2-1.75:.3f}mm;width:3.5mm;height:3.5mm" viewBox="0 0 10 10" xmlns="http://www.w3.org/2000/svg">{product_icon(k, "#fff", .6)}</svg>'
            f'<div class="a" style="left:{o+5+i*iw:.3f}mm;width:{iw:.3f}mm;top:{cy+d+1.0:.3f}mm;text-align:center;font:600 3.7pt/1 M;color:{LIGHT};letter-spacing:.05em;white-space:nowrap">{t}</div>'
            for i, (k, t) in enumerate(P7))
        back = f'''<div class="pg" style="background:{NAVY}">
{hwbg([('gear', o+88, o+-1, 7, 0), ('nut', o-1.5, o+54, 3.6, 10)], '#1C4183')}
<img class="a" src="{data_uri(trimmed_svg(f'{ROOT}/brand/01-logos/mark/svg/metrix-mark-reversed-colour.svg')[0])}" style="left:{o+5}mm;top:{o+4.6}mm;width:{3.6*ma:.3f}mm;height:3.6mm">
<div class="a hd" style="left:{o+5+3.6*ma+2}mm;top:{o+5.45}mm;color:#fff">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+5.45}mm;font:600 6pt/1 M;color:{LIGHT};letter-spacing:.1em">AND MANY MORE</div>
{brand_tiles(o + 4.4, o + 10.4, 81.2, 30.2, 5, 4, tiles='#fff', gap=1.2, pad=(3.4, 2.4))}
{icons}
</div>'''
    elif BACK == 'f':  # F: product icon bar on Navy at the top, logo grid on white below
        n = len(PROD6); iw = 80 / n
        icons = ''.join(
            f'<svg class="a" style="left:{o+5+i*iw+iw/2-2.9:.3f}mm;top:{o+3.6}mm;width:5.8mm;height:5.8mm" viewBox="0 0 10 10" xmlns="http://www.w3.org/2000/svg">{product_icon(k, "#fff", .45)}</svg>'
            f'<div class="a" style="left:{o+5+i*iw:.3f}mm;width:{iw:.3f}mm;top:{o+10.4}mm;text-align:center;font:600 3.9pt/1.25 M;color:{LIGHT};letter-spacing:.02em">{t}</div>'
            for i, (k, t) in enumerate(PROD6))
        seps = ''.join(f'<div class="a" style="left:{o+5+i*iw:.3f}mm;top:{o+4.2}mm;width:.1mm;height:9.6mm;background:#2E4F8E"></div>' for i in range(1, n))
        back = f'''<div class="pg">
<div class="a" style="left:0;top:0;width:{PW}mm;height:{o+16.4}mm;background:{NAVY}"></div>
<div class="a" style="left:0;top:{o+16.4}mm;width:{PW}mm;height:.6mm;background:{BLUE}"></div>
{icons}{seps}
<div class="a" style="left:{o+5}mm;top:{o+19.6}mm;font:700 4.6pt/1 M;color:{NAVY};letter-spacing:.14em">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+19.6}mm;font:700 4.6pt/1 M;color:{GREY};letter-spacing:.14em">AND MANY MORE</div>
{brand_tiles(o + 4.4, o + 22.2, 81.2, 28.6, 5, 4, tiles='#F1F4F9', gap=1.1, pad=(3.4, 2.4))}
</div>'''
    elif BACK == 'g':  # G: white, tiles, slim Navy side band with icons
        back = f'''<div class="pg">
<div class="a" style="left:0;top:0;width:{o+15}mm;height:{PH}mm;background:{NAVY}"></div>
<div class="a" style="left:{o+15}mm;top:0;width:.6mm;height:{PH}mm;background:{BLUE}"></div>
{''.join(f'<svg class="a" style="left:{o+3.2}mm;top:{o+3.4+i*7.15:.2f}mm;width:4.6mm;height:4.6mm" viewBox="0 0 10 10" xmlns="http://www.w3.org/2000/svg">{product_icon(k, "#fff", .5)}</svg>' for i, (k, t) in enumerate(PROD6))}
<div class="a" style="left:{o+19.5}mm;top:{o+5}mm;font:700 6pt/1 M;color:{NAVY};letter-spacing:.14em">BRANDS WE DEAL IN</div>
<div class="a" style="right:{o+5}mm;top:{o+5.1}mm;font:600 5pt/1 M;color:{GREY};letter-spacing:.1em">AND MANY MORE</div>
{brand_tiles(o + 18.8, o + 9.6, 66.6, 40.6, 5, 4, tiles='#F1F4F9', gap=1.1, pad=(2.6, 2.6))}
</div>'''
    p = f'{TMP}/card.html'
    open(p, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{front}{back}</body></html>')
    return p

RENDER = r'''
const {chromium} = require('playwright');
(async () => {
  const [, , html, pdf, png1, png2, pw, ph] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({deviceScaleFactor: 1});
  await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.pdf({path: pdf, width: pw + 'mm', height: ph + 'mm', printBackground: true, preferCSSPageSize: true});
  await b.close();
})();'''

# ---- CMYK conversion (brand formula, full GCR; same as catalog/source/scripts/tocmyk.py) ----
def cmyk(r, g, b):
    k = 1 - max(r, g, b)
    if k >= 0.9999: return (0, 0, 0, 1)
    return ((1-r-k)/(1-k), (1-g-k)/(1-k), (1-b-k)/(1-k), k)

def conv_stream(owner):
    out = []
    for operands, op in pikepdf.parse_content_stream(owner):
        o = str(op)
        if o in ('rg', 'RG'):
            out.append(([round(v, 4) for v in cmyk(*[float(x) for x in operands])], Operator('k' if o == 'rg' else 'K')))
        elif o in ('g', 'G'):
            out.append(([0, 0, 0, round(1 - float(operands[0]), 4)], Operator('k' if o == 'g' else 'K')))
        else:
            out.append((operands, op))
    return pikepdf.unparse_content_stream(out)

def conv_image(pdf, x):
    if x.get('/ColorSpace') == Name.DeviceCMYK: return
    from pikepdf import PdfImage
    im = PdfImage(x).as_pil_image().convert('RGB')
    a = np.asarray(im).astype(np.float32) / 255
    k = 1 - a.max(axis=2); d = np.where(k < 0.9999, 1 - k, 1)
    c = (1 - a[..., 0] - k) / d; m = (1 - a[..., 1] - k) / d; y = (1 - a[..., 2] - k) / d
    arr = (np.clip(np.stack([c, m, y, k], 2), 0, 1) * 255 + 0.5).astype(np.uint8)
    x.write(zlib.compress(arr.tobytes(), 9), filter=Name.FlateDecode)
    x.ColorSpace = Name.DeviceCMYK; x.BitsPerComponent = 8
    for key in ('/DecodeParms', '/Decode', '/Intent'):
        if key in x: del x[key]

def walk(res, pdf):
    for _, x in (res.get('/XObject', {}) or {}).items():
        st = x.get('/Subtype')
        if st == '/Form':
            x.write(conv_stream(x))
            if '/Group' in x: x.Group.CS = Name.DeviceCMYK
            walk(x.get('/Resources', {}), pdf)
        elif st == '/Image':
            conv_image(pdf, x)
    for _, pat in (res.get('/Pattern', {}) or {}).items():
        pass

def to_cmyk(src, dst):
    pdf = pikepdf.open(src)
    mm = 72 / 25.4
    for page in pdf.pages:
        page.contents_coalesce(); page.Contents.write(conv_stream(page))
        if '/Group' in page.obj: page.obj.Group.CS = Name.DeviceCMYK
        walk(page.Resources, pdf)
        page.obj.TrimBox = [B*mm, B*mm, (B+W)*mm, (B+H)*mm]
        page.obj.BleedBox = [0, 0, PW*mm, PH*mm]
    pdf.docinfo['/Title'] = 'Metrix Enterprises visiting card, 90 x 55 mm, 3 mm bleed, CMYK (page 1 front, page 2 back)'
    pdf.docinfo['/Author'] = 'Metrix Enterprises'
    pdf.save(dst)

def crop_marks(src, dst, slug=10):
    """Same artwork on a larger sheet with crop marks (0.25 pt registration) and a slug line."""
    mm = 72 / 25.4
    srcpdf = pikepdf.open(src); out = pikepdf.new()
    SW, SH = PW + 2*slug, PH + 2*slug
    for i, sp in enumerate(srcpdf.pages):
        form = out.copy_foreign(sp.as_form_xobject())
        pg = out.add_blank_page(page_size=(SW*mm, SH*mm))
        pg.Resources = pikepdf.Dictionary(XObject=pikepdf.Dictionary(Fm0=form))
        ox, oy = slug*mm, slug*mm
        tl, tb, tr, tt = (slug+B)*mm, (slug+B)*mm, (slug+B+W)*mm, (slug+B+H)*mm
        L0, L1 = (slug - 1)*mm, (slug - 1 - 6)*mm  # marks stop 1 mm outside the bleed... measured from sheet edge below
        s = f'q 1 0 0 1 {ox} {oy} cm /Fm0 Do Q\nq 0.25 w 1 1 1 1 K\n'
        g = (B + 1) * mm   # gap: marks start 1 mm outside the bleed edge
        ln = 6 * mm
        for x in (tl, tr):
            s += f'{x} {tb - g} m {x} {tb - g - ln} l S {x} {tt + g} m {x} {tt + g + ln} l S\n'
        for y in (tb, tt):
            s += f'{tl - g} {y} m {tl - g - ln} {y} l S {tr + g} {y} m {tr + g + ln} {y} l S\n'
        s += 'Q\n'
        side = 'FRONT' if i == 0 else 'BACK'
        s += f'BT /F1 5 Tf 0 0 0 1 k {(slug+B+W/2-30)*mm} {2.5*mm} Td (Metrix Enterprises visiting card  {side}  {W} x {H} mm  bleed {B} mm  CMYK) Tj ET\n'
        pg.Resources.Font = pikepdf.Dictionary(F1=pikepdf.Dictionary(Type=Name.Font, Subtype=Name.Type1, BaseFont=Name.Helvetica))
        pg.Contents = out.make_stream(s.encode())
        pg.obj.TrimBox = [tl, tb, tr, tt]
        pg.obj.BleedBox = [ox, oy, ox + PW*mm, oy + PH*mm]
    out.docinfo['/Title'] = 'Metrix Enterprises visiting card with crop marks (page 1 front, page 2 back)'
    out.save(dst)

def screen_pdf(src, dst):
    """RGB, trimmed to 90 x 55 mm, for WhatsApp/email."""
    mm = 72 / 25.4
    pdf = pikepdf.open(src)
    for page in pdf.pages:
        page.obj.MediaBox = page.obj.CropBox = [B*mm, B*mm, (B+W)*mm, (B+H)*mm]
    pdf.docinfo['/Title'] = 'Metrix Enterprises visiting card (screen)'
    pdf.save(dst)

def previews(cmyk_pdf, tag):
    # render the CMYK print file itself (what the printer gets), crop to trim
    dpi = 600
    subprocess.run(['pdftoppm', '-r', str(dpi), '-png', cmyk_pdf, f'{TMP}/p'], check=True)
    px = dpi / 25.4
    sides = []
    for i, side in ((1, 'front'), (2, 'back')):
        im = Image.open(f'{TMP}/p-{i}.png').convert('RGB')
        t = im.crop((round(B*px), round(B*px), round((B+W)*px), round((B+H)*px)))
        t.save(f'{OUT}/png/metrix-visiting-card{tag}-{side}.png', optimize=True)
        sides.append(t)
    # presentation: both sides on a soft background with shadow
    from PIL import ImageFilter, ImageDraw
    s = 0.6; cw, ch = int(sides[0].width * s), int(sides[0].height * s)
    pad = 120; bg = Image.new('RGB', (cw + 2*pad, 2*ch + 3*pad), '#E9EDF4')
    for j, im in enumerate(sides):
        x, y = pad, pad + j*(ch + pad)
        sh = Image.new('L', bg.size, 0); ImageDraw.Draw(sh).rectangle([x+10, y+18, x+cw+10, y+ch+18], fill=90)
        sh = sh.filter(ImageFilter.GaussianBlur(22)); bg.paste(Image.new('RGB', bg.size, '#9AA6BB'), (0, 0), sh)
        bg.paste(im.resize((cw, ch), Image.LANCZOS), (x, y))
    bg.save(f'{OUT}/png/metrix-visiting-card{tag}-both-sides.png', optimize=True)

if __name__ == '__main__':
    tag = ('' if EMAIL_MODE == 'gmail' else '-domain-email') + ('' if '--front' not in sys.argv else f'-front-{FRONT}')
    if '--review' in sys.argv:
        OUT = os.path.join(ROOT, 'visiting-card', 'review'); os.makedirs(f'{OUT}/pdf', exist_ok=True); os.makedirs(f'{OUT}/png', exist_ok=True)
    html = build_html()
    js = f'{TMP}/render.js'; open(js, 'w').write(RENDER)
    rgb = f'{TMP}/card-rgb.pdf'
    subprocess.run(['node', js, html, rgb, '', '', str(PW), str(PH)], check=True, cwd='/tmp')
    base = f'{OUT}/pdf/metrix-visiting-card{tag}'
    to_cmyk(rgb, f'{base}-print-cmyk-bleed.pdf')
    crop_marks(f'{base}-print-cmyk-bleed.pdf', f'{base}-print-cmyk-cropmarks.pdf')
    screen_pdf(rgb, f'{base}-screen.pdf')
    previews(f'{base}-print-cmyk-bleed.pdf', tag)
    print('done', base)
