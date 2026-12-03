# Builds articles.json: five Europe blog articles in Arabic and English (no prices) for arcadia-tour.com.
import json, sys, urllib.parse as up
sys.stdout.reconfigure(encoding='utf-8')
IMG = 'https://arcadia-tour.com/wp-content/uploads/2026/12/arcadia-europe-'
S = 'https://arcadia-tour.com/'
A = {'cz': S + 'السياحة-في-التشيك/', 'czp': S + 'السياحة-في-التشيك/برامج-سياحية-في-التشيك/', 'at': S + 'السياحة-في-النمسا/', 'eu': S + 'رحلات-اوروبا/',
     'plcz': S + 'رحلات-اوروبا/بولندا-والتشيك/', 'czat': S + 'رحلات-اوروبا/التشيك-والنمسا/', 'all3': S + 'رحلات-اوروبا/بولندا-التشيك-النمسا/',
     'drv': S + 'سيارة-مع-سائق-في-اوروبا/', 'pl': S + 'السياحة-في-بولندا/', 'offers': S + 'offers-bookings/',
     'prague': S + 'prague-family-guide/', 'trips': S + 'prague-day-trips/', 'vienna': S + 'vienna-family-guide/', 'hall': S + 'hallstatt-salzburg-from-vienna/', 'route': S + 'poland-czech-austria-route/'}
E = {'cz': S + 'en/tourism-in-czech-republic/', 'czp': S + 'en/tourism-in-czech-republic/czech-republic-tour-programmes/', 'at': S + 'en/tourism-in-austria/', 'eu': S + 'en/europe-multi-country-trips/',
     'plcz': S + 'en/europe-multi-country-trips/poland-and-czech-republic/', 'czat': S + 'en/europe-multi-country-trips/czech-republic-and-austria/', 'all3': S + 'en/europe-multi-country-trips/poland-czech-republic-austria/',
     'drv': S + 'en/private-driver-in-europe/', 'pl': S + 'en/tourism-in-poland/', 'offers': S + 'en/offers-and-reservations-en/',
     'prague': S + 'en/prague-for-families/', 'trips': S + 'en/day-trips-from-prague/', 'vienna': S + 'en/vienna-for-families/', 'hall': S + 'en/hallstatt-and-salzburg-from-vienna/', 'route': S + 'en/poland-czech-republic-austria-route/'}
NAVY = '#17324d'
UPDATED = {'ar': 'آخر تحديث: 2 ديسمبر 2026', 'en': 'Last updated: 2 December 2026'}


def fig(name, alt):
    return f'<figure class="wp-block-image size-large"><img src="{IMG}{name}.jpg" alt="{alt}" loading="lazy" style="width:100%;height:auto;max-height:430px;object-fit:cover;border-radius:12px"></figure>'


def table(head, rows, lang):
    al = 'right' if lang == 'ar' else 'left'
    th = ''.join(f'<th style="padding:10px;border:1px solid #d7e0e8;text-align:{al}">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td style="padding:9px;border:1px solid #d7e0e8;line-height:1.7">{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div style="overflow-x:auto;margin:14px 0"><table style="width:100%;min-width:520px;border-collapse:collapse"><thead><tr style="background:{NAVY};color:#fff">{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def cta(lang, title, text, msg):
    b1, b2, off = ('تواصل عبر واتساب', 'صفحة العروض والحجوزات', A['offers']) if lang == 'ar' else ('Chat on WhatsApp', 'Offers and Reservations', E['offers'])
    return (f'<section style="background:#f3f7fb;border:1px solid #d7e0e8;border-radius:14px;padding:22px;margin:28px 0"><h2 style="margin:0 0 8px;color:{NAVY}">{title}</h2><p style="margin:0 0 13px;line-height:1.8">{text}</p>'
            f'<p style="margin:0"><a href="https://wa.me/77064007561?text={up.quote(msg)}" style="display:inline-block;background:#25D366;color:#fff;padding:12px 22px;border-radius:8px;font-weight:700;text-decoration:none">{b1}</a> '
            f'<a href="{off}" style="display:inline-block;margin-inline-start:8px;padding:12px 22px;border:1px solid {NAVY};border-radius:8px;color:{NAVY};font-weight:700;text-decoration:none">{b2}</a></p></section>')


def faq(lang, qs):
    h = 'أسئلة شائعة' if lang == 'ar' else 'Frequently asked questions'
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qs]}
    return f'<h2>{h}</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in qs), '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>'


ART = {}


def add(key, lang, slug, title, seo, desc, kw, fm, cats, body, qs, cta_args):
    if not (len(seo) <= 65 and len(desc) <= 158):
        print('TOO LONG', key, lang, len(seo), len(desc))
    assert 'arabic-speaking' not in (body + title + desc).lower()
    fh, ld = faq(lang, qs)
    d = 'rtl' if lang == 'ar' else 'ltr'
    content = (f'<!-- arcadia-europe-articles-2026-12 -->\n<article class="arcadia-europe-2026" lang="{lang}" dir="{d}">\n' + body + fh + cta(lang, *cta_args)
               + f'<p style="color:#667;font-size:14px">{UPDATED[lang]}</p>\n</article>\n' + ld)
    ART[f'{key}_{lang}'] = dict(slug=slug, title=title, seo=seo, desc=desc, kw=kw, fm=fm, cats=cats, content=content)


AR_C, EN_C = [21], [267]

