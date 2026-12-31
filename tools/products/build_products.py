#!/usr/bin/env python3
"""Builds the page about 3D product animation and renders. Run from the repo root:
  python3 tools/products/build_products.py          -> products/index.html (noctulake.com/products/)
  python3 tools/products/build_products.py --draft  -> products-draft/index.html, closed to search engines
Look and behaviour come from the SaaS page (tools/saas/saas.css, saas.js) plus products.css and products.js here.
Clips: clips.sh, still renders: stills.py. To remove a work, delete its line below and run this again."""
import html, json, sys
from urllib.parse import quote
DRAFT = '--draft' in sys.argv
OUT = 'products-draft' if DRAFT else 'products'
HERE = sys.path[0]
e = lambda s: html.escape(s, quote=True)
BASE = 'https://noctulake.com/'
URL = BASE + OUT + '/'
TITLE = 'Eugene K. — 3D Product Animation & Renders'
DESC = '3D product animation and renders by motion designer Eugene K.: launch videos, how-it-works videos, vertical ads and still renders for brands and online stores. Price open to discussion.'
MAIL = 'noctulawork@gmail.com'
UPWORK = 'https://www.upwork.com/freelancers/~0177b6b767ed53a4f9'
ASK = quote('Hi Eugene,\n\nProduct link or photos: \nWhere I will use the visuals: \nLaunch date: \n')
mailto = f'mailto:{MAIL}?subject={quote("3D for my product")}&body={ASK}'
# words that change in the headline: only what the page shows. Longest that fits a phone: about 16 letters
WORDS = ['3D Animation', '3D Renders', 'Launch Videos', 'Vertical Ads']
# The watch film has no sound, so its button doesn't promise any
# id (also the clip), name, file in media/, seconds, line, uploaded to the site
HERO = ('watch', 'Watch', 'aigner-timepieces', 11, 'Everything in the shot is 3D, from the dial to the links of the band.', '2026-12-14')
TASKS = [
 ('Launch a product', 'For the launch post, the Kickstarter page and the top of your store.',
  ('headphones', 'Headphones', 'headphones', 15, 'Ear cushions, hinges and every color in 15 seconds, then the call to order.', '2026-12-14')),
 ('Show what’s inside', 'For features that a photo can’t show.',
  ('headlamp', 'Headlamp', 'danforce', 85, 'The lens comes apart, then rain, batteries, light modes and focus get a shot each.', '2026-12-14')),
 ('Explain a new device', 'For people who have never seen anything like it.',
  ('beauty-device', 'Makeup mask', 'mask', 30, 'What it is, which cartridges go in, how it scans the face and how it sprays.', '2026-12-14')),
 ('Tease the launch', 'For the waitlist page and the first post.',
  ('teaser', 'Cold plunge tub', 'bluecube', 9, 'Ice cracks, falls away and leaves the product standing, all in nine seconds.', '2026-12-15')),
 ('Show a machine at work', 'For trade fairs, sales emails and your website.',
  ('machine', 'Tray transfer machine', 'tray-transfer', 59, 'Follows the trays through the machine, from places where a camera won’t fit.', '2026-12-15')),
]
TALL = [
 ('sneakers', 'Sneakers', 'sneakers', 22, 'Laces, stitching and the sole up close.', '2026-12-14'),
 ('cream', 'Face cream', 'piggu', 11, 'One jar between sky and water.', '2026-12-14'),
 ('face-wash', 'Face wash', 'snow', 15, 'A winter scene built around one tube.', '2026-12-14'),
 ('giant-bag', 'Handbag', 'giant-bag', 6, 'A giant one over a real city road.', '2026-12-14'),
]
# size on the page, picture id, caption, what the picture shows (for screen readers), shape in the viewer
STILLS = [
 ('s-wide', 'clasp', 'Bracelet clasp, down to the engraving', 'Render of a polished silver bracelet clasp with a pink stone under an engraved flower', '1.5', '2000', '1333'),
 ('s-side', 'lipstick', 'Lip balm', 'Render of two lip balm sticks floating against a blue and orange background', '1', '1143', '1600'),
 ('s-half', 'capsules', 'Supplement jar', 'Render of an open green glass jar with capsules flying out', '1', '1500', '1200'),
 ('s-half', 'gold-tube', 'Tube with gold foil', 'Render of a red tube with a gold pattern, held by gold cords', '1', '1594', '1275'),
]
SET = ('One bracelet, three stone colors', [('bracelet-clear', 'clear'), ('bracelet-blue', 'light blue'), ('bracelet-pink', 'pink')])
STEPS = [
 ('You send photos or a CAD file', 'And a few lines on where you will use the visuals and when you launch.'),
 ('You get a plan and a price', 'With the stages and review dates agreed before work starts.'),
 ('I build it in 3D, you review', 'You send notes in writing, and I check every one of them.'),
 ('You get the files', 'Videos and stills in the sizes you need for your store and ads.'),
]
mmss = lambda s: f'{s//60}:{s%60:02d}'
def shot(w, hero=False, tall=False):
    i, t, f, s, line, _ = w
    src = f'src="clips/{i}.mp4" poster="clips/{i}.webp" autoplay preload="auto"' if hero else f'data-src="clips/{i}.mp4" data-poster="clips/{i}.webp" preload="none"'
    dims = 'width="1440" height="810"' if hero else 'width="720" height="1280"' if tall else 'width="960" height="540"'
    btn = f'<span class="snd"><i></i>Play the video<span class="len">{mmss(s)}</span></span>' if hero else f'<span class="snd small"><i></i>{mmss(s)}</span>'
    return f'''<a class="shot" href="../media/{f}.mp4" data-play data-ratio="{'.5625' if tall else '1.7778'}" data-title="{e(t)}" data-line="{e(line)}" data-by="" aria-label="Play video: {e(t)}, {mmss(s)}">
        <video {src} {dims} muted loop playsinline tabindex="-1" aria-hidden="true"></video>
        {btn}
      </a>'''
