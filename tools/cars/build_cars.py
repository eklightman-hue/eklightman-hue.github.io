#!/usr/bin/env python3
"""Builds the page about 3D car films and renders. Run from the repo root:
  python3 tools/cars/build_cars.py          -> cars/index.html (noctulake.com/cars/)
  python3 tools/cars/build_cars.py --draft  -> cars-draft/index.html, closed to search engines
Look and behaviour come from the SaaS page (tools/saas/saas.css, saas.js) plus cars.css and cars.js here.
Loops: clips.sh, still renders: stills.py, link picture: og.py. To change a caption, edit it below and run this again."""
import html, json, sys
from urllib.parse import quote
DRAFT = '--draft' in sys.argv
OUT = 'cars-draft' if DRAFT else 'cars'
HERE = sys.path[0]
e = lambda s: html.escape(s, quote=True)
BASE = 'https://noctulake.com/'
URL = BASE + OUT + '/'
TITLE = 'Eugene K. — 3D Car Films & Renders'
DESC = '3D car films and renders by motion designer Eugene K. for wheel brands, body kit makers, dealers and agencies: launch videos, wheel close-ups, color line-ups. Price open to discussion.'
MAIL = 'noctulawork@gmail.com'
UPWORK = 'https://www.upwork.com/freelancers/~0177b6b767ed53a4f9'
ASK = quote('Hi Eugene,\n\nCar, wheel or kit (link or photos): \nWhere I will use the visuals: \nLaunch date: \n')
mailto = f'mailto:{MAIL}?subject={quote("3D for my cars")}&body={ASK}'
# words that change in the headline. Longest that fits a phone: about 16 letters
WORDS = ['3D Car Films', '3D Car Renders', 'Launch Videos', 'Wheel Shots']
# The Jeep and the Mercedes are concepts, not orders from those companies: keep the last field on every one of them
# id (also the loop in clips/), name, file in media/, seconds, shape in the viewer, line, what kind of work, uploaded to the site
HERO = ('jeep', 'Jeep Trackhawk', 'trackhawk-film', 27, '.75', 'From one headlight in a dark garage to a convoy on a wet mountain road.', 'Concept film.', '2026-12-28')
# title of the card, for whom, work. A work is ('video', like HERO) or ('pic', picture id, name, line, kind, what the picture shows)
TASKS = [
 ('Sell the wheels', 'For a new wheel, a new finish and the product page.',
  ('pic', 'wheel', 'Bronze wheel', 'Spokes, polished lip, brake disc and tire tread, up close in the rain.', 'Concept render.', 'Render of a bronze five-spoke wheel on a wet dark blue Jeep, with a drilled brake disc and red caliper behind the spokes')),
 ('Show every side', 'For body kits, wraps and cars on sale.',
  ('video', 'sides', 'One camera move', 'trackhawk-clip', 5, '.75', 'From the exhaust to the front lip in five seconds, with no cuts.', 'Concept clip.', '2026-12-28')),
 ('Advertise the car', 'For TV, YouTube and the top of your website.',
  ('video', 'mercedes', 'Mercedes', 'mercedes', 12, '1.7778', 'Headlight close-up, highway run and the logo at the end.', 'Concept TV spot.', '2026-12-14')),
 ('Show every color', 'For paint, wrap and finish options.',
  ('pic', 'colors', 'Line-up', 'Five cars, five colors, one road.', 'Concept render.', 'Render of five Jeep Trackhawks on a wet mountain road: dark blue in front, then white, red, silver and black')),
]
# class, picture id, title in the viewer, what the picture shows
STILLS = [
 ('big', 'mountain-front', 'Mountain road, front', 'Render of a dark blue Jeep on a wet mountain road, reflected in a puddle, front view'),
 ('big', 'port-front', 'Container port, front', 'Render of the same dark blue Jeep in a container port after rain, front view'),
 ('', 'mountain-rear', 'Mountain road, rear', 'Render of the Jeep on the mountain road, rear view'),
 ('', 'port-rear', 'Container port, rear', 'Render of the Jeep in the container port, rear view'),
 ('last', 'port-side', 'Container port, side', 'Render of the Jeep in the container port, side view against a grey sky'),
]
STEPS = [
 ('You send photos or a CAD file', 'Of the wheel, kit or part, and the car it goes on.'),
 ('You get a plan and a price', 'With the stages and review dates agreed before work starts.'),
 ('I build it in 3D, you review', 'You send notes in writing, and I check every one of them.'),
 ('You get the files', 'Films and stills in the sizes you need for your site, store and social.'),
]
mmss = lambda s: f'{s//60}:{s%60:02d}'
def shot(w, hero=False):
    i, t, f, s, ratio, line, kind, _ = w
    src = f'src="clips/{i}.mp4" poster="clips/{i}.webp" autoplay preload="auto"' if hero else f'data-src="clips/{i}.mp4" data-poster="clips/{i}.webp" preload="none"'
    dims = 'width="1440" height="810"' if hero else 'width="960" height="540"'
    btn = f'<span class="snd"><i></i>Play with sound<span class="len">{mmss(s)}</span></span>' if hero else f'<span class="snd small"><i></i>{mmss(s)}</span>'
    return f'''<a class="shot" href="../media/{f}.mp4" data-play data-ratio="{ratio}" data-title="{e(t)}" data-line="{e(line)}" data-by="{e(kind)}" aria-label="Play video: {e(t)}, {mmss(s)}">
        <video {src} {dims} muted loop playsinline tabindex="-1" aria-hidden="true"></video>
        {btn}
      </a>'''