# ---------------- 1. Prague for families ----------------
add('prague', 'ar', 'prague-family-guide', 'السياحة في براغ للعوائل: دليل عملي للعائلة الخليجية',
    'السياحة في براغ للعوائل: أين تذهبون وكم يوماً؟ | أركاديا',
    'دليل السياحة في براغ للعوائل: أهم الأماكن، كم يوماً تكفي، أين تسكنون، الأكل الحلال، وأفضل وقت للزيارة، مع سيارة خاصة وسائق يتكلم العربية في الجولات.',
    'السياحة في براغ للعوائل', 'prague-old-town-square', AR_C,
    '<p><strong>براغ</strong> من أسهل العواصم الأوروبية على العائلة: مركزها التاريخي صغير ويُقطع مشياً، أسعارها أقل من غرب أوروبا، وحولها رحلات يوم جميلة لا تحتاج تغيير الفندق. هذا الدليل يجيب عن أسئلة العائلة الخليجية قبل السفر: ماذا نرى، كم يوماً نبقى، أين نسكن، وماذا نأكل.</p>'
    + fig('prague-old-town-square', 'ساحة المدينة القديمة في براغ')
    + '<h2>أهم الأماكن في براغ للعائلة</h2>'
    + ul(['<strong>قلعة براغ:</strong> أكبر مجمع قلاع في العالم، وفيه كاتدرائية سانت فيتوس والزقاق الذهبي. خصصوا له صباحاً كاملاً.',
          '<strong>جسر تشارلز:</strong> الجسر الحجري التاريخي فوق نهر فلتافا. أجمل وقت له الصباح الباكر قبل الزحام.',
          '<strong>ساحة المدينة القديمة والساعة الفلكية:</strong> تتحرك تماثيل الساعة عند رأس كل ساعة، ويحبها الأطفال.',
          '<strong>رحلة القارب في نهر فلتافا:</strong> ساعة هادئة ترون فيها المدينة من الماء.',
          '<strong>تلة بترين:</strong> قطار جبلي صغير وبرج مراقبة ومتاهة مرايا للأطفال.',
          '<strong>حديقة حيوان براغ:</strong> من أفضل حدائق الحيوان في أوروبا، وتحتاج نصف يوم.',
          '<strong>التسوق:</strong> شارع باريجسكا للماركات، ومجمع بالاديوم، وقرية الأوتلت خارج المدينة.'])
    + '<h2>كم يوماً تكفي براغ؟</h2>'
    + table(['المدة', 'ماذا تغطي'], [['3 أيام', 'براغ نفسها: القلعة والجسر والمدينة القديمة والقارب والتسوق'], ['5 إلى 6 أيام', 'براغ مع رحلتي يوم إلى كارلوفي فاري وتشيسكي كروملوف'], ['8 أيام وأكثر', 'براغ مع فيينا أو مع بولندا في رحلة واحدة']], 'ar')
    + f'<p>برنامجنا الأساسي 6 أيام و5 ليالٍ، وتفاصيله يوماً بيوم في <a href="{A["czp"]}">برامج سياحية في التشيك</a>.</p>'
    + '<h2>أين تسكن العائلة في براغ؟</h2>'
    + ul(['<strong>المدينة القديمة (براغ 1):</strong> كل شيء قريب مشياً، وهي الأغلى والأكثر زحاماً.', '<strong>المدينة الجديدة قرب ساحة فاتسلاف:</strong> قريبة من المطاعم الحلال والتسوق، ومناسبة لمعظم العائلات.', '<strong>مالا سترانا تحت القلعة:</strong> هادئة وجميلة، وشوارعها مرصوفة بالحجر فتتعب عربات الأطفال.'])
    + '<p>الشقق الفندقية خيار جيد للعائلات الكبيرة. أخبرونا بعدد الأفراد وأعمار الأطفال ونرشّح لكم ما يناسب ميزانيتكم.</p>'
    + '<h2>الأكل الحلال والصلاة</h2><p>في وسط براغ مطاعم حلال تركية وعربية وهندية، خصوصاً حول ساحة فاتسلاف والمدينة القديمة. في المدينة مصلى في الوسط ومسجد في الضواحي. في رحلات اليوم خارج براغ الخيارات أقل، فيدلّكم السائق على المطاعم المناسبة أو تأخذون وجبة معكم.</p>'
    + '<h2>التنقل داخل براغ وخارجها</h2><p>وسط المدينة يُمشى، والترام والمترو منظمان ورخيصان. لكن مع الأطفال والحقائب، ولرحلات اليوم خارج المدينة، السيارة الخاصة أريح. في جولات أركاديا السائق يتكلم العربية، والسعر يشمل الوقود والمواقف ورسوم الطرق. سائق استقبال المطار يتكلم الإنجليزية.</p>'
    + fig('prague-panorama', 'بانوراما براغ ونهر فلتافا')
    + '<h2>أفضل وقت لزيارة براغ</h2>'
    + ul(['<strong>مايو إلى سبتمبر:</strong> طقس معتدل ونهار طويل، وهو موسم العائلات.', '<strong>أواخر نوفمبر وديسمبر:</strong> أسواق الميلاد في الساحات، مع برد واضح.', '<strong>يناير إلى مارس:</strong> برد وثلج وأسعار أهدأ، ومعه التزلج في منتجع شبيندلروف ملين.', '<strong>أبريل وأكتوبر:</strong> زحام أقل وأجواء لطيفة.'])
    + '<h2>نصائح سريعة</h2>'
    + ul(['العملة هي الكرونة التشيكية وليست اليورو. البطاقات مقبولة في أغلب الأماكن.', 'تجنبوا مكاتب الصرافة في الشوارع السياحية، واسحبوا من صراف بنك معروف.', 'الشوارع القديمة مرصوفة بالحجر، فالأحذية المريحة ضرورية.', 'التشيك ضمن شنغن. مواطنو الإمارات معفون، وبقية الخليجيين يحتاجون تأشيرة شنغن. إصدار التأشيرة ليس ضمن خدماتنا، ونزوّدكم بتأكيدات الحجز التي تدعم الطلب.'])
    + f'<p>اقرأوا أيضاً: <a href="{A["trips"]}">رحلات يوم من براغ</a>، و<a href="{A["cz"]}">السياحة في التشيك</a>، و<a href="{A["czat"]}">برنامج التشيك والنمسا 8 أيام</a>.</p>',
    [('هل براغ مناسبة للعوائل الخليجية؟', 'نعم. المدينة آمنة ومركزها يُمشى، وفيها أنشطة للأطفال ومطاعم حلال في الوسط، ورحلات اليوم منها قصيرة.'),
     ('كم يوماً أحتاج في براغ؟', 'ثلاثة أيام للمدينة نفسها، وخمسة إلى ستة أيام إذا أضفتم كارلوفي فاري وتشيسكي كروملوف.'),
     ('هل اللغة عائق؟', 'الإنجليزية مفهومة في الفنادق والمطاعم السياحية. في جولات أركاديا السائق يتكلم العربية.'),
     ('هل نحتاج سيارة داخل براغ؟', 'وسط المدينة يُمشى، لكن السيارة الخاصة أريح مع الأطفال وللقلعة والتسوق، وضرورية لرحلات اليوم خارج المدينة.')],
    ('رتّبوا رحلة براغ مع أركاديا', 'أرسلوا التاريخ وعدد الأفراد وأعمار الأطفال، ونرسل لكم البرنامج والسعر خلال يوم عمل.', 'مرحباً أركاديا، أريد برنامج براغ للعائلة'))

add('prague', 'en', 'prague-for-families', 'Prague for Families: A Practical Guide for Gulf Travellers',
    'Prague for Families: What to See and How Long | Arcadia',
    'Prague for families: the main sights, how many days you need, where to stay, halal food, and a private car with an Arabic or English speaking driver.',
    'Prague for families', 'prague-old-town-square', EN_C,
    '<p><strong>Prague</strong> is one of the easiest European capitals for a family: the historic centre is compact and walkable, prices are below Western Europe, and the best day trips need no change of hotel. This guide answers what Gulf families ask before they travel: what to see, how long to stay, where to sleep and what to eat.</p>'
    + fig('prague-old-town-square', 'Old Town Square in Prague')
    + '<h2>The main sights for a family</h2>'
    + ul(['<strong>Prague Castle:</strong> the largest castle complex in the world, with St Vitus Cathedral and Golden Lane. Give it a full morning.',
          '<strong>Charles Bridge:</strong> the historic stone bridge over the Vltava. Early morning is the best time, before the crowds.',
          '<strong>Old Town Square and the Astronomical Clock:</strong> the figures move on the hour, and children love it.',
          '<strong>A boat trip on the Vltava:</strong> a calm hour to see the city from the water.',
          '<strong>Petrin Hill:</strong> a funicular, a lookout tower and a mirror maze for children.',
          '<strong>Prague Zoo:</strong> one of the best in Europe; allow half a day.',
          '<strong>Shopping:</strong> Parizska Street for brands, Palladium mall, and the outlet village outside the city.'])
    + '<h2>How many days do you need?</h2>'
    + table(['Length', 'What it covers'], [['3 days', 'Prague itself: the castle, the bridge, the Old Town, the boat and shopping'], ['5 to 6 days', 'Prague with day trips to Karlovy Vary and Cesky Krumlov'], ['8 days or more', 'Prague with Vienna or with Poland in one trip']], 'en')
    + f'<p>Our core programme is 6 days and 5 nights, described day by day in <a href="{E["czp"]}">Czech Republic tour programmes</a>.</p>'
    + '<h2>Where should a family stay?</h2>'
    + ul(['<strong>Old Town (Prague 1):</strong> everything is within walking distance; it is the most expensive and the busiest.', '<strong>New Town near Wenceslas Square:</strong> close to halal restaurants and shopping, and right for most families.', '<strong>Mala Strana below the castle:</strong> quiet and beautiful, but the cobbled streets are hard work with a pushchair.'])
    + '<p>Serviced apartments work well for larger families. Tell us the number of travellers and the children\'s ages and we suggest what fits your budget.</p>'
    + '<h2>Halal food and prayer</h2><p>Central Prague has Turkish, Arab and Indian halal restaurants, mostly around Wenceslas Square and the Old Town. The city has a prayer room in the centre and a mosque in the suburbs. On day trips outside Prague the choice is smaller, so your driver points you to suitable restaurants, or you take food with you.</p>'
    + '<h2>Getting around</h2><p>The centre is walkable, and trams and the metro are well organised and cheap. With children and bags, and for day trips outside the city, a private car is easier. On Arcadia tours you choose an Arabic or English speaking driver, and the price includes fuel, parking and road tolls. Airport transfer drivers speak English.</p>'
    + fig('prague-panorama', 'Prague panorama over the Vltava')
    + '<h2>Best time to visit Prague</h2>'
    + ul(['<strong>May to September:</strong> mild weather and long days, the family season.', '<strong>Late November and December:</strong> Christmas markets in the squares, and real cold.', '<strong>January to March:</strong> cold, snow and calmer prices, with skiing at Spindleruv Mlyn.', '<strong>April and October:</strong> fewer crowds and pleasant weather.'])
    + '<h2>Quick tips</h2>'
    + ul(['The currency is the Czech koruna, not the euro. Cards are accepted almost everywhere.', 'Avoid exchange offices on tourist streets; withdraw from a known bank ATM.', 'The old streets are cobbled, so comfortable shoes matter.', 'The Czech Republic is in Schengen. UAE citizens are exempt; other Gulf citizens need a Schengen visa. Visa issuance is not part of our services; we provide the booking confirmations that support the application.'])
    + f'<p>Read next: <a href="{E["trips"]}">day trips from Prague</a>, <a href="{E["cz"]}">Tourism in the Czech Republic</a> and the <a href="{E["czat"]}">8-day Czech Republic and Austria programme</a>.</p>',
    [('Is Prague suitable for Gulf families?', 'Yes. The city is safe, the centre is walkable, there are activities for children and halal restaurants in the centre, and the day trips are short.'),
     ('How many days do I need in Prague?', 'Three days for the city itself, and five to six if you add Karlovy Vary and Cesky Krumlov.'),
     ('Is language a problem?', 'English is understood in hotels and tourist restaurants. On Arcadia tours you choose an Arabic or English speaking driver.'),
     ('Do we need a car inside Prague?', 'The centre is walkable, but a private car is easier with children and for the castle and shopping, and it is essential for day trips outside the city.')],
    ('Plan your Prague trip with Arcadia', 'Send your dates, the number of travellers and the children\'s ages, and we send the programme and price within one working day.', 'Hello Arcadia, I would like a Prague programme for my family'))

