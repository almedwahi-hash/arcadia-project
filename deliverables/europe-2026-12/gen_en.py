# Builds pages-en.json: the eight English Europe pages (content + SEO meta) for arcadia-tour.com.
import json, re, sys, urllib.parse as up
sys.stdout.reconfigure(encoding='utf-8')
IMG = 'https://arcadia-tour.com/wp-content/uploads/2026/12/arcadia-europe-'
S = 'https://arcadia-tour.com/en/'
U = {
    'cz': S + 'tourism-in-czech-republic/',
    'czp': S + 'tourism-in-czech-republic/czech-republic-tour-programmes/',
    'at': S + 'tourism-in-austria/',
    'eu': S + 'europe-multi-country-trips/',
    'plcz': S + 'europe-multi-country-trips/poland-and-czech-republic/',
    'czat': S + 'europe-multi-country-trips/czech-republic-and-austria/',
    'all3': S + 'europe-multi-country-trips/poland-czech-republic-austria/',
    'drv': S + 'private-driver-in-europe/',
    'pl': S + 'tourism-in-poland/',
    'plp': S + 'tourism-programs-in-poland/',
    'offers': S + 'offers-and-reservations-en/',
}
NAVY = '#17324d'


def wa(text):
    return 'https://wa.me/77064007561?text=' + up.quote(text)


def fig(name, alt):
    return f'<figure class="wp-block-image size-large"><img src="{IMG}{name}.jpg" alt="{alt}" loading="lazy" style="width:100%;height:auto;max-height:430px;object-fit:cover;border-radius:12px"></figure>'


