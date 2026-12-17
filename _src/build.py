#!/usr/bin/env python3
"""Builds the static pages of the portfolio from one content list."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Public address of the site. Change to 'https://www.amespun.com/' once the domain points here.
SITE_URL = 'https://www.amespun.com/'
SQ = 'https://images.squarespace-cdn.com/content/v1/6702bf4ad824953000041187/'
OLD = 'https://www.amespun.com/work/'


def img(i, w=1500):
    return f'{SQ}{i}?format={w}w'


AVATAR = img('c452157e-0501-4f67-b013-13ce41e854d4/Ellipse+26_.png', 300)
PORTRAIT = img('414dfdcf-4e3c-4d4b-b59a-3cc3c60f750d/IMG_5346.jpeg', 1000)
DEVICES = img('3df60a90-7ab0-4d16-8395-9a4751061c20/Group+112596.png')
COMPANIES = ['EVPassport', 'Haufe Group', 'Badi', 'Papaya Dash', 'Fluendo', 'Tekman Education']
LOGO_V = '2'


def logo_src(u):
    return f'@@/{u}?v={LOGO_V}' if u.startswith('assets/') else f'{SQ}{u}?format=300w'


LOGOS = [
    ('Skydreams', 'assets/logos/skydreams.svg', 'wide'),
    ('EVPassport', 'assets/logos/evpassport.png', 'wide xwide'),
    ('Haufe Group', '402bd146-9ffe-46b2-bf9f-a40b8e4dcc89/images.png', 'wide'),
    ('Badi', '1738685973446-Y3FZC2U0FR4BDMH98OIJ/Screenshot%252B2025-02-04%252Bat%252B17.17.43.jpg', 'square'),
    ('Papaya Dash', 'assets/logos/papaya.png', 'wide'),
    ('Fluendo', '1738611978055-CYA6FSJHOEU3G3I2OTYU/Fluendo_LogoPositive.jpg', 'wide'),
    ('Tekman Education', '35bab9af-58d6-4daa-aed8-30acc6288c11/logo_tekman_noclaim.png', 'wide'),
    ('Airflye', '1738612017208-JNTLSEGB9ZMPW8MO73IJ/asasxax_logo.jpg', 'square'),
    ('RedPNi', 'assets/logos/redpni.svg', 'wide'),
]

FEATURED = [
    dict(slug='b2b-saas-ev-charging', who='EVPassport', short='EV charging dashboard',
         title='An EV charging dashboard property managers can run on their own',
         tags=['B2B · IaaS', 'Web dashboard', '2024–25'], role='Sole product designer',
         cover=img('cb837a2f-3f01-4432-8367-4f5210a82400/Mockup+%281%29.jpg'), alt='EV charging dashboard on a laptop',
         kpis=[('−39.8%', 'support tickets'), ('+23.4%', 'engagement'), ('+14%', 'new business owners')]),
    dict(slug='b2c-ev-charging', who='EVPassport', short='App-free EV charging',
         title='Charging an EV without downloading an app',
         tags=['B2C · IaaS', 'iOS · Android · App Clip', '2024–25'], role='Sole product designer',
         cover=img('1739547286663-5W8VCLEAGWGAXLAXQ0AJ/close-up-electric-car-france_%281%29.jpg'), alt='Charging an electric car with a phone',
         kpis=[('+46.6%', 'engagement'), ('+30.3%', 'sessions'), ('+7.4%', 'new users')]),
    dict(slug='saas-team-development', who='Haufe Group', short='Teampact',
         title='Teampact: team retrospectives people actually finish',
         tags=['B2B SaaS', 'Web app', '2021–24'], role='Senior product designer',
         cover=img('fe678532-a447-40b7-8aed-36c0a5a38845/Mockup+%283%29.jpg'), alt='Teampact team health dashboard on a laptop',
         kpis=[('7→3 min', 'onboarding'), ('60→80%', 'survey completion'), ('45→60', 'NPS')]),
    dict(slug='marketplace-growth', who='Badi', short='Badi marketplace growth',
         title='Growth experiments for a rental marketplace',
         tags=['B2C marketplace', 'iOS · Android · Web', '2020–21'], role='Product designer, growth team',
         cover=img('1741965609552-E2KLJCQYO2M889UQQM8W/Mockup+%282%29.jpg'), alt='Badi rental marketplace app screens',
         kpis=[('A/B tests', 'onboarding and search'), ('Interviews', 'with tenants and landlords')], notes=True),
]
EARLIER = [
    dict(slug='ai-fleet-manager', who='Papaya Dash', short='AI fleet copilot', title='An AI copilot for EV and fleet operators',
         tags=['B2B SaaS', 'Web · AI', '2025'], role='Senior product designer · 6-month discovery',
         cover=img('b6360d8e-ed74-455e-b96f-69a1f3dede55/amespun_Close-up_photorealistic_MacBook_Pro_mockup_screen_filli_22854080-d1da-4904-8233-ccfdfb577dc2.jpg', 1000),
         alt='AI fleet manager dashboard on a laptop',
         kpis=[('Waiting list', 'of fleets, before any code'), ('Research → MVP', 'in a 6-month discovery')], notes=True),
    dict(slug='design-system', who='Badi', short='Habitat design system', title='Habitat: the first design system at Badi',
         tags=['B2C marketplace', 'Design system', '2020'], role='Product designer',
         cover=img('1728240600202-H45QN2VOYDR7WRLR74MV/Screenshot+2024-10-06+at+20.49.23.png', 1000), alt='Habitat design system components'),
    dict(slug='videogame-platform', who='Fluendo', short='Gaming social network', title='A social network for gamers',
         tags=['B2C', 'Mobile · Web', '2019'], role='Product designer',
         cover=img('1741980242783-N1VOKR3LIJB409AKAYLM/Mockup+%285%29.jpg', 1000), alt='Gaming social network app screens'),
    dict(slug='uxui-kids-learning', who='Tekman Education', short='Kids learning platform', title='A learning platform for kids',
         tags=['B2B2C', 'Web', '2015–18'], role='Product designer',
         cover=img('1731074386961-1X8UOKNI6FFH53YT1KES/WNW.jpg', 1000), alt='Kids learning platform screens'),
]
# Work page order: strongest and most recent first
# Work page order: newest first
PROJECTS = [EARLIER[0], FEATURED[0], FEATURED[1], FEATURED[2], FEATURED[3], EARLIER[1], EARLIER[2], EARLIER[3]]
BEYOND = [
    ('Illustration', 'European-inspired illustrations and watercolour prints that I design and sell on Etsy.', ('Visit the Etsy shop', 'https://www.etsy.com/shop/amespunn')),
    ('ämespun studio', 'Branding, and websites and apps built with AI, for small businesses and my own products, in four languages.', ('See studio work', 'studio/')),
    ('Mentoring', 'Mentor on ADPList for designers at every stage.', ('Book a session', 'https://adplist.org/mentors/aida-martinez-espun')),
    ('Writing', 'Case studies and process notes on Medium and Prototypr.', ('Read on Medium', 'https://medium.com/@amespun')),
]


import hashlib
CSS_V = hashlib.md5(open(f'{ROOT}/assets/site.css','rb').read()).hexdigest()[:8]


PHOTOS = dict(
    portrait=img('793587e8-8abb-42ed-bd6b-bdae4ff21f79/92e20c21-8f22-4200-a88e-f76f1ee1dc52_SnapseedCopy.jpeg', 1000),
    smile=img('414dfdcf-4e3c-4d4b-b59a-3cc3c60f750d/IMG_5346.jpeg', 1000),
    hike=img('2a2f48c6-6e38-4c9f-9a1f-aba8a4749d2a/IMG_2681.jpeg', 1000),
    beach=img('04701f9a-d4c3-4908-8bf6-2297f7e1483e/IMG_0186.jpg', 1000),
)
PRODUCT_SINCE, DESIGN_SINCE = (2016, 10), (2011, 10)  # product role at Tekman; design incl. university. Both tick up every October.


def yrs_since(ym):
    import datetime
    t = datetime.date.today()
    return t.year - ym[0] - (1 if t.month < ym[1] else 0)


def yrs(ym):
    """Years as text at build time; a tiny script in the page keeps it current between rebuilds."""
    return f'<span data-since="{ym[0]}-{ym[1]:02d}">{yrs_since(ym)}</span>'


P_YRS, D_YRS = yrs(PRODUCT_SINCE), yrs(DESIGN_SINCE)

FACTS = [(P_YRS + '+', 'years in product design'), (D_YRS + '+', 'years in design'), ('5', 'languages, currently learning Dutch'), ('BCN → NL', 'from Barcelona to the Utrecht area')]
EXPERIENCE = [
    ('Skydreams', '', 'B2B2C marketplace', 'Senior Product Designer', '2026-01|now', 'nl'),
    ('Papaya Dash', 'UK company', 'B2B2C SaaS · Green tech', 'Senior Product Designer', '2025-05|2025-11', 'bcn'),
    ('RedPNi', 'Freelance, alongside my full-time job', 'B2B SaaS · Health', 'Senior Product Designer', '2025-03|2025-12', 'bcn'),
    ('EVPassport', 'US company', 'B2B2C IaaS · EV green tech', 'Staff Product Designer', '2024-01|2025-04', 'bcn'),
    ('Haufe Group', 'German company', 'B2B SaaS · IT services', 'Senior Product Designer', '2021-03|2024-01', 'bcn'),
    ('Badi', '', 'B2C marketplace', 'Product Designer, Growth & Design Systems', '2020-01|2021-03', 'bcn'),
    ('Airflye', 'US company|Freelance, alongside my full-time job', 'B2C travel', 'Product Designer', '2019-11|2020-02', 'bcn'),
    ('Fluendo', '', 'B2C gaming social network', 'Product Designer', '2019-05|2019-12', 'bcn'),
    ('Tekman Education', '', 'B2B2C education', 'Product Designer', '2015-09|2018-12', 'bcn'),
]
MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def span(rng):
    """'2021-03|2024-01' -> ('Mar 2021 – Jan 2024', '2 yrs 11 mos'), counting both end months like LinkedIn."""
    import datetime
    a, b = rng.split('|')
    y1, m1 = map(int, a.split('-'))
    if b == 'now':
        t = datetime.date.today(); y2, m2, end = t.year, t.month, 'Now'
    else:
        y2, m2 = map(int, b.split('-')); end = f'{MON[m2 - 1]} {y2}'
    n = (y2 - y1) * 12 + (m2 - m1) + 1
    yrs, mos = divmod(n, 12)
    dur = ' '.join(x for x in (f'{yrs} yr{"s" if yrs > 1 else ""}' if yrs else '', f'{mos} mo{"s" if mos > 1 else ""}' if mos else '') if x)
    return f'{MON[m1 - 1]} {y1} – {end}', dur

SITES = {'Skydreams': 'https://www.skydreams.com/', 'Papaya Dash': 'https://papayadash.com/', 'EVPassport': 'https://www.evpassport.com/',
         'Haufe Group': 'https://www.haufegroup.com/en', 'Badi': 'https://badi.com/', 'Airflye': 'https://airflye.com/',
         'Fluendo': 'https://fluendo.com/', 'Tekman Education': 'https://www.tekmaneducation.com/', 'RedPNi': 'https://redpni.com/'}
PLACES = [
    ('nl', 'The Netherlands', 'Since 2026, in-house at a Dutch scale-up.'),
    ('bcn', 'Barcelona, Spain', 'One of Europe’s most competitive tech hubs: Spanish startups and international companies from the US, Germany and the UK, working from their Barcelona teams.'),
]
EXPERTISE = ['Product vision & roadmapping', 'UX strategy', 'Design systems & style guides', 'End-to-end product design',
             'Growth metric analysis', 'Stakeholder alignment', 'Cross-functional leadership', 'Design operations',
             'Driving UX maturity', 'SaaS conceptualization', 'Research & testing', 'Art direction & branding', 'Mentoring']
FLAGS = {
    'es': '<rect width="30" height="20" fill="#AA151B"/><rect y="5" width="30" height="10" fill="#F1BF00"/>',
    'ca': '<rect width="30" height="20" fill="#FCDD09"/>' + ''.join(f'<rect y="{2.22 * (2 * i + 1):.2f}" width="30" height="2.22" fill="#DA121A"/>' for i in range(4)),
    'en': '<rect width="30" height="20" fill="#012169"/><path d="M0 0L30 20M30 0L0 20" stroke="#fff" stroke-width="4"/><path d="M0 0L30 20M30 0L0 20" stroke="#C8102E" stroke-width="1.6"/><path d="M15 0V20M0 10H30" stroke="#fff" stroke-width="6"/><path d="M15 0V20M0 10H30" stroke="#C8102E" stroke-width="3.6"/>',
    'fr': '<rect width="30" height="20" fill="#fff"/><rect width="10" height="20" fill="#002654"/><rect x="20" width="10" height="20" fill="#CE1126"/>',
    'nl': '<rect width="30" height="20" fill="#21468B"/><rect width="30" height="13.33" fill="#fff"/><rect width="30" height="6.67" fill="#AE1C28"/>',
}
LANGCODE = {'Spanish': 'es', 'Catalan': 'ca', 'English': 'en', 'French': 'fr', 'Dutch': 'nl'}


def flag(code):
    return f'<svg class="flag" viewBox="0 0 30 20" width="24" height="16" aria-hidden="true">{FLAGS[code]}</svg>'


EDUCATION = [
    ('BA in Design, Graphic and Interior Design', 'Elisava School of Design and Engineering', 'Barcelona', '2012 – 2016', 'elisava-wordmark.png'),
    ('BA in Design', 'University of Winchester', 'United Kingdom', '2012 – 2016', 'winchester.svg'),
    ('UX Design Bootcamp, full time', 'Ironhack', 'Barcelona', '2018 – 2019', 'ironhack.png'),
    ('Interaction Design courses', 'The Interaction Design Foundation (IxDF)', 'Online', '2019 – 2020', 'ixdf.png'),
]
TOOL_ICON = {'Figma': 'figma', 'Storybook': 'storybook', 'Zeroheight': 'zeroheight', 'Framer': 'framer',
             'Claude + Figma': ('claude', 'figma'), 'Figma AI': 'figma', 'Claude': 'claude', 'ChatGPT': 'chatgpt', 'Midjourney': 'midjourney',
             'Jira & Confluence': 'atlassian', 'Linear': 'linear', 'Miro': 'miro', 'Mobbin': 'mobbin', 'Dribbble': 'dribbble', 'Lyssna': 'lyssna', 'Clarity': 'clarity', 'Tableau': 'tableau', 'Kittl': 'kittl', 'Typeform': 'typeform'}
def brand(n, base='../'):
    k = TOOL_ICON.get(n)
    if not k: return ''
    ks = k if isinstance(k, tuple) else (k,)
    return '<span class="bi">' + ''.join(f'<img src="{base}assets/brands/{x}.png?v=2" alt="" width="28" height="28" loading="lazy">' for x in ks) + '</span>'
HOBBIES = [('Ice skating', 'My favourite way to switch off. I’m on the rink whenever I can.', 'skating'),
           ('Baking sourdough', 'Patience, testing and iterating, one loaf at a time. Not so different from design.', 'sourdough'),
           ('Learning Dutch', 'Ik leer Nederlands. I’m at A2 and a little better every week.', 'dutch')]
TOOLS = [
    ('Design', [('Figma', 'Design and prototyping'), ('Storybook', 'Design systems'), ('Zeroheight', 'Design system documentation'), ('Framer', 'Web design'), ('Kittl', 'Mockups and brand visuals')]),
    ('Designing with AI', [('Claude + Figma', 'Agents, skills and connectors that edit my Figma files and design system'), ('Figma AI', 'AI features inside Figma'), ('Claude', 'Brainstorming, research, and building this site on GitHub'), ('ChatGPT', 'Ideation, UI and brand exploration'), ('Midjourney', 'Brand assets')]),
    ('Product & collaboration', [('Jira & Confluence', 'Planning and documentation'), ('Linear', 'Planning'), ('Miro', 'Workshops and brainstorming')]),
    ('Research & data', [('Lyssna', 'Usability testing'), ('Typeform', 'Surveys'), ('Clarity', 'Heatmaps and session recordings'), ('Tableau', 'Data analysis'), ('Mobbin', 'UI patterns'), ('Dribbble', 'Visual inspiration')]),
]


LANGUAGES = [('Hola', 'Spanish', 'Native'), ('Bon dia', 'Catalan', 'Native'), ('Hello', 'English', 'Full professional'), ('Bonjour', 'French', 'C1'), ('Hallo', 'Dutch', 'A2, learning')]
QUOTES = [
    ('It’s hard to find people as proactive and decisive as Aïda. She’s been a key member of the UX/UI team ever since her arrival. She’s a natural leader and a team player.', 'Mercè Delgado', 'CEO, Fluendo'),
    ('Aïda took on the challenge of redesigning the app, transforming it into a much more intuitive and user-friendly experience. Her collaborative approach and openness to iteration fostered a strong dynamic between product and design.', 'Margarida', 'Product Manager, EVPassport'),
    ('Aïda has an exceptional ability to foresee project needs and tackle them efficiently. Her designs stand out for their aesthetic appeal and functionality, reflecting her deep understanding of user experience.', 'Miguel', 'Team Lead & Senior Researcher'),
    ('An innovative thinker who can conceptualize and design aesthetically pleasing and functional products. She is always willing to take on feedback, which she incorporates into her work to ensure the final product meets or exceeds expectations.', 'Raul', 'Senior Product Manager'),
]
ARTICLES = [
    ('How I designed an app in 5 days to plan your team’s vacation', 'https://medium.com/prototypr/how-i-design-an-app-in-5-days-about-planning-your-teams-vacation-3b7c983691be', img('fe761940-f0e6-4077-b0d3-bb66180461e4/Screenshot+2024-10-14+at+22.55.02.png', 1000)),
    ('First Coach: an app for recent graduates to learn job-market basics', 'https://medium.com/prototypr/first-coach-an-app-for-recent-graduates-to-learn-job-market-basics-c014f8cb72cd', img('03bf9d4b-2294-4793-a530-b509d251450a/Screenshot+2024-10-14+at+22.44.21.png', 1000)),
    ('Wallapop: designing a new rent feature', 'https://medium.com/prototypr/wallapop-new-rent-feature-e33a2783d492', img('563ccfa6-44b0-43f2-bb94-ef2b360ffce6/Screenshot+2024-10-15+at+22.40.23.png', 1000)),
]
STUDIO = [
    ('B2B healthcare SaaS', 'UX/UI design', 'b2b-healthcare-saas', 'bbaccdcc-a09f-4d52-b8c0-96a0bba35240/amespun_Close-up_photorealistic_MacBook_Pro_mockup_screen_filli_85d9a0fb-b70c-4cf1-9c21-20e454b06405.jpg'),
    ('Luxury Service Concierge', 'No-code website + branding', 'branding-concierge-luxury', '1739098746554-KHGPYQ6666L33A0MCK2N/Free+MacBook+Pro+on+Table+Mockup+%281%29.jpg'),
    ('Outweb Studio', 'No-code website + branding', 'outweb-studio', '1738665314506-T1FMS84ZFLT0N6U159LN/Mockup.jpg'),
    ('European illustrations', 'Illustration · Etsy shop', 'illustrations', 'f3942949-4c22-41b3-8eee-a1b2b2a66ebe/il_1588xN.6003542903_2rbe.jpg'),
    ('Personal branding', 'Brand identity', 'personal-branding', '1737905645317-RYNOALK7FWQ63LGO9F4R/Free_Businness_Card_Mockup_1+%281%29.jpg'),
    ('Hair salon', 'Branding', 'hairsalon-branding', '1730817533283-W7SNPKZ16P2JUBRXK4UQ/fadfFrame+10.jpg'),
    ('Wedding stationery on Etsy', 'Print design', 'wedding-etsy', '1737394028120-KDPREP0KH25RNVYFR97F/blank-wedding-invitation-top-view.jpg'),
    ('Truffle business', 'Branding', 'branding-truffle', '1728939614178-EOL3GG4KG8O6A2JQR85D/Screenshot+2024-10-14+at+22.59.27.png'),
    ('UI design', 'Concept work', 'ui-design', 'fe761940-f0e6-4077-b0d3-bb66180461e4/Screenshot+2024-10-14+at+22.55.02.png'),
    ('Children’s publishing', 'Editorial design', 'editorial-design', '1731075935697-6ZWCAMRPZ6LLB4T7YMIS/CATALEG+TEKMAN_1.png'),
    ('Interior design', '3D visualisation', 'interior-design', '1731075618383-ZHH0FVDA4JSK35FKO1HG/Captura+de+pantalla+2015-10-28+a+las+0.59.24.png'),
]


def collage(big=False):
    return f'''<div class="collage{' big' if big else ''}" aria-hidden="true">
      <span class="ph a">{pic(PHOTOS["portrait" if big else "smile"], "", "320px")}</span>
      <span class="ph b">{pic(PHOTOS["hike"], "", "260px") if big else '<img src="@@/assets/about/sea-600.webp" srcset="@@/assets/about/sea-600.webp 600w, @@/assets/about/sea-1200.webp 1200w" sizes="260px" width="600" height="800" alt="" loading="lazy" decoding="async">'}</span>
    </div>'''


def facts():
    return '<ul class="facts">' + ''.join(f'<li><strong>{n}</strong><span>{l}</span></li>' for n, l in FACTS) + '</ul>'


def quote_html(q):
    return f'<blockquote class="q"><p>“{q[0]}”</p><footer><b>{q[1]}</b> · {q[2]}</footer></blockquote>'


def head(title, desc, base, og='assets/og/home.jpg'):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#ffffff">
<link rel="icon" type="image/png" sizes="32x32" href="{base}assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="64x64" href="{base}assets/favicon-64.png">
<link rel="apple-touch-icon" href="{base}assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Aïda Martínez Espún">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE_URL}{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="@@URL@@">
<link rel="canonical" href="@@URL@@">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Hanken+Grotesk:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{base}assets/site.css?v={CSS_V}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


MAIL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="m4 7 8 6 8-6"/></svg>'


def nav(base, current):
    items = [('Work', f'{base}work/', 'work'), ('Studio', f'{base}studio/', 'beyond'),
             ('About', f'{base}about/', 'about'), ('Contact', '#contact', 'contact')]
    cur = lambda n: ' aria-current="page"' if n == current else ''
    links = ''.join(f'<a href="{h}"{cur(n)}>{n}</a>' for n, h, _ in items)
    island = ''.join(f'<a href="{h}">{n}</a>' for n, h, _ in items[:3])
    dock = ''.join(f'<a href="{h}" data-spy="{s}"{cur(n)}>{n}</a>' for n, h, s in items)
    return f'''<header class="topbar" data-island>
  <div class="full"><div class="wrap">
    <a class="me" href="{base}"><img src="{AVATAR}" alt="" width="44" height="44"><span class="id"><b>Aïda Martínez Espún</b><small>Senior Product Designer</small></span></a>
    <nav class="links" aria-label="Main">{links}</nav>
    <button class="iconbtn" type="button" data-copy aria-label="Copy email address">{COPY_ICON}</button>
  </div></div>
  <nav class="island" aria-label="Quick navigation"><a class="home" href="{base or "./"}" aria-label="Home"><img src="{AVATAR}" alt=""></a>{island}<button type="button" data-copy>{COPY_ICON}{labels("Copy email")}</button></nav>
</header>
<nav class="dock" aria-label="Sections">{dock}</nav>
'''


ARROW = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARROW_DOWN = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 5v14M6 13l6 6 6-6"/></svg>'
EXT = '<svg class="ic ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
CHECK = '<svg class="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path pathLength="1" d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
MAIL_ICON = MAIL_SVG.replace('<svg ', '<svg class="i-mail" ')
COPY_ICON = f'<span class="swap">{MAIL_ICON}{CHECK}</span>'


def labels(idle, done='Copied'):
    return f'<span class="labels"><span class="l-idle">{idle}</span><span class="l-done" data-done>{done}</span></span>'


import json, re
IMETA = json.load(open(f'{ROOT}/_export/imgmeta.json'))
BYSRC = {v['src']: v for v in IMETA.values()}


def meta_of(u):
    """Accepts a Squarespace URL/id or a local assets/sq path; returns image meta."""
    if u in BYSRC: return BYSRC[u]
    k = u.replace(SQ, '').split('?')[0]
    return IMETA.get(k)


def best(u, w=1600):
    m = meta_of(u)
    if not m: return u
    if not m['sizes']: return '@@/' + m['src']
    ks = sorted(int(x) for x in m['sizes'])
    pick = next((k for k in ks if k >= w), ks[-1])
    return '@@/' + m['sizes'][str(pick)]


def pic(url, alt, sizes, eager=False, w=None, h=None):
    m = meta_of(url)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    if not m or not m['sizes']:
        src = '@@/' + m['src'] if m else url
        return f'<img src="{src}" alt="{alt}" {load}>'
    srcset = ', '.join(f'@@/{p} {k}w' for k, p in sorted(m['sizes'].items(), key=lambda x: int(x[0])))
    W, H = m['w'], m['h']
    return f'<img src="{best(url, 800)}" srcset="{srcset}" sizes="{sizes}" width="{W}" height="{H}" alt="{alt}" {load}>'


def tags(t):
    return '<div class="tags">' + ''.join(f'<span>{x}</span>' for x in t) + '</div>'


def card(p, lead=False):
    k = ''
    if p.get('kpis'):
        k = f'<dl class="kpis{" notes" if p.get("notes") else ""}">' + ''.join(
            f'<div class="kpi"><dt>{l}</dt><dd>{v}</dd></div>' for v, l in p['kpis']) + '</dl>'
    slug = p.get('who', '').lower().replace(' ', '-')
    co = f'<span class="co"><img src="@@/assets/logos/marks/{slug}.png?v={LOGO_V}" alt="" width="22" height="22" loading="lazy" decoding="async">{p["who"]}</span>' if p.get('who') else ''
    year = p['tags'][-1]
    chips = ''.join(f'<span class="r">{x}</span>' for x in p['role'].split(' · ')) + ''.join(f'<span>{x}</span>' for x in p['tags'][:-1])
    sizes = '(max-width: 900px) 100vw, 720px' if lead else '(max-width: 900px) 100vw, 600px'
    return f'''<a class="card{' lead' if lead else ''}" href="@@/work/{p["slug"]}/">
  <div class="media" style="view-transition-name:cover-{p["slug"]}">{pic(p["cover"], p["alt"], sizes)}</div>
  <div class="body">
    <div class="card-top"><div class="chips">{co}{chips}</div><span class="yr">{year}</span></div>
    <h3>{p["title"]}<span class="go" aria-hidden="true">&nbsp;{ARROW}</span></h3>
    {k}
  </div>
</a>'''


def small(e):
    return f'''<a class="small" href="@@/work/{e["slug"]}/">
  <div class="media">{pic(e["cover"], e["alt"], "(max-width: 600px) 100vw, (max-width: 900px) 50vw, 380px", w=1600, h=1000)}</div>
  <b>{e["title"]} {ARROW}</b><span>{e["meta"]}</span>
</a>'''


def contact(base=''):
    pages = [('Work', f'{base}work/'), ('Studio', f'{base}studio/'), ('About', f'{base}about/')]
    work = [(p['short'], f'{base}work/' + p['slug'] + '/') for p in FEATURED]
    social = [('LinkedIn', 'https://www.linkedin.com/in/amespun/'), ('Behance', 'https://www.behance.net/amespun'),
              ('GitHub', 'https://github.com/amespun'), ('Dribbble', 'https://dribbble.com/amespun'), ('Medium', 'https://medium.com/@amespun'),
              ('ADPList', 'https://adplist.org/mentors/aida-martinez-espun')]
    li = lambda xs: ''.join(f'<li><a href="{h}">{n}</a></li>' for n, h in xs)
    others = [x for x in social if x[0] != 'LinkedIn']
    LI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.96 1.33-1.96 2.7V21h-4z"/></svg>'
    return f'''<footer class="footer" id="contact"><div class="card-dark">
  <p class="greet"><span data-greet>Hola</span>, let’s talk.</p>
  <p class="sub">Spanish, Catalan, English and French at work. Dutch at A2.</p>
  <div class="reach">
    <button class="ch" type="button" data-copy aria-label="Copy email address amespun@gmail.com"><span class="ic2">{MAIL_SVG}</span><span class="tx"><small>Email</small><b>amespun@gmail.com</b></span><em>{COPY_ICON}{labels("Copy")}</em></button>
    <a class="ch li" href="https://www.linkedin.com/in/amespun/"><span class="av"><img src="{AVATAR}" alt="" loading="lazy"><i>{LI}</i></span><span class="tx"><small>Aïda Martínez Espún<span class="long"> · Senior Product Designer at Skydreams</span></small><b>Message me on LinkedIn</b></span><em>Open {EXT}</em></a>
  </div>
  <div class="foot-row"><ul>{li(others)}</ul><span>Based in the Netherlands · © <span data-year>{__import__('datetime').date.today().year}</span> Aïda Martínez Espún · Designed and built by me.</span></div>
</div></footer>
'''


def foot():
    return '''</main>
<script>
// Copy email: the mail icon cross-fades into a check that draws itself, the label slides to "Copied"
document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', async () => {
  const done = b.querySelector('[data-done]');
  try {
    await navigator.clipboard.writeText('amespun@gmail.com');
    if (done) done.textContent = 'Copied';
    if (b.classList.contains('iconbtn')) b.setAttribute('aria-label', 'Email copied');
  } catch {
    if (done) done.textContent = 'amespun@gmail.com';
  }
  b.classList.add('copied');
  clearTimeout(b._t);
  b._t = setTimeout(() => {
    b.classList.remove('copied');
    if (b.classList.contains('iconbtn')) b.setAttribute('aria-label', 'Copy email address');
  }, 2000);
}));

// Header collapses into the island after the first screen
const bar = document.querySelector('[data-island]');
const onScroll = () => bar.classList.toggle('scrolled', window.scrollY > 120);
window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

// Keep years of experience and time in my current role current between rebuilds
(() => {
  const now = new Date(), Y = now.getFullYear(), M = now.getMonth() + 1;
  document.querySelectorAll('[data-since]').forEach(el => {
    const [y, m] = el.dataset.since.split('-').map(Number);
    el.textContent = Y - y - (M < m ? 1 : 0);
  });
  document.querySelectorAll('[data-year]').forEach(el => { el.textContent = Y; });
  document.querySelectorAll('[data-from]').forEach(el => {
    const [y, m] = el.dataset.from.split('-').map(Number);
    const n = (Y - y) * 12 + (M - m) + 1, yr = Math.floor(n / 12), mo = n % 12;
    el.textContent = [yr ? yr + (yr > 1 ? ' yrs' : ' yr') : '', mo ? mo + (mo > 1 ? ' mos' : ' mo') : ''].filter(Boolean).join(' ');
  });
})();

// Greeting in my languages
const words = ['Hola', 'Bon dia', 'Hello', 'Bonjour', 'Hallo'];
const greet = document.querySelector('[data-greet]');
if (greet && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  let i = 0;
  setInterval(() => {
    greet.classList.add('out');
    setTimeout(() => { i = (i + 1) % words.length; greet.textContent = words[i]; greet.classList.remove('out'); }, 250);
  }, 2400);
}

// Highlight the current section in the phone dock
const spy = [...document.querySelectorAll('#about,#beyond,#contact')];
if (spy.length > 1) {
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) document.querySelectorAll('[data-spy]').forEach(a => a.dataset.spy === e.target.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
  }), { rootMargin: '-45% 0px -50% 0px' });
  spy.forEach(s => io.observe(s));
}

</script>
</body>
</html>
'''


def more_work(base=''):
    rest = [p for p in PROJECTS if p not in FEATURED[:2]]
    thumbs = ''.join(f'<span style="--i:{n}">{pic(p["cover"], "", "96px")}</span>' for n, p in enumerate(rest[:5]))
    names = ' · '.join(p['short'] for p in rest[:3]) + ' and more'
    return f'''<a class="more-work" href="{base}work/">
      <span class="stack" aria-hidden="true">{thumbs}</span>
      <span class="text"><b>{len(rest)} more projects</b><span>{names}</span></span>
      <span class="btn primary">See all work {ARROW}</span>
    </a>'''


HOME_BRING = [
    ('UX strategy', 'Aligning <strong>product, engineering and design</strong> on what to build and why. Depending on the company, also <strong>support, customer success, sales, marketing and growth</strong>.'),
    ('Design systems', 'Starting design systems <strong>from scratch</strong>, <strong>scaling</strong> them and helping them grow, with <strong>engineers and every stakeholder</strong> on board, and pushing for <strong>adoption</strong>.'),
    ('Product discovery', '<strong>Qualitative and quantitative interviews</strong>, <strong>prototypes</strong> and usability tests on <strong>Lyssna</strong>, before a single sprint is spent.'),
    ('Growth & data', 'I make <strong>design decisions based on data</strong>: I <strong>analyse product data</strong> to find what to change, and <strong>measure the impact</strong> once it ships.'),
    ('UI & brand', 'My <strong>design degree</strong> shows in the craft: <strong>polished, consistent UI</strong>, and <strong>brand alignment</strong> when the product needs it.'),
    ('Leadership', '<strong>Mentoring designers</strong> and <strong>raising UX maturity</strong> across teams.'),
]
HOME_STATS = [('−39.8%', 'Support tickets', 'EV charging dashboard for property managers, EVPassport.'),
              ('+46.6%', 'Engagement', 'App-free EV charging across iOS, Android and App Clip.'),
              ('7→3 min', 'Onboarding', 'Teampact retrospectives that teams actually finish, Haufe Group.'),
              (P_YRS + '+', 'Years in product', 'Startups and scale-ups, from Barcelona to the Netherlands.')]
HOME_JS = r"""
// Home: count the numbers up once, and the "What I bring" list
(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const run = el => {
    const raw = el.textContent; const m = raw.match(/[\d.]+/); if (!m || still) return;
    const end = parseFloat(m[0]); const dec = (m[0].split('.')[1] || '').length; const t0 = performance.now(); const dur = 900;
    const tick = t => { const p = Math.min(1, (t - t0) / dur); const e = 1 - Math.pow(1 - p, 3);
      el.textContent = raw.replace(m[0], (end * e).toFixed(dec)); if (p < 1) requestAnimationFrame(tick); else el.textContent = raw; };
    requestAnimationFrame(tick);
  };
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } }), {threshold: .6});
  document.querySelectorAll('[data-count]').forEach(el => { if (!/→/.test(el.textContent)) io.observe(el); });
  const items = [...document.querySelectorAll('.h-bring .words li')]; const txt = document.querySelector('[data-bring-text]');
  const pick = li => { items.forEach(x => { x.classList.toggle('on', x === li); x.querySelector('button').setAttribute('aria-pressed', x === li); }); if (txt) txt.innerHTML = li.querySelector('template').innerHTML; };
  items.forEach(li => { li.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') pick(li); }); li.querySelector('button').addEventListener('click', () => pick(li)); });
})();
"""


def home():
    beyond = ''.join(
        f'<li><b>{t}</b><p>{d}</p>' + (f'<a class="ext-link" href="{l[1]}">{l[0]} {EXT if l[1].startswith("http") else ARROW}</a>' if l else '') + '</li>' for t, d, l in BEYOND)
    stats = ''.join(f'<div><dt data-count>{v}</dt><dd><b>{t}</b><span>{d}</span></dd></div>' for v, t, d in HOME_STATS)
    words = ''.join(f'<li{" class=on" if i == 0 else ""}><button type="button" aria-pressed="{"true" if i == 0 else "false"}">{w}</button><template>{d}</template></li>' for i, (w, d) in enumerate(HOME_BRING))
    return head('Aïda Martínez Espún · Senior Product Designer',
                f'Senior Product Designer in the Netherlands with {yrs_since(PRODUCT_SINCE)}+ years in product design, across B2B and B2C SaaS, marketplaces and green tech.', '') + nav('', None) + f'''
<main class="wrap" id="main">
  <section class="hero">
    <div>
      <h1>I design B2B and B2C products people stick with.</h1>
      <p class="lede">Senior Product Designer with <strong>{P_YRS}+ years</strong> across <strong>SaaS, marketplaces, green tech and AI products</strong>, from discovery to <strong>measurable results</strong>, with <strong>AI in my everyday workflow</strong>.</p>
      <div class="hero-actions">
        <a class="btn primary" href="#work">View selected work {ARROW_DOWN}</a>
        <a class="btn secondary" href="#ai-build">Apps I build with AI {ARROW_DOWN}</a>
      </div>
    </div>
    <div class="art">{pic(DEVICES, "Product screens from recent projects", "(max-width: 900px) 100vw, 520px", eager=True, w=1500, h=1060)}</div>
  </section>
  <div class="worked"><p>Worked with</p><ul class="logos" aria-label="Companies I’ve worked with">{''.join(f'<li class="{k}"><img src="{logo_src(u)}" alt="{n}" loading="lazy" decoding="async"></li>' for n, u, k in LOGOS)}</ul></div>

  <section class="band dark h-stats" aria-labelledby="h-stats-h">
    <div class="in">
      <div class="h-stats-head">
        <h2 class="h2" id="h-stats-h">From complex to simple.</h2>
        <p>Companies bring me their <strong>most complex products</strong>. I make them simple, and <strong>every number behind it is a design decision</strong>. Here’s what my work changed.</p>
      </div>
      <dl>{stats}</dl>
    </div>
  </section>

  <section class="section" id="work">
    <div class="section-head"><h2>Selected work</h2><a class="more-link" href="work/">All {len(PROJECTS)} projects {ARROW}</a></div>
    <div class="grid featured">{card(FEATURED[0], lead=True)}{card(FEATURED[1], lead=True)}</div>
  </section>

  <section class="section ai-build" id="ai-build" aria-labelledby="ai-build-h">
    <div class="section-head ai-build__head">
      <div>
        <span class="ai-build__tag">Side projects · built solo with AI</span>
        <h2 class="h2" id="ai-build-h">Products I build with AI</h2>
        <p>Live apps I take from idea to launch <strong>on my own</strong>: strategy, UX and brand by me, every line of code written with AI.</p>
      </div>
    </div>
    <div class="ai-build__grid">
      <a class="ai-build__card" href="studio/ronda/">
        <div class="ai-build__media"><img src="assets/ronda/card-1600.webp?v=10" srcset="assets/ronda/card-800.webp?v=10 800w, assets/ronda/card-1600.webp?v=10 1600w" sizes="(max-width: 900px) 100vw, 600px" width="1600" height="1000" alt="Ronda on an iPhone on a kitchen counter, showing the recipe library" loading="lazy" decoding="async"></div>
        <div class="ai-build__text">
          <b class="ai-build__name">Ronda <span>Recipe app</span></b>
          <p>Turns saved recipes into meals cooked again.</p>
          <ul class="ai-build__stats"><li><b>4</b>languages</li><li><b>110/295</b>recipes auto-repaired</li></ul>
          <span class="more-link">Read the case study {ARROW}</span>
        </div>
      </a>
      <a class="ai-build__card ai-build__card--allez" href="studio/allez/">
        <div class="ai-build__media"><img src="assets/allez/card-1600.webp?v=3" srcset="assets/allez/card-800.webp?v=3 800w, assets/allez/card-1600.webp?v=3 1600w" sizes="(max-width: 900px) 100vw, 600px" width="1600" height="1000" alt="Allez on an iPhone held in a home gym, showing the Today screen" loading="lazy" decoding="async"></div>
        <div class="ai-build__text">
          <b class="ai-build__name">Allez <span>Workout app</span></b>
          <p>A coach’s plan you can follow with one hand.</p>
          <ul class="ai-build__stats"><li><b>120</b>releases in 10 days</li><li><b>885</b>exercises</li></ul>
          <span class="more-link">Read the case study {ARROW}</span>
        </div>
      </a>
    </div>
  </section>

  <section class="band dark h-bring" aria-labelledby="h-bring-h">
    <div class="in">
      <div class="left">
        <h2 class="h2" id="h-bring-h">What I bring</h2>
        <p data-bring-text aria-live="polite">{HOME_BRING[0][1]}</p>
      </div>
      <ul class="words">{words}</ul>
    </div>
  </section>

  <section class="section about-home" id="about">
    {collage()}
    <div class="about-copy">
      <h2 class="h2">Hi, I’m Aïda.</h2>
      <p class="subtitle">Crafting digital experiences that matter.</p>
      <p>I spent <strong>ten years in Barcelona</strong> designing <strong>B2B and B2C products</strong> for Spanish startups and for US, German and UK companies with teams there. Now I’m in <strong>the Netherlands</strong>. I like the messy part: getting <strong>product, engineering and the business aligned</strong> on what to build, then <strong>proving it with research and numbers</strong>.</p>
      {facts()}
      {quote_html(QUOTES[0])}
      <a class="more-link" href="about/">More about me {ARROW}</a>
    </div>
  </section>

  <section class="section beyond" id="beyond">
    <div class="intro"><h2 class="h2">Beyond the day job</h2><p>What I design when nobody asks me to.</p></div>
    <ul>{beyond}</ul>
  </section>
''' + contact() + foot().replace('</script>', HOME_JS + '</script>', 1)


def work():
    return head('Work · Aïda Martínez Espún', 'Product design case studies by Aïda Martínez Espún: EV charging, B2B SaaS, marketplaces and more.', '../') + nav('../', 'Work') + f'''
<main class="wrap" id="main">
  <section class="page-head">
    <h1>Product design case studies</h1>
    <p><strong>{len(PROJECTS)} projects</strong> from my full-time roles in <strong>B2B and B2C SaaS, marketplaces and green tech</strong>. Each one shows the problem, my role and <strong>what changed</strong>.</p>
  </section>
  <section class="section work-all" style="margin-top:48px" aria-label="All projects">
    <div class="grid">{''.join(card(p) for p in PROJECTS)}</div>
  </section>
''' + contact('../') + foot()


def about():
    logo_of = {n: (u, k) for n, u, k in LOGOS}
    def mark(c):
        u, k = logo_of.get(c, (None, ''))
        z = {'Badi': 1.75, 'Airflye': 1.2}.get(c)
        st = f' style="--z:{z}"' if z else ''
        return f'<span class="logo {k}" aria-hidden="true"><img src="{logo_src(u)}" alt="" loading="lazy" decoding="async"{st}></span>' if u else '<span class="logo" aria-hidden="true"></span>'
    def row(c, cc, k, r, y):
        tag = ''.join(f' <em class="{"fl" if t.startswith("Freelance") else ""}">{t}</em>' for t in cc.split('|')) if cc else ''
        return f'''<li>{mark(c)}<div><b><a class="co" href="{SITES[c]}" target="_blank" rel="noopener">{c}<span class="sr"> (opens in a new tab)</span><i class="ext" aria-hidden="true">{EXT}</i></a>{tag}</b><span>{r}</span></div><div class="meta"><span class="yr">{span(y)[0]}</span><span class="kind"><span class="dur"{f' data-from="{y.split("|")[0]}"' if y.endswith('|now') else ''}>{span(y)[1]}</span><span class="dot" aria-hidden="true"> · </span>{k}</span></div></li>'''
    exp = ''.join(f'''<div class="place"><p class="where"><b>{name}</b><span>{note}</span></p><ol class="timeline">{''.join(row(*e[:5]) for e in EXPERIENCE if e[5] == key)}</ol></div>''' for key, name, note in PLACES)
    langs = ''.join(f'<li><span class="hi">{flag(LANGCODE[n])}<span lang="{LANGCODE[n]}">{g}</span></span><b>{n}</b><span>{l}</span></li>' for g, n, l in LANGUAGES)
    arts = ''.join(f'''<a class="small" href="{u}"><div class="media">{pic(im, "", "(max-width: 600px) 100vw, 380px", w=1600, h=1000)}</div><b>{tt} {EXT}</b><span>Prototypr · Medium</span></a>''' for tt, u, im in ARTICLES)
    return head('About · Aïda Martínez Espún', 'About Aïda Martínez Espún, Senior Product Designer in the Netherlands: experience, expertise, languages and recommendations.', '../') + nav('../', 'About') + f'''
<main class="wrap" id="main">
  <section class="about-hero">
    <div>
      <h1>Specialised in Business UX Strategy, B2B2C SaaS and AI products</h1>
      <p class="lede"><strong>{P_YRS}+ years</strong> of experience in <strong>startups</strong> and <strong>scale-ups</strong>, and <strong>{D_YRS}+ years</strong> in the <strong>design</strong> field. I specialise in <strong>UX strategy</strong>, <strong>design systems</strong>, and aligning user experience with <strong>business impact</strong>, particularly in <strong>B2B2C SaaS</strong>. I design <strong>AI products</strong> and use <strong>AI in my daily workflow</strong>, from research and prototyping to shipping, to move faster without losing quality.</p>
      <p class="lede">I thrive on solving <strong>complex problems</strong>, <strong>strategic thinking</strong>, <strong>scaling</strong> design processes, and <strong>collaborating</strong> across <strong>product</strong>, <strong>engineering</strong> and <strong>leadership</strong> teams. I’ve also been a <strong>mentor</strong> on <strong>ADPList</strong>, supporting the next generation of designers. I’m a <strong>people person</strong>: I do my best work <strong>face to face</strong>, so I enjoy going to the office and working side by side with my team, not 100% remote.</p>
      <p class="lede">As a side project, I do <strong>branding</strong> and build <strong>websites and apps with AI</strong> for <strong>small businesses</strong> and my own products, and I design <strong>European-inspired illustrations</strong> that I sell on <strong>Etsy</strong>, blending tech and creativity in hands-on projects.</p>
      {facts()}
    </div>
    <div class="about-mosaic solo"><span class="ph portrait"><img src="@@/assets/img/793587e8-8abb-42ed-bd6b-bdae4ff21f79-800.webp" srcset="@@/assets/img/793587e8-8abb-42ed-bd6b-bdae4ff21f79-800.webp 800w, @@/assets/img/793587e8-8abb-42ed-bd6b-bdae4ff21f79-1280.webp 1280w" sizes="(max-width: 900px) 62vw, 430px" width="1280" height="1280" alt="Aïda Martínez Espún" fetchpriority="high"><span class="tag-loc">Barcelona <span aria-hidden="true">→</span> Utrecht area</span></span></div>
  </section>

  <section class="section split">
    <h2 class="h2">Experience</h2>
    <div class="places">{exp}</div>
  </section>

  <section class="section split">
    <h2 class="h2">Education</h2>
    <ol class="edu">{''.join(f'<li><span class="emark"><img src="../assets/brands/{lg}" alt="" width="44" height="44" loading="lazy"></span><div><b>{d}</b><span>{sch} · {loc}</span></div><span class="yr">{y}</span></li>' for d, sch, loc, y, lg in EDUCATION)}</ol>
  </section>

  <section class="section split">
    <h2 class="h2">What I bring</h2>
    <ul class="chips">{''.join(f'<li>{e}</li>' for e in EXPERTISE)}</ul>
  </section>

  <section class="section split">
    <h2 class="h2">Tools I use</h2>
    <div class="tools">{''.join(f'<div><p>{g}</p><ul>' + ''.join(f'<li>{brand(n)}<b>{n}</b><span>{d}</span></li>' for n, d in items) + '</ul></div>' for g, items in TOOLS)}</div>
  </section>

  <section class="section split">
    <h2 class="h2">Languages</h2>
    <ul class="langs">{langs}</ul>
  </section>


  <section class="band grey say" aria-labelledby="say-h">
    <div class="in">
      <div class="section-head"><h2 id="say-h">What people say</h2></div>
      <div class="quotes">{''.join(quote_html(q) for q in QUOTES)}</div>
    </div>
  </section>

  <section class="section">
    <div class="section-head"><h2>Writing</h2><a class="more-link" href="https://medium.com/@amespun">All articles {EXT}</a></div>
    <div class="earlier">{arts}</div>
  </section>
''' + outside_work() + contact('../') + foot()


def outside_work():
    def ph(src, srcset, alt, cap, pos='50% 50%'):
        return f'<figure><div class="ow-img"><img src="{src}" srcset="{srcset}" sizes="(max-width: 900px) 50vw, 300px" alt="{alt}" loading="lazy" decoding="async" style="object-position:{pos}"></div><figcaption>{cap}</figcaption></figure>'
    a = lambda k: (f'@@/assets/about/{k}-600.webp', f'@@/assets/about/{k}-600.webp 600w, @@/assets/about/{k}-1200.webp 1200w')
    h = '@@/assets/img/2a2f48c6-6e38-4c9f-9a1f-aba8a4749d2a'
    items = [
        ph(*a('events'), 'At the Enterprise UX conference by Amsterdam UX, coffee in hand', 'Design events', '50% 45%'),
        ph(*a('bread'), 'A home-baked sourdough loaf cooling on a rack', 'Baking sourdough', '50% 55%'),
        ph(f'{h}-800.webp', f'{h}-800.webp 800w, {h}-1600.webp 1600w', 'Aïda hiking in the mountains, seen from behind', 'Hiking'),
        ph(*a('travel'), 'Aïda walking down a sunny street with bunting in a Dutch town', 'Travelling', '50% 60%'),
        ph(*a('sea'), 'Rowing a small boat in a clear turquoise cove in Menorca', 'By the Mediterranean', '50% 55%'),
    ]
    return f'''
  <section class="section outside">
    <div class="section-head"><h2>Outside work</h2></div>
    <div class="ow-grid">{''.join(items)}</div>
  </section>'''


STUDIO_GROUPS = [
    ('Products I build with AI', 'Live, working apps I take from idea to launch <strong>on my own</strong>: strategy, UX and brand by me, every line of code written with AI. Not concepts, shipped products.', ['ronda', 'allez']),
    ('Websites and UI', 'No-code websites and interfaces for small businesses, <strong>from the first sketch to launch</strong>.', ['branding-concierge-luxury', 'outweb-studio', 'ui-design']),
    ('Branding and print', 'Logos, identities and print, <strong>made to feel personal</strong>.', ['personal-branding', 'hairsalon-branding', 'branding-truffle', 'wedding-etsy', 'editorial-design']),
    ('Illustration and 3D', 'European illustrations I sell on <strong>Etsy</strong>, and interior visualisation.', ['illustrations', 'interior-design']),
]


RONDA_CARD = f'''<a class="small" href="@@/studio/ronda/"><div class="media"><img src="@@/assets/ronda/card-800.webp?v=10" srcset="@@/assets/ronda/card-800.webp?v=10 800w, @@/assets/ronda/card-1600.webp?v=10 1600w" sizes="(max-width: 600px) 100vw, (max-width: 900px) 100vw, 600px" width="1600" height="1000" alt="" loading="lazy" decoding="async"></div><b>Ronda recipe app {ARROW}</b><span>Designed and built solo, entirely with AI</span></a>'''


ALLEZ_CARD = f'''<a class="small" href="@@/studio/allez/"><div class="media"><img src="@@/assets/allez/card-800.webp?v=3" srcset="@@/assets/allez/card-800.webp?v=3 800w, @@/assets/allez/card-1600.webp?v=3 1600w" sizes="(max-width: 600px) 100vw, (max-width: 900px) 100vw, 600px" width="1600" height="1000" alt="" loading="lazy" decoding="async"></div><b>Allez workout app {ARROW}</b><span>Designed and built solo, entirely with AI</span></a>'''


def studio():
    by = {sl: (n, k, u) for n, k, sl, u in STUDIO}
    def item(sl):
        if sl == 'ronda':
            return RONDA_CARD
        if sl == 'allez':
            return ALLEZ_CARD
        n, k, u = by[sl]
        if sl == 'hairsalon-branding':
            return f'''<a class="small" href="@@/studio/{sl}/"><div class="media"><img src="@@/assets/studio/hairsalon-card-800.webp" srcset="@@/assets/studio/hairsalon-card-800.webp 800w, @@/assets/studio/hairsalon-card-1600.webp 1600w" sizes="(max-width: 600px) 100vw, (max-width: 900px) 50vw, 380px" width="1600" height="1000" alt="" loading="lazy" decoding="async"></div><b>{n} {ARROW}</b><span>{k}</span></a>'''
        return f'''<a class="small" href="@@/studio/{sl}/"><div class="media">{pic(SQ + u, "", "(max-width: 600px) 100vw, (max-width: 900px) 50vw, 380px", w=1600, h=1000)}</div><b>{n} {ARROW}</b><span>{k}</span></a>'''
    groups = ''.join(f'''
  <section class="section studio-group" aria-labelledby="sg-{i}">
    <div class="sg-head"><h2 id="sg-{i}">{t}</h2><p>{d}</p></div>
    <div class="earlier{' earlier--wide' if i == 0 else ''}">{''.join(item(x) for x in xs)}</div>
  </section>''' for i, (t, d, xs) in enumerate(STUDIO_GROUPS))
    return head('Studio · Aïda Martínez Espún', 'ämespun studio: freelance websites, branding and illustration by Aïda Martínez Espún.', '../') + nav('../', 'Studio') + f'''
<main class="wrap" id="main">
  <section class="page-head">
    <h1>ämespun studio</h1>
    <p>My <strong>freelance and side work</strong>, next to my full-time role as a product designer. <strong>Apps, websites, branding and illustration</strong> for small businesses, friends and people with an idea.</p>
  </section>
{groups}
''' + contact('../') + foot()



# ---------- Case studies and studio pages, rebuilt from the Squarespace export ----------
# Three-line overview per case study, written from the case study's own text.
SUMMARY = {
    'b2b-saas-ev-charging': ('Operators and businesses had no central, reliable place to manage their EV charging networks, monitor stations and handle their users.',
                             '<strong>Sole product designer.</strong> Led the UX strategy, built the first design system, ran research and aligned product, engineering, sales and support.',
                             '<strong>39.8% fewer</strong> support tickets, <strong>23.4% more</strong> engagement, <strong>14% more</strong> new business owners and <strong>60% more</strong> role-management sessions.'),
    'b2c-ev-charging': ('Drivers struggled with navigation and unclear charger screens across the web, the native app and the App Clip, so many ended up calling support.',
                        '<strong>Sole product designer</strong> across iOS, Android and web: UX strategy, design system, research and roadmap with product and engineering.',
                        '<strong>46.6% more</strong> engagement, <strong>7.4% more</strong> new users and <strong>39.8% fewer</strong> support tickets.'),
    'saas-team-development': ('Teampact helps teams improve collaboration through performance metrics, but people found it too complex and time-consuming to use.',
                              '<strong>Senior product designer.</strong> Defined the product strategy with PMs, led design end to end from research to usability testing, and mentored designers.',
                              'Onboarding from <strong>7 to 3 minutes</strong>, survey completion from <strong>60% to 80%</strong>, NPS from <strong>45 to 60</strong>, <strong>+20%</strong> retention and <strong>+15%</strong> subscriptions.'),
    'ai-fleet-manager': ('Fleet operators lose uptime and money because mechanical issues go undetected until something fails.',
                         '<strong>Senior product designer</strong> in a small team: UX strategy, experimenting with AI and designing the platform from scratch.',
                         'A <strong>long waiting list</strong> of fleet operators keen to sign up, before any production code: research, MVP designs and a landing page in a <strong>6-month discovery</strong>.'),
    'marketplace-growth': ('Make renting a room in a big city simple, and keep people coming back to the app, by understanding tenants’ and landlords’ pain points.',
                           '<strong>Product designer on the growth team</strong>, with two PMs and two development teams: interviews, UX and visual decisions, fast iteration and data analysis.',
                           'Growth experiments shaped by <strong>interviews, prototypes and data</strong>, shipped in fast iterations.'),
    'design-system': ('Designers and developers at Badi needed one shared source of foundations, components and patterns.',
                      '<strong>Product designer:</strong> research, naming, the Sketch library, documentation and the workflow with engineers.',
                      '<strong>Habitat</strong>, Badi’s first design system, with a shared library and documentation for design and engineering.'),
    'videogame-platform': ('Help gamers find other players to match with and discover new videogames.',
                           '<strong>Product designer:</strong> competitive analysis, personas, user flows, prototypes, style guide, branding and logo.',
                           'A social platform taken from <strong>research to build</strong> with engineering, with its own brand and style guide.'),
}
DIVIDERS = re.compile(r'more detailed explanation|full process', re.I)
METRIC_CH = re.compile(r'impact|result|outcome', re.I)

CONTENT = json.load(open(f'{ROOT}/_export/content.json'))
LABELS = {'year', 'company', 'services', 'stack', 'client', 'role', 'work done'}
BANNER = re.compile(r'Need a UX|Let.s be in touch', re.I)
BANNER_IMG = '633357c5'
HERO_LINKS = []
HIDDEN_STUDIO = {'b2b-healthcare-saas'}  # Squarespace page only said 'Coming soon'
BACK = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H5M11 18l-6-6 6-6"/></svg>'


def txt(h):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip()


def heading(h):
    h = re.sub(r':\s*$', '', h.strip())
    h = re.sub(r'<br\s*/?>', ' ', h)
    h = re.sub(r'</?(strong|b|em|i)>', '', h)
    return re.sub(r'\s+', ' ', h).strip()


def is_spaced(h):
    return bool(re.fullmatch(r'(?:\S\s+){4,}\S', txt(h)))


def unspace(h):
    t = re.sub(r'\s{2,}', '|', re.sub(r'<[^>]+>', ' ', h).strip())
    t = ' '.join(w.replace(' ', '') for w in t.split('|'))
    return t.capitalize()


def items_of(key):
    out = []
    for si, sec in enumerate(CONTENT.get(key, [])):
        if sec['t'] != 'section':
            continue
        for b in sec['blocks']:
            for it in b['items']:
                out.append(dict(it, sec=si))
    return out


def split_hero(items):
    first = items[0]['sec'] if items else 0
    title = intro = None
    meta, body = [], []
    i = 0
    while i < len(items):
        it = items[i]
        if it['sec'] != first:
            body.extend(items[i:])
            break
        t = it['t']
        if t == 'p' and txt(it['html']).lower() in LABELS and i + 1 < len(items) and items[i + 1]['t'] in ('h4', 'h3', 'p'):
            meta.append((txt(it['html']).capitalize(), items[i + 1]['html']))
            i += 2
            continue
        if t == 'button' and (it.get('href') or '').startswith('http'):
            HERO_LINKS.append((re.sub(r'\s*[→›»>]+\s*$', '', txt(it['html'])), it['href']))
            i += 1
            continue
        if t == 'h1' and title is None:
            title = heading(it['html'])
        elif t == 'p' and is_spaced(it['html']):
            body.append(dict(it, t='note'))
        elif t == 'p' and intro is None:
            intro = it['html']
        else:
            body.append(it)
        i += 1
    return title, intro, meta, body


def figure(run):
    def one(it):
        w, h = int(it.get('w') or 0), int(it.get('h') or 0)
        tall = ' tall' if w and h and h / w > 1.6 else ''
        if it.get('solo'):
            m = meta_of(it['src']) or {}
            nw = int(m.get('w') or w or 0)
            cap = f' style="max-width:{nw}px;margin-inline:auto"' if nw and nw < 1300 else ''
            return f'<figure class="cs-fig solo"{cap}>{pic(it["src"], it.get("alt") or "", "(max-width: 900px) 100vw, 1320px")}</figure>'
        return f'<figure class="cs-fig{tall}">{pic(it["src"], it.get("alt") or "", "(max-width: 900px) 100vw, 1120px")}</figure>'
    if len(run) == 1:
        return one(run[0])
    return '<div class="cs-gallery">' + ''.join(one(x) for x in run) + '</div>'


POINT = re.compile(r'^\s*(?P<e1>[^\w<\s&]{1,4}\s*)?<strong>\s*(?P<e2>[^\w<\s&]{1,4}\s*)?(?P<t>.+?)(?:<br\s*/?>)?\s*</strong>\s*(?:<br\s*/?>|[–—:-])?\s*(?P<d>.*)$', re.S)
NUM = re.compile(r'([−+-]?\d[\d.,]*\s?%|\d+\s?(?:→|->|to)\s?\d+%?)')


def as_point(html):
    m = POINT.match(html)
    if not m:
        return None
    t = heading(m.group('t')).strip(' –-:')
    d = m.group('d').strip()
    e = (m.group('e1') or m.group('e2') or '').strip()
    if not t or len(txt(t)) > 90 or txt(d) == txt(t):
        return None
    if not txt(d) and not e:
        return None
    return dict(e=e, t=t, d=d)


def points_html(pts, metric=False):
    cells = ''
    for p in pts:
        n = NUM.search(p['t']) if metric else None
        nd = NUM.search(txt(p['d'])) if metric and not n else None
        d = f'<span>{p["d"]}</span>' if txt(p['d']) else ''
        if n:
            label = (p['t'][:n.start()] + p['t'][n.end():]).strip(' –-:')
            cells += f'<li class="metric"><strong class="n">{n.group(1)}</strong><b>{label}</b>{d}</li>'
        elif nd:
            cells += f'<li class="metric"><strong class="n">{nd.group(1)}</strong><b>{p["t"]}</b>{d}</li>'
        elif p.get('plain'):
            cells += f'<li class="plain"><span>{p["d"]}</span></li>'
        else:
            e = f'<i aria-hidden="true">{p["e"]}</i>' if p['e'] else ''
            cells += f'<li>{e}<b>{p["t"]}</b>{d}</li>'
    return f'<ul class="cs-points{" metrics" if metric else ""}">{cells}</ul>'


CSO = ('challenge', 'problem', 'solution', 'approach', 'outcome', 'result', 'results', 'goal', 'impact')


def is_label(it):
    if it['t'] not in ('p', 'note'):
        return False
    t = txt(it['html'])
    if is_spaced(it['html']):
        return True
    return bool(t) and t.upper() == t and any(ch.isalpha() for ch in t) and len(t.split()) <= 5 and len(t) < 48


def label_text(it):
    t = txt(it['html'])
    return unspace(it['html']) if is_spaced(it['html']) else t.capitalize()


def prepare(run, chname=''):
    out, i = [], 0
    while i < len(run):
        it = run[i]
        nxt = run[i + 1] if i + 1 < len(run) else None
        # Challenge / Solution / Outcome blocks
        if is_label(it) and txt(it['html']).lower() in CSO:
            parts, j = [], i
            while j < len(run) and is_label(run[j]) and txt(run[j]['html']).lower() in CSO:
                lab, body, j = label_text(run[j]), [], j + 1
                while j < len(run) and not is_label(run[j]) and run[j]['t'] in ('p', 'ul', 'ol'):
                    body.append(run[j]); j += 1
                parts.append((lab, body))
            if len(parts) >= 2:
                out.append({'t': 'cso', 'parts': parts}); i = j; continue
            if len(parts) == 1 and parts[0][1]:
                out.append({'t': 'h3', 'html': parts[0][0]}); out.extend(parts[0][1]); i = j; continue
        # Label + statement -> callout
        if is_label(it) and nxt and nxt['t'] in ('h3', 'h4') and len(txt(nxt['html'])) > 60:
            out.append({'t': 'callout', 'html': heading(nxt['html']), 'cap': label_text(it)}); i += 2; continue
        if is_label(it):
            if nxt is None:
                i += 1; continue
            out.append({'t': 'h3', 'html': label_text(it)}); i += 1; continue
        # Short subheading + one paragraph, repeated -> cards
        if it['t'] in ('h3', 'h4') and len(txt(it['html'])) <= 60 and nxt and nxt['t'] == 'p' and len(txt(nxt['html'])) <= 420:
            pairs, j = [], i
            while j + 1 < len(run) and run[j]['t'] in ('h3', 'h4') and len(txt(run[j]['html'])) <= 60 and run[j + 1]['t'] == 'p' and len(txt(run[j + 1]['html'])) <= 420 and (j + 2 >= len(run) or run[j + 2]['t'] in ('h3', 'h4')):
                pairs.append(dict(e='', t=heading(run[j]['html']), d=run[j + 1]['html'])); j += 2
            if len(pairs) >= 2:
                out.append({'t': 'pts', 'pts': pairs}); i = j; continue
        # "#1 … #2 …" or one-line-per-goal paragraphs -> text cards
        if it['t'] == 'p':
            lines = [l.strip() for l in re.split(r'<br\s*/?>', it['html']) if txt(l)]
            if len(lines) >= 3 and all(re.match(r'#\d', txt(l)) for l in lines):
                out.append({'t': 'pts', 'pts': [dict(e='', t='', d=re.sub(r'^#\d+\s*', '', txt(l)), plain=True) for l in lines]}); i += 1; continue
        # Plain lists in role / takeaway chapters -> text cards
        if it['t'] == 'ul' and re.search(r'role|takeaway|learning|responsib', chname, re.I) and 2 <= len(it['items']) <= 10 and not all(as_point(x) for x in it['items']):
            out.append({'t': 'pts', 'pts': [dict(e='', t='', d=x, plain=True) for x in it['items']]}); i += 1; continue
        out.append(it); i += 1
    return out


def cso_html(parts):
    cells = ''
    for lab, body in parts:
        inner = ''.join(f'<{b["t"]}>' + ''.join(f'<li>{x}</li>' for x in b['items']) + f'</{b["t"]}>' if b['t'] in ('ul', 'ol') else f'<p>{b["html"]}</p>' for b in body)
        k = lab.lower()
        cls = ' out' if k in ('outcome', 'result', 'results', 'impact') else ''
        cells += f'<div class="{k}{cls}"><dt>{lab}</dt><dd>{inner}</dd></div>'
    return f'<dl class="cs-cso">{cells}</dl>'


def textrun(run, metric=False, chname=''):
    run = prepare(run, chname)
    # Group runs of "Title – description" paragraphs (and lists of them) into scannable cards
    grouped, buf = [], []
    for it in run:
        if it['t'] in ('pts', 'cso', 'callout'):
            if buf:
                grouped.append(('pts', buf)); buf = []
            grouped.append(('it', it)); continue
        pt = as_point(it['html']) if it['t'] == 'p' else None
        if pt:
            buf.append(pt); continue
        if buf:
            grouped.append(('pts', buf)); buf = []
        if it['t'] == 'ul' and len(it['items']) >= 2:
            lp = [as_point(x) for x in it['items']]
            if all(lp):
                grouped.append(('pts', lp)); continue
        grouped.append(('it', it))
    if buf:
        grouped.append(('pts', buf))
    run = []
    for k, v in grouped:
        if k == 'pts' and len(v) >= 2:
            run.append({'t': 'pts', 'pts': v})
        elif k == 'pts':
            run.append({'t': 'p', 'html': f'<strong>{v[0]["e"]} {v[0]["t"]}</strong><br>{v[0]["d"]}'})
        else:
            run.append(v)
    out = []
    for it in run:
        if it['t'] == 'cso':
            out.append(cso_html(it['parts'])); continue
        if it['t'] == 'callout':
            out.append(f'<figure class="cs-callout"><p>{it["html"]}</p><figcaption>{it["cap"]}</figcaption></figure>'); continue
        if it['t'] == 'pts':
            out.append(points_html(it['pts'], metric or all(NUM.match(p['t'].strip()) or NUM.search(p['t'][:12]) for p in it['pts'])))
            continue
        t = it['t']
        if t in ('ul', 'ol'):
            out.append(f'<{t}>' + ''.join(f'<li>{x}</li>' for x in it['items']) + f'</{t}>')
        elif t in ('h3', 'h4'):
            if len(txt(it['html'])) > 90:
                out.append(f'<p class="cs-statement">{heading(it["html"])}</p>')
            else:
                out.append(f'<h3>{heading(it["html"])}</h3>')
        elif t == 'note' or (t == 'p' and is_spaced(it['html'])):
            out.append(f'<p class="cs-note">{unspace(it["html"])}</p>')
        elif t == 'blockquote':
            out.append(f'<blockquote>{it["html"]}</blockquote>')
        elif t == 'embed' and it.get('src'):
            src = it['src'] if it['src'].startswith('http') else 'https:' + it['src']
            out.append(f'<div class="cs-embed"><iframe src="{src}" loading="lazy" allowfullscreen title="Video"></iframe></div>')
        elif t == 'button':
            label = re.sub(r'\s*[→›»>]+\s*$', '', txt(it['html']))
            ext = (it.get('href') or '').startswith('http')
            out.append(f'<p><a class="btn" href="{it["href"]}"{" target=" + chr(34) + "_blank" + chr(34) + " rel=" + chr(34) + "noopener" + chr(34) if ext else ""}>{label} {EXT if ext else ARROW}</a></p>')
        elif t in ('p', 'h1', 'h2'):
            out.append(f'<p>{it["html"]}</p>')
    return ''.join(out)


def chapters(body):
    chs, cur = [], {'h': None, 'items': []}
    big = sum(1 for it in body if it['t'] in ('h1', 'h2') and len(txt(it['html'])) < 60)
    levels = ('h1', 'h2') if big >= 3 else ('h1', 'h2', 'h3', 'h4')
    for it in body:
        if cur['h'] and DIVIDERS.search(cur['h']):
            levels = ('h1', 'h2', 'h3', 'h4')
        if it['t'] in levels and len(txt(it['html'])) < (60 if it['t'] in ('h1', 'h2') else 50) and not txt(it['html']).startswith('('):
            if cur['h'] or cur['items']:
                chs.append(cur)
            cur = {'h': heading(it['html']), 'items': []}
        else:
            cur['items'].append(it)
    if cur['h'] or cur['items']:
        chs.append(cur)
    html = []
    seen_div = False
    for ch in chs:
        rows, run, kind = [], [], None
        cid0 = re.sub(r'[^a-z0-9]+', '-', (ch['h'] or '').lower()).strip('-')
        if cid0 in SOLO_CH:
            ch['items'] = [dict(it, solo=True) if it['t'] == 'img' else it for it in ch['items']]
        for it in ch['items'] + [None]:
            k = None if it is None else (('img' + (str(id(it)) if it.get('solo') else '')) if it['t'] == 'img' else 'txt')
            if k != kind and run:
                rows.append((kind, run))
                run = []
            if it is not None:
                run.append(it)
                kind = k
        inner = ''
        metric = bool(ch['h'] and METRIC_CH.search(ch['h']))
        for k, r in rows:
            if k.startswith('img'):
                inner += f'<div class="cs-wide">{figure(r)}</div>'
            else:
                inner += f'<div class="cs-text">{textrun(r, metric, ch["h"] or "")}</div>'
        cid = re.sub(r'[^a-z0-9]+', '-', (ch['h'] or '').lower()).strip('-')
        ch['id'] = cid
        if ch['h'] and DIVIDERS.search(ch['h']):
            short = len(rows) == 1 and rows[0][0] == 'txt' and len(rows[0][1]) <= 3
            band = f'<section class="cs-ch cs-divider" id="{cid}"><h2>The full process</h2><p class="cs-sub">Research, decisions and iterations, step by step.</p>{inner if short else ""}</section>'
            html.append(band if (short or not inner) else band + f'<section class="cs-ch no-h">{inner}</section>')
            seen_div = True
            continue
        h = f'<h2>{ch["h"]}</h2>' if ch['h'] else ''
        html.append(f'<section class="cs-ch{"" if ch["h"] else " no-h"}"{f" id={chr(34)}{cid}{chr(34)}" if cid else ""}>{h}{inner}</section>')
    CHAPTERS.clear()
    for c in chs:
        if not c['h']:
            continue
        if DIVIDERS.search(c['h']):
            CHAPTERS.append(('The full process', c['id']))
            break
        CHAPTERS.append((c['h'], c['id']))
    return ''.join(html)


CHAPTERS = []
SOLO_CH = set()  # chapter ids whose images go full width, one per row


def meta_html(meta):
    if not meta:
        return ''
    cells = ''
    for k, v in meta:
        parts = [p.strip() for p in re.split(r'<br\s*/?>', v) if txt(p)]
        if len(parts) == 1 and ',' in parts[0] and '<a' not in parts[0]:
            parts = [x.strip() for x in parts[0].split(',') if x.strip()]
        val = ''.join(f'<span>{p}</span>' for p in parts)
        cells += f'<div><dt>{k}</dt><dd>{val}</dd></div>'
    return f'<dl class="cs-meta">{cells}</dl>'


def overview(p):
    sm = SUMMARY.get(p['slug'])
    if not sm:
        return ''
    cols = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in zip(('The challenge', 'My role', 'The outcome'), sm))
    return f'<section class="cs-overview" aria-label="Overview"><dl>{cols}</dl></section>'


OVERRIDE = {
    'b2c-ev-charging': dict(solo_ch={'flows-analysis-happy-path-edge-cases', 'new-flows-screens-created', 'solution-execution', 'integrations-extension-marketplace'}),
    'b2b-saas-ev-charging': dict(solo_ch={'flows-analysis-happy-path-edge-cases', 'new-flows-screens-created', 'solution-execution', 'integrations-extension-marketplace'}),
    'ai-fleet-manager': dict(title='AI Fleet Manager: predicting breakdowns before they happen',
                             intro='An AI copilot for large fleets of trucks and vans, electric and combustion. It predicts which vehicles are about to fail, what it will cost and what to fix first. A <strong>six-month discovery</strong> at Papaya Dash, from research to the first MVP.',
                             body=lambda b: fleet_body(b)),
    'interior-design': dict(intro='Interior design and 3D visualisation projects from my degree at <strong>Elisava</strong>, School of Design and Engineering in Barcelona.',
                            images_only=True),
    'ui-design': dict(intro='Concept UI work and a <strong>video prototype</strong> exploring interaction and motion.',
                      inject_after=('Video prototype', {'t': 'embed', 'src': 'https://player.vimeo.com/video/325613151', 'sec': 0})),
    'personal-branding': dict(intro='A personal brand identity: logo, business cards and stationery.'),
    'illustrations': dict(title='European-inspired illustrations',
                          intro='I create <strong>illustrations and watercolour prints</strong> inspired by the places, colours and little details of <strong>European life</strong>, and sell them in my <strong>Etsy shop</strong>. From Casa Batlló and Park Güell in Barcelona to the Alhambra, Valencia, Menorca and Ibiza.',
                          cta=('Visit the Etsy shop', 'https://www.etsy.com/shop/amespunn'),
                          images_only=True,
                          lead_img={'t': 'img', 'src': 'assets/sq/a819001b-0dba-4886-a263-fb5b0d07d95a.jpeg', 'alt': 'My illustrations framed and displayed at a market stall', 'w': 0, 'h': 0, 'sec': 99}),
}


def fleet_body(body):
    """AI fleet manager: the Squarespace page was mostly images, so the story is rewritten here around the same pictures."""
    imgs = {it['src'].split('/')[-1].split('.')[0][:8]: it for it in body if it['t'] == 'img'}
    def I(k, alt, solo=True):
        return dict(imgs[k], alt=alt, solo=solo)
    def H(t):
        return {'t': 'h1', 'html': t, 'sec': 0}
    def P(h):
        return {'t': 'p', 'html': h, 'sec': 0}
    return [
        H('The problem'),
        P('Large fleets run on <strong>reactive maintenance</strong>: a van breaks down, then it gets fixed. By then the damage is done. The vehicle is off the road, deliveries slip and the repair costs far more than catching it early.'),
        P('Fleet managers already have the data, spread across telematics, spreadsheets and workshop logs, but no time to read it. <strong>They can’t see which vehicles are about to fail, what it will cost, or what to fix first.</strong>'),
        H('Business goals'),
        P('<strong>Increase uptime</strong> – keep more vehicles on the road by predicting failures before they happen.'),
        P('<strong>Reduce total cost of ownership</strong> – replace emergency repairs with planned, cheaper ones.'),
        P('<strong>Plug into existing tools</strong> – a smart assistant on top of the telematics fleets already use, not another system to learn.'),
        P('<strong>Grow into a bigger market</strong> – start with large logistics fleets in Europe, then expand.'),
        H('Who it’s for'),
        P('Fleet managers, heads of fleet and operations, and CEOs of <strong>logistics and transport companies in Europe</strong> with large owned or leased fleets of trucks and vans, both electric and combustion.'),
        I('efc6771f', 'Persona: Carlos Martín, fleet manager at a logistics operator with 500 delivery vans, with his goals, pain points, behaviours, tool expectations and the metrics he tracks'),
        {'t': 'callout', 'html': '“Don’t just show me data. Tell me what’s about to break, what it’ll cost me, and what I should fix first.”', 'cap': 'Carlos, fleet manager persona, built from customer interviews', 'sec': 0},
        H('The vision'),
        P('<strong>Move fleets from reactive to proactive.</strong> An AI copilot that reads real-time vehicle data, predicts which parts will fail and when, explains why, and turns each prediction into the next action: a ticket, a workshop appointment or a report for management.'),
        H('Success metrics'),
        P('The metrics we designed the product to move, taken from what fleet managers already track:'),
        P('<strong>Fleet health</strong> – share of vehicles in good condition.'),
        P('<strong>Early warning</strong> – vehicles predicted to fail in the next 30 days.'),
        P('<strong>Downtime avoided</strong> – hours saved through early servicing.'),
        P('<strong>Maintenance cost</strong> – cost per vehicle and per kilometre.'),
        P('<strong>Workshop load</strong> – task backlog per service centre.'),
        H('Full process'),
        H('Mapping the market'),
        P('Before designing, I mapped the fleet-management ecosystem: telematics providers, asset and maintenance management, compliance, routing, fuel and EV charging. <strong>Predictive maintenance</strong> was the clearest gap, and the place where AI could add the most value on top of data fleets already collect.'),
        I('8e96ab95', 'Fleet management ecosystem map: telematics providers, asset management, predictive maintenance, compliance, logistics, financial management, sustainability, EV charging and service provider management'),
        H('From interviews to wireframes'),
        P('Customer insights became low-fidelity flows: a prioritised list of issues across the fleet, a vehicle page that summarises its condition in plain language with the cost of waiting, and an activity log so teams can see who snoozed, dismissed or resolved each alert.'),
        I('c0ed1e6e', solo=False, alt='Wireframe of the home screen: a list of vehicle issues by risk level with cost estimate, downtime, first seen and status'),
        I('15fdba2e', solo=False, alt='Wireframe of a vehicle’s issues: condition summary, risk timeline, issues list and the detail of one issue with recommendations, risk, safety hazard and cost'),
        I('4067e296', solo=False, alt='Wireframe of the activity log of a vehicle: resolved, dismissed and snoozed alerts with who did it and when'),
        H('Key design decisions'),
        P('<strong>Money and time first</strong> – every alert shows estimated cost and downtime next to the risk level, because that’s how managers decide what to fix first.'),
        P('<strong>Explainable AI</strong> – each prediction comes with a confidence level, a plain-language “why this matters” and a thumbs up or down, so trust grows and the model learns.'),
        P('<strong>Actions, not just alerts</strong> – create a ticket, assign a mechanic or book a workshop slot straight from the issue.'),
        P('<strong>Predicted next to real</strong> – uptime and cost show today’s value and the prediction for the month, so the cost of doing nothing is visible.'),
        P('<strong>Ask Papaya</strong> – a copilot panel that lists recommended actions, writes the follow-up email or explains a vehicle’s condition in more detail.'),
        H('First MVP designs'),
        P('The MVP covered the core loop: <strong>see the fleet’s health, open the riskiest vehicle, understand the problem, and schedule the fix</strong>. I prototyped flows quickly with AI tools such as Lovable and Base44 to test ideas with the team before polishing them in Figma.'),
        I('4955471d', 'Dashboard: fleet health today, uptime with prediction, total maintenance cost with prediction, and maintenance alerts with risk, cost, downtime and assignee'),
        I('2376468d', 'Vehicle details with the Ask Papaya copilot: condition summary, estimated cost and downtime, issues by risk and confidence, why it matters and was our prediction accurate'),
        I('8bc34550', 'Schedule maintenance: a day calendar of mechanics with their jobs and an appointment form with date, assignee, location, cost, downtime and the issue'),
        I('6a87537b', 'Maintenance alerts list with filters by risk level and a dark sidebar navigation'),
        I('6871275f', 'Papaya sign-in screen'),
        H('Landing page'),
        P('For marketing, I designed the landing page that explained the product and recruited fleets for a <strong>Design Partner Program</strong>, so early customers could shape the product with their own data.'),
        I('82611404', 'Papaya predictive maintenance landing page: move from reactive to proactive, why predictive, features powered by AI and real-time fleet data, and the design partner program'),
        H('Outcome'),
        P('A short, exploratory project: brainstorming the flows and validating the idea <strong>before writing any production code</strong>. Lovable and Base44 prototypes and the landing page were enough to show the value to real fleets.'),
        P('<strong>Real demand before a single line of code</strong> – the Design Partner Program brought in a long list of fleet operators who wanted to know more and were keen to sign up.'),
        P('<strong>Research to MVP in six months</strong> – market map, persona, wireframes, MVP designs and a landing page.'),
        P('<strong>Higher product maturity</strong> – research-backed decisions, user stories and priorities agreed with engineering, and a shared design foundation.'),
    ]


def og_for(u, slug):
    from PIL import Image, ImageOps
    out = f'assets/og/{slug}.jpg'
    path = f'{ROOT}/{out}'
    m = meta_of(u)
    if m and not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        im = Image.open(f'{ROOT}/{m["src"]}').convert('RGB')
        ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(path, 'JPEG', quality=82, optimize=True)
    return out


def clean_items(items, p):
    banner = {it['sec'] for it in items if BANNER_IMG in (it.get('src') or '') or (it['t'] != 'img' and BANNER.search(txt(it.get('html', ''))))}
    m = re.search(r'([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|\d{13}-[A-Z0-9]{20})', p['cover'])
    cover_id = m.group(1) if m else ''
    out = []
    for it in items:
        if it['sec'] in banner:
            continue
        if it['t'] == 'img' and cover_id and cover_id in (it.get('src') or ''):
            continue
        out.append(it)
    return out


def case_page(key, p, back, back_label, nxt, nxt_href, kind):
    HERO_LINKS.clear()
    items = clean_items(items_of(key), p)
    title, intro, meta, body = split_hero(items)
    ov0 = OVERRIDE.get(p['slug'], {})
    if ov0.get('inject_after'):
        hname, extra = ov0['inject_after']
        for n, it in enumerate(body):
            if it['t'] != 'img' and txt(it.get('html', '')).lower() == hname.lower():
                body.insert(n + 1, dict(extra, sec=it['sec']))
                break
    title = title or p['title']
    ov = OVERRIDE.get(p['slug'], {})
    title, intro = ov.get('title', title), ov.get('intro', intro)
    if ov.get('images_only'):
        body = [it for it in body if it['t'] == 'img']
    if ov.get('body'):
        body = ov['body'](body)
    SOLO_CH.clear()
    SOLO_CH.update(ov.get('solo_ch', ()))
    if ov.get('lead_img'):
        lead_id = ov['lead_img']['src'].split('/')[-1].split('.')[0]
        body = [ov['lead_img']] + [it for it in body if not (it['t'] == 'img' and lead_id in (it.get('src') or ''))]
    k = ''
    if p.get('kpis') and not p.get('notes'):
        k = '<div class="kpis cs-kpis">' + ''.join(f'<div class="kpi"><strong>{v}</strong>{l}</div>' for v, l in p['kpis']) + '</div>'
    lede = f'<p class="lede">{intro}</p>' if intro else ''
    if HERO_LINKS:
        lede += '<p class="cs-links">' + ''.join(f'<a class="btn" href="{h}" target="_blank" rel="noopener">{"Visit website" if re.search(r"web", t, re.I) else t} {EXT}</a>' for t, h in HERO_LINKS) + '</p>'
    if ov.get('cta'):
        lede += f'<p><a class="btn primary" href="{ov["cta"][1]}" target="_blank" rel="noopener">{ov["cta"][0]} {EXT}</a></p>'
    cm = meta_of(p['cover']) or {}
    small = cm.get('w') and cm['w'] < 2000
    cover_img = pic(p["cover"], p.get("alt", ""), "(max-width: 1300px) 100vw, 1200px", eager=True)
    if small:
        cover_img = f'<img src="@@/{cm["src"]}" width="{cm["w"]}" height="{cm["h"]}" alt="{p.get("alt", "")}" fetchpriority="high">'
    cover = f'<figure class="cs-cover{" small" if small else ""}" style="view-transition-name:cover-{p["slug"]}{f";--cw:{round(cm[chr(119)] / 1.5)}px" if small else ""}">{cover_img}</figure>'
    nxt_html = (f'<a class="cs-next" href="{nxt_href}">'
                f'<span class="media">{pic(nxt["cover"], "", "(max-width: 900px) 100vw, 560px")}</span>'
                f'<span class="t"><small>Next {kind}</small><b>{nxt["title"]}</b><span class="more">Open {ARROW}</span></span></a>')
    desc = txt(intro)[:155] if intro else p['title']
    body_html = chapters(body)
    index_html = ''
    if len(CHAPTERS) >= 4:
        index_html = '<nav class="cs-index" aria-label="In this case study"><p>In this case study</p><ol>' + ''.join(f'<li><a href="#{i}">{h}</a></li>' for h, i in CHAPTERS) + '</ol></nav>'
    page = head(f'{title} · Aïda Martínez Espún', desc, '../../', og_for(p['cover'], p['slug'])) + nav('../../', 'Work' if kind == 'project' else 'Studio')
    page += f'''
<main class="wrap cs" id="main">
  <section class="cs-hero">
    <a class="back" href="{back}">{BACK} {back_label}</a>
    {tags(p["tags"])}
    <h1>{title}</h1>
    {lede}
    {meta_html(meta)}
    {k}
  </section>
  {cover}
  {overview(p)}
  {index_html}
  <article class="cs-body">{body_html}</article>
  <nav class="cs-foot" aria-label="More work">
    {nxt_html}
    <a class="btn" href="{back}">{back_label} {ARROW}</a>
  </nav>
'''
    return page + contact('../../') + foot()



# ---------- Ronda: a product I design and build (hand-written, not from the Squarespace export) ----------
RONDA_V = 12
RONDA = dict(slug='ronda', title='Ronda', alt='Ronda on an iPhone standing on a kitchen counter, showing the recipe library with cookbooks')


def rimg(name, alt, w, h, eager=False):
    # ?v= changes whenever the pictures are redone, so browsers don't keep the old ones.
    srcset = ', '.join(f'@@/assets/ronda/{name}-{x}.webp?v={RONDA_V} {x}w' for x in (800, 1600, 2400) if x <= w)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="@@/assets/ronda/{name}-1600.webp?v={RONDA_V}" srcset="{srcset}" sizes="(max-width: 1300px) 100vw, 1200px" '
            f'width="{w}" height="{h}" alt="{alt}" {load}>')


RONDA_CH = [
    ('opportunity', 'The opportunity', """