# ---------------- 2. Day trips from Prague ----------------
add('trips', 'ar', 'prague-day-trips', 'رحلات يوم من براغ: كارلوفي فاري وتشيسكي كروملوف ودرسدن',
    'رحلات من براغ: كارلوفي فاري وتشيسكي كروملوف ودرسدن | أركاديا',
    'أفضل رحلات اليوم من براغ بالسيارة الخاصة: كارلوفي فاري وتشيسكي كروملوف ودرسدن وكوتنا هورا والقلاع، مع المسافات ومدة كل رحلة ولمن تناسب.',
    'رحلات من براغ', 'karlovy-vary', AR_C,
    '<p>أجمل ما في التشيك خارج براغ يقع على بعد ساعة إلى ساعتين ونصف بالسيارة، فتزورونه في يوم وتعودون إلى الفندق نفسه. هذه أهم <strong>رحلات اليوم من براغ</strong> مع المسافة ومدة كل رحلة ولمن تناسب، لتختاروا ما يدخل برنامجكم.</p>'
    + table(['الرحلة', 'المسافة من براغ', 'مدة اليوم', 'تناسب'], [
        ['كارلوفي فاري', 'نحو 130 كم', 'نحو 8 ساعات', 'كل العائلة، ومحبي الهدوء'],
        ['تشيسكي كروملوف', 'نحو 175 كم', 'نحو 10 ساعات', 'محبي التصوير والمدن التاريخية'],
        ['درسدن (ألمانيا)', 'نحو 150 كم', 'نحو 10 ساعات', 'من يريد دولة ثانية بالتأشيرة نفسها'],
        ['كوتنا هورا', 'نحو 80 كم', 'نحو 6 إلى 7 ساعات', 'يوم خفيف وقريب'],
        ['قلعتا كارلشتاين وكونوبيشته', 'قريبة من براغ', 'نحو 7 ساعات', 'الأطفال ومحبي القلاع'],
        ['منتجع شبيندلروف ملين', 'نحو 150 كم', 'نحو 10 ساعات', 'الثلج والتزلج من ديسمبر إلى مارس']], 'ar')
    + '<h2>كارلوفي فاري: مدينة الينابيع الحارة</h2>' + fig('karlovy-vary', 'شارع في مدينة كارلوفي فاري')
    + '<p>أشهر رحلة من براغ وأسهلها. تمشون بين الأروقة التاريخية المبنية فوق الينابيع المعدنية، وتتذوقون مياهها من الأكواب الخزفية الخاصة، ثم تصعدون بالقطار الجبلي إلى برج ديانا لإطلالة على المدينة والغابات. وسط المدينة سهل المشي وهادئ ومناسب لكبار السن والأطفال.</p>'
    + '<h2>تشيسكي كروملوف: المدينة التاريخية</h2>' + fig('cesky-krumlov', 'مدينة تشيسكي كروملوف من الأعلى')
    + '<p>مدينة صغيرة مدرجة في قائمة اليونسكو، يلتف حولها نهر فلتافا وتعلوها قلعة وبرج ملون. الطريق أطول، فاليوم يبدأ مبكراً، لكنها أجمل رحلة في التشيك. تمشون في الأزقة الحجرية وتصعدون إلى ساحات القلعة، مع وقت حر للمقاهي والتصوير.</p>'
    + '<h2>درسدن: يوم في ألمانيا</h2><p>تعبرون الحدود إلى ألمانيا بالتأشيرة نفسها. في درسدن المدينة القديمة وكنيسة فراونكيرشه وقصر تسفينغر وضفاف نهر الإلبه، وفي الشتاء سوق ميلاد من أقدم أسواق ألمانيا. خذوا جوازات السفر معكم.</p>'
    + '<h2>رحلات أقرب وأخف</h2>'
    + ul(['<strong>كوتنا هورا:</strong> مدينة الفضة التاريخية وكاتدرائية القديسة باربرا، وتكفيها ساعات قليلة.', '<strong>كارلشتاين وكونوبيشته:</strong> قلعة قوطية على تلة وسط الغابة، ثم قصر بحدائقه. مناسبة للأطفال.', '<strong>شبيندلروف ملين:</strong> منتجع جبلي بتلفريك ومناظر، وفي الشتاء تزلج وتزحلق.'])
    + '<h2>كيف تختارون؟</h2>'
    + ul(['<strong>عندكم يوم واحد:</strong> كارلوفي فاري.', '<strong>عندكم يومان:</strong> كارلوفي فاري وتشيسكي كروملوف، وهما في برنامجنا الأساسي.', '<strong>معكم أطفال صغار:</strong> كارلشتاين أو كوتنا هورا لأن الطريق قصير.', '<strong>تسافرون في الشتاء:</strong> درسدن لسوق الميلاد، أو شبيندلروف ملين للثلج.'])
    + '<h2>لماذا بالسيارة الخاصة؟</h2><p>القطارات والحافلات تصل إلى هذه المدن، لكنها تأخذ وقتاً أطول وتحتاج تبديلاً ومشياً من المحطة. بالسيارة الخاصة تخرجون من باب الفندق وتعودون إليه، وتتوقفون متى شئتم. في جولات أركاديا السائق يتكلم العربية، والسعر يشمل الوقود والمواقف ورسوم الطرق، ولا يشمل تذاكر الدخول والتلفريك.</p>'
    + f'<p>تفاصيل الأيام في <a href="{A["czp"]}">برامج سياحية في التشيك</a>. وإن حجزتم فندقكم بأنفسكم وتريدون السيارة فقط: <a href="{A["drv"]}">سيارة مع سائق في أوروبا</a>. واقرأوا <a href="{A["prague"]}">دليل براغ للعوائل</a>.</p>',
    [('كم تبعد كارلوفي فاري عن براغ؟', 'نحو 130 كم، أي قرابة ساعتين بالسيارة في كل اتجاه. الرحلة كلها نحو 8 ساعات.'),
     ('هل تشيسكي كروملوف تستحق يوماً كاملاً؟', 'نعم. المسافة نحو 175 كم واليوم نحو 10 ساعات، وهي أجمل مدينة صغيرة في التشيك.'),
     ('هل نحتاج تأشيرة أخرى لدرسدن؟', 'لا. ألمانيا والتشيك ضمن شنغن، فالتأشيرة نفسها تكفي. خذوا جوازات السفر معكم.'),
     ('هل يمكن زيارة مدينتين في يوم واحد؟', 'لا ننصح بذلك. كل رحلة تأخذ يوماً كاملاً، والجمع بينهما يحوّل اليوم إلى طريق فقط.')],
    ('أضيفوا رحلات اليوم إلى برنامجكم', 'أرسلوا تاريخ السفر وعدد الأفراد والرحلات التي تعجبكم، ونرسل لكم البرنامج والسعر خلال يوم عمل.', 'مرحباً أركاديا، أريد رحلات يوم من براغ'))

