import sys,json,subprocess; sys.path.insert(0,'/tmp/src')
from core import *; from tokens import *; from icons_def import ICONS
L='01-logos'; S='source/assets'; G='05-graphic-elements'; AP='06-applications'
def ico(n,c=NAVY,s=40): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter">{ICONS[n]}</svg>'
pages=[]; num=[0]
TOC=[]
def pg(section,title,body,bg='#fff',dark=False,lead=''):
    num[0]+=1; n=num[0]
    if section: TOC.append((section,title,n))
    fg='#fff' if dark else NAVY; sub=LSTEEL if dark else GREY
    head=(f'<div class="ov" style="color:{sub}">{section}</div><h2 style="color:{fg}">{title}</h2>'+(f'<p class="lead" style="color:{sub}">{lead}</p>' if lead else '')) if section else ''
    pages.append(f'<section class="pg" style="background:{bg}">{head}<div class="bd">{body}</div><div class="ft" style="color:{sub}"><span>Metrix Enterprises · Brand Guidelines 2.0</span><span>{n:02d}</span></div></section>')
def img(src,style=''): return f'<img src="{src}" style="{style}">'
def card(inner,style=''): return f'<div class="cd" style="{style}">{inner}</div>'
from PIL import Image as _I
def fit(src,top=200,H=640):
    w,h=_I.open('/tmp/kit/'+src).size; sc=H/(h-top-40)
    return f'<div style="height:{H}px;overflow:hidden;border-radius:8px;background:#F3F4F5;display:flex;justify-content:center"><img src="{src}" style="height:{h*sc:.0f}px;margin-top:{-top*sc:.0f}px"></div>'
