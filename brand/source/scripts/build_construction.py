import sys; sys.path.insert(0,'/tmp/src')
from core import *; from render import svg_png
import math
D='/tmp/kit/01-logos/construction'; os.makedirs(D+'/svg',exist_ok=True); os.makedirs(D+'/png',exist_ok=True)
RED='#D9381E'
def t(x,y,s,txt,col=RED,anchor='middle',w=600):
    return f'<text x="{fmt(x)}" y="{fmt(y)}" text-anchor="{anchor}" font-family="Montserrat" font-weight="{w}" font-size="{s}" fill="{col}">{txt}</text>'
def hdim(x0,x1,y,lab,col=RED,s=22):
    return (f'<path d="M{fmt(x0)} {fmt(y)} H{fmt(x1)} M{fmt(x0)} {fmt(y-10)} V{fmt(y+10)} M{fmt(x1)} {fmt(y-10)} V{fmt(y+10)}" stroke="{col}" stroke-width="2" fill="none"/>'+t((x0+x1)/2,y-14,s,lab,col))
def vdim(x,y0,y1,lab,col=RED,s=22,side=1):
    return (f'<path d="M{fmt(x)} {fmt(y0)} V{fmt(y1)} M{fmt(x-10)} {fmt(y0)} H{fmt(x+10)} M{fmt(x-10)} {fmt(y1)} H{fmt(x+10)}" stroke="{col}" stroke-width="2" fill="none"/>'+t(x+side*16,(y0+y1)/2+8,s,lab,col,'start' if side>0 else 'end'))
