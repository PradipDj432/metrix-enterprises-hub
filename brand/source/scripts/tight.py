import sys; sys.path.insert(0,'/tmp/src')
from core import *
D='/tmp/kit/source/assets'; os.makedirs(D,exist_ok=True)
for cw in CW:
    open(f'{D}/h-{cw}.svg','w').write(horizontal(cw,tight=True))
    open(f'{D}/s-{cw}.svg','w').write(stacked(cw,tight=True))
    open(f'{D}/w-{cw}.svg','w').write(wordmark(cw,tight=True))
    open(f'{D}/m-{cw}.svg','w').write(mark(cw,tight=True))
print(H_W/MARK_HH)
