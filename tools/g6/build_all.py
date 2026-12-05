from render import *
from PIL import Image
# crops from showroom for carousel slides
s = Image.open('show02c.jpg'); W, H = s.size
s.crop((int(W*.35), int(H*.18), W, int(H*.38))).save('crop_alu.jpg', quality=94)
s.crop((0, int(H*.5), int(W*.75), int(H*.72))).save('crop_gloves.jpg', quality=94)
s.crop((0, int(H*.62), int(W*.85), int(H*.98))).save('crop_clean.jpg', quality=94)

# 1 restaurant one-order post
dark('g6-01-restaurant-one-order', 'show02c.jpg', 'لأصحاب المطاعم والكافيهات', 'كل مستلزماتك<br>في طلبية وحدة',
     'One order. Everything your kitchen needs.', 'علب، ألمنيوم، أكياس، قفازات، منظفات… بسعر الجملة', pos='center 30%')
# 2 containers post
light('g6-02-food-containers', 'alu.jpg', 'للمطاعم والمطابخ السحابية', 'علب التوصيل… ما تخلص',
      'Takeaway & aluminium containers, always in stock', 'علب ألمنيوم وبلاستيك بكل الأحجام · توريد منتظم بكميات الجملة', ph=560, pos='center 40%')
# 3 kitchen checklist carousel
dark('g6-03-checklist-1', 'show02c.jpg', 'احفظ المنشور 📌 Save this', 'قائمة مطبخك<br>التجاري', 'The commercial kitchen checklist',
     'كل اللي يحتاجه مطبخك… من مورد واحد · اسحب ←', pos='center 30%')
listslide('g6-03-checklist-2', '2/5', 'crop_alu.jpg', 'التغليف والتوصيل', 'Packaging & delivery',
          [('علب ألمنيوم بكل الأحجام', 'Aluminium containers'), ('علب بلاستيك للتوصيل والميكروويف', 'Plastic takeaway & microwave boxes'), ('قصدير ونايلون شفاف للأكل', 'Foil & cling film')])
listslide('g6-03-checklist-3', '3/5', 'crop_gloves.jpg', 'النظافة والسلامة', 'Hygiene & safety',
          [('قفازات للمطابخ والعيادات', 'Kitchen & medical gloves'), ('كمامات', 'Face masks'), ('أكياس قمامة بكل الأحجام', 'Garbage bags, all sizes')])
listslide('g6-03-checklist-4', '4/5', 'crop_clean.jpg', 'التنظيف والمناديل', 'Cleaning & tissues',
          [('منظفات وسوائل غسيل', 'Detergents & cleaners'), ('كلينكس ومناديل بأنواعها', 'Tissues of all types'), ('أكياس تعبئة للمكسرات والأغذية', 'Food & nuts packing bags')])
contact('g6-03-checklist-5', 'كلها في<br>طلبية وحدة', 'One supplier · One order · One delivery', 'بسعر الجملة · منذ 1988')
# 4 households
light('g6-04-households', 'tissue.jpg', 'للبيوت والعائلات · For households', 'سعر التاجر… لبيتك',
      'Trader prices for your home', 'كلينكس، أكياس، منظفات وتمر… بالكمية اللي تباها', ph=540, pos='center 35%')
# 5 golden plates (white style with reflection)
light('g6-05-golden-plates', 'kunafa_oval.jpg', 'لأصحاب المخابز ومحلات الحلويات', 'نفس الحلى… بشكل أفخم',
      'Golden display plates that lift your product', 'صحون ذهبية بأشكال وأحجام مختلفة · بتكلفة بسيطة على مشروعك', ph=500, reflect=True, cls='white')
# 6 choose-a-plate carousel
light('g6-06-plates-1', 'baklava_oval.jpg', 'دليل سريع · Quick guide', 'كيف تختار<br>صحن العرض؟', 'How to choose the right display plate',
      'الحجم · الشكل · اللون — اسحب ←', ph=520, pos='center 45%', cls='white')
listslide('g6-06-plates-2', '2/5', 'baklava_round.jpg', 'الصحن الدائري', 'Round plates',
          [('للتشكيلات والبقلاوة', 'For mixed trays & baklava'), ('يعطي إحساس الضيافة والكرم', 'A generous, hospitable look'), ('أحجام متعددة', 'Multiple sizes')], cls='cream')