def table(head, rows):
    th = ''.join(f'<th style="padding:10px;border:1px solid #d7e0e8;text-align:left">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td style="padding:9px;border:1px solid #d7e0e8;line-height:1.7">{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div style="overflow-x:auto;margin:14px 0"><table style="width:100%;min-width:560px;border-collapse:collapse"><thead><tr style="background:{NAVY};color:#fff">{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def cta(title, text, msg):
    return (f'<section style="background:#f3f7fb;border:1px solid #d7e0e8;border-radius:14px;padding:22px;margin:28px 0">'
            f'<h2 style="margin:0 0 8px;color:{NAVY}">{title}</h2><p style="margin:0 0 13px;line-height:1.8">{text}</p>'
            f'<p style="margin:0"><a href="{wa(msg)}" style="display:inline-block;background:#25D366;color:#fff;padding:12px 22px;border-radius:8px;font-weight:700;text-decoration:none">Chat on WhatsApp</a> '
            f'<a href="{U["offers"]}" style="display:inline-block;margin-inline-start:8px;padding:12px 22px;border:1px solid {NAVY};border-radius:8px;color:{NAVY};font-weight:700;text-decoration:none">Offers and Reservations</a></p></section>')


def faq_html(qs):
    return '<h2>Frequently asked questions</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in qs)


def faq_ld(qs):
    return '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qs]}, ensure_ascii=False) + '</script>'


INCLUDES = ul(['Airport meet-and-greet and departure transfer.', 'A private car with a driver on tour days, up to 8 hours a day; the price includes fuel, parking and road tolls. Long day trips are priced as full-day trips.', 'Transfers between cities and countries by private car.', 'Hotels to suit your budget (or no hotel, if you have booked your own stay).'])
EXCLUDES = ul(['Flight tickets and visas.', 'Entrance fees, cable cars and activities.', 'Internet SIM card.', 'A tour guide (available on request).'])
SCOPE = f'<h2>What is included and what is not</h2><div class="arcadia-service-scope"><h3>Included</h3>{INCLUDES}<h3>Not included</h3>{EXCLUDES}</div><p>We do not publish prices on programme pages; we send the price once we know your dates, the number of travellers and the hotel level. Every programme can be adjusted to your wishes.</p>'
VISA = 'The Czech Republic, Austria and Poland are all in the Schengen area, so one Schengen visa covers several countries in the same trip. UAE citizens are visa-exempt; other Gulf citizens apply several weeks before travel. We provide the hotel confirmations and itinerary that support the application; visa issuance is not part of our services.'

P = {}

q = [('Does the driver speak Arabic or English?', 'You choose. On the day tours in Prague, Vienna, Krakow and Zakopane we provide an Arabic speaking driver or an English speaking driver; tell us your preference when you book and we confirm it. Airport transfer drivers speak English. In Paris and Amsterdam we confirm the language of the driver when you book.'),
     ('Can I book the car and airport pick-up without a hotel?', 'Yes. This service is for travellers who booked their own hotel and only need the airport pick-up and a private car with a driver for the tour days.'),
     ('What does the car price include?', 'Fuel, parking, road tolls and the driver for up to 8 hours a day. It does not include entrance fees, cable cars or activities, or a tour guide, who can be added on request.'),
     ('How many people fit in the car?', 'In Vienna, a van with a driver for up to 7 people. In Prague, cars for families and coaches for larger groups. Tell us the number of travellers and bags and we choose the right vehicle.'),
     ('Can the car take us between countries?', 'Yes. We drive you by private car from Zakopane to Prague (about 540 km) and from Prague to Vienna (about 330 km) within one trip and one Schengen visa.')]
P['drv'] = dict(slug='private-driver-in-europe', parent=None, fm='prague-old-town-square',
    title='Private Driver in Europe: Prague, Vienna, Krakow, Paris and Amsterdam',
    seo='Private Driver in Prague, Vienna, Krakow, Paris & Amsterdam',
    desc='Private car with a driver and airport pick-up in Prague, Vienna, Krakow, Paris and Amsterdam, with no hotel booking needed. Arabic-speaking tour drivers; fuel, parking and tolls included.',
    kw='private driver in Prague', faq=q, content=(
        '<p>Booked your own hotel and need someone to meet you at the airport and drive you on the tours? Arcadia provides a <strong>private car with a driver</strong> and airport pick-up in five European cities, with no requirement to book the hotel through us. On the day tours you choose <strong>an Arabic speaking driver or an English speaking driver</strong>, and the price includes fuel, parking and road tolls, so there are no surprises on the road.</p>'
        + fig('prague-old-town-square', 'Old Town Square in Prague')
        + '<h2>Cities and services</h2>'
        + table(['City', 'What we provide', 'Notes'], [
            ['<strong>Prague</strong> (Czech Republic)', 'Airport pick-up and drop-off, car with driver, 8 day tours', 'Arabic-speaking driver on tours; coaches for groups'],
            ['<strong>Vienna</strong> (Austria)', 'Airport pick-up and drop-off, van with driver, 5 tours including Hallstatt and Salzburg', 'Up to 7 people'],
            ['<strong>Krakow and Zakopane</strong> (Poland)', 'Airport pick-up and drop-off, car with driver, tours of Krakow, Zakopane and the Slovak countryside', 'Arabic- or English-speaking driver, subject to availability'],
            ['<strong>Paris</strong> (France)', 'Airport pick-up and drop-off and a car with a driver', 'Car service only, no ready-made programmes'],
            ['<strong>Amsterdam</strong> (Netherlands)', 'Airport pick-up and drop-off and a car with a driver', 'Car service only, no ready-made programmes']])
        + '<h2>Arabic or English speaking driver in Prague: the day tours</h2><p>Eight tours to choose from according to the length of your stay, each a full day by private car:</p>'
        + ul(['<strong>Prague Castle, Charles Bridge and the Old Town:</strong> the castle, St Vitus Cathedral and Golden Lane, then the bridge and the Astronomical Clock.',
              '<strong>Karlovy Vary:</strong> the town of hot mineral springs, with the funicular up to Diana Tower (about 130 km).',
              '<strong>Cesky Krumlov:</strong> the UNESCO-listed town on the Vltava (about 175 km, a long day).',
              '<strong>Karlstejn and Konopiste castles</strong> in the forests near Prague.',
              '<strong>Kutna Hora</strong>, the silver town, and St Barbara\'s Cathedral.',
              '<strong>Dresden, Germany:</strong> a day trip across the border on the same visa.',
              '<strong>Spindleruv Mlyn mountain resort:</strong> cable car and scenery, and skiing from December to March.',
              '<strong>River cruise and shopping in Prague:</strong> a boat on the Vltava, then Parizska Street or the outlet village.'])
        + f'<p>The full day-by-day plan is in <a href="{U["czp"]}">Czech Republic tour programmes</a>, and the destination overview in <a href="{U["cz"]}">Tourism in the Czech Republic</a>.</p>'
        + fig('vienna-stephansdom', 'Horse carriages in front of St Stephen\'s Cathedral in Vienna')
        + '<h2>Arabic or English speaking driver in Vienna: the day tours</h2>'
        + ul(['<strong>Schonbrunn Palace and historic central Vienna:</strong> the palace and gardens, St Stephen\'s Cathedral, the Hofburg and the Graben.',
              '<strong>The Prater, the Danube Tower and shopping:</strong> the historic giant wheel, then Mariahilfer Strasse or the outlet village.',
              '<strong>The Vienna Woods and Kahlenberg hill</strong>, with the town of Baden.',
              '<strong>Hallstatt and its lake:</strong> a long day trip from Vienna (about 290 km each way).',
              '<strong>Salzburg:</strong> the old town and the Mirabell gardens (about 300 km each way).'])
        + f'<p>Details in <a href="{U["at"]}">Tourism in Austria</a>.</p>'
        + '<h2>Paris, Amsterdam and Krakow</h2>'
        + f'<p>In <strong>Paris</strong> and <strong>Amsterdam</strong> we provide airport pick-up and drop-off and a car with a driver for your transfers and city tours, without ready-made programmes. In <strong>Krakow and Zakopane</strong> the car is part of our <a href="{U["pl"]}">Poland</a> programmes and is also available on its own.</p>'
        + fig('amsterdam-canal', 'Canal and bridge in Amsterdam')
        + '<h2>What the price includes</h2><h3>Included</h3>'
        + ul(['The private car and driver for up to 8 hours a day (long trips such as Hallstatt and Cesky Krumlov take longer and are priced in advance).', 'Fuel, parking and road tolls.', 'Airport pick-up and drop-off if you request them.'])
        + '<h3>Not included</h3>' + ul(['Entrance fees, cable cars and activities.', 'A tour guide (on request).', 'Hotels, flights, visas and the internet SIM card.'])
        + '<h2>How to book</h2>' + ul(['Send the city, your arrival and departure dates, and the number of travellers and bags.', 'Send the flight number so we can arrange the airport pick-up.', 'Choose the tours you want, and we send the price and the confirmation.'])
        + f'<p>Want more than one country in a single trip? See <a href="{U["eu"]}">Europe multi-country trips</a>.</p>'
        + faq_html(q) + cta('Request a private driver in Europe', 'Send the city, the dates and the number of travellers, and we reply with the price within one working day.', 'Hello Arcadia, I would like a private car with a driver in Europe')))

q = [('Is the Czech Republic suitable for Gulf families?', 'Yes. Prague is safe and walkable, the day trips from it are short, and you have a private car with an Arabic-speaking driver on the tours.'),
     ('How many days are enough?', 'Six days cover Prague with Karlovy Vary and Cesky Krumlov. For a longer holiday, add Poland or Austria in the same trip.'),
     ('What is the currency?', 'The Czech koruna, not the euro. Bank cards are accepted almost everywhere; carry a little cash for markets.'),
     ('Do I need a visa?', 'The Czech Republic is in the Schengen area. UAE citizens are exempt; other Gulf citizens need a Schengen visa, which also covers Poland and Austria. Visa issuance is not part of our services.'),
     ('Is halal food available in Prague?', 'Yes. Central Prague has Turkish, Arab and Indian halal restaurants, and the city has a prayer room in the centre and a mosque in the suburbs. Your driver will point you to the nearest.')]
P['cz'] = dict(slug='tourism-in-czech-republic', parent=None, fm='prague-panorama',
    title='Tourism in the Czech Republic: Prague, Karlovy Vary and Cesky Krumlov',
    seo='Czech Republic Tours for Families: Prague and Beyond | Arcadia',
    desc='Czech Republic holidays for Gulf families: Prague, Karlovy Vary and Cesky Krumlov by private car with an Arabic-speaking tour driver, a 6-day plan, best seasons and halal food.',
    kw='tourism in the Czech Republic', faq=q, content=(
        '<p><strong>The Czech Republic</strong> packs into a short trip what Gulf families look for in Europe: a beautiful historic city that is easy to walk, hot springs and castles in the forests, and prices below Western Europe. Arcadia meets you at Prague airport and provides a private car with an <strong>Arabic-speaking driver on the tours</strong> and a programme you can adjust as you wish.</p>'
        + fig('prague-panorama', 'Prague panorama over the Vltava')
        + '<h2>Why the Czech Republic for a Gulf family?</h2>'
        + ul(['<strong>Short distances:</strong> the main sights are one to two hours from Prague, so you sleep in one hotel for the whole trip.', '<strong>A private car, not public transport:</strong> the price includes fuel, parking and road tolls.', '<strong>One Schengen visa:</strong> add Poland, Austria or a day in Dresden, Germany.', '<strong>Summer and winter:</strong> mild weather in summer, Christmas markets and skiing in winter.'])
        + '<h2>Cities and main sights</h2>'
        + '<h3>Prague</h3><p>Prague Castle, St Vitus Cathedral and Golden Lane, then the historic Charles Bridge, the Old Town Square and the Astronomical Clock. For a relaxed day, a boat trip on the Vltava and shopping on Parizska Street, at Palladium or in the outlet village.</p>'
        + '<h3>Karlovy Vary</h3>' + fig('karlovy-vary', 'A street in Karlovy Vary') + '<p>The town of hot mineral springs, about 130 km from Prague: walk among the historic colonnades, taste the spring water, then take the funicular up to Diana Tower for the view.</p>'
        + '<h3>Cesky Krumlov</h3>' + fig('cesky-krumlov', 'Cesky Krumlov from above') + '<p>A UNESCO-listed town on the Vltava with red roofs, a castle and a tower above them. It is about 175 km from Prague and the most beautiful day trip in the country.</p>'
        + '<h3>Other tours from Prague</h3>' + ul(['Karlstejn and Konopiste castles in the forests.', 'Kutna Hora, the silver town, and St Barbara\'s Cathedral.', 'Dresden, Germany: a day trip across the border on the same visa.', 'Spindleruv Mlyn mountain resort: cable car and scenery, and skiing from December to March.'])
        + '<h2>Suggested programme: 6 days / 5 nights in Prague</h2>'
        + table(['Day', 'Programme'], [['1', 'Arrival, meet-and-greet at Prague airport and transfer to the hotel'], ['2', 'Prague Castle, Charles Bridge and the Old Town'], ['3', 'Karlovy Vary, the town of hot springs'], ['4', 'Cesky Krumlov, the historic town'], ['5', 'River cruise and shopping in Prague'], ['6', 'Transfer to the airport and departure']])
        + f'<p>The day-by-day details and the tours you can swap are in <a href="{U["czp"]}">Czech Republic tour programmes</a>.</p>'
        + SCOPE
        + '<h2>Best time to visit</h2>'
        + ul(['<strong>May to September:</strong> mild weather and long days, the family season.', '<strong>Late November and December:</strong> Christmas markets in Prague\'s squares.', '<strong>December to March:</strong> snow and skiing at Spindleruv Mlyn.', '<strong>April and October:</strong> quieter and less crowded.'])
        + '<h2>Tips for Arab and Muslim travellers</h2>'
        + f'<h3>Halal food</h3><p>Central Prague has Turkish, Arab and Indian halal restaurants, and the city has a prayer room and a mosque. On day trips your driver points you to suitable restaurants on the way.</p><h3>Visa</h3><p>{VISA}</p><h3>Money and getting around</h3><p>The currency is the Czech koruna, not the euro, and cards are accepted almost everywhere. Central Prague is walkable, and trips outside it are by private car.</p>'
        + '<h2>Add another country in the same trip</h2>'
        + f'<p>Prague to Vienna is about 330 km by private car, and Zakopane in Poland to Prague about 540 km. See the <a href="{U["plcz"]}">Poland and Czech Republic programme</a>, the <a href="{U["czat"]}">Czech Republic and Austria programme</a>, and all routes in <a href="{U["eu"]}">Europe multi-country trips</a>. If you booked your own hotel: <a href="{U["drv"]}">private driver in Europe</a>.</p>'
        + faq_html(q) + cta('Request the Czech Republic programme', 'Send your dates, the number of travellers and the children\'s ages, and we send the programme and price within one working day.', 'Hello Arcadia, I would like the Czech Republic programme')))

q = [('Can the programme be changed?', 'Yes. Swap any day for another tour from our list, such as Kutna Hora, Karlstejn Castle or Dresden, and add or remove days.'),
     ('How long is a day tour?', 'About 8 hours by private car. Cesky Krumlov, Dresden and Spindleruv Mlyn are longer, about 10 hours.'),
     ('Is the price shown in the programme?', 'No. We send the price once we know your dates, the number of travellers and the hotel level, because prices change with the season.'),
     ('Are castle tickets and cable cars included?', 'No. Entrance fees, cable cars and the boat are paid on the spot, and the driver helps you buy them.')]
P['czp'] = dict(slug='czech-republic-tour-programmes', parent='cz', fm='cesky-krumlov',
    title='Czech Republic Tour Programmes: Prague in 6 Days, Day by Day',
    seo='Prague 6-Day Itinerary: Czech Republic Tour Programme | Arcadia',
    desc='A 6-day, 5-night Prague itinerary day by day: Prague Castle and Charles Bridge, Karlovy Vary, Cesky Krumlov, and a river cruise with shopping, by private car with an Arabic-speaking driver.',
    kw='Prague 6-day itinerary', faq=q, content=(
        '<p>This is Arcadia\'s <strong>tour programme for Prague and its surroundings</strong>: 6 days and 5 nights in one Prague hotel, with four tour days by private car with an Arabic-speaking driver. Arrival and departure are through Prague airport, and the programme can be adjusted to your wishes.</p>'
        + table(['Duration', 'Stay', 'Airport', 'Tour days'], [['6 days / 5 nights', '5 nights in Prague', 'Arrival and departure: Prague airport', '4']])
        + fig('prague-old-town-square', 'Old Town Square in Prague')
        + '<h2>The programme day by day</h2>'
        + '<h3>Day 1: Arrival</h3><p>Meet-and-greet at Prague airport and transfer to the hotel, then check-in and rest.</p>'
        + '<h3>Day 2: Prague Castle, Charles Bridge and the Old Town</h3><p>Prague Castle, St Vitus Cathedral and Golden Lane, then down to the historic Charles Bridge and on foot to the Old Town Square and the Astronomical Clock, with free time to stroll and take photos in the city centre.</p>'
        + '<h3>Day 3: Karlovy Vary, the town of hot springs</h3><p>A trip to Karlovy Vary, famous for its hot mineral springs: walk among the historic colonnades and taste the spring water, then take the funicular up to Diana Tower for the view over the town, with free time in the market and cafes.</p>'
        + '<h3>Day 4: Cesky Krumlov, the historic town</h3>' + fig('cesky-krumlov', 'Cesky Krumlov from above') + '<p>A trip to UNESCO-listed Cesky Krumlov: the old town on the banks of the Vltava, the castle courtyards and the tower above the red roofs, with free time for shopping and cafes.</p>'
        + '<h3>Day 5: River cruise and shopping in Prague</h3><p>An easy day in Prague that starts with a boat trip on the Vltava to see the city from the water, then shopping on Parizska Street and at Palladium, or a visit to the outlet village, with a free evening.</p>'
        + '<h3>Day 6: Departure</h3><p>Check-out and transfer to Prague airport for departure.</p>'
        + '<h2>Tours you can add or swap</h2>'
        + table(['Tour', 'What you see', 'Note'], [
            ['Karlstejn and Konopiste castles', 'A Gothic castle on a hill in the forest, then Konopiste chateau and its gardens', 'Close to Prague'],
            ['Kutna Hora, the silver town', 'A UNESCO-listed historic town and St Barbara\'s Cathedral', 'About 80 km'],
            ['Dresden, Germany', 'The old town, the Frauenkirche, the Zwinger and the banks of the Elbe', 'About 150 km, same visa'],
            ['Spindleruv Mlyn mountain resort', 'Mountain scenery and cable car; skiing and sledging in winter', 'Snow activities December to March']])
        + SCOPE
        + '<h2>Longer programmes that combine the Czech Republic with other countries</h2>'
        + f'<p>For a longer trip, combine Prague with Krakow and Zakopane in the <a href="{U["plcz"]}">11-day Poland and Czech Republic programme</a>, with Vienna in the <a href="{U["czat"]}">8-day Czech Republic and Austria programme</a>, or all three in <a href="{U["all3"]}">13 days</a>. The destination overview is in <a href="{U["cz"]}">Tourism in the Czech Republic</a>.</p>'
        + faq_html(q) + cta('Request the price of the Prague programme', 'Send your dates, the number of travellers and the hotel level you prefer, and we send the price within one working day.', 'Hello Arcadia, I would like the price of the 6-day Prague programme')))

q = [('How many days are enough for Vienna?', 'Three to four nights cover Vienna\'s sights. Add a day for each of Hallstatt and Salzburg.'),
     ('Can Hallstatt be visited from Vienna in one day?', 'Yes, but it is a long trip: about 290 km each way and a full day of about 12 hours by private car. We recommend an early start.'),
     ('How many people fit in the car in Vienna?', 'A van with a driver for up to 7 people. For larger groups, tell us the number and we look for a suitable solution.'),
     ('Is halal food available in Vienna?', 'Yes. Vienna has many Turkish and Arab halal restaurants, an Islamic centre and several mosques.'),
     ('Do you arrange stays in Zell am See or Innsbruck?', 'For now our Austria programmes are based in Vienna, with Hallstatt and Salzburg as day trips. We will announce stays outside Vienna when they are ready.')]
P['at'] = dict(slug='tourism-in-austria', parent=None, fm='vienna-schonbrunn',
    title='Tourism in Austria: Vienna with Day Trips to Hallstatt and Salzburg',
    seo='Vienna Tours for Families: Hallstatt and Salzburg | Arcadia',
    desc='Austria holidays for Gulf families: Vienna by private van with an Arabic-speaking tour driver, Schonbrunn and the Prater, and day trips to Hallstatt and Salzburg, with halal food tips.',
    kw='Vienna tours for families', faq=q, content=(
        '<p><strong>Austria</strong> with Arcadia starts in <strong>Vienna</strong>: imperial palaces, gardens, historic cafes and a calm city that suits families, with day trips to Hallstatt and Salzburg. We meet you at Vienna airport and provide a private van with an Arabic-speaking driver on the tours, for families of up to 7 people.</p>'
        + fig('vienna-schonbrunn', 'Schonbrunn Palace in Vienna')
        + '<h2>Why Vienna for a Gulf family?</h2>'
        + ul(['<strong>A comfortable city:</strong> clean, safe and full of large parks for children.', '<strong>Halal food is easy to find:</strong> many Turkish and Arab restaurants and several mosques.', '<strong>A private car with a driver:</strong> the price includes fuel, parking and road tolls.', '<strong>Easy to combine with Prague:</strong> about 330 km by private car on the same visa.'])
        + '<h2>Vienna sights and tours</h2>'
        + '<h3>Schonbrunn Palace and historic central Vienna</h3><p>The imperial Schonbrunn Palace and its gardens, then the city centre: St Stephen\'s Cathedral, the Hofburg and the Graben, with free time in Vienna\'s famous cafes.</p>'
        + '<h3>The Prater, the Danube Tower and shopping</h3>' + fig('vienna-prater', 'The Prater giant wheel in Vienna') + '<p>The Prater park and its historic giant wheel, then the Danube Tower for the view over the city and the river, followed by shopping on Mariahilfer Strasse or in the outlet village.</p>'
        + '<h3>The Vienna Woods and Kahlenberg hill</h3><p>A drive through the Vienna Woods up to Kahlenberg hill above the city and the Danube, then the quiet town of Baden and its gardens.</p>'
        + '<h2>Day trips from Vienna</h2>'
        + '<h3>Hallstatt and its lake</h3>' + fig('hallstatt', 'Hallstatt village on the lake') + '<p>A trip to the famous lakeside village of Hallstatt in the Alps: its lanes and the well-known viewpoint, with the option of a boat on the lake or the viewing platform. About 290 km each way, a full day of about 12 hours.</p>'
        + '<h3>Salzburg</h3>' + fig('salzburg', 'Salzburg and Hohensalzburg fortress') + '<p>A trip to Salzburg: the old town, the Mirabell gardens and Getreidegasse, with the option of going up to Hohensalzburg fortress above the city. About 300 km each way.</p>'
        + '<h2>Suggested programme in Vienna</h2>'
        + table(['Day', 'Programme'], [['1', 'Arrival, meet-and-greet at Vienna airport and transfer to the hotel'], ['2', 'Schonbrunn Palace and historic central Vienna'], ['3', 'The Prater, the Danube Tower and shopping'], ['4', 'Day trip to Hallstatt or Salzburg (optional)'], ['5', 'Transfer to the airport and departure']])
        + f'<p>Most guests combine Vienna with Prague: see the <a href="{U["czat"]}">8-day Czech Republic and Austria programme</a> and the <a href="{U["all3"]}">13-day Poland, Czech Republic and Austria programme</a>.</p>'
        + SCOPE
        + '<h2>Best time to visit Austria</h2>'
        + ul(['<strong>May to September:</strong> the best time for gardens, lakes and Hallstatt.', '<strong>Late November and December:</strong> Christmas markets in Vienna and Salzburg.', '<strong>Winter:</strong> Vienna is beautiful and quiet; Hallstatt is possible with shorter daylight.'])
        + '<h2>Tips for Arab and Muslim travellers</h2>'
        + f'<h3>Halal food</h3><p>Halal restaurants are plentiful in Vienna, especially Turkish and Arab ones, and the city has an Islamic centre and several mosques.</p><h3>Visa</h3><p>{VISA}</p><h3>Money and getting around</h3><p>The currency is the euro and cards are accepted everywhere. Your tours are by private van.</p>'
        + f'<p>If you booked your own hotel: <a href="{U["drv"]}">private driver in Europe</a>. All combined routes are in <a href="{U["eu"]}">Europe multi-country trips</a>.</p>'
        + faq_html(q) + cta('Request the Vienna programme', 'Send your dates and the number of travellers, and we send the programme and price within one working day.', 'Hello Arcadia, I would like the Vienna and Austria programme')))

q = [('Is one visa enough for several countries?', 'Yes. Poland, the Czech Republic and Austria are in the Schengen area, so one Schengen visa covers the whole trip. UAE citizens are exempt. Visa issuance is not part of our services.'),
     ('How do we travel between the countries?', 'By private car with the driver: Zakopane to Prague is about 540 km (about 6 hours with a lunch stop), and Prague to Vienna about 330 km (about 4 hours).'),
     ('Can the number of days be changed?', 'Yes. Every programme can be adjusted by adding or removing nights or swapping tours.'),
     ('Which airports do we use?', 'It depends on the route: arrival in Krakow or Prague and departure from Prague or Vienna. Flying out of a different airport saves you the road back.'),
     ('Are prices published?', 'No. We send the price once we know your dates, the number of travellers and the hotel level.')]
P['eu'] = dict(slug='europe-multi-country-trips', parent=None, fm='hallstatt',
    title='Europe Multi-Country Trips: Poland, the Czech Republic and Austria in One Trip',
    seo='Poland, Czech Republic and Austria by Private Car | Arcadia',
    desc='Multi-country Europe trips with Arcadia: Poland and the Czech Republic in 11 days, the Czech Republic and Austria in 8, or all three in 13, by private car on one Schengen visa.',
    kw='Poland Czech Republic Austria itinerary', faq=q, content=(
        '<p>One Schengen visa covers several countries, so why stop at one? Arcadia runs <strong>multi-country Europe trips</strong> between Poland, the Czech Republic and Austria by private car from city to city, with no trains and no carrying bags. You arrive at one airport and leave from another, so you do not lose a day driving back.</p>'
        + fig('hallstatt', 'Hallstatt village on the lake')
        + '<h2>The three routes</h2>'
        + table(['Route', 'Duration', 'Nights', 'Airports', 'Tour days'], [
            [f'<a href="{U["plcz"]}"><strong>Poland and the Czech Republic</strong></a>', '11 days / 10 nights', '2 Krakow + 4 Zakopane + 4 Prague', 'In: Krakow, out: Prague', '8'],
            [f'<a href="{U["czat"]}"><strong>The Czech Republic and Austria</strong></a>', '8 days / 7 nights', '4 Prague + 3 Vienna', 'In: Prague, out: Vienna', '5'],
            [f'<a href="{U["all3"]}"><strong>Poland, the Czech Republic and Austria</strong></a>', '13 days / 12 nights', '2 Krakow + 4 Zakopane + 3 Prague + 3 Vienna', 'In: Krakow, out: Vienna', '9']])
        + '<h2>Which route suits you?</h2>'
        + ul([f'<strong>You love nature and mountains with a historic city:</strong> <a href="{U["plcz"]}">Poland and the Czech Republic</a>, with four nights in Zakopane and then Prague.', f'<strong>You have one week and want two capitals:</strong> <a href="{U["czat"]}">the Czech Republic and Austria</a>, Prague and Vienna with Karlovy Vary and Cesky Krumlov.', f'<strong>A long holiday and you want it all:</strong> <a href="{U["all3"]}">all three countries</a> in 13 days.'])
        + '<h2>Distances between the cities</h2>'
        + table(['From', 'To', 'Distance', 'Approximate time'], [['Krakow airport', 'Zakopane', 'about 110 km', '2 hours'], ['Zakopane', 'Prague', 'about 540 km', '6 hours with a lunch stop'], ['Prague', 'Vienna', 'about 330 km', '4 hours']])
        + '<p>Long transfer days have no tours, and we stop for lunch and rest.</p>'
        + fig('prague-panorama', 'Prague panorama over the Vltava')
        + SCOPE
        + '<h2>The destinations in detail</h2>'
        + f'<p>Read about each destination: <a href="{U["pl"]}">Tourism in Poland</a>, <a href="{U["cz"]}">Tourism in the Czech Republic</a>, <a href="{U["at"]}">Tourism in Austria</a>. If you booked your own hotels and only need the car: <a href="{U["drv"]}">private driver in Europe</a>.</p>'
        + f'<h2>Visa</h2><p>{VISA}</p>'
        + faq_html(q) + cta('Request a multi-country Europe trip', 'Send the route you like, your dates and the number of travellers, and we send the programme and price within one working day.', 'Hello Arcadia, I would like a multi-country Europe trip')))


def route(key, slug, title, seo, desc, kw, fm, intro, summary, days, legs, why, q, msg, imgs):
    P[key] = dict(slug=slug, parent='eu', fm=fm, title=title, seo=seo, desc=desc, kw=kw, faq=q, content=(
        intro + '<p>You travel by private car with <strong>an Arabic or English speaking driver on the tours</strong>, as you prefer; airport transfer drivers speak English.</p>'
        + table(['Duration', 'Nights', 'Airports', 'Tour days'], [summary]) + fig(fm, imgs[0])
        + '<h2>Who is this route for?</h2>' + ul(why)
        + '<h2>The route day by day</h2>' + table(['Day', 'City', 'Programme'], days)
        + '<h2>Transfers between the cities</h2>' + ul(legs) + fig(imgs[1], imgs[2])
        + SCOPE + '<h2>Tour details</h2>'
        + f'<p>Each tour is described on the destination pages: <a href="{U["plp"]}">Poland programmes</a>, <a href="{U["czp"]}">Czech Republic programmes</a>, <a href="{U["at"]}">Austria and Vienna</a>. Compare the three routes in <a href="{U["eu"]}">Europe multi-country trips</a>.</p>'
        + faq_html(q) + cta('Request the price of this programme', 'Send your dates, the number of travellers and the hotel level, and we send the price within one working day.', msg)))


PL = [['1', 'Krakow', 'Arrival and meet-and-greet at Krakow airport'], ['2', 'Krakow', 'Historic Krakow: Wawel Castle and the Main Square'], ['3', 'Zakopane', 'Transfer to Zakopane, Gubalowka and the cable car'], ['4', 'Zakopane', 'The Slovak countryside, Zdiar village and the suspension bridge'], ['5', 'Zakopane', 'Lake Czorsztyn and the Dunajec river'], ['6', 'Zakopane', 'Poronin and the Koscieliska valley'], ['7', 'Prague', 'Transfer to Prague (no tour on this day)']]

route('plcz', 'poland-and-czech-republic', 'Poland and Czech Republic in 11 Days: Krakow, Zakopane and Prague',
      'Poland and Czech Republic 11-Day Itinerary by Car | Arcadia',
      'An 11-day Poland and Czech Republic itinerary: Krakow, Zakopane and the Slovak countryside, then Prague, Karlovy Vary and Cesky Krumlov, by private car with a driver.',
      'Poland and Czech Republic itinerary', 'cesky-krumlov',
      '<p>The <strong>Poland and Czech Republic programme</strong> combines the mountains and lodges of Zakopane with historic Prague in one trip: 11 days and 10 nights by private car from Krakow to Zakopane and on to Prague. A day tour from Zakopane to the Slovak countryside means three countries on one visa.</p>',
      ['11 days / 10 nights', '2 Krakow + 4 Zakopane + 4 Prague', 'In: Krakow airport, out: Prague airport', '8'],
      PL + [['8', 'Prague', 'Prague Castle, Charles Bridge and the Old Town'], ['9', 'Prague', 'Karlovy Vary, the town of hot springs'], ['10', 'Prague', 'Cesky Krumlov, the historic town'], ['11', 'Prague', 'Transfer to Prague airport and departure']],
      ['Krakow airport to the hotel in Krakow: meet-and-greet and transfer.', 'Krakow to Zakopane: about 110 km, with a tour the same day.', 'Zakopane to Prague: about 540 km, about 6 hours with a stop for lunch and rest.'],
      ['Families who want nature and mountains first, then a historic city.', 'Travellers who have seen Poland and want something new this time.', 'Those who prefer longer stays: 4 nights in Zakopane and 4 in Prague.'],
      [('Is the transfer from Zakopane to Prague tiring?', 'It is the longest day of the trip: about 540 km in about 6 hours by private car with a stop for lunch and rest, and no tour.'), ('Do we really visit Slovakia?', 'Yes. Day 4 is a trip to the Slovak countryside, Zdiar village and the suspension bridge, on the same Schengen visa.'), ('Can the route be reversed, starting in Prague?', 'Yes. We run it from Prague to Krakow if flights suit you better that way.'), ('Can Vienna be added?', 'Yes. See the 13-day Poland, Czech Republic and Austria programme.')],
      'Hello Arcadia, I would like the price of the 11-day Poland and Czech Republic programme', ['Cesky Krumlov from above', 'prague-old-town-square', 'Old Town Square in Prague'])

route('czat', 'czech-republic-and-austria', 'Czech Republic and Austria in 8 Days: Prague and Vienna',
      'Prague and Vienna 8-Day Itinerary by Private Car | Arcadia',
      'An 8-day Czech Republic and Austria itinerary: Prague, Karlovy Vary and Cesky Krumlov, then Vienna, Schonbrunn and the Prater, by private car between the two capitals.',
      'Prague and Vienna itinerary', 'vienna-schonbrunn',
      '<p>The <strong>Czech Republic and Austria programme</strong> is for travellers with one week who want two of Europe\'s finest capitals: 4 nights in Prague and 3 in Vienna, with the transfer between them by private car in about 4 hours. You arrive in Prague and leave from Vienna.</p>',
      ['8 days / 7 nights', '4 Prague + 3 Vienna', 'In: Prague airport, out: Vienna airport', '5'],
      [['1', 'Prague', 'Arrival and meet-and-greet at Prague airport'], ['2', 'Prague', 'Prague Castle, Charles Bridge and the Old Town'], ['3', 'Prague', 'Karlovy Vary, the town of hot springs'], ['4', 'Prague', 'Cesky Krumlov, the historic town'], ['5', 'Vienna', 'Transfer to Vienna and a free evening'], ['6', 'Vienna', 'Schonbrunn Palace and historic central Vienna'], ['7', 'Vienna', 'The Prater, the Danube Tower and shopping'], ['8', 'Vienna', 'Transfer to Vienna airport and departure']],
      ['Prague airport to the hotel: meet-and-greet and transfer.', 'Prague to Vienna: about 330 km, about 4 hours by private car.', 'Hotel to Vienna airport: departure transfer.'],
      ['Travellers with one week who want two cities.', 'Lovers of historic cities, palaces and shopping.', 'Families of up to 7 people (the van in Vienna).'],
      [('Can Hallstatt or Salzburg be added?', 'Yes. We add a day in Vienna for Hallstatt or Salzburg; each is a long day of about 12 hours.'), ('How long is the drive from Prague to Vienna?', 'About 4 hours by private car for roughly 330 km, with a short stop if needed.'), ('How many people does the programme suit?', 'Up to 7 people in one van in Vienna. For larger numbers, tell us so we can arrange a suitable solution.'), ('Is the currency the same in both countries?', 'No. The Czech Republic uses the koruna and Austria the euro; cards are accepted in both.')],
      'Hello Arcadia, I would like the price of the 8-day Czech Republic and Austria programme', ['Schonbrunn Palace in Vienna', 'prague-panorama', 'Prague panorama over the Vltava'])

route('all3', 'poland-czech-republic-austria', 'Poland, Czech Republic and Austria in 13 Days',
      'Poland, Czech Republic and Austria 13-Day Trip | Arcadia',
      'A 13-day Poland, Czech Republic and Austria programme: Krakow and Zakopane, Prague and Karlovy Vary, then Vienna, by private car between the three countries on one Schengen visa.',
      'Poland Czech Republic Austria 13 days', 'salzburg',
      '<p>The <strong>Poland, Czech Republic and Austria programme</strong> is our most complete Europe trip: 13 days and 12 nights that start in Krakow, continue to the mountains of Zakopane, pass through Prague and end in Vienna. Four cities and three countries (plus a day in the Slovak countryside) by private car on one Schengen visa.</p>',
      ['13 days / 12 nights', '2 Krakow + 4 Zakopane + 3 Prague + 3 Vienna', 'In: Krakow airport, out: Vienna airport', '9'],
      PL + [['8', 'Prague', 'Prague Castle, Charles Bridge and the Old Town'], ['9', 'Prague', 'Karlovy Vary, the town of hot springs'], ['10', 'Vienna', 'Transfer to Vienna and a free evening'], ['11', 'Vienna', 'Schonbrunn Palace and historic central Vienna'], ['12', 'Vienna', 'The Prater, the Danube Tower and shopping'], ['13', 'Vienna', 'Transfer to Vienna airport and departure']],
      ['Krakow to Zakopane: about 110 km, with a tour the same day.', 'Zakopane to Prague: about 540 km, about 6 hours with a lunch stop.', 'Prague to Vienna: about 330 km, about 4 hours.'],
      ['Travellers with a two-week holiday who want to see as much as possible without rushing.', 'Families who want variety: mountains, historic cities, palaces and shopping.', 'Families of up to 7 people (the van in Vienna).'],
      [('Is 13 days too long for children?', 'The programme is balanced: four nights in Zakopane for nature, only two long transfer days, and daytime tours by private car on the others.'), ('Where is Cesky Krumlov in this programme?', 'Prague has only three nights on this route, so we chose Karlovy Vary. It can be swapped for Cesky Krumlov, or a night can be added.'), ('Can Hallstatt be added?', 'Yes, by adding a day in Vienna for Hallstatt or Salzburg.'), ('Where do we arrive and depart?', 'Arrival at Krakow airport and departure from Vienna airport; the route can be reversed.')],
      'Hello Arcadia, I would like the price of the 13-day Poland, Czech Republic and Austria programme', ['Salzburg and Hohensalzburg fortress', 'vienna-prater', 'The Prater giant wheel in Vienna'])

DESC = {
    'drv': 'Private car with a driver and airport pick-up in Prague, Vienna, Krakow, Paris and Amsterdam. Arabic or English speaking driver; fuel and tolls included.',
    'cz': 'Czech Republic holidays for Gulf families: Prague, Karlovy Vary and Cesky Krumlov by private car with an Arabic or English speaking driver.',
    'czp': 'A 6-day Prague itinerary day by day: Prague Castle, Karlovy Vary, Cesky Krumlov and a river cruise, with an Arabic or English speaking driver.',
    'at': 'Austria for Gulf families: Vienna by private van with an Arabic or English speaking driver, Schonbrunn, the Prater, Hallstatt and Salzburg.',
    'eu': 'Multi-country Europe trips: Poland and the Czech Republic in 11 days, the Czech Republic and Austria in 8, or all three in 13, by private car.',
    'plcz': 'An 11-day Poland and Czech Republic itinerary: Krakow, Zakopane and the Slovak countryside, then Prague and Karlovy Vary, by private car.',
    'czat': 'An 8-day Czech Republic and Austria itinerary: Prague, Karlovy Vary and Cesky Krumlov, then Vienna, Schonbrunn and the Prater, by private car.',
    'all3': 'A 13-day Poland, Czech Republic and Austria trip: Krakow and Zakopane, Prague and Karlovy Vary, then Vienna, by private car on one Schengen visa.',
}


def fix(t):
    # A site snippet (WPCode 3863) rewrites the exact hyphenated phrase "Arabic-speaking" to "English-speaking" on
    # English pages. Owner's decision (2 Dec 2026): offer both languages, so the pages say
    # "Arabic or English speaking driver" (no hyphen), which the snippet leaves intact and matches both searches.
    for a, b in [('Arabic- or English-speaking driver, subject to availability', 'Arabic or English speaking driver, confirmed when you book'),
                 ('an Arabic-speaking tour driver', 'an Arabic or English speaking driver'),
                 ('Arabic-speaking tour drivers', 'Arabic or English speaking drivers'),
                 ('Arabic-speaking', 'Arabic or English speaking')]:
        t = t.replace(a, b)
    assert 'arabic-speaking' not in t.lower(), t[:80]
    return t


# Section navigation on the Czech hub: the Czech Republic is a standalone destination since 3 Dec 2026,
# so its hub links to every page of the section the way the Poland hub does.
def hubnav(title, more, cards):
    c = ''.join(f'<div style="background:#fff;border:1px solid #d7e0e8;border-radius:14px;padding:18px 20px"><h3 style="margin:0 0 6px;font-size:1.1em"><a href="{u}" style="color:{NAVY};text-decoration:none">{t}</a></h3><p style="margin:0 0 8px;color:#52606d;line-height:1.7;font-size:.95em">{d}</p><a href="{u}" style="color:#2E75B6;font-weight:700;text-decoration:none">{more}</a></div>' for t, d, u in cards)
    return f'<section class="arcadia-hub-nav" style="margin:26px 0"><h2>{title}</h2><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px">{c}</div></section>'


NAV = hubnav('Explore and plan your Czech Republic trip', 'Learn more →', [
    ('Czech Republic tour programmes', 'Prague in 6 days, day by day, with the tours you can add.', U['czp']),
    ('Prague for families', 'The main sights, how many days you need, where to stay and halal food.', S + 'prague-for-families/'),
    ('Day trips from Prague', 'Karlovy Vary, Cesky Krumlov and Dresden, with distances and timing.', S + 'day-trips-from-prague/'),
    ('Private driver in Prague', 'For travellers who booked their own hotel: airport pick-up and a private car for the tour days.', U['drv']),
    ('Poland and the Czech Republic, 11 days', 'Krakow and Zakopane, then Prague, in one trip.', U['plcz']),
    ('The Czech Republic and Austria, 8 days', 'Prague and Vienna by private car between the two capitals.', U['czat']),
    ('Poland, the Czech Republic and Austria, 13 days', 'The full route from Krakow to Vienna.', U['all3']),
])
assert P['cz']['content'].count('</figure>') >= 1
P['cz']['content'] = P['cz']['content'].replace('</figure>', '</figure>' + NAV, 1)

# "From the blog" line before the FAQ (added on the site on 2 Dec 2026 after the articles were published)
BLOG = {'prague': ('prague-for-families/', 'Prague for families'), 'trips': ('day-trips-from-prague/', 'Day trips from Prague'), 'vienna': ('vienna-for-families/', 'Vienna for families'),
        'hall': ('hallstatt-and-salzburg-from-vienna/', 'Hallstatt and Salzburg from Vienna'), 'route': ('poland-czech-republic-austria-route/', 'The best route between Poland, the Czech Republic and Austria')}
ALSO = {'cz': ['prague', 'trips', 'route'], 'czp': ['prague', 'trips'], 'at': ['vienna', 'hall'], 'eu': ['route', 'prague', 'vienna'], 'all3': ['route'], 'drv': ['trips', 'hall']}
for k, keys in ALSO.items():
    para = '<p class="arcadia-read-also"><strong>From the blog:</strong> ' + ' · '.join(f'<a href="{S}{BLOG[x][0]}">{BLOG[x][1]}</a>' for x in keys) + '.</p>'
    assert '<h2>Frequently asked questions</h2>' in P[k]['content']
    P[k]['content'] = P[k]['content'].replace('<h2>Frequently asked questions</h2>', para + '<h2>Frequently asked questions</h2>')
for k, v in P.items():
    v['desc'] = DESC[k]
    for f in ('title', 'seo', 'desc', 'content'):
        v[f] = fix(v[f])
    v['faq'] = [(fix(q), fix(x)) for q, x in v['faq']]
    assert len(v['desc']) <= 158 and len(v['seo']) <= 65, k
    v['content'] ='<!-- arcadia-europe-2026-12 -->\n<article class="arcadia-europe-2026" lang="en" dir="ltr">\n' + v['content'] + '\n</article>\n' + faq_ld(v['faq'])
    v.pop('faq')
    print(k, 'title', len(v['title']), '| seo', len(v['seo']), '| desc', len(v['desc']), '| chars', len(v['content']))
json.dump(P, open(__file__.replace('gen_en.py', 'pages-en.json'), 'w', encoding='utf-8'), ensure_ascii=False)
