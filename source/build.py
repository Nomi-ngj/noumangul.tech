"""Builds the pages of noumangul.tech.

    python3 build.py OUTDIR [PREVIEWFILE]

To show an email on the Contact page, set CONTACT_EMAIL before running it.
"""
import sys, re, html, json, os
out = sys.argv[1]
EMAIL = html.escape(os.environ.get('CONTACT_EMAIL', '').strip())
L = 'pathLength="100"'
P = dict(
 heart=f'<path {L} d="M12 20S4 15 4 9a4 4 0 0 1 8-1 4 4 0 0 1 8 1c0 6-8 11-8 11z"/><path {L} d="M7 11h3l1-3 2 6 1-3h3"/>',
 signal=f'<path {L} d="M12 21v-9M8 21h8"/><path {L} d="M8.5 8.5a5 5 0 0 1 7 0"/><path {L} d="M5.5 5.5a9 9 0 0 1 13 0"/><circle {L} cx="12" cy="11" r="1"/>',
 shield=f'<path {L} d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path {L} d="M9 12l2 2 4-4"/>',
 gem=f'<path {L} d="M7 4h10l4 6-9 11L3 10z"/><path {L} d="M3 10h18M9 10l3 11 3-11-3-6z"/>',
 lamb=f'<path {L} d="M7 15.5a3 3 0 0 1-1-5.700 3.500 3.500 0 0 1 5-3.300 3.500 3.500 0 0 1 5.700 1.700A3.700 3.700 0 0 1 15.500 15.500z"/><path {L} d="M8.500 15.500V20M14 15.500V20"/><path {L} fill="currentColor" d="M16.800 8.600c2.200-1.500 5 .1 4.700 2.400-.3 1.900-2.600 2.700-4.500 1.800z"/>',
 truck=f'<path {L} d="M2 6h12v10H2z"/><path {L} d="M14 9.500h4l4 3.500v3h-8"/><circle {L} cx="7" cy="18" r="2"/><circle {L} cx="17.500" cy="18" r="2"/>',
 power=f'<rect {L} x="6" y="2" width="12" height="20" rx="3"/><path {L} d="M13 6.500L9 12.500h6L11 18"/>',
 jeans='<path d="M7 3h10l1.500 18h-4.500l-2-11-2 11H5.500zM7 6.500h10"/>',
 video='<rect x="3" y="6" width="12" height="12" rx="3"/><path d="M15 11l6-3v8l-6-3M9 9v6M6 12h6"/>',
 pill='<rect x="2.5" y="8" width="19" height="8" rx="4" transform="rotate(-45 12 12)"/><path d="M9 9l6 6"/>',
 cart='<path d="M3 4h3l2 11h10l2-8H7"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
 paw='<path d="M12 12c-3 0-5 3-5 5s2 3 5 2c3 1 5 0 5-2s-2-5-5-5z"/><circle cx="5.5" cy="11" r="1.5"/><circle cx="9.5" cy="6.5" r="1.5"/><circle cx="14.5" cy="6.5" r="1.5"/><circle cx="18.5" cy="11" r="1.5"/>',
 cal='<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M4 10h16M9 3v4M15 3v4M9 15l2 2 4-4"/>',
 chat='<path d="M4 5h16v11H11l-5 4v-4H4zM8 10h.01M12 10h.01M16 10h.01"/>',
 flag='<path d="M5 21V4h14l-3 4 3 4H5M12 4v8M5 8h11"/>',
 car='<path d="M4 16v-4l2-5h12l2 5v4zM4 12h16"/><circle cx="8" cy="17" r="1.7"/><circle cx="16" cy="17" r="1.7"/>',
 bag='<path d="M5 8h14l1 12H4zM9 8a3 3 0 0 1 6 0"/>',
 tower='<rect x="7" y="2" width="10" height="20" rx="3"/><path d="M10 12l1.500 1.500L14.500 10"/>',
 box='<path d="M12 3l8 4.500v9L12 21l-8-4.500v-9zM4 7.500l8 4.500 8-4.500M12 12v9"/>',
 store='<path d="M4 10v10h16V10M3 10l2-6h14l2 6zM9 20v-5h6v5"/>',
 call='<path d="M6 3h3l2 5-2.500 1.500a11 11 0 0 0 6 6L16 13l5 2v3a3 3 0 0 1-3 3A15 15 0 0 1 3 6a3 3 0 0 1 3-3z"/>',
 cross='<path d="M9 4h6v5h5v6h-5v5H9v-5H4V9h5z"/>',
 mic='<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 people='<circle cx="9" cy="8" r="3.500"/><path d="M3 20c0-4 2.500-6 6-6s6 2 6 6M16 5a3.500 3.500 0 0 1 0 6.500M18 14.500c2 .8 3 2.700 3 5.500"/>',
 ticket='<path d="M3 7h18v3.500a1.500 1.500 0 0 0 0 3V17H3v-3.500a1.500 1.500 0 0 0 0-3zM14 7v2M14 11v2M14 15v2"/>',
 brief='<rect x="3" y="7" width="18" height="13" rx="3"/><path d="M9 7V4h6v3M3 12.500h18"/>',
 book='<path d="M12 6c-2-2-5-2-9-2v14c4 0 7 0 9 2 2-2 5-2 9-2V4c-4 0-7 0-9 2zM12 6v14"/>',
 clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/>',
 pulse='<path d="M2 12h5l3-8 4 16 3-8h5"/>',
 star='<path d="M12 3l2.700 5.800 6.300.8-4.600 4.300 1.200 6.300L12 17l-5.600 3.200 1.200-6.300L3 9.600l6.300-.8z"/>',
 plug='<path d="M8 3v5M16 3v5M5 8h14v3a7 7 0 0 1-14 0zM12 18v3"/>',
 pin='<path d="M12 21c-5-5.500-7-8.500-7-11.500a7 7 0 0 1 14 0c0 3-2 6-7 11.500z"/><circle cx="12" cy="9.500" r="2.500"/>',
 home='<path d="M3 11l9-8 9 8M5.500 9.500V20h13V9.500M12 11.500v5M9.500 14h5"/>',
 wave='<path d="M3 10v4M7 7v10M11 3v18M15 7v10M19 10v4"/>',
 building='<path d="M5 21V3h9v18M14 9h5v12M3 21h18M8.500 7h2M8.500 11h2M8.500 15h2"/>',
 search='<circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/>',
 keys='<path d="M6 5h.01M12 5h.01M18 5h.01M6 11h.01M12 11h.01M18 11h.01M6 17h.01M12 17h.01M18 17h.01" stroke-width="4"/>',
 quote='<path d="M4 13h5v5H4zM4 13c0-4 1.500-6 4-7M14 13h5v5h-5zM14 13c0-4 1.500-6 4-7"/>',
 vr='<path d="M3 7h18v10h-6l-3-3-3 3H3z"/>',
 leaf='<path d="M5 19C5 9 11 5 20 4c0 10-5 15-13 14M5 21c1-5 4-8 9-10"/>',
 mail='<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/>',
 phone='<rect x="7" y="2" width="10" height="20" rx="3"/><path d="M11 5h2"/>')

