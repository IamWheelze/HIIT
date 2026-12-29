"""Builds every page of the HIIT site. Run: python3 tools/build.py (no installs needed)."""
import sys
from html import escape
from pathlib import Path

sys.dont_write_bytecode = True
import legal
from stories import STORIES

ROOT = Path(__file__).resolve().parent.parent
FB = 'https://www.facebook.com/people/HIIT-Health-Improvement-Initiative/100062874060212/'
NAV = [('focus', 'Our focus'), ('work', 'What we do'), ('stories', 'Stories'), ('photos', 'Photos'), ('about', 'About')]
LEGAL = legal.pages(FB)


def photos(s):
    return sorted((ROOT / 'assets/photos' / s['slug']).glob('*.jpg'))


def img(s, n, alt=None, up='', lazy=True):
    alt = f"{s['photos']}, photo {n}" if alt is None else alt
    return (f'<img src="{up}assets/photos/{s["slug"]}/{n:02d}.jpg" alt="{escape(alt)}" width="206" height="206"'
            + (' loading="lazy">' if lazy else '>'))


def page(path, title, desc, body, current=''):
    up = '../' * path.count('/')
    here = lambda k: ' aria-current="page"' if k == current else ''
    nav = ''.join(f'<a href="{up}{k}.html"{here(k)}>{t}</a>' for k, t in NAV)
    law = ''.join(f'<a href="{up}{f}">{t}</a>' for f, t, *_ in LEGAL)
    full = title if path == 'index.html' else f'{title} | HIIT'
    (ROOT / path).write_text(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(desc)}">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#c81e1e">
<link rel="icon" href="{up}assets/brand/favicon.png">
<link rel="stylesheet" href="{up}css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <a class="brand" href="{up}index.html"><img src="{up}assets/brand/hiit-symbol.png" alt="" width="30" height="56"><span>Health Improvement Initiative</span></a>
  <button id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
  <nav id="nav" aria-label="Main">{nav}<a class="btn" href="{up}contact.html"{here('contact')}>Get involved</a></nav>
</header>
<main id="main">
{body.replace('%UP%', up)}
</main>
<footer>
  <img src="{up}assets/brand/hiit-logo.png" alt="Health Improvement Initiative (HIIT): Promoting health through practical steps" loading="lazy">
  <nav aria-label="Footer">{nav}<a href="{up}contact.html">Get involved</a><a href="{FB}">Facebook</a>{law}</nav>
  <p>The information on this site is for general awareness and does not replace advice from your doctor. Photos of events are HIIT’s own. Other images are from Unsplash.</p>
</footer>
<script src="{up}js/main.js"></script>
</body>
</html>
''')


def head(title, text):
    return f'<section class="head"><h1>{title}</h1><p>{text}</p></section>'


def cta(title='Work with us', text='Volunteer at an outreach, invite us to speak, or donate equipment and supplies.'):
    return f'<section class="band red"><h2>{title}</h2><p class="lead">{text}</p><p class="acts"><a class="btn light" href="%UP%contact.html">Get involved</a></p></section>'


by = {s['slug']: s for s in STORIES}


def card(slug, up=''):
    s = by[slug]
    pic = img(s, 1, '', up) if photos(s) else ''
    return f'<a class="card" href="{up}stories/{slug}.html">{pic}<span><time datetime="{s["iso"]}">{s["date"]}</time><strong>{s["title"]}</strong></span></a>'


def cards(*slugs, up=''):
    return '<div class="cards">' + ''.join(card(x, up) for x in slugs) + '</div>'


# Home
WALL = [('2018-lagos-outreach', 2), ('2019-mental-health-conference', 2), ('2021-livelihoods', 1), ('2019-global-health-catalyst', 1),
        ('2019-sap-apphaus', 2), ('2018-lagos-outreach', 1), ('2018-anaemia-conference', 3), ('2019-global-health-catalyst', 3),
        ('2021-livelihoods', 2), ('2018-lagos-outreach', 3), ('2019-mental-health-conference', 3), ('2019-sap-apphaus', 1),
        ('2018-anaemia-conference', 4), ('2018-harvard', 4), ('2018-lagos-outreach', 4), ('2019-mental-health-conference', 4)]
wall = ''.join(img(by[s], n, '', lazy=False) for s, n in WALL)
page('index.html', 'Health Improvement Initiative (HIIT)',
     'HIIT is a non-governmental organisation in Germany raising awareness of iron deficiency anaemia, high blood pressure and mental health in Africa and Europe.',
     f'''<section class="hero">
  <div class="say">
    <h1>Promoting health through practical steps</h1>
    <p>We are a non-governmental organisation in Germany. Through medical outreaches, conferences and workshops, we help people in Africa and Europe recognise health problems early and act on them.</p>
    <p class="acts"><a class="btn light" href="stories.html">See our stories</a><a class="btn line" href="contact.html">Get involved</a></p>
  </div>
  <div class="wall" role="img" aria-label="Photos from HIIT outreaches, conferences and donations">{wall}</div>