def task(name, where, w):
    return f'''<article class="work task" id="{w[0]}">
      <h3>{e(name)}</h3><p>{e(where)}</p>
      {shot(w)}
      <div class="cap"><p><strong>{e(w[1])}.</strong> {e(w[4])}</p></div>
    </article>'''
def tall(w):
    return f'''<article class="work" id="{w[0]}">
      {shot(w, tall=True)}
      <div class="cap"><p><strong>{e(w[1])}.</strong> {e(w[4])}</p></div>
    </article>'''
def pic(i, title, alt, ratio, w, h, sizes):
    return f'<a class="pic" href="stills/{i}.webp" data-pic data-ratio="{ratio}" data-title="{e(title)}"><img src="stills/{i}-800.webp" srcset="stills/{i}-800.webp 800w, stills/{i}-1600.webp 1600w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async"></a>'
SIZES = {'s-wide': '(max-width:640px) 90vw, 730px', 's-side': '(max-width:640px) 90vw, 480px', 's-half': '(max-width:640px) 90vw, 540px'}
def still(cls, i, cap, alt, ratio, w, h):
    return f'<figure class="still {cls}" id="{i}">{pic(i, cap, alt, ratio, w, h, SIZES[cls])}<figcaption>{e(cap)}</figcaption></figure>'
def still_set(cap, items):
    pics = ''.join(pic(i, f'{cap}: {c}', f'Render of a tennis bracelet with {c} stones on white marble', '1', '1600', '1067', '(max-width:640px) 45vw, 360px') for i, c in items)
    return f'<figure class="still s-set" id="colors"><div class="set">{pics}</div><figcaption>{e(cap)}</figcaption></figure>'
def stretch(cls, d):
    return f'<svg class="{cls}" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/><path class="dash" d="{d}"/></svg>'
def step(n, t, line):
    odd = n % 2 == 0
    road = '' if n == len(STEPS) - 1 else stretch('across', 'M0 0C50 0 50 100 100 100' if odd else 'M0 100C50 100 50 0 100 0') + stretch('down', 'M0 0C0 50 100 50 100 100' if odd else 'M100 0C100 50 0 50 0 100')
    return f'<li>{road}<b>{e(t)}</b><p>{e(line)}</p></li>'
