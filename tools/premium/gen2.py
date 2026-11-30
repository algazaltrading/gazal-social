post = '''<div class="brand" style="left:0;top:62px;width:1080px;font-size:58px;line-height:70px">الغزال</div>
<div class="bs" style="left:0;top:134px;width:1080px;font-size:20px;line-height:28px">مؤسسة الغزال التجارية · منذ 1988</div>
<div class="pill" style="left:390px;top:810px;width:300px;height:54px"></div>
<div class="chip" style="left:390px;top:818px;width:300px;font-size:24px;line-height:36px">جودة وسعر الجملة</div>
<div class="h1" style="left:0;top:880px;width:1080px;font-size:104px;line-height:130px">تمر مجدول فاخر</div>
<div class="h2" style="left:0;top:1018px;width:1080px;font-size:30px;line-height:42px">حبات كبيرة وطرية · عبوات 5 كيلو</div>
<div class="h2" style="left:0;top:1104px;width:1080px;font-size:24px;line-height:36px">توريد للفنادق والمطاعم والمخابز والشركات في جميع الإمارات</div>
<div class="lbl" style="left:560px;top:1176px;width:420px;font-size:20px;line-height:28px">للتعاون التجاري والطلبات الكبيرة</div>
<div class="num" style="left:560px;top:1206px;width:420px;font-size:30px;line-height:40px">+971 50 888 6421</div>
<div class="lbl" style="left:100px;top:1176px;width:420px;font-size:20px;line-height:28px">واتساب وهاتف</div>
<div class="num" style="left:100px;top:1206px;width:420px;font-size:30px;line-height:40px">+971 6 743 6024</div>
<div class="sm" style="left:0;top:1268px;width:1080px;font-size:19px;line-height:26px">@algazaltradingestllc · alghazaltrading@gmail.com</div>'''
story = '''<div class="brand" style="left:0;top:96px;width:1080px;font-size:64px;line-height:78px">الغزال</div>
<div class="bs" style="left:0;top:176px;width:1080px;font-size:22px;line-height:30px">مؤسسة الغزال التجارية · منذ 1988</div>
<div class="h1" style="left:0;top:930px;width:1080px;font-size:74px;line-height:100px">من مستودعنا إلى مشروعك</div>
<div class="h2" style="left:0;top:1080px;width:1080px;font-size:32px;line-height:46px">تجهيز وتغليف الطلبيات وتوصيلها داخل الإمارات</div>
<div class="h2" style="left:0;top:1140px;width:1080px;font-size:26px;line-height:38px">التزام بالمواعيد · جودة ثابتة · كميات الجملة</div>
<div class="lbl" style="left:560px;top:1700px;width:420px;font-size:22px;line-height:30px">للتعاون التجاري والطلبات الكبيرة</div>
<div class="num" style="left:560px;top:1734px;width:420px;font-size:32px;line-height:42px">+971 50 888 6421</div>
<div class="lbl" style="left:100px;top:1700px;width:420px;font-size:22px;line-height:30px">واتساب وهاتف</div>
<div class="num" style="left:100px;top:1734px;width:420px;font-size:32px;line-height:42px">+971 6 743 6024</div>
<div class="sm" style="left:0;top:1812px;width:1080px;font-size:21px;line-height:28px">@algazaltradingestllc · alghazaltrading@gmail.com</div>'''
scenes=[('تمر مجدول فاخر','بكميات الجملة للفنادق والشركات'),('فرز وتعبئة بعناية','جودة تراها في كل حبة'),('رولات تغليف شفافة','لتغليف آمن لبضائعكم وطلبياتكم'),('طلبياتكم جاهزة للتسليم','تجهيز احترافي قبل خروجها'),('توصيل داخل الإمارات','للشركات والطلبات الكبيرة')]
def scene(t1,t2): return f'''<div class="brand" style="left:0;top:96px;width:1080px;font-size:60px;line-height:74px">الغزال</div>
<div class="bs" style="left:0;top:172px;width:1080px;font-size:21px;line-height:30px">مؤسسة الغزال التجارية · منذ 1988</div>
<div class="h1" style="left:0;top:1440px;width:1080px;font-size:80px;line-height:106px">{t1}</div>
<div class="h2" style="left:0;top:1596px;width:1080px;font-size:36px;line-height:50px">{t2}</div>
<div class="sm" style="left:0;top:1800px;width:1080px;font-size:24px;line-height:32px">@algazaltradingestllc</div>'''
end='''<div class="brand" style="left:0;top:560px;width:1080px;font-size:150px;line-height:180px">الغزال</div>
<div class="h1" style="left:0;top:750px;width:1080px;font-size:54px;line-height:70px">مؤسسة الغزال التجارية</div>
<div class="h2" style="left:0;top:830px;width:1080px;font-size:32px;line-height:44px">في خدمة التجار منذ 1988</div>
<div class="lbl" style="left:0;top:970px;width:1080px;font-size:32px;line-height:44px">للتعاون التجاري والطلبات الكبيرة</div>
<div class="num" style="left:0;top:1020px;width:1080px;font-size:56px;line-height:70px">+971 50 888 6421</div>
<div class="lbl" style="left:0;top:1130px;width:1080px;font-size:30px;line-height:42px">واتساب وهاتف</div>
<div class="num" style="left:0;top:1176px;width:1080px;font-size:46px;line-height:60px">+971 6 743 6024</div>
<div class="h2" style="left:0;top:1300px;width:1080px;font-size:30px;line-height:42px">عجمان · الصناعية 2</div>
<div class="sm" style="left:0;top:1370px;width:1080px;font-size:30px;line-height:40px">@algazaltradingestllc</div>'''
css='''*{margin:0;padding:0;box-sizing:border-box}
.page{position:relative;overflow:hidden}.k{background:#000000}.w{background:#FFFFFF}.n{background:#0A1A30}
.shade{position:absolute;left:0;width:1080px}.frame{position:absolute;border:1.5px solid #C9A24A}.gold{position:absolute;background:#C9A24A}
.brand{position:absolute;font-family:"el-messiri",sans-serif;font-weight:700;color:#D9B45E;text-align:center;direction:rtl}
.h1{position:absolute;font-family:"el-messiri",sans-serif;font-weight:700;color:#FFFFFF;text-align:center;direction:rtl}
.bs,.h2{position:absolute;font-family:"ibm-plex-arabic",sans-serif;font-weight:500;color:#F3E9D2;text-align:center;direction:rtl}
.pill{position:absolute;background:#C9A24A;border-radius:27px}
.chip{position:absolute;font-family:"ibm-plex-arabic",sans-serif;font-weight:600;color:#0A1A30;text-align:center;direction:rtl}
.lbl{position:absolute;font-family:"ibm-plex-arabic",sans-serif;font-weight:500;color:#D9B45E;text-align:center;direction:rtl}
.num{position:absolute;font-family:"ibm-plex-arabic",sans-serif;font-weight:600;color:#FFFFFF;text-align:center;direction:ltr}
.sm{position:absolute;font-family:"ibm-plex-arabic",sans-serif;font-weight:500;color:#B9C3D3;text-align:center;direction:ltr}'''
def page(cls,h,body): return f'<div class="page {cls}" data-canvas-width="1080" data-canvas-height="{h}" style="width:1080px;height:{h}px">\n{body}\n</div>'
pages=[page('k',1350,post),page('w',1350,post),page('k',1920,story),page('w',1920,story)]
for t1,t2 in scenes:
    pages+= [page('k',1920,scene(t1,t2)),page('w',1920,scene(t1,t2))]
pages+=[page('k',1920,end),page('w',1920,end)]
html=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="hz:slide-selector" content=".page"><meta name="hz:canvas-width" content="1080"><meta name="hz:canvas-height" content="1920"><link rel="stylesheet" href="https://use.typekit.net/dem3gse.css"><style>{css}</style></head><body>
'''+'\n'.join(pages)+'\n</body></html>'
open('mattes2.html','w').write(html); print(len(html.encode()))
