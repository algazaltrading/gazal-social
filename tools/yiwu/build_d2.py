import numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = '/home/claude/d2/src/'
O = '/home/claude/gazal-social/images/import-export/yiwu-day2/'
V = '/home/claude/gazal-social/videos/reels/'
F = '/home/claude/gazal-social/tools/fonts/'
os.makedirs(O, exist_ok=True)
NAVY = (10, 26, 48); GOLD = (201, 162, 74); CREAM = (243, 233, 210); WHITE = (255, 255, 255)

def font(w, s): return ImageFont.truetype(F + f'Tajawal-{w}.ttf', s, layout_engine=ImageFont.Layout.RAQM)

def vgrad(w, h, stops):
    ys = np.linspace(0, 1, h)
    a = np.interp(ys, [s[0] for s in stops], [s[1] for s in stops])
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = NAVY
    arr[..., 3] = (a[:, None] * 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')

def cover(path, W, H, box=None):
    im = Image.open(path).convert('RGB')
    if box: im = im.crop(box)
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = (im.width - W) // 2; y = (im.height - H) // 2
    return im.crop((x, y, x + W, y + H)).convert('RGBA')

def ctext(d, y, txt, f, fill, W):
    dr = 'ltr' if txt.startswith('@') else 'rtl'
    w = d.textlength(txt, font=f, direction=dr)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, direction=dr)

def pill(d, y, txt, W, f):
    w = d.textlength(txt, font=f, direction='rtl', language='ar')
    pw = w + 70; x0 = (W - pw) / 2
    d.rounded_rectangle([x0, y, x0 + pw, y + 54], 27, fill=GOLD)
    d.text((x0 + 35, y + 9), txt, font=f, fill=NAVY, direction='rtl', language='ar')

def brand(d, W):
    ctext(d, 62, 'الغزال', font('ExtraBold', 54), GOLD, W)
    ctext(d, 130, 'مؤسسة الغزال التجارية • الاستيراد والتصدير', font('Medium', 26), CREAM, W)

def card(src, W, H, tag, title, sub, foot, box=None, top=None):
    im = cover(src, W, H, box)
    im.alpha_composite(vgrad(W, 330, [(0, .9), (1, 0)]), (0, 0))
    gh = int(H * .48)
    im.alpha_composite(vgrad(W, gh, [(0, 0), (.35, .9), (1, .97)]), (0, H - gh))
    d = ImageDraw.Draw(im)
    d.rectangle([30, 30, W - 31, H - 31], outline=GOLD, width=2)
    brand(d, W)
    y = H - (470 if H == 1350 else 600)
    pill(d, y, tag, W, font('Bold', 28))
    y += 90
    tf = font('ExtraBold', 74)
    for line in title.split('\n'):
        ctext(d, y, line, tf, WHITE, W); y += 96
    y += 6
    ctext(d, y, sub, font('Medium', 36), CREAM, W); y += 72
    d.rectangle([W / 2 - 70, y, W / 2 + 70, y + 2], fill=GOLD); y += 26
    ctext(d, y, foot, font('Medium', 28), CREAM, W)
    ctext(d, H - 100, '@algazaltradingestllc', font('Medium', 26), CREAM, W)
    return im.convert('RGB')

TAG = 'من الصين • سوق إيوو الدولي'
FOOT = 'نشاط الاستيراد والتصدير • اليوم الثاني'
P = (1080, 1350); ST = (1080, 1920)
posts = [
    ('IMG_0671.jpg', 'اليوم الثاني في إيوو', 'جولة في عالم التغليف وأدوات الضيافة', (110, 560, 1010, 1685)),
    ('IMG_0658.jpg', 'علب شفافة بكل الأشكال', 'أفكار تغليف للحلويات والطعام والفواكه', None),
    ('IMG_0682.jpg', 'ألمنيوم وتغليف للمطابخ', 'نتابع أحدث ما يحتاجه المطاعم والمطابخ', None),
    ('IMG_0697.jpg', 'كاسات وأطباق للتقديم', 'أفكار ضيافة للمناسبات والفنادق', None),
    ('IMG_0657.jpg', 'نختار الأفضل لعملائنا', 'رحلتنا لخدمتكم في الإمارات بشكل أفضل', None),
]
for i, (f, t, s, box) in enumerate(posts, 1):
    card(S + f, *P, TAG, t, s, FOOT, box).save(O + f'yiwu-d2-post-{i}.jpg', quality=92)
stories = [
    ('IMG_0665.jpg', 'من قلب إيوو\nاليوم الثاني', 'صواني وأطباق كريستال للضيافة'),
    ('IMG_0687.jpg', 'أفكار جديدة\nللتغليف', 'نستكشفها لعملائنا في الإمارات'),
]
for i, (f, t, s) in enumerate(stories, 1):
    card(S + f, *ST, 'سوق إيوو • اليوم الثاني', t, s, 'نشاط الاستيراد والتصدير').save(O + f'yiwu-d2-story-{i}.jpg', quality=92)