def pic(i, title, line, alt, w, h, sizes, cls=''):
    return f'<a class="pic{" " + cls if cls else ""}" id="{i}" href="stills/{i}.webp" data-pic data-ratio=".75" data-title="{e(title)}" data-line="{e(line)}"><img src="stills/{i}-800.webp" srcset="stills/{i}-800.webp 800w, stills/{i}-1600.webp 1600w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async"></a>'
def task(name, where, w):
    if w[0] == 'video':
        i, t, line, kind = w[1], w[2], w[6], w[7]
        art = shot(w[1:])
    else:
        i, t, line, kind = w[1], w[2], w[3], w[4]
        art = pic(i, t, f'{line} {kind}', w[5], 1600, 900, '(max-width:640px) 90vw, 540px').replace(f' id="{i}"', '')
    return f'''<article class="work task" id="{i}">
      <h3>{e(name)}</h3><p>{e(where)}</p>
      {art}
      <div class="cap"><p><strong>{e(t)}.</strong> {e(line)}</p><p class="by">{e(kind)}</p></div>
    </article>'''
def still(cls, i, title, alt):
    big = cls == 'big'
    return pic(i, title, 'Concept render.', alt, 1600, 1600 if big else 2133, '(max-width:640px) 90vw, 540px' if big else '(max-width:640px) 90vw, 360px', cls)
def stretch(cls, d):
    return f'<svg class="{cls}" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/><path class="dash" d="{d}"/></svg>'
def step(n, t, line):
    odd = n % 2 == 0
    road = '' if n == len(STEPS) - 1 else stretch('across', 'M0 0C50 0 50 100 100 100' if odd else 'M0 100C50 100 50 0 100 0') + stretch('down', 'M0 0C0 50 100 50 100 100' if odd else 'M100 0C100 50 0 50 0 100')
    return f'<li>{road}<b>{e(t)}</b><p>{e(line)}</p></li>'
ROAD = '<ol class="road">\n    ' + '\n    '.join(step(n, *x) for n, x in enumerate(STEPS)) + '\n  </ol>'
CONTACT = f'''<p class="links" id="contact"><a href="{e(mailto)}">{MAIL}</a><a href="https://wa.me/995574256214?text={ASK}">WhatsApp</a><a href="https://t.me/noctulake?text={ASK}">Telegram</a><a href="https://www.linkedin.com/in/eknoctula/">LinkedIn</a></p>'''
VIDEOS = [HERO] + [t[2][1:] for t in TASKS if t[2][0] == 'video']
ld = {'@context': 'https://schema.org', '@graph': [
  {'@type': 'WebPage', '@id': URL, 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'about': {'@id': URL + '#service'}},
  {'@type': 'Service', '@id': URL + '#service', 'name': '3D car films and renders', 'serviceType': 'Automotive 3D visualization', 'url': URL,
   'provider': {'@type': 'Person', '@id': BASE + '#me', 'name': 'Eugene K.', 'url': BASE, 'jobTitle': 'Motion Designer', 'email': 'mailto:' + MAIL}},
] + [{'@type': 'VideoObject', 'name': w[1] + ' — 3D car animation', 'description': f'{w[5]} {w[6]}', 'thumbnailUrl': f'{BASE}media/{w[2]}.jpg',
      'contentUrl': f'{BASE}media/{w[2]}.mp4', 'uploadDate': w[7] + 'T12:00:00+00:00', 'duration': f'PT{w[3]//60}M{w[3]%60}S'} for w in VIDEOS]}
