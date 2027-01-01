#!/usr/bin/env python3
"""Keep the SEO parts of index.html in step with works.txt.

Run from the repo root after any change to works.txt:  python3 tools/seo.py
It rewrites, between the <!--seo:...--> markers in index.html:
  - <title>, meta description, Open Graph and Twitter tags (from title:/description: in [site])
  - structured data (Person + WebSite, sameAs = the contact links)
  - a plain list of every shown work inside <noscript>, so search engines read the works as text
and writes sitemap.xml with today's date.
"""
import datetime, html, json, re, sys

SITE = 'https://noctulake.com/'
NETS = ['linkedin', 'instagram', 'contra', 'upwork', 'behance', 'vimeo', 'youtube', 'x', 'telegram', 'artstation']

def parse(text):
    site, tabs, cur, grp = {}, [], None, ''
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith('#') and not line.startswith('##'):
            continue
        m = re.match(r'^\[(.+)\]$', line)
        if m:
            cur = 'site' if m.group(1).lower() == 'site' else {'name': m.group(1), 'works': []}
            grp = ''
            if cur != 'site':
                tabs.append(cur)
            continue
        if cur == 'site':
            k, _, v = line.partition(':')
            site[k.strip().lower()] = v.strip()
            continue
        m = re.match(r'^##\s+(.+)$', line)
        if m and cur:
            grp = m.group(1).strip(); continue
        if cur:
            p = [x.strip() for x in line.split('|')] + ['', '', '', '']
            cur['works'].append({'title': p[0], 'link': p[1], 'desc': p[2], 'group': grp})
    return site, [t for t in tabs if t['works']]

def block(s, name, body):
    pat = re.compile(r'(<!--seo:%s-->).*?(<!--/seo:%s-->)' % (name, name), re.S)
    if not pat.search(s):
        sys.exit('marker seo:%s missing in index.html' % name)
    return pat.sub(lambda m: m.group(1) + '\n' + body + '\n' + m.group(2), s)

def main():
    site, tabs = parse(open('works.txt', encoding='utf-8').read())
    off = [x.strip().lower() for x in site.get('elsewhere', '').split('|')[1:] if x.strip()]
    tabs = [x for x in tabs if x['name'].lower() not in off]
    # hide: Tab or block — not on the main page
    hid = [x.strip().lower() for x in site.get('hide', '').split('|') if x.strip()]
    for x in tabs:
        x['works'] = [w for w in x['works'] if w['group'].lower() not in hid]
    tabs = [x for x in tabs if x['works'] and x['name'].lower() not in hid]
    # merge: Tab | Tab — the later tabs' works follow the first one's, in one tab
    mg = [x.strip().lower() for x in site.get('merge', '').split('|') if x.strip()]
    base = next((x for x in tabs if mg and x['name'].lower() == mg[0]), None)
    if base:
        extra = [x for n in mg[1:] for x in tabs if x['name'].lower() == n and x is not base]
        base['works'] = base['works'] + [w for x in extra for w in x['works']]
        tabs = [x for x in tabs if not any(x is y for y in extra)]
    e = lambda t: html.escape(t, quote=True)
    name = site.get('name') or 'Portfolio'
    title = site.get('title') or name
    desc = site.get('description') or ''
    img = SITE + 'media/og.jpg'
    head = '\n'.join([
        f'<title>{e(title)}</title>',
        f'<meta name="description" content="{e(desc)}">',
        f'<link rel="canonical" href="{SITE}">',
        '<meta name="robots" content="index, follow, max-image-preview:large, max-video-preview:-1">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{SITE}">',
        f'<meta property="og:site_name" content="{e(name)}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{e(title)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(desc)}">',
        f'<meta name="twitter:image" content="{img}">',
    ])
    services = [t.strip() for t in (site.get('offer') or '').split('|')[1:] if t.strip()]
    person = {'@type': 'Person', '@id': SITE + '#me', 'name': name, 'url': SITE,
              'jobTitle': 'Motion Designer', 'description': desc,
              'knowsAbout': services, 'image': img,
              'sameAs': [site[k] for k in NETS if site.get(k, '').startswith('https://')]}
    if site.get('email'):
        person['email'] = 'mailto:' + site['email']
    ld = {'@context': 'https://schema.org', '@graph': [
        person,
        {'@type': 'WebSite', '@id': SITE + '#site', 'url': SITE, 'name': name, 'inLanguage': 'en', 'publisher': {'@id': SITE + '#me'}},
    ]}
    ldtxt = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>'
    out = []
    for t in tabs:
        out.append(f'<h2>{e(t["name"])}</h2>')
        g = None
        items = []
        for w in t['works']:
            if w['group'] != g:
                if items: out.append('<ul>' + ''.join(items) + '</ul>'); items = []
                g = w['group']
                if g: out.append(f'<h3>{e(g)}</h3>')
            link = w['link'] if re.match(r'^(https://|media/)', w['link']) else ''
            label = e(w['title']) + (f' — {e(w["desc"])}' if w['desc'] else '')
            items.append(f'<li><a href="{e(link)}">{label}</a></li>' if link else f'<li>{label}</li>')
        if items: out.append('<ul>' + ''.join(items) + '</ul>')
    works = '<noscript><div class="wrap">\n' + '\n'.join(out) + '\n</div></noscript>'
    s = open('index.html', encoding='utf-8').read()
    s = block(s, 'head', head + '\n' + ldtxt)
    s = block(s, 'works', works)
    open('index.html', 'w', encoding='utf-8').write(s)
    today = datetime.date.today().isoformat()
    open('sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{SITE}</loc><lastmod>{today}</lastmod></url>\n  <url><loc>{SITE}producer/</loc><lastmod>{today}</lastmod></url>\n  <url><loc>{SITE}services/</loc><lastmod>{today}</lastmod></url>\n  <url><loc>{SITE}saas/</loc><lastmod>{today}</lastmod></url>\n  <url><loc>{SITE}products/</loc><lastmod>{today}</lastmod></url>\n</urlset>\n')
    print('seo: %d tabs, %d works, %d links in sameAs' % (len(tabs), sum(len(t['works']) for t in tabs), len(person['sameAs'])))

if __name__ == '__main__':
    main()
