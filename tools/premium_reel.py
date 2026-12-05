#!/usr/bin/env python3
"""Premium-style Reel builder for Al Gazal (navy #0A1A30 / gold #C9A24A / cream), 1080x1920.

Same spec format as tools/make_reel.py (hook / photo / text / cta scenes), rendered in the
premium look approved on 30 Nov 2026: full-bleed real photos, navy gradients, gold divider,
NO frame/border around the reel, hook text visible from frame 0, navy end card with contacts.

Optional per-scene keys:
  "mode": "full" | "top" | "plate"  (auto: portrait photo -> full, landscape/square -> top, small png -> plate)
  "focus": [x, y]  centering 0..1 for cover-crop (default [0.5, 0.5])

Usage: python3 tools/premium_reel.py reels/specs/<name>.json  ->  videos/reels/<name>.mp4
Fonts: El Messiri / IBM Plex Arabic are not available offline, so Tajawal (tools/fonts) is used.
"""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "tools", "fonts")
W, H, FPS, XF = 1080, 1920, 30, 0.35
NAVY = (10, 26, 48); GOLD = (201, 162, 74); GOLD2 = (217, 180, 94); CREAM = (243, 233, 210); WHITE = (255, 255, 255)
HANDLE = "@algazaltradingestllc"


def font(w, s):
    return ImageFont.truetype(os.path.join(FONTS, f"Tajawal-{w}.ttf"), s, layout_engine=ImageFont.Layout.RAQM)


def is_ar(s):
    return any("؀" <= c <= "ۿ" for c in s)


def wrap(d, s, f, maxw):
    kw = dict(direction="rtl", language="ar") if is_ar(s) else {}
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f, **kw) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines, kw


def ctext(d, y, s, f, fill, maxw=940, lh=1.28):
    """Centered, wrapped text with top at y; returns y after block."""
    lines, kw = wrap(d, s, f, maxw)
    for ln in lines:
        d.text((W / 2, y), ln, font=f, fill=fill, anchor="mt", **kw)
        y += int(f.size * lh)
    return y


def block_h(d, s, f, maxw=940, lh=1.28):
    return len(wrap(d, s, f, maxw)[0]) * int(f.size * lh)


def vgrad(w, h, stops, color=NAVY):
    ys = np.linspace(0, 1, h); a = np.interp(ys, [s[0] for s in stops], [s[1] for s in stops])
    arr = np.zeros((h, w, 4), np.uint8); arr[..., :3] = color; arr[..., 3] = (a[:, None] * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


def load(sc):
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, sc.get("img") or sc.get("bg")))).convert("RGBA")
    if sc.get("crop"):
        im = im.crop(tuple(sc["crop"]))
    return im


def navy_bg(w, h):
    """Navy with a soft warm glow in the upper-middle."""
    bg = Image.new("RGB", (w, h), NAVY)
    yy, xx = np.mgrid[0:h, 0:w]
    r = np.sqrt(((xx - w / 2) / (w * 0.6)) ** 2 + ((yy - h * 0.38) / (h * 0.32)) ** 2)
    g = np.clip(1 - r, 0, 1) ** 2 * 0.35
    arr = np.array(bg).astype(float)
    for i, c in enumerate((40, 52, 78)):
        arr[..., i] = arr[..., i] * (1 - g) + c * g
    return Image.fromarray(arr.astype(np.uint8))


