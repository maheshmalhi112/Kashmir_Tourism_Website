"""Generates the 18 static HTML pages, sitemap.xml and robots.txt into src/ (v2.1).
Pages: 9 content pages, 7 destination pages (destination-<id>.html, from data/destinations.json) and trip.html.
The output is plain HTML (no runtime templating). Header and footer are written once here and marked in the
output with <!-- partial:header --> and <!-- partial:footer --> so they can become Blade partials later.
Run from the project root:  python3 -I design/source/build_pages.py"""
import html, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'src')
BASE = 'https://maheshmalhi112.github.io/Kashmir_Tourism_Website/Part2/'
SITE = 'Discover Kashmir'
e = html.escape
DEST = json.load(open(os.path.join(SRC, 'data', 'destinations.json'), encoding='utf-8'))['destinations']
BYID = {d['id']: d for d in DEST}
DEST_NAME = {d['id']: d['name'] for d in DEST}
AUTHORS = ['Mahesh Kumar', 'Krunal Pandya', 'Shrey']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

NAV = [('index.html', 'Home'), ('destinations.html', 'Destinations'), ('culture.html', 'Culture'),
       ('adventure.html', 'Adventure'), ('plan.html', 'Plan Your Trip'), ('contact.html', 'Contact')]
BASE_PAGES = [('index.html', 'Home'), ('destinations.html', 'Destinations'), ('culture.html', 'Culture & Heritage'),
              ('adventure.html', 'Adventure & Activities'), ('plan.html', 'Plan Your Trip'), ('routes.html', 'Routes & Transport'),
              ('seasons.html', 'Seasonal Planning'), ('safety.html', 'Safety & Permits'), ('trip.html', 'My Trip'), ('contact.html', 'Contact & Support')]
ALL = BASE_PAGES + [(f'destination-{d["id"]}.html', d['name']) for d in DEST]
PLAN_CHILDREN = {'routes.html', 'seasons.html', 'safety.html'}
SCENE_ALT = {  # alt texts of the scene pictures that are not destinations
    'hero': 'Ratti Gali Lake: turquoise water below a steep, glacier-streaked mountain wall',
    'culture': 'Terraced green hillside with scattered wooden houses and pine forest',
    'food': 'A spread of Kashmiri dishes, flatbread and a brass samovar on a table',
    'crafts': 'Collage: painted papier-mâché boxes, carpets and decorated pottery',
    'adventure': 'Wooden cabins in golden cornfields below a green mountain slope',
    'winter': 'Snow-covered valley with a dark river winding between white slopes',
    'plan': 'A green alpine valley with a winding dirt track',
    'hiking': 'Snow-streaked peaks above a green meadow with a few huts',
    'camping': 'Tents on a green meadow beside a village, with clouds over the mountains',
    'photography': 'A wooden house and tall pines against a cloud-streaked sunset sky',
    'nature': 'A stream winding through a green valley with wooden houses',
    'local': 'A market stall with handicrafts, wooden figures and woven bags',
    'seasonal': 'Snow-covered wooden hotels below a snowy mountain',
    'routes': 'A dirt track leading past wooden cabins in a green valley',
    'safety': 'Heavy clouds over a high meadow and mountains',
    'seasons': 'Four seasons: a spring snow-melt village, a green summer hillside, an autumn river and a snowy winter valley',
}
SCENE_ALT.update({d['id']: d['alt'] for d in DEST})


def pic(name, alt, sizes, eager=False, hero=False):
    wide = name == 'hero' or name.startswith('slide-')
    widths = [640, 1024, 1600] if wide else [400, 800, 1200]
    mid = widths[1]
    W, H = (1600, 900) if wide else (1200, 750)
    s = lambda ext: ', '.join(f'assets/img/{name}-{w}.{ext} {w}w' for w in widths)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/avif" srcset="{s("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{s("webp")}" sizes="{sizes}">'
            f'<img src="assets/img/{name}-{mid}.webp" alt="{e(alt)}" width="{W}" height="{H}" {load}></picture>')


CARD_SIZES = '(min-width: 1280px) 380px, (min-width: 768px) 45vw, 100vw'
LOGO = '<img src="assets/logo-mark.svg" alt="" width="40" height="40">'


def header(cur):
    items = []
    for h, t in NAV:
        a = ' aria-current="page"' if h == cur else (' aria-current="true"' if (h == 'plan.html' and cur in PLAN_CHILDREN) or (h == 'destinations.html' and cur.startswith('destination-')) else '')
        items.append(f'<a href="{h}"{a}>{e(t)}</a>')
    a = ' aria-current="page"' if cur == 'trip.html' else ''
    items.append(f'<a class="trip-link" href="trip.html"{a} data-trip-link>My Trip<span class="count" data-trip-count hidden>0</span></a>')
    return ('<!-- partial:header -->\n<a class="skip" href="#main">Skip to main content</a>\n'
            '<header class="site-header">\n<p class="notice"><span class="short">Student project · teaching purposes only</span><span class="full">Created by students and used for teaching purposes only · Not an official tourism or safety advisory</span></p>\n'
            f'<div class="container bar">\n<a class="brand" href="index.html" aria-label="Discover Kashmir Tour planner, home">{LOGO}<span>Discover <b>Kashmir</b> <small>Tour planner</small></span></a>\n'
            '<button class="menu-button" type="button" data-menu aria-controls="main-navigation" aria-expanded="false"><span class="menu-icon" aria-hidden="true"></span>Menu</button>\n'
            f'<nav class="nav-links" id="main-navigation" aria-label="Main" data-links>{"".join(items)}</nav>\n</div>\n</header>\n'
            '<div class="sr-only" role="status" aria-live="polite" data-live></div>\n<!-- /partial:header -->')


def footer():
    pages = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in BASE_PAGES)
    dests = ''.join(f'<li><a href="destination-{d["id"]}.html">{e(d["name"])}</a></li>' for d in DEST)
    return ('<!-- partial:footer -->\n<footer class="footer"><div class="container"><div class="footer-grid"><div>'
            f'<a class="brand" href="index.html">{LOGO}<span>Discover <b>Kashmir</b> <small>Tour planner</small></span></a>'
            '<p>A student-designed guide to the landscapes, heritage and communities of Neelum Valley and nearby areas.</p>'
            f'<p>Project authors: {" · ".join(AUTHORS)}</p>'
            '<p><a href="https://github.com/maheshmalhi112/Kashmir_Tourism_Website">Project repository (GitHub)</a></p></div>'
            f'<nav aria-label="Footer: pages"><p class="footer-title">Pages</p><ul>{pages}</ul></nav>'
            f'<nav aria-label="Footer: destinations"><p class="footer-title">Destinations</p><ul>{dests}</ul></nav></div>'
            '<p class="fine">© Discover Kashmir – student project for teaching purposes only, Czech University of Life Sciences Prague. Not an official tourism or safety advisory. No bookings or live travel data are provided. Pictures were collected by the authors from public web pages for this teaching project; credit belongs to the photographers (see <a href="plan.html#sources" style="display:inline;padding:0;color:inherit">sources &amp; image credits</a>).</p></div></footer>\n'
            '<button type="button" class="to-top" data-top hidden aria-label="Back to top"><span aria-hidden="true">↑</span></button>\n<!-- /partial:footer -->')


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'