def glyph(k): return f'<svg class="g" viewBox="0 0 24 24" style="stroke-width:1.1" aria-hidden="true">{P[k]}</svg>'
two_phones = f'<svg class="g" viewBox="0 0 60 40" style="stroke-width:1.7" role="img" aria-label="Two phones exchanging a Bluetooth signal"><rect {L} x="3" y="5" width="16" height="30" rx="4"/><rect {L} x="41" y="5" width="16" height="30" rx="4"/><circle class="ping" cx="30" cy="20" r="9"/><path {L} d="M26 16l8 8-4 4V12l4 4-8 8"/></svg>'
def img(f, alt, w, h, lazy=True): return f'<img src="images/{f}.webp" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""}>'
S, A = (1211, 757), (1440, 900)
def shot(f, cap, alt, c, size=S, cls=''): return f'<figure class="win {cls}" style="--c:{c}">{img(f, alt, *size)}<figcaption>{cap}</figcaption></figure>'
def facts(r): return '<dl class="facts">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in r) + '</dl>'
def did(r): return '<ul class="did">' + ''.join(f'<li>{x}</li>' for x in r) + '</ul>'
def nxt(href, name, c): return f'<a class="next" style="--c:{c}" href="{href}.html">Next project<div class="big">{name}</div></a>'
pages = {}
def page(slug, title, desc, cls, body, nav=None): pages[slug] = dict(title=title, desc=desc, cls=cls, body=body, nav=nav)

# ---------- Home
page('index', 'Nouman Gul Junejo, iOS and web developer', 'Nouman Gul Junejo builds iPhone apps and websites. 10+ years of iOS, including the Dubai Health Authority app, UAE government apps and online stores.', 'coral', '''
<div class="hero"><div class="in"><div>
<h1 id="name" aria-label="Nouman Gul"><span aria-hidden="true">Nouman</span><span aria-hidden="true">Gul</span></h1>
<p class="lead">I build iPhone apps and websites. Over ten years in iOS, including health and government apps used across the UAE.</p>
<div class="btns"><a class="btn" href="contact.html">Start a project</a><a class="btn line" href="apps.html">See the apps</a></div></div>
<div class="phone"><div class="screen" id="screen"><div class="isle"></div><div class="bar" aria-hidden="true"><span id="clock">9:41</span><span>5G</span></div><div class="pager" id="pager" role="group" aria-label="My apps, swipe for more"></div><p class="hint">Swipe to see all __N__ apps</p><div class="dots" id="dots"></div><div class="dock" id="dock"></div><div class="app" id="app" role="region" aria-live="polite" aria-label="App details" hidden></div></div></div>
</div></div><script type="application/json" id="icons">''' + json.dumps(P) + '''</script><script type="application/json" id="projects">__PROJECTS__</script>
<a class="band" style="--c:#0a6e7a" href="app-dha.html"><div class="big">DHA</div><div><p>The Dubai Health Authority app. I led the iOS revamp.</p><p>Read the project</p></div></a>
<a class="band" style="--c:#8a5b00" href="app-thahabi.html"><div class="big">Thahabi</div><div><p>A marketplace for gold and jewellery, on the App Store.</p><p>Read the project</p></div></a>
<a class="band" style="--c:#4b1022" href="web-jadeed-dawaa.html"><div class="big">Jadeed Dawaa</div><div><p>An online herbal store in English and Urdu, with its own admin panel.</p><p>Read the project</p></div></a>
<section class="f-white"><div class="in"><h2>Three ways to work with me</h2><div class="three">
<div><h3>iPhone apps</h3><p>A new app, a rescue job on an old one, or a feature your team has no time for.</p></div>
<div><h3>Websites and stores</h3><p>A store your customers can order from and you can run yourself.</p></div>
<div><h3>Senior and lead roles</h3><p>Architecture, code reviews, mentoring and releases, alongside hands-on Swift.</p></div></div>
<a class="btn" href="services.html">See what each includes</a></div></section>''')