def background(sc, hook):
    """Returns (bg RGB at 2x for zoom headroom, text_top_y)."""
    W2, H2 = W * 2, H * 2
    src = load(sc)
    mode = sc.get("mode")
    if not mode:
        if src.height / src.width >= 1.2 and src.width >= 700:
            mode = "full"
        elif min(src.size) >= 600:
            mode = "top"
        else:
            mode = "plate"
    focus = tuple(sc.get("focus", (0.5, 0.5)))
    if mode == "full":
        bg = ImageOps.fit(src.convert("RGB"), (W2, H2), Image.LANCZOS, centering=focus).convert("RGBA")
        bg.alpha_composite(vgrad(W2, 2 * 420, [(0, .80), (1, 0)]), (0, 0))
        top = 1120 if hook else 1260
        bg.alpha_composite(vgrad(W2, H2 - 2 * top + 2 * 160, [(0, 0), (.35, .88), (1, .97)]), (0, 2 * top - 2 * 160))
        return bg.convert("RGB"), top + 140
    if mode == "top":
        ph = int(sc.get("ph", min(1240, src.height * 1.6)))
        y0 = max(230, (H - (ph + 300)) // 2 + 40)
        bg = navy_bg(W2, H2).convert("RGBA")
        photo = ImageOps.fit(src.convert("RGB"), (W2, 2 * ph), Image.LANCZOS, centering=focus).filter(ImageFilter.UnsharpMask(2, 60, 2)).convert("RGBA")
        a = np.ones((2 * ph,), float)
        e1, e2 = 2 * 140, 2 * 300
        a[:e1] = np.linspace(0, 1, e1); a[-e2:] = np.linspace(1, 0, e2)
        photo.putalpha(Image.fromarray((np.tile(a[:, None], (1, W2)) * 255).astype(np.uint8)))
        bg.alpha_composite(photo, (0, 2 * y0))
        return bg.convert("RGB"), y0 + ph - 40
    # plate: small product shot floating on navy
    bg = navy_bg(W2, H2).convert("RGBA")
    pw = 2 * 1000
    im = src.resize((pw, int(src.height * pw / src.width)), Image.LANCZOS)
    if im.height > 2 * 900:
        im = im.resize((int(im.width * 2 * 900 / im.height), 2 * 900), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(3, 80, 2))
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 2 * 28, fill=255)
    sh = Image.new("RGBA", (im.width + 200, im.height + 200), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (100, 130), mask)
    sh = sh.filter(ImageFilter.GaussianBlur(40))
    y0 = 2 * max(260, (H - (im.height // 2 + 330)) // 2 - 20)
    x0 = (W2 - im.width) // 2
    bg.alpha_composite(sh, (x0 - 100, y0 - 100))
    bg.paste(im.convert("RGB"), (x0, y0), mask)
    return bg.convert("RGB"), (y0 + im.height) // 2 + 80


def brand_top(d):
    d.text((W / 2, 112), "الغزال", font=font("ExtraBold", 60), fill=GOLD2, anchor="mm", direction="rtl", language="ar")
    d.text((W / 2, 172), "مؤسسة الغزال التجارية • منذ 1988", font=font("Medium", 28), fill=CREAM, anchor="mm", direction="rtl", language="ar")


def overlay(sc, top, hook):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    brand_top(d)
    tf = font("ExtraBold", 100 if hook else 84)
    sf = font("Bold" if hook else "Medium", 46 if hook else 40)
    title, sub = sc.get("title", ""), sc.get("sub", "")
    hgt = block_h(d, title, tf) + (40 + block_h(d, sub, sf) if sub else 0)
    y = max(top, min(top + 20, 1800 - hgt - 40))
    y = ctext(d, y, title, tf, WHITE if not hook else WHITE)
    if sub:
        d.rectangle([W / 2 - 80, y + 6, W / 2 + 80, y + 8], fill=GOLD)
        ctext(d, y + 32, sub, sf, GOLD2 if hook else CREAM)
    d.text((W / 2, 1850), HANDLE, font=font("Medium", 26), fill=(205, 205, 205), anchor="mm")
    return ov


def text_scene(sc):
    bg = navy_bg(W * 2, H * 2)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    brand_top(d)
    y = ctext(d, 640, sc["title"], font("ExtraBold", 88), GOLD2) + 40
    for ln in sc.get("lines", []):
        y = ctext(d, y, ln, font("Bold", 54), WHITE) + 24
    d.text((W / 2, 1850), HANDLE, font=font("Medium", 26), fill=(205, 205, 205), anchor="mm")
    return bg, ov


def pair(d, y, label, num, fl, fn, cl, cn):
    lw = d.textlength(label, font=fl, direction="rtl", language="ar"); nw = d.textlength(num, font=fn); g = 22
    x0 = (W - (lw + g + nw)) / 2
    d.text((x0, y), num, font=fn, fill=cn, anchor="lm")
    d.text((x0 + nw + g, y), label, font=fl, fill=cl, anchor="lm", direction="rtl", language="ar")


def cta_card(sc):
    end = navy_bg(W, H); d = ImageDraw.Draw(end)
    d.text((W / 2, 560), "الغزال", font=font("ExtraBold", 150), fill=GOLD2, anchor="mm", direction="rtl", language="ar")
    d.text((W / 2, 680), "مؤسسة الغزال التجارية • منذ 1988", font=font("Medium", 36), fill=CREAM, anchor="mm", direction="rtl", language="ar")
    d.rectangle([440, 750, 639, 752], fill=GOLD)
    y = ctext(d, 810, sc["title"], font("ExtraBold", 76), WHITE)
    if sc.get("sub"):
        y = ctext(d, y + 6, sc["sub"], font("Medium", 40), CREAM)
    y += 50
    bw = 640
    d.rounded_rectangle((W / 2 - bw / 2, y, W / 2 + bw / 2, y + 110), 55, fill=GOLD)
    d.text((W / 2, y + 57), sc.get("button", "اطلب عرض سعر واتساب"), font=font("ExtraBold", 48), fill=NAVY, anchor="mm", direction="rtl", language="ar")
    y += 190
    pair(d, y, "واتساب وهاتف", "+971 6 743 6024", font("Bold", 42), font("Bold", 46), GOLD2, WHITE)
    pair(d, y + 80, "للتعاون التجاري", "+971 50 888 6421", font("Medium", 36), font("Bold", 40), CREAM, WHITE)
    d.text((W / 2, y + 170), "مستودعنا: عجمان – الصناعية 2", font=font("Medium", 36), fill=CREAM, anchor="mm", direction="rtl", language="ar")
    d.text((W / 2, 1850), HANDLE, font=font("Medium", 26), fill=(205, 205, 205), anchor="mm")
    return end


def run(cmd):
    subprocess.run(cmd, check=True)


def main(spec_path):
    spec = json.load(open(spec_path))
    out_dir = os.path.join(ROOT, "videos", "reels"); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, spec["name"] + ".mp4")
    tmp = tempfile.mkdtemp(); clips, durs = [], []
    for i, sc in enumerate(spec["scenes"]):
        dur = float(sc.get("dur", 2.4)); n = int(round(dur * FPS)); clip = os.path.join(tmp, f"c{i}.mp4")
        if sc["type"] == "cta":
            p = os.path.join(tmp, f"end{i}.png"); cta_card(sc).save(p)
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", p, "-vf", "format=yuv420p", "-frames:v", str(n),
                 "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", clip])
        else:
            hook = sc["type"] == "hook"
            if sc["type"] == "text":
                bg, ov = text_scene(sc)
            else:
                bg, top = background(sc, hook); ov = overlay(sc, top, hook)
            bp, op = os.path.join(tmp, f"bg{i}.jpg"), os.path.join(tmp, f"ov{i}.png")
            bg.save(bp, quality=93); ov.save(op)
            z = f"1.10-0.10*on/{n}" if hook else (f"1+0.06*on/{n}" if i % 2 else f"1.06-0.06*on/{n}")
            tf = "format=rgba" if hook else "format=rgba,fade=in:st=0.1:d=0.3:alpha=1"
            fc = (f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}[b];"
                  f"[1:v]{tf}[t];[b][t]overlay=0:0,format=yuv420p")
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", bp, "-loop", "1", "-i", op, "-filter_complex", fc,
                 "-frames:v", str(n), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", clip])
        clips.append(clip); durs.append(n / FPS)
    inputs = sum([["-i", c] for c in clips], [])
    fc, last, off = [], "[0:v]", 0.0
    for i in range(1, len(clips)):
        off += durs[i - 1] - XF
        fc.append(f"{last}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[v{i}]"); last = f"[v{i}]"
    total = sum(durs) - XF * (len(clips) - 1)
    fc.append(f"[{len(clips)}:a]aloop=loop=-1:size=2e9,atrim=0:{total:.3f},afade=t=in:d=0.3,afade=t=out:st={total - 1.5:.3f}:d=1.5[a]")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-i", os.path.join(ROOT, spec["music"]), "-filter_complex", ";".join(fc),
         "-map", last, "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.3f}", out])
    print(out, f"{total:.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