</section>
<section class="band" id="focus">
  <h2>Three health problems people often miss</h2>
  <p class="lead">Each can go unnoticed for years. Knowing the signs, and getting checked, makes a real difference.</p>
  <div class="focus">
    <article><img src="assets/stock/balanced-plate.jpg" alt="A plate of vegetables, chickpeas and avocado" loading="lazy"><h3><a href="focus.html#anaemia">Iron deficiency anaemia</a></h3><p>Tiredness and dizziness are easy to dismiss. Women and children are most at risk.</p></article>
    <article><img src="assets/stock/blood-pressure-check.jpg" alt="A nurse checking a patient’s blood pressure" loading="lazy"><h3><a href="focus.html#blood-pressure">High blood pressure</a></h3><p>Most people feel nothing at all. A quick, painless check is the only way to know.</p></article>
    <article><img src="assets/stock/holding-hands.jpg" alt="Two people holding hands in support" loading="lazy"><h3><a href="focus.html#mental-health">Mental health</a></h3><p>Depression can happen to anyone, and there is effective treatment for it.</p></article>
  </div>
</section>
<section class="band green" id="work">
  <h2>Health work people can see and use</h2>
  <p class="lead">We check blood pressure, bring supplies to local clinics, host conferences and donate the tools people need to earn a living.</p>
  <p class="acts"><a class="btn light" href="work.html">What we do</a></p>
</section>
<section class="band" id="story">
  <h2>Stories from our work</h2>
  {cards('2018-lagos-outreach', '2019-mental-health-conference', '2021-livelihoods', '2019-global-health-catalyst')}
  <p class="acts"><a class="btn" href="stories.html">All stories</a></p>
</section>
<section class="founder" id="founder">
  <div class="pics">{img(by['2021-from-pain-to-purpose'], 1, 'Marceline Bongkishiy holding the book From Pain to Purpose')}</div>
  <div><h2>It began with a personal fight</h2><p>Marceline Bongkishiy, HIIT’s founder, lived with undiagnosed iron deficiency anaemia. That experience drives our work.</p><p><a class="btn" href="about.html">About HIIT</a></p></div>