robots = 'noindex, nofollow' if DRAFT else 'index, follow, max-image-preview:large, max-video-preview:-1'
read = lambda p: open(p, encoding='utf-8').read()
CSS = read(HERE + '/../saas/saas.css') + read(HERE + '/cars.css')
JS = read(HERE + '/cars.js') + read(HERE + '/../saas/saas.js')
NL = '\n    '
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="{URL}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}">
<meta property="og:site_name" content="Eugene K.">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="{URL}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="3D car films and renders by Eugene K.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(TITLE)}">
<meta name="twitter:description" content="{e(DESC)}">
<meta name="twitter:image" content="{URL}og.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
<link rel="preload" href="../fonts/unbounded.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="clips/{HERO[0]}.webp" as="image" fetchpriority="high">
<style>
{CSS}</style>
</head>
<body>
<header><div class="wrap top">
  <a class="logo" href="../">Eugene K.</a>
  <a class="btn" href="#contact">Get a price</a>
</div></header>

<main>
<div class="wrap hero">
  <h1><span class="sr">{e(', '.join(WORDS))} for auto brands</span><span aria-hidden="true"><span class="roll" data-words="{e('|'.join(WORDS))}"><span class="flip">{e(WORDS[0])}</span><canvas class="px"></canvas></span>for Auto Brands</span></h1>
  <p class="kinds" aria-hidden="true">{e(', '.join(WORDS))}</p>
</div>
<div class="wrap">
    <article class="work lead-work" id="{HERO[0]}">
      {shot(HERO, True)}
      <div class="cap"><h3>{e(HERO[1])}</h3><p>{e(HERO[5])} <span class="by">{e(HERO[6])}</span></p></div>
    </article>
</div>

<section id="work"><div class="wrap">
  <h2>What do you need to show?</h2>
  <div class="grid">
    {NL.join(task(*t) for t in TASKS)}
  </div>
</div></section>

<section id="renders"><div class="wrap">
  <h2>One car, two places</h2>
  <p class="lede">The car is a 3D model, so a new location, angle or color doesn’t need another photo shoot.</p>
  <div class="stills">
    {NL.join(still(*s) for s in STILLS)}
  </div>
</div></section>

<section id="how"><div class="wrap">
  <h2>How it works</h2>
  {ROAD}
</div></section>

<section id="reviews"><div class="wrap">
  <h2>What clients say</h2>
  <p class="rate">4.88 out of 5 on average, across 56 client ratings <a href="{UPWORK}">on Upwork</a>.</p>
  <div class="quotes">
    <figure class="q big-q"><blockquote>“The initial technical renders were nice, and he set them against realistic backdrops that made the product visually interesting and insightful. Great Job!”</blockquote><figcaption>Renders from the client’s 3D files for product design awards, 2026</figcaption></figure>
    <figure class="q"><blockquote>“My first choice for any 3D or animation work. His textures and final touches are second to none.”</blockquote><figcaption>Repeat client, 3D animation for AI, 2024</figcaption></figure>
    <figure class="q"><blockquote>“Eugene was a pleasure to work with. He is a true professional. Great communicator, worked to our deadline, and delivered amazing work.”</blockquote><figcaption>3D product animation video, 2023</figcaption></figure>
  </div>
</div></section>

</main>

<footer><div class="wrap">{CONTACT}<span>© 2026 Eugene K.</span><a href="../">Full portfolio: 3D, VFX and more</a></div></footer>

<dialog id="viewer" aria-label="Viewer">
  <button class="close" type="button" aria-label="Close">×</button>
  <div class="stage"></div>
  <p class="vcap"><strong></strong><span></span></p>
</dialog>
<script>
{JS}</script>
</body>
</html>
'''
open(OUT + '/index.html', 'w', encoding='utf-8').write(page)
print(OUT + '/index.html', len(page))
