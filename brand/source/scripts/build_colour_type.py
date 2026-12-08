import sys,json,struct; sys.path.insert(0,'/tmp/src')
from tokens import *
K='/tmp/kit'
os=__import__('os')
os.makedirs(f'{K}/03-colour',exist_ok=True)
CORE=[('Navy Blue',NAVY,'Primary. Wordmark, headings, large surfaces.','100 80 20 40'),
      ('Bright Blue',BLUE,'Accent. E bars, links, buttons, highlights.','85 52 0 0'),
      ('Steel Grey',GREY,'Supporting. ENTERPRISES, captions, meta text.','35 25 15 55'),
      ('White','#FFFFFF','Canvas. Primary background.','0 0 0 0')]
SUP=[('Light Steel',LSTEEL,'Text and rules on Navy.'),('Mist',MIST,'Soft panels and section backgrounds.')]
tok={'core':{n:h for n,h,_,_ in CORE},'support':{n:h for n,h,_ in SUP},'tints':TINTS,'state':STATE}
json.dump(tok,open(f'{K}/03-colour/metrix-colours.json','w'),indent=2)
css=[':root{']
for n,h,_,_ in CORE: css.append(f'  --mx-{n.lower().replace(" ","-")}: {h};')
for n,h,_ in SUP: css.append(f'  --mx-{n.lower().replace(" ","-")}: {h};')
for fam,d in TINTS.items():
    for k,v in d.items(): css.append(f'  --mx-{fam}-{k}: {v};')
for k,v in STATE.items(): css.append(f'  --mx-{k}: {v};')
css+=['  --mx-font: "Montserrat", "Helvetica Neue", Arial, sans-serif;',
      '  --mx-space-1: 4px; --mx-space-2: 8px; --mx-space-3: 16px; --mx-space-4: 24px; --mx-space-5: 32px;',
      '  --mx-space-6: 48px; --mx-space-7: 64px; --mx-space-8: 96px; --mx-space-9: 128px;',
      '  --mx-radius: 8px;','}']
open(f'{K}/03-colour/metrix-tokens.css','w').write('\n'.join(css)+'\n')
# GIMP/Inkscape palette
gpl=['GIMP Palette','Name: Metrix Enterprises','#']
for n,h,*_ in CORE+SUP: r,g,b=rgb(h); gpl.append(f'{r:3d} {g:3d} {b:3d}\t{n}')
open(f'{K}/03-colour/metrix-palette.gpl','w').write('\n'.join(gpl)+'\n')
# Adobe .ase
def ase(entries):
    blocks=b''
    for name,h in entries:
        nm=(name+'\0').encode('utf-16-be'); r,g,b=[v/255 for v in rgb(h)]
        body=struct.pack('>H',len(name)+1)+nm+b'RGB '+struct.pack('>fff',r,g,b)+struct.pack('>H',2)
        blocks+=struct.pack('>HI',1,len(body))+body
    return b'ASEF'+struct.pack('>HHI',1,0,len(entries))+blocks
open(f'{K}/03-colour/metrix-palette.ase','wb').write(ase([(n,h) for n,h,*_ in CORE+SUP]))
json.dump({'CORE':CORE,'SUP':SUP},open('/tmp/colour_meta.json','w'))
print(open(f'{K}/03-colour/metrix-tokens.css').read()[:400])
