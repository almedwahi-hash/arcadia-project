import json, sys
sys.stdout.reconfigure(encoding='utf-8')
CRAWL = sys.argv[1] if len(sys.argv) > 1 else 'not run'
R = 'C:/Users/Dell/Desktop/arcadia-project-repo/'
LOG = R + 'deliverables/backups/applied-via-admin-session-2026-10-02.json'
d = json.load(open(LOG, encoding='utf-8'))
d['czech_standalone_destination_2026-12-03'] = {
    'owner_instruction': 'make the Czech Republic a standalone destination like Poland, not under the Europe menu; no URL changes, no page deletions, no title or approved-content changes, no prices; same in Arabic and English',
    'urls_changed': 'none',
    'menus': {
        'AR menu 17': 'item 8836 "السياحة في التشيك" moved from under "أوروبا" to top level right after Poland (order 5); new children 8966 برامج سياحية في التشيك (page 8823), 8967 دليل براغ للعوائل (post 8892), 8968 رحلات يوم من براغ (post 8893); "أوروبا" 8835 now order 9 with Austria, multi-country trips and driver; later items shifted by 3',
        'EN menu 270': 'item 8877 "Tourism in the Czech Republic" moved to top level after Poland (order 12); new children 8969 (page 8860), 8970 (post 8897), 8971 (post 8901); "Europe" 8876 now order 16; later items shifted by 3',
    },
    'destinations_pages (3629 AR, 3760 EN)': 'the card grid inside the Elementor text widget had lost its card wrappers: each card rendered as two separate grid cells (image, then text next to the wrong image) and nothing linked to the hubs. Rebuilt as six real cards (div.arcadia-dest-card), each with the image area and the "اكتشف المزيد / Discover More" text linking to its hub; new Czech card after Poland (image media 8808, no price: "تواصل للسعر" / "Contact for Price"); grid min column 340px -> 300px so cards fit phones. Texts of the five existing cards unchanged. Snapshots of the pages before the change: deliverables/backups/destinations-pages-before-2026-12-03/',
    'english_home (2468)': 'new arc-card "Tourism in the Czech Republic" after the Poland card',
    'arabic_home (18)': 'NOT changed: it currently shows only two destination cards (Kazakhstan, Russia), the stat "وجهتان سياحيتان" and "متخصصون في الرحلات السياحية إلى كازاخستان وروسيا"; there is no Poland or Uzbekistan card to mirror. Waiting for the owner to say whether to add the Czech card only or to restore all destinations there.',
    'explore_more_block': 'WPCode snippet 3849 "Internal Linking — cornerstone block": added 8819 => "السياحة في التشيك" after Poland in the Arabic list and 8844 => "Tourism in the Czech Republic" in the English list. The block shows at the bottom of every page (the site footer itself has only the copyright line).',
    'czech_hub (8819 AR, 8844 EN)': 'new section.arcadia-hub-nav after the first image: seven cards to the programmes page, the two Prague articles, the driver page and the three combined routes (generators updated, commit 5b4ec3d)',
    'breadcrumbs': 'Code Snippets snippet 27 "Arcadia Czech Section Breadcrumbs" (front-end, source deliverables/europe-2026-12/snippet-czech-breadcrumbs.php): Home > Czech hub > article for posts 8892, 8893, 8897, 8901, and the hub shown under its short name, in the visible Astra trail and the Yoast BreadcrumbList schema. Other posts (Vienna, Hallstatt, route) keep the default trail.',
    'unchanged': 'Europe section keeps Austria, multi-country trips and the driver page; Austria not separated; sitemap unchanged (no new URLs)',
    'caches': 'Elementor Clear Files & Data, LiteSpeed Purge All, Cloudflare Purge Everything',
    'crawl': CRAWL,
}
json.dump(d, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

STATUS = R + 'deliverables/seo-site-audit-sep2026-status-ar.md'
s = open(STATUS, encoding='utf-8').read().rstrip('\n') + '''

## 43) التشيك وجهة مستقلة مثل بولندا — 3 ديسمبر 2026

| البند | النتيجة |
|-------|---------|
| القاعدة | لم يتغير أي رابط ولم تُحذف أي صفحة ولا عنوان. التعديل في القوائم والبطاقات والروابط الداخلية ومسار التنقل فقط. |
| ✅ القائمة (عربي وإنجليزي) | «السياحة في التشيك» عنصر رئيسي بعد بولندا، وتحته: برامج سياحية في التشيك، دليل براغ للعوائل، رحلات يوم من براغ. أُزيلت من تحت «أوروبا» التي بقي فيها: النمسا، الرحلات متعددة الدول، سيارة مع سائق. |
| ✅ صفحة الوجهات (عربي وإنجليزي) | بطاقة للتشيك بعد بولندا بالتصميم نفسه. وأُصلح خلل قديم: البطاقات كانت مفككة (الصورة في خانة والنص في خانة بجانب صورة أخرى) وبلا روابط؛ صارت ست بطاقات مترابطة، وكل بطاقة تفتح صفحة وجهتها. |
| ✅ الصفحة الرئيسية الإنجليزية | بطاقة «Tourism in the Czech Republic» بعد بولندا. |
| ⏸ الصفحة الرئيسية العربية | لم تُعدَّل: تعرض الآن بطاقتين فقط (كازاخستان وروسيا) وعبارة «وجهتان سياحيتان»، ولا بطاقة فيها لبولندا أو أوزبكستان. تحتاج قرار المالك. |
| ✅ «استكشف المزيد» أسفل الصفحات | أضيفت «السياحة في التشيك» بعد بولندا في القائمتين العربية والإنجليزية (مقتطف WPCode 3849). الفوتر نفسه فيه سطر الحقوق فقط. |
| ✅ صفحة السياحة في التشيك | قسم «اكتشف كل ما تحتاجه عن السياحة في التشيك» بسبع بطاقات: البرامج، دليل براغ، رحلات اليوم، سيارة مع سائق، والمسارات الثلاثة المشتركة. بالعربية والإنجليزية. |
| ✅ مسار التنقل | الرئيسية > السياحة في التشيك > الصفحة، لصفحة البرامج ولمقالَي براغ باللغتين، في المسار الظاهر وفي بيانات جوجل المنظمة (مقتطف Code Snippets رقم 27). |
| خريطة الموقع | لم تتغير لأن لا روابط جديدة. |
| الزحف | ''' + CRAWL + ''' |
'''
open(STATUS, 'w', encoding='utf-8').write(s)

CHK = R + 'deliverables/seo-owner-checklist-sep2026-ar.md'
c = open(CHK, encoding='utf-8').read()
head, rest = c.split('\n', 1)
block = '''
> **تحديث 3 ديسمبر، التشيك وجهة مستقلة:** ✅ التشيك صارت عنصراً رئيسياً في القائمة بعد بولندا، ولها بطاقة في صفحة الوجهات والرئيسية الإنجليزية وقائمة «استكشف المزيد»، ومسار تنقل خاص. ✅ أُصلحت بطاقات صفحة الوجهات التي كانت مفككة وبلا روابط. 🔎 قرّروا: الصفحة الرئيسية العربية تعرض كازاخستان وروسيا فقط؛ هل نضيف التشيك وحدها أم نعيد كل الوجهات؟
'''
open(CHK, 'w', encoding='utf-8').write(head + '\n' + block + rest)
print('ok')
