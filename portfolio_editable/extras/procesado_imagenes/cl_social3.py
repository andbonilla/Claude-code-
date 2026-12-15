import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
SRC, FONT, OUT = sys.argv[1:4]
art = Image.open(SRC).convert('RGB')          # Firefly-expanded original art, 4:5
LEGAL = 'EL EXCESO DE ALCOHOL ES PERJUDICIAL PARA LA SALUD'

def legal(img, size, bottom):
    d = ImageDraw.Draw(img); f = ImageFont.truetype(FONT, size)
    w = d.textlength(LEGAL, font=f); x = (img.size[0]-w)/2; y = img.size[1]-bottom
    d.text((x+2, y+2), LEGAL, font=f, fill=(8, 30, 80)); d.text((x, y), LEGAL, font=f, fill=(255, 255, 255))
    return img

def blurfill(W, H, fg_box, feather):
    """art kept sharp inside fg_box; outside, the same art enlarged + blurred (depth of field)"""
    s = max(W/art.size[0], H/art.size[1])*1.08
    bg = art.resize((int(art.size[0]*s), int(art.size[1]*s)), Image.LANCZOS)
    bg = bg.crop(((bg.size[0]-W)//2, (bg.size[1]-H)//2, (bg.size[0]-W)//2+W, (bg.size[1]-H)//2+H)).filter(ImageFilter.GaussianBlur(34))
    x, y, w, h = fg_box; fg = art.resize((w, h), Image.LANCZOS)
    m = np.ones((h, w), np.float32)
    ramp = lambda n: np.clip(np.arange(n)/feather, 0, 1)**1.6
    if y > 0:  m *= ramp(h)[:, None]; m *= ramp(h)[::-1][:, None]
    if x > 0:  m *= ramp(w)[None, :]; m *= ramp(w)[::-1][None, :]
    canvas = bg.copy(); canvas.paste(fg, (x, y), Image.fromarray((m*255).astype(np.uint8)))
    return canvas

# feed 4:5
f45 = art.resize((1080, 1350), Image.LANCZOS); legal(f45, 15, 34).save(f'{OUT}/CubaLibre_feed_4x5.jpg', quality=95)
# story 9:16 (art full width, soft depth-of-field extension top and bottom; logo clear of the story UI)
w = round(art.size[1]*9/16); x0 = (art.size[0]-w)//2
crop = art.crop((x0, 0, x0+w, art.size[1]))
art_full = art; art = crop                      # blurfill works on the 9:16 crop
fh = 1710; fw = round(fh*9/16)                   # art a bit smaller and lower: logo clears the story UI
st = blurfill(1080, 1920, ((1080-fw)//2, 170, fw, fh), 80); art = art_full
legal(st, 15, 30).save(f'{OUT}/CubaLibre_story_9x16.jpg', quality=95)
# feed 1:1 (art full height, soft extension left and right)
sq = blurfill(1080, 1080, (108, 0, 864, 1080), 110); legal(sq, 14, 30).save(f'{OUT}/CubaLibre_feed_1x1.jpg', quality=95)
print('ok')