add('trips', 'en', 'day-trips-from-prague', 'Day Trips from Prague: Karlovy Vary, Cesky Krumlov and Dresden',
    'Day Trips from Prague: Karlovy Vary, Cesky Krumlov, Dresden',
    'The best day trips from Prague by private car: Karlovy Vary, Cesky Krumlov, Dresden, Kutna Hora and the castles, with distances and who each one suits.',
    'day trips from Prague', 'karlovy-vary', EN_C,
    '<p>The best of the Czech Republic outside Prague lies one to two and a half hours away by car, so you visit in a day and return to the same hotel. These are the main <strong>day trips from Prague</strong>, with the distance, the length of the day and who each one suits.</p>'
    + table(['Trip', 'Distance from Prague', 'Length of day', 'Best for'], [
        ['Karlovy Vary', 'about 130 km', 'about 8 hours', 'The whole family, and a calm day'],
        ['Cesky Krumlov', 'about 175 km', 'about 10 hours', 'Photography and historic towns'],
        ['Dresden (Germany)', 'about 150 km', 'about 10 hours', 'A second country on the same visa'],
        ['Kutna Hora', 'about 80 km', 'about 6 to 7 hours', 'A light day close to Prague'],
        ['Karlstejn and Konopiste castles', 'close to Prague', 'about 7 hours', 'Children and castle lovers'],
        ['Spindleruv Mlyn resort', 'about 150 km', 'about 10 hours', 'Snow and skiing, December to March']], 'en')
    + '<h2>Karlovy Vary: the town of hot springs</h2>' + fig('karlovy-vary', 'A street in Karlovy Vary')
    + '<p>The best-known and easiest trip from Prague. You walk among the historic colonnades built over the mineral springs, taste the water from the special porcelain cups, then take the funicular up to Diana Tower for the view over the town and forests. The centre is easy to walk and calm, good for grandparents and children.</p>'
    + '<h2>Cesky Krumlov: the historic town</h2>' + fig('cesky-krumlov', 'Cesky Krumlov from above')
    + '<p>A small UNESCO-listed town wrapped by the Vltava, with a castle and a painted tower above it. The road is longer, so the day starts early, but it is the most beautiful trip in the country. You walk the cobbled lanes and climb to the castle courtyards, with free time for cafes and photos.</p>'
    + '<h2>Dresden: a day in Germany</h2><p>You cross into Germany on the same visa. Dresden offers the old town, the Frauenkirche, the Zwinger palace and the banks of the Elbe, and in winter one of the oldest Christmas markets in Germany. Take your passports with you.</p>'
    + '<h2>Closer, lighter trips</h2>'
    + ul(['<strong>Kutna Hora:</strong> the historic silver town and St Barbara\'s Cathedral; a few hours are enough.', '<strong>Karlstejn and Konopiste:</strong> a Gothic castle on a forest hill, then a chateau with gardens. Good with children.', '<strong>Spindleruv Mlyn:</strong> a mountain resort with a cable car and views, and skiing and sledging in winter.'])
    + '<h2>How to choose</h2>'
    + ul(['<strong>One day:</strong> Karlovy Vary.', '<strong>Two days:</strong> Karlovy Vary and Cesky Krumlov, both in our core programme.', '<strong>Small children:</strong> Karlstejn or Kutna Hora, because the drive is short.', '<strong>Winter:</strong> Dresden for the Christmas market, or Spindleruv Mlyn for snow.'])
    + '<h2>Why by private car?</h2><p>Trains and buses reach these towns, but they take longer and involve changes and a walk from the station. By private car you leave from the hotel door and return to it, and stop when you like. On Arcadia tours you choose an Arabic or English speaking driver; the price includes fuel, parking and road tolls, and does not include entrance tickets or cable cars.</p>'
    + f'<p>The day-by-day plan is in <a href="{E["czp"]}">Czech Republic tour programmes</a>. If you booked your own hotel and only need the car: <a href="{E["drv"]}">private driver in Europe</a>. See also <a href="{E["prague"]}">Prague for families</a>.</p>',
    [('How far is Karlovy Vary from Prague?', 'About 130 km, roughly two hours by car each way. The whole trip takes about 8 hours.'),
     ('Is Cesky Krumlov worth a full day?', 'Yes. It is about 175 km away and the day takes about 10 hours, and it is the most beautiful small town in the country.'),
     ('Do we need another visa for Dresden?', 'No. Germany and the Czech Republic are both in Schengen, so the same visa covers it. Take your passports with you.'),
     ('Can we visit two towns in one day?', 'We do not recommend it. Each trip takes a full day, and combining two turns the day into driving only.')],
    ('Add day trips to your programme', 'Send your dates, the number of travellers and the trips you like, and we send the programme and price within one working day.', 'Hello Arcadia, I would like day trips from Prague'))

