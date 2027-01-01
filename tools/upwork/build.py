#!/usr/bin/env python3
"""Builds the two sites for Upwork replies. They look and work like the main page (same style.css and app.js),
and show only the works, the 3D one in two tabs, the SaaS one all on one page: on Jan 1, 2027 he asked to take the production process and the reviews off.
To bring those two blocks back on a site, set its 'blocks' to True below and run this again.
Run from the repo root:  python3 tools/upwork/build.py
  products/works.txt -> products/index.html   noctulake.com/products/
  saas/works.txt -> saas/index.html           noctulake.com/saas/ (since Jan 1, 2027; /saas-new/ was its draft and leads there)
Works, tab names, title and headline words are in each works.txt; the steps and the reviews (switched off) are below."""
import html, json, os, re, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(sys.path[0], '..'))
from seo import parse
e = lambda s: html.escape(s, quote=True)
BASE = 'https://noctulake.com/'
UPWORK = 'https://www.upwork.com/freelancers/~0177b6b767ed53a4f9'
HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda p: open(p, encoding='utf-8').read()
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
SITES = [
 {'dir': 'products', 'url': BASE + 'products/', 'draft': False, 'blocks': False, 'service': '3D product renders and animation', 'line': False,
  'steps': [
   ('You send photos or a CAD file', 'And a few lines on where you will use the visuals.'),
   ('You get a plan and a price', 'Stages and review dates are agreed before work starts.'),
   ('I build the 3D model', 'Shape, materials and labels, matched to your product.'),
   ('You see the first frames', 'We settle the angle and the light before the final render.'),
   ('I render or animate, you review', 'You send notes in writing, and I check every one of them.'),
   ('You get the files', 'Stills and videos in the sizes you need.')],
  'quotes': [
   ('The initial technical renders were nice, and he set them against realistic backdrops that made the product visually interesting and insightful. Great Job!', 'Renders from the client’s 3D files for product design awards, 2026'),
   ('He always responded promptly. Any requested changes were handled quickly. We would highly recommend and will be working with him in the future!', 'Amazon product renders, 2023'),
   ('He delivered top notch quality work. On top of that, communication was a pleasure and constantly updated throughout the project. Revisions were quick.', '3D rendering and animation video, 2023')],
  'ids': {}},
 {'dir': 'saas', 'url': BASE + 'saas/', 'draft': False, 'blocks': False, 'service': 'SaaS launch and explainer videos', 'line': True,
  'steps': [
   ('You send a link', 'And a few lines on what the video is for and when you launch.'),
   ('You get a plan and a price', 'Stages and review dates are agreed before work starts.'),
   ('You see the first frames', 'How your product will look in the video, before anything moves.'),
   ('You see an animated draft', 'The whole video in order, while changes are still easy.'),
   ('I finish it, you review', 'You send notes in writing, and I check every one of them.'),
   ('You get the files', 'In the formats you need for your site and social.')],
  'quotes': [
   ('He gracefully iterated the work product according to our feedback, and we are left with a final product that has a great impact on the people who see his work.', 'Startup client, explainer video for investors and customers, 2023'),
   ('My first choice for any 3D or animation work. His textures and final touches are second to none.', 'Repeat client, 3D animation for AI, 2024'),
   ('Eugene was a pleasure to work with. He is a true professional. Great communicator, worked to our deadline, and delivered amazing work.', '3D product animation video, 2023')],
  # links to single works that were already sent to people
  'ids': {'mg-zip-superagents': 'zip-superagents', 'mg-multiplier': 'multiplier', 'mg-zip-procure-to-pay': 'zip-procure-to-pay', 'mg-sauna-wordware': 'sauna', 'mg-linksquares': 'linksquares'}},
]
V = re.search(r'style\.css\?v=([\w]+)', read('index.html')).group(1)
MANV = re.search(r'manifest\.json\?v=([\w]+)', read('index.html')).group(1)

def road(steps):
    line = lambda cls, d: f'<svg class="{cls}" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/><path class="dash" d="{d}"/></svg>'
    out = []
    for n, (t, p) in enumerate(steps):
        odd = n % 2 == 0
        r = '' if n == len(steps) - 1 else line('across', 'M0 0C50 0 50 100 100 100' if odd else 'M0 100C50 100 50 0 100 0') + line('down', 'M0 0C0 50 100 50 100 100' if odd else 'M100 0C100 50 0 50 0 100')
        out.append(f'<li style="--n:{n+1}">{r}<div class="w"><b>{e(t)}</b><p>{e(p)}</p></div></li>')
    return '<ol class="road">\n    ' + '\n    '.join(out) + '\n  </ol>'