def cap(t,c=GREY): return f'<div class="ov" style="color:{c};margin-top:16px">{t}</div>'
# ---- cover
num[0]+=1
pages.append(f'''<section class="pg" style="background:{NAVY};display:flex;flex-direction:column;justify-content:space-between;padding-bottom:112px">
<img src="{S}/h-reversed-colour.svg" style="width:560px">
<div><div class="ov" style="color:{LSTEEL}">Version 2.0 · December 2026</div><div style="font:700 96px/104px Montserrat;color:#fff;margin-top:24px">Brand Guidelines</div></div></section>''')
# placeholder for contents (filled later)
pages.append('__TOC__'); num[0]+=1
# ---- concept
con=[('interconnection','Interconnection','Two links, one system: integration, supply chain and reliable business relationships.'),('continuity','Infinity','Continuity, long-term partnership and sustainable growth.'),('precision','Mathematical precision','One unit drives every stroke, gap and angle: structure, balance, problem-solving.'),('growth','Growth and progress','Scalability, expansion and long-term success.')]
pg('01 · Brand','Brand concept',f'<div class="g4">'+''.join(card(f'{ico(i,BLUE,48)}<div class="h3" style="margin-top:32px">{t}</div><p class="p">{d}</p>','padding:40px;height:420px') for i,t,d in con)+'</div>',lead='Metrix Enterprises connects. The mark is two interlocked squares turned 45°: two parties, one system, held together with precision.')
# ---- primary logo
pg('02 · Logo','Primary logo',f'<div class="cd" style="height:560px;display:flex;align-items:center;justify-content:center">{img(L+"/horizontal/svg/metrix-horizontal-primary.svg","width:1120px")}</div>',lead='The single-line horizontal logo is the primary signature. Use it wherever space allows. Always use the master files; never retype or redraw it.')
pg('02 · Logo','Proportion system',f'''<div style="display:grid;grid-template-columns:1fr 360px;gap:48px;align-items:start">{card(img(L+"/construction/svg/metrix-construction-proportions.svg","width:100%"),"padding:24px")}
<div><table class="tb"><tr><th>Element</th><th>Stroke</th><th>Value*</th></tr><tr><td>Symbol</td><td><b>X</b></td><td>{XS:.2f}</td></tr><tr><td>METRIX</td><td><b>X/2</b></td><td>{XS/2:.2f}</td></tr><tr><td>ENTERPRISES</td><td><b>X/4</b></td><td>{XS/4:.2f}</td></tr><tr><td>Symbol to METRIX</td><td>2X</td><td>{2*XS:.2f}</td></tr><tr><td>METRIX to ENTERPRISES</td><td>X</td><td>{XS:.2f}</td></tr><tr><td>Clear space</td><td>2X</td><td>{2*XS:.2f}</td></tr></table>
<p class="p" style="margin-top:24px">*Units at METRIX cap height = 100. Symbol height = {MARK_HH:.1f} (3.27 × cap). ENTERPRISES is Montserrat Bold at half the METRIX cap height, tracked to exactly the METRIX width. The E is three bars of X/2.</p></div></div>''',lead='One rule drives the logo: line thickness halves at each step. Symbol stroke X, METRIX stroke X/2, ENTERPRISES stroke X/4.')
pg('02 · Logo','Symbol construction',f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center">{card(img(L+"/construction/svg/metrix-construction-grid.svg","width:100%"),"padding:16px")}
<div><p class="p" style="font-size:18px;line-height:30px">Two squares of side <b>a</b>, turned 45°, overlap at the centre O. Each is drawn with stroke <b>t = a/4 = X</b>, opened with a weave gap of <b>t/2</b> so one link passes over the other. Every vertex sits on a 45° grid of module <b>t/2</b>. The only angles are 45°, 90° and 135°.</p>
<table class="tb" style="margin-top:32px"><tr><td>Link square</td><td>a × a, rotated 45°</td></tr><tr><td>Stroke</td><td>t = a/4 = X</td></tr><tr><td>Weave gap · grid</td><td>t/2 = a/8</td></tr><tr><td>Bounding box</td><td>2.475a × 1.768a (1.40 : 1)</td></tr></table></div></div>''')
# clear space
cs=f'''<div style="position:relative;display:inline-block;background:repeating-linear-gradient(45deg,#EAF2FF 0 6px,#fff 6px 12px);outline:1px dashed #9DABC4">{img(L+"/horizontal/svg/metrix-horizontal-primary.svg","width:900px;display:block")}<div style="position:absolute;left:{CLEAR/(H_W+2*CLEAR)*900}px;top:{CLEAR/(H_W+2*CLEAR)*900}px;right:{CLEAR/(H_W+2*CLEAR)*900}px;bottom:{CLEAR/(H_W+2*CLEAR)*900}px;background:#fff;outline:1px solid #CED5E1;z-index:-0;mix-blend-mode:multiply"></div></div>'''
mins=f'''<table class="tb"><tr><th>Logo</th><th>Digital</th><th>Print</th></tr><tr><td>Horizontal</td><td>≥ 180 px wide</td><td>≥ 35 mm</td></tr><tr><td>Two-line</td><td>≥ 120 px wide</td><td>≥ 25 mm</td></tr><tr><td>Stacked</td><td>≥ 96 px wide</td><td>≥ 20 mm</td></tr><tr><td>Wordmark</td><td>≥ 64 px wide</td><td>≥ 15 mm</td></tr><tr><td>Symbol</td><td>≥ 24 px wide</td><td>≥ 8 mm</td></tr><tr><td>Favicon</td><td>16 px file</td><td>—</td></tr></table>
<p class="p" style="margin-top:24px">At the horizontal minimum, ENTERPRISES is 5 px tall. Below it, switch to the symbol or wordmark.</p>
<div style="display:flex;align-items:flex-end;gap:32px;margin-top:32px">{img(S+"/h-primary.svg","width:180px")}{img(S+"/m-primary.svg","width:24px")}</div>'''
pg('02 · Logo','Clear space and minimum size',f'<div style="display:grid;grid-template-columns:960px 1fr;gap:48px;align-items:start">{card(cs+cap("Clear space = 2X on all sides (hatched). Built into every master file."),"padding:24px")}<div>{mins}</div></div>')
# variations
var=''.join(card(img(f'{L}/horizontal/svg/metrix-horizontal-{cw}.svg','width:100%;display:block')+f'<div class="ov" style="padding:0 24px 20px;color:{LSTEEL if "rev" in cw else GREY}">{cw.replace("-"," ")}</div>',f'background:{NAVY if "rev" in cw else "#fff"};{"box-shadow:inset 0 0 0 1px #E1E3E6;" if "rev" not in cw else ""}') for cw in CW)
pg('02 · Logo','Colour variations',f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">{var}<div class="cd" style="padding:32px"><p class="p"><b>Primary</b> on white or Mist. <b>Reversed colour</b> on Navy. <b>Navy only</b> and <b>Mono black</b> for one-colour print, stamps and engraving. <b>Reversed white</b> on photography and dark single-colour surfaces.</p></div></div>')
pg('02 · Logo','Secondary logos',f'''<div class="g3">{card(img(L+"/stacked/svg/metrix-stacked-primary.svg","height:420px")+cap("Stacked · narrow and square spaces"),"padding:32px;display:flex;flex-direction:column;align-items:center")}
{card(img(L+"/mark/svg/metrix-mark-primary.svg","height:420px")+cap("Symbol · when the name is already present"),"padding:32px;display:flex;flex-direction:column;align-items:center")}
{card(img(L+"/wordmark/svg/metrix-wordmark-primary.svg","height:420px;width:100%;object-fit:contain")+cap("Wordmark · tight horizontal spaces"),"padding:32px;display:flex;flex-direction:column;align-items:center")}</div>''',lead='Same components, same sizes, rearranged. The stroke rule X · X/2 · X/4 holds in every version.')
pg('02 · Logo','Horizontal two-line logo',f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">{card(img(L+"/horizontal-two-line/svg/metrix-horizontal-two-line-primary.svg","width:100%;display:block")+cap("Primary","#6B7280").replace("margin-top:16px","padding:0 24px 20px"))}{card(img(L+"/horizontal-two-line/svg/metrix-horizontal-two-line-reversed-colour.svg","width:100%;display:block")+cap("Reversed colour","#C9D3E6").replace("margin-top:16px","padding:0 24px 20px"),"background:#0A2D6B")}</div>
<table class="tb" style="margin-top:40px;max-width:900px"><tr><td>Use</td><td>Headers, signage and layouts where the single line is too wide</td></tr><tr><td>Symbol to text block</td><td>2X</td></tr><tr><td>METRIX to ENTERPRISES</td><td>X · ENTERPRISES tracked to the METRIX width</td></tr><tr><td>Text block</td><td>Centred vertically on the symbol · strokes X · X/2 · X/4 unchanged</td></tr></table>''',lead='Symbol on the left; METRIX above ENTERPRISES on the right. The same components and sizes as the primary logo, set on two lines.')
pg('02 · Logo','App icon and favicon',f'''<div class="g4">{''.join(card(img(f"02-app-icons/svg/metrix-appicon-{k}.svg","width:200px;filter:drop-shadow(0 8px 20px rgba(10,45,107,.15))")+cap("App icon · "+k),"padding:48px;display:flex;flex-direction:column;align-items:center;background:"+("#EBEEF3" if k=="white" else "#fff")) for k in ("navy","blue","white"))}
{card('<div style="display:flex;gap:24px;align-items:flex-end;height:200px">'+img("02-app-icons/png/metrix-favicon-navy-16.png","width:16px")+img("02-app-icons/png/metrix-favicon-navy-32.png","width:32px")+img("02-app-icons/png/metrix-favicon-navy-64.png","width:64px")+'</div>'+cap("Favicon · 16 / 32 / 64"),"padding:48px;display:flex;flex-direction:column;align-items:center")}</div>
<p class="p" style="margin-top:32px">Corner radius 22.5% of the side. Symbol width 70% (86% on favicons for legibility at 16 px), centred on O. Exports at 1024 / 512 / 180 / 64 / 32 / 16 px and favicon.ico.</p>''')
mis=[('transform:rotate(-20deg)','Do not rotate'),('transform:scaleX(1.45)','Do not stretch or squash'),('filter:hue-rotate(140deg)','Do not recolour'),('filter:drop-shadow(6px 6px 4px rgba(0,0,0,.45))','Do not add effects'),('opacity:.35','Do not lower contrast'),('','Do not place on busy images')]
mm=''
for st,t in mis:
    bg='background:repeating-linear-gradient(45deg,#6B7280 0 10px,#9DABC4 10px 20px,#C9D3E6 20px 30px);' if 'busy' in t else ''
    mm+=card(f'<div style="height:200px;display:flex;align-items:center;justify-content:center;{bg}">{img(S+"/h-primary.svg","width:300px;"+st)}</div><div style="display:flex;gap:12px;align-items:center;padding:20px 24px"><b style="color:#C0221B;font:700 18px Montserrat">✕</b><span class="ov">{t}</span></div>','overflow:hidden')
