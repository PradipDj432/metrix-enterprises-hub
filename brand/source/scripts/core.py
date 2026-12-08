"""Metrix geometry core. Unit: C = cap height of METRIX = 100."""
import re, subprocess, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

OLD='/tmp/v1/metrix-brand-kit/svg/'
NAVY,BLUE,GREY,LSTEEL,WHITE,BLACK='#0A2D6B','#007BFF','#6B7280','#C9D3E6','#FFFFFF','#000000'

def _read(n): return open(OLD+n).read()
# --- exact existing geometry -------------------------------------------------
_m=_read('metrix-mark-primary.svg')
_mp=re.findall(r'<path fill="(#\w+)" fill-rule="evenodd"\s+d="([^"]+)"',_m)
MARK_NAVY_D,MARK_BLUE_D=_mp[0][1],_mp[1][1]
MARK_BOX=(80.0,80.0,475.98,362.843)           # x0,y0,x1,y1  (2.475a x 1.768a, a=160)
MARK_W=MARK_BOX[2]-MARK_BOX[0]; MARK_H=MARK_BOX[3]-MARK_BOX[1]
_h=_read('metrix-horizontal-primary.svg')
WORD_D=re.findall(r'<path fill="#0A2D6B" d="(M463[^"]+)"',_h)[0]   # M,T,R,I,X outlines, cap 100 (y100-200)
WORD_X0,WORD_X1=463.2,1036.77
WORD_W=WORD_X1-WORD_X0                       # = X/2
X=2*WORD_W                                   # primary logo width
BARS=[(602.486+(-3.0),137.5-37.5,75.571,25.0)]  # placeholder replaced below
STEM=23.1428                                   # METRIX Bold stem at cap 100 = X/2
XS=2*STEM                                      # X = mark stroke
BGAP=(100-3*STEM)/2
E_BARS=[(599.486,100+i*(STEM+BGAP),75.571,STEM) for i in range(3)]  # optical kern: E shifted -3 -> M|E 23.6, E|T 14.8

# --- ENTERPRISES from Montserrat Medium -------------------------------------
FD='/tmp/fonts/'
_f=TTFont(FD+'Montserrat-Bold.ttf'); _gs=_f.getGlyphSet(); _cm=_f.getBestCmap(); _hm=_f['hmtx']
def enterprises(width, cap):
    """Return (path d, tracking_em) with ink width exactly `width`, cap height `cap`, ink-left at x=0, baseline y=0 (up negative)."""
    txt='ENTERPRISES'; s=cap/700.0
    glyphs=[]; 
    for ch in txt:
        g=_cm[ord(ch)]; bp=BoundsPen(_gs); _gs[g].draw(bp); glyphs.append((g,_hm[g][0],bp.bounds))
    # ink width = sum(adv) - lsb0 - rsb_last + 10*track  (font units)
    nat=sum(a for _,a,_ in glyphs[:-1]) + glyphs[-1][2][2] - glyphs[0][2][0]
    track=(width/s-nat)/10.0
    x=-glyphs[0][2][0]; d=''
    for g,adv,b in glyphs:
        p=SVGPathPen(_gs); _gs[g].draw(TransformPen(p,(s,0,0,-s,x*s,0))); d+=p.getCommands()+' '; x+=adv+track
    return d.strip(), track/1000.0

def fmt(v): return ('%.3f'%v).rstrip('0').rstrip('.')

# --- colourways --------------------------------------------------------------
CW={ # mark navy, mark blue, METRIX, E bars, ENTERPRISES/rules
 'primary':          (NAVY,BLUE,NAVY,BLUE,GREY),
 'navy-only':        (NAVY,NAVY,NAVY,NAVY,NAVY),
 'mono-black':       (BLACK,BLACK,BLACK,BLACK,BLACK),
 'reversed-colour':  (WHITE,BLUE,WHITE,BLUE,LSTEEL),
 'reversed-white':   (WHITE,WHITE,WHITE,WHITE,WHITE),
}
def mark_g(cw,x,y,h):
    """mark of height h, ink top-left at (x,y)"""
    k=h/MARK_H; c=CW[cw]
    return (f'<g transform="translate({fmt(x)} {fmt(y)}) scale({fmt(k)}) translate({-MARK_BOX[0]} {-MARK_BOX[1]})">'
            f'<path fill="{c[0]}" fill-rule="evenodd" d="{MARK_NAVY_D}"/><path fill="{c[1]}" fill-rule="evenodd" d="{MARK_BLUE_D}"/></g>')
def word_g(cw,x,y,scale=1.0):
    """METRIX with ink top-left at (x,y), cap height 100*scale"""
    c=CW[cw]
    bars=''.join(f'<rect fill="{c[3]}" x="{fmt(bx)}" y="{fmt(by)}" width="{fmt(bw)}" height="{fmt(bh)}"/>' for bx,by,bw,bh in E_BARS)
    return (f'<g transform="translate({fmt(x)} {fmt(y)}) scale({fmt(scale)}) translate({-WORD_X0} -100)">'
            f'<path fill="{c[2]}" d="{WORD_D}"/>{bars}</g>')

