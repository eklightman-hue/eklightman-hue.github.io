#!/usr/bin/env python3
"""Builds saas-draft/index.html: the draft of the selling SaaS page, for Eugene to compare with /saas/.
Run from the repo root: python3 tools/saas-draft/build_draft.py
The page is noindex and is not in sitemap.xml. It borrows the short clips from saas/clips/."""
import html, sys
e = lambda s: html.escape(s, quote=True)
MAIL = 'noctulawork@gmail.com'
UPWORK = 'https://www.upwork.com/freelancers/~0177b6b767ed53a4f9'
TITLE = 'SaaS launch and explainer videos — Eugene K.'
DESC = 'Launch videos, explainers and product demos for software and AI tools. Send a link to your product and get a plan and a price in writing.'
WORDS = ['Launch Videos', 'Explainer Videos', 'Product Demos', 'Feature Videos', 'UI Animation']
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
mmss = lambda s: f'{s//60}:{s%60:02d}'
def shot(w, hero=False):
    i, t, f, s, line, st = w
    src = f'src="../saas/clips/{i}.mp4" poster="../saas/clips/{i}.webp" autoplay preload="auto"' if hero else f'data-src="../saas/clips/{i}.mp4" data-poster="../saas/clips/{i}.webp" preload="none"'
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
def ask(n):
    return f'''<form class="ask" novalidate>
      <div class="bar"><input type="text" inputmode="url" autocapitalize="off" spellcheck="false" autocomplete="url" placeholder="yourproduct.com" aria-label="Link to your product" id="link{n}"><button class="btn" type="submit">Get a plan and a price</button></div>
      <p class="alt" aria-live="polite">Opens an email. Or send it on <a data-chat="https://wa.me/995574256214" href="https://wa.me/995574256214">WhatsApp</a> or <a data-chat="https://t.me/noctulake" href="https://t.me/noctulake">Telegram</a>.</p>
    </form>'''
d = sys.path[0]
CSS, JS = open(d + '/draft.css', encoding='utf-8').read(), open(d + '/draft.js', encoding='utf-8').read()
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
<meta name="robots" content="noindex, nofollow">
<link rel="preload" href="../fonts/unbounded.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/dm-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../saas/clips/biasafe.webp" as="image" fetchpriority="high">
<style>
{CSS}</style>
</head>
<body data-mail="{MAIL}">
<header><div class="wrap top">
  <a class="logo" href="../">Eugene K.</a>
  <nav><a class="txt" href="#work">Work</a><a class="txt" href="#reviews">Reviews</a><a class="txt" href="#how">How it works</a><a class="btn" href="#contact">Get a price</a></nav>
</div></header>

<main>
<div class="wrap hero">
  <h1><span class="sr">{e(', '.join(WORDS))} for SaaS</span><span aria-hidden="true"><span class="roll" data-words="{e('|'.join(WORDS))}"><span class="flip">{e(WORDS[0])}</span><canvas class="px"></canvas></span>for SaaS</span></h1>
  <p class="kinds" aria-hidden="true">{e(', '.join(WORDS))}</p>
  <p class="lead">Paste a link to your product and I’ll write back with a plan and a price.</p>
  {ask(1)}
  <ul class="terms"><li>Ready in 7–10 days</li><li>Two rounds of changes</li><li>Sound design included</li><li>No calls needed</li></ul>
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

<section id="reviews"><div class="wrap">
  <h2>What clients say</h2>
  <p class="rate">4.88 out of 5 on average, across 56 client ratings <a href="{UPWORK}">on Upwork</a>. My name there is Evgenii.</p>
  <div class="quotes">
    <figure class="q big-q"><blockquote>“He gracefully iterated the work product according to our feedback, and we are left with a final product that has a great impact on the people who see his work.”</blockquote><figcaption>Startup client, explainer video for investors and customers, 2023</figcaption></figure>
    <figure class="q"><blockquote>“Evgenii is a great communicator who works diligently, to make sure that you are 100% happy with the deliverable.”</blockquote><figcaption>Repeat client, 3D animation for AI, 2024</figcaption></figure>
    <figure class="q"><blockquote>“Evgenii quickly understood what we've tried to accomplish and delivered on time without any issues.”</blockquote><figcaption>3D assets for a card game, 2023</figcaption></figure>
  </div>
</div></section>

<section id="how"><div class="wrap">
  <h2>How it works</h2>
  <ol class="flow">
    <li><b>You send a link</b>And a few lines on what the video is for and when you launch.</li>
    <li><b>You get a plan and a price</b>With the stages and review dates agreed before work starts.</li>
    <li><b>I animate, you review</b>You send notes in writing, and I check every one of them.</li>
    <li><b>You get the files</b>In the formats you need for your site and social.</li>
  </ol>
</div></section>

<section id="about"><div class="wrap two">
  <div class="me">
    <h2>You work directly with me</h2>
    <p>I’m Eugene, a motion designer in Batumi, Georgia (UTC+4). I do the animation and the sound design myself, so the person who answers your message is the one who makes your video.</p>
    <p>I also work in 3D, for the moments when an interface alone isn’t enough.</p>
    <p>So far I’ve delivered 121 projects on Upwork, where I’m Top Rated.</p>
  </div>
  <div>
    <h2>Before you write</h2>
    <details open><summary>What does it cost?</summary><p>It depends on the length and on how much there is to animate. You see the price before any work starts, and it’s open to discussion.</p></details>
    <details><summary>How long does it take?</summary><p>Usually 7–10 days from brief to final files. If you have a launch date, put it in your first message.</p></details>
    <details><summary>Do we need a call?</summary><p>No. Everything goes in writing, by email, WhatsApp or Telegram, so all decisions stay in one place and nobody has to match time zones.</p></details>
    <details><summary>How many changes can I ask for?</summary><p>Two rounds are included. Collect the notes from your team, send them in one message, and I check each one.</p></details>
    <details><summary>What do you need to start?</summary><p>A link to the product, what the video is for and your launch date.</p></details>
  </div>
</div></section>

<section id="contact"><div class="wrap end">
  <h2 class="big">When do you launch?</h2>
  <p class="lead">Send the link and the date. I’ll write back with a plan and a price.</p>
  {ask(2)}
  <p class="links"><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.linkedin.com/in/eknoctula/">LinkedIn</a></p>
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
open('saas-draft/index.html', 'w', encoding='utf-8').write(page)
print('saas-draft/index.html', len(page))