# ---------------- 3. Vienna for families ----------------
add('vienna', 'ar', 'vienna-family-guide', 'السياحة في فيينا للعوائل: دليل العائلة الخليجية',
    'السياحة في فيينا للعوائل: الأماكن والأيام والحلال | أركاديا',
    'دليل السياحة في فيينا للعوائل: أهم الأماكن للأطفال والكبار، كم يوماً تكفي، أين تسكنون، الأكل الحلال، وأفضل وقت، مع سيارة فان وسائق يتكلم العربية في الجولات.',
    'السياحة في فيينا للعوائل', 'vienna-prater', AR_C,
    '<p><strong>فيينا</strong> مدينة مريحة للعائلة: نظيفة وآمنة، حدائقها واسعة، والأكل الحلال فيها سهل. هذا الدليل يرتب لكم الزيارة: ماذا ترون مع الأطفال، كم يوماً تبقون، أين تسكنون، وكيف تضيفون هالشتات وسالزبورغ.</p>'
    + fig('vienna-schonbrunn', 'قصر شونبرون في فيينا')
    + '<h2>أهم الأماكن في فيينا للعائلة</h2>'
    + ul(['<strong>قصر شونبرون وحدائقه:</strong> القصر الإمبراطوري الصيفي. الحدائق مجانية وواسعة، وفيها متاهة للأطفال.',
          '<strong>حديقة حيوان شونبرون:</strong> أقدم حديقة حيوان في العالم ما زالت تعمل، وهي داخل حدائق القصر.',
          '<strong>البراتر والعجلة العملاقة:</strong> مدينة ألعاب مفتوحة، وعجلتها التاريخية من رموز فيينا.',
          '<strong>وسط المدينة التاريخي:</strong> كاتدرائية سانت ستيفن وقصر الهوفبورغ وشارع غرابن، ومقاهي فيينا العريقة.',
          '<strong>برج الدانوب:</strong> إطلالة على المدينة والنهر من الأعلى.',
          '<strong>غابات فيينا وتلة كالينبرغ:</strong> نزهة قريبة بالسيارة بإطلالة على المدينة.',
          '<strong>التسوق:</strong> شارع ماريا هيلفر، وقرية الأوتلت باندورف خارج المدينة.'])
    + fig('vienna-prater', 'العجلة العملاقة في منتزه البراتر في فيينا')
    + '<h2>كم يوماً تكفي فيينا؟</h2>'
    + table(['المدة', 'ماذا تغطي'], [['3 أيام', 'فيينا نفسها: شونبرون ووسط المدينة والبراتر والتسوق'], ['4 إلى 5 أيام', 'فيينا مع رحلة يوم إلى هالشتات أو سالزبورغ'], ['8 أيام', 'فيينا مع براغ في برنامج واحد']], 'ar')
    + '<h2>أين تسكن العائلة؟</h2>'
    + ul(['<strong>الحي الأول (وسط المدينة):</strong> كل المعالم قريبة مشياً، وهو الأغلى.', '<strong>ماريا هيلف (الحي السادس والسابع):</strong> قرب شارع التسوق، وأسعاره أهدأ.', '<strong>ليوبولدشتات (الحي الثاني):</strong> قرب البراتر، ومناسب للعائلات.'])
    + '<h2>الأكل الحلال والصلاة</h2><p>المطاعم الحلال كثيرة في فيينا، خصوصاً التركية والعربية، وتجدونها في أغلب الأحياء. في المدينة مركز إسلامي بمسجد كبير على الدانوب ومساجد أخرى. في رحلتي هالشتات وسالزبورغ الخيارات أقل، فخذوا ذلك في الحسبان.</p>'
    + '<h2>التنقل</h2><p>المترو والترام في فيينا ممتازان. ومع العائلة والحقائب نوفر سيارة فان مع سائق تتسع حتى 7 أشخاص، والسائق يتكلم العربية في الجولات، والسعر يشمل الوقود والمواقف ورسوم الطرق. سائق استقبال المطار يتكلم الإنجليزية.</p>'
    + '<h2>أفضل وقت لزيارة فيينا</h2>'
    + ul(['<strong>مايو إلى سبتمبر:</strong> أفضل وقت للحدائق والبحيرات ورحلة هالشتات.', '<strong>أواخر نوفمبر وديسمبر:</strong> أسواق الميلاد أمام مبنى البلدية وقصر شونبرون.', '<strong>الشتاء:</strong> المدينة هادئة وجميلة، والنهار قصير في رحلات اليوم الطويلة.'])
    + f'<p>اقرأوا أيضاً: <a href="{A["hall"]}">هالشتات وسالزبورغ من فيينا</a>، و<a href="{A["at"]}">السياحة في النمسا</a>، و<a href="{A["czat"]}">برنامج التشيك والنمسا 8 أيام</a>.</p>',
    [('هل فيينا مناسبة للأطفال؟', 'نعم. فيها حديقة الحيوان والبراتر ومتاهة شونبرون وحدائق واسعة، والمدينة آمنة وسهلة التنقل.'),
     ('كم يوماً أحتاج في فيينا؟', 'ثلاثة أيام للمدينة، ويوم إضافي لكل من هالشتات وسالزبورغ.'),
     ('كم شخصاً تتسع السيارة؟', 'سيارة فان مع سائق حتى 7 أشخاص. للأعداد الأكبر أخبرونا لنبحث عن حل مناسب.'),
     ('ما العملة في النمسا؟', 'اليورو، والبطاقات مقبولة في كل مكان تقريباً.')],
    ('رتّبوا رحلة فيينا مع أركاديا', 'أرسلوا التاريخ وعدد الأفراد، ونرسل لكم البرنامج والسعر خلال يوم عمل.', 'مرحباً أركاديا، أريد برنامج فيينا للعائلة'))

add('vienna', 'en', 'vienna-for-families', 'Vienna for Families: A Guide for Gulf Travellers',
    'Vienna for Families: Sights, Days and Halal Food | Arcadia',
    'Vienna for families: the best sights for children and adults, how many days you need, where to stay, halal food, and a private van with a driver.',
    'Vienna for families', 'vienna-prater', EN_C,
    '<p><strong>Vienna</strong> is a comfortable city for a family: clean and safe, with large parks and halal food that is easy to find. This guide sets out the visit: what to see with children, how long to stay, where to sleep, and how to add Hallstatt and Salzburg.</p>'
    + fig('vienna-schonbrunn', 'Schonbrunn Palace in Vienna')
    + '<h2>The main sights for a family</h2>'
    + ul(['<strong>Schonbrunn Palace and gardens:</strong> the imperial summer palace. The gardens are free and vast, with a maze for children.',
          '<strong>Schonbrunn Zoo:</strong> the oldest zoo in the world still operating, inside the palace gardens.',
          '<strong>The Prater and the giant wheel:</strong> an open amusement park; its historic wheel is a symbol of Vienna.',
          '<strong>The historic centre:</strong> St Stephen\'s Cathedral, the Hofburg and the Graben, and Vienna\'s old cafes.',
          '<strong>The Danube Tower:</strong> the view over the city and the river.',
          '<strong>The Vienna Woods and Kahlenberg hill:</strong> a short drive to a viewpoint over the city.',
          '<strong>Shopping:</strong> Mariahilfer Strasse, and the Parndorf outlet village outside the city.'])
    + fig('vienna-prater', 'The Prater giant wheel in Vienna')
    + '<h2>How many days do you need?</h2>'
    + table(['Length', 'What it covers'], [['3 days', 'Vienna itself: Schonbrunn, the centre, the Prater and shopping'], ['4 to 5 days', 'Vienna with a day trip to Hallstatt or Salzburg'], ['8 days', 'Vienna with Prague in one programme']], 'en')
    + '<h2>Where should a family stay?</h2>'
    + ul(['<strong>1st district (the centre):</strong> all the sights are within walking distance; it is the most expensive.', '<strong>Mariahilf (6th and 7th districts):</strong> near the shopping street, with calmer prices.', '<strong>Leopoldstadt (2nd district):</strong> near the Prater, and good for families.'])
    + '<h2>Halal food and prayer</h2><p>Halal restaurants are plentiful in Vienna, especially Turkish and Arab ones, in most districts. The city has an Islamic centre with a large mosque by the Danube, and other mosques. On the Hallstatt and Salzburg day trips the choice is smaller, so plan for that.</p>'
    + '<h2>Getting around</h2><p>Vienna\'s metro and trams are excellent. With a family and bags we provide a van with a driver for up to 7 people; you choose an Arabic or English speaking driver on the tours, and the price includes fuel, parking and road tolls. Airport transfer drivers speak English.</p>'
    + '<h2>Best time to visit Vienna</h2>'
    + ul(['<strong>May to September:</strong> the best time for gardens, lakes and the Hallstatt trip.', '<strong>Late November and December:</strong> Christmas markets in front of the City Hall and Schonbrunn.', '<strong>Winter:</strong> the city is calm and beautiful; daylight is short for the long day trips.'])
    + f'<p>Read next: <a href="{E["hall"]}">Hallstatt and Salzburg from Vienna</a>, <a href="{E["at"]}">Tourism in Austria</a> and the <a href="{E["czat"]}">8-day Czech Republic and Austria programme</a>.</p>',
    [('Is Vienna good for children?', 'Yes. It has the zoo, the Prater, the Schonbrunn maze and large parks, and the city is safe and easy to get around.'),
     ('How many days do I need in Vienna?', 'Three days for the city, and one more for each of Hallstatt and Salzburg.'),
     ('How many people fit in the car?', 'A van with a driver for up to 7 people. For larger groups, tell us and we look for a suitable solution.'),
     ('What is the currency in Austria?', 'The euro, and cards are accepted almost everywhere.')],
    ('Plan your Vienna trip with Arcadia', 'Send your dates and the number of travellers, and we send the programme and price within one working day.', 'Hello Arcadia, I would like a Vienna programme for my family'))