# --- horizontal single-line lockup (stroke system: mark X, METRIX X/2, ENTERPRISES X/4)
ENT_CAP=(XS/4)/(162.385/700)                   # Bold stem/cap = 0.23198  -> cap = 49.88 (half METRIX)
ENT_W=WORD_W                                   # ENTERPRISES tracked to METRIX width
ENT_D,ENT_TRACK=enterprises(ENT_W,ENT_CAP)
MARK_HH=XS/(40/282.843)                        # mark stroke t = 0.14142 x mark height
MARK_WW=MARK_HH*MARK_W/MARK_H
G1=2*XS; G2=XS                                 # mark->METRIX = 2X, METRIX->ENTERPRISES = X
CLEAR=2*XS                                     # clear space = 2X (~ METRIX cap height)
H_W=MARK_WW+G1+WORD_W+G2+ENT_W
def horizontal(cw,pad=None,bg=None,tight=False):
    p=0 if tight else (CLEAR if pad is None else pad)
    W=H_W+2*p; H=MARK_HH+2*p
    c=CW[cw]; top=(MARK_HH-100)/2
    x_word=MARK_WW+G1; x_ent=x_word+WORD_W+G2
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{fmt(W)}" height="{fmt(H)}"><title>Metrix Enterprises</title>']
    if bg: s.append(f'<rect width="{fmt(W)}" height="{fmt(H)}" fill="{bg}"/>')
    s.append(f'<g transform="translate({fmt(p)} {fmt(p)})">')
    s.append(mark_g(cw,0,0,MARK_HH))
    s.append(word_g(cw,x_word,top))
    s.append(f'<path fill="{c[4]}" transform="translate({fmt(x_ent)} {fmt(top+100)})" d="{ENT_D}"/>')
    s.append('</g></svg>')
    return ''.join(s)
if __name__=='__main__':
    print('X',XS,'mark h',MARK_HH,'w',MARK_WW,'ent cap',ENT_CAP,'track',ENT_TRACK,'H_W',H_W)

# --- stacked lockup ---------------------------------------------------------
def stacked(cw,pad=None,bg=None,tight=False):
    p=0 if tight else (CLEAR if pad is None else pad)
    W=WORD_W+2*p; H=MARK_HH+G1+100+G2+ENT_CAP+2*p
    c=CW[cw]
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{fmt(W)}" height="{fmt(H)}"><title>Metrix Enterprises</title>']
    if bg: s.append(f'<rect width="{fmt(W)}" height="{fmt(H)}" fill="{bg}"/>')
    s.append(f'<g transform="translate({fmt(p)} {fmt(p)})">')
    s.append(mark_g(cw,(WORD_W-MARK_WW)/2,0,MARK_HH))
    ytop=MARK_HH+G1
    s.append(word_g(cw,0,ytop))
    base=ytop+100+G2+ENT_CAP
    s.append(f'<path fill="{c[4]}" transform="translate(0 {fmt(base)})" d="{ENT_D}"/>')
    s.append('</g></svg>')
    return ''.join(s)

def wordmark(cw,pad=None,tight=False):
    p=0 if tight else (CLEAR if pad is None else pad); W=X/2+2*p; H=100+2*p
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{fmt(W)}" height="{fmt(H)}"><title>Metrix</title>'
            f'<g transform="translate({fmt(p)} {fmt(p)})">{word_g(cw,0,0)}</g></svg>')
def mark(cw,tight=False,h=282.843):
    p=0 if tight else 2*0.1414214*h; w=h*MARK_W/MARK_H
    W=w+2*p; H=h+2*p
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{fmt(W)}" height="{fmt(H)}"><title>Metrix mark</title>'
            f'{mark_g(cw,p,p,h)}</svg>')

# --- app icon / favicon -----------------------------------------------------
ICON={'navy':(NAVY,WHITE,BLUE),'blue':(BLUE,WHITE,NAVY),'white':(WHITE,NAVY,BLUE)}
def appicon(kind,fav=False,size=1024):
    bgc,c0,c1=ICON[kind]; r=size*(0.18 if fav else 0.225); mw=size*(0.86 if fav else 0.70)
    mh=mw*MARK_H/MARK_W; k=mh/MARK_H
    x=(size-mw)/2; y=(size-mh)/2
    stroke=f' stroke="#E5E9F2" stroke-width="2"' if kind=='white' else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}"><title>Metrix</title>'
            f'<rect width="{size}" height="{size}" rx="{fmt(r)}" fill="{bgc}"/>'
            f'<g transform="translate({fmt(x)} {fmt(y)}) scale({fmt(k)}) translate({-MARK_BOX[0]} {-MARK_BOX[1]})">'
            f'<path fill="{c0}" fill-rule="evenodd" d="{MARK_NAVY_D}"/><path fill="{c1}" fill-rule="evenodd" d="{MARK_BLUE_D}"/></g></svg>')

# --- horizontal two-line lockup: symbol left, METRIX over ENTERPRISES right
def horizontal2(cw,pad=None,bg=None,tight=False):
    p=0 if tight else (CLEAR if pad is None else pad)
    blk=100+G2+ENT_CAP
    W=MARK_WW+G1+WORD_W+2*p; H=MARK_HH+2*p
    c=CW[cw]; top=(MARK_HH-blk)/2; xw=MARK_WW+G1
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(W)} {fmt(H)}" width="{fmt(W)}" height="{fmt(H)}"><title>Metrix Enterprises</title>']
    if bg: s.append(f'<rect width="{fmt(W)}" height="{fmt(H)}" fill="{bg}"/>')
    s.append(f'<g transform="translate({fmt(p)} {fmt(p)})">{mark_g(cw,0,0,MARK_HH)}{word_g(cw,xw,top)}')
    s.append(f'<path fill="{c[4]}" transform="translate({fmt(xw)} {fmt(top+blk)})" d="{ENT_D}"/></g></svg>')
    return ''.join(s)
