from PIL import Image, ImageFilter, ImageChops, ImageDraw
LOGO = r'D:/SURE/SURE_Logo/PNG/Original/SURE_Horizontal(Original).png'
src = Image.open(LOGO).convert('RGBA')
em = src.crop((0, 0, 1420, src.height)); em = em.crop(em.getbbox())
A = em.split()[3].point(lambda v: 255 if v > 128 else 0)
def outline(scale, width):
    m = A.resize((round(A.width*scale), round(A.height*scale)), Image.Resampling.LANCZOS)
    m = m.filter(ImageFilter.GaussianBlur(max(1, width))).point(lambda v: 255 if v > 128 else 0)
    k = width | 1
    o = ImageChops.subtract(m.filter(ImageFilter.MaxFilter(k)), m.filter(ImageFilter.MinFilter(k)))
    return o.filter(ImageFilter.GaussianBlur(width*0.35)).point(lambda v: min(255, int(v*1.6)))
def render(W, H, K, sc, ox, oy, paper=(246,242,238), line=(206,197,189), rot=0):
    S = 2; f = K*S
    ol = outline(sc*f/ A.height * H, round(1.1*f))   # sc = emblem height in card heights
    if rot: ol = ol.rotate(rot, expand=True, resample=Image.Resampling.BICUBIC)
    canvas = Image.new('L', (W*f, H*f), 0)
    canvas.paste(ol, (round(ox*W*f - ol.width/2), round(oy*H*f - ol.height/2)), ol)
    im = Image.new('RGB', (W*f, H*f), paper); im.paste(Image.new('RGB', im.size, line), (0,0), canvas)
    return im.resize((W*K, H*K), Image.Resampling.LANCZOS)
if __name__ == '__main__':
    out = Image.new('RGB', (680*2+20, 560), 'white')
    for i,(sc,ox,oy,rot) in enumerate([(2.4,0.55,0.52,0),(2.5,0.60,0.50,8)]):
        out.paste(render(340, 280, 2, sc, ox, oy, rot=rot), (i*700, 0))
    out.save(r'C:/Users/Pedro/AppData/Local/Temp/claude/38903c38d3241e3c/626ec0ee-9064-45ff-b519-8153fa2e5a05/scratchpad/opts.png')
