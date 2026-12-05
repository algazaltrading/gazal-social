import subprocess, os, html as H
D = '/home/claude/gz6'
CSS = """
@font-face{font-family:T;src:url(Tajawal-Medium.ttf);font-weight:500}
@font-face{font-family:T;src:url(Tajawal-Bold.ttf);font-weight:700}
@font-face{font-family:T;src:url(Tajawal-ExtraBold.ttf);font-weight:800}
*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;font-family:T,sans-serif;font-weight:500}
.c{position:relative;width:100%%;height:100%%;overflow:hidden}
.navy{background:#0A1A30;color:#fff}.cream{background:#F5EEDF;color:#0A1A30}.white{background:#fff;color:#0A1A30}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,26,48,.82) 0%%,rgba(10,26,48,0) 22%%,rgba(10,26,48,0) 40%%,rgba(10,26,48,.93) 66%%,rgba(10,26,48,.98) 100%%)}
.frame{position:absolute;inset:30px;border:2px solid #C9A24A;pointer-events:none}
.brand{position:absolute;top:62px;left:0;right:0;text-align:center}
.brand b{display:block;font-weight:800;font-size:58px;color:#C9A24A;line-height:1}
.brand span{display:block;font-size:24px;margin-top:10px;opacity:.9}
.bot{position:absolute;left:70px;right:70px;bottom:70px;text-align:center}
.pill{display:inline-block;padding:10px 34px 8px;border-radius:40px;font-weight:700;font-size:28px}
.gold{background:#C9A24A;color:#0A1A30}.dk{background:#0A1A30;color:#D9B45E}
h1{font-weight:800;font-size:84px;line-height:1.12;margin:22px 0 10px}
.en{font-family:T;direction:ltr;font-weight:700;font-size:34px;color:#D9B45E;letter-spacing:.3px}
.cream .en,.white .en{color:#9A7A2E}
.sub{font-size:31px;line-height:1.45;margin-top:14px;opacity:.95}
.line{width:140px;height:3px;background:#C9A24A;margin:26px auto}
.ft{display:flex;justify-content:center;gap:56px;align-items:center;margin-top:6px}
.ft div{text-align:center}.ft small{display:block;font-size:22px;color:#C9A24A;margin-bottom:4px}
.ft strong{direction:ltr;display:block;font-size:34px;font-weight:700}
.vs{width:2px;height:62px;background:#C9A24A}
.hd{font-size:22px;opacity:.75;margin-top:16px;direction:ltr}
.card{position:absolute;left:80px;right:80px;border-radius:26px;background-size:cover;background-position:center;box-shadow:0 18px 40px rgba(10,26,48,.25);border:3px solid #C9A24A}
.list{list-style:none;text-align:right;margin:10px auto 0;max-width:860px}
.list li{display:flex;align-items:center;gap:22px;padding:20px 0;border-bottom:1px solid rgba(201,162,74,.45)}
.list li .n{flex:0 0 64px;height:64px;border-radius:50%%;background:#C9A24A;color:#0A1A30;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center}
.list li .t{font-weight:700;font-size:38px;line-height:1.2}
.list li .t i{font-style:normal;display:block;direction:ltr;text-align:right;font-size:25px;color:#D9B45E;font-weight:500;margin-top:4px}
.cream .list li .t i,.white .list li .t i{color:#9A7A2E}
.idx{position:absolute;top:58px;left:66px;font-weight:800;font-size:30px;color:#C9A24A;direction:ltr}
.swipe{position:absolute;bottom:54px;left:66px;font-size:24px;color:#C9A24A;direction:ltr;font-weight:700}
.reflect{position:absolute;left:120px;right:120px;height:200px;background-size:cover;background-position:center bottom;transform:scaleY(-1);opacity:.22;-webkit-mask-image:linear-gradient(to top,rgba(0,0,0,1),rgba(0,0,0,0) 70%%);border-radius:26px}
"""
def esc(s): return H.escape(s)
def footer(dark=True):
    return ('<div class="ft"><div><small>واتساب الطلبات · Orders</small><strong>+971 6 743 6024</strong></div><div class="vs"></div>'
            '<div><small>الكميات الكبيرة · B2B</small><strong>+971 50 888 6421</strong></div></div>'
            '<div class="hd">@algazaltradingestllc · Ajman Industrial 2 · الصناعية 2، عجمان</div>')
