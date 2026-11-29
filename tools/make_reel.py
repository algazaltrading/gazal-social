#!/usr/bin/env python3
"""Build a 1080x1920 Instagram Reel for Al Gazal from a JSON spec.

Usage: python3 tools/make_reel.py reels/specs/<name>.json
Output: videos/reels/<name>.mp4

Spec format:
{
  "name": "r01-golden-plates",
  "music": "audio/track1.m4a",
  "scenes": [
    {"type": "hook",  "bg": "images/...", "title": "...", "sub": "...", "dur": 2.6},
    {"type": "photo", "img": "images/...", "crop": [x0,y0,x1,y1], "title": "...", "sub": "...", "dur": 2.4},
    {"type": "text",  "title": "...", "lines": ["...", "..."], "dur": 2.6},
    {"type": "cta",   "title": "...", "sub": "...", "dur": 3.2}
  ]
}
Paths are relative to the repo root.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "tools", "fonts")
W, H, FPS, XF = 1080, 1920, 30, 0.45
BG = (20, 17, 13)
GOLD = (222, 178, 92)
WHITE = (246, 240, 228)
MUTED = (200, 190, 170)
HANDLE = "@algazaltradingestllc"
PHONE = "+971 6 743 6024"


def font(weight, size):
    return ImageFont.truetype(os.path.join(FONTS, f"Tajawal-{weight}.ttf"), size, layout_engine=ImageFont.Layout.RAQM)


def is_ar(s):
    return any("؀" <= c <= "ۿ" for c in s)


def text_c(d, y, s, f, fill, maxw=960):
    """Draw centered text (wraps by words); returns y after the block."""
    kw = dict(direction="rtl", language="ar") if is_ar(s) else {}
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f, **kw) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    lh = int(f.size * 1.32)
    for ln in lines:
        tw = d.textlength(ln, font=f, **kw)
        d.text(((W - tw) / 2, y), ln, font=f, fill=fill, **kw)
        y += lh
    return y


def cover(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def load(sc):
    im = Image.open(os.path.join(ROOT, sc["img" if "img" in sc else "bg"])).convert("RGB")
    if sc.get("crop"):
        im = im.crop(tuple(sc["crop"]))
    return im


def base(bg_img=None, dark=0.72):
    if bg_img is None:
        return Image.new("RGB", (W, H), BG)
    b = cover(bg_img, W, H).filter(ImageFilter.GaussianBlur(28))
    return Image.blend(b, Image.new("RGB", (W, H), BG), dark)


def brand_bits(d):
    f = font("Medium", 34)
    text_c(d, 120, "مؤسسة الغزال التجارية", f, GOLD)
    d.line((300, 190, 780, 190), fill=(GOLD[0], GOLD[1], GOLD[2]), width=2)
    text_c(d, H - 130, HANDLE, font("Bold", 34), MUTED)


def rounded(im, r=36):
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    return m


def scene_img(sc):
    t = sc["type"]
    if t == "hook":
        src = load(sc)
        c = base(None)
        fg = cover(src, W, 1150)
        c.paste(fg, (0, 0))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for i in range(420):
            od.line((0, 730 + i, W, 730 + i), fill=(20, 17, 13, int(255 * i / 420)))
        c = Image.alpha_composite(c.convert("RGBA"), ov).convert("RGB")
        d = ImageDraw.Draw(c)
        y = text_c(d, 1190, sc["title"], font("ExtraBold", 96), WHITE, maxw=880)
        if sc.get("sub"):
            text_c(d, y + 20, sc["sub"], font("Bold", 56), GOLD)
        text_c(d, H - 130, HANDLE, font("Bold", 34), MUTED)
        return c
    if t == "photo":
        src = load(sc)
        c = base(src)
        d = ImageDraw.Draw(c)
        brand_bits(d)
        cw = 960
        ch = min(int(cw * src.height / src.width), 1060)
        card = cover(src, cw, ch)
        block = ch + (70 + 103 * (1 + (len(sc.get("title", "")) > 18)) if sc.get("title") else 0) + (80 if sc.get("sub") else 0)
        y0 = max(260, (H - block) // 2 - 30)
        d.rounded_rectangle((W // 2 - cw // 2 - 6, y0 - 6, W // 2 + cw // 2 + 6, y0 + ch + 6), 42, fill=GOLD)
        c.paste(card, (W // 2 - cw // 2, y0), rounded(card))
        y = y0 + ch + 70
        if sc.get("title"):
            y = text_c(d, y, sc["title"], font("ExtraBold", 78), WHITE)
        if sc.get("sub"):
            text_c(d, y + 14, sc["sub"], font("Bold", 50), GOLD)
        return c
    if t == "text":
        c = base(load(sc) if ("img" in sc or "bg" in sc) else None, 0.82)
        d = ImageDraw.Draw(c)
        brand_bits(d)
        y = text_c(d, 560, sc["title"], font("ExtraBold", 92), GOLD)
        y += 50
        for ln in sc.get("lines", []):
            d.rounded_rectangle((110, y - 10, 970, y + 100), 30, outline=GOLD, width=3)
            text_c(d, y + 14, ln, font("Bold", 56), WHITE, maxw=820)
            y += 140
        return c
    if t == "cta":
        c = base(load(sc) if ("img" in sc or "bg" in sc) else None, 0.82)
        d = ImageDraw.Draw(c)
        brand_bits(d)
        y = text_c(d, 700, sc["title"], font("ExtraBold", 96), WHITE)
        if sc.get("sub"):
            y = text_c(d, y + 20, sc["sub"], font("Bold", 54), MUTED)
        bw = 760; by = y + 70
        d.rounded_rectangle((W // 2 - bw // 2, by, W // 2 + bw // 2, by + 130), 65, fill=GOLD)
        text_c(d, by + 30, sc.get("button", "راسلنا واتساب"), font("ExtraBold", 60), BG)
        f = font("Bold", 62)
        ph = sc.get("phone", PHONE)
        tw = d.textlength(ph, font=f)
        d.text(((W - tw) / 2, by + 190), ph, font=f, fill=WHITE)
        return c
    raise ValueError(t)


def run(cmd):
    subprocess.run(cmd, check=True)


def main(spec_path):
    spec = json.load(open(spec_path))
    out_dir = os.path.join(ROOT, "videos", "reels"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, spec["name"] + ".mp4")
    tmp = tempfile.mkdtemp()
    clips, durs = [], []
    for i, sc in enumerate(spec["scenes"]):
        png = os.path.join(tmp, f"s{i}.png"); scene_img(sc).save(png)
        dur = float(sc.get("dur", 2.5)); n = int(dur * FPS)
        zin = i % 2 == 0
        z = f"1+0.07*on/{n}" if zin else f"1.07-0.07*on/{n}"
        clip = os.path.join(tmp, f"c{i}.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", png, "-vf",
             f"scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},format=yuv420p",
             "-frames:v", str(n), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", clip])
        clips.append(clip); durs.append(n / FPS)
    trans = ["fade", "slideleft", "smoothup", "circleopen", "fadeblack", "slideright", "smoothdown"]
    inputs = sum([["-i", c] for c in clips], [])
    fc, last, off = [], "[0:v]", 0.0
    for i in range(1, len(clips)):
        off += durs[i - 1] - XF
        lab = f"[v{i}]"
        fc.append(f"{last}[{i}:v]xfade=transition={trans[(i - 1) % len(trans)]}:duration={XF}:offset={off:.3f}{lab}")
        last = lab
    total = sum(durs) - XF * (len(clips) - 1)
    music = os.path.join(ROOT, spec["music"])
    fc.append(f"[{len(clips)}:a]aloop=loop=-1:size=2e9,atrim=0:{total:.3f},afade=t=in:d=0.4,afade=t=out:st={total - 1.5:.3f}:d=1.5[a]")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-i", music, "-filter_complex", ";".join(fc),
         "-map", last, "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.3f}", out])
    print(out, f"{total:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
