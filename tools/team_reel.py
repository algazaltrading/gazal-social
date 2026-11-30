import subprocess, os
from design import *
W, H = 1080, 1920
R = '/home/claude/gz/reel/'; os.makedirs(R, exist_ok=True)
scenes = [
    ('open_dates_c.jpg', (230, 560, 1512, 2016), 'تمر مجدول فاخر', 'بكميات الجملة للشركات والفنادق'),
    ('tray.jpg', None, 'فرز وتعبئة بعناية', 'جودة تراها في كل حبة'),
    ('film3.jpg', None, 'رولات تغليف شفافة', 'لتغليف آمن لبضائعكم'),
    ('pallet2.jpg', None, 'طلبياتكم مغلفة وجاهزة', 'تجهيز احترافي قبل التسليم'),
    ('van_c.jpg', None, 'توصيل داخل الإمارات', 'للشركات والطلبات الكبيرة'),
]
for i, (fn, crop, t1, t2) in enumerate(scenes):
    src = Image.open(S + fn)
    if crop: src = src.crop(crop)
    # oversize for zoom headroom
    im = cover(src, int(W * 1.12), int(H * 1.12)).convert('RGBA')
    w2, h2 = im.size
    im.alpha_composite(topgrad(w2, 520, 200))
    im.alpha_composite(grad(w2, h2, 0, 240, 0.55))
    im.convert('RGB').save(R + f'bg{i}.jpg', quality=92)
    # text overlay (static, transparent PNG at final size)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    brand_mark(d, W - 60, 70)
    ar(d, (W - 60, 1430), t1, f(78), WHITE)
    d.rectangle([W - 60 - 140, 1540, W - 60, 1548], fill=GOLD)
    ar(d, (W - 60, 1575), t2, f(40, False), CREAM)
    lt(d, (60, 1800), '@algazaltradingestllc', f(30, False), CREAM)
    ov.save(R + f'ov{i}.png')
# end card
end = Image.new('RGB', (W, H), NAVY); d = ImageDraw.Draw(end)
d.text((W // 2, 640), 'الغزال', font=f(150), fill=GOLD, anchor='mm', direction='rtl', language='ar')
d.text((W // 2, 790), 'مؤسسة الغزال التجارية', font=f(52), fill=WHITE, anchor='mm', direction='rtl', language='ar')
d.text((W // 2, 870), 'في خدمة التجار منذ 1988', font=f(38, False), fill=CREAM, anchor='mm', direction='rtl', language='ar')
d.rectangle([W // 2 - 120, 930, W // 2 + 120, 936], fill=GOLD)
d.text((W // 2, 1030), 'للتعاون التجاري والطلبات الكبيرة', font=f(40), fill=GOLD, anchor='mm', direction='rtl', language='ar')
d.text((W // 2, 1100), '+971 50 888 6421', font=f(56), fill=WHITE, anchor='mm')
d.text((W // 2, 1200), 'واتساب وهاتف', font=f(36, False), fill=CREAM, anchor='mm', direction='rtl', language='ar')
d.text((W // 2, 1260), '+971 6 743 6024', font=f(46), fill=WHITE, anchor='mm')
d.text((W // 2, 1380), 'عجمان - الصناعية 2', font=f(36, False), fill=CREAM, anchor='mm', direction='rtl', language='ar')
d.text((W // 2, 1460), '@algazaltradingestllc', font=f(36, False), fill=CREAM, anchor='mm')
end.save(R + 'end.jpg', quality=95)

FPS = 30; DUR = 3.0; N = int(FPS * DUR)
clips = []
for i in range(len(scenes)):
    zin = 'in' if i % 2 == 0 else 'out'
    z = "1+0.10*on/%d" % N if zin == 'in' else "1.10-0.10*on/%d" % N
    out = R + f'c{i}.mp4'
    vf = (f"[0:v]scale={W*2}:-1,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}[b];"
          f"[1:v]format=rgba,fade=in:st=0.25:d=0.5:alpha=1[t];[b][t]overlay=0:0,format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', R + f'bg{i}.jpg', '-loop', '1', '-i', R + f'ov{i}.png',
                    '-filter_complex', vf, '-t', str(DUR), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', out], check=True)
    clips.append(out)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', R + 'end.jpg', '-vf', 'format=yuv420p', '-t', '3.5', '-r', str(FPS),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', R + 'c_end.mp4'], check=True)
clips.append(R + 'c_end.mp4')
# xfade chain
inputs = []; [inputs.extend(['-i', c]) for c in clips]
XD = 0.5; fc = ''; last = '[0:v]'; off = 0
durs = [DUR] * len(scenes) + [3.5]
for k in range(1, len(clips)):
    off += durs[k - 1] - XD
    lab = f'[v{k}]'
    fc += f"{last}[{k}:v]xfade=transition=fade:duration={XD}:offset={off:.2f}{lab};"
    last = lab
total = sum(durs) - XD * (len(clips) - 1)
fc += f"{last}format=yuv420p[vout]"
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-f', 'lavfi', '-t', f'{total:.2f}', '-i', 'anullsrc=r=44100:cl=stereo',
                '-filter_complex', fc, '-map', '[vout]', '-map', f'{len(clips)}:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                '-profile:v', 'high', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', O + 'gazal-order-journey-reel.mp4'], check=True)
print('total', total)