def brand(sub='مؤسسة الغزال التجارية · منذ 1988'):
    return f'<div class="brand"><b>الغزال</b><span>{sub}</span></div>'
def page(name, body, cls='navy', w=1080, h=1350):
    doc = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS % {"w": w, "h": h}}</style></head><body><div class="c {cls}">{body}</div></body></html>'
    p = f'{D}/{name}.html'; open(p, 'w').write(doc)
    out = f'{D}/out/{name}.png'
    subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
                    f'--window-size={w},{h}', f'--screenshot={out}', f'file://{p}'],
                   check=True, capture_output=True)
    from PIL import Image
    Image.open(out).convert('RGB').save(out.replace('.png', '.jpg'), quality=93); os.remove(out)
    return out.replace('.png', '.jpg')

def dark(name, photo, kicker, title, en, sub, pos='center', w=1080, h=1350):
    b = (f'<div class="bg" style="background-image:url({photo});background-position:{pos}"></div><div class="shade"></div><div class="frame"></div>{brand()}'
         f'<div class="bot"><span class="pill gold">{kicker}</span><h1>{title}</h1><div class="en">{en}</div><div class="sub">{sub}</div><div class="line"></div>{footer()}</div>')
    if h == 1920: b = b.replace('<div class="bot">', '<div class="bot" style="zoom:1.3;bottom:110px">')
    return page(name, b, 'navy', w, h)

def light(name, photo, kicker, title, en, sub, ph=560, pos='center', reflect=False, cls='cream'):
    top = 200
    r = f'<div class="reflect" style="top:{top+ph+6}px;height:120px;background-image:url({photo});background-position:{pos}"></div>' if reflect else ''
    b = (f'<div class="frame"></div>{brand()}<div class="card" style="top:{top}px;height:{ph}px;background-image:url({photo});background-position:{pos}"></div>{r}'
         f'<div class="bot"><span class="pill dk">{kicker}</span><h1 style="font-size:72px">{title}</h1><div class="en">{en}</div><div class="sub">{sub}</div><div class="line" style="margin:20px auto"></div>{footer()}</div>')
    return page(name, b, cls)

def listslide(name, idx, photo, title, en, items, cls='navy'):
    lis = ''.join(f'<li><span class="n">{i+1}</span><span class="t">{a}<i>{e}</i></span></li>' for i, (a, e) in enumerate(items))
    ph = f'<div class="card" style="top:110px;height:480px;background-image:url({photo})"></div>' if photo else ''
    t = 630 if photo else 190
    b = (f'<div class="frame"></div><div class="idx">{idx}</div>{ph}<div style="position:absolute;top:{t}px;left:80px;right:80px;text-align:center">'
         f'<h1 style="font-size:62px;margin:0">{title}</h1><div class="en" style="font-size:30px">{en}</div><ul class="list">{lis}</ul></div>'
         f'<div class="swipe">Swipe → اسحب</div>')
    return page(name, b, cls)

def contact(name, title, en, sub):
    b = (f'<div class="frame"></div>{brand()}<div style="position:absolute;top:50%;transform:translateY(-42%);left:80px;right:80px;text-align:center;zoom:1.15">'
         f'<div style="font-size:120px;color:#C9A24A;line-height:1;margin-bottom:10px">❝</div>'
         f'<span class="pill gold">اطلب عرض سعر · Request a quote</span><h1 style="font-size:76px">{title}</h1><div class="en">{en}</div>'
         f'<div class="sub">{sub}</div><div class="line"></div>{footer()}</div>')
    return page(name, b, 'navy')
