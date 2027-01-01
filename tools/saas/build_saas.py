#!/usr/bin/env python3
"""Builds saas/index.html (noctulake.com/saas/). Run from the repo root: python3 tools/saas/build_saas.py [--draft]
The selling version since Dec 30, 2026: works sorted by what the client needs, reviews, contacts in the footer.
To add a work: put a line in WORKS (for search engines) and in TASKS (for the page), a short silent loop <id>.mp4 and its first frame <id>.webp in saas/clips/."""
import html, json, sys
if '--old' not in sys.argv: sys.exit("This is the OLD SaaS page (process and reviews). Since Jan 1, 2027 noctulake.com/saas/ is built by tools/upwork/build.py from saas/works.txt. The old page is whole in git: git checkout e5fdedc -- saas tools/saas. Add --old only to bring it back.")
from urllib.parse import quote
DRAFT = '--draft' in sys.argv
e = lambda s: html.escape(s, quote=True)
URL = 'https://noctulake.com/saas/'
BASE = 'https://noctulake.com/'
TITLE = 'Eugene K. — SaaS Launch & Explainer Videos'
DESC = 'SaaS animation by motion designer Eugene K.: launch videos, explainers and product walkthroughs for software and AI tools. Price open to discussion.'
MAIL = 'noctulawork@gmail.com'
mailto = f'mailto:{MAIL}?subject={quote("SaaS video")}&body={quote("Hi Eugene,\n\nProduct link: \nWhat the video is for: \nLaunch date: \n")}'
# id, title, file, seconds, line, studio credit, uploaded to the site, alt for the clip
WORKS = [
 ('biasafe', 'BIASafe AI', 'biasafe', 67, 'Launch video for Soteria, an AI portfolio manager.', '', '2026-12-14'),
 ('zip-superagents', 'Zip Superagents', 'mg-zip-superagents', 72, 'Launch video for AI agents that work for procurement teams.', 'Motion Graphix', '2026-12-17'),
 ('multiplier', 'Multiplier', 'mg-multiplier', 80, 'Explainer: what an Employer of Record is and why you need one.', 'Motion Graphix', '2026-12-17'),
 ('zip-procure-to-pay', 'Zip Procure-to-Pay', 'mg-zip-procure-to-pay', 96, 'Product walkthrough, from a purchase request to the paid invoice.', 'Motion Graphix', '2026-12-17'),
 ('sauna', 'Sauna by Wordware', 'mg-sauna-wordware', 50, 'Product story: a team builds a finance dashboard in a chat.', 'Motion Graphix', '2026-12-17'),
 ('linksquares', 'LinkSquares', 'mg-linksquares', 86, 'Feature launch: AI contract review shown on one agreement.', 'Motion Graphix', '2026-12-17'),
]
# words that change in the headline: only kinds of video that the works above show. Longest that fits a phone: about 16 letters
WORDS = ['Launch Videos', 'Explainer Videos', 'Product Demos', 'Feature Videos', 'UI Animation']
mmss = lambda s: f'{s//60}:{s%60:02d}'
MSG = quote("Hi Eugene,\n\nProduct link: \nWhat the video is for: \nLaunch date: \n")
UPWORK = 'https://www.upwork.com/freelancers/~0177b6b767ed53a4f9'
MG = 'Motion Graphix'
HERO = ('biasafe', 'BIASafe AI', 'biasafe', 67, 'Launch video for Soteria, an AI portfolio manager.', '')
# what the client needs, where the video goes, then the work that shows it
TASKS = [
 ('Launch a product', 'For the launch post, Product Hunt and the top of your home page.',
  ('zip-superagents', 'Zip Superagents', 'mg-zip-superagents', 72, 'Starts with “Think of your best employee”, then shows AI agents doing that job inside the product.', MG)),
 ('Explain a new idea', 'For visitors who don’t know yet that they need you.',
  ('multiplier', 'Multiplier', 'mg-multiplier', 80, 'Answers “What is an EOR?” in plain pictures first, and only then shows the product.', MG)),
 ('Show how it works', 'For your product page, sales emails and demos.',
  ('zip-procure-to-pay', 'Zip Procure-to-Pay', 'mg-zip-procure-to-pay', 96, 'Follows a purchase from the first request to the paid invoice, screen by screen.', MG)),
 ('Release a feature', 'For the release email, the changelog and social posts.',
  ('linksquares', 'LinkSquares', 'mg-linksquares', 86, 'AI contract review shown on one agreement, down to the date it renews.', MG)),
 ('Tell a user’s story', 'For people who need to see themselves in the product.',
  ('sauna', 'Sauna by Wordware', 'mg-sauna-wordware', 50, 'A team gets its finances under control by building a dashboard in a chat.', MG)),
]
def shot(w, hero=False):
    i, t, f, s, line, st = w
    src = f'src="clips/{i}.mp4" poster="clips/{i}.webp" autoplay preload="auto"' if hero else f'data-src="clips/{i}.mp4" data-poster="clips/{i}.webp" preload="none"'
    dims = 'width="1280" height="720"' if hero else 'width="960" height="540"'
    btn = f'<span class="snd"><i></i>Watch with sound<span class="len">{mmss(s)}</span></span>' if hero else f'<span class="snd small"><i></i>{mmss(s)}</span>'
    return f'''<a class="shot" href="../media/{f}.mp4" data-play data-title="{e(t)}" data-line="{e(line)}" data-by="{e('Studio: '+st if st else '')}" aria-label="Watch {e(t)} with sound, {mmss(s)}">
        <video {src} {dims} muted loop playsinline tabindex="-1" aria-hidden="true"></video>
        {btn}
      </a>'''