# ---------------- 4. Hallstatt and Salzburg from Vienna ----------------
add('hall', 'ar', 'hallstatt-salzburg-from-vienna', 'هالشتات وسالزبورغ من فيينا: المسافة والوقت وكيف تخططون اليوم',
    'هالشتات من فيينا: كم تبعد وكيف تزورونها مع سالزبورغ | أركاديا',
    'كم تبعد هالشتات من فيينا؟ نحو 290 كم. دليل رحلة اليوم إلى هالشتات وسالزبورغ من فيينا بالسيارة الخاصة: الوقت، ماذا ترون، وأفضل موسم.',
    'هالشتات من فيينا', 'hallstatt', AR_C,
    '<p>هالشتات وسالزبورغ أشهر وجهتين في النمسا بعد فيينا، وكثيرون يسألون: هل يمكن زيارتهما من فيينا دون تغيير الفندق؟ نعم، كلٌّ منهما رحلة يوم كامل بالسيارة الخاصة. هذا الدليل يوضح المسافة والوقت وما ترونه، وكيف تختارون إن كان عندكم يوم واحد فقط.</p>'
    + fig('hallstatt', 'قرية هالشتات على البحيرة')
    + '<h2>المسافات والوقت</h2>'
    + table(['الرحلة', 'المسافة', 'وقت الطريق لكل اتجاه', 'مدة اليوم'], [['فيينا إلى هالشتات', 'نحو 290 كم', 'نحو 3 ساعات ونصف', 'نحو 12 ساعة'], ['فيينا إلى سالزبورغ', 'نحو 300 كم', 'نحو 3 ساعات', 'نحو 11 إلى 12 ساعة'], ['هالشتات إلى سالزبورغ', 'نحو 75 كم', 'نحو ساعة وربع', 'للمعلومية فقط']], 'ar')
    + '<p>الأرقام تقريبية وتتغير بحسب الطريق والموسم. اليوم طويل، فالانطلاق يكون في السابعة صباحاً تقريباً.</p>'
    + '<h2>ماذا ترون في هالشتات؟</h2>'
    + ul(['<strong>القرية والأزقة:</strong> بيوت خشبية على حافة البحيرة تحت الجبل، وتُقطع مشياً في أقل من ساعة.', '<strong>نقطة التصوير الشهيرة:</strong> في الطرف الشمالي للقرية، ومنها الصورة المعروفة لهالشتات.', '<strong>قارب في البحيرة:</strong> اختياري، ويمنحكم منظر القرية من الماء.', '<strong>منصة الإطلالة «سكاي ووك»:</strong> اختيارية، بالقطار الجبلي إلى أعلى الجبل.'])
    + '<p>القرية صغيرة جداً وتزدحم في الصيف من الظهر، فالوصول المبكر يفرق كثيراً.</p>'
    + '<h2>ماذا ترون في سالزبورغ؟</h2>' + fig('salzburg', 'مدينة سالزبورغ وقلعة هوهن سالزبورغ')
    + ul(['<strong>المدينة القديمة:</strong> مدرجة في قائمة اليونسكو، وأشهر شوارعها غيترايدغاسه.', '<strong>حدائق ميرابل:</strong> حدائق القصر بإطلالة على القلعة.', '<strong>قلعة هوهن سالزبورغ:</strong> اختيارية، بالقطار الجبلي إلى أعلى المدينة.', '<strong>التسوق والمقاهي:</strong> وقت حر في الوسط التاريخي.'])
    + '<h2>هالشتات أم سالزبورغ إن كان عندكم يوم واحد؟</h2>'
    + ul(['<strong>تحبون الطبيعة والتصوير:</strong> هالشتات.', '<strong>تحبون المدن والتسوق والمشي المريح:</strong> سالزبورغ.', '<strong>معكم كبار سن أو أطفال صغار:</strong> سالزبورغ أسهل، ففيها خدمات ومطاعم أكثر.', '<strong>تسافرون في الشتاء:</strong> سالزبورغ أضمن، لأن نهار هالشتات قصير وقد تُغلق بعض الأنشطة.'])
    + '<p>الجمع بين الاثنتين من فيينا في يوم واحد يعني أكثر من 650 كم، فلا ننصح به. خصصوا لكل واحدة يوماً.</p>'
    + '<h2>نصائح لليوم</h2>'
    + ul(['خذوا وجبة خفيفة وماء، فالخيارات الحلال قليلة في هالشتات.', 'ملابس دافئة حتى في الصيف، فالجو عند البحيرة أبرد من فيينا.', 'تذاكر القارب والقطار الجبلي والقلعة غير مشمولة وتُدفع في المكان.', 'السيارة فان تتسع حتى 7 أشخاص، والسعر يشمل الوقود والمواقف ورسوم الطرق.'])
    + '<h2>هل نبيت في هالشتات أو سالزبورغ؟</h2><p>برامج أركاديا في النمسا حالياً إقامتها في فيينا، وهالشتات وسالزبورغ رحلات يوم منها. سنعلن عن برامج الإقامة خارج فيينا حين تكون جاهزة.</p>'
    + f'<p>اقرأوا أيضاً: <a href="{A["vienna"]}">دليل فيينا للعوائل</a>، و<a href="{A["at"]}">السياحة في النمسا</a>، و<a href="{A["drv"]}">سيارة مع سائق في أوروبا</a>.</p>',
    [('كم تبعد هالشتات من فيينا؟', 'نحو 290 كم، أي قرابة ثلاث ساعات ونصف بالسيارة في كل اتجاه. الرحلة كلها نحو 12 ساعة.'),
     ('هل يمكن زيارة هالشتات وسالزبورغ في يوم واحد من فيينا؟', 'لا ننصح بذلك. المجموع أكثر من 650 كم، فيتحول اليوم إلى طريق. خصصوا لكل واحدة يوماً.'),
     ('ما أفضل وقت لزيارة هالشتات؟', 'من مايو إلى سبتمبر. في الشتاء المنظر جميل بالثلج لكن النهار قصير وبعض الأنشطة تتوقف.'),
     ('هل الرحلة مناسبة للأطفال؟', 'نعم مع الاستعداد لطريق طويل. سالزبورغ أسهل للأطفال الصغار من هالشتات.')],
    ('احجزوا رحلة هالشتات أو سالزبورغ', 'أرسلوا التاريخ وعدد الأفراد والرحلة التي تريدونها، ونرسل لكم السعر خلال يوم عمل.', 'مرحباً أركاديا، أريد رحلة هالشتات أو سالزبورغ من فيينا'))

