"""Builds both Metrix catalogues as HTML (then render.js -> PDF/PNG).
  print   : 8 pages A4, 3 mm bleed  -> catalog/source/html/print.html
  screen8 : same 8 pages at trim     -> catalog/source/html/print-preview.html
  detail  : 24 pages A4 at trim      -> catalog/source/html/detailed.html
Grid: A4, 15 mm margins, 12 columns, 5 mm gutter, 4 mm baseline (grid.py)."""
import re, os, json
from grid import *
from data import CATS, GROUPS, PRINT_PAGES, INDUSTRIES, PROMISES
from illus import svg as illus
from photos import PHOTOS
from dk_photos import DK
USE_DK = [False]
DK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'dk-photos')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
B = '../../../brand'
NAVY, BLUE, GREY, LSTEEL, MIST, WHITE = '#0A2D6B', '#007BFF', '#6B7280', '#C9D3E6', '#EAF2FF', '#FFFFFF'
NAVY2 = '#16418F'
G900, G700, G100, G50 = '#30333A', '#4B505A', '#E1E3E6', '#F3F4F5'
CO = {'name': 'Metrix Enterprises', 'desc': 'Industrial Supplies and Engineering Solutions',
      'mob': '+91 63524 71043', 'mob_raw': '+916352471043', 'email': 'themetrixenterprises@gmail.com',
      'addr': ['Shop No. 202, 2nd Floor, R.B. House, Khatri Pole,', 'Opp. Pada Pole, Gandhi Road, Ahmedabad – 380001,', 'Gujarat, India'],
      'prop': 'Mahesh Jaliya', 'gstin': '24COGPJ9918E1ZU', 'web': 'www.metrixenterprises.com'}
CAT = {c['id']: c for c in CATS}
for i, c in enumerate(CATS): c['no'] = f'{i+1:02d}'
GNAME = dict(GROUPS)

# ---------- brand assets ----------
_m = open(ROOT + '/brand/source/assets/m-primary.svg').read()
MP = re.findall(r'fill-rule="evenodd"\s+d="([^"]+)"', _m)
MBOX = (80.0, 80.0, 475.98, 362.843); MW = MBOX[2]-MBOX[0]; MH = MBOX[3]-MBOX[1]
def mark(x, y, h, c0, c1):
    k = h/MH
    return (f'<svg class="abs" style="left:{x}mm;top:{y}mm;width:{MW*k}mm;height:{h}mm" viewBox="{MBOX[0]} {MBOX[1]} {MW} {MH}">'
            f'<path fill="{c0}" fill-rule="evenodd" d="{MP[0]}"/><path fill="{c1}" fill-rule="evenodd" d="{MP[1]}"/></svg>')
H2_VB = (1309.488, 512.431)
def logo2(kind, x, y, ink_w):
    iw = H2_VB[0]-2*H_PAD; ih = H2_VB[1]-2*H_PAD; k = ink_w/iw
    return (f'<img class="abs" alt="Metrix Enterprises" src="{B}/01-logos/horizontal-two-line/svg/metrix-horizontal-two-line-{kind}.svg" '
            f'style="left:{x-H_PAD*k}mm;top:{y-H_PAD*k}mm;width:{H2_VB[0]*k}mm">'), ih*k