# ---------- Apps: name, what it is, years, subject, page
apps = [
 ('DHA', 'Dubai Health Authority’s app, revamped', '2023 to 2024', 'health', 'app-dha'),
 ('Thahabi', 'Gold and jewellery marketplace', '2024 to today', 'shop', 'app-thahabi'),
 ('Zabehaty', 'Fresh meat and livestock, delivered', '2026', 'shop', 'app-zabehaty'),
 ('Cargoo', 'Book a vehicle and track a delivery', '2026', 'travel', 'app-cargoo'),
 ('iPowerUp', 'Runs a solar charging phone case over Bluetooth', '2026', 'tools', 'app-ipowerup'),
 ('My TRA', 'UAE telecom services in Arabic and English', '2021 to 2023', 'gov', 'app-my-tra'),
 ('COVID-19 UAE', 'Bluetooth contact tracing for the Ministry of Health', '2021 to 2023', 'health', 'app-covid-19-uae'),
 ('UAE TRA', 'Complaints, spam blocking, coverage reports and device checks', '2021 to 2023', 'gov'),
 ('Virtual Doctor', 'Video and audio appointments for the Ministry of Health', '2020', 'health'),
 ('Pillway', 'Canadian pharmacy with medication reminders', '2019 to 2020', 'health'),
 ('Cloudamart', 'Shops, groceries, food and rides', '2019 to 2020', 'shop'),
 ('Cloudamart Agent', 'For the people delivering the orders', '2019 to 2020', 'shop'),
 ('Cloudamart Vendor', 'For the shops receiving the orders', '2019 to 2020', 'shop'),
 ('Cloud Driver', 'Rides and parcel deliveries for drivers', '2021 to 2022', 'travel'),
 ('Privé', 'Sustainable denim brand', '2021 to 2022', 'shop'),
 ('Link Vet', 'Text and video access to certified vets', '2019 to 2020', 'pets'),
 ('VetCare Hotline', 'Video vet calls', '2019 to 2020', 'pets'),
 ('Vets Plus More', 'Video vet calls and pet services nearby', '2019 to 2020', 'pets'),
 ('Hearsay Pro', 'Receives live messages on stage', '2021', 'social'),
 ('Hearsay Assist', 'Sends live messages to a performer', '2021', 'social'),
 ('Minivnt', 'Small events, tickets and guest tracking', '2018 to 2019', 'social'),
 ('RaceMapps', 'Motorsport events near or far', '2019', 'social'),
 ('Free Agents Only', 'Player matching and chat', '2018', 'social'),
 ('Haycoo', 'Event agendas, check-in and attendee chat', '', 'social'),
 ('GoodJob', 'Matches teachers and schools', '2018 to 2019', 'learn'),
 ('2ULearn', 'Mandarin lessons as a game', '2018 to 2019', 'learn'),
 ('5 Minutes Neurology', 'Clinical reference', '', 'learn'),
 ('Neurology Essentials', 'Clinical reference', '', 'learn'),
 ('Empowered', 'Mantra playlists', '2018', 'learn'),
 ('aGO', 'Electric car rental for on-demand drivers', '2017', 'travel'),
 ('Collegic Nav', 'Directions around a college campus', '', 'travel'),
 ('Clinic On Wheels', 'Home visits from verified practitioners', '', 'health'),
 ('Hearing Test', 'Checks your hearing range', '', 'health'),
 ('Operty', 'Property management', '', 'tools'),
 ('CallToSearch', 'Live search experts by phone', '', 'tools'),
 ('iDialer', 'Custom dial pads', '', 'tools'),
 ('Infi Quotes', 'Quotations from great thinkers', '', 'tools'),
 ('Universal VR Player', '360 degree video', '', 'tools')]
# The phone on the home page: name, label under the icon, colour, icon. In swipe order, 16 to a screen.
PHONE = [
 ('DHA', 'DHA', '#0a6e7a', 'heart'), ('My TRA', 'My TRA', '#4632c8', 'signal'), ('COVID-19 UAE', 'COVID-19', '#b5301a', 'shield'), ('Thahabi', 'Thahabi', '#8a5b00', 'gem'),
 ('Zabehaty', 'Zabehaty', '#1d6b3a', 'lamb'), ('Cargoo', 'Cargoo', '#123a7a', 'truck'), ('iPowerUp', 'iPowerUp', '#7a5200', 'power'), ('Privé', 'Privé', '#33407a', 'jeans'),
 ('Virtual Doctor', 'Doctor', '#1d5fbf', 'video'), ('Pillway', 'Pillway', '#a3206a', 'pill'), ('Cloudamart', 'Cloudamart', '#0c6b45', 'cart'), ('Link Vet', 'Link Vet', '#7a3f12', 'paw'),
 ('Minivnt', 'Minivnt', '#6a2a9c', 'cal'), ('Hearsay Pro', 'Hearsay', '#6d3b9e', 'mic'), ('RaceMapps', 'RaceMapps', '#a1261f', 'flag'), ('Cloud Driver', 'Driver', '#22566e', 'car'),
 ('UAE TRA', 'UAE TRA', '#2b4bb8', 'tower'), ('Hearsay Assist', 'H. Assist', '#5a2350', 'chat'), ('Cloudamart Agent', 'CM Agent', '#0b5a5e', 'box'), ('Cloudamart Vendor', 'CM Vendor', '#3f6212', 'store'),
 ('VetCare Hotline', 'VetCare', '#9a3412', 'call'), ('Vets Plus More', 'Vets Plus', '#8f1d4f', 'cross'), ('Free Agents Only', 'Free Agents', '#1e4e8c', 'people'), ('Haycoo', 'Haycoo', '#7c2d8f', 'ticket'),
 ('GoodJob', 'GoodJob', '#14532d', 'brief'), ('2ULearn', '2ULearn', '#b02a1c', 'book'), ('aGO', 'aGO', '#166534', 'plug'), ('Collegic Nav', 'Collegic', '#3b3fae', 'pin'),
 ('Clinic On Wheels', 'Clinic', '#0a6478', 'home'), ('Operty', 'Operty', '#5b4a12', 'building'), ('5 Minutes Neurology', '5 Minutes', '#5b21b6', 'clock'), ('Neurology Essentials', 'Neurology', '#831843', 'pulse'),
 ('Empowered', 'Empowered', '#9c4a00', 'star'), ('Hearing Test', 'Hearing', '#0f5f8a', 'wave'), ('CallToSearch', 'CallSearch', '#374151', 'search'), ('iDialer', 'iDialer', '#1f6f4a', 'keys'),
 ('Infi Quotes', 'Infi Quotes', '#6b2f2f', 'quote'), ('Universal VR Player', 'VR Player', '#2e2a6b', 'vr')]
