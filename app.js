// Portfolio site. All content comes from works.txt — you never need to edit this file.
{
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const slug = (s) => s.toLowerCase().replace(/[^a-z0-9а-яё]+/gi, '-').replace(/^-+|-+$/g, '') || 'tab';
  // Only web links and files from this site are allowed (no javascript: etc.)
  const safe = (u) => (/^https?:\/\//i.test(u) || (u && !/^[a-z][a-z0-9+.-]*:/i.test(u) && !u.startsWith('//'))) ? u : '';

  // A client page in its own folder (site/name/) sets window.ROOT = '../' so files load from the main site
  const ROOT = window.ROOT || '';
  const local = (u) => (u && ROOT && !/^(https?:)?\/\//i.test(u) && !u.startsWith('/')) ? ROOT + u : u;

  // media/manifest.json (made by tools/web-media.sh): each file's size and its light version for the grid
  let MAN = {};
  const manLink = document.querySelector('link[rel="preload"][href*="manifest.json"]');
  const manifest = fetch(manLink ? manLink.href : ROOT + 'media/manifest.json').then((r) => (r.ok ? r.json() : {})).catch(() => ({}));
  const info = (u) => MAN[u && ROOT && u.startsWith(ROOT) ? u.slice(ROOT.length) : u] || null;
  const light = (u) => { const m = info(u); return m && m.web ? local(m.web) : u; };

  function parse(text) {
    const site = {}, tabs = [];
    let cur = null;
    for (const raw of text.split(/\r?\n/)) {
      const line = raw.trim();
      // "## Name" inside a tab starts a block with its own heading
      const group = line.match(/^##\s+(.+)$/);
      if (group && cur && cur !== 'site') { cur.group = group[1].trim(); continue; }
      if (!line || line.startsWith('#')) continue;
      const head = line.match(/^\[(.+)\]$/);
      if (head) {
        const name = head[1].trim();
        if (name.toLowerCase() === 'site') cur = 'site';
        else { cur = { name, slug: slug(name), works: [] }; tabs.push(cur); }
        continue;
      }
      if (cur === 'site') {
        const i = line.indexOf(':');
        if (i > 0) site[line.slice(0, i).trim().toLowerCase()] = line.slice(i + 1).trim();
      } else if (cur) {
        const [title = '', link = '', desc = '', cover = '', size = ''] = line.split('|').map((s) => s.trim());
        if (title || link) cur.works.push({ title, link: local(safe(link)), desc, cover: local(safe(cover)), size: /^(big|big-r|half|mid|wide|quarter|full|tall)$/i.test(size) ? size.toLowerCase() : '', group: cur.group || '' });
      }
    }
    return { site, tabs };
  }

  function media(link) {
    let m;
    if ((m = link.match(/(?:youtube\.com\/(?:watch\?(?:.*&)?v=|shorts\/|embed\/|live\/)|youtu\.be\/)([\w-]{11})/))) {
      return { kind: 'youtube', id: m[1], vert: /\/shorts\//.test(link), thumb: `https://i.ytimg.com/vi/${m[1]}/hqdefault.jpg`,
        embed: `https://www.youtube-nocookie.com/embed/${m[1]}?autoplay=1&rel=0&playsinline=1` };
    }
    if ((m = link.match(/vimeo\.com\/(?:video\/)?(\d+)/))) {
      return { kind: 'vimeo', id: m[1], embed: `https://player.vimeo.com/video/${m[1]}?autoplay=1` };
    }
    if (/\.(jpe?g|png|webp|gif|avif)(\?|#|$)/i.test(link)) return { kind: 'image', src: link };
    if (/\.(mp4|webm|mov|m4v)(\?|#|$)/i.test(link)) return { kind: 'video', src: link };
    return { kind: link ? 'link' : 'none' };
  }

  // Muted, looping player that starts by itself (browsers only allow autoplay without sound)
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Mascot peeking in from the right edge of the site (mascot: on in works.txt)
  const MASCOT = '<svg viewBox="0 0 120 100"><g fill="#ff335f"><ellipse cx="30" cy="26" rx="12" ry="17" transform="rotate(-22 30 26)"/><ellipse cx="90" cy="26" rx="12" ry="17" transform="rotate(22 90 26)"/><path d="M12 100V60C12 30 34 16 60 16s48 14 48 44v40z"/></g><g fill="#ffb3c3"><ellipse cx="31" cy="27" rx="5" ry="9" transform="rotate(-22 31 27)"/><ellipse cx="89" cy="27" rx="5" ry="9" transform="rotate(22 89 27)"/></g><g class="eyes"><ellipse cx="44" cy="56" rx="11" ry="13" fill="#fff"/><ellipse cx="76" cy="56" rx="11" ry="13" fill="#fff"/><g class="pupil"><circle cx="44" cy="58" r="7" fill="#1a1a1a"/><circle cx="46.5" cy="55" r="2.4" fill="#fff"/></g><g class="pupil"><circle cx="76" cy="58" r="7" fill="#1a1a1a"/><circle cx="78.5" cy="55" r="2.4" fill="#fff"/></g></g><g fill="#ff8fa8"><ellipse cx="33" cy="69" rx="6" ry="3.5"/><ellipse cx="87" cy="69" rx="6" ry="3.5"/></g><path d="M54 71q3 4 6 0q3 4 6 0" fill="none" stroke="#1a1a1a" stroke-width="2.4" stroke-linecap="round"/><g fill="#ff335f" stroke="#d81c47" stroke-width="1.5"><ellipse cx="16" cy="72" rx="10" ry="6.5"/><ellipse cx="104" cy="72" rx="10" ry="6.5"/></g><path d="M13 67v5M19 67v5M101 67v5M107 67v5" stroke="#d81c47" stroke-width="1.5" stroke-linecap="round"/></svg>';
  function addMascot() {
    const box = document.createElement('div');
    box.className = 'edge';
    box.setAttribute('aria-hidden', 'true');
    box.innerHTML = `<div class="edge-in"><div class="edge-m">${MASCOT}</div></div>`;
    document.body.append(box);
    if (calm) return;
    const svg = box.querySelector('svg');
    const pupils = box.querySelectorAll('.pupil');
    let raf = 0;
    addEventListener('pointermove', (e) => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = 0;
        const r = svg.getBoundingClientRect();
        const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
        const d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 160) * 3.5;
        // the mascot is turned on its side, so screen directions are turned back for the eyes
        pupils.forEach((p) => p.setAttribute('transform', `translate(${(-dy / d * k).toFixed(2)} ${(dx / d * k).toFixed(2)})`));
      });
    }, { passive: true });
  }

  function liveSrc(md) {
    if (md.kind === 'vimeo') return `https://player.vimeo.com/video/${md.id}?autoplay=1&muted=1&loop=1&title=0&byline=0&portrait=0&dnt=1`;
    if (md.kind === 'youtube') return `https://www.youtube-nocookie.com/embed/${md.id}?autoplay=1&mute=1&loop=1&playlist=${md.id}&rel=0&playsinline=1&modestbranding=1`;
    return '';
  }
  function live(md, title) {
    return `<iframe src="${esc(liveSrc(md))}" title="${esc(title)}" allow="autoplay; fullscreen; picture-in-picture; encrypted-media" allowfullscreen loading="lazy"></iframe>`;
  }

  function art(title) {
    return `<div class="art"><span>${esc(title)}</span></div>`;
  }

  let DATA = null;
  const grid = $('grid'), tabsEl = $('tabs');

  // a tab named Social Media, Reels, Shorts, Vertical or TikTok shows its works as a row of tall 9:16 cards, unless the works have sizes of their own
  const isTall = (tab) => /reel|short|vertical|tiktok|social|рилс|вертик/i.test(tab.name) && !tab.works.some((w) => w.size);
  let tall = false;

  function card(w, i) {
    const md = media(w.link);
    // size from the 5th field of the line: big, big-r (big on the right), half, quarter, full or tall (a vertical video)
    // the card gets its shape from the manifest at once, so nothing jumps when the video loads later
    const mi = md.kind === 'video' || md.kind === 'image' ? info(md.src) : null;
    const vert = md.vert || w.size === 'tall' || !!(mi && md.kind === 'video' && mi.h > mi.w) || (w.size === 'quarter' && md.kind === 'image' && !!mi);
    const cls = tall ? 'card' : ['card', w.size === 'tall' ? '' : w.size, vert ? 'vert' : ''].filter(Boolean).join(' ');
    const st = !tall && mi && (vert || (w.size === 'full' && mi.w > mi.h * 1.9)) ? ` style="--ar:${mi.w} / ${mi.h}"` : '';
    let inner = '';
    const cover = w.cover || (md.kind === 'image' ? md.src : md.thumb || '');
    // a video loads nothing until its card comes near the screen (see show)
    if (md.kind === 'video') inner = `<video data-src="${esc(light(md.src))}"${w.cover ? ` data-poster="${esc(light(w.cover))}"` : ''} muted loop playsinline preload="none" data-auto></video>`;
    else if (cover) inner = `<img src="${esc(light(cover))}" alt="${esc(w.title || '')}" loading="lazy" decoding="async" data-fallback>`;
    else inner = art(w.title || 'Work');
    const play = ['youtube', 'vimeo', 'video'].includes(md.kind) ? '' : '';
    const tag = md.kind === 'link' ? '<span class="tag">↗</span>' : '';
    const cap = `<div class="cap"><h3>${esc(w.title)}</h3>${w.desc ? `<p>${esc(w.desc)}</p>` : ''}</div>`;
    const body = `<div class="media" data-title="${esc(w.title || 'Work')}"${md.kind === 'vimeo' && !w.cover ? ` data-vimeo="${md.id}"` : ''}>${inner}${play}${tag}</div>${cap}`;
    if (i === 0 && !tall && !md.vert && !calm && (md.kind === 'youtube' || md.kind === 'vimeo')) {
      return `<div class="${cls} live"${st}><div class="media">${live(md, w.title)}</div>${cap}</div>`;
    }
    if (md.kind === 'link') return `<a class="${cls}"${st} href="${esc(w.link)}" target="_blank" rel="noopener">${body}</a>`;
    if (md.kind === 'none') return `<div class="${cls}"${st}>${body}</div>`;
    return `<button class="${cls}"${st} type="button" data-i="${i}">${body}</button>`;
  }

  // Old tab links keep working after tabs were merged
  const ALIAS = { 'animation-for-business': '3d-animation', 'automotive': '3d-animation', 'saas-animation': 'motion-design', 'editing': 'reels-editing', 'video-editing': 'reels-editing' };
  function show(slugName) {
    if (!DATA || !DATA.tabs.length) return;
    slugName = ALIAS[slugName] || slugName;
    const tab = DATA.tabs.find((t) => t.slug === slugName) || DATA.tabs[0];
    for (const b of tabsEl.querySelectorAll('.tab')) b.setAttribute('aria-selected', String(b.dataset.slug === tab.slug));
    moveInd();
    tall = isTall(tab);
    grid.classList.toggle('tall', tall);
    grid.innerHTML = tab.works.length
      ? tab.works.map((w, i) => (w.group && w.group !== (tab.works[i - 1] || {}).group ? `<h2 class="group"><span>${esc(w.group)}</span></h2>` : '') + card(w, i)).join('')
      : '<p class="empty">New work is coming soon.</p>';
    grid.dataset.tab = tab.slug;
    wire(tab);
  }

  // the dark pill slides under the open tab
  function moveInd() {
    let ind = tabsEl.querySelector('.tab-ind');
    if (!ind) { ind = document.createElement('span'); ind.className = 'tab-ind'; ind.setAttribute('aria-hidden', 'true'); tabsEl.prepend(ind); }
    const a = tabsEl.querySelector('.tab[aria-selected=true]');
    if (!a) { ind.style.opacity = 0; return; }
    ind.style.opacity = 1;
    ind.style.width = a.offsetWidth + 'px';
    ind.style.transform = `translateX(${a.offsetLeft}px)`;
    const r = tabsEl.getBoundingClientRect(), b = a.getBoundingClientRect();
    if (b.left < r.left || b.right > r.right) tabsEl.scrollTo({ left: a.offsetLeft - 16, behavior: calm ? 'auto' : 'smooth' });
  }
  addEventListener('resize', () => moveInd());
  if (document.fonts) document.fonts.ready.then(() => moveInd());

  function wire(tab) {
    for (const img of grid.querySelectorAll('img[data-fallback]')) {
      const swap = () => { if (img.isConnected) img.outerHTML = art(img.parentElement.dataset.title); };
      img.addEventListener('error', swap, { once: true });
      // YouTube answers a missing or private video with a small grey 120px placeholder
      img.addEventListener('load', () => { if (img.naturalWidth <= 120) swap(); });
    }
    for (const el of grid.querySelectorAll('[data-vimeo]')) {
      fetch(`https://vimeo.com/api/oembed.json?url=https://vimeo.com/${el.dataset.vimeo}&width=960`)
        .then((r) => r.json())
        .then((j) => { if (j.thumbnail_url) el.firstElementChild.outerHTML = `<img src="${esc(j.thumbnail_url)}" alt="" loading="lazy">`; })
        .catch(() => {});
    }
    const vids = grid.querySelectorAll('video[data-auto]');
    // an uploaded mp4 that is taller than wide gets a tall card
    vids.forEach((v) => v.addEventListener('loadedmetadata', () => {
      const c = v.closest('.card');
      if (!tall && (v.videoHeight > v.videoWidth || c.classList.contains('vert'))) { c.classList.add('vert'); c.style.setProperty('--ar', `${v.videoWidth} / ${v.videoHeight}`); }
      // a very wide banner in a big card is shown whole, not cropped
      if (/\bbig/.test(c.className) && v.videoWidth > v.videoHeight * 1.9) c.classList.add('fit');
    }, { once: true }));
    // load a video (cover first) only when its card is near the screen; play it while it is on screen
    const arm = (v) => { if (v.dataset.src && !v.getAttribute('src')) { if (v.dataset.poster) v.poster = v.dataset.poster; v.preload = 'metadata'; v.src = v.dataset.src; } };
    if ('IntersectionObserver' in window) {
      const near = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { arm(e.target); near.unobserve(e.target); } }), { rootMargin: '500px 0px' });
      vids.forEach((v) => near.observe(v));
    } else vids.forEach(arm);
    if (vids.length && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
      const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { arm(e.target); e.target.play().catch(() => {}); } else e.target.pause(); }), { threshold: 0.3 });
      vids.forEach((v) => io.observe(v));
    }
    for (const b of grid.querySelectorAll('button.card')) b.addEventListener('click', () => open(tab.works[+b.dataset.i]));
    // works slide up softly as they scroll into view
    if (!calm && 'IntersectionObserver' in window) {
      const items = grid.querySelectorAll('.card, .group');
      const ro = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); } }), { threshold: 0.12 });
      items.forEach((el, i) => { el.classList.add('rv'); el.style.transitionDelay = (i % 3) * 80 + 'ms'; ro.observe(el); });
    }
  }

  const dlg = $('viewer'), stage = $('stage');
  function open(w) {
    const md = media(w.link);
    stage.style.maxHeight = '';
    stage.className = 'stage' + (md.vert ? ' vert' : '') + (md.kind === 'image' ? ' free' : '');
    if (md.kind === 'youtube' || md.kind === 'vimeo') {
      stage.innerHTML = `<iframe src="${esc(md.embed)}" title="${esc(w.title)}" allow="autoplay; fullscreen; picture-in-picture; encrypted-media" allowfullscreen></iframe>`;
    } else if (md.kind === 'video') {
      stage.innerHTML = `<video src="${esc(md.src)}" controls autoplay playsinline></video>`;
      stage.firstElementChild.addEventListener('loadedmetadata', (e) => { const v = e.target; if (v.videoHeight > v.videoWidth) { stage.classList.add('vert'); if (v.videoHeight < 900) stage.style.maxHeight = `min(80vh, ${Math.round(v.videoHeight * 1.15)}px)`; } }, { once: true });
    } else {
      stage.innerHTML = `<img src="${esc(md.src)}" alt="${esc(w.title)}">`;
    }
    $('v-title').textContent = w.title;
    $('v-desc').textContent = w.desc;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
  }
  function closeViewer() { stage.innerHTML = ''; if (dlg.open) dlg.close(); }
  // No close button: a tap anywhere outside the video closes the window, so does Esc and a swipe down
  dlg.addEventListener('click', (e) => { if (!e.target.closest('.stage, a')) closeViewer(); });
  let y0 = null;
  dlg.addEventListener('touchstart', (e) => { y0 = e.touches.length === 1 ? e.touches[0].clientY : null; }, { passive: true });
  dlg.addEventListener('touchend', (e) => { if (y0 !== null && e.changedTouches[0].clientY - y0 > 80) closeViewer(); y0 = null; });
  dlg.addEventListener('close', () => { stage.innerHTML = ''; });

  function reel(link) {
    const box = $('reel');
    const md = media(link || '');
    if (!['youtube', 'vimeo', 'video'].includes(md.kind)) { box.hidden = true; return; }
    box.hidden = false;
    const label = '<span class="reel-label">Showreel</span>';
    if (md.kind === 'video') {
      box.innerHTML = `<div class="reel-frame"><video src="${esc(link)}" controls muted autoplay loop playsinline></video></div>`;
      return;
    }
    if (!calm) {
      box.innerHTML = `<div class="reel-frame">${live(md, 'Showreel')}</div>`;
      return;
    }
    const thumb = md.thumb ? `<img src="${esc(md.thumb.replace('hqdefault', 'maxresdefault'))}" alt="" data-hq="${esc(md.thumb)}">` : '<div class="art"></div>';
    box.innerHTML = `<button class="reel-frame" type="button" aria-label="Play showreel">${thumb}<span class="reel-play" aria-hidden="true"></span>${label}</button>`;
    const img = box.querySelector('img');
    if (img) img.addEventListener('error', () => {
      if (img.dataset.hq && img.src !== img.dataset.hq) { img.src = img.dataset.hq; img.dataset.hq = ''; }
      else img.outerHTML = '<div class="art"></div>';
    });
    // YouTube gives a grey 120px placeholder when there is no HD frame
    if (img) img.addEventListener('load', () => {
      if (img.naturalWidth > 120) return;
      if (img.dataset.hq) { img.src = img.dataset.hq; img.dataset.hq = ''; } else img.outerHTML = '<div class="art"></div>';
    });
    if (md.kind === 'vimeo') {
      fetch(`https://vimeo.com/api/oembed.json?url=https://vimeo.com/${md.id}&width=1280`).then((r) => r.json())
        .then((j) => { if (j.thumbnail_url) box.querySelector('.art').outerHTML = `<img src="${esc(j.thumbnail_url)}" alt="">`; }).catch(() => {});
    }
    box.querySelector('button').addEventListener('click', () => {
      box.innerHTML = `<div class="reel-frame"><iframe src="${esc(md.embed)}" title="Showreel" allow="autoplay; fullscreen; picture-in-picture; encrypted-media" allowfullscreen></iframe></div>`;
    }, { once: true });
  }

  function render(data) {
    DATA = data;
    const s = data.site;
    const name = s.name || 'Portfolio';
    document.title = s.title || (s.role ? `${name} — ${s.role.replace(/\*/g, '')}` : name);
    // The big heading says what you do; your name stays in the top-left corner
    // Words between *stars* in the heading are shown in pink
    // An empty role line means no big heading at all
    $('name').innerHTML = esc(s.role || '').replace(/\*([^*]+)\*/g, '<em>$1</em>');
    $('name').hidden = !s.role;
    document.querySelector('.intro').hidden = !s.role && !s.about && !safe(s.files || '');
    $('logo').textContent = name;
    $('role').hidden = true;
    $('about').innerHTML = esc(s.about || '').replace(/\*([^*]+)\*/g, '<em>$1</em>');
    $('about').hidden = !s.about;
    // "files: link" in [site]: a clear button to all source files (for example a Google Drive folder)
    let fl = document.getElementById('files');
    if (!fl) { fl = document.createElement('p'); fl.id = 'files'; fl.className = 'files'; $('about').after(fl); }
    const fu = safe(s.files || '');
    fl.hidden = !fu;
    fl.innerHTML = fu ? `<a class="files-btn" href="${esc(fu)}" target="_blank" rel="noopener">${esc(s.files_label || 'All source files')}</a>` : '';
    offer(s);
    if (/^(on|yes|true|1)$/i.test(s.mascot || '') && !document.querySelector('.edge')) addMascot();
    reel(local(s.showreel || ""));
    $('copy').textContent = `© ${new Date().getFullYear()} ${name}`;

    if (s.email) {
      $('mail').innerHTML = `<a href="mailto:${esc(s.email)}">${esc(s.email)}</a>`;
      $('hire').href = '#contact';
    } else {
      $('mail').textContent = '';
    }
    const nets = [['instagram', 'Instagram'], ['linkedin', 'LinkedIn'], ['contra', 'Contra'], ['upwork', 'Upwork'], ['behance', 'Behance'], ['vimeo', 'Vimeo'], ['youtube', 'YouTube'], ['x', 'X'], ['telegram', 'Telegram'], ['whatsapp', 'WhatsApp'], ['artstation', 'ArtStation']];
    $('links').innerHTML = nets.filter(([k]) => safe(s[k] || ''))
      .map(([k, label]) => `<a href="${esc(s[k])}" target="_blank" rel="noopener">${label}</a>`).join('');

    // a tab with no works yet stays off the page; with one tab left the tab bar is hidden too
    document.querySelector('.tabs').hidden = data.tabs.length < 2;
    tabsEl.innerHTML = data.tabs.map((t) =>
      `<button class="tab" role="tab" type="button" data-slug="${esc(t.slug)}" aria-selected="false">${esc(t.name)}</button>`).join('');
    for (const b of tabsEl.querySelectorAll('.tab')) {
      b.addEventListener('click', () => {
        if (location.hash.slice(1) !== b.dataset.slug) location.hash = b.dataset.slug; else show(b.dataset.slug);
      });
    }
    const start = location.hash.slice(1);
    show(start);
    // Opened from a link to a tab: jump straight to the works
    if (data.tabs.some((t) => t.slug === (ALIAS[start] || start))) requestAnimationFrame(() => document.querySelector('.tabs').scrollIntoView());
  }

  window.addEventListener('hashchange', () => {
    const h = location.hash.slice(1);
    if (DATA && DATA.tabs.some((t) => t.slug === (ALIAS[h] || h))) show(h);
  });

  const net = (f) => fetch(ROOT + f, { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(r.status); return r.text(); });
  // index.html starts fetching works.txt in <head>, so it arrives together with this script instead of after it
  const get = (f) => { const e = window.EARLY && window.EARLY[f]; if (!e) return net(f); delete window.EARLY[f]; return e.catch(() => net(f)); };

  // A personal page for one client: site/?for=acme reads clients/acme.txt
  // In that file a work can be just its title from works.txt, and a [Tab] with nothing under it brings the whole tab.
  function personal(main, mine) {
    const low = (s) => s.toLowerCase().trim();
    const all = main.tabs.flatMap((t) => t.works);
    const tabs = mine.tabs.map((t) => {
      const whole = main.tabs.find((m) => low(m.name) === low(t.name));
      if (!t.works.length && whole) return { ...t, works: whole.works.map((w) => ({ ...w })) };
      const works = t.works.map((w) => {
        if (w.link) return w;
        const hit = all.find((x) => low(x.title) === low(w.title)) || all.find((x) => low(x.title).startsWith(low(w.title))) || all.find((x) => low(x.title).includes(low(w.title)));
        return hit ? { ...hit, group: w.group, desc: w.desc || hit.desc, size: w.size || hit.size } : null;
      }).filter(Boolean);
      return { ...t, works };
    }).filter((t) => t.works.length);
    const site = { ...main.site, ...mine.site };
    if (site.client) site.about = site.note || `Hi *${site.client}*, here is the work I picked for you.`;
    if (/^#[0-9a-f]{3,8}$/i.test(site.accent || '')) document.documentElement.style.setProperty('--pink', site.accent);
    return { site, tabs: tabs.length ? tabs : main.tabs };
  }

  // A client page built for one person carries its name in index.html (window.FOR)
  const who = (window.FOR || new URLSearchParams(location.search).get('for') || '').toLowerCase();
  get('works.txt')
    .then(async (t) => {
      MAN = await manifest;
      const main = parse(t);
      if (!/^[a-z0-9][a-z0-9-]{0,60}$/.test(who)) {
        // "hide: Tab or block | ..." in [site]: kept in works.txt but not shown
        const hidden = (main.site.hide || '').split('|').map((x) => x.trim().toLowerCase()).filter(Boolean);
        main.tabs = main.tabs.filter((x) => !hidden.includes(x.name.toLowerCase()));
        for (const x of main.tabs) x.works = x.works.filter((w) => !hidden.includes(w.group.toLowerCase()));
        // "merge: Tab | Tab" in [site]: the works of the later tabs follow those of the first one, in one tab
        const [into, ...adds] = (main.site.merge || '').split('|').map((x) => x.trim().toLowerCase());
        const named = (n) => main.tabs.find((x) => x.name.toLowerCase() === n);
        const base = named(into);
        if (base) {
          const extra = adds.map(named).filter((x) => x && x !== base);
          base.works = [...base.works, ...extra.flatMap((x) => x.works)];
          main.tabs = main.tabs.filter((x) => !extra.includes(x));
        }
        // "elsewhere: page | Tab | Tab" in [site]: those tabs live on their own page, not on the main one
        const [page, ...names] = (main.site.elsewhere || '').split('|').map((x) => x.trim());
        if (page && /^[a-z0-9-]+$/.test(page) && names.length) {
          const off = main.tabs.filter((x) => names.some((n) => n.toLowerCase() === x.name.toLowerCase())).map((x) => x.slug);
          const h = decodeURIComponent(location.hash.slice(1));
          const hs = ({ 'ai-video': 'motion-design' })[h] || h;
          if (off.includes(hs)) { location.replace(page + '/#' + hs); return; }
          main.tabs = main.tabs.filter((x) => !off.includes(x.slug));
        }
        return render(main);
      }
      try {
        const data = personal(main, parse(await get(`clients/${who}.txt`)));
        render(data);
        if (data.site.client) document.title = `${data.site.name || 'Portfolio'} — for ${data.site.client}`;
      } catch { render(main); }
    })
    .catch(() => { grid.innerHTML = '<p class="empty">Could not load works.txt.</p>'; });
}