ICO = {
       'i_hose': '<path d="M2.5 6 V10 M2.5 8 H8 C12 8 12 16 16 16 H21.5 M21.5 13 V19"/>',
       'i_valve': '<path d="M2.5 18 H8 M16 18 H21.5"/><path d="M8 13 L16 23 M8 23 L16 13"/><path d="M12 18 V6 M8 6 H16"/>',
       'i_hyd': '<path d="M7 8 H19 V16 H7 Z"/><path d="M7 12 H2.5 M19 12 H21.5"/><path d="M12 8 V16"/>',
       'i_pneu': '<path d="M6 5 H18 V19 H6 Z"/><path d="M2.5 12 H6 M18 12 H21.5"/><path d="M10 9 H14 M10 15 H14"/>',
       'i_bear': '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="4"/><path d="M12 2.5 V8 M12 16 V21.5"/>',
       'i_fast': '<path d="M3 7.5 H9 V16.5 H3 Z"/><path d="M9 10 H21.5 V14 H9"/><path d="M13 10 V14 M16 10 V14 M19 10 V14"/>',
       'i_power': '<circle cx="12" cy="12" r="5"/><path d="M12 2.5 V7 M12 17 V21.5 M2.5 12 H7 M17 12 H21.5 M5.3 5.3 L8.5 8.5 M15.5 15.5 L18.7 18.7 M18.7 5.3 L15.5 8.5 M8.5 15.5 L5.3 18.7"/>',
       'i_lift': '<path d="M12 2.5 V9"/><path d="M12 9 C6 9 6 20 13 20 C17.5 20 18 15 14.5 14.5"/>',
       'i_tool': '<path d="M4 21 L13 12"/><path d="M9.5 4 H19 V11 H13.5 Z"/>',
       'i_safe': '<path d="M3 16 C3 8 7 5 12 5 C17 5 21 8 21 16 Z"/><path d="M2.5 16 H21.5 V19.5 H2.5 Z"/><path d="M12 5 V16"/>','phone': '<path d="M7 2.5 H17 V21.5 H7 Z"/><path d="M11 18 H13"/>',
       'contact': '<path d="M2.5 5 H21.5 V19 H2.5 Z"/><path d="M2.5 6 L12 13.5 L21.5 6"/>',
       'location': '<path d="M12 21.5 C12 21.5 5 15 5 9.5 A7 7 0 0 1 19 9.5 C19 15 12 21.5 12 21.5 Z"/><path d="M12 7 H14.5 V12 H9.5 V7 Z" />',
       'global': '<path d="M12 2.5 A9.5 9.5 0 1 0 12 21.5 A9.5 9.5 0 1 0 12 2.5 Z"/><path d="M2.5 12 H21.5"/><path d="M12 2.5 C8 7 8 17 12 21.5 C16 17 16 7 12 2.5"/>',
       'reliability': '<path d="M12 3 L20 6 V12 C20 16.5 16.5 19.5 12 21 C7.5 19.5 4 16.5 4 12 V6 Z"/><path d="M8.5 12 L11 14.5 L15.5 9.5"/>',
       'network': '<path d="M3 3 H8 V8 H3 Z"/><path d="M16 3 H21 V8 H16 Z"/><path d="M9.5 16 H14.5 V21 H9.5 Z"/><path d="M8 5.5 H16 M5.5 8 L9.5 16 M18.5 8 L14.5 16"/>',
       'analytics': '<path d="M3 3 V21 H21"/><path d="M7 15 L11 11 L14 14 L20 7"/><path d="M17 7 H20 V10"/>',
       'precision': '<path d="M12 2.5 L21.5 12 L12 21.5 L2.5 12 Z"/><path d="M12 8 L16 12 L12 16 L8 12 Z"/><path d="M12 2.5 V6 M12 18 V21.5 M2.5 12 H6 M18 12 H21.5"/>'}
def ico(n, c=BLUE, s=6):
    ICO.setdefault('x','')
    return (f'<svg viewBox="0 0 24 24" style="width:{s}mm;height:{s}mm;display:block;flex:none" fill="none" stroke="{c}" stroke-width="2" '
            f'stroke-linecap="square" stroke-linejoin="miter">{ICO[n]}</svg>')
def qr_svg(data, size, fg=NAVY):
    import qrcode
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_L); q.add_data(data); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    d = ''.join(f'M{x} {y}h1v1h-1z' for y, r in enumerate(m) for x, v in enumerate(r) if v)
    return f'<svg viewBox="0 0 {n} {n}" style="width:{size}mm;height:{size}mm;display:block" shape-rendering="crispEdges"><path fill="{fg}" d="{d}"/></svg>'
WA = 'https://wa.me/916352471043'
VCARD = ("BEGIN:VCARD\nVERSION:3.0\nN:Jaliya;Mahesh;;;\nFN:Mahesh Jaliya\nORG:Metrix Enterprises\n"
         f"TEL;TYPE=CELL:{CO['mob_raw']}\nEMAIL:{CO['email']}\n"
         "ADR;TYPE=WORK:;;Shop No. 202, 2nd Floor, R.B. House, Khatri Pole, Opp. Pada Pole, Gandhi Road;Ahmedabad;Gujarat;380001;India\nEND:VCARD")
def ph(t): return f'<span class="ph">[{t}]</span>'
def tel(t=None): return f'<a href="tel:{CO["mob_raw"]}">{t or CO["mob"]}</a>'
def mail(t=None): return f'<a href="mailto:{CO["email"]}">{t or CO["email"]}</a>'

def css(bleed):
    return f'''
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-Regular.woff2);font-weight:400}}
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-Medium.woff2);font-weight:500}}
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-SemiBold.woff2);font-weight:600}}
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-Bold.woff2);font-weight:700}}
@page{{size:{W+2*bleed}mm {H+2*bleed}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#fff;font-family:Montserrat,sans-serif;color:{NAVY};-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:{W+2*bleed}mm;height:{H+2*bleed}mm;overflow:hidden;break-after:page;background:#fff}}
.t{{position:absolute;left:{bleed}mm;top:{bleed}mm;width:{W}mm;height:{H}mm}}
.fb{{position:absolute;left:-{bleed}mm;top:-{bleed}mm;width:{W+2*bleed}mm;height:{H+2*bleed}mm}}
.abs{{position:absolute}} img{{display:block}} a{{color:inherit;text-decoration:none}}
.ov{{font:700 7pt/4mm Montserrat;letter-spacing:.12em;text-transform:uppercase}}
.ph{{color:{BLUE};text-decoration:underline dashed {BLUE};text-decoration-thickness:.25mm;text-underline-offset:.8mm}}
.dark .ph{{color:#66B0FF;text-decoration-color:#66B0FF}}
.li{{font:500 7.5pt/4mm Montserrat;color:{G900};padding-left:3mm;position:relative}}
.li:before{{content:"";position:absolute;left:0;top:1.6mm;width:1.2mm;height:1.2mm;background:{BLUE}}}
.brandimg{{width:20mm;height:9mm;padding:0;justify-content:center;background:#fff;box-sizing:border-box}}.brandimg img{{max-height:5.5mm;max-width:16mm;display:block}}
.brand{{height:7mm;padding:0 2.5mm;border:.25mm solid {G100};display:flex;align-items:center;font:700 7pt/4mm Montserrat;color:{G700};letter-spacing:.02em;white-space:nowrap}}
table.sp{{border-collapse:collapse;width:100%}}
table.sp th{{font:700 6.5pt/4mm Montserrat;letter-spacing:.1em;text-transform:uppercase;color:{GREY};text-align:left;padding:0 3mm 2mm 0;border-bottom:.35mm solid {NAVY}}}
table.sp td{{font:400 8.5pt/4mm Montserrat;color:{G900};padding:2mm 3mm 2mm 0;border-bottom:.2mm solid {G100};vertical-align:top}}
table.sp td:first-child{{font-weight:600;color:{NAVY}}}
'''