ROLE = {'DHA': 'Lead iOS developer', 'My TRA': 'Team lead', 'Thahabi': 'Lead iOS developer', 'COVID-19 UAE': 'Built in one week'}
by = {a[0]: a for a in apps}
assert sorted(by) == sorted(x[0] for x in PHONE), 'the phone and the Apps page list different apps'
def tile(n, short, colour, icon):
    a = by[n]; meta = ', '.join(x for x in (ROLE.get(n), a[2]) if x)
    return [short, 'Dubai Health Authority' if n == 'DHA' else n, colour, meta, a[1] + '.', icon] + ([a[4] + '.html', 'Read the project'] if len(a) > 4 else [])
pages['index']['body'] = pages['index']['body'].replace('__PROJECTS__', json.dumps([tile(*x) for x in PHONE])).replace('__N__', str(len(apps)))
cats = [('all', 'All'), ('health', 'Health'), ('gov', 'Government'), ('shop', 'Shopping'), ('social', 'Events and social'), ('travel', 'Travel and delivery'), ('pets', 'Pets'), ('learn', 'Learning'), ('tools', 'Tools')]
rows = ''.join(f'<li data-c="{a[3]}"><h2>' + (f'<a href="{a[4]}.html">{a[0]}</a>' if len(a) > 4 else a[0]) + f'</h2><p>{a[1]}</p><p class="y">{a[2]}</p></li>' for a in apps)
btns = ''.join(f'<button type="button" data-f="{a}" aria-pressed="{"true" if a == "all" else "false"}">{b}</button>' for a, b in cats)
page('apps', 'iPhone apps by Nouman Gul Junejo', 'Apps by iOS developer Nouman Gul Junejo: DHA, My TRA, COVID-19 UAE, Thahabi and many more, sorted by subject.', 'pink', f'''<div class="open"><div class="in"><h1>Apps people count on</h1><p class="lead">Some of these I led, and some I shipped as part of a team. The underlined ones have their own page.</p></div></div>
<section style="padding-top:0"><div class="in"><div class="filters" id="filters" role="group" aria-label="Filter apps">{btns}</div><ul class="list" id="list">{rows}</ul></div></section>''', 'apps')

# ---------- App projects
def case(title, lead, art, f, head, items, extra, n):
    return f'''<div class="open case"><div class="in"><h1>{title}</h1><div class="art">{art}</div><p class="lead">{lead}</p></div></div>
<section class="f-white"><div class="in">{facts(f)}</div></section>
<section class="f-pink"><div class="in two"><h2>{head}</h2>{did(items)}</div></section>{extra}{n}'''
def more(h, t): return f'<section class="f-white"><div class="in two"><h2>{h}</h2><p class="lead">{t}</p></div></section>'
TH = 'https://apps.apple.com/us/app/thahabi-%D8%B0%D9%87%D8%A8%D9%8A/id6477445687'
page('app-dha', 'DHA app, a project by Nouman Gul Junejo', 'How Nouman Gul Junejo led the iOS revamp of the Dubai Health Authority app at Nano Health Suite.', 'dha',
 case('Dubai Health Authority', 'I led iOS on the revamp of the official DHA app.', glyph('heart'),
 [('My role', 'Lead iOS developer'), ('When', 'Sep 2023 to Jul 2024'), ('Company', 'Nano Health Suite, Dubai'), ('Where to find it', '<a href="https://apps.apple.com/pk/app/dha/id6471334093">App Store</a>')],
 'What I did', ['Led development of the new version, and designed and built new features.', 'Reviewed, merged and optimised the team’s code, and pushed for unit tests.', 'Set up Git-based CI/CD with DevOps, so every release followed the same path.', 'Secured services with SSL certificates to keep traffic encrypted.', 'Worked with other teams on API integration, security and performance.'], '', nxt('app-my-tra', 'My TRA', '#4632c8')), 'apps')
page('app-my-tra', 'My TRA app, a project by Nouman Gul Junejo', 'How Nouman Gul Junejo led the team behind My TRA, a UAE telecom regulator app in Arabic and English.', 'tra',
 case('My TRA', 'The UAE telecom regulator’s app, in Arabic and English. I led the team.', glyph('signal'),
 [('My role', 'Team lead'), ('When', 'Aug 2021 to Feb 2023'), ('Company', 'Neusol, Dubai'), ('Architecture', 'VIPER')],
 'What I did', ['Led the team, and handled communication and open issues with other teams.', 'Built on VIPER so the code could grow and be tested in small parts.', 'Delivered the app in both Arabic and English.', 'Integrated UAE Pass, the national digital identity.', 'Added multicolour themes across the app.'],
 more('Its older sibling', 'I also worked on UAE TRA, where people report poor coverage, block SMS spam, check a phone by its IMEI and look up .ae domains. I built REST API features and fixed bugs there.'), nxt('app-covid-19-uae', 'COVID-19 UAE', '#b5301a')), 'apps')