// Tab bar has no background at rest; it gets a soft backdrop only once it sticks to the top while scrolling
(() => {
  const bar = document.querySelector('.tabs');
  if (!bar) return;
  const check = () => bar.classList.toggle('stuck', bar.getBoundingClientRect().top <= 0.5 && window.scrollY > 0);
  window.addEventListener('scroll', check, { passive: true });
  window.addEventListener('resize', check);
  check();
})();

// "offer:" in works.txt: a line above the tabs whose last word changes through a pixel transition
function offer(s) {
  const box = document.getElementById('offer');
  if (!box) return;
  // "offer: lead | word | word": the lead stays put (it can be empty), the words roll
  const parts = (s.client ? '' : s.offer || '').split('|').map((x) => x.trim());
  const lead = parts[0] || '', words = parts.slice(1).filter(Boolean);
  box.hidden = !words.length;
  if (box.hidden) return;
  const e = (t) => t.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  // with no big heading above, this line is the page's h1
  const tag = document.getElementById('name') && !document.getElementById('name').hidden ? 'p' : 'h1';
  box.innerHTML = `<${tag} class="offer-line"><span class="sr">${e((lead ? lead + ' ' : '') + words.join(', '))}</span><span aria-hidden="true">${lead ? `<span class="offer-lead">${e(lead)}</span> ` : ''}<span class="roll"><span class="flip">${e(words[0])}</span><canvas class="px"></canvas></span></span></${tag}>`;
  const roll = box.querySelector('.roll'), flip = box.querySelector('.flip'), cv = box.querySelector('.px');
  const ctx = cv.getContext ? cv.getContext('2d') : null;
  const still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const off = document.createElement('canvas'), tiny = document.createElement('canvas');
  const octx = ctx && off.getContext('2d'), tctx = ctx && tiny.getContext('2d');

  // the word is big, but the longest one always fits on one line
  const fitSize = () => {
    if (!octx) return;
    roll.style.fontSize = '';
    const cs = getComputedStyle(flip), b = parseFloat(getComputedStyle(roll).fontSize);
    octx.font = `${cs.fontWeight} ${b}px ${cs.fontFamily}`;
    if ('letterSpacing' in octx) octx.letterSpacing = cs.letterSpacing;
    const widest = Math.max(...words.map((w) => octx.measureText(w).width));
    const room = roll.clientWidth * 0.96;
    if (widest > room && room > 0) roll.style.fontSize = (b * room / widest) + 'px';
  };
  fitSize();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitSize);
  window.addEventListener('resize', fitSize);

  // draws the word on the canvas in blocks of the given size (1 = sharp)
  const frame = (word, block) => {
    const r = cv.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
    const W = Math.max(1, Math.round(r.width * dpr)), H = Math.max(1, Math.round(r.height * dpr));
    if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
    off.width = W; off.height = H;
    const cs = getComputedStyle(flip), fr = flip.getBoundingClientRect();
    octx.font = `${cs.fontWeight} ${parseFloat(cs.fontSize) * dpr}px ${cs.fontFamily}`;
    if ('letterSpacing' in octx) octx.letterSpacing = (parseFloat(cs.letterSpacing) || 0) * dpr + 'px';
    octx.fillStyle = cs.color; octx.textAlign = 'center'; octx.textBaseline = 'alphabetic';
    const m = octx.measureText(word);
    const asc = m.fontBoundingBoxAscent || parseFloat(cs.fontSize) * dpr * 0.8;
    const desc = m.fontBoundingBoxDescent || parseFloat(cs.fontSize) * dpr * 0.2;
    const y = (fr.top - r.top) * dpr + (fr.height * dpr - (asc + desc)) / 2 + asc;
    octx.fillText(word, W / 2, y);
    ctx.clearRect(0, 0, W, H);
    if (block <= 1) { ctx.drawImage(off, 0, 0); return; }
    const bw = Math.max(1, Math.round(W / (block * dpr))), bh = Math.max(1, Math.round(H / (block * dpr)));
    tiny.width = bw; tiny.height = bh;
    tctx.imageSmoothingEnabled = true;
    tctx.drawImage(off, 0, 0, bw, bh);
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(tiny, 0, 0, bw, bh, 0, 0, W, H);
  };

  const steps = [3, 6, 10, 15, 22];
  const swap = (next) => {
    if (still || !ctx) { flip.textContent = next; return; }
    const cur = flip.textContent;
    const seq = [...steps.map((b) => [cur, b]), ...steps.slice().reverse().map((b) => [next, b])];
    let k = 0;
    const tick = () => {
      const [w, b] = seq[k++];
      try { frame(w, b); } catch (err) { flip.textContent = next; flip.style.opacity = ''; cv.style.opacity = '0'; return; }
      if (k === 1) { cv.style.opacity = '1'; flip.style.opacity = '0'; }
      if (k < seq.length) setTimeout(tick, 50);
      else { flip.textContent = next; flip.style.opacity = ''; cv.style.opacity = '0'; }
    };
    tick();
  };

  let i = 0;
  clearInterval(offer.timer);
  if (words.length < 2) return;
  offer.timer = setInterval(() => {
    if (document.hidden) return;
    i = (i + 1) % words.length;
    swap(words[i]);
  }, 2200);
}
