import sys; sys.path.insert(0,'/tmp/src')
from render import page
from icons_def import ICONS
P='../../05-graphic-elements'
def card(src,label,span=1,h=300):
    return f'<div class="card" style="grid-column:span {span};overflow:hidden"><img src="{src}" style="width:100%;height:{h}px;object-fit:cover;display:block"><div class="ov" style="padding:16px 24px">{label}</div></div>'
ic=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:16px;padding:32px 0"><svg viewBox="0 0 24 24" width="48" height="48" fill="none" stroke="#0A2D6B" stroke-width="2" stroke-linecap="square" stroke-linejoin="miter">{v}</svg><div style="font:500 13px Montserrat;color:#6B7280">{k.replace("-"," ").capitalize()}</div></div>' for k,v in ICONS.items())
icn=''.join(f'<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="square">{ICONS[k]}</svg>' for k in ['interconnection','precision','growth','reliability','logistics','global'])
icb=''.join(f'<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="#007BFF" stroke-width="2" stroke-linecap="square">{ICONS[k]}</svg>' for k in ['interconnection','precision','growth','reliability','logistics','global'])
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"></head><body><div class="board">
<h1>Graphic elements</h1><p class="lead">Every element is cut from the logo: the 45° link grid, the E-bar rhythm (bar 3 : gap 2) and the mark itself. No decoration that is not part of the identity.</p>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:24px">
{card(P+'/patterns/png/metrix-pattern-lattice-light.png','Link lattice · light')}
{card(P+'/patterns/png/metrix-pattern-lattice-navy.png','Link lattice · navy')}
{card(P+'/patterns/png/metrix-pattern-bars.png','E-bar rhythm')}
{card(P+'/patterns/png/metrix-pattern-mark-field.png','Mark field · tonal')}
</div>
<h1 style="margin-top:96px">Illustration</h1><p class="lead">Flat, geometric, three colours at most. Built on the 45° grid with square corners, the same as the mark.</p>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:24px">
{card(P+'/illustrations/png/metrix-illustration-supergraphic.png','Supergraphic · cropped mark',1,320)}
{card(P+'/illustrations/png/metrix-illustration-growth.png','Growth',1,320)}
{card(P+'/illustrations/png/metrix-illustration-flow.png','Flow · connected nodes',1,320)}
</div>
<h1 style="margin-top:96px">Icons</h1><p class="lead">24 px grid · 2 px stroke · square caps · mitred joins · straight segments at 0°, 45° and 90°; curves only where the object needs them. Navy by default; white on Navy; Bright Blue for active states.</p>
<div class="card" style="display:grid;grid-template-columns:repeat(6,1fr);padding:16px 32px">{ic}</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:24px">
<div class="card" style="background:#0A2D6B;display:flex;justify-content:space-around;padding:40px">{icn}</div>
<div class="card" style="display:flex;justify-content:space-around;padding:40px">{icb}</div></div>
</div></body></html>'''
open('/tmp/kit/source/html/board-graphic-elements.html','w').write(html)
page('file:///tmp/kit/source/html/board-graphic-elements.html','/mnt/project-files/metrix-brand-kit-review/stage5-graphic-elements.png')