add('hall', 'en', 'hallstatt-and-salzburg-from-vienna', 'Hallstatt and Salzburg from Vienna: Distance, Time and How to Plan the Day',
    'Hallstatt from Vienna: Distance and Day Trip Guide | Arcadia',
    'How far is Hallstatt from Vienna? About 290 km. A guide to the Hallstatt and Salzburg day trips from Vienna by private car: timing, sights and best season.',
    'Hallstatt from Vienna', 'hallstatt', EN_C,
    '<p>Hallstatt and Salzburg are Austria\'s best-known places after Vienna, and many travellers ask whether they can be visited from Vienna without changing hotel. Yes: each is a full-day trip by private car. This guide gives the distance, the timing and what you see, and how to choose if you have only one day.</p>'
    + fig('hallstatt', 'Hallstatt village on the lake')
    + '<h2>Distances and timing</h2>'
    + table(['Trip', 'Distance', 'Driving time each way', 'Length of day'], [['Vienna to Hallstatt', 'about 290 km', 'about 3.5 hours', 'about 12 hours'], ['Vienna to Salzburg', 'about 300 km', 'about 3 hours', 'about 11 to 12 hours'], ['Hallstatt to Salzburg', 'about 75 km', 'about 1 hour 15 minutes', 'for reference only']], 'en')
    + '<p>The figures are approximate and vary with the route and season. It is a long day, so departure is at about seven in the morning.</p>'
    + '<h2>What you see in Hallstatt</h2>'
    + ul(['<strong>The village and its lanes:</strong> wooden houses on the lake shore below the mountain, walkable in under an hour.', '<strong>The famous viewpoint:</strong> at the northern end of the village, where the well-known photo is taken.', '<strong>A boat on the lake:</strong> optional, for the view of the village from the water.', '<strong>The Skywalk platform:</strong> optional, by funicular to the top of the mountain.'])
    + '<p>The village is very small and gets crowded in summer from midday, so an early arrival makes a real difference.</p>'
    + '<h2>What you see in Salzburg</h2>' + fig('salzburg', 'Salzburg and Hohensalzburg fortress')
    + ul(['<strong>The old town:</strong> UNESCO-listed, with Getreidegasse as its best-known street.', '<strong>The Mirabell gardens:</strong> palace gardens with a view of the fortress.', '<strong>Hohensalzburg fortress:</strong> optional, by funicular above the city.', '<strong>Shopping and cafes:</strong> free time in the historic centre.'])
    + '<h2>Hallstatt or Salzburg if you have one day?</h2>'
    + ul(['<strong>You love nature and photography:</strong> Hallstatt.', '<strong>You prefer cities, shopping and easy walking:</strong> Salzburg.', '<strong>Travelling with grandparents or small children:</strong> Salzburg is easier, with more services and restaurants.', '<strong>Travelling in winter:</strong> Salzburg is the safer choice, because daylight in Hallstatt is short and some activities close.'])
    + '<p>Doing both from Vienna in one day means more than 650 km, so we do not recommend it. Give each its own day.</p>'
    + '<h2>Tips for the day</h2>'
    + ul(['Take a snack and water; halal options are few in Hallstatt.', 'Bring warm clothes even in summer; it is cooler by the lake than in Vienna.', 'Boat, funicular and fortress tickets are not included and are paid on the spot.', 'The van takes up to 7 people, and the price includes fuel, parking and road tolls.'])
    + '<h2>Can we stay overnight in Hallstatt or Salzburg?</h2><p>For now Arcadia\'s Austria programmes are based in Vienna, with Hallstatt and Salzburg as day trips. We will announce stays outside Vienna when they are ready.</p>'
    + f'<p>Read next: <a href="{E["vienna"]}">Vienna for families</a>, <a href="{E["at"]}">Tourism in Austria</a> and <a href="{E["drv"]}">private driver in Europe</a>.</p>',
    [('How far is Hallstatt from Vienna?', 'About 290 km, roughly three and a half hours by car each way. The whole trip takes about 12 hours.'),
     ('Can Hallstatt and Salzburg be visited in one day from Vienna?', 'We do not recommend it. The total is more than 650 km, which turns the day into driving. Give each its own day.'),
     ('When is the best time to visit Hallstatt?', 'May to September. In winter the snow is beautiful, but daylight is short and some activities stop.'),
     ('Is the trip suitable for children?', 'Yes, if they are ready for a long drive. Salzburg is easier than Hallstatt with small children.')],
    ('Book a Hallstatt or Salzburg day trip', 'Send your dates, the number of travellers and the trip you want, and we send the price within one working day.', 'Hello Arcadia, I would like a Hallstatt or Salzburg day trip from Vienna'))

# ---------------- 5. Route between Poland, Czech Republic and Austria ----------------
add('route', 'ar', 'poland-czech-austria-route', 'أفضل خط سير بين بولندا والتشيك والنمسا بالسيارة',
    'خط سير بولندا والتشيك والنمسا بالسيارة: من أين تبدأون؟ | أركاديا',
    'أفضل خط سير بين بولندا والتشيك والنمسا بالسيارة الخاصة: ترتيب المدن، المسافات، عدد الليالي في كل مدينة، ومطار الوصول والمغادرة.',
    'خط سير بولندا والتشيك والنمسا', 'cesky-krumlov', [21, 19],
    '<p>بولندا والتشيك والنمسا متجاورة وكلها ضمن شنغن، فتأشيرة واحدة تكفي لزيارتها في رحلة واحدة. السؤال العملي هو الترتيب: من أين تبدأون، وأين تنتهون، وكم ليلة في كل مدينة؟ هذا هو <strong>خط السير</strong> الذي ننصح به بعد تجربة، مع بدائله.</p>'
    + fig('prague-panorama', 'بانوراما براغ ونهر فلتافا')
    + '<h2>الخط الذي ننصح به</h2><p><strong>كراكوف، ثم زاكوباني، ثم براغ، ثم فيينا.</strong> تصلون إلى مطار كراكوف وتغادرون من مطار فيينا، فلا تعودون في الطريق نفسه.</p>'
    + table(['من', 'إلى', 'المسافة', 'الوقت التقريبي'], [['مطار كراكوف', 'زاكوباني', 'نحو 110 كم', 'ساعتان'], ['زاكوباني', 'براغ', 'نحو 540 كم', '6 ساعات مع استراحة غداء'], ['براغ', 'فيينا', 'نحو 330 كم', '4 ساعات']], 'ar')
    + '<h2>لماذا هذا الترتيب؟</h2>'
    + ul(['<strong>الطبيعة أولاً ثم المدن:</strong> تبدأون بجبال زاكوباني وأكواخها وأنتم بنشاطكم، وتنتهون بالتسوق في فيينا قبل العودة.', '<strong>يوم الطريق الطويل في المنتصف:</strong> الانتقال من زاكوباني إلى براغ يأتي بعد أيام هادئة، وهو اليوم الطويل الوحيد.', '<strong>مطاران مختلفان:</strong> الوصول إلى كراكوف والمغادرة من فيينا يوفران يوماً كاملاً من العودة.', '<strong>التسوق في الآخر:</strong> مشترياتكم لا تتنقل معكم بين الفنادق.'])
    + '<h2>كم ليلة في كل مدينة؟</h2>'
    + table(['المدينة', 'الليالي', 'ماذا تغطي'], [['كراكوف', '2', 'المدينة التاريخية وقلعة فافل'], ['زاكوباني', '4', 'الجبال والتلفريك والريف السلوفاكي وبحيرة شورشتين'], ['براغ', '3 إلى 4', 'المدينة وكارلوفي فاري، ومع الليلة الرابعة تشيسكي كروملوف'], ['فيينا', '3', 'شونبرون ووسط المدينة والبراتر']], 'ar')
    + '<h2>الخطوط الثلاثة الجاهزة</h2>'
    + ul([f'<a href="{A["plcz"]}"><strong>بولندا والتشيك، 11 يوماً:</strong></a> كراكوف وزاكوباني وبراغ. لمن يحب الطبيعة مع مدينة تاريخية.', f'<a href="{A["czat"]}"><strong>التشيك والنمسا، 8 أيام:</strong></a> براغ وفيينا. لمن عنده أسبوع ويريد عاصمتين.', f'<a href="{A["all3"]}"><strong>بولندا والتشيك والنمسا، 13 يوماً:</strong></a> الخط الكامل من كراكوف إلى فيينا.'])
    + fig('vienna-stephansdom', 'عربات الخيل أمام كاتدرائية سانت ستيفن في فيينا')
    + '<h2>هل يُعكس الخط؟</h2><p>نعم. إن كانت رحلات الطيران إلى فيينا أنسب لكم، نبدأ من فيينا وننتهي في كراكوف. المسافات نفسها، لكن التسوق يصير في أول الرحلة.</p>'
    + '<h2>نصائح للطريق</h2>'
    + ul(['احجزوا طيراناً بمطارين مختلفين (وصول كراكوف ومغادرة فيينا) بدل تذكرة ذهاب وعودة إلى المطار نفسه.', 'ثلاث عملات في الرحلة: الزلوتي في بولندا، والكرونة في التشيك، واليورو في النمسا. البطاقة تكفي في أغلب الأماكن.', 'في أيام الانتقال الطويلة لا توجد جولات، ونتوقف للغداء والراحة.', 'الجوازات معكم دائماً عند عبور الحدود، حتى داخل شنغن.', 'الانتقال بين الدول بالسيارة الخاصة نفسها، والسعر يشمل الوقود والمواقف ورسوم الطرق.'])
    + f'<p>التأشيرة: مواطنو الإمارات معفون، وبقية الخليجيين يحتاجون تأشيرة شنغن واحدة للدول الثلاث. إصدار التأشيرة ليس ضمن خدماتنا. المقارنة الكاملة بين الخطوط في <a href="{A["eu"]}">رحلات أوروبا متعددة الدول</a>، وتفاصيل الوجهات في <a href="{A["pl"]}">بولندا</a> و<a href="{A["cz"]}">التشيك</a> و<a href="{A["at"]}">النمسا</a>.</p>',
    [('من أين أبدأ: بولندا أم النمسا؟', 'ننصح بالبدء من كراكوف والانتهاء في فيينا: الطبيعة أولاً ثم المدن، والتسوق في آخر الرحلة. ويمكن عكس الخط بحسب الطيران.'),
     ('كم يوماً أحتاج للدول الثلاث؟', 'ثلاثة عشر يوماً للخط الكامل. إن كان عندكم أسبوع، اختاروا دولتين: التشيك والنمسا في 8 أيام.'),
     ('هل التنقل بالسيارة أفضل من القطار؟', 'للعائلة نعم. السيارة الخاصة من باب الفندق إلى باب الفندق بلا حمل حقائب، ولا يوجد قطار مباشر مريح بين زاكوباني وبراغ.'),
     ('هل نمرّ بسلوفاكيا؟', 'نعم، في يوم الريف السلوفاكي من زاكوباني، وبالتأشيرة نفسها.')],
    ('اطلبوا خط السير المناسب لكم', 'أرسلوا عدد الأيام والتاريخ وعدد الأفراد، ونقترح عليكم الخط الأنسب مع السعر خلال يوم عمل.', 'مرحباً أركاديا، أريد خط سير بين بولندا والتشيك والنمسا'))