# ---------- shared page parts ----------
def header(over, title, dark=False):
    c1 = LSTEEL if dark else BLUE; c2 = '#fff' if dark else NAVY
    return (f'<div class="abs" style="left:{M_IN}mm;top:{M_TOP}mm;width:{span(11)}mm">'
            f'<div class="ov" style="color:{c1}">{over}</div>'
            f'<div style="font:700 18pt/8mm Montserrat;color:{c2};margin-top:1mm;letter-spacing:-.005em">{title}</div></div>'
            + mark(W-M_OUT-10*MW/MH, M_TOP+1, 10, NAVY, BLUE)
            + f'<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{M_TOP+4*BASE}mm;border-top:.35mm solid {NAVY}"></div>')
CONTENT_TOP = M_TOP + 5*BASE        # 35 mm
FOOT_Y = H - M_BOT - 4              # footer text line top (278 mm)
CONTENT_BOT = FOOT_Y - 2*BASE       # 270 mm
def footer(n):
    return (f'<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{FOOT_Y-2}mm;border-top:.2mm solid {G100}"></div>'
            f'<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{FOOT_Y}mm;display:flex;justify-content:space-between;font:500 6.5pt/4mm Montserrat;color:{GREY}">'
            f'<span><b style="color:{NAVY};font-weight:700">Metrix Enterprises</b> · {CO["desc"]}</span>'
            f'<span>{tel()} · {mail()} · <b style="color:{NAVY};font-weight:700">{n:02d}</b></span></div>')
def page(inner, dark_bg=None, anchor=None):
    bg = f'<div class="fb" style="background:{dark_bg}"></div>' if dark_bg else ''
    a = f' id="{anchor}"' if anchor else ''
    return f'<section class="pg"{a}><div class="t{" dark" if dark_bg else ""}">{bg}{inner}</div></section>'
import os, base64, json
LOGO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'logos')
def brand_tile(b):
    f = os.path.join(LOGO_DIR, b.lower().replace(' ','-').replace('&','and') + '.png')
    if not os.path.exists(f): return f'<div class="brand">{b}</div>'
    d = base64.b64encode(open(f,'rb').read()).decode()
    return f'<div class="brand brandimg" title="{b}"><img alt="{b}" src="data:image/png;base64,{d}"></div>'


PHOTO_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'photos', 'cut')
PHOTO_META = json.load(open(os.path.join(PHOTO_DIR, 'meta.json'))) if os.path.exists(os.path.join(PHOTO_DIR, 'meta.json')) else {}
import io as _io
from PIL import Image as _Image
_IMG_CACHE = {}
PHOTO_DPI = [300]
def img_data(path, w_mm, h_mm, dpi=None):
    dpi = dpi or PHOTO_DPI[0]
    """Downsample to what the box needs at `dpi`, return a data URI (PNG keeps alpha, JPEG for opaque)."""
    key = (path, round(w_mm, 1), round(h_mm, 1), dpi)
    if key in _IMG_CACHE: return _IMG_CACHE[key]
    im = _Image.open(path)
    tw, th = int(w_mm / 25.4 * dpi), int(h_mm / 25.4 * dpi)
    if im.size[0] > tw * 1.05 or im.size[1] > th * 1.05:
        sc = max(tw / im.size[0], th / im.size[1]); im = im.resize((max(1, int(im.size[0] * sc)), max(1, int(im.size[1] * sc))), _Image.LANCZOS)
    b = _io.BytesIO()
    if im.mode == 'RGBA':
        im.save(b, 'PNG', optimize=True); mime = 'image/png'
    else:
        im.convert('RGB').save(b, 'JPEG', quality=88); mime = 'image/jpeg'
    uri = f'data:{mime};base64,' + base64.b64encode(b.getvalue()).decode()
    _IMG_CACHE[key] = uri
    return uri