<p class="cs-statement">People save hundreds of recipes. They cook almost none of them.</p>
<p>Saving takes one tap; cooking from those saves doesn’t. And most weeknight meals are repeats: people rotate around twenty trusted dishes. Recipe apps optimise for discovery. <strong>The underserved job is cooking again.</strong></p>
<blockquote><strong>Job to be done:</strong> when I’m deciding what to cook tonight, I want a dish I know works, with what I have, so I can start without thinking.</blockquote>"""),
    ('journey', 'User journey', """
<p>I mapped the path from a saved post to a dish on repeat. Drop-off happens at three points: <strong>capture</strong> (messy captions), <strong>decide</strong> (decision fatigue) and <strong>repeat</strong> (favourites forgotten). Ronda is designed around those moments.</p>"""),
    ('strategy', 'Product strategy', """
<p>A <strong>retention product, not a discovery one</strong>. <em>Ronda</em> means <em>a round</em> in Spanish, and the product is one loop:</p>
<ul class="cs-points">
<li><b>Save</b><span>Any link or a photo, cleaned into a usable recipe.</span></li>
<li><b>Plan</b><span>A light weekly plan and one merged shopping list.</span></li>
<li><b>Cook and log</b><span>Hands-free cooking mode; “I made it today”.</span></li>
<li><b>Resurface</b><span>Cook counts and rhythm bring favourites back.</span></li>
</ul>
<p>North-star metric: <strong>recipes cooked per active user per week</strong>. Saves alone are a vanity metric.</p>"""),
    ('decisions', 'Key decisions', """