</section>
{cta()}''')

# Our focus
WHO = 'https://www.who.int/news-room/fact-sheets/detail/'
page('focus.html', 'Our focus', 'Signs, causes and next steps for iron deficiency anaemia, high blood pressure and depression.',
     head('Know the signs, then get checked', 'What to look out for with anaemia, high blood pressure and depression, and when to see a health professional.')
     + '<nav class="jump" aria-label="On this page"><a href="#anaemia">Iron deficiency anaemia</a><a href="#blood-pressure">High blood pressure</a><a href="#mental-health">Mental health</a></nav>'
     + ''.join(f'''<section class="band topic" id="{i}"><img src="assets/stock/{pic}.jpg" alt="{alt}" loading="lazy">
  <div><h2>{t}</h2><p class="big">{big}</p><p>{what}</p>
  <h3>Signs to know</h3><ul>{''.join(f'<li>{x}</li>' for x in signs)}</ul>
  <h3>What helps</h3><p>{helps}</p>
  <p class="source">Source: <a href="{WHO}{src}">World Health Organization, {sname}</a></p>
  <p>{rel}</p></div></section>''' for i, t, pic, alt, big, what, signs, helps, src, sname, rel in [
         ('anaemia', 'Iron deficiency anaemia', 'balanced-plate', 'A plate of vegetables, chickpeas and avocado',
          'About 30% of women aged 15–49 and 40% of children aged 6–59 months worldwide have anaemia.',
          'Anaemia means the blood does not have enough haemoglobin to carry oxygen around the body. Too little iron is a common cause. Others include malaria, other infections, heavy periods and inherited conditions.',
          ['Tiredness', 'Dizziness or feeling light-headed', 'Cold hands and feet', 'Headache', 'Shortness of breath, especially with effort'],
          'Anaemia is preventable and treatable. The right treatment depends on the cause, so ask for a blood test before taking iron supplements.',
          'anaemia', 'Anaemia', 'Related stories: <a href="stories/2018-anaemia-conference.html">our anaemia prevention conference</a> and <a href="stories/2021-from-pain-to-purpose.html">From Pain to Purpose</a>.'),
         ('blood-pressure', 'High blood pressure', 'blood-pressure-check', 'A nurse checking a patient’s blood pressure',
          'About 44% of adults with high blood pressure do not know they have it.',
          'Blood pressure is too high when it measures 140/90 mmHg or more on two different days. Left untreated, it can lead to stroke, heart disease and kidney disease.',
          ['Usually no symptoms at all', 'Severe headache, chest pain, confusion or blurred vision with very high pressure (180/120 or more): get medical help immediately'],
          'Have your blood pressure measured. Eating less salt and more fruit and vegetables, being active and not smoking all help lower it. Some people also need medicine.',
          'hypertension', 'Hypertension', 'Related stories: <a href="stories/2018-lagos-outreach.html">our medical outreach in Lagos</a> and <a href="stories/2014-kiyan-mankon.html">blood pressure kits for Kiyan and Mankon</a>.'),
         ('mental-health', 'Mental health', 'holding-hands', 'Two people holding hands in support',
          'About 1 in 20 adults worldwide lives with depression.',
          'Depression is different from ordinary sadness. It lasts most of the day, nearly every day, for at least two weeks. It can happen to anyone.',
          ['Feeling sad, irritable or empty', 'Losing interest in things you used to enjoy', 'Poor concentration', 'Changes in sleep or appetite', 'Feeling very tired, guilty or without hope'],
          'There is effective treatment, including talking therapy and medicine. Speak to a doctor or someone you trust. In Germany, TelefonSeelsorge is free at any hour on <a href="tel:+498001110111">0800 111 0 111</a>. If you or someone else is in danger, call 112.',
          'depression', 'Depressive disorder', 'Related story: <a href="stories/2019-mental-health-conference.html">Lost in Transition, our mental health conference</a>.')])
     + cta('Bring a health talk to your community', 'We speak to churches, community groups, universities and companies.'), 'focus')

# What we do
SERVICES = [
    ('Medical outreaches', 'We take health checks and advice directly to communities with little access to care. In Lagos, our volunteers checked blood pressure and gave health talks to displaced families.', ['2018-lagos-outreach', '2014-kiyan-mankon']),
    ('Conferences and workshops', 'We bring health professionals and the public into the same room. Our conferences in Germany have covered anaemia prevention and mental health in the diaspora.', ['2018-anaemia-conference', '2019-mental-health-conference']),
    ('Medical supplies', 'We support local health facilities in Africa with basic equipment such as stethoscopes, blood pressure machines and iron supplements.', ['2014-kiyan-mankon']),
    ('Tools for a livelihood', 'Health is harder to protect without an income. We donate sewing machines and trade equipment so that people can work for themselves.', ['2021-livelihoods']),
    ('Public talks', 'We speak about prevention to audiences in health, technology and business.', ['2019-sap-apphaus', '2019-global-health-catalyst']),
    ('Online conversations', 'We host open discussions on current health questions, with invited guests.', ['2022-covid-conversation'])]
page('work.html', 'What we do', 'Medical outreaches, conferences, medical supplies, livelihood tools and public talks by HIIT.',
     head('What we do', 'Six ways we turn health awareness into practical help.')
     + '<section class="band services">' + ''.join(f'<article><div><h2>{t}</h2><p>{d}</p></div>{cards(*sl)}</article>' for t, d, sl in SERVICES) + '</section>' + cta(), 'work')

# Stories: index and one page each
page('stories.html', 'Stories', 'HIIT’s outreaches, conferences, talks and donations, from 2014 to 2022.',
     head('Our story so far', 'From two communities in Cameroon to conference halls in Germany, Lagos and Boston.')
     + '<section class="band"><ol class="timeline">' + ''.join(f'''<li><time datetime="{s['iso']}">{s['date']}</time><div>
  <h2><a href="stories/{s['slug']}.html">{s['title']}</a></h2><p>{s['text']}</p>'''
         + (f'<div class="photos">{"".join(img(s, n, "") for n in range(1, min(len(photos(s)), 4) + 1))}</div>' if photos(s) else '')
         + '</div></li>' for s in STORIES) + '</ol></section>' + cta(), 'stories')
for i, s in enumerate(STORIES):
    n = len(photos(s))
    facts = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in [('When', s['date']), ('Type', s['kind'])] + s['facts'])
    prev = STORIES[i - 1] if i else None
    nxt = STORIES[i + 1] if i + 1 < len(STORIES) else None
    page(f'stories/{s["slug"]}.html', s['title'], s['text'],
         f'''<section class="head"><p class="crumb"><a href="../stories.html">All stories</a></p><h1>{s['title']}</h1><p><time datetime="{s['iso']}">{s['date']}</time></p></section>