def dk_img(key, w, h, pad=2):
    """DK photo (transparent PNG) contained and centred in a w x h mm box (relative to its parent)."""
    p = os.path.join(DK_DIR, key + '.png'); im = _Image.open(p)
    bw, bh = w - 2*pad, h - 2*pad
    sc = min(bw / im.size[0], bh / im.size[1]); iw, ih = im.size[0]*sc, im.size[1]*sc
    return (f'<img alt="" class="abs" style="left:{(w-iw)/2:.2f}mm;top:{(h-ih)/2:.2f}mm;width:{iw:.2f}mm;height:{ih:.2f}mm" '
            f'src="{img_data(p, iw, ih)}">')

def dk_grid(cat, w, h):
    """2 x 2 labelled product photos inside a w x h mm tile."""
    cw, chh = w / 2, h / 2; out = ''
    for i, (lab, k) in enumerate(DK[cat]):
        x, y = (i % 2) * cw, (i // 2) * chh
        out += (f'<div class="abs" style="left:{x}mm;top:{y}mm;width:{cw}mm;height:{chh}mm">{dk_img(k, cw, chh-4.2, pad=2.2)}'
                f'<div class="abs" style="left:0;top:{chh-4.4}mm;width:{cw}mm;text-align:center;font:500 5.5pt/3mm Montserrat;color:{G700}">{lab}</div></div>')
    return out

def photo(cat, w, h, pad=4):
    if USE_DK[0] and cat in DK: return dk_img(DK[cat][0][1], w, h, pad)
    """Product cut-out inside a w x h mm tile: contained, centred, anchored to any edge the object touches."""
    if cat in PHOTOS and PHOTOS[cat] and PHOTOS[cat][0][1] in PHOTO_META: cat = PHOTOS[cat][0][1]
    m = PHOTO_META.get(cat)
    if not m: return illus(cat, w * .65, h * .85)
    if m.get('fill'):
        return f'<img alt="" class="abs" style="left:0;top:0;width:{w}mm;height:{h}mm;object-fit:cover" src="{img_data(os.path.join(PHOTO_DIR, cat + ".jpg"), w, h)}">'
    e = m['edges']
    bw, bh = w - (0 if 'left' in e else pad) - (0 if 'right' in e else pad), h - (0 if 'top' in e else pad) - (0 if 'bottom' in e else pad)
    sc = min(bw / m['w'], bh / m['h']); iw, ih = m['w'] * sc, m['h'] * sc
    x = 0 if 'left' in e and 'right' not in e else (w - iw if 'right' in e and 'left' not in e else (w - iw) / 2)
    y = 0 if 'top' in e and 'bottom' not in e else (h - ih if 'bottom' in e and 'top' not in e else (h - ih) / 2)
    return f'<img alt="" class="abs" style="left:{x:.2f}mm;top:{y:.2f}mm;width:{iw:.2f}mm;height:{ih:.2f}mm" src="{img_data(os.path.join(PHOTO_DIR, cat + ".png"), iw, ih)}">'

def brands_row(c, label=True):
    if not c['brands']: return ''
    return ((f'<div class="ov" style="color:{GREY};margin-bottom:1.5mm">Brands</div>' if label else '') +
            '<div style="display:flex;gap:2mm;flex-wrap:wrap">' + ''.join(brand_tile(b) for b in c['brands']) + '</div>')

# ---------- covers ----------
from icons48 import ICONS48
def icon48(k, s, w='#fff', b=BLUE):
    return (f'<svg viewBox="0 0 48 48" style="width:{s}mm;height:{s}mm;display:block" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<style>.b{{stroke:{b}}}.bf{{stroke:{b};fill:{b}}}</style><g stroke="{w}" stroke-width="1.8">{ICONS48[k]}</g></svg>')
COVER_BRANDS = ['Mitutoyo','SKF','Janatics','Festo','Baumer','Unbrako','Champion','Racer','Kranti','L&T Valves',
                'Fenner','Lovejoy','Stanley','Finolex','Norton','Parker','Diamond','Bosch','Karam','SMC']
def logo_img(b, mh, mw):
    f = os.path.join(LOGO_DIR, b.lower().replace(' ','-').replace('&','and') + '.png')
    d = base64.b64encode(open(f,'rb').read()).decode()
    return f'<img alt="{b}" src="data:image/png;base64,{d}" style="max-height:{mh}mm;max-width:{mw}mm;display:block">'
def logo_wall(top, cols, rows_h, mh, mw, brands=COVER_BRANDS, bg='#fff', border=None, gap=3):
    cw = (span(12) - gap*(cols-1)) / cols; cells = ''
    bd = f'border:.25mm solid {border};' if border else ''
    for b in brands:
        cells += (f'<div style="width:{cw}mm;height:{rows_h}mm;display:flex;align-items:center;justify-content:center;box-sizing:border-box;background:{bg};{bd}">'
                  f'{logo_img(b, mh, mw)}</div>')
    return (f'<div class="abs" style="left:{M_IN}mm;top:{top}mm;width:{span(12)}mm;display:flex;flex-wrap:wrap;gap:{gap}mm">{cells}</div>')
COVER_ICONS = [('i_hose','Hoses and pipes'),('i_valve','Valves'),('i_hyd','Hydraulics'),('i_pneu','Pneumatics'),('i_bear','Bearings'),
               ('i_fast','Fasteners'),('i_power','Power transmission'),('i_lift','Lifting'),('i_tool','Tools and welding'),('i_safe','Safety')]
def cover():
    lg, lh = logo2('reversed-colour', M_IN, M_TOP, span(5))
    cw = span(12) / 5
    icons = ''.join(f'<div style="width:{cw}mm;height:23mm;display:flex;flex-direction:column;align-items:center;gap:2.2mm">'
                    f'<div style="width:17mm;height:17mm;border:.3mm solid {BLUE};background:{NAVY2};display:flex;align-items:center;justify-content:center">{icon48(k, 13.5)}</div>'
                    f'<div style="font:500 7pt/3.4mm Montserrat;color:{LSTEEL};text-align:center">{t}</div></div>' for k, t in COVER_ICONS)
    return page(f"""{mark(col_x(5), M_TOP+30*BASE, 150, NAVY2, NAVY2)}{lg}
<div class="abs" style="left:{M_IN}mm;top:66mm;width:{span(11)}mm">
 <div style="font:700 40pt/16mm Montserrat;color:#fff;letter-spacing:-.01em">Product<br>Catalogue</div>
 <div style="font:500 11pt/6mm Montserrat;color:{LSTEEL};margin-top:4mm">{CO['desc']}</div></div>
<div class="abs" style="left:{M_IN}mm;top:121mm;width:{span(12)}mm"><div class="ov" style="color:{LSTEEL};margin-bottom:4mm">What we supply</div>
 <div style="display:flex;flex-wrap:wrap;row-gap:3mm">{icons}</div></div>
<div class="abs ov" style="left:{M_IN}mm;top:188mm;color:{LSTEEL}">Brands we supply</div>
{logo_wall(194, 5, 14, 7.5, 26, gap=3)}
<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{H-M_BOT-8}mm;display:flex;justify-content:space-between;font:500 8pt/4mm Montserrat;color:{LSTEEL}">
 <span>{tel()}</span><span>{mail()}</span><span>Ahmedabad, Gujarat</span></div>
<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{H-M_BOT}mm;border-top:.35mm solid {BLUE}"></div>""", dark_bg=NAVY)

CREDITS = json.load(open(os.path.join(HERE, '..', '..', 'assets', 'photos', 'credits.json')))
def credit_txt(k, short=False, link=False):
    v = CREDITS.get(k, {}); name = (v.get('name') or 'unknown').strip() or 'unknown'
    src = v.get('src') or 'Unsplash'; lic = (v.get('license') or '').strip()
    lic = {'by 2.0': 'CC BY 2.0', 'by-sa 2.0': 'CC BY-SA 2.0', 'cc0 1.0': 'CC0'}.get(lic.lower(), lic)
    src_short = 'Flickr' if 'Flickr' in src else ('Wikimedia' if 'Wikimedia' in src else 'Unsplash')
    t = f'{name}, {src_short}' + ('' if lic in ('Unsplash License', '') else f', {lic}')
    if link and v.get('link'): t = f'<a href="{v["link"]}" style="color:inherit">{t}</a>'
    return t

def credits_page(n):
    rows = ''
    for c in CATS:
        for lab, k in PHOTOS.get(c['id'], []):
            rows += (f'<div style="display:flex;gap:2mm;break-inside:avoid;font:400 6.5pt/3.4mm Montserrat;color:{G700};padding:.6mm 0;border-top:.15mm solid {G100}">'
                     f'<span style="flex:none;width:{span(2)}mm;color:{NAVY};font-weight:600">{lab}</span><span>{credit_txt(k, link=True)}</span></div>')
    return page(header('Photo credits', 'Image sources') +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP}mm;width:{span(12)}mm;font:400 8.5pt/4mm Montserrat;color:{G900}">'
        'Product photos are used under the Unsplash License or the Creative Commons licence named next to each one (CC BY, CC BY-SA, CC0, public domain). '
        'Photos were cut out from their background, colour balanced and resized. Tap a credit to open its source page.</div>'
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP+4*BASE}mm;width:{span(12)}mm;column-count:2;column-gap:{GUT}mm">{rows}</div>' + footer(n))

