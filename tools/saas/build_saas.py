#!/usr/bin/env python3
"""Builds saas/index.html (noctulake.com/saas/). Run from the repo root: python3 tools/saas/build_saas.py [--draft]
To add a work: put a line in WORKS, a short silent loop <id>.mp4 and its first frame <id>.webp in saas/clips/."""
import html, json, sys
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
 ('n8n', 'n8n', 'n8n', 68, 'Product video: one prompt becomes a working automation.', 'Really Good Videos', '2026-12-14'),
 ('dropbox', 'Dropbox', 'dropbox', 16, 'Short 3D video about sharing large files.', '', '2026-12-14'),
]
# words that change in the headline: only kinds of video that the works above show. Longest that fits a phone: about 16 letters
WORDS = ['Launch Videos', 'Explainer Videos', 'Product Demos', 'Feature Videos', 'UI Animation']
mmss = lambda s: f'{s//60}:{s%60:02d}'
def card(w, hero=False):
    i, t, f, s, line, st, _ = w
    credit = f'<p class="by">Studio: {e(st)}</p>' if st else ''
    dims = 'width="1280" height="720"' if hero else 'width="960" height="540"'
    # the hero clip loads at once, the others only when they come near the screen
    src = f'src="clips/{i}.mp4" poster="clips/{i}.webp" autoplay preload="auto"' if hero else f'data-src="clips/{i}.mp4" data-poster="clips/{i}.webp" preload="none"'
    btn = f'<span class="snd"><i></i>Watch with sound<span class="len">{mmss(s)}</span></span>' if hero else f'<span class="snd small"><i></i>{mmss(s)}</span>'
    return f'''<article class="work{' lead-work' if hero else ''}" id="{i}">
      <a class="shot" href="../media/{f}.mp4" data-play data-title="{e(t)}" data-line="{e(line)}" data-by="{e('Studio: '+st if st else '')}" aria-label="Watch {e(t)} with sound, {mmss(s)}">
        <video {src} {dims} muted loop playsinline tabindex="-1" aria-hidden="true"></video>
        {btn}
      </a>
      <div class="cap"><h3>{e(t)}</h3><p>{e(line)}</p>{credit}</div>
    </article>'''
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
  <nav><a class="txt" href="#work">Work</a><a class="txt" href="#how">How it works</a><a class="btn" href="#contact">Contact</a></nav>
</div></header>

<main>
<div class="wrap hero">
  <h1><span class="sr">{e(', '.join(WORDS))} for SaaS</span><span aria-hidden="true"><span class="roll" data-words="{e('|'.join(WORDS))}"><span class="flip">{e(WORDS[0])}</span><canvas class="px"></canvas></span>for SaaS</span></h1>
  <p class="kinds" aria-hidden="true">{e(', '.join(WORDS))}</p>
</div>
<div class="wrap">
    {card(WORKS[0], True)}
</div>

<section id="work"><div class="wrap">
  <h2>More SaaS work</h2>
  <div class="grid">
    {chr(10).join('    ' + card(w) for w in WORKS[1:]).strip()}
    <a class="next" href="#contact"><strong>Your product could be next</strong><span>Send me a link</span></a>
  </div>
</div></section>

<section id="how"><div class="wrap two">
  <div>
    <h2>How it works</h2>
    <ol class="steps">
      <li><b>You send a link</b>To the product, with a few lines on what the video is for and when you need it.</li>
      <li><b>You get a plan and a price</b>With the stages and review dates agreed before work starts.</li>
      <li><b>I animate it</b>Interface, type and 3D where it helps. I do the sound design too.</li>
      <li><b>You review</b>Two rounds of changes are included, and I check each one against your written notes.</li>
      <li><b>You get the files</b>In the formats you need for your site and social.</li>
    </ol>
  </div>
  <div>
    <h2>Good to know</h2>
    <dl class="facts">
      <dt>Price</dt><dd>Depends on the length and how much there is to animate. It's always open to discussion.</dd>
      <dt>Timing</dt><dd>Usually 7–10 days from brief to final files.</dd>
      <dt>Communication</dt><dd>Everything in writing, by email or chat, so there are no calls to schedule. I'm in Batumi, Georgia (UTC+4).</dd>
      <dt>Experience</dt><dd>Top Rated on Upwork, with 121 projects delivered there.</dd>
    </dl>
  </div>
</div></section>

<section id="contact"><div class="wrap">
  <h2 class="big">Send me a link to your product</h2>
  <p class="lead">Add a few lines about the launch. I'll write back with a plan and a price.</p>
  <div class="mail"><a class="btn xl" href="{e(mailto)}">Write an email</a><button class="copy" type="button" data-copy="{MAIL}"><span>{MAIL}</span><small aria-live="polite">Copy</small></button></div>
  <p class="links"><a href="https://t.me/noctulake">Telegram</a><a href="https://wa.me/995574256214">WhatsApp</a><a href="https://www.linkedin.com/in/eknoctula/">LinkedIn</a><a href="https://www.upwork.com/freelancers/~0177b6b767ed53a4f9">Upwork</a></p>
</div></section>
</main>

<footer><div class="wrap"><span>© 2026 Eugene K.</span><a href="../">Full portfolio: 3D, VFX and more</a></div></footer>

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