<h3>Navigation by frequency of use</h3>
<p>Cooking a favourite is the most frequent task, so Favourites got a tab; the weekly shopping list moved inside Plan.</p>
<h3>Fridge: start from what you have</h3>
<p>Pick ingredients, see recipes with <strong>everything you have</strong>, then those <strong>missing one thing</strong>. A strict filter returned almost nothing; partial matches always give a next step.</p>
<h3>Activation depends on import quality</h3>
<p>The first imported recipe is the activation moment. Users add a recipe from a link, a photo, their voice or pasted text, and <strong>Ronda recognises the title, ingredients, quantities, servings and steps automatically</strong>: nothing to type out. A repair pipeline then fixes what social captions get wrong; it <strong>cleaned 110 of 295</strong> recipes in a real collection.</p>"""),
    ('growth', 'Growth and retention', """
<ul class="cs-points">
<li><b>No empty first run</b><span>New accounts start with example recipes, already rated and cooked.</span></li>
<li><b>Re-engagement</b><span>A weekly planning reminder at the time each user picks.</span></li>
<li><b>Built-in distribution</b><span>Shared recipe links open without an account and invite a save.</span></li>
<li><b>Low friction</b><span>A PWA: no app store, four languages, phone and desktop.</span></li>
</ul>
<p>Next: instrument activation, weekly retention and referral conversion.</p>"""),
    ('product', 'The product', """