def back(full_credits=False):
    band = H-21*BASE-M_BOT
    if full_credits:
        credit = ('Photo credits are listed on the previous page. Product images are for illustration only. '
                  'Brand names and logos belong to their owners; we are a supplier, not the maker.')
    else:
        heroes = [PHOTOS[c['id']][0][1] for c in CATS if c['id'] in PHOTOS]
        credit = ('Product images are for illustration only. Brand names and logos belong to their owners; we are a supplier, not the maker.')
    lg, lh = logo2('reversed-colour', M_IN, band+3*BASE, span(4))
    steps = [('01', 'Send your requirement', 'Item, size, material and quantity, by phone or email.'),
             ('02', 'Get a quote', 'We check availability and send you a clear quote.'),
             ('03', 'Receive your order', 'We confirm the order and supply it.')]
    st = ''.join(f"""<div style="width:{span(4)}mm"><div style="font:700 18pt/8mm Montserrat;color:{BLUE}">{n}</div>
      <div style="border-top:.35mm solid {NAVY};margin:2mm 0"></div>
      <div style="font:600 10pt/5mm Montserrat;color:{NAVY}">{t}</div><div style="font:400 8.5pt/4mm Montserrat;color:{G700};margin-top:1mm">{d}</div></div>""" for n, t, d in steps)
    web = f'<a href="https://{CO["web"]}">{CO["web"]}</a>'
    rows = [('phone', 'Mobile', tel()), ('contact', 'Email', mail()), ('location', 'Address', '<br>'.join(CO['addr'])), ('global', 'Web', web)]
    ct = ''.join(f"""<div style="display:flex;gap:4mm;margin-bottom:4mm">{ico(i)}<div><div class="ov" style="color:{GREY}">{l}</div>
      <div style="font:500 9.5pt/5mm Montserrat;color:{NAVY}">{v}</div></div></div>""" for i, l, v in rows)
    return page(f"""
<div class="abs" style="left:{M_IN}mm;top:{M_TOP}mm;width:{span(12)}mm">
 <div class="ov" style="color:{BLUE}">Can't find what you need?</div>
 <div style="font:700 24pt/10mm Montserrat;color:{NAVY};margin-top:2mm">Ask us. We will source it.</div>
 <div style="font:400 9pt/4mm Montserrat;color:{G900};margin-top:4mm;width:{span(8)}mm">Besides the range in this catalogue, we supply custom and hard-to-find industrial items. Send us your requirement and we will get back to you with a quote.</div></div>
<div class="abs" style="left:{M_IN}mm;top:{M_TOP+12*BASE}mm;width:{span(12)}mm">
 <div class="ov" style="color:{GREY}">How to order</div><div style="display:flex;gap:{GUT}mm;margin-top:3mm">{st}</div></div>
<div class="abs" style="left:{M_IN}mm;top:{M_TOP+24*BASE}mm;width:{span(8)}mm"><div class="ov" style="color:{GREY};margin-bottom:4mm">Contact</div>{ct}</div>
<div class="abs" style="left:{col_x(9)}mm;top:{M_TOP+24*BASE}mm;width:{span(3)}mm">
 <div class="ov" style="color:{GREY};margin-bottom:4mm">Chat with us on WhatsApp</div>{qr_svg(WA, span(3))}
 <div style="font:500 7pt/4mm Montserrat;color:{GREY};margin-top:2mm">Scan to open WhatsApp</div></div>
<div class="abs dark" style="left:-6mm;top:{band}mm;width:{W+12}mm;height:{H-band+6}mm;background:{NAVY};overflow:hidden">{mark(col_x(7)+6, 3*BASE, 110, NAVY2, NAVY2)}</div>
{lg}
<div class="abs" style="left:{M_IN}mm;top:{band+3*BASE+lh+5}mm;font:500 10pt/5mm Montserrat;color:{LSTEEL}">{CO['desc']}</div>
<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{H-M_BOT-8}mm;display:flex;justify-content:space-between;font:500 7.5pt/4mm Montserrat;color:{LSTEEL}">
 <span>Prop. {CO['prop']}</span><span>GSTIN {CO['gstin']}</span></div>
<div class="abs" style="left:{M_IN}mm;width:{span(12)}mm;top:{H-M_BOT}mm;border-top:.35mm solid {BLUE}"></div>""")

