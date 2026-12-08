import re,os,json,sys
from grid import *
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..','..'))
B='../../../brand'                       # from catalog/source/html
NAVY,BLUE,GREY,LSTEEL,MIST,WHITE='#0A2D6B','#007BFF','#6B7280','#C9D3E6','#EAF2FF','#FFFFFF'
NAVY2='#16418F'                           # supergraphic tone (brand kit)
G900,G700,G100,G50='#30333A','#4B505A','#E1E3E6','#F3F4F5'
_m=open(ROOT+'/brand/source/assets/m-primary.svg').read()
MP=re.findall(r'fill-rule="evenodd"\s+d="([^"]+)"',_m)
MBOX=(80.0,80.0,475.98,362.843); MW=MBOX[2]-MBOX[0]; MH=MBOX[3]-MBOX[1]
def mark(x,y,h,c0,c1,op=1):
    k=h/MH
    return (f'<svg class="abs" style="left:{x}mm;top:{y}mm;width:{MW*k}mm;height:{h}mm;opacity:{op}" viewBox="{MBOX[0]} {MBOX[1]} {MW} {MH}">'
            f'<path fill="{c0}" fill-rule="evenodd" d="{MP[0]}"/><path fill="{c1}" fill-rule="evenodd" d="{MP[1]}"/></svg>')
def logo(kind,x,y,ink_w):
    w,p,ih=logo_h(ink_w)
    return f'<img class="abs" src="{B}/01-logos/horizontal/svg/metrix-horizontal-{kind}.svg" style="left:{x-p}mm;top:{y-p}mm;width:{w}mm">'
def ph(t): return f'<span class="ph">[{t}]</span>'
CSS=f'''
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-Regular.woff2);font-weight:400}}
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-Medium.woff2);font-weight:500}}
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-SemiBold.woff2);font-weight:600}}
@font-face{{font-family:Montserrat;src:url({B}/04-typography/fonts/Montserrat-Bold.woff2);font-weight:700}}
@page{{size:{W}mm {H}mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#fff;font-family:Montserrat,sans-serif;color:{NAVY};-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:{W}mm;height:{H}mm;overflow:hidden;page-break-after:always;background:#fff}}
.abs{{position:absolute}} img{{display:block}}
.ov{{font:700 7pt/4mm Montserrat;letter-spacing:.12em;text-transform:uppercase}}
.ph{{color:{BLUE};text-decoration:underline dashed {BLUE};text-decoration-thickness:.25mm;text-underline-offset:.8mm}}
.dark .ph{{color:#66B0FF;text-decoration-color:#66B0FF}}
.grid{{position:absolute;inset:0;pointer-events:none;z-index:50}}
'''
def grid_overlay(dark=False):
    c='rgba(255,64,129,.16)' if not dark else 'rgba(255,64,129,.28)'
    cols=''.join(f'<div class="abs" style="left:{col_x(k)}mm;top:0;width:{CW}mm;height:{H}mm;background:{c}"></div>' for k in range(COLS))
    base=''.join(f'<div class="abs" style="left:0;top:{M_TOP+i*BASE}mm;width:{W}mm;height:0;border-top:.1mm solid rgba(0,180,255,.45)"></div>' for i in range(int((H-M_TOP-M_BOT)/BASE)+1))
    mg=f'<div class="abs" style="left:{M_IN}mm;top:{M_TOP}mm;width:{W-M_IN-M_OUT}mm;height:{H-M_TOP-M_BOT}mm;outline:.3mm solid #FF4081"></div>'
    return f'<div class="grid">{cols}{base}{mg}</div>'

pages={}
# ---------- COVER ----------
def cover(overlay=False):
    lw=span(6)
    title_top=M_TOP+52*BASE                     # 223 mm, on baseline grid
    return f'''<section class="pg dark" style="background:{NAVY}">
{mark(col_x(3),M_TOP+14*BASE,160,NAVY2,BLUE)}
{logo('reversed-colour',M_IN,M_TOP,lw)}
<div class="abs" style="left:{M_IN}mm;top:{title_top}mm;width:{span(10)}mm">
 <div class="ov" style="color:{LSTEEL}">Edition {ph('01')} · {ph('Year')}</div>
 <div style="font:700 40pt/16mm Montserrat;color:#fff;margin-top:4mm;letter-spacing:-.01em">Product<br>Catalogue</div>
 <div style="font:500 10pt/6mm Montserrat;color:{LSTEEL};margin-top:4mm">{ph('One line on what Metrix Enterprises supplies')}</div>
</div>
<div class="abs" style="left:{M_IN}mm;right:{M_OUT}mm;bottom:{M_BOT}mm;height:0;border-top:.35mm solid {BLUE}"></div>
{grid_overlay(True) if overlay else ''}
</section>'''
pages['01-cover']=cover()
pages['01-cover-grid']=cover(True)

