import re
src=open('/home/claude/gazal-social/tools/premium/gen2.py').read()
css=re.search(r"css='''(.*?)'''",src,re.S).group(1)
def scene(t1,t2): return f'''<div class="brand" style="left:0;top:96px;width:1080px;font-size:60px;line-height:74px">الغزال</div>
<div class="bs" style="left:0;top:172px;width:1080px;font-size:21px;line-height:30px">مؤسسة الغزال التجارية · منذ 1988</div>
<div class="h1" style="left:0;top:1440px;width:1080px;font-size:76px;line-height:104px">{t1}</div>
<div class="h2" style="left:0;top:1596px;width:1080px;font-size:36px;line-height:50px">{t2}</div>
<div class="sm" style="left:0;top:1800px;width:1080px;font-size:24px;line-height:32px">@algazaltradingestllc × @grandbakesp</div>'''
scenes=[('زيارة لعملائنا في جراند بيك','فرع الحميدية · عجمان'),
('حلوياتهم تنعرض على صحون الغزال','صحون وصواني ذهبية بكل المقاسات'),
('وعلب بلاستيك آمنة للأغذية','تغليف يحفظ المنتج ويبيّن جودته'),
('توريد دوري بنفس المعايير','التزام مع عملائنا منذ 1988')]
end='''<div class="h2" style="left:0;top:470px;width:1080px;font-size:40px;line-height:56px">شكراً جراند بيك على ثقتكم</div>
<div class="brand" style="left:0;top:560px;width:1080px;font-size:150px;line-height:180px">الغزال</div>
<div class="h1" style="left:0;top:750px;width:1080px;font-size:54px;line-height:70px">مؤسسة الغزال التجارية</div>
<div class="h2" style="left:0;top:830px;width:1080px;font-size:32px;line-height:44px">صحون ذهبية · تغليف غذائي · تمور فاخرة</div>
<div class="lbl" style="left:0;top:970px;width:1080px;font-size:32px;line-height:44px">للتعاون التجاري والطلبات الكبيرة</div>
<div class="num" style="left:0;top:1020px;width:1080px;font-size:56px;line-height:70px">+971 50 888 6421</div>
<div class="lbl" style="left:0;top:1130px;width:1080px;font-size:30px;line-height:42px">واتساب وهاتف</div>
<div class="num" style="left:0;top:1176px;width:1080px;font-size:46px;line-height:60px">+971 6 743 6024</div>
<div class="h2" style="left:0;top:1300px;width:1080px;font-size:30px;line-height:42px">عجمان · الصناعية 2</div>
<div class="sm" style="left:0;top:1370px;width:1080px;font-size:30px;line-height:40px">@algazaltradingestllc</div>'''
post='''<div class="brand" style="left:0;top:62px;width:1080px;font-size:58px;line-height:70px">الغزال</div>
<div class="bs" style="left:0;top:134px;width:1080px;font-size:20px;line-height:28px">مؤسسة الغزال التجارية · منذ 1988</div>
<div class="pill" style="left:390px;top:830px;width:300px;height:54px"></div>
<div class="chip" style="left:390px;top:838px;width:300px;font-size:24px;line-height:36px">من زياراتنا لعملائنا</div>
<div class="h1" style="left:0;top:900px;width:1080px;font-size:96px;line-height:124px">جراند بيك × الغزال</div>
<div class="h2" style="left:0;top:1034px;width:1080px;font-size:32px;line-height:44px">حلويات تنعرض على صحوننا الذهبية</div>
<div class="h2" style="left:0;top:1092px;width:1080px;font-size:24px;line-height:36px">صحون ذهبية وعلب بلاستيك آمنة للأغذية · توريد دوري بنفس المعايير</div>
<div class="lbl" style="left:560px;top:1176px;width:420px;font-size:20px;line-height:28px">للتعاون التجاري والطلبات الكبيرة</div>
<div class="num" style="left:560px;top:1206px;width:420px;font-size:30px;line-height:40px">+971 50 888 6421</div>
<div class="lbl" style="left:100px;top:1176px;width:420px;font-size:20px;line-height:28px">واتساب وهاتف</div>
<div class="num" style="left:100px;top:1206px;width:420px;font-size:30px;line-height:40px">+971 6 743 6024</div>
<div class="sm" style="left:0;top:1268px;width:1080px;font-size:19px;line-height:26px">@algazaltradingestllc · @grandbakesp</div>'''
story='''<div class="brand" style="left:0;top:96px;width:1080px;font-size:64px;line-height:78px">الغزال</div>
<div class="bs" style="left:0;top:176px;width:1080px;font-size:22px;line-height:30px">مؤسسة الغزال التجارية · منذ 1988</div>
<div class="pill" style="left:340px;top:1310px;width:400px;height:58px"></div>
<div class="chip" style="left:340px;top:1320px;width:400px;font-size:26px;line-height:38px">زيارة اليوم</div>
<div class="h1" style="left:0;top:1390px;width:1080px;font-size:80px;line-height:106px">في ضيافة جراند بيك</div>
<div class="h2" style="left:0;top:1510px;width:1080px;font-size:34px;line-height:48px">فرع الحميدية · بجانب تعاونية عجمان</div>
<div class="h2" style="left:0;top:1570px;width:1080px;font-size:28px;line-height:40px">حلوياتهم على صحون الغزال الذهبية</div>
<div class="lbl" style="left:0;top:1720px;width:1080px;font-size:26px;line-height:36px">اضغط الرابط لموقع الفرع</div>
<div class="sm" style="left:0;top:1800px;width:1080px;font-size:24px;line-height:32px">@grandbakesp · @algazaltradingestllc</div>'''
def page(cls,h,body): return f'<div class="page {cls}" data-canvas-width="1080" data-canvas-height="{h}" style="width:1080px;height:{h}px">\n{body}\n</div>'
order=[(1920,scene(*s)) for s in scenes]+[(1920,end),(1350,post),(1920,story)]
pages=[]
for h,b in order: pages+=[page('k',h,b),page('w',h,b)]
html=f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="hz:slide-selector" content=".page"><meta name="hz:canvas-width" content="1080"><meta name="hz:canvas-height" content="1920"><link rel="stylesheet" href="https://use.typekit.net/dem3gse.css"><style>{css}</style></head><body>
'''+'\n'.join(pages)+'\n</body></html>'
open('mattes.html','w').write(html); print(len(html.encode()), len(pages))