# ---------- about + range (print p2) ----------
def promises_row(top):
    return (f'<div class="abs" style="left:{M_IN}mm;top:{top}mm;width:{span(12)}mm;display:flex;gap:{GUT}mm">' +
            ''.join(f'<div style="width:{span(3)}mm;border-top:.35mm solid {NAVY};padding-top:3mm">{ico(i, BLUE, 7)}'
                    f'<div style="font:600 9pt/4mm Montserrat;color:{NAVY};margin-top:2mm">{t}</div>'
                    f'<div style="font:400 7.5pt/4mm Montserrat;color:{G700}">{d}</div></div>' for i, t, d in PROMISES) + '</div>')
ABOUT = ('Metrix Enterprises is an Ahmedabad-based supplier of industrial products, engineering components and maintenance supplies.')
ABOUT2 = ('From a single hose fitting to a full project list, we source what plants, workshops and contractors need from established brands, '
          'and supply it with clear quotes and quick replies.')
def about_text(top):
    return (f'<div class="abs" style="left:{M_IN}mm;top:{top}mm;width:{span(11)}mm">'
            f'<div style="font:600 13pt/7mm Montserrat;color:{NAVY};text-wrap:balance">{ABOUT}</div>'
            f'<div style="font:400 9pt/5mm Montserrat;color:{G700};margin-top:3mm;width:{span(10)}mm;text-wrap:pretty">{ABOUT2}</div></div>')
