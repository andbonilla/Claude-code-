import sys
from PIL import Image
HI, OUT = sys.argv[1:3]
P = {n: Image.open(f'{HI}/p-{n}.png').convert('RGB') for n in range(1, 6)}
def save(im, name, q=92): im.save(f'{OUT}/{name}.jpg', quality=q); print(name, im.size)
save(P[1].resize((1920, 1080), Image.LANCZOS), 'cover')
x0, y0, x1, y1 = 228, 145, 3613, 2015; w = round((y1-y0)*16/9); cx = (x0+x1)//2
save(P[4].crop((cx-w//2, y0, cx+w//2, y1)).resize((1920, 1080), Image.LANCZOS), 'kv')
def story(cx, name):
    y0, y1 = 142, 2010; w = round((y1-y0)*9/16)
    save(P[5].crop((cx-w//2, y0, cx+w//2, y1)).resize((1080, 1920), Image.LANCZOS), name)
story((114+1187)//2, 'story1'); story(1950, 'story2'); story((2644+3711)//2, 'story3')
save(P[3].crop((340, 500, 3060, 1740)).resize((1360, 620), Image.LANCZOS), 'type')
# avatar: the wordmark on the yellow cover
save(P[1].crop((1180, 260, 2660, 1740)).resize((240, 240), Image.LANCZOS), 'avatar')
# --- fixes: avatar = wordmark on the brand yellow; type specimens without the Spanish labels
logo = P[1].crop((980, 700, 3000, 1210)); lw = 200; logo = logo.resize((lw, round(logo.size[1]*lw/logo.size[0])), Image.LANCZOS)
av = Image.new('RGB', (240, 240), (254, 191, 61)); av.paste(logo, ((240-lw)//2, (240-logo.size[1])//2)); save(av, 'avatar')
save(P[3].crop((300, 790, 1900, 1480)), 'type_cinzel'); save(P[3].crop((1990, 790, 3050, 1480)), 'type_gotham')
