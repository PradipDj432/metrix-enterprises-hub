"""Metrix catalogue grid. All units mm. A4 portrait."""
W,H=210.0,297.0
M_TOP,M_BOT,M_IN,M_OUT=15.0,15.0,15.0,15.0
COLS,GUT=12,5.0
CW=(W-M_IN-M_OUT-(COLS-1)*GUT)/COLS          # 10.4167
BASE=4.0                                       # baseline grid
BLEED=3.0
def col_x(k,left=M_IN): return left+k*(CW+GUT)
def span(n): return n*CW+(n-1)*GUT
# logo master files: viewBox incl. 2X clear space
H_VB=(1929.343,512.431); H_PAD=92.571           # horizontal single-line
def logo_h(ink_w):
    """return (img width, pad offset, ink height) for horizontal logo with given ink width"""
    iw=H_VB[0]-2*H_PAD; ih=H_VB[1]-2*H_PAD; k=ink_w/iw
    return H_VB[0]*k, H_PAD*k, ih*k
if __name__=='__main__':
    print('col',CW,'6col',span(6),'logo',logo_h(span(6)))
