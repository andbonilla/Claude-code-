import sys, shutil
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
UP, SC, S3, CL, CL2, OUT = sys.argv[1:7]
def save(im, name, q=90): im.convert('RGB').save(f'{OUT}/{name}.jpg', quality=q); print(name, im.size)
def h(im, H): return im.resize((round(im.size[0]*H/im.size[1]), H), Image.LANCZOS)
cool = Image.open(f'{UP}/rgb/coolercan-1.png').convert('RGB'); save(h(cool, 1700), 'cooler')
for n in ('lateral_nevera', 'lateral_refri'): save(h(Image.open(f'{UP}/rgb/{n}-1.png').convert('RGB'), 1700), n)
for n in ('banner', 'fridge', 'billboard', 'poster2'): shutil.copy(f'{CL}/{n}.jpg', f'{OUT}/{n}.jpg')
shutil.copy(f'{CL2}/wet.jpg', f'{OUT}/can.jpg')
for n in ('story_9x16', 'feed_4x5', 'feed_1x1'): shutil.copy(f'{S3}/CubaLibre_{n}.jpg', f'{OUT}/{n}.jpg')
# avatar: the logo area of the original cooler art
s = cool.size[0]/2628; save(cool.crop((int(780*s), int(180*s), int(1880*s), int(1280*s))).resize((240, 240), Image.LANCZOS), 'avatar')
# profile grid tiles (3:4) — crops of the original pieces
def tile(im, box, name):
    t = im.crop(box); w, hh = t.size; tw = min(w, int(hh*3/4)); th = int(tw*4/3)
    t = t.crop(((w-tw)//2, (hh-th)//2, (w-tw)//2+tw, (hh-th)//2+th)).resize((300, 400), Image.LANCZOS); save(t, name, 86)
f45 = Image.open(f'{S3}/CubaLibre_feed_4x5.jpg'); st = Image.open(f'{S3}/CubaLibre_story_9x16.jpg'); sq = Image.open(f'{S3}/CubaLibre_feed_1x1.jpg')
lat = Image.open(f'{UP}/rgb/lateral_nevera-1.png').convert('RGB'); latr = Image.open(f'{UP}/rgb/lateral_refri-1.png').convert('RGB')
ban = Image.open(f'{CL}/banner.jpg'); can = Image.open(f'{CL2}/wet.jpg'); dry = Image.open(f'{CL2}/dry.jpg')
tile(f45, (0, 0, 1080, 1350), 't1'); tile(lat, (0, 2600, 2983, 6600), 't2'); tile(can, (0, 0, 960, 1080), 't3')
tile(ban, (380, 0, 700, 422), 't4'); tile(st, (0, 200, 1080, 1700), 't5'); tile(latr, (0, 6200, 2983, 10200), 't6')
tile(sq, (0, 0, 1080, 1080), 't7'); tile(ban, (1080, 0, 1400, 422), 't8'); tile(cool, (1300, 2200, 2628, 3900), 't9')
