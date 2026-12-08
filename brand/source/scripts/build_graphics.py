import sys; sys.path.insert(0,'/tmp/src')
from core import *; from tokens import *; from render import *
import json
G='/tmp/kit/05-graphic-elements'
def w(path,txt): os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(txt)
# ---------------- ICONS (24 grid, 2px stroke, square caps, mitre joins) ----------------
ICONS={
'interconnection':'<path d="M8 3 L13 8 L8 13 L3 8 Z"/><path d="M16 11 L21 16 L16 21 L11 16 Z"/><path d="M12.5 12.5 L11.5 11.5"/>',
'precision':'<path d="M12 2.5 L21.5 12 L12 21.5 L2.5 12 Z"/><path d="M12 8 L16 12 L12 16 L8 12 Z"/><path d="M12 2.5 V6 M12 18 V21.5 M2.5 12 H6 M18 12 H21.5"/>',
'growth':'<path d="M3 21 H21"/><path d="M5 17 H9 V21 H5 Z"/><path d="M10 12 H14 V21 H10 Z"/><path d="M15 6 H19 V21 H15 Z"/>',
'continuity':'<path d="M12 12 L7.5 7.5 L3 12 L7.5 16.5 Z M12 12 L16.5 7.5 L21 12 L16.5 16.5 Z"/>',
'supply-chain':'<path d="M12 3 L20 7.5 V16.5 L12 21 L4 16.5 V7.5 Z"/><path d="M4 7.5 L12 12 L20 7.5"/><path d="M12 12 V21"/>',
'reliability':'<path d="M12 3 L20 6 V12 C20 16.5 16.5 19.5 12 21 C7.5 19.5 4 16.5 4 12 V6 Z"/><path d="M8.5 12 L11 14.5 L15.5 9.5"/>',
'network':'<path d="M3 3 H8 V8 H3 Z"/><path d="M16 3 H21 V8 H16 Z"/><path d="M9.5 16 H14.5 V21 H9.5 Z"/><path d="M8 5.5 H16 M5.5 8 L9.5 16 M18.5 8 L14.5 16"/>',
'analytics':'<path d="M3 3 V21 H21"/><path d="M7 15 L11 11 L14 14 L20 7"/><path d="M17 7 H20 V10"/>',
'logistics':'<path d="M2 6 H14 V17 H2 Z"/><path d="M14 9.5 H18.5 L22 13 V17 H14"/><path d="M5 17 V19 M18 17 V19"/>',
'global':'<path d="M12 2.5 A9.5 9.5 0 1 0 12 21.5 A9.5 9.5 0 1 0 12 2.5 Z"/><path d="M2.5 12 H21.5"/><path d="M12 2.5 C8 7 8 17 12 21.5 C16 17 16 7 12 2.5"/>',
'contact':'<path d="M2.5 5 H21.5 V19 H2.5 Z"/><path d="M2.5 6 L12 13.5 L21.5 6"/>',
'location':'<path d="M12 21.5 C12 21.5 5 15 5 9.5 A7 7 0 0 1 19 9.5 C19 15 12 21.5 12 21.5 Z"/><path d="M12 7 H14.5 V12 H9.5 V7 Z" />',
}
def icon_svg(name,color=NAVY,size=24,sw=2):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="square" stroke-linejoin="miter"><title>{name}</title>{ICONS[name]}</svg>')
for n in ICONS: w(f'{G}/icons/svg/metrix-icon-{n}.svg',icon_svg(n,NAVY,24))
# icon sheet
cells=''; names=list(ICONS)
for i,n in enumerate(names):
    cx=(i%6)*200+100; cy=(i//6)*200+100
    cells+=f'<g transform="translate({cx-48} {cy-60}) scale(4)" fill="none" stroke="{NAVY}" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter">{ICONS[n]}</g>'
    cells+=f'<text x="{cx}" y="{cy+80}" text-anchor="middle" font-family="Montserrat" font-weight="500" font-size="14" fill="{GREY}">{n}</text>'
sheet=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400"><rect width="1200" height="400" fill="#fff"/>{cells}</svg>'
# ---------------- PATTERNS ----------------
def pat_lattice(W=1600,H=1000,bg=WHITE,line='#CED5E1',acc=BLUE,u=40):
    # 45deg grid with module u; a few accent cells (blue 10%/navy) on grid
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    d=''
    import math
    step=u*math.sqrt(2)
    n=int((W+H)/step)+4
    for i in range(-n,n):
        o=i*step*1.0
        d+=f'M{o:.2f} 0 L{o+H:.2f} {H} '
        d+=f'M{o:.2f} {H} L{o+H:.2f} 0 '
    s.append(f'<path d="{d}" stroke="{line}" stroke-width="1" fill="none"/>')
    return s
def lattice_svg(bg=WHITE,line='#DCE3EF',cells=((6,4,'navy'),(7,5,'blue'),(8,4,'tint'),(9,5,'tint2'),(14,8,'tint'),(15,7,'navy'),(16,8,'blue'))):
    W,H,u=1600,1000,50
    s=pat_lattice(W,H,bg,line,u=u/1.0)
    # accent diamonds placed on diagonal-grid intersections (side u*sqrt2): centres at (k*2*u... ) simple lattice of diamonds
    step=u*1.41421356
    for (i,j,k) in cells:
        cx=i*step+ (step/2 if j%2 else 0)+40; cy=j*step/2+30
        col={'navy':NAVY,'blue':BLUE,'tint':'#CCE5FF','tint2':'#CED5E1'}[k]
        s.append(f'<path d="M{cx:.1f} {cy-step/2:.1f} L{cx+step/2:.1f} {cy:.1f} L{cx:.1f} {cy+step/2:.1f} L{cx-step/2:.1f} {cy:.1f} Z" fill="{col}"/>')
    s.append('</svg>'); return ''.join(s)
def bars_svg(bg=NAVY,fg=BLUE,faint='#123A82'):
    W,H=1600,1000; s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    bh=50; gap=25   # bar = C/2 , gap = C/4 (E-bar rule: bar:gap = 2:1)
    y=75; r=0
    widths=[1200,1200,900,600,1200,300,900,1200,600,1200,300,900]
    while y+bh<=H-50:
        wd=widths[r%len(widths)]; col=fg if r%3==0 else faint
        s.append(f'<rect x="{W-wd-100}" y="{y}" width="{wd}" height="{bh}" fill="{col}"/>')
        y+=bh+gap; r+=1
    s.append('</svg>'); return ''.join(s)
def field_svg(bg=MIST):
    W,H,a=1600,1000,64; s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    # interlocking square outlines on a/8 weave: rows of rotated squares of side a, stroke a/4... use stroke a/8 for calm
    import math
    t=a/8
    for r in range(-1,11):
        for c in range(-1,14):
            cx=c*a*1.5+(a*0.75 if r%2 else 0)+50; cy=r*a*0.75+20
            col=NAVY if (r+c)%4==0 else (BLUE if (r+c)%4==2 else LSTEEL)
            h=a*0.7071
            s.append(f'<path d="M{cx:.1f} {cy-h:.1f} L{cx+h:.1f} {cy:.1f} L{cx:.1f} {cy+h:.1f} L{cx-h:.1f} {cy:.1f} Z" fill="none" stroke="{col}" stroke-width="{t}" stroke-linejoin="miter"/>')
    s.append('</svg>'); return ''.join(s)
import math
def lattice2(bg=WHITE,line='#DCE3EF',W=1600,H=1000,u=56.0):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    d=''; n=int((W+H)/u)+2
    for i in range(-n,n):
        x=i*u; d+=f'M{x:.1f} 0 L{x+H:.1f} {H} M{x:.1f} {H} L{x+H:.1f} 0 '
    o.append(f'<path d="{d}" stroke="{line}" stroke-width="1.5" fill="none"/></svg>'); return ''.join(o)
def bars2(bg=NAVY,acc=BLUE,tone='#16418F',W=1600,H=1000):
    # E-bar rhythm: bar 3u, gap 2u; groups of three (blue, tone, tone); widths 100/66/33% of a 12-col span
    u=12.0; bh=3*u*2; gap=2*u*2; o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    y=gap*2; i=0; full=W*0.75
    seq=[1.0,0.6667,0.3333]
    while y+bh<=H-gap:
        wd=full*seq[i%3]; col=acc if i%3==0 else tone
        o.append(f'<rect x="{W-wd:.1f}" y="{y:.1f}" width="{wd:.1f}" height="{bh:.1f}" fill="{col}"/>')
        y+=bh+(gap if i%3!=2 else gap*2); i+=1
    o.append('</svg>'); return ''.join(o)
def markfield(bg=NAVY,c1='#13397D',c2='#16418F',W=1600,H=1000):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>']
    mh=80.0; mw=mh*MARK_W/MARK_H; k=mh/MARK_H; sx=mw*1.6; sy=mh*1.6
    r=0; y=-mh/2
    while y<H:
        x=-(sx/2 if r%2 else 0)
        while x<W:
            o.append(f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.5f}) translate({-MARK_BOX[0]} {-MARK_BOX[1]})"><path fill="{c1}" fill-rule="evenodd" d="{MARK_NAVY_D}"/><path fill="{c2}" fill-rule="evenodd" d="{MARK_BLUE_D}"/></g>')
            x+=sx
        y+=sy; r+=1
    o.append('</svg>'); return ''.join(o)