<p>Seven flows on one board: <strong>save, plan, cook and repeat</strong> as a loop, plus the ways to decide, organise and set it up.</p>"""),
    ('desktop', 'Desktop', """
<p>Planning often happens on a laptop. On large screens the tab bar becomes a sidebar, ingredients sit beside the method, and every gesture has a mouse and keyboard twin.</p>"""),
    ('identity', 'Brand', """
<p>The first idea was literal: <em>Ronda</em> means <em>a round</em>, so a ring with an egg yolk inside. I pushed it through four rounds, from rosemary to a fresher <strong>Albahaca</strong> palette, then a glossy 3D version and a flat one. The colours worked; the ring didn’t. Small, it read as a loading spinner or a letter C, and it said <strong>tech, not home cooking</strong>.</p>
<p>So I started again from the feeling: going back to the origins, Sunday lunch at a family table. <strong>A green gingham tablecloth</strong> from icon to launch screen makes Ronda feel human and homemade, and while most apps on your phone are flat colour, the pattern makes it easy to spot. On top, a single lowercase <em>r</em> in Syne that stays legible at 16 px. The guidelines keep it consistent: one mark, the Albahaca palette, Bricolage Grotesque for titles, the system font for everything you read while cooking, and a warm, short voice in four languages.</p>"""),
    ('ai', 'Built solo with AI', """