page('app-covid-19-uae', 'COVID-19 UAE app, a project by Nouman Gul Junejo', 'COVID-19 UAE, a Bluetooth contact tracing app for the Ministry of Health, built in one week.', 'covid',
 case('<span style="white-space:nowrap">COVID-19</span> UAE', 'A contact tracing app for the UAE Ministry of Health, built in one week.', two_phones,
 [('Client', 'Ministry of Health UAE'), ('When', 'Mar 2021 to Apr 2023'), ('Company', 'Neusol, Dubai'), ('Time to build', 'One week')],
 'How it works', ['Two phones near each other swap secure, anonymous identifiers over Bluetooth.', 'It works between iPhone and Android.', 'Location runs in the background and records a stay of more than three minutes.'],
 more('More for the Ministry', 'In 2020 I worked on Virtual Doctor, which lists a patient’s appointments and connects them to a doctor by video or audio through Cisco Jabber.'), nxt('app-thahabi', 'Thahabi', '#8a5b00')), 'apps')
page('app-thahabi', 'Thahabi app, a project by Nouman Gul Junejo', 'Thahabi, a gold and jewellery marketplace for iPhone, led on iOS by Nouman Gul Junejo.', 'gold',
 case('Thahabi', 'A marketplace for buying and selling gold and jewellery, with secure payments and delivery.', glyph('gem'),
 [('My role', 'Lead iOS developer'), ('When', 'Sep 2024 to today'), ('Company', 'Oasis Livestock, Abu Dhabi'), ('Where to find it', f'<a href="{TH}">App Store</a>')],
 'What I do', ['Lead feature design and delivery in an Agile team.', 'Run code reviews and mentor junior developers.', 'Work with QA on fixes.', 'Tune performance and memory use.'], '', nxt('app-zabehaty', 'Zabehaty', '#1d6b3a')), 'apps')
page('app-zabehaty', 'Zabehaty app, a project by Nouman Gul Junejo', 'Zabehaty, an iPhone app for ordering fresh meat and livestock, worked on by Nouman Gul Junejo at Oasis Livestock.', 'farm',
 case('Zabehaty', 'Order fresh meat and livestock, choose the cut, and have it delivered.', glyph('lamb'),
 [('Company', 'Oasis Livestock, Abu Dhabi'), ('Built with', 'Swift, UIKit'), ('Languages', 'English and Arabic'), ('Where to find it', '<a href="https://apps.apple.com/app/id1227769641">App Store</a>')],
 'What’s in the app', ['Shop by category, search, save favourites and follow orders.', 'Cart and checkout, with card payments through PayTabs.', 'Sign in with Apple or Google, or with a one-time code.', 'Each feature lives in its own Swift package, so teams can change one without touching the rest.', 'Speed, memory and launch time checked with Xcode Instruments.'], '', nxt('app-cargoo', 'Cargoo', '#123a7a')), 'apps')
page('app-cargoo', 'Cargoo app, a project by Nouman Gul Junejo', 'Cargoo, an iPhone app for booking cargo deliveries and tracking them, worked on by Nouman Gul Junejo.', 'cargo',
 case('Cargoo', 'Book a vehicle, send your goods and follow them to the door.', glyph('truck'),
 [('Type', 'Cargo booking for customers'), ('Built with', 'Swift, UIKit'), ('Languages', 'English, Arabic, Persian, Pashto and Urdu'), ('Maps', 'Google Maps and Places')],
 'What’s in the app', ['A step-by-step booking: vehicle, pickup and drop-off on a map, items, then payment.', 'Pay online or in cash on delivery.', 'A shipment card on the home screen with five steps, from pending to delivered.', 'Order details that refresh by themselves when the status changes.', 'A half-finished booking can be saved and picked up later.', 'Sign in by phone, email, Google, Facebook, Apple or Face ID.'], '', nxt('app-ipowerup', 'iPowerUp', '#260a20')), 'apps')
page('app-ipowerup', 'iPowerUp app, a project by Nouman Gul Junejo', 'The iPhone app for the iPowerUp solar charging case, connected over Bluetooth, worked on by Nouman Gul Junejo.', 'solar',
 case('iPowerUp', 'The app for a phone case that charges from the sun.', glyph('power'),
 [('Type', 'Companion app for a device'), ('Built with', 'Swift, UIKit'), ('Connection', 'Bluetooth Low Energy'), ('Accounts', 'Firebase')],
 'What’s in the app', ['Finds the case over Bluetooth and keeps the two in sync.', 'Shows battery level, temperature and solar current.', 'Turns phone charging on and off with a slider.', 'Keeps a history of solar, USB and phone charging.', 'Updates the software inside the case.'], '', nxt('web-jadeed-dawaa', 'Jadeed Dawaa', '#4b1022')), 'apps')