def build(s):
    d = s['dir']
    text = read(d + '/works.txt')
    site, tabs = parse(text)
    for t in tabs:
        for w in t['works']:
            if not os.path.exists(w['link']): sys.exit(f'{d}: no file {w["link"]}')
    title, desc, img = site['title'], site['description'], f'{BASE}{d}/og.jpg'
    at = {}
    for t in tabs:
        for w in t['works']:
            stem = os.path.splitext(os.path.basename(w['link']))[0]
            at[s['ids'].get(stem, stem)] = [slug(t['name']), w['title']]
    first = os.path.splitext(os.path.basename(tabs[0]['works'][0]['link']))[0]
    robots = 'noindex, nofollow' if s['draft'] else 'index, follow, max-image-preview:large, max-video-preview:-1'
    ld = {'@context': 'https://schema.org', '@graph': [
      {'@type': 'WebPage', '@id': s['url'], 'url': s['url'], 'name': title, 'description': desc, 'inLanguage': 'en', 'about': {'@id': s['url'] + '#service'}},
      {'@type': 'Service', '@id': s['url'] + '#service', 'name': s['service'], 'serviceType': s['service'], 'url': s['url'],
       'provider': {'@type': 'Person', '@id': BASE + '#me', 'name': 'Eugene K.', 'url': BASE, 'jobTitle': 'Motion Designer', 'email': 'mailto:' + site['email']}}]}
    plain = ''.join(f'<h2>{e(t["name"])}</h2><ul>' + ''.join(f'<li><a href="../{e(w["link"])}">{e(w["title"])}{" — " + e(w["desc"]) if w["desc"] else ""}</a></li>' for w in t['works']) + '</ul>' for t in tabs)
    quotes = '\n    '.join(f'<figure class="q{" big-q" if i == 0 else ""}"><blockquote>“{e(q)}”</blockquote><figcaption>{e(c)}</figcaption></figure>' for i, (q, c) in enumerate(s['quotes']))
    foot = '''<footer class="foot line" id="contact"><div class="wrap">
  <p class="mail" id="mail"></p>
  <div class="links" id="links"></div>
  <p class="small" id="copy"></p>
</div></footer>''' if s['line'] else '''<footer class="foot" id="contact"><div class="wrap">
  <h2>Get in touch</h2>
  <p class="mail" id="mail"></p>
  <div class="links" id="links"></div>
  <p class="small" id="copy"></p>
</div></footer>'''
    blocks = '' if not s['blocks'] else f'''
  <section class="block wrap" id="process">
  <h2>How production goes</h2>
  {road(s['steps'])}
  </section>

  <section class="block wrap" id="reviews">
  <h2>What clients say</h2>
  <p class="rate">4.88 out of 5 on average, across 56 client ratings <a href="{UPWORK}" target="_blank" rel="noopener">on Upwork</a>.</p>
  <div class="quotes">
    {quotes}
  </div>
  </section>
'''
    css = read(HERE + '/sites.css') + (read(HERE + '/blocks.css') if s['blocks'] else '')
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{s['url']}">
<meta name="robots" content="{robots}">
<meta property="og:type" content="website">
<meta property="og:url" content="{s['url']}">
<meta property="og:site_name" content="Eugene K.">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{img}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
<link rel="preload" href="../fonts/unbounded.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../media/manifest.json?v={MANV}" as="fetch" crossorigin>
<link rel="preload" href="../media/web/{first}.webp" as="image" fetchpriority="high">
<link rel="stylesheet" href="../style.css?v={V}">
<style>
{css}</style>
</head>
<body>
<header class="top"><div class="wrap top-row">
  <a class="logo" id="logo" href="#">Eugene K.</a>
  <div class="top-links"><a class="hire" id="hire" href="#contact">Contact</a></div>
</div></header>

<main>
  <section class="intro wrap" hidden><h1 id="name" hidden></h1><p class="role" id="role"></p><p class="about" id="about"></p></section>
  <section class="reel wrap" id="reel" hidden></section>
  <section class="offer wrap" id="offer" hidden></section>
  <nav class="tabs" aria-label="Sections"><div class="wrap tabs-bar"><div class="tabs-row" id="tabs" role="tablist"></div></div></nav>
  <section class="wrap">
    <div class="grid" id="grid" aria-live="polite"><p class="empty">Loading works…</p></div>
    <noscript>{plain}</noscript>
  </section>
{blocks}</main>

{foot}

<dialog class="viewer" id="viewer" aria-label="Work viewer">
  <div class="viewer-box">
    <div class="stage" id="stage"></div>
    <div class="viewer-cap"><div><strong id="v-title"></strong><span id="v-desc"></span></div></div>
  </div>
</dialog>

<script>
// this site's own works.txt, put in by tools/upwork/build.py, takes the place of the main one
window.ROOT = '../';
window.EARLY = {{ 'works.txt': Promise.resolve({json.dumps(text, ensure_ascii=False).replace('</', '<\\/')}) }};
window.AT = {json.dumps(at, ensure_ascii=False).replace('</', '<\\/')};
{read(HERE + '/sites.js')}</script>
<script src="../app.js?v={V}"></script>
</body>
</html>
'''
    open(d + '/index.html', 'w', encoding='utf-8').write(page)
    print(d, len(page), 'draft' if s['draft'] else 'final', list(at))

for s in SITES:
    if os.path.exists(s['dir'] + '/works.txt'): build(s)