pg('02 · Logo','Logo misuse',f'<div class="g3">{mm}</div>')
# colour
def swatch(n,h,u,cm):
    r,g,b=rgb(h); fg='#fff' if lum(h)<.4 else NAVY
    return card(f'<div style="background:{h};height:300px;padding:32px;display:flex;align-items:flex-end;font:700 24px Montserrat;color:{fg};{"box-shadow:inset 0 0 0 1px #E1E3E6;" if h=="#FFFFFF" else ""}">{n}</div><div style="padding:28px 32px" class="p"><b>{h}</b><br>RGB {r} {g} {b}<br>CMYK {cm}*<br><span style="color:{GREY}">{u}</span></div>','overflow:hidden')
m=json.load(open('/tmp/colour_meta.json'))
pg('03 · Colour','Colour palette',f'<div class="g4">{"".join(swatch(*c) for c in m["CORE"])}</div><p class="p" style="margin-top:24px;color:{GREY}">*CMYK values are starting points for coated stock. Always proof on press. Proportion of use: 60% White · 25% Navy · 10% Steel Grey · 5% Bright Blue.</p>',lead='Three approved colours on a white canvas. Navy leads, Bright Blue accents, Steel Grey supports.')
def ramp(f):
    return '<div style="display:flex;height:96px;border-radius:8px;overflow:hidden;margin-bottom:16px">'+''.join(f'<div style="flex:1;background:{v};color:{"#fff" if lum(v)<.3 else NAVY};padding:16px;font:500 12px/18px Montserrat"><b>{k}</b><br>{v}</div>' for k,v in sorted(TINTS[f].items(),reverse=True))+'</div>'
