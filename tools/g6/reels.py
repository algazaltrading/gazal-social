from render import *
import subprocess
def scene(name, photo, title, en, pos='center'):
    b=(f'<div class="bg" style="background-image:url({photo});background-position:{pos}"></div><div class="shade"></div><div class="frame"></div>{brand()}'
       f'<div class="bot" style="bottom:300px"><h1 style="font-size:96px">{title}</h1><div class="en" style="font-size:44px">{en}</div></div>')
    return page(name,b,'navy',1080,1920)
def end(name, title, en):
    b=(f'<div class="frame"></div>{brand()}<div style="position:absolute;top:50%;transform:translateY(-45%);left:70px;right:70px;text-align:center;zoom:1.45">'
       f'<span class="pill gold">اطلب عرض سعر · Request a quote</span><h1 style="font-size:70px">{title}</h1><div class="en">{en}</div><div class="line"></div>{footer()}</div>')
    return page(name,b,'navy',1080,1920)
def reel(out, frames, music):
    FPS=30; DUR=2.6; XD=0.45; clips=[]
    for i,f in enumerate(frames):
        d = 3.6 if i==len(frames)-1 else DUR; N=int(FPS*d)
        z = f"1+0.07*on/{N}" if i%2==0 else f"1.07-0.07*on/{N}"
        if i==len(frames)-1: z="1"
        c=f'/tmp/rc{i}.mp4'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f,'-vf',
            f"scale=2160:3840,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s=1080x1920:fps={FPS},format=yuv420p",
            '-t',str(d),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','18',c],check=True); clips.append((c,d))
    inp=[]; [inp.extend(['-i',c]) for c,_ in clips]
    fc=''; last='[0:v]'; off=0
    for k in range(1,len(clips)):
        off+=clips[k-1][1]-XD; fc+=f"{last}[{k}:v]xfade=transition=fade:duration={XD}:offset={off:.2f}[v{k}];"; last=f'[v{k}]'
    total=sum(d for _,d in clips)-XD*(len(clips)-1)
    subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-i',music,'-filter_complex',
        fc+f"{last}format=yuv420p[vo];[{len(clips)}:a]afade=t=in:d=0.5,afade=t=out:st={total-1.2:.2f}:d=1.2,volume=0.8[ao]",
        '-map','[vo]','-map','[ao]','-t',f'{total:.2f}','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)
    print(out,total)
M='/home/claude/gazal-social/audio/'
r1=[scene('r1a','show02c.jpg','عندك مطعم؟','Own a restaurant?','center 30%'),
    scene('r1b','alu.jpg','علب الألمنيوم','Aluminium containers'),
    scene('r1c','crop_alu.jpg','علب التوصيل','Takeaway boxes'),
    scene('r1d','crop_gloves.jpg','قفازات وأكياس','Gloves & bags'),
    scene('r1e','tissue.jpg','مناديل ومنظفات','Tissues & cleaners'),
    end('r1f','كلها في<br>طلبية وحدة','One supplier · Wholesale prices')]
reel('out/g6-r1-restaurant-one-order.mp4', r1, M+'track1.m4a')
r2=[scene('r2a','baklava_oval.jpg','العرض يبيع<br>قبل الطعم','Presentation sells first'),
    scene('r2b','kunafa_oval.jpg','صحون بيضاوية','Oval golden plates'),
    scene('r2c','fingers_round.jpg','صحون دائرية','Round golden plates'),
    scene('r2d','cupcakes.jpg','صواني مستطيلة','Rectangular trays'),
    scene('r2e','truffles.jpg','للشوكولاتة والهدايا','For chocolates & gifts'),
    end('r2f','صحون الغزال<br>الذهبية','Golden display plates · Wholesale')]
reel('out/g6-r2-golden-plates.mp4', r2, M+'track3.m4a')
