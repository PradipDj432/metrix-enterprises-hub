import subprocess, os, tempfile
def chrome(url,out,w,h,scale=1,transparent=True):
    os.makedirs(os.path.dirname(out),exist_ok=True)
    args=['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=%s'%scale,
          f'--window-size={int(w)},{int(h)}',f'--screenshot={out}','--virtual-time-budget=3000']
    if transparent: args.append('--default-background-color=00000000')
    subprocess.run(args+[url],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True)
def svg_png(svg_path,out,w,h,scale=1,transparent=True):
    chrome('file://'+svg_path,out,w,h,scale,transparent)
def page(url,out,w=1600,maxh=6000,scale=1,pad=64):
    """render then trim trailing rows that match the bottom-right background colour"""
    from PIL import Image
    import numpy as np
    chrome(url,out,w,maxh,scale,False)
    im=Image.open(out).convert('RGB'); a=np.asarray(im).astype(int)
    bg=a[-1,-1]; diff=(np.abs(a-bg).sum(2)>6).any(1)
    last=np.where(diff)[0].max() if diff.any() else a.shape[0]-1
    im.crop((0,0,im.size[0],min(a.shape[0],last+1+pad*scale))).save(out)
