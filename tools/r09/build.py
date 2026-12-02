import numpy as np, subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
R='/home/claude/gazal-social/'; W,H=1080,1920; FPS=30
NAVY=(10,26,48); GOLD=(201,162,74); GOLD2=(217,180,94); CREAM=(243,233,210)
def font(f,s,wght=None):
    ft=ImageFont.truetype(f,s,layout_engine=ImageFont.Layout.RAQM)
    if wght:
        try: ft.set_variation_by_axes([wght])
        except Exception: pass
    return ft
HEAD=lambda s: font('messiri.ttf',s,700)
BODY=lambda s: font('IBMPlexSansArabic-Medium.ttf',s)
SEMI=lambda s: font('IBMPlexSansArabic-SemiBold.ttf',s)
def vgrad(w,h,stops):
    ys=np.linspace(0,1,h); a=np.interp(ys,[s[0] for s in stops],[s[1] for s in stops])
    arr=np.zeros((h,w,4),np.uint8); arr[...,:3]=NAVY; arr[...,3]=(a[:,None]*255).astype(np.uint8)
    return Image.fromarray(arr,'RGBA')
def ctext(d,y,t,f,fill,ltr=False):
    d.text((W/2,y),t,font=f,fill=fill,anchor='mm',direction='ltr' if ltr else 'rtl',language=None if ltr else 'ar')
def pair(d,y,label,num,fl,fn,cl,cn):
    lw=d.textlength(label,font=fl,direction='rtl',language='ar'); nw=d.textlength(num,font=fn,direction='ltr'); g=22; x0=(W-(lw+g+nw))/2
    d.text((x0,y),num,font=fn,fill=cn,anchor='lm',direction='ltr')
    d.text((x0+nw+g,y),label,font=fl,fill=cl,anchor='lm',direction='rtl',language='ar')
def overlay(title,sub,hook=False):
    ov=Image.new('RGBA',(W,H),(0,0,0,0))
    ov.alpha_composite(vgrad(W,430,[(0,.88),(1,0)]),(0,0))
    top=1020 if hook else 1180
    ov.alpha_composite(vgrad(W,H-top,[(0,0),(.4,.9),(1,.97)]),(0,top))
    d=ImageDraw.Draw(ov)
    d.rectangle([30,30,W-31,H-31],outline=GOLD,width=2)
    ctext(d,128,'الغزال',HEAD(64),GOLD2)
    ctext(d,196,'مؤسسة الغزال التجارية • منذ 1988',BODY(28),CREAM)
    if hook:
        ctext(d,1395,title[0],HEAD(104),(255,255,255))
        ctext(d,1525,title[1],HEAD(104),GOLD2)
        d.rectangle([440,1612,639,1613],fill=GOLD)
        ctext(d,1680,sub,SEMI(40),CREAM)
    else:
        ctext(d,1500,title,HEAD(84),(255,255,255))
        d.rectangle([470,1580,609,1581],fill=GOLD)
        ctext(d,1645,sub,BODY(38),CREAM)
    ctext(d,1835,'@algazaltradingestllc',BODY(26),(200,200,200),True)
    return ov
S=[('raw-open_dates_c.jpg',(('مورد واحد','يكفّي محلك'),'تمور فاخرة • صحون ذهبية • تغليف'),True,(0.5,0.85)),
   ('raw-box_c.jpg',('تمور فاخرة بالجملة','مجدول • عجوة • سكري • صفاوي'),False,(0.5,0.4)),
   ('gb',('صحون ذهبية تبيّن بضاعتك','عرض فاخر بتكلفة بسيطة'),False,(0.5,0.5)),
   ('raw-film3.jpg',('رولات تغليف شفافة','آمنة للأغذية وبكميات الجملة'),False,(0.5,0.5)),
   ('raw-pallet1.jpg',('طلبيتك تتجهز بعناية','فرز وتغليف قبل التسليم'),False,(0.5,0.5)),
   ('raw-van_c.jpg',('توصيل لكل الإمارات','التزام بالمواعيد منذ 1988'),False,(0.5,0.6))]