# ---------- GRID SPEC ----------
def gridspec():
    rows=[('Page size','A4 portrait, 210 × 297 mm'),('Bleed','3 mm all round (print file)'),('Margins','15 mm top, bottom, inside, outside'),
          ('Columns',f'12 columns of {CW:.2f} mm'),('Gutter','5 mm'),('Baseline grid','4 mm (body 9 pt on 4 mm leading)'),
          ('Logo on cover','Horizontal reversed colour, ink width = 6 columns (87.5 mm), ink top-left on margin'),
          ('Type','Montserrat Bold (titles), SemiBold (subheads), Medium (labels), Regular (body)'),
          ('Placeholders',f'Shown as {ph("Bracketed blue text")} until real content arrives')]
    tr=''.join(f'<tr><td style="padding:2mm 0;border-top:.2mm solid {G100};font:600 8pt/4mm Montserrat;width:38mm;vertical-align:top">{a}</td><td style="padding:2mm 0;border-top:.2mm solid {G100};font:400 8pt/4mm Montserrat;color:{G900}">{b}</td></tr>' for a,b in rows)
    scale=''.join(f'<tr><td style="padding:1.5mm 0;border-top:.2mm solid {G100};font:500 7pt/4mm Montserrat;color:{GREY};width:38mm">{n}</td><td style="padding:1.5mm 0;border-top:.2mm solid {G100};font:{s}">{t}</td></tr>' for n,s,t in [
        ('Display · Bold 40/45 pt<br>(shown at 60%)',f'700 24pt/10mm Montserrat','Product Catalogue'),('H1 · Bold 24/28 pt','700 24pt/10mm Montserrat','Section title'),
        ('H2 · SemiBold 14/17 pt','600 14pt/6mm Montserrat','Product name'),('Overline · Bold 7 pt, +12%','700 7pt/4mm Montserrat;letter-spacing:.12em;text-transform:uppercase;color:#6B7280','Category label'),
        ('Body · Regular 9/11.3 pt','400 9pt/4mm Montserrat;color:#30333A','Body copy sits on the 4 mm baseline grid.'),('Spec · Medium 8 pt','500 8pt/4mm Montserrat;color:#30333A','Material · Size · Code')])
    return f'''<section class="pg">
<div class="abs" style="left:{M_IN}mm;top:{M_TOP}mm;width:{span(12)}mm">
 <div class="ov" style="color:{GREY}">Catalogue system · Stage 1</div>
 <div style="font:700 24pt/12mm Montserrat;margin-top:4mm">Format and grid</div>
 <div style="font:400 9pt/4mm Montserrat;color:{G900};margin-top:4mm;width:{span(9)}mm">Every page hangs from one 12-column grid and a 4 mm baseline. The same grid is used for the cover, section dividers, product pages, spec tables and the back cover, so all edges line up through the book.</div>
</div>
<div class="abs" style="left:{M_IN}mm;top:{M_TOP+14*BASE}mm;width:{span(7)}mm"><table style="border-collapse:collapse;width:100%">{tr}</table>
 <div class="ov" style="color:{GREY};margin-top:8mm">Type scale</div><table style="border-collapse:collapse;width:100%;margin-top:2mm">{scale}</table></div>
<div class="abs" style="left:{col_x(8)}mm;top:{M_TOP+14*BASE}mm;width:{span(4)}mm">
 <div style="position:relative;width:{span(4)}mm;height:{span(4)*H/W}mm;background:{G50};outline:.2mm solid {G100}">
  {''.join(f'<div class="abs" style="left:{(col_x(k)/W)*100}%;top:{M_TOP/H*100}%;width:{CW/W*100}%;height:{(H-M_TOP-M_BOT)/H*100}%;background:rgba(0,123,255,.14)"></div>' for k in range(COLS))}
  <div class="abs" style="left:{M_IN/W*100}%;top:{M_TOP/H*100}%;right:{M_OUT/W*100}%;bottom:{M_BOT/H*100}%;outline:.25mm solid {BLUE}"></div>
 </div>
 <div style="font:500 7pt/4mm Montserrat;color:{GREY};margin-top:2mm">A4 page, 15 mm margins, 12 columns, 5 mm gutters.</div>
</div>
</section>'''
pages['00-grid']=gridspec()

os.makedirs('../html',exist_ok=True)
for n,b in pages.items():
    open(f'../html/{n}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>Metrix Catalogue</title><style>{CSS}</style></head><body>{b}</body></html>')
json.dump(list(pages),open('../html/pages.json','w'))
print('built',list(pages))