<p class="cs-statement">One designer, no engineers. 100% of the code written by AI.</p>
<p>I owned strategy, UX, brand and every product decision; Claude did the engineering. I worked through <strong>skills</strong>, specialist instructions for each phase:</p>
<ul>
<li><strong>UX:</strong> UX design reviewer and UX copywriter</li>
<li><strong>Brand:</strong> logo design and graphic design</li>
<li><strong>Interface:</strong> frontend design, UI quality and mobile-native PWA guidance</li>
<li><strong>Engineering:</strong> Next.js and Vercel best practices, Supabase</li>
<li><strong>QA:</strong> in-app browser testing at phone and desktop sizes, 89 automated tests</li>
</ul>
<p>Every feature followed the same loop: <strong>brief, options, critique, build, test on device, ship</strong>, live within minutes. My time went into judgement: prioritising, reviewing and saying no.</p>"""),
    ('next', 'What’s next', """
<p><strong>Shared cookbooks</strong>: send a whole cookbook as a link, turning the sharing loop into an acquisition channel, then validate the north-star metric before monetisation.</p>"""),
]


def ronda_page(nxt, nxt_override=None):
    def fig(name, alt):
        return f'<div class="cs-wide"><figure class="cs-fig">{rimg(name, alt, 2400, 1500)}</figure></div>'
    figs = {
        'journey': f'<div class="cs-wide"><figure class="cs-fig">{rimg("journey", "User journey map with seven stages, from discovering a recipe to cooking it again, showing pains before Ronda and the Ronda moment at each stage", 2400, 1300)}</figure></div>',
        'strategy': fig('screens-core', 'Ronda on iPhone: the recipe library, a brownie recipe with cook count and rating, and the step-by-step cooking mode'),
        'decisions': fig('screens-fridge', 'The Fridge tab: chosen ingredients, most-used ingredients with counts, and recipes that use everything selected') + f'<div class="cs-wide"><figure class="cs-fig">{rimg("import", "Adding a recipe: four ways in (link, photo, dictation, pasted text), then a messy Instagram caption that Ronda reads automatically into a clean recipe with the right title, servings and one ingredient per line", 2400, 1800)}</figure></div>',
        'product': f'<div class="cs-wide"><figure class="cs-fig">{rimg("flows", "Sticky-note board of everything you can do in Ronda: save a recipe, decide what to cook, plan and shop, cook, repeat, organise and settings, each with its steps", 2400, 1579)}</figure></div>' + fig('mockup-cook', 'Ronda on two iPhones: a brownie recipe with its rating and cook count, and the step-by-step cooking mode') + fig('mockup-settings', 'Ronda on two iPhones: the Favourites tab with cook counts and ratings, and the Settings screen'),
        'desktop': fig('screens-desktop', 'Ronda on desktop: sidebar navigation, recipe photo beside the title, ingredients beside the method'),
        'identity': f'<div class="cs-wide"><figure class="cs-fig">{rimg("brand-explore", "Logo exploration in five steps: a ring with an egg yolk in rosemary green, the fresher Albahaca palette, a glossy 3D version and a flat ring, all discarded, then the chosen lowercase r on a green gingham tablecloth", 2400, 1120)}</figure></div>'
                    + f'<div class="cs-wide"><figure class="cs-fig">{rimg("brand-guide", "Ronda brand guidelines: the r mark and ronda wordmark on white and green, the icon at five sizes down to 16 px, the Albahaca colour palette with hex codes, Syne, Bricolage Grotesque and the system font, the gingham icon standing out among flat-colour app icons on a home screen, and the voice with example lines in Spanish and English", 2400, 1808)}</figure></div>'
                    + fig('identity', 'Ronda app icon, launch screen and sign-in screen, all on the green gingham tablecloth'),
    }
    body = ''.join(
        f'<section class="cs-ch" id="{cid}"><h2>{h}</h2><div class="cs-text">{t}</div>{figs.get(cid, "")}</section>'
        for cid, h, t in RONDA_CH)
    index_html = '<nav class="cs-index" aria-label="In this case study"><p>In this case study</p><ol>' + ''.join(
        f'<li><a href="#{cid}">{h}</a></li>' for cid, h, _ in RONDA_CH) + '</ol></nav>'
    meta = [('Role', 'Founder and product designer<br>Strategy, UX, brand'), ('Built with', 'AI only: Claude and<br>specialist skills'),
            ('Platform', 'PWA: iPhone, Android<br>and desktop'), ('Stage', 'Closed beta<br>4 languages')]
    kpis = [('1', 'designer, 0 engineers'), ('100%', 'of the code written by AI'), ('110 / 295', 'imported recipes auto-repaired')]
    kpi_html = ''.join(f'<div class="kpi"><strong>{v}</strong>{l}</div>' for v, l in kpis)
    nxt_html = nxt_override or (f'<a class="cs-next" href="@@/studio/{nxt["slug"]}/">'
                f'<span class="media">{pic(nxt["cover"], "", "(max-width: 900px) 100vw, 560px")}</span>'
                f'<span class="t"><small>Next studio project</small><b>{nxt["title"]}</b><span class="more">Open {ARROW}</span></span></a>')
    page = head('Ronda, turning saved recipes into meals cooked again · Aïda Martínez Espún',
                'Ronda: a recipe product I took from insight to launch, with strategy, UX and brand, shipped with AI as my engineering team.',
                '../../', 'assets/ronda/cover-1600.webp') + nav('../../', 'Studio')
    page += f"""
