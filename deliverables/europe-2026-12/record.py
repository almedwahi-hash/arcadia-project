import json, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/Dell/Desktop/arcadia-project-repo/'
LOG = R + 'deliverables/backups/applied-via-admin-session-2026-10-02.json'
d = json.load(open(LOG, encoding='utf-8'))
d['europe_destinations_2026-12-02'] = {
    'owner_instruction': 'brief Arcadia_Europe_Website_SEO_Brief.md + two xlsx files; four decisions answered by the owner; then "ابدأ"',
    'plan': 'deliverables/europe-2026-12/plan-ar.md',
    'sources': 'deliverables/europe-2026-12/gen_ar.py -> pages-ar.json ; gen_en.py -> pages-en.json',
    'poland_corrections': {
        '593 AR / 2574 EN (Poland programmes)': 'day-by-day replaced with the approved 10-day programme (3 Krakow + 4 Zakopane + 2 Krakow, no free days); "free internet SIM" removed from the inclusions; new "not included" block (flights, visa, SIM on the client)',
        '2260 AR / 2680 EN (Poland family cost)': 'paragraph linking to the programmes page',
    },
    'media': {'8808': 'prague-panorama', '8809': 'prague-old-town-square', '8810': 'karlovy-vary', '8811': 'cesky-krumlov', '8812': 'vienna-schonbrunn', '8813': 'vienna-stephansdom', '8814': 'vienna-prater', '8815': 'hallstatt', '8816': 'salzburg', '8817': 'amsterdam-canal', '8818': 'paris-seine', 'licence': 'CC0 / public domain from Wikimedia Commons, uploaded locally; to be replaced by Arcadia trip photos when the owner sends them'},
    'pages_ar': {
        '8819': '/السياحة-في-التشيك/', '8823': '/السياحة-في-التشيك/برامج-سياحية-في-التشيك/', '8820': '/السياحة-في-النمسا/',
        '8821': '/رحلات-اوروبا/', '8824': '/رحلات-اوروبا/بولندا-والتشيك/', '8825': '/رحلات-اوروبا/التشيك-والنمسا/', '8826': '/رحلات-اوروبا/بولندا-التشيك-النمسا/',
        '8822': '/سيارة-مع-سائق-في-اوروبا/',
    },
    'pages_en (Polylang translations of the above)': {
        '8844': '/en/tourism-in-czech-republic/', '8860': '/en/tourism-in-czech-republic/czech-republic-tour-programmes/', '8848': '/en/tourism-in-austria/',
        '8852': '/en/europe-multi-country-trips/', '8864': '/en/europe-multi-country-trips/poland-and-czech-republic/', '8868': '/en/europe-multi-country-trips/czech-republic-and-austria/', '8872': '/en/europe-multi-country-trips/poland-czech-republic-austria/',
        '8856': '/en/private-driver-in-europe/',
    },
    'each_page': 'one H1, Yoast title/description/focus keyword, featured image as og:image (hidden on the page), FAQ + FAQPage schema, WhatsApp button to +7 706 400 7561, link to offers page, no prices',
    'menus': {'AR menu 17': 'item 8835 "أوروبا" (-> 8821) with children 8836-8839 (Czech, Austria, multi-country, driver); items with order >= 5 shifted by 5', 'EN menu 270': 'item 8876 "Europe" (-> 8852) with children 8877-8880; items with order >= 12 shifted by 5'},
    'link_boxes (section.arcadia-europe-links)': {'155 AR Poland hub + 3629 AR /destinations/': 'new last Elementor container + content.raw', '2474 EN Poland hub': 'appended to content (not an Elementor page)', '3760 EN /en/destinations-en/': 'new last Elementor container + content.raw'},
    'english_wording_note': 'a site-wide filter (not in Code Snippets; origin not identified) rewrites the exact phrase "Arabic-speaking" to "English-speaking" on English pages. The EN Europe pages therefore say "the driver speaks Arabic on the tours", which the filter leaves intact; gen_en.py fix() enforces it.',
    'site_fix': {'post 2485 /en/distinctive-tourist-trips-to-uzbekistan-2026-arcadia-tourist/': 'had no H1 after an edit on 28 Nov (not from this log); H1 "Uzbekistan Private Tours 2026 with Arcadia" added to the Elementor text widget and content'},
    'observed_not_changed': 'Redirection rules 42-51 (created 23-26 Nov, not from this log) send /poland-for-families-guide/ (post 7882) and /السياحة-في-بولندا-للعوائل/ (post 959) to the older post /السياحة-في-بولندا-للعوائل-أفضل-7-أماكن-س/. Both posts are still published, so the sitemap lists two URLs that redirect. Left as is: it looks like a deliberate merge.',
    'crawl': '622 URLs all 200; hreflang 601 pairs, no problems; FAQ schema on 62 pages; Layla number on every page; only finding was the missing H1 above (fixed)',
    'caches': 'Elementor Clear Files & Data, LiteSpeed Purge All, Cloudflare Purge Everything (owner signed in to Cloudflare)',
    'search_console': 'indexing requested and confirmed for 11 URLs: AR driver, Czech hub, Europe hub, Poland+Czech, Austria hub, Czech programmes, Czech+Austria; EN driver, Czech hub, Austria hub, Europe hub. Daily quota then exceeded. Left for the next day: AR three-country programme, EN Czech programmes, EN three route pages.',
    'pending': 'six blog articles (AR + EN); the Czech cost article needs approximate price figures from the owner',
}
json.dump(d, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

STATUS = R + 'deliverables/seo-site-audit-sep2026-status-ar.md'
s = open(STATUS, encoding='utf-8').read().rstrip('\n') + '''

## 41) إضافة وجهات أوروبا: التشيك والنمسا والرحلات متعددة الدول — 2 ديسمبر 2026

| البند | النتيجة |
|-------|---------|
| المرجع | ملف المالك `Arcadia_Europe_Website_SEO_Brief.md` وملفا البرامج، والخطة في `deliverables/europe-2026-12/plan-ar.md`. |
| ✅ تصحيحات بولندا | صفحة البرامج (عربي وإنجليزي): برنامج 10 أيام المعتمد (3 كراكوف + 4 زاكوباني + 2 كراكوف بلا أيام حرة)، وحُذفت «شريحة إنترنت مجانية» وأضيف قسم «لا يشمل». صفحة التكلفة تربط الآن بصفحة البرامج. |
| ✅ 8 صفحات عربية | السياحة في التشيك، برامج سياحية في التشيك، السياحة في النمسا، رحلات أوروبا متعددة الدول، بولندا والتشيك 11 يوماً، التشيك والنمسا 8 أيام، بولندا والتشيك والنمسا 13 يوماً، سيارة مع سائق في أوروبا. |
| ✅ 8 صفحات إنجليزية | مقابل لكل صفحة عربية، مربوطة ترجمةً وhreflang متبادل. |
| عناصر كل صفحة | عنوان H1 واحد، عنوان ووصف SEO، صورة مشاركة، أسئلة شائعة ببيانات منظمة، زر واتساب، رابط لصفحة العروض، بلا أسعار. |
| ✅ القائمة والروابط | عنصر «أوروبا» في القائمة العربية و«Europe» في الإنجليزية وتحت كل منهما أربع صفحات. صندوق روابط في صفحة بولندا الرئيسية وصفحة الوجهات باللغتين. |
| الصور | 11 صورة مرخصة (ملكية عامة من ويكيميديا) مرفوعة محلياً، تُستبدل بصور رحلات أركاديا حين تُرسل. |
| ملاحظة صياغة | فلتر قديم في الموقع يحوّل عبارة «Arabic-speaking» إلى «English-speaking» في الصفحات الإنجليزية، فكُتبت الصفحات الإنجليزية بصيغة «the driver speaks Arabic» التي لا يمسّها. |
| ✅ إصلاح جانبي | صفحة أوزبكستان الإنجليزية (2485) كانت بلا عنوان H1 بعد تعديل في 28 نوفمبر؛ أضيف العنوان. |
| ملاحظة بلا تعديل | قواعد تحويل 42–51 (أُنشئت 23–26 نوفمبر) تحوّل مقال «بولندا للعوائل» الجديد ومقالاً آخر إلى المقال الأقدم، والمقالان ما زالا منشورين فيظهران في خريطة الموقع كروابط محوَّلة. تُركت كما هي لأنها تبدو دمجاً مقصوداً. |
| الزحف | 622 رابطاً كلها سليمة، hreflang 601 زوجاً بلا مشاكل، FAQ منظمة في 62 صفحة. |
| الكاش والفهرسة | فُرّغ Elementor وLiteSpeed وCloudflare. طُلبت فهرسة 11 صفحة ثم انتهت الحصة اليومية؛ بقيت 5 صفحات لليوم التالي. |
| المتبقي | مقالات المدونة الست، ومقال تكلفة التشيك ينتظر أرقاماً تقريبية من المالك. |
'''
open(STATUS, 'w', encoding='utf-8').write(s)

CHK = R + 'deliverables/seo-owner-checklist-sep2026-ar.md'
c = open(CHK, encoding='utf-8').read()
head, rest = c.split('\n', 1)
block = '''
> **تحديث 2 ديسمبر، وجهات أوروبا:** ✅ نُشرت 16 صفحة جديدة (8 عربية و8 إنجليزية) للتشيك والنمسا والرحلات متعددة الدول والسيارة مع سائق، مع عنصر «أوروبا» في القائمة. ✅ صُحّحت صفحة برامج بولندا. 🔎 المطلوب منكم: أرقام تقريبية لمقال «تكلفة السياحة في التشيك»، وصور رحلاتكم الفعلية لاستبدال الصور المؤقتة. 🔎 راجعوا قواعد التحويل على مقال «بولندا للعوائل» (أُضيفت في نوفمبر من خارج هذا السجل).
'''
open(CHK, 'w', encoding='utf-8').write(head + '\n' + block + rest)
print('ok')