# ---------- Websites
page('websites', 'Websites by Nouman Gul Junejo', 'Online stores by Nouman Gul Junejo: Jadeed Dawaa and ASLI Herbals, both built with Next.js and their own admin panels.', 'wine', f'''<div class="open"><div class="in"><h1>Stores their owners control</h1><p class="lead">Two live stores in Pakistan. Each has its own admin panel, so the owner can change almost anything without a developer.</p></div></div>
<section style="padding-top:0"><div class="in">
<article class="split shop"><a class="win" style="--c:var(--coral)" href="web-jadeed-dawaa.html" aria-label="Read about Jadeed Dawaa"><span>jadeeddawaa.com</span>{img('jadeed-dawaa', 'Jadeed Dawaa home page with its Pure Oils Collection', 1200, 740, False)}</a><div><h2>Jadeed Dawaa</h2><p>Herbal oils, syrups and hakeem consultations, in English and Urdu.</p><div class="btns"><a class="btn w" href="web-jadeed-dawaa.html">Read the project</a><a class="btn line" href="https://jadeeddawaa.com/en">Visit the store</a></div></div></article>
<article class="split shop r"><a class="win" style="--c:var(--sun)" href="web-asli-herbals.html" aria-label="Read about ASLI Herbals"><span>asliherbals.com</span>{img('asli-herbals', 'ASLI Herbals home page with its herbal hair oil', 1190, 662)}</a><div><h2>ASLI Herbals</h2><p>One hair oil, and one clear path from story to order.</p><div class="btns"><a class="btn w" href="web-asli-herbals.html">Read the project</a><a class="btn line" href="https://asliherbals.com">Visit the store</a></div></div></article></div></section>''', 'websites')
def web(title, lead, url, main, f, buyer, owner, shots, n):
    return f'''<div class="open"><div class="in"><h1>{title}</h1><div class="split"><div><p class="lead" style="margin-bottom:26px">{lead}</p><a class="btn w" href="{url}">Visit the store</a></div>{main}</div></div></div>
<section class="f-white"><div class="in">{facts(f)}</div></section>
<section class="f-pink"><div class="in two"><h2>For the customer</h2>{did(buyer)}</div></section>
<section class="f-white"><div class="in shots">{shots}</div></section>
<section class="f-sun"><div class="in two"><h2>For the owner</h2>{did(owner)}</div></section>{n}'''
page('web-jadeed-dawaa', 'Jadeed Dawaa store, a project by Nouman Gul Junejo', 'Jadeed Dawaa: a Next.js herbal store in English and Urdu with its own admin panel, by Nouman Gul Junejo.', 'wine',
 web('Jadeed Dawaa', 'A herbal remedies store for Pakistan that reads left to right in English and right to left in Urdu.', 'https://jadeeddawaa.com/en',
 shot('jadeed-dawaa', 'The home page', 'Jadeed Dawaa home page with its Pure Oils Collection', 'var(--coral)', (1200, 740)),
 [('Type', 'Online store'), ('Built with', 'Next.js, React, TypeScript, Tailwind CSS'), ('Motion', 'Framer Motion'), ('Data', 'SQLite, libSQL')],
 ['Checkout with cash on delivery, JazzCash, Easypaisa or bank transfer.', 'Order tracking, a wishlist, accounts and hakeem consultation requests.', 'An item flies to the cart and prices roll to the new total. Motion switches off for people who prefer less of it.'],
 ['Orders, products, stock, prices and reviews in one panel.', 'Delivery charges set city by city.', 'Translations for every word, and a new language goes live only when it is complete.', 'Colours, fonts, search titles and articles, all changed without code.', 'Automatic checks on types, translations and security whenever the code changes.'],
 shot('jadeed-urdu', 'The whole layout flips for Urdu', 'Jadeed Dawaa home page in Urdu, right to left', 'var(--coral)') + shot('jadeed-shop', 'The shop, with filters and sorting', 'Jadeed Dawaa shop page with filters', 'var(--coral)'), nxt('web-asli-herbals', 'ASLI Herbals', '#1f4a37')), 'websites')
page('web-asli-herbals', 'ASLI Herbals store, a project by Nouman Gul Junejo', 'ASLI Herbals: a one-product hair oil store with a full admin panel, built with Next.js by Nouman Gul Junejo.', 'leaf',
 web('ASLI Herbals', 'A store for one hair oil, from the ingredients to the order.', 'https://asliherbals.com',
 shot('asli-product', 'The product page', 'ASLI Herbals product page with pack choices', 'var(--sun)'),
 [('Type', 'One-product store'), ('Built with', 'Next.js, React, TypeScript, Tailwind CSS'), ('Motion', 'GSAP, Lenis'), ('Data', 'SQLite')],
 ['Pick a pack, with a lower price per bottle on bigger ones, and pay cash on delivery.', 'City and area lists for all of Pakistan, with shipping priced by distance.', 'An ingredient library, hair care guides and order tracking.', 'Room for reviews as screenshots, voice notes and videos.'],
 ['Orders, stock, sales, shipping and messages in one place.', 'Page texts, pictures, colours and fonts, with a preview beside them.', 'Translations with progress shown for each section.', 'Search titles, descriptions and share pictures for each page.'],
 shot('asli-ingredients', 'The ingredient library', 'ASLI Herbals ingredients page', 'var(--sun)', cls='wide') + shot('asli-admin-theme', 'Admin panel: colours and fonts', 'Admin page for colours and fonts', 'var(--sun)', A) + shot('asli-admin-translations', 'Admin panel: translations', 'Admin page for translations', 'var(--sun)', A), nxt('app-dha', 'DHA', '#0a6e7a')), 'websites')

# ---------- Services
def serv(t, l, items, href, b): return f'<article class="serv two"><h2>{t}</h2><div><p class="lead">{l}</p><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul><a class="btn" href="{href}.html">{b}</a></div></article>'
page('services', 'Services by Nouman Gul Junejo: iOS apps, websites, tech lead', 'Hire Nouman Gul Junejo for iPhone apps, online stores and websites, or senior and lead iOS roles.', 'sun', '<div class="open"><div class="in"><h1>What I can build for you</h1><p class="lead">Pick the one that sounds like you.</p></div></div><section style="padding-top:0"><div class="in">' +
 serv('iPhone apps', 'For an idea that needs a first version, or an app that needs saving.', ['New apps in Swift, SwiftUI and UIKit', 'Moving Objective-C code to Swift', 'Video, voice and chat with Twilio, Agora or Socket.IO', 'Crash fixing, performance and memory work', 'Apps that work with Bluetooth devices', 'Apps in English, Arabic and Urdu', 'App Store release'], 'apps', 'See my apps') +
 serv('Websites and online stores', 'For a business that wants to take orders and stay in control of its own site.', ['Shop, product pages, cart and checkout', 'Cash on delivery, JazzCash, Easypaisa and bank transfer', 'An admin panel for products, orders, prices and texts', 'English and Urdu, with room for more languages', 'WhatsApp contact and order tracking', 'Search titles and descriptions for every page'], 'websites', 'See my websites') +
 serv('Senior and lead roles', 'For a team that needs an iOS lead who still writes code.', ['Clean Architecture, MVVM and VIPER', 'Code reviews and mentoring', 'CI/CD pipelines and unit testing', 'Working with backend, QA and DevOps'], 'about', 'See my experience') + '</div></section>', 'services')