def breadcrumb_ld(fn, title, parent=None):
    items = [('Home', 'index.html')] + ([parent] if parent else []) + [(title, fn)]
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + (h if h != 'index.html' else '')} for i, (n, h) in enumerate(items)]}


def page(fn, title, desc, body, data_page='', jsonld=None, nav_cur=None, body_attrs='', og_image='assets/og-image.png'):
    url = BASE + ('' if fn == 'index.html' else fn)
    full = f'{title} | {SITE}' if fn != 'index.html' else f'{SITE} – Kashmir tour planner and travel guide'
    ldjs = ''.join(ld(o) for o in (jsonld or []))
    doc = f'''<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#062f2a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Discover Kashmir tour planner: Ratti Gali Lake with the site name">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<script>document.documentElement.className="js";</script>
<link rel="stylesheet" href="css/style.css">
<noscript><style>.slider-bar[hidden]{{display:none!important}}</style></noscript>
<script type="module" src="js/main.js"></script>
{ldjs}
</head>
<body{f' data-page="{data_page}"' if data_page else ''}{body_attrs}>
{header(nav_cur or fn)}
<main id="main" tabindex="-1">
{body}
</main>
{footer()}
</body>
</html>
'''
    open(os.path.join(SRC, fn), 'w', encoding='utf-8').write(doc)


def hero(img, h1, text, eyebrow='Discover Kashmir', crumbs=None, extra='', big=False):
    c = ''
    if crumbs:
        li = ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in crumbs[:-1]) + f'<li><span aria-current="page">{e(crumbs[-1][0])}</span></li>'
        c = f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{li}</ol></nav>'
    return (f'<section class="hero{" big" if big else ""}" aria-labelledby="page-title"><div class="hero-img">{pic(img, "", "100vw", eager=True)}</div><div class="container">{c}'
            f'<p class="eyebrow">{e(eyebrow)}</p><h1 id="page-title">{e(h1)}</h1><p class="lead">{e(text)}</p>{extra}</div></section>')


def head(id_, title, text='', kicker=''):
    k = f'<span class="kicker">{e(kicker)}</span>' if kicker else ''
    return f'<div class="section-head">{k}<h2 id="{id_}">{e(title)}</h2>' + (f'<p>{e(text)}</p>' if text else '') + '</div>'


def card(img, tag, name, text, href, link, alt=None):
    alt = alt if alt is not None else SCENE_ALT[img]
    return (f'<li><article class="card"><div class="card-media">{pic(img, alt, CARD_SIZES)}<span class="badge">{e(tag)}</span></div><div class="card-body">'
            f'<h3><a class="card-link" href="{href}">{e(name)}<span class="sr-only"> – {e(link)}</span></a></h3><p>{e(text)}</p>'
            f'<div class="card-actions"><span class="text-link" aria-hidden="true">{e(link)} →</span></div></div></article></li>')


def tile(d, text):
    return (f'<li><figure class="tile">{pic(d["image"], d["alt"], "(min-width: 768px) 40vw, 100vw")}<a href="destination-{d["id"]}.html">'
            f'<span class="badge">{e(d["categoryLabel"])}</span><h3>{e(d["name"])}<span class="sr-only"> – view details</span></h3><p>{e(text)}</p></a></figure></li>')


def acc(t, p):
    return f'<details class="accordion"><summary>{e(t)}</summary><div class="acc-body"><p>{e(p)}</p></div></details>'


def banner(id_, title, text, href, label):
    return (f'<div class="banner"><div><h2 id="{id_}">{e(title)}</h2><p>{e(text)}</p></div><a class="btn alt" href="{href}">{label} <span aria-hidden="true">→</span></a></div>')


def month_finder(id_='finder'):
    return (f'<div data-month-finder><fieldset class="finder-bar" data-enhanced><legend class="sr-only">Month of travel</legend><span data-months class="finder-bar"></span></fieldset>'
            '<p class="status" role="status" data-month-status data-enhanced></p><ul class="mini-grid" data-month-results></ul>'
            '<noscript><p class="info">Choose a month with JavaScript on, or see the <a href="seasons.html#conditions">seasonal table</a> for general conditions.</p></noscript></div>')


ALT = {d['id']: d['alt'] for d in DEST}
CRUMB_PLAN = ('Plan Your Trip', 'plan.html')
WEBSITE_LD = {'@context': 'https://schema.org', '@type': 'WebSite', 'name': SITE, 'url': BASE, 'inLanguage': 'en',
              'description': 'Student tour planner and travel guide for Neelum Valley and nearby areas of Kashmir (teaching project).',
              'potentialAction': {'@type': 'SearchAction', 'target': BASE + 'destinations.html?q={search_term_string}', 'query-input': 'required name=search_term_string'}}

