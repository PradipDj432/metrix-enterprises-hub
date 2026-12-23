"""Print-shop-safe PDF from the approved v5.7 bleed PPTX. Same design, but:
 - text as curves (no fonts for the shop's software to substitute), all colour CMYK, no transparency, PDF 1.3 built to PDF/X-1a rules
 - each page = one flattened CMYK picture + vector text; also CMYK TIFFs as a fallback
 - small photos smoothly enlarged (Lanczos) so the RIP does not show pixels; stray border specks removed
 - dark-grey text printed as black ink only, so small letters stay sharp
usage: python3 make_print_safe.py print.pptx outdir"""
import sys, os, subprocess, re, glob
import numpy as np, pikepdf, cv2
from pikepdf import Name, Operator, Array, Dictionary
from PIL import Image, ImageCms
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tocmyk
Image.MAX_IMAGE_PIXELS = None
SRC, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); W = OUT + '/work'; os.makedirs(W, exist_ok=True)
DPI = 600; ICC = '/usr/share/color/icc/ghostscript/'
run = lambda *a: subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 1. lossless RGB PDF
F = 'pdf:impress_pdf_Export:{"ReduceImageResolution":{"type":"boolean","value":"false"},"UseLosslessCompression":{"type":"boolean","value":"true"}}'
run('soffice', '--headless', '--convert-to', F, '--outdir', W, SRC)
rgbpdf = W + '/' + os.path.basename(SRC).replace('.pptx', '.pdf')

# 2. colours: greys used for text -> K only; other vectors -> brand formula
_base = tocmyk.cmyk
GREY = {(0x30, 0x33, 0x3A): 0.90, (0x4B, 0x50, 0x5A): 0.82}
def cmyk(r, g, b):
    for c, k in GREY.items():
        if all(abs(v * 255 - t) < 1.5 for v, t in zip((r, g, b), c)): return (0, 0, 0, k)
    return _base(r, g, b)
tocmyk.cmyk = cmyk
tocmyk.main(rgbpdf, W + '/vec.pdf')

# 3. images -> CMYK
tf = ImageCms.buildTransform(ICC + 'srgb.icc', ICC + 'default_cmyk.icc', 'RGB', 'CMYK', renderingIntent=ImageCms.Intent.PERCEPTUAL if hasattr(ImageCms, 'Intent') else 0)
def brand(rgb):
    a = rgb.astype(np.float32) / 255; mx = a.max(2, keepdims=True); k = 1 - mx
    return np.round(np.concatenate([(mx - a) / np.maximum(mx, 1e-6), k], 2) * 255).astype(np.uint8)
def photo(rgb): 
    c = np.array(ImageCms.applyTransform(Image.fromarray(rgb), tf)); c[(rgb >= 252).all(2)] = 0; return c
def clean(rgb):
    """remove leftovers of the old tile border: small pale marks in the outer 9%, standing well clear of the product (never part of a logo or product)"""
    h, w = rgb.shape[:2]; ink = (rgb.min(2) < 246).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(ink, connectivity=8); c = 0
    for i in range(1, n):
        x, y, bw, bh, ar = st[i]
        if (x > 0.91 * w or x + bw < 0.03 * w) and bw < 0.06 * w and ar < 0.02 * w * h:
            far = int(0.07 * w); rest = ink.copy(); rest[lab == i] = 0; rest[:, int(0.93 * w):] = 0 if x > 0.91 * w else rest[:, int(0.93 * w):]
            if rest[:, max(0, x - far):x + bw + far].any() or np.median(rgb[lab == i].min(1)) < 130: continue
            m = cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0; rgb[m] = 255; c += 1
    return c
