# Al Gazal approved style (30 Nov 2026): Tajawal font, navy/gold. Template for post 1080x1350, story 1080x1920.
# Edit S (source photos dir) / O (output dir) and texts, then run.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import os
S = '/home/claude/gz/src/'
O = '/home/claude/gz/out/'
os.makedirs(O, exist_ok=True)
NAVY = (11, 31, 58); GOLD = (201, 162, 74); CREAM = (250, 244, 230); WHITE = (255, 255, 255)
FB = '/home/claude/gazal-social/tools/fonts/Tajawal-ExtraBold.ttf'
FR = '/home/claude/gazal-social/tools/fonts/Tajawal-Medium.ttf'

def f(sz, bold=True): return ImageFont.truetype(FB if bold else FR, sz)

def ar(d, xy, text, font, fill, anchor='ra'):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, direction='rtl', language='ar')

def lt(d, xy, text, font, fill, anchor='la'):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, direction='ltr')

def cover(im, w, h, cy=0.5):
    return ImageOps.fit(im, (w, h), Image.LANCZOS, centering=(0.5, cy))

def grad(w, h, top_alpha=0, bot_alpha=230, start=0.0):
    g = Image.new('L', (1, h))
    for y in range(h):
        t = max(0, (y / h - start) / (1 - start)) if y / h > start else 0
        g.putpixel((0, y), int(top_alpha + (bot_alpha - top_alpha) * t))
    g = g.resize((w, h))
    layer = Image.new('RGBA', (w, h), NAVY + (0,)); layer.putalpha(g); return layer

def topgrad(w, h, a=200):
    g = Image.new('L', (1, h))
    for y in range(h): g.putpixel((0, y), int(a * (1 - y / h) ** 1.6))
    layer = Image.new('RGBA', (w, h), NAVY + (0,)); layer.putalpha(g.resize((w, h))); return layer

def brand_mark(d, x_right, y, scale=1.0):
    # gold drop-like dot + wordmark
    ar(d, (x_right, y), 'الغزال', f(int(54 * scale)), GOLD)
    ar(d, (x_right, y + int(68 * scale)), 'مؤسسة الغزال التجارية', f(int(24 * scale), False), CREAM)

def footer(im, h=150):
    W, H = im.size
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - h, W, H], fill=NAVY)
    d.rectangle([0, H - h, W, H - h + 6], fill=GOLD)
    y = H - h + 34
    ar(d, (W - 50, y), 'للتعاون التجاري والطلبات الكبيرة', f(26), GOLD)
    lt(d, (50, y), '+971 50 888 6421', f(30), WHITE)
    ar(d, (W - 50, y + 52), 'واتساب وهاتف', f(24, False), CREAM)
    lt(d, (50, y + 52), '+971 6 743 6024', f(26, False), CREAM)
    d.text((W // 2, H - 22), '@algazaltradingestllc  |  alghazaltrading@gmail.com', font=f(20, False), fill=(190, 200, 215), anchor='ms')
    return im

def badge(d, xy_right_top, text, sz=30):
    x, y = xy_right_top
    fn = f(sz)
    tw = d.textlength(text, font=fn, direction='rtl', language='ar')
    d.rounded_rectangle([x - tw - 44, y, x, y + sz + 26], radius=(sz + 26) // 2, fill=GOLD)
    ar(d, (x - 22, y + 11), text, fn, NAVY)

# ---------- POST 1080x1350 : premium medjool ----------
def post():
    W, H = 1080, 1350
    im = cover(Image.open(S + 'open_dates_c.jpg').crop((200,640,1330,2016)), W, H, 0.4).convert('RGBA')
    im.alpha_composite(topgrad(W, 560, 215))
    im.alpha_composite(grad(W, H, 0, 248, 0.40))
    d = ImageDraw.Draw(im)
    brand_mark(d, W - 50, 40)
    ar(d, (W - 50, 790), 'تمر مجدول فاخر', f(84), WHITE)
    ar(d, (W - 50, 900), 'حبات كبيرة وطرية | عبوات 5 كيلو', f(38, False), CREAM)
    badge(d, (W - 50, 975), 'جودة وسعر الجملة', 34)
    ar(d, (W - 50, 1060), 'توريد للفنادق والمطاعم والمخابز والشركات', f(30, False), CREAM)
    im = im.convert('RGB'); footer(im, 175)
    im.save(O + 'gazal-medjool-post.jpg', quality=93)

# ---------- STORY 1080x1920 : from our warehouse to your business ----------
def story():
    W, H = 1080, 1920
    im = Image.new('RGB', (W, H), NAVY)
    top = cover(Image.open(S + 'pallet1.jpg'), W, 860, 0.55)
    bot = cover(Image.open(S + 'van_c.jpg'), W, 760, 0.62)
    im.paste(top, (0, 250)); im.paste(bot, (0, 1110))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 1104, W, 1112], fill=GOLD)
    brand_mark(d, W - 50, 40)
    ar(d, (W - 50, 1150), 'من مستودعنا إلى مشروعك', f(64), WHITE, 'ra')
    # dark strip under headline for legibility
    im2 = im.convert('RGBA'); strip = Image.new('RGBA', (W, 200), NAVY + (190,))
    im2.alpha_composite(strip, (0, 1130)); d = ImageDraw.Draw(im2)
    ar(d, (W - 50, 1150), 'من مستودعنا إلى مشروعك', f(64), WHITE)
    ar(d, (W - 50, 1250), 'تجهيز وتغليف الطلبيات وتوصيلها داخل الإمارات', f(32, False), CREAM)
    im = im2.convert('RGB')
    d = ImageDraw.Draw(im)
    badge(d, (W - 50, 1340), 'التزام بالمواعيد | جودة | كميات الجملة', 30)
    footer(im, 190)
    im.save(O + 'gazal-delivery-story.jpg', quality=93)

if __name__ == '__main__':
    post(); story()