# ---------- REEL ----------
W, H = ST; FPS, DUR = 30, 2.6; N = int(FPS * DUR)
R = '/home/claude/d2/reel/'; os.makedirs(R, exist_ok=True)
scenes = [
    ('IMG_0671.jpg', 'اليوم الثاني في سوق إيوو', (0, 0, 1080, 1920)),
    ('IMG_0656.jpg', 'قسم التغليف وأدوات الضيافة', None),
    ('IMG_0658.jpg', 'علب شفافة بكل المقاسات', None),
    ('IMG_0682.jpg', 'ألمنيوم للمطابخ والمطاعم', None),
    ('IMG_0665.jpg', 'صواني كريستال للتقديم', None),
    ('IMG_0697.jpg', 'كاسات وأطباق للضيافة', None),
]
clips = []
for i, (f, txt, box) in enumerate(scenes):
    bg = cover(S + f, W, H, box).convert('RGB')
    if f == 'IMG_0671.jpg':  # blur the two shoppers at the edges
        for bx in [(0, 720, 130, 960), (1000, 720, 1080, 900)]:
            reg = bg.crop(bx).filter(ImageFilter.GaussianBlur(25)); bg.paste(reg, bx[:2])
    bg.resize((W * 2, H * 2), Image.LANCZOS).save(R + f'bg{i}.jpg', quality=90)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ov.alpha_composite(vgrad(W, 330, [(0, .85), (1, 0)]), (0, 0))
    ov.alpha_composite(vgrad(W, 600, [(0, 0), (.45, .9), (1, .95)]), (0, H - 600))
    d = ImageDraw.Draw(ov); brand(d, W)
    ctext(d, H - 330, txt, font('ExtraBold', 66), WHITE, W)
    d.rectangle([W / 2 - 70, H - 230, W / 2 + 70, H - 228], fill=GOLD)
    ctext(d, H - 200, 'نشاط الاستيراد والتصدير', font('Medium', 32), CREAM, W)
    ov.save(R + f'ov{i}.png')
    z = f"1+0.08*on/{N}" if i % 2 == 0 else f"1.08-0.08*on/{N}"
    vf = (f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}[b];"
          f"[1:v]format=rgba,fade=in:st=0.2:d=0.5:alpha=1[t];[b][t]overlay=0:0,format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', R + f'bg{i}.jpg', '-loop', '1', '-i', R + f'ov{i}.png',
                    '-filter_complex', vf, '-t', str(DUR), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', R + f'c{i}.mp4'], check=True)
    clips.append(R + f'c{i}.mp4')
end = Image.new('RGBA', (W, H), NAVY + (255,)); d = ImageDraw.Draw(end)
d.rectangle([30, 30, W - 31, H - 31], outline=GOLD, width=2)
ctext(d, 700, 'الغزال', font('ExtraBold', 120), GOLD, W)
ctext(d, 870, 'مؤسسة الغزال التجارية • عجمان', font('Bold', 44), WHITE, W)
d.rectangle([W / 2 - 100, 960, W / 2 + 100, 962], fill=GOLD)
ctext(d, 1000, 'نستكشف لكم أفكاراً جديدة من حول العالم', font('Medium', 38), CREAM, W)
fb = font('Bold', 40); lab = 'واتساب: '; num = '06 743 6024'
lw = d.textlength(lab, font=fb, direction='rtl'); nw = d.textlength(num, font=fb, direction='ltr'); x0 = (W - lw - nw) / 2
d.text((x0, 1080), num, font=fb, fill=GOLD, direction='ltr'); d.text((x0 + nw, 1080), lab, font=fb, fill=GOLD, direction='rtl')
ctext(d, 1700, '@algazaltradingestllc', font('Medium', 30), CREAM, W)
end.convert('RGB').save(R + 'end.jpg', quality=95)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', R + 'end.jpg', '-vf', 'format=yuv420p', '-t', '3.2', '-r', str(FPS),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', R + 'c_end.mp4'], check=True)
clips.append(R + 'c_end.mp4')
durs = [DUR] * len(scenes) + [3.2]; XD = 0.4
inp = []
for c in clips: inp += ['-i', c]
fc = ''; last = '[0:v]'; off = 0
for k in range(1, len(clips)):
    off += durs[k - 1] - XD
    fc += f"{last}[{k}:v]xfade=transition=fade:duration={XD}:offset={off:.2f}[v{k}];"; last = f'[v{k}]'
total = sum(durs) - XD * (len(clips) - 1)
inp += ['-i', '/home/claude/gazal-social/audio/track2.m4a']
fc += f"[{len(clips)}:a]atrim=0:{total:.2f},afade=t=in:d=0.6,afade=t=out:st={total-1.2:.2f}:d=1.2[a]"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + inp + ['-filter_complex', fc, '-map', last, '-map', '[a]',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k',
                '-movflags', '+faststart', '-t', f'{total:.2f}', V + 'r11-yiwu-day2-packaging.mp4'], check=True)
print('done', total)