pdf = pikepdf.open(W + '/vec.pdf'); done = 0; spk = 0; LOG = []
MASKS = {o.SMask.objgen for o in pdf.objects if isinstance(o, pikepdf.Stream) and '/SMask' in o}
for obj in list(pdf.objects):
    if not isinstance(obj, pikepdf.Stream) or obj.get('/Subtype') != '/Image' or '/ColorSpace' not in obj: continue
    if obj.objgen in MASKS: continue
    im = pikepdf.PdfImage(obj).as_pil_image().convert('RGB'); a = np.array(im); h, w = a.shape[:2]
    flat = (w, h) in ((2400, 699), (512, 512), (2362, 189)) or len(np.unique((a.reshape(-1, 3)[::7] // 32), axis=0)) <= 2
    if not flat and w < 700:
        sm = obj.get('/SMask')
        if sm is not None:
            m = np.array(pikepdf.PdfImage(sm).as_pil_image().convert('L').resize((w, h))).astype(np.float32)[..., None] / 255
            opaque = (m > 0.99).all()
        else: opaque = True
        if opaque:
            a0 = a.copy(); k = clean(a); spk += k
            if k: LOG.append((a0, a.copy()))
        s = max(2, min(4, round(1600 / w)))
        up = cv2.resize(a, (w * s, h * s), interpolation=cv2.INTER_LANCZOS4)
        bl = cv2.GaussianBlur(up, (0, 0), s * 0.55); a = cv2.addWeighted(up, 1.35, bl, -0.35, 0)
        if sm is not None and not opaque:
            M = cv2.resize(np.array(pikepdf.PdfImage(sm).as_pil_image().convert('L')), (w * s, h * s), interpolation=cv2.INTER_CUBIC); sm.write(M.tobytes()); sm.Width, sm.Height = w * s, h * s; sm.BitsPerComponent = 8; sm.ColorSpace = Name.DeviceGray
        elif sm is not None: del obj['/SMask']
    c = np.ascontiguousarray(brand(a) if flat else photo(a)); obj.write(c.tobytes())
    obj.Width, obj.Height, obj.ColorSpace, obj.BitsPerComponent = c.shape[1], c.shape[0], Name.DeviceCMYK, 8
    for k in ('/Decode', '/DecodeParms', '/Intent'): 
        if k in obj: del obj[k]
    done += 1
pdf.save(W + '/cmyk.pdf', compress_streams=True); print('images', done, 'specks', spk)
if LOG:   # before | after sheet of every picture that was cleaned, for checking by eye
    sh = Image.new('RGB', (6 * 330, ((len(LOG) + 5) // 6) * 90), (255, 0, 255))
    for i, (p, q) in enumerate(LOG):
        for j, z in enumerate((p, q)): t_ = Image.fromarray(z); t_.thumbnail((160, 85)); sh.paste(t_, ((i % 6) * 330 + j * 163, (i // 6) * 90))
    sh.save(W + '/cleaned.png')

# 4. background (no text) -> 600 dpi CMYK raster; text -> outlines
gs = ['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER']
from concurrent.futures import ThreadPoolExecutor
def bg(i): run(*gs, '-sDEVICE=tiff32nc', '-sCompression=lzw', f'-r{DPI}', f'-dFirstPage={i}', f'-dLastPage={i}', '-dFILTERTEXT', '-dGraphicsAlphaBits=4', f'-sOutputFile={W}/bg-{i}.tif', W + '/cmyk.pdf')
with ThreadPoolExecutor(3) as ex: list(ex.map(bg, range(1, 9)))
# text layer: drop pictures and transparency from a copy first, else PDF 1.3 output turns the text into pixels
v = pikepdf.open(W + '/vec.pdf'); PAINT = {'f', 'F', 'f*', 'S', 's', 'B', 'B*', 'b', 'b*'}   # shapes are already in the background
for pg in v.pages:
    pg.contents_coalesce(); ops = list(pikepdf.parse_content_stream(pg))
    pg.Contents = pikepdf.Stream(v, pikepdf.unparse_content_stream(
        [([], Operator('n')) if str(op) in PAINT else (o, op) for o, op in ops if str(op) not in ('Do', 'gs', 'sh')]))
    for k in ('/Group', '/Annots'):
        if k in pg: del pg[k]
    for k in ('/XObject', '/ExtGState'):
        if k in pg.Resources: del pg.Resources[k]
v.save(W + '/textsrc.pdf')
run(*gs, '-sDEVICE=pdfwrite', '-dNoOutputFonts', '-dCompatibilityLevel=1.3', '-sColorConversionStrategy=LeaveColorUnchanged', '-o', W + '/text.pdf', W + '/textsrc.pdf')

# 5. assemble
t = pikepdf.open(W + '/text.pdf'); mm = 72 / 25.4; PWp, PHp = 216 * mm, 303 * mm; n = len(t.pages)
for i, pg in enumerate(t.pages, 1):
    im = Image.open(f'{W}/bg-{i}.tif'); assert im.mode == 'CMYK'
    st = pikepdf.Stream(t, im.tobytes()); st.Type, st.Subtype = Name.XObject, Name.Image
    st.Width, st.Height, st.ColorSpace, st.BitsPerComponent = im.size[0], im.size[1], Name.DeviceCMYK, 8
    pg.contents_coalesce(); body = pg.Contents.read_bytes()
    if '/XObject' not in pg.Resources: pg.Resources.XObject = Dictionary()
    pg.Resources.XObject.BG = t.make_indirect(st)
    mb = [float(v) for v in pg.MediaBox]
    pg.Contents = pikepdf.Stream(t, f'q {mb[2]:.4f} 0 0 {mb[3]:.4f} 0 0 cm /BG Do Q\n'.encode() + b'q\n' + body + b'\nQ')
    pg.BleedBox = Array(mb); pg.TrimBox = Array([round(v, 3) for v in (mb[2] / 2 - 105 * mm, mb[3] / 2 - 148.5 * mm, mb[2] / 2 + 105 * mm, mb[3] / 2 + 148.5 * mm)])
    for x in pg.Resources.get('/ExtGState', {}).values():
        assert float(x.get('/ca', 1)) == 1 and float(x.get('/CA', 1)) == 1 and str(x.get('/SMask', '/None')) == '/None', 'transparency left'
    assert list(pg.Resources.XObject.keys()) == ['/BG'], list(pg.Resources.XObject.keys())
    for k in ('/Group', '/CropBox', '/Annots'):
        if k in pg: del pg[k]
t.docinfo['/Title'] = 'Metrix Enterprises Product Catalogue'; t.docinfo['/GTS_PDFXVersion'] = 'PDF/X-1:2001'; t.docinfo['/GTS_PDFXConformance'] = 'PDF/X-1a:2001'; t.docinfo['/Trapped'] = Name('/False')
t.Root.OutputIntents = Array([t.make_indirect(Dictionary(Type=Name.OutputIntent, S=Name.GTS_PDFX, OutputConditionIdentifier=pikepdf.String('CGATS TR 001'), RegistryName=pikepdf.String('http://www.color.org'), Info=pikepdf.String('CMYK offset, coated paper')))])
if '/Metadata' in t.Root: del t.Root['/Metadata']
t.save(OUT + '/print.pdf', object_stream_mode=pikepdf.ObjectStreamMode.disable, compress_streams=True, force_version='1.3')

# 6. fallback: one flattened CMYK TIFF per page, 400 dpi, with bleed
def tif(i): run(*gs, '-sDEVICE=tiff32nc', '-sCompression=lzw', '-r400', f'-dFirstPage={i}', f'-dLastPage={i}', '-dGraphicsAlphaBits=4', f'-sOutputFile={OUT}/page-{i:02d}.tif', OUT + '/print.pdf')
with ThreadPoolExecutor(3) as ex: list(ex.map(tif, range(1, n + 1)))