def supergraphic(W=1600,H=1000):
    k=H*1.2/MARK_H; mx=W*0.30; my=-H*0.10
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{NAVY}"/>'
            f'<g transform="translate({mx:.1f} {my:.1f}) scale({k:.4f}) translate({-MARK_BOX[0]} {-MARK_BOX[1]})"><path fill="#16418F" fill-rule="evenodd" d="{MARK_NAVY_D}"/><path fill="{BLUE}" fill-rule="evenodd" d="{MARK_BLUE_D}"/></g></svg>')
pats={'lattice-light':lattice2(),'lattice-navy':lattice2(NAVY,'#16418F'),'bars':bars2(),'mark-field':markfield()}
import shutil; shutil.rmtree(f'{G}/patterns',ignore_errors=True)
for n,sv in pats.items():
    w(f'{G}/patterns/svg/metrix-pattern-{n}.svg',sv)
    svg_png(f'{G}/patterns/svg/metrix-pattern-{n}.svg',f'{G}/patterns/png/metrix-pattern-{n}.png',1600,1000,1,False)
# ---------------- ILLUSTRATIONS ----------------
def illus_network():
    # three linked squares (nodes) on a/8 grid, with bar growth; flat, 3 colours
    W,H=1600,1000; a=160; t=a/4
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{MIST}"/>']
    # large mark ghost
    k=3.2; mx=(W-MARK_W*k)/2; my=(H-MARK_H*k)/2
    s.append(f'<g transform="translate({mx:.1f} {my:.1f}) scale({k}) translate({-MARK_BOX[0]} {-MARK_BOX[1]})"><path fill="{NAVY}" fill-rule="evenodd" d="{MARK_NAVY_D}"/><path fill="{BLUE}" fill-rule="evenodd" d="{MARK_BLUE_D}"/></g>')
    s.append('</svg>'); return ''.join(s)
