"""Cut brand logos out of the DK Engineer's reference pages (references/dk-engineers/).
Boxes are (page, x0, y0, x1, y1) in the 1131x1600 page images. Output: catalog/assets/logos/<brand>.png (3x, trimmed)."""
import os
from PIL import Image, ImageChops, ImageOps
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
SRC=ROOT+'/references/dk-engineers/dk-engineers-old-catalogue-page-%d.jpg'; OUT=ROOT+'/catalog/assets/logos/'
BOX={
 'Norton':(1,38,226,278,338),'CUMI':(1,295,231,370,310),'Stanley':(1,396,226,576,315),'Mitutoyo':(1,610,226,786,318),
 'Addison':(1,26,676,248,798),'JK Files':(1,291,652,450,804),'Totem':(1,503,650,772,798),
 'Ador':(1,42,1060,175,1172),'Superon':(1,198,1082,402,1172),'ESAB':(1,416,1074,570,1172),'Mangalam':(1,655,965,885,1045),
 'Hitachi':(1,498,1553,668,1600),'Chicago Pneumatic':(1,674,1553,832,1600),
 'SKF':(2,2,443,188,547),'Rathi':(2,196,446,364,547),'Fenner':(2,376,453,654,537),
 'Usha Martin':(2,531,696,751,764),'Indef':(2,550,818,732,910),
 'Kranti':(2,688,1286,872,1414),'Racer':(2,916,1274,1086,1426),'L&T Valves':(2,720,1428,1104,1542),
 'Champion':(5,303,1070,554,1188),'Astral':(3,76,1226,257,1290),'APL Apollo':(3,383,1223,547,1292),'Finolex':(3,750,1223,994,1302),
 'Parker':(4,6,335,324,485),'Dunlop':(4,3,503,324,582),'RealOn':(4,10,588,322,734),
 'Festo':(4,463,1248,757,1350),'Janatics':(4,460,1380,759,1452),'SMC':(4,461,1460,762,1540),'Indfos':(4,878,1310,992,1442),'Baumer':(4,803,1453,1064,1542),
 'Polyhose':(5,30,1070,279,1188),'Diamond':(5,577,1070,828,1188),'Unbrako':(5,850,1070,1102,1188),'Bosch':(5,30,1215,279,1332),'Karam':(5,303,1215,554,1332),
}
def trim(im, thr=24):
    g=im.convert('RGB'); bg=Image.new('RGB',g.size,(255,255,255))
    diff=ImageChops.difference(g,bg).convert('L').point(lambda v:255 if v>thr else 0)
    bb=diff.getbbox(); return im.crop(bb) if bb else im
def main():
    os.makedirs(OUT,exist_ok=True); pages={}
    for name,(p,x0,y0,x1,y1) in BOX.items():
        pg=pages.setdefault(p,Image.open(SRC%p).convert('RGB'))
        c=pg.crop((x0,y0,x1,y1))
        # drop thin grey frame lines DK drew around some logos: trim inward 4px then trim whitespace
        c=c.crop((4,4,c.width-4,c.height-4)); c=trim(c)
        c=c.resize((c.width*3,c.height*3),Image.LANCZOS)
        c.save(OUT+name.lower().replace(' ','-').replace('&','and')+'.png')
        print(name,c.size)
main()