# ---------- 1. stroke system on the horizontal lockup
p=CLEAR*1.0; W=H_W+2*p; H=MARK_HH+2*p+260
top=(MARK_HH-100)/2; xw=MARK_WW+G1; xe=xw+WORD_W+G2
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{fmt(W)}" height="{fmt(H)}"><rect width="100%" height="100%" fill="#fff"/>']
o.append(f'<rect x="0" y="0" width="{fmt(W)}" height="{fmt(MARK_HH+2*p)}" fill="none" stroke="#9DABC4" stroke-dasharray="8 8"/>')
o.append(f'<rect x="{fmt(p)}" y="{fmt(p)}" width="{fmt(H_W)}" height="{fmt(MARK_HH)}" fill="none" stroke="#CED5E1"/>')
o.append(f'<g transform="translate({fmt(p)} {fmt(p)})">{mark_g("primary",0,0,MARK_HH)}{word_g("primary",xw,top)}<path fill="{GREY}" transform="translate({fmt(xe)} {fmt(top+100)})" d="{ENT_D}"/></g>')
# stroke callouts: mark stroke on upper-left leg (perpendicular), METRIX I stem, ENTERPRISES I stem
# mark: navy outer top vertex at (mark x centre of navy) ; perpendicular across upper-left leg at its midpoint
k=MARK_HH/MARK_H
def mp(x,y): return (p+(x-MARK_BOX[0])*k, p+(y-MARK_BOX[1])*k)
# upper-left leg of navy: outer edge from (80,221.421) to (221.421,80); inner from (136.569,221.421) to (221.421,136.569)
ax,ay=mp(150.71,150.71); bx,by=mp(150.71+20,150.71+20)
o.append(f'<path d="M{fmt(ax)} {fmt(ay)} L{fmt(bx)} {fmt(by)}" stroke="{RED}" stroke-width="3"/>')
o.append(t(ax-20,ay-20,28,'X','#D9381E','end',700))
iy=p+top+40; ix0=p+xw+(900.2-WORD_X0); ix1=ix0+STEM
o.append(f'<path d="M{fmt(ix0)} {fmt(iy)} H{fmt(ix1)}" stroke="{RED}" stroke-width="3"/>'+t((ix0+ix1)/2,p+top-16,28,'X/2',RED,'middle',700))
# ENTERPRISES first E stem
ex0=p+xe; o.append(f'<path d="M{fmt(ex0)} {fmt(p+top+100-ENT_CAP/2)} H{fmt(ex0+XS/4)}" stroke="{RED}" stroke-width="3"/>'+t(ex0+6,p+top+100+40,28,'X/4',RED,'middle',700))
# spacing dims under
yb=MARK_HH+2*p+60
o.append(hdim(p,p+MARK_WW,yb,'symbol',col=NAVY)); o.append(hdim(p+MARK_WW,p+xw,yb,'2X')); o.append(hdim(p+xw+WORD_W,p+xe,yb,'X'))
o.append(hdim(p+xw,p+xw+WORD_W,yb+80,'METRIX',col=NAVY)); o.append(hdim(p+xe,p+xe+ENT_W,yb+80,'ENTERPRISES = METRIX width',col=NAVY))
o.append(hdim(0,p,yb+160,'2X')); o.append(hdim(p+H_W,W,yb+160,'2X'))
o.append('</svg>')
open(D+'/svg/metrix-construction-proportions.svg','w').write(''.join(o))
svg_png(D+'/svg/metrix-construction-proportions.svg',D+'/png/metrix-construction-proportions.png',W,H,2000/W,False)
# ---------- 2. mark grid (a/8 lattice on 45 degrees)
S=1.6; pad=120; MW,MH_=MARK_W*S,MARK_H*S
W2=MW+2*pad; H2=MH_+2*pad
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W2)} {fmt(H2)}" width="{fmt(W2)}" height="{fmt(H2)}"><rect width="100%" height="100%" fill="#fff"/>']
def q(x,y): return (pad+(x-MARK_BOX[0])*S, pad+(y-MARK_BOX[1])*S)
step=20*math.sqrt(2)   # a/8 = 20 in rotated frame -> 28.284 along x
d=''
for kk in range(-40,40):
    c=kk*step  # x - y = c   (through navy centre at x-y=0)
    x0,y0=q(MARK_BOX[0]-200, MARK_BOX[0]-200-c); x1,y1=q(MARK_BOX[2]+200, MARK_BOX[2]+200-c); d+=f'M{fmt(x0)} {fmt(y0)} L{fmt(x1)} {fmt(y1)} '
    c2=442.843+kk*step  # x + y = c2
    x0,y0=q(MARK_BOX[0]-200, c2-MARK_BOX[0]+200); x1,y1=q(MARK_BOX[2]+200, c2-MARK_BOX[2]-200); d+=f'M{fmt(x0)} {fmt(y0)} L{fmt(x1)} {fmt(y1)} '
o.append(f'<clipPath id="c"><rect x="{pad/2}" y="{pad/2}" width="{fmt(W2-pad)}" height="{fmt(H2-pad)}"/></clipPath><path clip-path="url(#c)" d="{d}" stroke="#DCE3EF" stroke-width="1.2" fill="none"/>')
o.append(f'<g transform="translate({pad} {pad}) scale({S}) translate({-MARK_BOX[0]} {-MARK_BOX[1]})"><path fill="{NAVY}" fill-rule="evenodd" d="{MARK_NAVY_D}"/><path fill="{BLUE}" fill-rule="evenodd" d="{MARK_BLUE_D}"/></g>')
# centres
for (cx,cy),lab in [((221.421,221.421),'Cₐ'),((334.558,221.421),'C_b'),((277.99,221.421),'O')]:
    x,y=q(cx,cy); o.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="6" fill="{RED}"/>')
o.append(t(W2/2,H2-40,20,'Grid module g = t/2 · stroke t = X · every vertex lies on the 45° grid',GREY,'middle',500))
o.append('</svg>')
open(D+'/svg/metrix-construction-grid.svg','w').write(''.join(o))
svg_png(D+'/svg/metrix-construction-grid.svg',D+'/png/metrix-construction-grid.png',W2,H2,2000/W2,False)
print('ok',W,H,W2,H2)
