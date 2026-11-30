import numpy as np, subprocess, os
from PIL import Image, ImageDraw
B = '/home/claude/gazal-social/images/team/bg/'
M = '/home/claude/gz/mat/'
O = '/home/claude/gz/final/'
R = '/home/claude/gz/final/reel/'
os.makedirs(R, exist_ok=True)
NAVY = (10, 26, 48); GOLD = (201, 162, 74)

def vgrad(w, h, stops):
    # stops: list of (pos0..1, alpha0..1)
    ys = np.linspace(0, 1, h)
    a = np.interp(ys, [s[0] for s in stops], [s[1] for s in stops])
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = NAVY
    arr[..., 3] = (a[:, None] * 255).astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')

def frame(d, W, H, inset=30):
    d.rectangle([inset, inset, W - inset - 1, H - inset - 1], outline=GOLD, width=2)

def gline(d, x0, y, w, h=2):
    d.rectangle([x0, y, x0 + w - 1, y + h - 1], fill=GOLD)

# ---------- POST ----------
W, H = 1080, 1350
im = Image.open(B + 'post-medjool.jpg').convert('RGBA')
im.alpha_composite(vgrad(W, 300, [(0, .85), (1, 0)]), (0, 0))
im.alpha_composite(vgrad(W, 710, [(0, 0), (.38, .88), (1, .97)]), (0, 640))
d = ImageDraw.Draw(im); frame(d, W, H)
gline(d, 470, 1084, 140); d.rectangle([539, 1180, 540, 1245], fill=GOLD)
im.alpha_composite(Image.open(M + 'post.png').convert('RGBA'))
im.convert('RGB').save(O + 'gazal-medjool-post-premium.jpg', quality=95)

# ---------- STORY ----------
W, H = 1080, 1920
im = Image.new('RGBA', (W, H), NAVY + (255,))
im.paste(Image.open(B + 'story-top.jpg'), (0, 250))
im.paste(Image.open(B + 'story-bottom.jpg'), (0, 900))
im.alpha_composite(vgrad(W, 160, [(0, 1), (1, 0)]), (0, 250))
im.alpha_composite(vgrad(W, 460, [(0, 0), (.3, .92), (.75, .92), (1, 0)]), (0, 820))
im.alpha_composite(vgrad(W, 360, [(0, 0), (.45, .95), (1, 1)]), (0, 1560))
d = ImageDraw.Draw(im); frame(d, W, H)
gline(d, 470, 1052, 140); d.rectangle([539, 1704, 540, 1775], fill=GOLD)
im.alpha_composite(Image.open(M + 'story.png').convert('RGBA'))
im.convert('RGB').save(O + 'gazal-delivery-story-premium.jpg', quality=95)

# ---------- REEL ----------
FPS, DUR = 30, 3.2
N = int(FPS * DUR)
clips = []
for i in range(5):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ov.alpha_composite(vgrad(W, 420, [(0, .85), (1, 0)]), (0, 0))
    ov.alpha_composite(vgrad(W, 770, [(0, 0), (.45, .9), (1, .97)]), (0, 1150))
    d = ImageDraw.Draw(ov); frame(d, W, H); gline(d, 470, 1568, 140)
    ov.alpha_composite(Image.open(M + f's{i}.png').convert('RGBA'))
    ov.save(R + f'ov{i}.png')
    bg = Image.open(B + f'reel-{i}.jpg').resize((W * 2, H * 2), Image.LANCZOS)
    bg.save(R + f'bg{i}.jpg', quality=92)
    z = f"1+0.08*on/{N}" if i % 2 == 0 else f"1.08-0.08*on/{N}"
    out = R + f'c{i}.mp4'
    vf = (f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}[b];"
          f"[1:v]format=rgba,fade=in:st=0.3:d=0.6:alpha=1[t];[b][t]overlay=0:0,format=yuv420p")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', R + f'bg{i}.jpg', '-loop', '1', '-i', R + f'ov{i}.png',
                    '-filter_complex', vf, '-t', str(DUR), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', out], check=True)
    clips.append(out)
end = Image.new('RGBA', (W, H), NAVY + (255,))
d = ImageDraw.Draw(end); frame(d, W, H); gline(d, 440, 910, 200)
end.alpha_composite(Image.open(M + 'end.png').convert('RGBA'))
end.convert('RGB').save(R + 'end.jpg', quality=95)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', R + 'end.jpg', '-vf', 'format=yuv420p', '-t', '3.6', '-r', str(FPS),
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', R + 'c_end.mp4'], check=True)
clips.append(R + 'c_end.mp4')
durs = [DUR] * 5 + [3.6]; XD = 0.5
inputs = []
for c in clips: inputs += ['-i', c]
fc = ''; last = '[0:v]'; off = 0
for k in range(1, len(clips)):
    off += durs[k - 1] - XD
    fc += f"{last}[{k}:v]xfade=transition=fade:duration={XD}:offset={off:.2f}[v{k}];"; last = f'[v{k}]'
total = sum(durs) - XD * (len(clips) - 1)
fc += f"{last}format=yuv420p[vout]"
music = '/home/claude/gazal-social/audio/track2.m4a'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-i', music, '-filter_complex',
                fc + f";[{len(clips)}:a]afade=t=in:d=0.6,afade=t=out:st={total-1.3:.2f}:d=1.3,volume=0.8[aout]",
                '-map', '[vout]', '-map', '[aout]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', O + 'gazal-order-journey-reel-premium.mp4'], check=True)
print('total', total)