# ---------------- 1 Home ----------------
FEATURED = [('neelum', 'River valleys, mountain villages and the road that leads to everything else.'), ('ratti', 'An alpine lake reached by seasonal mountain routes.'),
            ('arang', 'A hilltop village of wooden huts, meadows and mountain views.'), ('sharda', 'A historic site linked with learning and scholarship.'), ('baboon', 'Wildflower meadows and pines below distant peaks.')]
SLIDES = [('hero', 'ratti', 'Ratti Gali Lake'), ('slide-arang', 'arang', 'Arang Kel'), ('slide-neelum', 'neelum', 'Neelum Valley'), ('slide-sharda', 'sharda', 'Sharda'), ('slide-taobut', 'taobut', 'Taobat'), ('slide-baboon', 'baboon', 'Baboon Valley'), ('slide-loc', 'loc', 'LOC Viewpoints')]
def slider():
    li = ''.join(f'<div class="slide{" on" if i == 0 else ""}" data-slide data-name="{e(DEST_NAME[did])}" data-href="destination-{did}.html">{pic(img, "", "100vw", eager=(i == 0))}</div>' for i, (img, did, _) in enumerate(SLIDES))
    return f'<div class="hero-img hero-slider" data-slider>{li}</div>'
def slider_bar():
    dots = ''.join(f'<li><button type="button" class="dot" data-dot aria-current="{"true" if i == 0 else "false"}"><span class="sr-only">Show picture {i + 1}: {e(DEST_NAME[did])}</span></button></li>' for i, (_, did, _) in enumerate(SLIDES))
    return ('<div class="slider-bar" data-slider-bar hidden><a class="cap" data-cap href="destination-ratti.html">Ratti Gali Lake</a><ul class="dots">' + dots + '</ul>'
            '<button type="button" class="ctl" data-slider-toggle aria-pressed="false">Pause slideshow</button></div>')
home_hero = (
    '<section class="hero big" aria-labelledby="page-title">' + slider() + '<div class="container">'
    '<p class="eyebrow">Neelum Valley and beyond</p><h1 id="page-title">Explore the heart of Kashmir.</h1>'
    '<p class="lead">Mountain valleys, alpine lakes, living heritage and unforgettable journeys. Find places, save them to My Trip and plan a thoughtful visit.</p>'
    '<form class="hero-search" role="search" data-hero-search action="destinations.html" method="get"><label class="sr-only" for="hero-q">Search destinations</label>'
    '<input id="hero-q" name="q" type="search" placeholder="Search a place, for example lake or village" autocomplete="off"><button class="btn accent" type="submit">Find places</button></form>'
    '<ul class="chips-row" aria-label="Browse by type"><li><a href="destinations.html?cat=Valley">Valleys</a></li><li><a href="destinations.html?cat=Lake">Lakes</a></li><li><a href="destinations.html?cat=Village">Villages</a></li><li><a href="destinations.html?cat=Heritage">Heritage</a></li><li><a href="destinations.html?cat=Viewpoint">Viewpoints</a></li></ul>'
    + slider_bar() + '</div></section>')
home = (home_hero
    + '<div class="container"><h2 class="sr-only">Highlights</h2><ul class="stats">'
    + ''.join(f'<li class="stat"><strong>{a}</strong><small>{b}</small></li>' for a, b in [('7 places', 'Valleys, lakes, villages'), ('12 months', 'Season-by-season finder'), ('Free tools', 'Save places, plan trips')])
    + '</ul></div>'
    '<section class="section" aria-labelledby="featured"><div class="container">' + head('featured', 'Featured destinations', 'Start with some of the region’s most memorable places.', 'Where to go')
    + '<ul class="grid bento">' + ''.join(tile(BYID[i], t) for i, t in FEATURED) + '</ul>'
    '<p style="margin-top:22px"><a class="btn ghost" href="destinations.html">See all 7 destinations <span aria-hidden="true">→</span></a></p></div></section>'
    '<section class="section tint" aria-labelledby="when"><div class="container">' + head('when', 'When do you want to travel?', 'Pick a month to see which places usually suit it. General patterns only; always confirm conditions locally.', 'Month finder')
    + month_finder() + '</div></section>'
    '<section class="section" aria-labelledby="how"><div class="container">' + head('how', 'Plan in three steps', '', 'How it works')
    + '<ol class="steps-grid"><li><h3>Browse</h3><p>Search and filter seven places by type, difficulty and season.</p></li>'
    '<li><h3>Save</h3><p>Press “Save to My Trip” on any place. Your list stays on this device.</p></li>'
    '<li><h3>Plan</h3><p>Choose your month of travel to get a seasonal packing list and a simple one-place-per-day plan you can copy, download or print.</p></li></ol></div></section>'
    '<section class="section cream" aria-labelledby="culture-feature"><div class="container feature">' + pic('culture', SCENE_ALT['culture'], '(min-width: 768px) 50vw, 100vw')
    + '<div><span class="kicker">More than landscapes</span><h2 id="culture-feature">Culture that stays with you.</h2>'
    '<p>Explore historic Sharda, traditional food, local craftsmanship and the hospitality of Kashmir’s communities.</p>'
    '<a class="btn" href="culture.html">Discover culture <span aria-hidden="true">→</span></a></div></div></section>'
    '<section class="section" aria-labelledby="team"><div class="container"><span class="kicker">The team</span><h2 id="team">Project team</h2>'
    '<p class="intro">This website was created by the following students for the course Internet Technologies – Client Side, Czech University of Life Sciences Prague, Faculty of Economics and Management.</p>'
    '<ul class="team">' + ''.join(f'<li>{a}<span>Student author</span></li>' for a in AUTHORS) + '</ul>'
    '<p class="intro"><strong>For teaching purposes only.</strong> This is a student project. It is not an official tourism or safety advisory and offers no bookings. Supervisor: Ing. Petr Benda, Ph.D.</p></div></section>'
    '<section class="section tint" aria-labelledby="essentials"><div class="container">' + banner('essentials', 'Travel thoughtfully. Explore confidently.', 'Learn about routes, seasonal conditions, permits and essential safety checks before your journey.', 'plan.html', 'Travel essentials') + '</div></section>')