# ---------- About
R = [('Oasis Livestock, Abu Dhabi', 'Lead iOS developer, since Sep 2024', 2024.67, None, 'coral'), ('NGiDeveloper', 'Founder of my own iOS studio, since Jun 2024', 2024.42, None, 'coral'), ('Andela, remote', 'Senior iOS developer, freelance, since Dec 2022', 2022.92, None, 'coral'), ('Nano Health Suite, Dubai', 'Lead iOS developer, Sep 2023 to Jul 2024', 2023.67, 2024.58, 'wine'), ('Neusol, Dubai', 'Lead and senior iOS developer, Jan 2021 to Aug 2023', 2021, 2023.67, 'wine'), ('Invision Custom Solutions, Karachi', 'Senior iOS developer, Sep 2019 to Dec 2020', 2019.67, 2021, 'wine'), ('Digitonics Labs, Pakistan', 'Executive iOS developer, Jan 2018 to Sep 2019', 2018, 2019.72, 'wine'), ('Appxone', 'Intern, then junior iOS developer, Apr 2015 to Dec 2017', 2015.25, 2018, 'wine')]
tl = ''.join(f'<div class="row"><div><h3>{a}</h3><p>{b}</p></div><div class="track" aria-hidden="true"><i style="left:{(s-2015)/12*100:.2f}%;width:{((e or 2027)-s)/12*100:.2f}%;--c:var(--{c});--d:{(7-i)*70}ms"{"" if e else f" data-now={s}"}></i></div></div>' for i, (a, b, s, e, c) in enumerate(R))
page('about', 'About Nouman Gul Junejo', 'Nouman Gul Junejo is an iOS and web developer in Abu Dhabi with over ten years of experience, from intern to lead.', 'white', f'''<div class="open"><div class="in"><h1>From intern to lead</h1><p class="lead">I’m Nouman Gul Junejo. I started with Objective-C in 2015, moved to Swift, and now lead iOS work in Abu Dhabi. I also build online stores.</p></div></div>
<section style="padding-top:0"><div class="in"><div class="tl" id="tl" style="margin-top:0"><div class="yrs" aria-hidden="true"><span>2015</span><span>2019</span><span>2023</span><span>2027</span></div>{tl}</div></div></section>
<section class="f-sun"><div class="in"><h2>What I work with</h2><div class="tools"><div><h3>iOS</h3><p>Swift, SwiftUI, UIKit, Objective-C</p></div><div><h3>Web</h3><p>Next.js, React, TypeScript, Tailwind CSS, SQLite</p></div><div><h3>Real time</h3><p>Twilio, Agora, Socket.IO, Bluetooth</p></div><div><h3>Delivery</h3><p>CI/CD, Firebase, Crashlytics, unit testing</p></div></div></div></section>
<section class="f-wine"><div class="in"><blockquote><p>“a natural ability to solve complex problems”</p>Omer Raza, who worked with me as a backend engineer. <a href="https://www.linkedin.com/in/noumanguljunejo/">Read his recommendation on LinkedIn</a></blockquote></div></section>
<section class="f-pink"><div class="in two"><h2>Languages</h2><p class="lead">English, Urdu, Sindhi, Hindi and Punjabi.</p></div></section>''', 'about')

# ---------- Contact and 404
mail = f'<a class="mail" id="mail" href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
copy = '<button class="btn" id="copy" type="button">Copy email</button>' if EMAIL else ''
page('contact', 'Contact Nouman Gul Junejo', 'Contact Nouman Gul Junejo about an iPhone app, a website or a senior iOS role.', 'coral', f'''<div class="open"><div class="in"><h1>Tell me what you want built</h1>{mail}
<div class="btns">{copy}<a class="btn{' line' if EMAIL else ''}" href="https://www.linkedin.com/in/noumanguljunejo/">Message me on LinkedIn</a><a class="btn line" href="https://github.com/Nomi-ngj">See my GitHub</a></div></div></div>
<section class="f-white"><div class="in"><h2>What helps me answer well</h2><div class="three"><div><h3>For an app</h3><p>What it should do, who will use it, and whether any code or design exists already.</p></div><div><h3>For a website</h3><p>What you sell, how customers pay you today, and a link to any site you like.</p></div><div><h3>For a role</h3><p>The team, the product, and whether it’s remote or in the UAE.</p></div></div></div></section>''', 'contact')
page('404', 'Page not found', 'This page does not exist.', 'sun', '<div class="open"><div class="in"><h1>This page isn’t here</h1><p class="lead">The link may be old or mistyped.</p><div class="btns"><a class="btn" href="index.html">Go to the home page</a></div></div></div>')