pairs=[('Navy on White',NAVY,WHITE),('Steel Grey on White',GREY,WHITE),('Bright Blue on White',BLUE,WHITE),('White on Navy',WHITE,NAVY),('Light Steel on Navy',LSTEEL,NAVY),('Bright Blue on Navy',BLUE,NAVY),('Steel Grey on Navy',GREY,NAVY)]
def rt(c): return ('AAA','#0A7A3D') if c>=7 else (('AA','#0A7A3D') if c>=4.5 else (('Large / UI only','#B26A00') if c>=3 else ('Do not use','#C0221B')))
rows=''.join(f'<tr><td><span style="display:inline-block;width:40px;height:28px;line-height:28px;text-align:center;border-radius:4px;background:{b};color:{f};font-weight:700;{"box-shadow:inset 0 0 0 1px #E1E3E6" if b==WHITE else ""}">Aa</span></td><td>{n}</td><td><b>{contrast(f,b):.2f}:1</b></td><td style="color:{rt(contrast(f,b))[1]};font-weight:700">{rt(contrast(f,b))[0]}</td></tr>' for n,f,b in pairs)
pg('03 · Colour','Tints and accessibility',f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:48px"><div>{ramp("navy")}{ramp("blue")}{ramp("grey")}<p class="p">Tints are for UI states, charts and backgrounds only, never for the logo.</p></div><div><table class="tb">{rows}</table><p class="p" style="margin-top:16px">Body text: Navy or Grey 700 on white. Text on Navy: White or Light Steel {LSTEEL}.</p></div></div>')
# type
fam=''.join(card(f'<div style="font:{w} 120px/1 Montserrat">Aa</div><div class="h3" style="margin-top:32px">Montserrat {n}</div><p class="p" style="color:{GREY}">{u}</p>','padding:40px') for w,n,u in [('700','Bold','Wordmark, ENTERPRISES, headings, overlines'),('600','SemiBold','Heading 3, buttons'),('500','Medium','UI labels, captions'),('400','Regular','Body text')])
pg('04 · Typography','Typeface',f'<div class="g4">{fam}</div><p class="p" style="margin-top:32px">Montserrat is open source (SIL OFL); the files are in 04-typography/fonts. Fallback: Helvetica Neue, Arial. Logo text is outlined and never typed.</p>',lead='One family in four weights keeps every touchpoint consistent with the wordmark.')
TS=[('Display','700',64,72,'0','X'),('Heading 1','700',48,56,'0',''),('Heading 2','700',32,40,'0','X/2'),('Heading 3','600',24,32,'0',''),('Body','400',16,26,'0','X/4'),('Small','400',14,22,'0',''),('Overline','700',12,16,'.09em','')]
tr=''.join(f'<div style="display:grid;grid-template-columns:180px 1fr 260px;align-items:baseline;gap:24px;padding:14px 0;border-top:1px solid #E1E3E6"><div class="ov">{n}</div><div style="font:{w} {s}px/{lh}px Montserrat;letter-spacing:{tk};{"text-transform:uppercase;" if n=="Overline" else ""}white-space:nowrap;overflow:hidden">{"Precision in every link" if s>=24 else ("Overline label" if n=="Overline" else "Metrix Enterprises connects supply chains with measured precision.")}</div><div class="p" style="color:{GREY}">{w} · {s}/{lh}{" · +"+tk if tk!="0" else ""}{" · "+x if x else ""}</div></div>' for n,w,s,lh,tk,x in TS)
pg('04 · Typography','Type scale and hierarchy',f'<div class="cd" style="padding:16px 40px">{tr}</div>',lead='Display, Heading 2 and Body step down 64 · 32 · 16, the same halving as the logo.')
# layout
grid12=''.join('<div style="background:rgba(0,123,255,.10);height:100%"></div>' for _ in range(12))
pg('05 · Layout','Grid, margins and spacing',f'''<div style="display:grid;grid-template-columns:1fr 420px;gap:48px">
<div class="cd" style="padding:24px"><div style="position:relative;height:520px;border:1px solid #E1E3E6;padding:0 40px"><div style="display:grid;grid-template-columns:repeat(12,1fr);gap:12px;height:100%">{grid12}</div>
<img src="{S}/h-primary.svg" style="position:absolute;left:40px;top:28px;width:140px"></div>{cap("Web · 12 columns · 80 px margins · 24 px gutters (shown at 50%)")}</div>
<div><table class="tb"><tr><th>Token</th><th>px</th></tr>{''.join(f'<tr><td>space-{i}</td><td><span style="display:inline-block;height:12px;width:{v}px;background:{BLUE};vertical-align:middle;margin-right:12px"></span>{v}</td></tr>' for i,v in enumerate([4,8,16,24,32,48,64,96,128],1))}</table>
<p class="p" style="margin-top:24px">Print margins: A4 / DL 20 mm, business card 6 mm, 1080 px social 96 px. Corner radius 8 px on UI. Everything aligns to one left edge.</p></div></div>''',lead='An 8 px base unit. All spacing is a step on this scale; nothing is placed by eye.')
# graphics
pg('06 · Graphic elements','Patterns',f'<div class="g4">{"".join(card(img(G+"/patterns/png/metrix-pattern-"+n+".png","width:100%;height:420px;object-fit:cover;display:block")+f"<div class=ov style=padding:20px>{t}</div>","overflow:hidden") for n,t in [("lattice-light","Link lattice · light"),("lattice-navy","Link lattice · navy"),("bars","E-bar rhythm · 3 : 2"),("mark-field","Mark field · tonal")])}</div>',lead='Every element is cut from the logo: the 45° link grid, the E-bar rhythm and the mark itself. Use one pattern per layout, behind content, never behind the logo.')
icg=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:12px;padding:20px 0">{ico(k,NAVY,40)}<div class="p" style="font-size:13px;color:{GREY}">{k.replace("-"," ").capitalize()}</div></div>' for k in ICONS)
pg('06 · Graphic elements','Icons and illustration',f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px"><div class="cd" style="display:grid;grid-template-columns:repeat(4,1fr);padding:16px">{icg}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">{"".join(card(img(G+"/illustrations/png/metrix-illustration-"+n+".png","width:100%;height:240px;object-fit:cover;display:block"),"overflow:hidden") for n in ("supergraphic","growth","flow"))}<div class="cd" style="padding:24px"><p class="p">Icons: 24 px grid, 2 px stroke, square caps, mitred joins. Illustration: flat, three colours at most, 45° geometry.</p></div></div></div>''')
pg('07 · Photography','Photography direction',fit(AP+'/photography/metrix-photography-direction.png'),lead='Honest, structured and calm. Real work and real places, composed on clear lines that echo the 45° grid. Replace placeholders with commissioned photography.')
pg('08 · Applications','Stationery',f'''<div style="display:grid;grid-template-columns:420px 1fr;gap:48px;align-items:start">{img(AP+"/stationery/png/metrix-letterhead-a4.png","width:420px;box-shadow:0 12px 32px rgba(10,45,107,.12)")}
<div><div style="display:flex;gap:24px">{img(AP+"/stationery/png/metrix-business-card-front.png","width:400px;box-shadow:0 12px 32px rgba(10,45,107,.12)")}{img(AP+"/stationery/png/metrix-business-card-back.png","width:400px;box-shadow:0 12px 32px rgba(10,45,107,.12)")}</div>
{img(AP+"/stationery/png/metrix-envelope-dl.png","width:824px;margin-top:32px;box-shadow:0 12px 32px rgba(10,45,107,.12)")}</div></div>''')
pg('08 · Applications','Website',f'<div style="height:640px;overflow:hidden;border-radius:8px;box-shadow:0 12px 32px rgba(10,45,107,.12)">{img(AP+"/digital/metrix-website-homepage.png","width:100%")}</div>',lead='Primary buttons are White on Navy or Navy on White (13:1). Bright Blue marks links, focus and active states.')
pg('08 · Applications','Social media',f'<div class="g3">{"".join(img(AP+f"/social/metrix-social-post-{i}.png","width:100%;box-shadow:0 12px 32px rgba(10,45,107,.12)") for i in (1,2,3))}</div>',lead='96 px margins. Overline, headline, logo bottom-left. One message per post.')
pg('08 · Applications','Packaging',fit(AP+'/packaging/metrix-packaging-system.png'),lead='White and Navy only, one logo per face. Horizontal logo on long faces, symbol on short faces.')
# files
tree='''01-logos/        horizontal · horizontal-two-line · stacked · wordmark · mark  (svg + png 2000/4000 px) · construction
02-app-icons/    app icons 1024–16 px · favicons · favicon.ico
03-colour/       metrix-tokens.css · metrix-colours.json · .ase (Adobe) · .gpl
04-typography/   Montserrat Regular · Medium · SemiBold · Bold (ttf + woff2)
05-graphic-elements/  patterns · icons (svg) · illustrations
06-applications/ stationery (print PDF + PNG) · digital · social · packaging · photography
source/          editable HTML templates and logo assets without margins
metrix-brand-guidelines.html / .pdf'''
pg('09 · Files','Asset organisation',f'<div class="cd" style="padding:48px"><pre style="font:500 18px/34px Montserrat;color:{NAVY};white-space:pre-wrap">{tree}</pre></div><p class="p" style="margin-top:24px">File names: metrix-[lockup]-[colourway]-[size].ext · colourways: primary, navy-only, mono-black, reversed-colour, reversed-white.</p>')
ch=['Primary logo rebuilt as a single line: symbol · METRIX · ENTERPRISES.','Stroke system applied: symbol X, METRIX X/2, ENTERPRISES X/4 (verified 46.38 / 23.15 / 11.58 in export).','E bars corrected from 25 to X/2 so they match the other letter strokes; M–E and E–T gaps evened.','ENTERPRISES set in Montserrat Bold at half size, tracked to the METRIX width; decorative side rules and divider removed.','Spacing expressed in X (2X, X, clear space 2X) instead of fixed numbers.','Construction diagram redrawn to match the actual symbol (old diagram did not).','Gradients, metallic and 3D treatments removed from the kit; flat colour only.','Guidelines now set in Montserrat (old file fell back to Arial).','New: graphic elements, icons, photography direction, stationery, web, social and packaging templates.']
pg('10 · Notes','What changed in version 2.0',f'<div class="cd" style="padding:24px 48px">'+''.join(f'<div class="p" style="padding:14px 0;border-top:{"0" if i==0 else "1px solid #E1E3E6"};font-size:17px">{t}</div>' for i,t in enumerate(ch))+'</div>')
num[0]+=1
pages.append(f'<section class="pg" style="background:{NAVY};display:flex;align-items:center;justify-content:center"><img src="{S}/m-reversed-colour.svg" style="width:240px"></section>')
toc='<div style="columns:2;column-gap:96px;margin-top:24px">'+''.join(f'<div style="display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid #E1E3E6;break-inside:avoid;font:500 18px Montserrat"><span><span style="color:{GREY};display:inline-block;width:56px">{n:02d}</span>{t}</span><span style="color:{GREY}">{s.split(" · ")[1]}</span></div>' for s,t,n in TOC)+'</div>'
pages[1]=f'<section class="pg"><div class="ov">Contents</div><h2>Contents</h2><div class="bd">{toc}</div><div class="ft"><span>Metrix Enterprises · Brand Guidelines 2.0</span><span>02</span></div></section>'
css=f'''@font-face{{font-family:Montserrat;src:url(04-typography/fonts/Montserrat-Regular.woff2);font-weight:400}}@font-face{{font-family:Montserrat;src:url(04-typography/fonts/Montserrat-Medium.woff2);font-weight:500}}@font-face{{font-family:Montserrat;src:url(04-typography/fonts/Montserrat-SemiBold.woff2);font-weight:600}}@font-face{{font-family:Montserrat;src:url(04-typography/fonts/Montserrat-Bold.woff2);font-weight:700}}
@page{{size:1600px 1000px;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}html{{background:#D9DEE6}}body{{font-family:Montserrat,Arial,sans-serif;color:{NAVY};-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:1600px;height:1000px;padding:88px 112px 0;position:relative;overflow:hidden;margin:0 auto 32px;page-break-after:always;break-after:page}}
@media print{{html{{background:none}}.pg{{margin:0}}}}
h2{{font:700 48px/56px Montserrat;margin:12px 0 0}}.lead{{font:500 18px/28px Montserrat;max-width:1000px;margin-top:16px}}.bd{{margin-top:48px}}
.ov{{font:700 12px/16px Montserrat;letter-spacing:.09em;text-transform:uppercase;color:{GREY}}}
.ft{{position:absolute;left:112px;right:112px;bottom:40px;display:flex;justify-content:space-between;font:500 12px Montserrat;color:{GREY}}}
.cd{{background:#fff;border-radius:8px;box-shadow:0 0 0 1px #E1E3E6}}.h3{{font:700 24px/32px Montserrat}}.p{{font:400 15px/24px Montserrat;color:#30333A}}.p b{{color:{NAVY}}}
.g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}.g4{{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}}
.tb{{width:100%;border-collapse:collapse;font:500 15px Montserrat}}.tb th{{text-align:left;font:700 12px Montserrat;letter-spacing:.09em;text-transform:uppercase;color:{GREY};padding:10px 0}}.tb td{{padding:12px 0;border-top:1px solid #E1E3E6}}'''
html=f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Metrix Enterprises · Brand Guidelines 2.0</title><style>{css}</style></head><body>{"".join(pages)}</body></html>'
open('/tmp/kit/metrix-brand-guidelines.html','w').write(html)
subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--print-to-pdf=/tmp/kit/metrix-brand-guidelines.pdf','--no-pdf-header-footer','--virtual-time-budget=8000','file:///tmp/kit/metrix-brand-guidelines.html'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('pages',num[0])
