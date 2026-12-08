import sys,json; sys.path.insert(0,'/tmp/src')
from tokens import *; from render import chrome, page
m=json.load(open('/tmp/colour_meta.json'))
def sw(n,h,use,cm):
    dark=lum(h)<0.4; fg='#fff' if dark else NAVY
    bd='' if h!='#FFFFFF' else 'box-shadow:inset 0 0 0 1px #E1E3E6;'
    r,g,b=rgb(h)
    return f'''<div class="card" style="overflow:hidden"><div style="background:{h};{bd}height:200px;padding:24px;color:{fg};display:flex;flex-direction:column;justify-content:flex-end">
<div style="font:700 20px/28px Montserrat">{n}</div></div>
<div style="padding:24px;font:500 14px/24px Montserrat;color:{NAVY}"><b style="font-weight:700">{h}</b><br>RGB {r} {g} {b}<br>CMYK {cm}<br><span style="color:{GREY}">{use}</span></div></div>'''
core=''.join(sw(*c) for c in m['CORE'])
def ramp(fam):
    cells=''
    for k,v in sorted(TINTS[fam].items(),reverse=True):
        fg='#fff' if lum(v)<0.3 else NAVY
        cells+=f'<div style="flex:1;background:{v};color:{fg};padding:16px;font:500 12px/18px Montserrat"><b style="font-weight:700">{k}</b><br>{v}</div>'
    return f'<div style="display:flex;border-radius:8px;overflow:hidden;height:88px;margin-bottom:16px">{cells}</div>'
pairs=[('Navy on White',NAVY,WHITE),('Steel Grey on White',GREY,WHITE),('Bright Blue on White',BLUE,WHITE),('White on Bright Blue',WHITE,BLUE),('White on Navy',WHITE,NAVY),('Light Steel on Navy',LSTEEL,NAVY),('Bright Blue on Navy',BLUE,NAVY),('Steel Grey on Navy',GREY,NAVY)]
def rating(c): return ('AAA','#0A7A3D') if c>=7 else (('AA','#0A7A3D') if c>=4.5 else (('Large text / UI only','#B26A00') if c>=3 else ('Do not use','#C0221B')))
rows=''
for n,f,b in pairs:
    c=contrast(f,b); r,col=rating(c)
    rows+=f'<div style="display:grid;grid-template-columns:56px 1fr 80px 180px;align-items:center;gap:16px;padding:12px 0;border-top:1px solid #E1E3E6;font:500 14px Montserrat"><div style="background:{b};color:{f};height:40px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-weight:700;{"box-shadow:inset 0 0 0 1px #E1E3E6;" if b==WHITE else ""}">Aa</div><div>{n}</div><div style="font-weight:700">{c:.2f}:1</div><div style="color:{col};font-weight:700">{r}</div></div>'
TS=[('Display','700','64px','72px','0','Hero statements · X'),('Heading 1','700','48px','56px','0','Page titles'),('Heading 2','700','32px','40px','0','Section titles · X/2'),('Heading 3','600','24px','32px','0','Sub-sections'),('Body','400','16px','26px','0','Running text · X/4'),('Small','400','14px','22px','0','Captions, notes'),('Overline','700','12px','16px','0.09em','LABELS · ENTERPRISES STYLE')]
ts=''
for n,w,s,lh,tr,use in TS:
    txt=n.upper() if n=='Overline' else ('Precision in every link' if n!='Body' and n!='Small' else 'Metrix Enterprises connects supply chains with measured, reliable precision.')
    tt='text-transform:uppercase;' if n=='Overline' else ''
    ts+=f'<div style="display:grid;grid-template-columns:200px 1fr 220px;gap:24px;align-items:baseline;padding:20px 0;border-top:1px solid #E1E3E6"><div class="ov">{n}</div><div style="font:{w} {s}/{lh} Montserrat;letter-spacing:{tr};{tt}white-space:nowrap;overflow:hidden">{txt}</div><div style="font:500 13px/20px Montserrat;color:{GREY}">Montserrat {dict(zip("4567",["Regular","Medium","SemiBold","Bold"]))[w[0]]} · {s}/{lh}{" · +"+tr if tr!="0" else ""}<br>{use}</div></div>'
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"></head><body><div class="board">
<h1>Colour</h1><p class="lead">Three approved brand colours on a white canvas. Navy leads, Bright Blue accents, Steel Grey supports. Proportion of use: 60% white · 25% Navy · 10% Steel Grey · 5% Bright Blue.</p>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-bottom:24px">{core}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">
<div class="card" style="padding:32px"><div class="ov" style="margin-bottom:16px">Tints for UI and charts only</div>{ramp("navy")}{ramp("blue")}{ramp("grey")}
<div style="display:flex;gap:16px;margin-top:8px;margin-bottom:32px"><div style="flex:1;background:{LSTEEL};border-radius:8px;padding:16px;font:500 12px/18px Montserrat"><b>Light Steel</b> {LSTEEL}<br>Text and rules on Navy</div><div style="flex:1;background:{MIST};border-radius:8px;padding:16px;font:500 12px/18px Montserrat"><b>Mist</b> {MIST}<br>Soft panels</div></div>
<div class="ov" style="margin-bottom:16px">Proportion of use</div>
<div style="display:flex;height:88px;border-radius:8px;overflow:hidden;border:1px solid #E1E3E6;font:700 12px/18px Montserrat"><div style="flex:60;background:#fff;padding:16px">White 60%</div><div style="flex:25;background:#0A2D6B;color:#fff;padding:16px">Navy 25%</div><div style="flex:10;background:#6B7280;color:#fff;padding:16px 8px">Grey 10%</div><div style="flex:5;background:#007BFF"></div></div></div>
<div class="card" style="padding:32px"><div class="ov" style="margin-bottom:8px">Contrast · WCAG 2.2</div>{rows}</div></div>
<h1 style="margin-top:96px">Typography</h1><p class="lead">One family, Montserrat, in four weights. The type scale follows the logo's X · X/2 · X/4 rule: Display 64, Heading 2 32, Body 16.</p>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:24px;margin-bottom:24px">
{''.join(f'<div class="card" style="padding:32px"><div style="font:{w} 96px/1 Montserrat;margin-bottom:24px">Aa</div><div style="font:700 16px Montserrat">Montserrat {n}</div><div style="font:500 13px/20px Montserrat;color:{GREY};margin-top:4px">{u}</div></div>' for w,n,u in [('700','Bold','Wordmark, ENTERPRISES, headings, overlines'),('600','SemiBold','Heading 3, buttons'),('500','Medium','UI labels, captions'),('400','Regular','Body text')])}
</div>
<div class="card" style="padding:16px 32px">{ts}</div>
</div></body></html>'''
open('/tmp/kit/source/html/board-colour-typography.html','w').write(html)
from render import page
page('file:///tmp/kit/source/html/board-colour-typography.html','/mnt/project-files/metrix-brand-kit-review/stage4-colour-typography.png')