page('index.html', 'Home', 'Plan a thoughtful trip to Neelum Valley and nearby areas of Kashmir: search destinations, save them to My Trip, check the best month and read safety guidance. A student teaching project.',
     home, data_page='home', jsonld=[WEBSITE_LD, {'@context': 'https://schema.org', '@type': 'TouristDestination', 'name': 'Neelum Valley', 'description': BYID['neelum']['summary'], 'url': BASE + 'destination-neelum.html'}])

# ---------------- 2 Destinations ----------------
dest_list_ld = {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Destinations in Neelum Valley and nearby areas',
                'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': BASE + f'destination-{d["id"]}.html', 'name': d['name']} for i, d in enumerate(DEST)]}
dest = (hero('neelum', 'Explore destinations', 'Discover valleys, lakes, villages and historical places.', crumbs=[('Home', 'index.html'), ('Destinations', 'destinations.html')])
        + '<section class="section" aria-labelledby="browse"><div class="container">' + head('browse', 'Find your next adventure', 'Search, filter and sort the places. Save the ones you like to My Trip. Cards are informational, not live bookings or route advisories.')
        + '<div class="toolbar" data-enhanced><div class="field-line"><label for="destination-search">Search destinations</label>'
          '<input id="destination-search" type="search" placeholder="For example: lake, village, Sharda" autocomplete="off" data-search></div>'
        '<div class="field-line"><label for="sort">Sort by</label><select id="sort" data-sort><option value="name">Name (A–Z)</option><option value="category">Type</option><option value="easy">Easiest first</option></select></div></div>'
        '<div class="filterbar" role="group" aria-label="Filter by type" data-enhanced data-filters></div>'
        '<p class="status" role="status" data-results data-enhanced></p>'
        '<p class="info" data-js-error hidden>The interactive list could not start in this browser. Open a place from the list below, or see the <a href="safety.html">safety page</a>.</p>'
        '<div data-state class="state-box" hidden></div>'
        '<noscript><p class="info">The searchable list needs JavaScript. Every place has its own page:</p><ul class="pill-list">' + ''.join(f'<li><a href="destination-{d["id"]}.html">{e(d["name"])}</a></li>' for d in DEST) + '</ul></noscript>'
        '<ul class="grid three" data-list></ul>'
        '<p class="info"><strong>Planning note:</strong> Check every route and access restriction with official local sources before you travel.</p>'
        '</div></section>')
page('destinations.html', 'Destinations', 'Browse seven valleys, lakes, villages, heritage sites and viewpoints in Neelum Valley and nearby areas. Search, filter by type, sort and save places to My Trip.',
     dest, data_page='destinations', jsonld=[dest_list_ld, breadcrumb_ld('destinations.html', 'Destinations')])

# ---------------- 3 Culture ----------------
cul = (hero('culture', 'Culture & heritage', 'Discover the stories, flavours and traditions behind Kashmir’s landscapes.', crumbs=[('Home', 'index.html'), ('Culture & Heritage', 'culture.html')])
       + '<section class="section" aria-labelledby="living"><div class="container">' + head('living', 'A living cultural landscape', 'Explore heritage and community traditions with curiosity and respect.', 'Heritage')
       + '<ul class="grid three">'
       + card('sharda', 'Historic site', 'Sharda Peeth', 'A historic site associated with learning and scholarship.', 'destination-sharda.html', 'Read about the place')
       + card('food', 'Local cuisine', 'Traditional food', 'Explore regional culinary traditions and locally prepared meals.', '#food', 'Read more')
       + card('crafts', 'Culture', 'Handicrafts & traditions', 'Learn about local craft practices, clothing and community life.', '#crafts', 'Read more')
       + '</ul></div></section>'
       '<section class="section tint" id="food" aria-labelledby="food-title"><div class="container feature">' + pic('food', SCENE_ALT['food'], '(min-width: 768px) 50vw, 100vw')
       + '<div><span class="kicker">Taste &amp; tradition</span><h2 id="food-title">Food tells a story.</h2>'
       '<p>Regional meals, tea traditions and hospitality offer a window into local life. A later version could feature locally owned restaurants and artisans once their details and permissions have been verified.</p>'
       '<a class="text-link" href="plan.html#stay">Visitor information <span aria-hidden="true">→</span></a></div></div></section>'
       '<section class="section" id="crafts" aria-labelledby="crafts-title"><div class="container feature flip">' + pic('crafts', SCENE_ALT['crafts'], '(min-width: 768px) 50vw, 100vw')
       + '<div><span class="kicker">Living traditions</span><h2 id="crafts-title">Handicrafts and everyday traditions.</h2>'
       '<p>Craft practices, clothing and community life are part of how places in the region are experienced. This student project introduces the theme only; it does not describe specific crafts or makers.</p></div></div></section>'
       '<section class="section tint" id="respect" aria-labelledby="respect-title"><div class="container"><h2 id="respect-title">Travel with respect</h2>'
       '<p class="intro">Ask before photographing people, respect cultural practices, dress modestly where local custom expects it, and support locally owned services where possible.</p>'
       '<a class="btn" href="safety.html">Responsible travel guidance <span aria-hidden="true">→</span></a></div></section>')
page('culture.html', 'Culture & Heritage', 'Heritage sites, traditional food, handicrafts and respectful travel in Neelum Valley and nearby areas of Kashmir.', cul,
     jsonld=[breadcrumb_ld('culture.html', 'Culture & Heritage')])

