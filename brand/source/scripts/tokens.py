NAVY,BLUE,GREY,WHITE='#0A2D6B','#007BFF','#6B7280','#FFFFFF'
LSTEEL,MIST='#C9D3E6','#EAF2FF'
TINTS={ 'navy':{900:'#041430',700:'#07204B',500:'#0A2D6B',300:'#6C81A6',200:'#9DABC4',100:'#CED5E1',50:'#EBEEF3'},
        'blue':{900:'#003773',700:'#0056B2',500:'#007BFF',300:'#66B0FF',200:'#99CAFF',100:'#CCE5FF',50:'#EBF4FF'},
        'grey':{900:'#30333A',700:'#4B505A',500:'#6B7280',300:'#A6AAB3',200:'#C4C7CC',100:'#E1E3E6',50:'#F3F4F5'}}
STATE={'success':'#0A7A3D','warning':'#B26A00','error':'#C0221B'}
def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def contrast(a,b):
    la,lb=sorted([lum(a),lum(b)],reverse=True); return (la+0.05)/(lb+0.05)
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def cmyk(h):
    r,g,b=[v/255 for v in rgb(h)]; k=1-max(r,g,b)
    if k==1: return (0,0,0,100)
    c=(1-r-k)/(1-k); m=(1-g-k)/(1-k); y=(1-b-k)/(1-k); return tuple(round(v*100) for v in (c,m,y,k))
