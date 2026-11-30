import numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFilter, ImageOps
U='/mnt/user-data/uploads/'
NAVY=(10,26,48); GOLD=(201,162,74)
def vgrad(w,h,stops):
    ys=np.linspace(0,1,h); a=np.interp(ys,[s[0] for s in stops],[s[1] for s in stops])
    arr=np.zeros((h,w,4),np.uint8); arr[...,0],arr[...,1],arr[...,2]=NAVY; arr[...,3]=(a[:,None]*255).astype(np.uint8)
    return Image.fromarray(arr,'RGBA')
def blur(im,box,r=18):
    reg=im.crop(box).filter(ImageFilter.GaussianBlur(r)); im.paste(reg,box[:2]); return im
def load(n):
    im=ImageOps.exif_transpose(Image.open(U+n)).convert('RGB'); return im
P={'front2':'8bace5c8-image.jpg','front1':'1108cc48-image.jpg','trays':'aa7adb58-image.jpg','wide':'4e5ba423-image.jpg','coop':'0ab85019-image.jpg','boxes':'a65cc1cc-image.jpg'}
imgs={k:load(v) for k,v in P.items()}
print({k:v.size for k,v in imgs.items()})
# privacy/brand rules: blur price stickers + flag-design boxes
imgs['coop']=blur(imgs['coop'],(1000,770,1240,820),12)

def cover(im,W,H):
    return ImageOps.fit(im,(W,H),Image.LANCZOS,centering=(0.5,0.5))
os.makedirs('out/reel',exist_ok=True)
W,H=1080,1920; FPS=30; DUR=2.9; N=int(FPS*DUR)
scenes=[('front1','s0'),('trays','s1'),('boxes','s2'),('coop','s3'),('wide','hook')]
clips=[]
for i,(img,m) in enumerate(scenes):
    ov=Image.new('RGBA',(W,H),(0,0,0,0))
    ov.alpha_composite(vgrad(W,420,[(0,.85),(1,0)]),(0,0))
    top=1150 if m!='hook' else 1060
    ov.alpha_composite(vgrad(W,H-top,[(0,0),(.4,.9),(1,.97)]),(0,top))
    d=ImageDraw.Draw(ov)
    gy=1568 if m!='hook' else 1540
    d.rectangle([470,gy,609,gy+1],fill=GOLD)
    ov.alpha_composite(Image.open(f'mat/{m}.png').convert('RGBA'))
    ov.save(f'out/reel/ov{i}.png')
    cover(imgs[img],W*2,H*2).save(f'out/reel/bg{i}.jpg',quality=92)
    z=f"1+0.08*on/{N}" if i%2==0 else f"1.08-0.08*on/{N}"
    out=f'out/reel/c{i}.mp4'
    vf=(f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}[b];"
        f"[1:v]format=rgba,fade=in:st=0.25:d=0.5:alpha=1[t];[b][t]overlay=0:0,format=yuv420p")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'out/reel/bg{i}.jpg','-loop','1','-i',f'out/reel/ov{i}.png',
        '-filter_complex',vf,'-t',str(DUR),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','18',out],check=True)
    clips.append(out)
end=Image.new('RGBA',(W,H),NAVY+(255,)); d=ImageDraw.Draw(end); d.rectangle([440,910,639,911],fill=GOLD)
end.alpha_composite(Image.open('mat/end.png').convert('RGBA')); end.convert('RGB').save('out/reel/end.jpg',quality=95)
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i','out/reel/end.jpg','-vf','format=yuv420p','-t','3.4','-r',str(FPS),
    '-c:v','libx264','-preset','veryfast','-crf','18','out/reel/c_end.mp4'],check=True)
clips.append('out/reel/c_end.mp4')
durs=[DUR]*len(scenes)+[3.4]; XD=0.5
inputs=[]; [inputs.extend(['-i',c]) for c in clips]
fc=''; last='[0:v]'; off=0
for k in range(1,len(clips)):
    off+=durs[k-1]-XD; fc+=f"{last}[{k}:v]xfade=transition=fade:duration={XD}:offset={off:.2f}[v{k}];"; last=f'[v{k}]'
total=sum(durs)-XD*(len(clips)-1)
fc+=f"{last}format=yuv420p[vout]"
music='/home/claude/gazal-social/audio/track3.m4a'
subprocess.run(['ffmpeg','-y','-loglevel','error',*inputs,'-i',music,'-filter_complex',
    fc+f";[{len(clips)}:a]afade=t=in:d=0.6,afade=t=out:st={total-1.3:.2f}:d=1.3,volume=0.8[aout]",
    '-map','[vout]','-map','[aout]','-t',f'{total:.2f}','-c:v','libx264','-preset','veryfast','-crf','20',
    '-c:a','aac','-b:a','128k','-movflags','+faststart','out/gazal-grandbake-visit-reel.mp4'],check=True)
print('reel',total)
# ---- carousel post 1080x1350 ----
PW,PH=1080,1350
im=cover(imgs['trays'],PW,PH).convert('RGBA')
im.alpha_composite(vgrad(PW,300,[(0,.85),(1,0)]),(0,0))
im.alpha_composite(vgrad(PW,710,[(0,0),(.38,.88),(1,.97)]),(0,640))
d=ImageDraw.Draw(im); d.rectangle([30,30,PW-31,PH-31],outline=GOLD,width=2); d.rectangle([470,1166,609,1167],fill=GOLD)
im.alpha_composite(Image.open('mat/post.png').convert('RGBA'))
im.convert('RGB').save('out/gb-carousel-1-cover.jpg',quality=94)
for j,k in enumerate(['front1','wide','coop','boxes'],2):
    cover(imgs[k],PW,PH).save(f'out/gb-carousel-{j}-{k}.jpg',quality=92)
# ---- story ----
st=cover(imgs['front2'],W,H).convert('RGBA')
st.alpha_composite(vgrad(W,420,[(0,.85),(1,0)]),(0,0))
st.alpha_composite(vgrad(W,820,[(0,0),(.35,.9),(1,.97)]),(0,1100))
d=ImageDraw.Draw(st); d.rectangle([30,30,W-31,H-31],outline=GOLD,width=2)
st.alpha_composite(Image.open('mat/story.png').convert('RGBA'))
st.convert('RGB').save('out/gb-story.jpg',quality=94)