os.makedirs('out',exist_ok=True)
D=[2.6,2.2,2.2,2.2,2.2,2.2]; clips=[]
for i,(img,(t,s),hook,c) in enumerate(S):
    p=R+'images/clients/grand-bake/gb-carousel-5-boxes.jpg' if img=='gb' else R+'images/team/'+img
    bg=ImageOps.fit(ImageOps.exif_transpose(Image.open(p)).convert('RGB'),(W*2,H*2),Image.LANCZOS,centering=c)
    bg.save(f'out/bg{i}.jpg',quality=92); overlay(t,s,hook).save(f'out/ov{i}.png')
    N=int(FPS*D[i]); z=(f"1.12-0.12*on/{N}" if hook else (f"1+0.07*on/{N}" if i%2 else f"1.07-0.07*on/{N}"))
    # hook text visible from frame 0 (no fade) to cut skip rate; others quick fade
    tf='format=rgba' if hook else 'format=rgba,fade=in:st=0.1:d=0.3:alpha=1'
    vf=(f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={N}:s={W}x{H}:fps={FPS}[b];"
        f"[1:v]{tf}[t];[b][t]overlay=0:0,format=yuv420p")
    o=f'out/c{i}.mp4'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',f'out/bg{i}.jpg','-loop','1','-i',f'out/ov{i}.png','-filter_complex',vf,
        '-t',str(D[i]),'-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','18',o],check=True); clips.append(o)
end=Image.new('RGBA',(W,H),NAVY+(255,)); d=ImageDraw.Draw(end)
d.rectangle([30,30,W-31,H-31],outline=GOLD,width=2)
ctext(d,700,'الغزال',HEAD(150),GOLD2); ctext(d,830,'مؤسسة الغزال التجارية • منذ 1988',BODY(36),CREAM)
d.rectangle([440,920,639,921],fill=GOLD)
ctext(d,1040,'اطلب عرض سعر لطلبيتك',HEAD(72),(255,255,255))
pair(d,1150,'واتساب','+971 6 743 6024',SEMI(44),SEMI(46),GOLD2,GOLD2)
pair(d,1230,'للتعاون التجاري','+971 50 888 6421',BODY(36),BODY(38),CREAM,CREAM)
ctext(d,1330,'عجمان • توريد لكل الإمارات',BODY(34),CREAM)
ctext(d,1835,'@algazaltradingestllc',BODY(26),(200,200,200),True)
end.convert('RGB').save('out/end.jpg',quality=95)
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i','out/end.jpg','-vf','format=yuv420p','-t','3.0','-r',str(FPS),'-c:v','libx264','-preset','veryfast','-crf','18','out/c_end.mp4'],check=True)
clips.append('out/c_end.mp4'); durs=D+[3.0]; XD=0.35
inp=[]; [inp.extend(['-i',c]) for c in clips]; fc=''; last='[0:v]'; off=0
for k in range(1,len(clips)):
    off+=durs[k-1]-XD; fc+=f"{last}[{k}:v]xfade=transition=fade:duration={XD}:offset={off:.2f}[v{k}];"; last=f'[v{k}]'
tot=sum(durs)-XD*(len(clips)-1)
subprocess.run(['ffmpeg','-y','-loglevel','error',*inp,'-i',R+'audio/track2.m4a','-filter_complex',
    fc+f"{last}format=yuv420p[vout];[{len(clips)}:a]afade=t=in:d=0.3,afade=t=out:st={tot-1.2:.2f}:d=1.2,volume=0.8[aout]",
    '-map','[vout]','-map','[aout]','-t',f'{tot:.2f}','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','128k','-movflags','+faststart','r09-one-supplier.mp4'],check=True)
print(tot)