# ---------- Frame around every page
NAV = [('apps', 'Apps'), ('websites', 'Websites'), ('services', 'Services'), ('about', 'About'), ('contact', 'Contact')]
SWITCH = '<button class="mode" id="mode" type="button" role="switch" aria-checked="false" aria-label="Dark mode"><svg viewBox="0 0 24 24" aria-hidden="true"><mask id="moon"><rect x="-6" y="-6" width="36" height="36" fill="#fff" stroke="none"/><circle class="bite" cx="15.2" cy="9" r="5.6" fill="#000" stroke="none"/></mask><g class="ray"><path d="M12 1v2M12 21v2M1 12h2M21 12h2M4.2 4.2l1.400 1.400M18.400 18.400l1.400 1.400M4.200 19.800l1.400-1.400M18.400 5.600l1.400-1.400"/></g><circle class="disc" cx="12" cy="12" r="6.500" stroke="none" mask="url(#moon)"/></svg></button>'
# Runs in the head, before anything is drawn, so a dark page never flashes light
EARLY = "<script>{let m;try{m=localStorage.getItem('mode')}catch{}document.documentElement.dataset.mode=m||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light')}</script>"
def top(n): return '<header class="top"><a href="index.html">Nouman Gul</a><nav aria-label="Main">' + ''.join(f'<a href="{s}.html"{" aria-current=page" if s == n else ""}>{t}</a>' for s, t in NAV) + '</nav>' + SWITCH + '</header>'
def foot(n):
    call = '' if n == 'contact' else '<div class="call"><div class="big">Have something to build?</div><a class="btn w" href="contact.html">Contact me</a></div>'
    return f'<footer class="foot"><div class="in">{call}<div class="low"><span>Nouman Gul Junejo, Abu Dhabi</span><nav aria-label="Footer">' + ''.join(f'<a href="{s}.html">{t}</a>' for s, t in NAV) + '<a href="https://www.linkedin.com/in/noumanguljunejo/">LinkedIn</a><a href="https://github.com/Nomi-ngj">GitHub</a></nav></div></div></footer>'
ICON = '''<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='15' fill='%23ff6240'/%3E%3Cpath d='M17 48V16h8l14 19V16h8v32h-8L25 29v19z' fill='%23260a20'/%3E%3C/svg%3E">'''
B = 'https://noumangul.tech/'
LD = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": "Nouman Gul Junejo", "jobTitle": "iOS and web developer", "url": B, "address": {"@type": "PostalAddress", "addressLocality": "Abu Dhabi", "addressCountry": "AE"}, "sameAs": ["https://www.linkedin.com/in/noumanguljunejo/", "https://github.com/Nomi-ngj"]})
def url(s): return B + ('' if s == 'index' else s + '.html')
e = html.escape
# A version in the address makes browsers fetch these again whenever they change
import hashlib
def ver(f): return f + '?v=' + hashlib.sha1(open(f'{out}/{f}', 'rb').read()).hexdigest()[:8]
for s, p in pages.items():
    lost = s == '404'
    open(f'{out}/{s}.html', 'w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">{'<base href="/">' if lost else ''}<title>{e(p["title"])}</title><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(p["desc"])}">
{'<meta name="robots" content="noindex">' if lost else f'<link rel="canonical" href="{url(s)}">'}
<meta property="og:type" content="website"><meta property="og:title" content="{e(p["title"])}"><meta property="og:description" content="{e(p["desc"])}"><meta property="og:url" content="{url(s)}"><meta property="og:image" content="{B}images/share.jpg"><meta name="twitter:card" content="summary_large_image">
{ICON}{EARLY}
<link rel="stylesheet" href="{ver("site.css")}">{f'<script type="application/ld+json">{LD}</script>' if s == "index" else ''}</head>
<body class="{p["cls"]}"><a class="skip" href="#main">Skip to content</a>
{top(p["nav"])}
<main id="main">{p["body"]}</main>
{foot(s)}
<script src="{ver("site.js")}"></script></body></html>
''')
open(out + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{url(s)}</loc></url>' for s in pages if s != '404') + '</urlset>\n')
open(out + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {B}sitemap.xml\n')

# ---------- Optional single-file preview: the same pages, switched by the address hash
if len(sys.argv) > 2:
    def hsh(t): return re.sub(r'href="([a-z0-9-]+)\.html"', lambda m: 'href="#' + ('home' if m[1] == 'index' else m[1]) + '"', t)
    mains = ''.join(f'<div class="pg" id="p-{s}" data-cls="{p["cls"]}" data-nav="{p["nav"] or ""}" hidden>{hsh(p["body"])}</div>' for s, p in pages.items() if s != '404')
    open(sys.argv[2], 'w').write('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Nouman Gul Junejo, iOS and web developer</title><meta name="claude:search" content="Multi-page portfolio website of Nouman Gul Junejo, an iOS and web developer in Abu Dhabi. Visitors open pages for apps, websites, services, about and contact, tap apps on an iPhone and filter an app list. Bold flat colours with stretching lettering."><meta name="viewport" content="width=device-width,initial-scale=1">' + EARLY + '<link rel="stylesheet" href="site.css"><style>.pg[hidden]{display:none}body[data-p=contact] .call{display:none}</style></head><body class="coral">' + hsh(top(None)) + '<main>' + mains + '</main>' + hsh(foot('index')) + '''
<script>window.PREVIEW=true;{let ready=false;const show=()=>{const k=location.hash.slice(1),p=document.getElementById('p-'+(k&&k!=='home'?k:'index'))||document.getElementById('p-index');
const go=()=>{for(const x of document.querySelectorAll('.pg'))x.hidden=x!==p;document.body.className=p.dataset.cls;document.body.dataset.p=p.id.slice(2);for(const a of document.querySelectorAll('.top nav a'))if(a.getAttribute('href')==='#'+p.dataset.nav)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');scrollTo(0,0);dispatchEvent(new Event('resize'))};
if(document.startViewTransition&&ready)document.startViewTransition(go);else go();ready=true};addEventListener('hashchange',show);show()}</script>
<script src="site.js"></script></body></html>''')
print(len(pages), 'pages,', len(apps), 'apps, email', 'set' if EMAIL else 'not set')