<main class="wrap cs" id="main">
  <section class="cs-hero">
    <a class="back" href="@@/studio/">{BACK} All studio work</a>
    {tags(['Built solo with AI', 'PWA · iOS · Android · Web', '2026'])}
    <h1>Ronda: turning saved recipes into meals cooked again</h1>
    <p class="lede">A recipe product I took from insight to launch <strong>on my own, built entirely with AI</strong>. It closes the gap between saving a recipe on social media and cooking it, again and again.</p>
    {meta_html(meta)}
    <div class="kpis cs-kpis">{kpi_html}</div>
  </section>
  <figure class="cs-cover" style="view-transition-name:cover-ronda;aspect-ratio:3/2">{rimg('cover', RONDA['alt'], 2400, 1600, eager=True)}</figure>
  {index_html}
  <article class="cs-body">{body}</article>
  <nav class="cs-foot" aria-label="More work">
    {nxt_html}
    <a class="btn" href="@@/studio/">All studio work {ARROW}</a>
  </nav>
"""
    return page + contact('../../') + foot()


# ---------- Allez: a workout app I design and build (hand-written) ----------
ALLEZ_V = 5
ALLEZ = dict(slug='allez', title='Allez', alt='Allez on two iPhones on a black and volt background: the Today screen in dark mode and a set being logged in the session player')


def aimg(name, alt, w, h, eager=False):
    srcset = ', '.join(f'@@/assets/allez/{name}-{x}.webp?v={ALLEZ_V} {x}w' for x in (800, 1600, 2400) if x <= w)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="@@/assets/allez/{name}-1600.webp?v={ALLEZ_V}" srcset="{srcset}" sizes="(max-width: 1300px) 100vw, 1200px" '
            f'width="{w}" height="{h}" alt="{alt}" {load}>')


ALLEZ_CH = [
    ('opportunity', 'The opportunity', """