def illus_growth():
    W,H=1600,1000; s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{WHITE}"/>']
    bw=120; gap=60; x0=380; base=860
    hs=[100,180,280,400,540]
    for i,h in enumerate(hs):
        col=BLUE if i==len(hs)-1 else (NAVY if i%2==0 else '#6C81A6')
        s.append(f'<rect x="{x0+i*(bw+gap)}" y="{base-h}" width="{bw}" height="{h}" fill="{col}"/>')
    s.append(f'<rect x="{x0-60}" y="{base}" width="{5*bw+4*gap+120}" height="8" fill="{GREY}"/>')
    # linked squares marker above last bar
    cx=x0+4*(bw+gap)+bw/2; cy=base-540-130
    s.append(f'<path d="M{cx} {cy-70} L{cx+70} {cy} L{cx} {cy+70} L{cx-70} {cy} Z" fill="none" stroke="{NAVY}" stroke-width="20" stroke-linejoin="miter"/>')
    s.append('</svg>'); return ''.join(s)
def illus_flow():
    W,H=1600,1000; s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{NAVY}"/>']
    nodes=[(300,500),(700,300),(900,700),(1300,500)]
    for (x1,y1),(x2,y2) in zip(nodes,nodes[1:]):
        s.append(f'<path d="M{x1} {y1} L{x2} {y1} L{x2} {y2}" stroke="{LSTEEL}" stroke-width="8" fill="none" opacity=".55"/>')
    for i,(x,y) in enumerate(nodes):
        col=BLUE if i in (1,3) else WHITE
        s.append(f'<path d="M{x} {y-80} L{x+80} {y} L{x} {y+80} L{x-80} {y} Z" fill="{col}"/>')
        s.append(f'<path d="M{x} {y-34} L{x+34} {y} L{x} {y+34} L{x-34} {y} Z" fill="{NAVY}"/>')
    s.append('</svg>'); return ''.join(s)
ill={'supergraphic':supergraphic(),'growth':illus_growth(),'flow':illus_flow()}
shutil.rmtree(f'{G}/illustrations',ignore_errors=True)
for n,s in ill.items():
    w(f'{G}/illustrations/svg/metrix-illustration-{n}.svg',s)
    svg_png(f'{G}/illustrations/svg/metrix-illustration-{n}.svg',f'{G}/illustrations/png/metrix-illustration-{n}.png',1600,1000,1,False)
# icon sheet png
w('/tmp/_iconsheet.svg',sheet)
svg_png('/tmp/_iconsheet.svg',f'{G}/icons/png/metrix-icon-sheet.png',1200,400,2,False)
json.dump(list(ICONS),open('/tmp/icons.json','w'))
print('ok')
