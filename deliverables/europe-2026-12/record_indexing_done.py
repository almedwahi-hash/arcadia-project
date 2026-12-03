import json, sys
sys.stdout.reconfigure(encoding='utf-8')
R = 'C:/Users/Dell/Desktop/arcadia-project-repo/'
LOG = R + 'deliverables/backups/applied-via-admin-session-2026-10-02.json'
d = json.load(open(LOG, encoding='utf-8'))
d['search_console_indexing_done_2026-12-03'] = {
    'when': '3 Dec 2026, about 02:45-03:15 local, after the daily quota window reopened',
    'result': 'all 15 leftover URLs are handled: 10 indexing requests accepted, 5 URLs were already indexed',
    'requested (Indexing requested)': [
        '/رحلات-اوروبا/بولندا-التشيك-النمسا/',
        '/en/tourism-in-czech-republic/czech-republic-tour-programmes/',
        '/en/europe-multi-country-trips/poland-and-czech-republic/',
        '/en/europe-multi-country-trips/czech-republic-and-austria/',
        '/en/europe-multi-country-trips/poland-czech-republic-austria/',
        '/en/prague-for-families/',
        '/en/day-trips-from-prague/',
        '/en/vienna-for-families/',
        '/en/hallstatt-and-salzburg-from-vienna/',
        '/en/poland-czech-republic-austria-route/',
    ],
    'already_indexed (URL is on Google, no request spent)': [
        '/prague-family-guide/', '/prague-day-trips/', '/vienna-family-guide/',
        '/hallstatt-salzburg-from-vienna/', '/poland-czech-austria-route/',
    ],
    'notes': '/en/vienna-for-families/ returned "Oops! Something went wrong" twice and was accepted on the third try; the page itself answers 200 with index,follow and a self canonical. /en/hallstatt-and-salzburg-from-vienna/ showed "URL is on Google" a few minutes after its request. Inspect each URL before requesting: Google had indexed the Arabic articles on its own after the sitemap resubmission.',
    'open': 'nothing left to request for the Europe pages and articles; re-check coverage of the ten requested URLs in a few days',
}
json.dump(d, open(LOG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

STATUS = R + 'deliverables/seo-site-audit-sep2026-status-ar.md'
s = open(STATUS, encoding='utf-8').read().rstrip('\n') + '''

## 48) اكتمال طلبات الفهرسة — 3 ديسمبر 2026 (فجراً)

| البند | النتيجة |
|-------|---------|
| ✅ الروابط الخمسة عشر الباقية | عولجت كلها بعد فتح نافذة الحصة اليومية. |
| ✅ طلبات مقبولة (10) | الصفحة العربية «بولندا والتشيك والنمسا»، صفحة برامج التشيك الإنجليزية، صفحات المسارات الإنجليزية الثلاث، والمقالات الإنجليزية الخمسة. |
| ✅ مفهرسة أصلاً (5) | المقالات العربية الخمسة وجدها جوجل وحده بعد إعادة إرسال خريطة الموقع، فلم يُصرف عليها طلب. |
| ملاحظة | مقال Vienna for Families أعطى خطأً عابراً من جوجل مرتين وقُبل في الثالثة؛ الصفحة نفسها سليمة. مقال Hallstatt and Salzburg ظهر مفهرساً بعد دقائق من طلبه. |
| التالي | مراجعة حالة الروابط العشرة في Search Console بعد أيام. |
'''
open(STATUS, 'w', encoding='utf-8').write(s + '\n')

CHK = R + 'deliverables/seo-owner-checklist-sep2026-ar.md'
c = open(CHK, encoding='utf-8').read()
head, rest = c.split('\n', 1)
block = '''
> **تحديث 3 ديسمبر، الفهرسة اكتملت:** ✅ أُرسلت طلبات الفهرسة العشرة الباقية وقُبلت كلها (خمس صفحات وخمسة مقالات إنجليزية). ✅ المقالات العربية الخمسة مفهرسة أصلاً. لا يبقى شيء مطلوب منكم في هذا البند.
'''
open(CHK, 'w', encoding='utf-8').write(head + '\n' + block + rest)
print('ok')