def task(name, where, w):
    return f'''<article class="work task" id="{w[0]}">
      <h3>{e(name)}</h3><p>{e(where)}</p>
      {shot(w)}
      <div class="cap"><p><strong>{e(w[1])}.</strong> {e(w[4])}</p><p class="by">Studio: {e(w[5])}</p></div>
    </article>'''
CONTACT = f'''<p class="links" id="contact"><a href="{e(mailto)}">{MAIL}</a><a href="https://wa.me/995574256214?text={MSG}">WhatsApp</a><a href="https://t.me/noctulake?text={MSG}">Telegram</a><a href="https://www.linkedin.com/in/eknoctula/">LinkedIn</a></p>'''
# the four steps as one road: every step but the last draws the stretch to the next one (across on a computer, down on a phone)
STEPS = [
 ('You send a link', 'And a few lines on what the video is for and when you launch.'),
 ('You get a plan and a price', 'With the stages and review dates agreed before work starts.'),
 ('I animate, you review', 'You send notes in writing, and I check every one of them.'),
 ('You get the files', 'In the formats you need for your site and social.'),
]
def stretch(cls, d):
    return f'<svg class="{cls}" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="{d}"/><path class="dash" d="{d}"/></svg>'
def step(n, t, line):
    odd = n % 2 == 0
    road = '' if n == len(STEPS) - 1 else stretch('across', 'M0 0C50 0 50 100 100 100' if odd else 'M0 100C50 100 50 0 100 0') + stretch('down', 'M0 0C0 50 100 50 100 100' if odd else 'M100 0C100 50 0 50 0 100')
    return f'<li>{road}<b>{e(t)}</b><p>{e(line)}</p></li>'
ROAD = '<ol class="road">\n    ' + '\n    '.join(step(n, *x) for n, x in enumerate(STEPS)) + '\n  </ol>'
ld = {'@context': 'https://schema.org', '@graph': [
  {'@type': 'WebPage', '@id': URL, 'url': URL, 'name': TITLE, 'description': DESC, 'inLanguage': 'en', 'about': {'@id': URL + '#service'}},
  {'@type': 'Service', '@id': URL + '#service', 'name': 'SaaS launch and explainer videos', 'serviceType': 'SaaS animation', 'url': URL,
   'provider': {'@type': 'Person', '@id': BASE + '#me', 'name': 'Eugene K.', 'url': BASE, 'jobTitle': 'Motion Designer', 'email': 'mailto:' + MAIL}},
] + [{'@type': 'VideoObject', 'name': w[1] + ' — SaaS video', 'description': w[4] + (f' Studio: {w[5]}.' if w[5] else ''),
      'thumbnailUrl': f'{BASE}media/{w[2]}.jpg', 'contentUrl': f'{BASE}media/{w[2]}.mp4', 'uploadDate': w[6] + 'T12:00:00+00:00',
      'duration': f'PT{w[3]//60}M{w[3]%60}S'} for w in WORKS]}
robots = 'noindex, nofollow' if DRAFT else 'index, follow, max-image-preview:large, max-video-preview:-1'
CSS = open(sys.path[0] + '/saas.css', encoding='utf-8').read()
JS = open(sys.path[0] + '/saas.js', encoding='utf-8').read()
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
<meta property="og:image" content="{BASE}saas/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="SaaS launch and explainer videos by Eugene K.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(TITLE)}">
<meta name="twitter:description" content="{e(DESC)}">
<meta name="twitter:image" content="{BASE}saas/og.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')}</script>
<link rel="preload" href="../fonts/unbounded.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="clips/biasafe.webp" as="image" fetchpriority="high">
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
  <h1><span class="sr">{e(', '.join(WORDS))} for SaaS</span><span aria-hidden="true"><span class="roll" data-words="{e('|'.join(WORDS))}"><span class="flip">{e(WORDS[0])}</span><canvas class="px"></canvas></span>for SaaS</span></h1>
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
    {chr(10).join('    ' + task(*t) for t in TASKS).strip()}
    <a class="next" href="#contact"><strong>Not sure which one?</strong><span>Send me the link</span></a>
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
    <figure class="q big-q"><blockquote>“He gracefully iterated the work product according to our feedback, and we are left with a final product that has a great impact on the people who see his work.”</blockquote><figcaption>Startup client, explainer video for investors and customers, 2023</figcaption></figure>
    <figure class="q"><blockquote>“My first choice for any 3D or animation work. His textures and final touches are second to none.”</blockquote><figcaption>Repeat client, 3D animation for AI, 2024</figcaption></figure>
    <figure class="q"><blockquote>“Eugene was a pleasure to work with. He is a true professional. Great communicator, worked to our deadline, and delivered amazing work.”</blockquote><figcaption>3D product animation video, 2023</figcaption></figure>
  </div>
</div></section>

</main>

<footer><div class="wrap">{CONTACT}<span>© 2026 Eugene K.</span><a href="../">Full portfolio: 3D, VFX and more</a></div></footer>

<dialog id="viewer" aria-label="Video player">
  <button class="close" type="button" aria-label="Close">×</button>
  <div class="stage"></div>
  <p class="vcap"><strong></strong><span></span></p>
</dialog>
<script>
{JS}</script>
</body>
</html>
'''
open('saas/index.html', 'w', encoding='utf-8').write(page)
print('saas/index.html', len(page), 'draft' if DRAFT else 'final')