<p class="cs-statement">People don’t quit training on day one. They quit between sessions.</p>
<p>Coaching apps are built for the coach: clients, plans, invoices. The person training gets an agenda, a video and a form. At home, with dumbbells, a phone propped on the floor and 30 minutes, <strong>every extra tap is a reason to stop</strong>.</p>
<blockquote><strong>Job to be done:</strong> when I have 30 minutes and my own gear, I want to know exactly what to do and how much to lift, so I can train without thinking and see it add up.</blockquote>"""),
    ('journey', 'User journey', """
<p>I mapped a full block, from receiving the coach’s plan to starting the next one. Motivation drops at three points: <strong>setting up</strong> (a plan typed out of a chat), <strong>logging</strong> (kg typed set after set, a phone timer that stops the music) and <strong>the gap</strong> between check-ins, when progress is invisible.</p>"""),
    ('strategy', 'Product strategy', """
<p>A <strong>consistency product, not an exercise library</strong>. <em>Allez</em> is what you shout at someone mid-effort, and the product is one loop:</p>
<ul class="cs-points">
<li><b>Plan</b><span>The coach’s plan, a Claude plan or your own, on real weekdays.</span></li>
<li><b>Train</b><span>One screen per set, last weight pre-filled, rest timed for you.</span></li>
<li><b>Track</b><span>Steps, runs and sports beside the sessions, in one calendar.</span></li>
<li><b>Check in</b><span>Weight and photos every two weeks, then the next block.</span></li>
</ul>
<p>North-star metric: <strong>planned sessions completed per week</strong>. It’s the one number on the Today screen.</p>"""),
    ('decisions', 'Key decisions', """
<h3>Today first, everything else one tap away</h3>
<p>Each tab answers one question. <strong>Today</strong>: what do I do now and how is my week going. <strong>Progress</strong>: how am I doing over time. <strong>Profile</strong>: my archive. Logging a run, steps, weight or photos is a floating + on Today, never a scroll away.</p>
<h3>Logging that fits a set, not a form</h3>
<p>The last weight is already there; steppers move in <strong>single kilos</strong>, because home dumbbells do. One-sided moves run side 1, a 5 s switch, then side 2. The rest timer chimes without pausing your music, and warm-ups flow straight on.</p>
<h3>The coach stays; the app adapts</h3>
<p>A coach’s plan is pasted in and becomes days, sections, sets and rests. The next block can be <strong>queued to start on its own</strong>, previewed day by day. For when coaching ends, a rule-based engine proposes the next block from the loads actually lifted. No AI needed at runtime.</p>
<h3>Less copy, more signal</h3>
<p>Testing it mid-workout showed that every helper sentence was read once and then ignored. I removed them: <strong>numbers, labels and one action per screen</strong>.</p>"""),
    ('product', 'The product', """
<p>Six flows on one board: <strong>plan, train, track and check in</strong> as a loop, with progress and the library around it.</p>"""),
    ('dark', 'Dark mode', """
<p>Home gyms and early mornings are dim. Dark mode isn’t an inverted theme: <strong>every tint has its own dark value</strong>, so done, skipped and cardio days stay readable on black.</p>"""),
    ('identity', 'Brand', """