def range_grid(top, pagemap, tile_h, cols=4, link=False):
    cw = span(12//cols); out = ''
    for i, c in enumerate(CATS):
        r, k = divmod(i, cols)
        x = col_x(k*(12//cols)); y = top + r*(tile_h+13)
        pg = pagemap[c['id']]
        inner = (f'<div style="background:{MIST};height:{tile_h}mm;position:relative;overflow:hidden">{photo(c["id"], cw, tile_h, pad=2.5)}</div>'
                 f'<div style="display:flex;justify-content:space-between;margin-top:1.5mm"><span class="ov" style="color:{BLUE}">{c["no"]}</span>'
                 f'<span class="ov" style="color:{GREY}">Page {pg:02d}</span></div>'
                 f'<div style="font:600 8pt/4mm Montserrat;color:{NAVY}">{c["name"]}</div>')
        if link: inner = f'<a href="#cat-{c["id"]}" style="display:block">{inner}</a>'
        out += f'<div class="abs" style="left:{x}mm;top:{y}mm;width:{cw}mm">{inner}</div>'
    return out
def industries_line(top):
    return (f'<div class="abs" style="left:{M_IN}mm;top:{top}mm;width:{span(12)}mm"><div class="ov" style="color:{GREY}">Industries we supply</div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:2mm;margin-top:2mm">' +
            ''.join(f'<span style="font:500 7pt/4mm Montserrat;color:{NAVY};background:{MIST};padding:1mm 2mm">{t}</span>' for t in INDUSTRIES) + '</div></div>')
def about_print(pagemap):
    return page(header('About us', 'Your industrial supply partner') +
        about_text(CONTENT_TOP) +
        promises_row(CONTENT_TOP+9*BASE) +
        f'<div class="abs ov" style="left:{M_IN}mm;top:{CONTENT_TOP+15.5*BASE}mm;color:{GREY}">Our range</div>' +
        range_grid(CONTENT_TOP+18*BASE-1, pagemap, 13) +
        f'<div class="abs ov" style="left:{M_IN}mm;top:{CONTENT_BOT-27}mm;color:{GREY}">Brands we supply</div>' +
        logo_wall(CONTENT_BOT-23, 10, 9, 6, 14.5, gap=1.6, bg='#fff', border=G100) + footer(2))

# ---------- print product page ----------
def cat_block(c, x, y):
    tile_h = 46
    items = ''.join(f'<div class="li">{t}</div>' for t in c['items'])
    moc = '' if c['moc'] == '-' else (f'<div class="ov" style="color:{GREY};margin-top:3mm">Material</div>'
                                      f'<div style="font:500 7.5pt/4mm Montserrat;color:{G900}">{c["moc"]}</div>')
    br = f'<div style="margin-top:3mm">{brands_row(c)}</div>' if c['brands'] else ''
    return (f'<div class="abs" id="cat-{c["id"]}" style="left:{x}mm;top:{y}mm;width:{span(6)}mm">'
            f'<div style="background:{MIST};height:{tile_h}mm;position:relative;overflow:hidden">'
            f'{dk_grid(c["id"], span(6), tile_h)}<span class="ov abs" style="left:3mm;top:2.5mm;color:{BLUE}">{c["no"]}</span></div>'
            f'<div style="font:600 12pt/6mm Montserrat;color:{NAVY};margin-top:3mm">{c["name"]}</div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:{GUT}mm;margin-top:2mm">{items}</div>{moc}{br}</div>')
def product_page(n, title, ids):
    top = CONTENT_TOP + 1; rowh = (CONTENT_BOT - top + 4) / 2
    blocks = ''.join(cat_block(CAT[i], col_x(0 if k % 2 == 0 else 6), top + (k//2)*rowh) for k, i in enumerate(ids))
    return page(header(f'Product range · {n-2:02d}', title) + blocks +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_BOT-3}mm;width:{span(12)}mm;font:500 7pt/4mm Montserrat;color:{GREY}">'
        f'Sizes, grades and makes on request. Call {tel()} or email {mail()}.</div>' + footer(n))

# ---------- detailed pages ----------
def contents_page(pagemap):
    return page(header('Contents', 'Our range') +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP}mm;width:{span(9)}mm;font:400 9pt/4mm Montserrat;color:{G900}">'
        f'Twenty product categories, one page each. Tap a category to go to its page.</div>' +
        range_grid(CONTENT_TOP+3*BASE, pagemap, 26, link=True) + footer(2), anchor='contents')
def about_detail():
    groups = ''.join(f'<div style="display:flex;border-top:.2mm solid {G100};padding:2mm 0"><span class="ov" style="color:{BLUE};width:{span(1)+GUT}mm;flex:none">0{i+1}</span>'
                     f'<span style="font:600 9pt/4mm Montserrat;color:{NAVY};width:{span(4)+GUT}mm;flex:none">{g}</span>'
                     f'<span style="font:400 8pt/4mm Montserrat;color:{G700}">' + ', '.join(c['name'] for c in CATS if c['g'] == gid) + '</span></div>'
                     for i, (gid, g) in enumerate(GROUPS))
    return page(header('About us', 'Your industrial supply partner') +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP}mm;width:{span(9)}mm;font:400 10pt/5mm Montserrat;color:{G900}">{ABOUT}</div>' +
        promises_row(CONTENT_TOP+9*BASE) +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP+19*BASE}mm;width:{span(12)}mm"><div class="ov" style="color:{GREY};margin-bottom:2mm">What we supply</div>{groups}</div>' +
        industries_line(CONTENT_TOP+40*BASE) +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP+48*BASE}mm;width:{span(12)}mm;background:{NAVY};padding:6mm;display:flex;justify-content:space-between;align-items:center">'
        f'<div><div class="ov" style="color:{LSTEEL}">Talk to us</div><div style="font:600 12pt/6mm Montserrat;color:#fff">Send your requirement for a quick quote</div></div>'
        f'<div style="font:600 10pt/5mm Montserrat;color:#fff;text-align:right">{tel()}<br>{mail()}</div></div>' + footer(3))
def photo_cards(c, top):
    """Four labelled product photos (detailed catalogue). Falls back to one wide tile."""
    ph = PHOTOS.get(c['id'], [])
    ch = 13 * BASE
    ph = [(l, k) for l, k in ph if k in PHOTO_META]
    if len(ph) < 4:
        return (f'<div class="abs" style="left:{M_IN}mm;top:{top}mm;width:{span(12)}mm;height:{ch}mm;background:{MIST};overflow:hidden">'
                f'{photo(c["id"], span(12), ch, pad=6)}</div>')
    out = ''
    for k, (label, key) in enumerate(ph[:4]):
        out += (f'<div class="abs" style="left:{col_x(3*k)}mm;top:{top}mm;width:{span(3)}mm">'
                f'<div style="position:relative;height:{ch}mm;background:{MIST};overflow:hidden">{photo(key, span(3), ch, pad=4)}</div>'
                f'<div style="font:600 8pt/4mm Montserrat;color:{NAVY};margin-top:2mm">{label}</div></div>')
    return out

def detail_page(c, n):
    rows = ''.join(f'<tr><td style="width:{span(4)}mm">{a}</td><td style="width:{span(5)}mm">{b}</td><td>{m if m != "-" else "&ndash;"}</td></tr>' for a, b, m in c['rows'])
    also = ', '.join(c['items'])
    br = brands_row(c)
    return page(header(f'{c["no"]} · {GNAME[c["g"]]}', c['name']) +
        f'<div class="abs" style="left:{M_IN}mm;top:{CONTENT_TOP}mm;width:{span(12)}mm;font:400 10pt/5mm Montserrat;color:{G900}">{c["intro"]}</div>' +
        photo_cards(c, CONTENT_TOP + 3*BASE) +
        f'<div class="abs dcontent" style="left:{M_IN}mm;top:{CONTENT_TOP+20*BASE}mm;width:{span(12)}mm">'
        f'<table class="sp"><tr><th>Product</th><th>Types and options</th><th>Material</th></tr>{rows}</table>'
        f'<div class="ov" style="color:{GREY};margin-top:5mm">Full list</div><div style="font:400 8pt/4mm Montserrat;color:{G900};margin-top:1mm">{also}.</div>'
        + (f'<div style="margin-top:5mm">{br}</div>' if br else '') + '</div>' +
        f'<div class="abs qbar" style="left:{M_IN}mm;top:{CONTENT_BOT-7}mm;width:{span(12)}mm;display:flex;justify-content:space-between;align-items:center;background:{MIST};padding:2mm 3mm;font:500 7.5pt/4mm Montserrat;color:{NAVY}">'
        f'<span>Sizes, grades and makes on request.</span><span><b>Ask for a quote:</b> {tel()} · {mail()} · <a href="#contents" style="color:{BLUE}">Contents</a></span></div>' +
        footer(n), anchor=f'cat-{c["id"]}')

def doc(pages, bleed, title):
    return (f'<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>{title}</title><style>{css(bleed)}</style></head><body>'
            + ''.join(pages) + '</body></html>')

def build():
    os.makedirs(HERE + '/../html', exist_ok=True)
    USE_DK[0] = True
    pm_print = {i: 3+k for k, (_, ids) in enumerate(PRINT_PAGES) for i in ids}
    p8 = [cover(), about_print(pm_print)] + [product_page(3+k, t, ids) for k, (t, ids) in enumerate(PRINT_PAGES)] + [back()]
    USE_DK[0] = False
    pm_det = {c['id']: 4+k for k, c in enumerate(CATS)}
    PHOTO_DPI[0] = 200  # detailed catalogue is screen only
    d = [cover(), contents_page(pm_det), about_detail()] + [detail_page(c, 4+k) for k, c in enumerate(CATS)] + [credits_page(4+len(CATS)), back(full_credits=True)]
    out = {}
    for name, pages, bl in [('print', p8, BLEED), ('print-preview', p8, 0), ('detailed', d, 0)]:
        # rebuild with bleed-specific CSS (pages are bleed-agnostic; .t offsets them)
        open(f'{HERE}/../html/{name}.html', 'w').write(doc(pages, bl, 'Metrix Enterprises · Product Catalogue'))
        out[name] = len(pages)
    print(out)
if __name__ == '__main__':
    build()