<section class="band story"><div><p class="big">{s['text']}</p>{f'<p class="source">{s["source"]}</p>' if s['source'] else ''}{'<p><a class="btn" href="https://www.amazon.de/dp/B09NH3WM8N">Find the book on Amazon</a></p>' if s['kind'] == 'Book' else ''}</div><dl>{facts}</dl>'''
         + (f'<div class="photos all">{"".join(img(s, k, None, "../") for k in range(1, n + 1))}</div>' if n else '')
         + '</section><nav class="pager" aria-label="More stories">'
         + (f'<a href="{prev["slug"]}.html">Previous<strong>{prev["title"]}</strong></a>' if prev else '<span></span>')
         + (f'<a href="{nxt["slug"]}.html">Next<strong>{nxt["title"]}</strong></a>' if nxt else '<span></span>') + '</nav>', 'stories')

# Photos
years = sorted({s['iso'][:4] for s in STORIES if photos(s)})
page('photos.html', 'Photos', 'Photos from HIIT’s outreaches, conferences, talks and donations.',
     head('Photos', 'Moments from our outreaches, conferences and donations.')
     + '<section class="band"><div class="filter" role="group" aria-label="Filter by year" hidden><button data-y="" aria-pressed="true">All years</button>'
     + ''.join(f'<button data-y="{y}" aria-pressed="false">{y}</button>' for y in years) + '</div>'
     + ''.join(f'<section class="album" data-y="{s["iso"][:4]}"><h2><a href="stories/{s["slug"]}.html">{s["title"]}</a></h2><p>{s["date"]}</p><div class="photos all">{"".join(img(s, k) for k in range(1, len(photos(s)) + 1))}</div></section>'
               for s in reversed(STORIES) if photos(s)) + '</section>' + cta(), 'photos')

# About
book = by['2021-from-pain-to-purpose']
page('about.html', 'About', 'Who HIIT is, whom we serve, and the story of founder Marceline Bongkishiy.',
     head('About HIIT', 'The Health Improvement Initiative is a non-governmental organisation in Germany, working in Africa and Europe.')
     + f'''<section class="band"><dl class="work"><div><dt>Our goal</dt><dd>To raise awareness of iron deficiency anaemia, high blood pressure, mental health and other public health problems.</dd></div>
<div><dt>Who we serve</dt><dd>Women and children in our anaemia work, and the general public in everything else.</dd></div>
<div><dt>How we work</dt><dd>Medical outreaches, health conferences and workshops in Africa and Europe.</dd></div></dl></section>
<section class="founder"><div class="pics">{img(book, 1, 'Marceline Bongkishiy holding the book From Pain to Purpose')}{img(by['2018-lagos-outreach'], 1, 'Marceline Bongkishiy with a blood pressure monitor at the Lagos outreach')}</div>
<div><h2>Marceline Bongkishiy, founder</h2><p>Marceline is a public health specialist, born in Cameroon and based in Germany. She holds a Master’s in Public Health from Umeå University in Sweden.</p>
<p>Her own fight with iron deficiency anaemia drives her work with HIIT. In December 2014 she took blood pressure kits and iron supplements to Kiyan and Mankon in Cameroon. She has since spoken in Germany, Nigeria and the United States.</p></div></section>
<section class="band book"><div class="pics">{img(book, 2, 'Cover of From Pain to Purpose')}</div><div><h2>From Pain to Purpose</h2><p>Marceline’s memoir tells of living with undiagnosed iron deficiency anaemia, which was the main cause of her infertility, and of turning that struggle into a message of hope. It warns against self-diagnosis and encourages readers to take their symptoms seriously.</p><p><a class="btn" href="https://www.amazon.de/dp/B09NH3WM8N">Find the book on Amazon</a></p></div></section>'''
     + cta(), 'about')

# Get involved
page('contact.html', 'Get involved', 'Volunteer with HIIT, invite us to speak, or donate equipment and supplies.',
     head('Get involved', 'Tell us how you would like to help. The quickest way to reach us is a message on Facebook.')
     + f'''<section class="band"><dl class="work two">
<div><dt>Volunteer</dt><dd>Join an outreach or help run a conference. Tell us where you live, your skills and when you are free.</dd></div>
<div><dt>Invite us to speak</dt><dd>Tell us the date, place, audience and topic you have in mind.</dd></div>
<div><dt>Donate equipment</dt><dd>Blood pressure machines, stethoscopes, sewing machines and trade tools are all useful. Tell us what you have and its condition.</dd></div>
<div><dt>Partner with us</dt><dd>We have worked with health groups such as Doctors Health Initiative. Tell us about your organisation and your idea.</dd></div></dl>
<p class="acts"><a class="btn" href="{FB}">Message us on Facebook</a></p></section>''', 'contact')
for f, title, desc, intro, body in LEGAL:
    page(f, title, desc, head(title, intro) + body)
if legal.missing:
    print('Impressum and privacy pages NOT built. Fill in tools/legal.py:', ', '.join(legal.missing))
print(len(list(ROOT.glob('*.html'))) + len(list((ROOT / 'stories').glob('*.html'))), 'pages')
