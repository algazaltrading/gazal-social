"""Bank style 'cream editorial': cream background, photo card with gold border, navy headline."""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G = '/home/claude/gazal-social/'
F = G + 'tools/fonts/'
NAVY = (10, 26, 48); GOLD = (201, 162, 74); CREAM = (246, 239, 224)
def font(w, s): return ImageFont.truetype(F + f'Tajawal-{w}.ttf', s, layout_engine=ImageFont.Layout.RAQM)
def ct(d, y, t, f, fill, W):
    dr = 'ltr' if t[:1].isascii() else 'rtl'
    w = d.textlength(t, font=f, direction=dr); d.text(((W - w) / 2, y), t, font=f, fill=fill, direction=dr)
def fit(im, w, h):
    r = max(w / im.width, h / im.height); im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - w) // 2; y = (im.height - h) // 2; return im.crop((x, y, x + w, y + h))
def make(src, out, W, H, kicker, title, sub, ph):
    im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
    d.rectangle([28, 28, W - 29, H - 29], outline=GOLD, width=2)
    ct(d, 70, 'الغزال', font('ExtraBold', 50), GOLD, W)
    ct(d, 132, 'مؤسسة الغزال التجارية • منذ 1988', font('Medium', 24), NAVY, W)
    pw = W - 160; p = fit(Image.open(src).convert('RGB'), pw, ph)
    mask = Image.new('L', p.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, pw, ph], 28, fill=255)
    sh = Image.new('RGBA', (pw + 40, ph + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 26, pw + 20, ph + 26], 28, fill=(10, 26, 48, 70))
    im.paste(sh.filter(ImageFilter.GaussianBlur(12)), (60, 190), sh.filter(ImageFilter.GaussianBlur(12)))
    im.paste(p, (80, 200), mask); d.rounded_rectangle([80, 200, 80 + pw, 200 + ph], 28, outline=GOLD, width=3)
    y = 200 + ph + 50
    kf = font('Bold', 28); kw = d.textlength(kicker, font=kf, direction='rtl')
    d.rounded_rectangle([(W - kw) / 2 - 30, y, (W + kw) / 2 + 30, y + 52], 26, fill=NAVY)
    ct(d, y + 8, kicker, kf, GOLD, W); y += 82
    for line in title.split('\n'):
        ct(d, y, line, font('ExtraBold', 68), NAVY, W); y += 86
    ct(d, y + 4, sub, font('Medium', 34), NAVY, W); y += 70
    d.rectangle([W / 2 - 60, y, W / 2 + 60, y + 2], fill=GOLD)
    fb = font('Bold', 32); lab = 'واتساب: '; num = '06 743 6024'
    lw = d.textlength(lab, font=fb, direction='rtl'); nw = d.textlength(num, font=fb, direction='ltr'); x0 = (W - lw - nw) / 2
    d.text((x0, H - 150), num, font=fb, fill=NAVY, direction='ltr'); d.text((x0 + nw, H - 150), lab, font=fb, fill=NAVY, direction='rtl')
    ct(d, H - 100, '@algazaltradingestllc', font('Medium', 24), NAVY, W)
    im.save(out, quality=92)
if __name__ == '__main__':
    O = G + 'images/bank/2026-12-05/'; os.makedirs(O, exist_ok=True)
    make(G + 'images/plates-raw/baklava_round.png', O + 'bank-post-plates.jpg', 1080, 1350,
         'لأصحاب المخابز ومحلات الحلويات', 'العرض يبيع\nقبل الطعم', 'صحون ذهبية تعطي حلوياتك شكلاً فاخراً', 560)
    make(G + 'images/team/raw-film3.jpg', O + 'bank-story-film.jpg', 1080, 1920,
         'للمستودعات والمصانع والشحن', 'رولات تغليف\nشفافة وقوية', 'تثبّت طلبياتك وتحميها أثناء النقل', 1000)
    make(G + 'images/team/raw-box_c.jpg', O + 'bank-story-dates5kg.jpg', 1080, 1920,
         'للفنادق والكاترينج والشركات', 'تمور فاخرة\nبكراتين 5 كيلو', 'توريد منتظم وكميات مرنة', 1000)