listslide('g6-06-plates-3', '3/5', 'kunafa_oval.jpg', 'الصحن البيضاوي', 'Oval plates',
          [('للكنافة والقطع المصفوفة', 'For kunafa & rows of pieces'), ('أنيق على الطاولات والبوفيهات', 'Elegant on tables & buffets'), ('حافة ذهبية مزخرفة', 'Decorated gold rim')], cls='cream')
listslide('g6-06-plates-4', '4/5', 'cupcakes.jpg', 'الصواني المستطيلة', 'Rectangular trays',
          [('للكب كيك والشوكولاتة', 'For cupcakes & chocolates'), ('ترتيب منظم يبيّن الكمية', 'Neat rows that show quantity'), ('مثالية للطلبات والهدايا', 'Ideal for orders & gifts')], cls='cream')
contact('g6-06-plates-5', 'كل الخيارات<br>عندنا', 'Every shape & size — wholesale', 'صحون ذهبية وعلب كريستال شفافة وذهبية')
# 7 dates pack sizes
dark('g6-07-date-sizes', 'raw-tray.jpg', 'كل الأصناف · All varieties', 'من ربع كيلو<br>لين 5 كيلو',
     '250 g · 500 g · 3 kg · 5 kg', 'للبيت والضيافة والمحلات والتجار · بسعر الجملة', pos='center 40%')
# 8 corporate dates carousel
dark('g6-08-corp-1', 'raw-open_dates_c.jpg', 'لمدراء المكاتب والمشتريات', 'تمر ضيافة<br>شركتك', 'Dates for corporate hospitality',
     'دليل الاختيار من الغزال · منذ 1988 · اسحب ←', pos='center 55%')
listslide('g6-08-corp-2', '2/4', 'raw-tray.jpg', 'اختر حسب المناسبة', 'Pick by occasion',
          [('الاجتماعات اليومية: سكري وخلاص', 'Daily meetings: Sukkary & Khalas'), ('كبار الضيوف: عجوة ومجدول', 'VIP guests: Ajwa & Medjool'), ('الهدايا: تمر محشي بالمكسرات', 'Gifts: nut-stuffed dates')])
listslide('g6-08-corp-3', '3/4', 'raw-box_c.jpg', 'التعبئة والكمية', 'Packing & quantity',
          [('أوزان: ربع، نص، 3 و5 كيلو', '250 g, 500 g, 3 kg & 5 kg'), ('علب هدايا فاخرة على الطلب', 'Premium gift boxes on request'), ('أو نعبّي صناديقكم الخاصة', 'Or we fill your own branded boxes')])
contact('g6-08-corp-4', 'نجهّزها<br>لكم', 'Tell us the occasion — we prepare it', 'للشركات والدوائر الحكومية والمناسبات')
# 9 one supplier collage
b = ('<div class="frame"></div>' + brand() +
     '<div style="position:absolute;top:200px;left:80px;right:80px;height:560px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px">'
     + ''.join(f'<div style="border-radius:22px;border:3px solid #C9A24A;background:url({p}) center/cover;position:relative"><span class="pill gold" style="position:absolute;bottom:16px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:24px">{t}</span></div>'
               for p, t in [('raw-tray.jpg', 'تمور · Dates'), ('baklava_oval.jpg', 'صحون · Plates'), ('show02c.jpg', 'مستلزمات · Supplies')]) +
     '</div><div class="bot"><span class="pill dk">مورد واحد · One supplier</span><h1 style="font-size:70px">ليش 3 موردين؟</h1>'
     '<div class="en">One order · One price · One delivery</div><div class="sub">تمورك وصحونك ومستلزماتك… في طلبية وحدة منذ 1988</div><div class="line" style="margin:20px auto"></div>' + footer() + '</div>')
page('g6-09-one-supplier', b, 'cream')
# story versions (1080x1920) for re-share
dark('g6-s1-restaurant-story', 'show02c.jpg', 'لأصحاب المطاعم · Restaurants', 'كل مستلزماتك<br>في طلبية وحدة', 'One order. Everything you need.',
     'اضغط ستيكر الواتساب واطلب الآن 👇', pos='center 30%', w=1080, h=1920)
dark('g6-s2-plates-story', 'baklava_oval.jpg', 'لأصحاب المخابز · Bakeries', 'نفس الحلى…<br>بشكل أفخم', 'Golden display plates',
     'اضغط ستيكر الواتساب واطلب الآن 👇', pos='center 40%', w=1080, h=1920)
print('done')