ROAD = '<ol class="road">\n    ' + '\n    '.join(step(n, *x) for n, x in enumerate(STEPS)) + '\n  </ol>'
CONTACT = f'''<p class="links" id="contact"><a href="{e(mailto)}">{MAIL}</a><a href="https://wa.me/995574256214?text={ASK}">WhatsApp</a><a href="https://t.me/noctulake?text={ASK}">Telegram</a><a href="https://www.linkedin.com/in/eknoctula/">LinkedIn</a></p>'''
VIDEOS = [HERO] + [t[2] for t in TASKS] + TALL
ld = {'@context': 'https://schema.org', '@graph': [
  {'@type': 'WebPage', '@id': URL, 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'about': {'@id': URL + '#service'}},
  {'@type': 'Service', '@id': URL + '#service', 'name': '3D product animation and renders', 'serviceType': '3D product visualization', 'url': URL,
   'provider': {'@type': 'Person', '@id': BASE + '#me', 'name': 'Eugene K.', 'url': BASE, 'jobTitle': 'Motion Designer', 'email': 'mailto:' + MAIL}},
] + [{'@type': 'VideoObject', 'name': w[1] + ' — 3D product animation', 'description': w[4], 'thumbnailUrl': f'{BASE}media/{w[2]}.jpg',
      'contentUrl': f'{BASE}media/{w[2]}.mp4', 'uploadDate': w[5] + 'T12:00:00+00:00', 'duration': f'PT{w[3]//60}M{w[3]%60}S'} for w in VIDEOS]}
robots = 'noindex, nofollow' if DRAFT else 'index, follow, max-image-preview:large, max-video-preview:-1'
read = lambda p: open(p, encoding='utf-8').read()
CSS = read(HERE + '/../saas/saas.css') + read(HERE + '/products.css')
JS = read(HERE + '/products.js') + read(HERE + '/../saas/saas.js')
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
<meta property="og:image:alt" content="3D product animation and renders by Eugene K.">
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
  <h1><span class="sr">{e(', '.join(WORDS))} for your product</span><span aria-hidden="true"><span class="roll" data-words="{e('|'.join(WORDS))}"><span class="flip">{e(WORDS[0])}</span><canvas class="px"></canvas></span>for Your Product</span></h1>
  <p class="kinds" aria-hidden="true">{e(', '.join(WORDS))}</p>
</div>
<div class="wrap">
    <article class="work lead-work" id="{HERO[0]}">
      {shot(HERO, True)}
      <div class="cap"><h3>{e(HERO[1])}</h3><p>{e(HERO[4])}</p></div>
    </article>
</div>

<section id="work"><div class="wrap">
  <h2>What do you need the video for?</h2>
  <div class="grid">
    {NL.join(task(*t) for t in TASKS)}
    <a class="next" href="#contact"><strong>Not sure which one?</strong><span>Send me a photo</span></a>
  </div>
</div></section>

<section id="renders"><div class="wrap">
  <h2>Still renders</h2>
  <p class="lede">Made from a 3D model, so a new color or angle doesn’t need another photo shoot.</p>
  <div class="stills">
    {NL.join(still(*s) for s in STILLS)}
    {still_set(*SET)}
  </div>
</div></section>

<section id="vertical"><div class="wrap">
  <h2>Vertical videos for ads and social</h2>
  <div class="tall-row">
    {NL.join(tall(w) for w in TALL)}
  </div>
</div></section>

<section id="how"><div class="wrap">
  <h2>How it works</h2>
  {ROAD}
</div></section>

<section id="reviews"><div class="wrap">
  <h2>What clients say</h2>
  <p class="rate">4.88 out of 5 on average, across 56 client ratings <a href="{UPWORK}">on Upwork</a>. My name there is Evgenii.</p>
  <div class="quotes">
    <figure class="q big-q"><blockquote>“The initial technical renders were nice, and he set them against realistic backdrops that made the product visually interesting and insightful. Great Job!”</blockquote><figcaption>Renders from the client’s 3D files for product design awards, 2026</figcaption></figure>
    <figure class="q"><blockquote>“He always responded promptly. Any requested changes were handled quickly. We would highly recommend and will be working with him in the future!”</blockquote><figcaption>Amazon product renders, 2023</figcaption></figure>
    <figure class="q"><blockquote>“He delivered top notch quality work. On top of that, communication was a pleasure and constantly updated throughout the project. Revisions were quick.”</blockquote><figcaption>3D rendering and animation video, 2023</figcaption></figure>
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