<p>The brief was simple: <strong>feel like the gym, not a wellness app</strong>. Two people who work in tech would use it, so it had to feel sharp and fast. An expanded italic wordmark leans forward like a sprint start; the mark is an <em>A</em> shaped like a peak with a step up beside it, progress in one shape.</p>
<p>One action colour, <strong>Volt</strong>, means “do this” or “done”. Coral is for effort and skipped days, Sky for cardio. The voice is a coach at your shoulder, in English, Spanish and French: <em>One more set. Una serie más. Une série de plus.</em></p>"""),
    ('ai', 'Built solo with AI', """
<p class="cs-statement">One designer, no engineers. 100% of the code written by AI, shipped between sets.</p>
<p>I owned the strategy, UX, brand and every product decision; Claude did the engineering. I worked through <strong>skills</strong>, specialist instructions for each phase:</p>
<ul>
<li><strong>UX:</strong> UX designer, design reviewer and copywriter</li>
<li><strong>Interface:</strong> interface polish, data visualisation and mobile-native PWA guidance</li>
<li><strong>Engineering:</strong> Next.js and Vercel best practices, Supabase</li>
<li><strong>QA:</strong> browser testing at phone size, light and dark, before every release</li>
</ul>
<p>The loop was tight: <strong>train, notice friction, describe it, ship</strong>. Feedback from a real workout was live minutes later: 120 releases in the first 10 days.</p>"""),
    ('next', 'What’s next', """
<p><strong>A native iOS app</strong> so steps and runs come in from Apple Health on their own (a web app can’t read Health), real supersets, and plans friends can build for themselves before opening it to more people.</p>"""),
]


def allez_page(nxt_html):
    def fig(name, alt, h=1500):
        return f'<div class="cs-wide"><figure class="cs-fig">{aimg(name, alt, 2400, h)}</figure></div>'
    figs = {
        'journey': fig('journey', 'User journey map with seven stages, from getting the coach’s plan to the next training block, showing pains before Allez and the Allez moment at each stage', 1300),
        'strategy': fig('screens-core', 'Allez on iPhone: the Today screen with the next session, a hip thrust set being logged with the last weight pre-filled, and the rest timer counting down over the session'),
        'decisions': fig('screens-plan', 'Allez on iPhone: this week’s sessions on real weekdays, a day preview with warm-up and main block, and the routine builder with weekday chips and sections')
                     + fig('mockup-plan', 'Allez on two iPhones: the calendar of plans with done and skipped days, and the stretch picker filtered by section'),
        'product': fig('flows', 'Sticky-note board of everything you can do in Allez: plan, train, track, progress, check in and the exercise library, each with its steps', 1580)
                   + fig('mockup-session', 'Allez on two iPhones: logging a set of hip thrusts and the rest timer between sets')
                   + fig('screens-progress', 'Allez on iPhone: weekly activity chart, strength going up per exercise, and before-and-after check-in photos side by side')
                   + fig('notifications', 'An iPhone lock screen with three Allez notifications: did you train yesterday, today’s session, and the Sunday check-in; next to the Today screen they open'),
        'dark': fig('screens-dark', 'Allez in dark mode: the Today screen, the session player and the activity chart'),
        'identity': fig('brand-guide', 'Allez brand guidelines: the A mark and allez wordmark on black and on volt, the app icon down to 16 px, the palette (Volt, Ink, Chalk, Coral, Sky), Archivo Expanded type, and the voice in English and French', 1740)
                    + fig('identity', 'Allez app icon, launch screen with the italic wordmark, and the Today screen in dark mode'),
    }
    body = ''.join(
        f'<section class="cs-ch" id="{cid}"><h2>{h}</h2><div class="cs-text">{t}</div>{figs.get(cid, "")}</section>'
        for cid, h, t in ALLEZ_CH)
    index_html = '<nav class="cs-index" aria-label="In this case study"><p>In this case study</p><ol>' + ''.join(
        f'<li><a href="#{cid}">{h}</a></li>' for cid, h, _ in ALLEZ_CH) + '</ol></nav>'
    meta = [('Role', 'Founder and product designer<br>Strategy, UX, brand'), ('Built with', 'AI only: Claude and<br>specialist skills'),
            ('Platform', 'PWA, iPhone first<br>light and dark'), ('Stage', 'In daily use<br>English, Spanish, French')]
    kpis = [('1', 'designer, 0 engineers'), ('120', 'releases in 10 days'), ('885', 'exercises with photos and video')]
    kpi_html = ''.join(f'<div class="kpi"><strong>{v}</strong>{l}</div>' for v, l in kpis)
    page = head('Allez, a coach’s plan you can follow with one hand · Aïda Martínez Espún',
                'Allez: a workout app I took from insight to daily use, with strategy, UX and brand, shipped with AI as my engineering team.',
                '../../', 'assets/allez/cover-1600.webp') + nav('../../', 'Studio')
    page += f"""
<main class="wrap cs" id="main">
  <section class="cs-hero">
    <a class="back" href="@@/studio/">{BACK} All studio work</a>
    {tags(['Built solo with AI', 'PWA · iOS', '2026'])}
    <h1>Allez: a coach’s plan you can follow with one hand</h1>
    <p class="lede">A workout app I designed and built <strong>on my own, entirely with AI</strong>, to replace the coaching app I trained with. It turns a plan into sessions you can follow mid-set, and keeps you going between check-ins.</p>
    {meta_html(meta)}
    <div class="kpis cs-kpis">{kpi_html}</div>
  </section>
  <figure class="cs-cover" style="view-transition-name:cover-allez;aspect-ratio:3/2">{aimg('cover', ALLEZ['alt'], 2400, 1600, eager=True)}</figure>
  {index_html}
  <article class="cs-body">{body}</article>
  <nav class="cs-foot" aria-label="More work">
    {nxt_html}
    <a class="btn" href="@@/studio/">All studio work {ARROW}</a>
  </nav>
"""
    return page + contact('../../') + foot()


def app_next(slug, title, img_name, folder):
    return (f'<a class="cs-next" href="@@/studio/{slug}/">'
            f'<span class="media"><img src="@@/assets/{folder}/{img_name}-800.webp" srcset="@@/assets/{folder}/{img_name}-800.webp 800w, @@/assets/{folder}/{img_name}-1600.webp 1600w" sizes="(max-width: 900px) 100vw, 560px" width="1600" height="1000" alt="" loading="lazy" decoding="async"></span>'
            f'<span class="t"><small>Next studio project</small><b>{title}</b><span class="more">Open {ARROW}</span></span></a>')


def studio_items():
    return [dict(slug=slug, title=n, tags=[k], cover=SQ + u, alt=n, role=k) for n, k, slug, u in STUDIO if slug not in HIDDEN_STUDIO]


def localize(html, base):
    def rep(m):
        n = int(m.group(2)) if m.group(2) else 1600
        return best(m.group(1), n)
    html = re.sub(re.escape(SQ) + r'([^"?\s)\']+)(?:\?format=(\d+)w)?', rep, html)
    def link(m):
        p = m.group(1).strip('/')
        if p in ('contact', 'contact-me'): return 'href="#contact"'
        if p.startswith('designstudio'): p = 'studio' + p[len('designstudio'):]
        return f'href="@@/{p}/"' if p else 'href="@@/"'
    html = re.sub(r'href="(?:https?://(?:www\.)?amespun\.com)?(/[^"#]*)"', link, html)
    html = html.replace('etsy.com/shop/amespunprints', 'etsy.com/shop/amespunn')
    def ext(m):
        tag = m.group(0)
        return tag if 'target=' in tag else tag[:-1] + ' target="_blank" rel="noopener">'
    html = re.sub(r'<a\s[^>]*href="https?://(?!amespun\.github\.io|(?:www\.)?amespun\.com)[^"]*"[^>]*>', ext, html)
    return html.replace('@@/', base)


def write(rel, html, base):
    html = html.replace('@@URL@@', SITE_URL + rel.replace('index.html', ''))
    path = f'{ROOT}/{rel}'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(localize(html, base))


write('index.html', home(), '')


write('work/index.html', work(), '../')
write('about/index.html', about(), '../')
write('studio/index.html', studio(), '../')
for i, p in enumerate(PROJECTS):
    nx = PROJECTS[(i + 1) % len(PROJECTS)]
    write(f'work/{p["slug"]}/index.html', case_page('work__' + p['slug'], p, '@@/work/', 'All work', nx, f'@@/work/{nx["slug"]}/', 'project'), '../../')
SI = studio_items()
for i, p in enumerate(SI):
    nx = SI[(i + 1) % len(SI)]
    write(f'studio/{p["slug"]}/index.html', case_page('designstudio__' + p['slug'], p, '@@/studio/', 'All studio work', nx, f'@@/studio/{nx["slug"]}/', 'studio project'), '../../')
write('studio/ronda/index.html', ronda_page(SI[0], app_next('allez', 'Allez', 'card', 'allez')), '../../')
_n = SI[0]
write('studio/allez/index.html', allez_page(f'<a class="cs-next" href="@@/studio/{_n["slug"]}/"><span class="media">{pic(_n["cover"], "", "(max-width: 900px) 100vw, 560px")}</span><span class="t"><small>Next studio project</small><b>{_n["title"]}</b><span class="more">Open {ARROW}</span></span></a>'), '../../')
og_for(FEATURED[0]['cover'], 'home')


def redirect(rel, target):
    path = f'{ROOT}/{rel}'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE_URL}{target}"><meta http-equiv="refresh" content="0; url={SITE_URL}{target}"><script>location.replace("{SITE_URL}{target}" + location.hash)</script></head><body><a href="{SITE_URL}{target}">This page moved</a></body></html>')


# Old Squarespace addresses keep working
redirect('designstudio/index.html', 'studio/')
for slug in HIDDEN_STUDIO:
    redirect(f'designstudio/{slug}/index.html', 'studio/')
    redirect(f'studio/{slug}/index.html', 'studio/')
for p in SI:
    redirect(f'designstudio/{p["slug"]}/index.html', f'studio/{p["slug"]}/')
redirect('contact/index.html', '#contact')
ALL = ['', 'work/', 'about/', 'studio/'] + [f'work/{p["slug"]}/' for p in PROJECTS] + [f'studio/{p["slug"]}/' for p in SI] + ['studio/ronda/', 'studio/allez/']
open(f'{ROOT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE_URL}{u}</loc></url>\n' for u in ALL) + '</urlset>\n')
open(f'{ROOT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /_export/\nSitemap: {SITE_URL}sitemap.xml\n')
# 404: GitHub Pages serves it at any depth, so every link is absolute
NF_ART = """<svg viewBox="0 0 520 380" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect x="1" y="1" width="518" height="378" rx="22" fill="#f4f2ee"/>
  <g fill="#d9d5cd"><circle cx="40" cy="40" r="2"/><circle cx="80" cy="40" r="2"/><circle cx="120" cy="40" r="2"/><circle cx="160" cy="40" r="2"/><circle cx="200" cy="40" r="2"/><circle cx="240" cy="40" r="2"/><circle cx="280" cy="40" r="2"/><circle cx="320" cy="40" r="2"/><circle cx="360" cy="40" r="2"/><circle cx="400" cy="40" r="2"/><circle cx="440" cy="40" r="2"/><circle cx="480" cy="40" r="2"/>
  <circle cx="40" cy="340" r="2"/><circle cx="80" cy="340" r="2"/><circle cx="120" cy="340" r="2"/><circle cx="160" cy="340" r="2"/><circle cx="200" cy="340" r="2"/><circle cx="240" cy="340" r="2"/><circle cx="280" cy="340" r="2"/><circle cx="320" cy="340" r="2"/><circle cx="360" cy="340" r="2"/><circle cx="400" cy="340" r="2"/><circle cx="440" cy="340" r="2"/><circle cx="480" cy="340" r="2"/></g>
  <text x="120" y="88" font-family="Hanken Grotesk, sans-serif" font-size="13" fill="#62605c">Frame 404</text>
  <rect x="120" y="98" width="280" height="190" rx="6" fill="#fff" stroke="#8b7ad6" stroke-width="2" stroke-dasharray="8 7"/>
  <g fill="#fff" stroke="#8b7ad6" stroke-width="2"><rect x="114" y="92" width="12" height="12" rx="2"/><rect x="394" y="92" width="12" height="12" rx="2"/><rect x="114" y="282" width="12" height="12" rx="2"/><rect x="394" y="282" width="12" height="12" rx="2"/></g>
  <text x="260" y="212" text-anchor="middle" font-family="Bricolage Grotesque, sans-serif" font-size="74" font-weight="800" fill="#ece8f8" letter-spacing="-2">404</text>
  <text x="260" y="246" text-anchor="middle" font-family="Hanken Grotesk, sans-serif" font-size="14" fill="#62605c">Nothing on this frame yet</text>
  <g class="cur a">
    <path d="M0 0 L0 26 L7 19 L12 30 L17 28 L12 17 L22 17 Z" fill="#1a1a1a" stroke="#fff" stroke-width="2" stroke-linejoin="round"/>
    <rect x="18" y="26" width="48" height="24" rx="12" fill="#1a1a1a"/><text x="42" y="42" text-anchor="middle" font-family="Hanken Grotesk, sans-serif" font-size="12.5" font-weight="600" fill="#fff">Aïda</text>
  </g>
  <g class="cur b">
    <path d="M0 0 L0 26 L7 19 L12 30 L17 28 L12 17 L22 17 Z" fill="#cdbcf2" stroke="#3d2a8a" stroke-width="2" stroke-linejoin="round"/>
    <rect x="18" y="26" width="88" height="24" rx="12" fill="#cdbcf2"/><text x="62" y="42" text-anchor="middle" font-family="Hanken Grotesk, sans-serif" font-size="12.5" font-weight="600" fill="#3d2a8a">✦ AI search</text>
  </g>
</svg>"""
nf = head('Page not found · Aïda Martínez Espún', 'This page doesn’t exist.', SITE_URL) + nav(SITE_URL, None) + f'''
<main class="wrap" id="main">
  <section class="nf">
    <div class="nf-art" aria-hidden="true">{NF_ART}</div>
    <div class="nf-copy">
      <h1>Oops, this page doesn’t exist.</h1>
      <p>The link may be old or mistyped. Let’s get you back to something good.</p>
      <p class="nf-actions"><a class="btn primary" href="{SITE_URL}work/">See my work {ARROW}</a><a class="btn" href="{SITE_URL}" style="background:var(--tile)">Go to the home page</a></p>
    </div>
  </section>
''' + contact(SITE_URL) + foot()
open(f'{ROOT}/404.html', 'w').write(localize(nf, SITE_URL).replace('@@URL@@', SITE_URL))
print('built')