# ---------------- 4 Adventure ----------------
S = 'safety.html'
adv = (hero('adventure', 'Adventure & activities', 'Fresh air, scenic trails and memorable outdoor experiences.', crumbs=[('Home', 'index.html'), ('Adventure & Activities', 'adventure.html')])
       + '<section class="section" aria-labelledby="choose"><div class="container">' + head('choose', 'Choose your experience', 'Adventure information is general and must be checked against current local conditions.', 'Outdoors')
       + '<ul class="grid three">'
       + card('hiking', 'On foot', 'Hiking & trekking', 'Discover walks and mountain paths appropriate to your experience and current conditions.', S, 'Safety guidance')
       + card('camping', 'Outdoors', 'Camping', 'Enjoy quiet mountain settings only in locations where camping is permitted.', S, 'Safety guidance')
       + card('photography', 'Creative', 'Photography', 'Capture alpine lakes, villages, landscapes and natural light responsibly.', 'destination-ratti.html', 'See Ratti Gali Lake')
       + card('seasonal', 'Seasonal', 'Seasonal experiences', 'Weather and access vary considerably by altitude and season.', 'seasons.html', 'Seasonal planning')
       + card('nature', 'Nature', 'Nature appreciation', 'Observe wildlife and landscapes without disturbing habitats.', 'destination-baboon.html', 'See Baboon Valley')
       + card('local', 'Community', 'Local experiences', 'Learn from local communities and use authorized guides where appropriate.', 'culture.html', 'Culture & heritage')
       + '</ul></div></section>'
       '<section class="section tint" aria-labelledby="prep"><div class="container">' + banner('prep', 'Preparation is part of the adventure.', 'Review weather, road conditions, local restrictions, permits and emergency contacts before setting out.', 'safety.html', 'Read safety guidance') + '</div></section>')
page('adventure.html', 'Adventure & Activities', 'Hiking, camping, photography and seasonal experiences in Kashmir, with preparation and safety guidance.', adv,
     jsonld=[breadcrumb_ld('adventure.html', 'Adventure & Activities')])

# ---------------- 5 Plan hub ----------------
plan = (hero('plan', 'Plan your trip', 'Everything you need to start planning a thoughtful and informed journey.', crumbs=[('Home', 'index.html'), ('Plan Your Trip', 'plan.html')])
        + '<section class="section" aria-labelledby="essentials-h"><div class="container">' + head('essentials-h', 'Travel essentials', 'Explore practical information before choosing your route.', 'Before you go')
        + '<ul class="grid three">'
        + card('routes', 'Routes', 'Routes & transport', 'Check current road access and available transport through official and local sources.', 'routes.html', 'Routes & transport')
        + card('seasons', 'Seasons', 'Seasonal planning', 'Weather, road conditions and mountain access can vary greatly by season.', 'seasons.html', 'Seasonal planning')
        + card('safety', 'Safety', 'Safety & permits', 'Access rules, mountain weather, respect for communities and emergency planning.', 'safety.html', 'Safety & permits')
        + '</ul></div></section>'
        '<section class="section tint" aria-labelledby="mytrip-h"><div class="container">' + banner('mytrip-h', 'Build your own plan', 'Save places to My Trip, choose your month, and get a seasonal packing list and a simple one-place-per-day plan.', 'trip.html', 'Open My Trip') + '</div></section>'
        '<section class="section" id="stay" aria-labelledby="stay-h"><div class="container"><h2 id="stay-h">Accommodation</h2>'
        '<p class="intro">Research local guesthouses and verified stays before departure, and confirm availability and access directly. This site lists no accommodation providers and takes no bookings.</p></div></section>'
        '<section class="section tint" aria-labelledby="help-h"><div class="container">' + banner('help-h', 'Questions about your plan?', 'Send a trip enquiry through the demonstration form, or read where to find real, official support.', 'contact.html', 'Contact &amp; support') + '</div></section>'
        '<section class="section" id="sources" aria-labelledby="sources-h"><div class="container"><h2 id="sources-h">Sources &amp; image credits</h2>'
        '<p class="intro"><strong>Pictures.</strong> The photographs on this site were collected by the authors from public web pages for this teaching project, then cropped and resized. Some still show their photographers’ names. All credit belongs to the original photographers; the pictures are used here only inside a university coursework project that is run locally and is not published commercially. The logo is original work of the authors. Destination and guidance texts are short editorial texts written by the authors and have not been checked against official tourism sources. The full asset list is in <code>design/ASSETS.md</code> of the project files.</p></div></section>')
page('plan.html', 'Plan Your Trip', 'Plan a trip to Neelum Valley: links to routes, seasons, safety and permits, the My Trip planner, accommodation advice, and sources for this student project.', plan,
     jsonld=[breadcrumb_ld('plan.html', 'Plan Your Trip')])

# ---------------- 6 Routes ----------------
routes = (hero('plan', 'Routes & transport', 'What to check before choosing how to travel.', eyebrow='Plan your trip', crumbs=[('Home', 'index.html'), CRUMB_PLAN, ('Routes & Transport', 'routes.html')])
          + '<section class="section" aria-labelledby="r-intro"><div class="container">' + head('r-intro', 'Use current information', 'High mountain roads can close without notice. This site does not calculate routes or show live transport information.')
          + '<h3>Before you choose a route</h3><ul class="pill-list"><li>Check road conditions</li><li>Confirm vehicle suitability</li><li>Allow buffer time</li><li>Use local guidance</li></ul></div></section>'
          '<section class="section tint" aria-labelledby="r-steps"><div class="container"><h2 id="r-steps">A simple route-planning checklist</h2><ol class="steps">'
          '<li><strong>Pick the places.</strong> Choose destinations from the <a href="destinations.html">destinations list</a> and note which are seasonal or restricted.</li>'
          '<li><strong>Split the journey into legs.</strong> Valley roads, side roads and walking routes have different conditions and travel times.</li>'
          '<li><strong>Check each leg locally.</strong> Ask local authorities, drivers or your accommodation about current road status and checkpoints.</li>'
          '<li><strong>Plan the time.</strong> Add extra time for slow mountain roads and finish journeys before dark.</li>'
          '<li><strong>Write down the essentials.</strong> Keep a note of your route and contacts in <a href="trip.html">My Trip</a>; see <a href="safety.html#emergency">emergency planning</a>.</li></ol></div></section>')
