import sys; sys.path.insert(0,'/tmp/src')
from core import *; from render import *
import shutil, re
from PIL import Image
R='/tmp/kit/01-logos'; shutil.rmtree('/tmp/kit/01-logos',ignore_errors=True); shutil.rmtree('/tmp/kit/02-app-icons',ignore_errors=True)
def w(path,txt): os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(txt)
def png(svg,base,vw,vh,widths=(2000,4000),bg=True):
    for tw in widths:
        k=tw/vw; out=f'{base}-{tw}w.png'
        svg_png(svg,out,vw,vh,scale=k,transparent=True)
specs=[('horizontal',horizontal),('stacked',stacked),('wordmark',wordmark),('mark',lambda cw: mark(cw))]
vb=lambda s: [float(v) for v in re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s).groups()]
for name,fn in specs:
    for cw in CW:
        s=fn(cw); p=f'{R}/{name}/svg/metrix-{name}-{cw}.svg'; w(p,s)
        vw,vh=vb(s)
        # render at 2000w and 4000w
        for tw in (2000,4000):
            os.makedirs(f'{R}/{name}/png',exist_ok=True)
            out=f'{R}/{name}/png/metrix-{name}-{cw}-{tw}w.png'
            svg_png(p,out,max(vw,500),vh,scale=tw/vw if vw>=500 else 1,transparent=True)
# fix any renders where window was widened (mark svgs <500 wide) by re-rendering via a padded wrapper
for cw in CW:
    p=f'{R}/mark/svg/metrix-mark-{cw}.svg'; s=open(p).read(); vw,vh=vb(s)
    for tw in (2000,4000):
        out=f'{R}/mark/png/metrix-mark-{cw}-{tw}w.png'
        big=s.replace(f'width="{fmt(vw)}" height="{fmt(vh)}"',f'width="{tw}" height="{round(tw*vh/vw)}"')
        t=f'/tmp/_m.svg'; open(t,'w').write(big); svg_png(t,out,tw,round(tw*vh/vw),1,True)
# app icons & favicons
for fav in (False,True):
    for kind in ICON:
        nm=('favicon' if fav else 'appicon')
        p=f'/tmp/kit/02-app-icons/svg/metrix-{nm}-{kind}.svg'; w(p,appicon(kind,fav))
        svg_png(p,f'/tmp/_i.png',1024,1024,1,True)
        sizes=(64,32,16) if fav else (1024,512,180,64,32,16)
        os.makedirs(f'/tmp/kit/02-app-icons/png',exist_ok=True)
        for sz in sizes:
            out=f'/tmp/kit/02-app-icons/png/metrix-{nm}-{kind}-{sz}.png'
            im=Image.open('/tmp/_i.png').convert('RGBA'); im=im.resize((sz,sz),Image.LANCZOS); im.save(out)
# favicon.ico
ims=[Image.open(f'/tmp/kit/02-app-icons/png/metrix-favicon-navy-{s}.png') for s in (64,32,16)]
ims[0].save('/tmp/kit/02-app-icons/favicon.ico',sizes=[(64,64),(32,32),(16,16)])
print('ok')