add('route', 'en', 'poland-czech-republic-austria-route', 'The Best Route Between Poland, the Czech Republic and Austria by Car',
    'Poland, Czech Republic, Austria Route by Car | Arcadia',
    'The best route between Poland, the Czech Republic and Austria by private car: the order of cities, distances, nights in each city and which airports to use.',
    'Poland Czech Republic Austria route', 'cesky-krumlov', [267, 255],
    '<p>Poland, the Czech Republic and Austria are neighbours and all in Schengen, so one visa covers them in a single trip. The practical question is the order: where to start, where to finish, and how many nights in each city. This is the <strong>route</strong> we recommend, with its alternatives.</p>'
    + fig('prague-panorama', 'Prague panorama over the Vltava')
    + '<h2>The route we recommend</h2><p><strong>Krakow, then Zakopane, then Prague, then Vienna.</strong> You arrive at Krakow airport and leave from Vienna airport, so you never drive the same road twice.</p>'
    + table(['From', 'To', 'Distance', 'Approximate time'], [['Krakow airport', 'Zakopane', 'about 110 km', '2 hours'], ['Zakopane', 'Prague', 'about 540 km', '6 hours with a lunch stop'], ['Prague', 'Vienna', 'about 330 km', '4 hours']], 'en')
    + '<h2>Why this order?</h2>'
    + ul(['<strong>Nature first, cities after:</strong> you start with the mountains and lodges of Zakopane while you are fresh, and finish with shopping in Vienna before flying home.', '<strong>The long drive falls in the middle:</strong> the transfer from Zakopane to Prague comes after calm days, and it is the only long one.', '<strong>Two different airports:</strong> arriving in Krakow and leaving from Vienna saves a full day of driving back.', '<strong>Shopping last:</strong> your purchases do not travel with you from hotel to hotel.'])
    + '<h2>How many nights in each city?</h2>'
    + table(['City', 'Nights', 'What it covers'], [['Krakow', '2', 'The historic city and Wawel Castle'], ['Zakopane', '4', 'The mountains, the cable car, the Slovak countryside and Lake Czorsztyn'], ['Prague', '3 to 4', 'The city and Karlovy Vary; with a fourth night, Cesky Krumlov'], ['Vienna', '3', 'Schonbrunn, the centre and the Prater']], 'en')
    + '<h2>The three ready-made routes</h2>'
    + ul([f'<a href="{E["plcz"]}"><strong>Poland and the Czech Republic, 11 days:</strong></a> Krakow, Zakopane and Prague. For nature with a historic city.', f'<a href="{E["czat"]}"><strong>The Czech Republic and Austria, 8 days:</strong></a> Prague and Vienna. For one week and two capitals.', f'<a href="{E["all3"]}"><strong>Poland, the Czech Republic and Austria, 13 days:</strong></a> the full route from Krakow to Vienna.'])
    + fig('vienna-stephansdom', 'Horse carriages in front of St Stephen\'s Cathedral in Vienna')
    + '<h2>Can the route be reversed?</h2><p>Yes. If flights into Vienna suit you better, we start in Vienna and finish in Krakow. The distances are the same, but the shopping comes at the start of the trip.</p>'
    + '<h2>Tips for the road</h2>'
    + ul(['Book an open-jaw flight (into Krakow, out of Vienna) rather than a return ticket to the same airport.', 'Three currencies on one trip: the zloty in Poland, the koruna in the Czech Republic and the euro in Austria. A card is enough in most places.', 'Long transfer days have no tours, and we stop for lunch and rest.', 'Keep passports with you at border crossings, even inside Schengen.', 'Transfers between countries are in the same private car, and the price includes fuel, parking and road tolls.'])
    + f'<p>Visa: UAE citizens are exempt; other Gulf citizens need one Schengen visa for all three countries. Visa issuance is not part of our services. The full comparison of the routes is in <a href="{E["eu"]}">Europe multi-country trips</a>, and the destinations are described in <a href="{E["pl"]}">Poland</a>, <a href="{E["cz"]}">the Czech Republic</a> and <a href="{E["at"]}">Austria</a>.</p>',
    [('Where should I start: Poland or Austria?', 'We recommend starting in Krakow and finishing in Vienna: nature first, then cities, with shopping at the end. The route can be reversed to suit your flights.'),
     ('How many days do I need for all three countries?', 'Thirteen days for the full route. With one week, choose two countries: the Czech Republic and Austria in 8 days.'),
     ('Is a car better than the train?', 'For a family, yes. A private car goes from hotel door to hotel door with no carrying of bags, and there is no comfortable direct train between Zakopane and Prague.'),
     ('Do we pass through Slovakia?', 'Yes, on the Slovak countryside day from Zakopane, on the same visa.')],
    ('Ask for the route that suits you', 'Send the number of days, your dates and the number of travellers, and we suggest the best route with the price within one working day.', 'Hello Arcadia, I would like a route between Poland, the Czech Republic and Austria'))

for k, v in ART.items():
    print(k, '| title', len(v['title']), '| seo', len(v['seo']), '| desc', len(v['desc']), '| chars', len(v['content']))
json.dump(ART, open(__file__.replace('gen_articles.py', 'articles.json'), 'w', encoding='utf-8'), ensure_ascii=False)