page('routes.html', 'Routes & Transport', 'A checklist for planning routes and transport in Neelum Valley: what to verify, how to split a journey and where to get current road information.', routes,
     jsonld=[breadcrumb_ld('routes.html', 'Routes & Transport', ('Plan Your Trip', 'plan.html'))])

# ---------------- 7 Seasons ----------------
rows = [('Spring (March–May)', 'Snow melts at lower levels; higher routes may stay closed.', 'Rain and landslides can affect roads.', 'Valley and village visits; confirm higher routes first.'),
        ('Summer (June–August)', 'Usual window for high meadows and lakes.', 'Afternoon storms and swollen rivers are possible.', 'Hiking, camping where permitted, lake visits.'),
        ('Autumn (September–November)', 'Cooler, clearer days; colour in the forests.', 'Nights turn cold quickly; early snow possible at altitude.', 'Photography, village and heritage visits.'),
        ('Winter (December–February)', 'Snow and cold; many high places are not accessible.', 'Road closures and avalanche risk in places.', 'Only with local advice and suitable preparation.')]
seasons = (hero('winter', 'Seasonal planning', 'Conditions change with altitude and season, so confirm them shortly before you travel.', eyebrow='Plan your trip', crumbs=[('Home', 'index.html'), CRUMB_PLAN, ('Seasonal Planning', 'seasons.html')])
           + '<section class="section" aria-labelledby="f-h"><div class="container">' + head('f-h', 'Which places suit your month?', 'Choose a month to see the places that usually suit it.', 'Month finder') + month_finder() + '</div></section>'
           '<section class="section tint" id="conditions" aria-labelledby="s-h"><div class="container">' + head('s-h', 'Conditions by season', 'General patterns only. Real conditions vary by year and by place.')
           + '<div class="table-wrap" role="region" aria-labelledby="s-cap" tabindex="0"><table><caption id="s-cap">General seasonal conditions for the Neelum Valley area</caption>'
           '<thead><tr><th scope="col">Season</th><th scope="col">What to expect</th><th scope="col">Things to watch</th><th scope="col">Suits</th></tr></thead><tbody>'
           + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
           + '</tbody></table></div>'
           '<p class="warn"><strong>Note:</strong> This table is a general overview written for a teaching project, not a forecast. It does not use live weather data. Confirm conditions shortly before departure.</p>'
           '</div></section>')
page('seasons.html', 'Seasonal Planning', 'General seasonal conditions in Neelum Valley and nearby areas: a month finder and a table of what to expect, what to watch and what suits each season.', seasons,
     data_page='seasons', jsonld=[breadcrumb_ld('seasons.html', 'Seasonal Planning', ('Plan Your Trip', 'plan.html'))])

# ---------------- 8 Safety ----------------
safety = (hero('loc', 'Safety, permits & responsible travel', 'Read this before you set out.', eyebrow='Plan your trip', crumbs=[('Home', 'index.html'), CRUMB_PLAN, ('Safety & Permits', 'safety.html')])
          + '<section class="section" aria-labelledby="sf-h"><div class="container"><h2 id="sf-h">Safety topics</h2>'
          '<p class="warn"><strong>Important:</strong> This is a student project, not an official advisory. Some areas near the Line of Control are restricted. Never rely on this website alone for access, security or emergency decisions.</p>'
          + acc('Check access and permits', 'Verify any required permissions and restrictions with relevant local authorities before visiting remote or border-adjacent areas.')
          + acc('Prepare for mountain weather', 'Review forecasts and local road updates; pack appropriate layers, water, essential medicines and emergency supplies.')
          + acc('Respect local communities and nature', 'Use authorized paths, avoid littering, ask permission before photographing people, and follow local guidance.')
          + acc('Emergency planning', 'Before departure, record verified emergency numbers and your accommodation contact. Do not assume mobile coverage is available everywhere.')
          + '</div></section>'
          '<section class="section tint" id="emergency" aria-labelledby="em-h"><div class="container"><h2 id="em-h">Emergency planning checklist</h2>'
          '<ul class="steps"><li>Share your route and expected return time with someone you trust.</li><li>Save verified emergency numbers from official sources, offline.</li>'
          '<li>Carry water, warm layers, a charged phone and a power bank.</li><li>Know where the nearest medical help is on each leg.</li></ul>'
          '<a class="btn" href="contact.html">Contact &amp; support <span aria-hidden="true">→</span></a></div></section>')
page('safety.html', 'Safety & Permits', 'Safety guidance for visiting Neelum Valley: access and permits, mountain weather, respect for communities and nature, and emergency planning.', safety,
     jsonld=[breadcrumb_ld('safety.html', 'Safety & Permits', ('Plan Your Trip', 'plan.html'))])

# ---------------- Gallery ----------------
def lightbox(first, place_link=False):
    return ('<dialog data-lightbox aria-label="Photo viewer"><div class="dialog-body"><div class="lb-img">'
            f'<img data-lb-img src="assets/img/{first}-800.webp" alt="" width="1200" height="750"></div>'
            '<div class="lb-bar"><p data-lb-cap></p><p class="lb-credit" data-lb-credit></p>'
            + ('<a class="text-link" data-lb-place href="destinations.html">About this place</a>' if place_link else '')
            + '<button type="button" class="btn ghost small" data-lb-prev>Previous</button><button type="button" class="btn ghost small" data-lb-next>Next</button>'
            + ('<button type="button" class="btn ghost small" data-lb-play aria-pressed="false">Play slideshow</button>' if place_link else '')
            + '<button type="button" class="btn small" data-lb-close>Close<span class="sr-only"> photo viewer</span></button></div></div></dialog>')


# ---------------- 9 Contact ----------------
def row(name, label, control, hint=''):
    h = f'<span class="hint" id="hint-{name}">{hint}</span>' if hint else ''
    return f'<div class="form-row"><label for="{name}">{label} <span class="req" aria-hidden="true">*</span></label>{h}{control}<p class="field-error" id="error-{name}"></p></div>'


def desc(name, hint=False):
    return f'aria-describedby="{"hint-" + name + " " if hint else ""}error-{name}"'


form = (
    '<form class="form-card" data-form method="post" action="#" novalidate aria-labelledby="form-title">'
    '<h2 id="form-title">Trip enquiry (demonstration)</h2>'
    '<p>Fields marked <span class="req" aria-hidden="true">*</span><span class="sr-only">with an asterisk</span> are required. The form sends your entries as JSON to a mock endpoint; nothing is stored and nobody will reply.</p>'
    '<div class="error-summary" data-summary tabindex="-1" hidden></div>'
    + row('name', 'Your name', f'<input type="text" id="name" name="name" autocomplete="name" required aria-invalid="false" {desc("name")}>')
    + row('email', 'E-mail address', f'<input type="email" id="email" name="email" autocomplete="email" required aria-invalid="false" {desc("email", True)}>', 'We use this only in the demonstration.')
    + row('month', 'Planned month of travel', '<select id="month" name="month" required aria-invalid="false" ' + desc('month') + '><option value="">Choose a month</option>' + ''.join(f'<option>{m}</option>' for m in MONTHS) + '</select>')
    + row('group', 'Number of travellers', f'<input type="number" id="group" name="group" min="1" max="20" inputmode="numeric" required aria-invalid="false" {desc("group", True)}>', 'A whole number from 1 to 20.')
    + '<div class="form-row"><label for="interest">Main interest</label><select id="interest" name="interest"><option>Landscapes and valleys</option><option>Heritage and culture</option><option>Hiking and camping</option><option>Photography</option></select></div>'
    + row('message', 'Your message', f'<textarea id="message" name="message" rows="5" required aria-invalid="false" {desc("message", True)}></textarea>', 'At least 10 characters. Please do not include personal or sensitive details.')
    + '<div class="form-row"><div class="check"><input type="checkbox" id="consent" name="consent" required aria-invalid="false" aria-describedby="error-consent"><label for="consent">I understand this is a student demonstration and my entries are not stored or answered. <span class="req" aria-hidden="true">*</span></label></div><p class="field-error" id="error-consent"></p></div>'
    '<div class="form-actions"><button class="btn" type="submit">Send enquiry</button></div></form>'
    '<div data-result role="status" class="result" hidden></div>')
contact = (hero('plan', 'Contact & support', 'Send a demonstration enquiry, or find real, official help.', crumbs=[('Home', 'index.html'), ('Contact & Support', 'contact.html')])
           + '<section class="section" aria-labelledby="c-h"><div class="container">' + head('c-h', 'Get in touch', 'This is a student project. The form below shows how an enquiry would work with a backend; it does not reach a real tourist service.')
           + form + '<noscript><p class="info">The form needs JavaScript to validate and send your entries.</p></noscript>'
           '</div></section>'
           '<section class="section tint" aria-labelledby="real-h"><div class="container"><h2 id="real-h">Where to find real support</h2>'
           '<ul class="steps"><li>Official tourism and local authority offices, for access, permits and restrictions.</li><li>Your accommodation host or a licensed local guide, for current road and weather conditions.</li>'
           '<li>Your embassy or consulate, if you travel from abroad.</li></ul>'
           '<p class="intro">Always use contact details from official sources. This website publishes no phone numbers because it cannot guarantee they are current.</p></div></section>')
page('contact.html', 'Contact & Support', 'Send a demonstration trip enquiry (validated form, JSON mock endpoint) and read where to find real, official travel support. Student teaching project.', contact,
     data_page='contact', jsonld=[{'@context': 'https://schema.org', '@type': 'ContactPage', 'name': 'Contact & Support', 'url': BASE + 'contact.html', 'isPartOf': {'@type': 'WebSite', 'name': SITE, 'url': BASE}}, breadcrumb_ld('contact.html', 'Contact & Support')])

# ---------------- 10-16 Destination pages ----------------
ABBR = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
for d in DEST:
    fn = f'destination-{d["id"]}.html'
    meta = ''.join(f'<li>{e(x)}</li>' for x in (d['categoryLabel'], d['duration'], d['difficulty']))
    hero_html = hero(d['image'], d['name'], d['summary'], eyebrow=d['region'], crumbs=[('Home', 'index.html'), ('Destinations', 'destinations.html'), (d['name'], fn)],
                     extra=f'<ul class="hero-meta">{meta}</ul><div class="hero-actions" data-save-slot></div>')
    bars = ''.join(f'<li class="{"on" if i + 1 in d["months"] else ""}">{ABBR[i]}<span class="sr-only">{" – suits this place" if i + 1 in d["months"] else " – less suitable"}</span></li>' for i in range(12))
    thumbs = ''.join(
        f'<button type="button" data-thumb data-large="assets/img/{g}-1200.webp" data-alt="{e(d["galleryAlt"][i])}">'
        f'{pic(g, d["galleryAlt"][i], "(min-width: 768px) 15vw, 30vw")}</button>' for i, g in enumerate(d['gallery']))
    body = (hero_html
        + '<section class="section" aria-labelledby="about"><div class="container detail"><div>'
        f'<h2 id="about">About {e(d["name"])}</h2><p>{e(d["details"])}</p>'
        '<h2>Highlights</h2><ul class="check-list">' + ''.join(f'<li>{e(x)}</li>' for x in d['highlights']) + '</ul>'
        '<h2>Planning tips</h2><ul class="check-list">' + ''.join(f'<li>{e(x)}</li>' for x in d['tips']) + '</ul>'
        '<h2>Pictures</h2><p class="status" style="margin:0">Select a picture to enlarge it.</p>'
        f'<div class="gallery">{thumbs}</div>'
        '<p class="warn"><strong>Check first:</strong> Access rules, roads and weather change. Confirm them with official local sources before you travel. This page is not an official advisory.</p>'
        '</div><aside class="facts-card" aria-labelledby="facts-h"><h2 id="facts-h">Quick facts</h2><dl class="facts">'
        f'<div><dt>Type</dt><dd>{e(d["categoryLabel"])}</dd></div><div><dt>Region</dt><dd>{e(d["region"])}</dd></div>'
        f'<div><dt>Suggested time</dt><dd>{e(d["duration"])}</dd></div><div><dt>Difficulty</dt><dd>{e(d["difficulty"])}</dd></div>'
        f'<div><dt>Best season</dt><dd>{e(d["season"])}</dd></div><div><dt>Access</dt><dd>{e(d["access"])}</dd></div></dl>'
        f'<h3>Months that usually suit it</h3><ul class="monthbar" aria-label="Months that usually suit {e(d["name"])}">{bars}</ul>'
        '<p><a class="btn ghost small" href="trip.html">Open My Trip</a></p></aside></div></section>'
        '<section class="section tint" aria-labelledby="rel-h"><div class="container">' + head('rel-h', 'You may also like', 'More places to add to your trip.')
        + '<ul class="mini-grid" data-related></ul></div></section>'
        '<dialog data-lightbox aria-label="Photo viewer"><div class="dialog-body"><div class="lb-img">'
        f'<img data-lb-img src="assets/img/{d["image"]}-800.webp" alt="" width="1200" height="750"></div>'
        '<div class="lb-bar"><p data-lb-cap></p><button type="button" class="btn ghost small" data-lb-prev>Previous</button><button type="button" class="btn ghost small" data-lb-next>Next</button>'
        '<button type="button" class="btn small" data-lb-close>Close<span class="sr-only"> photo viewer</span></button></div></div></dialog>')
    attraction = {'@context': 'https://schema.org', '@type': 'TouristAttraction', 'name': d['name'], 'description': d['summary'] + ' ' + d['details'],
                  'url': BASE + fn, 'image': BASE + f'assets/img/{d["image"]}-1200.webp', 'touristType': d['categoryLabel'],
                  'containedInPlace': {'@type': 'Place', 'name': d['region'] + ', Kashmir'}, 'isAccessibleForFree': True}
    page(fn, d['name'], f'{d["name"]}: {d["summary"]} Season, access, difficulty, highlights and planning tips for this {d["categoryLabel"].lower()}. Student project, not an official advisory.',
         body, data_page='destination', body_attrs=f' data-id="{d["id"]}"',
         jsonld=[attraction, breadcrumb_ld(fn, d['name'], ('Destinations', 'destinations.html'))], og_image=f'assets/img/{d["image"]}-1200.webp')

# ---------------- 17 My Trip ----------------
trip = (hero('plan', 'My Trip', 'Save places, choose your month of travel, and get a seasonal packing list and a simple one-place-per-day plan.', crumbs=[('Home', 'index.html'), ('My Trip', 'trip.html')])
        + '<section class="section" aria-labelledby="saved-h"><div class="container"><div class="trip-layout"><div>'
        '<h2 id="saved-h">Saved places</h2><p class="status" data-trip-summary></p>'
        '<div class="empty-trip" data-trip-empty><h3>Nothing saved yet</h3><p>Browse the destinations and press “Save to My Trip” on the places you like.</p><a class="btn" href="destinations.html">Browse destinations</a></div>'
        '<noscript><p class="info">My Trip needs JavaScript to store your places on this device.</p></noscript>'
        '<ul class="trip-list" data-trip-list></ul>'
        '<div class="tools" data-trip-tools hidden><button type="button" class="btn small" data-copy>Copy plan</button><button type="button" class="btn ghost small" data-download>Download .txt</button>'
        '<button type="button" class="btn ghost small" data-print>Print</button><button type="button" class="btn ghost small" data-clear>Clear all</button></div>'
        '<p class="info">Your list is kept only in this browser on this device. Nothing is sent anywhere.</p></div>'
        '<div class="trip-side"><div class="panel"><h2>Month of travel</h2>'
        '<form class="settings" data-trip-settings novalidate>'
        '<div class="wide"><label for="t-month">Month of travel</label><select id="t-month" name="month"><option value="">Not decided</option>'
        + ''.join(f'<option value="{i + 1}">{m}</option>' for i, m in enumerate(MONTHS)) + '</select></div></form></div>'
        '<div class="panel" style="margin-top:20px"><h2>Day-by-day plan</h2><ul class="day-list" data-plan></ul></div>'
        '<div class="panel" style="margin-top:20px"><h2>Packing checklist</h2><ul class="pack-list" data-pack></ul></div>'
        '</div></div></div></section>')
page('trip.html', 'My Trip', 'Your saved Kashmir places with a simple one-place-per-day plan and a seasonal packing checklist. Choose your month, then copy, download or print. Stored only on your device.', trip,
     data_page='trip', jsonld=[breadcrumb_ld('trip.html', 'My Trip')])

# ---------------- sitemap + robots ----------------
urls = ''.join(f'  <url><loc>{BASE}{"" if h == "index.html" else h}</loc><changefreq>monthly</changefreq></url>\n' for h, _ in ALL)
open(os.path.join(SRC, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
open(os.path.join(SRC, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
print('built', len(ALL), 'pages')
