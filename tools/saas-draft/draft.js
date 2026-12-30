(() => {
  // visitors who asked for less motion or less data get still covers; the full video still opens on tap
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches || !!(navigator.connection && navigator.connection.saveData);
  const clips = [...document.querySelectorAll('.shot video')];
  const cover = (v) => { if (v.dataset.poster) { v.poster = v.dataset.poster; delete v.dataset.poster; } };
  const arm = (v) => { cover(v); if (v.dataset.src) { v.src = v.dataset.src; delete v.dataset.src; } };
  let watching = false;
  const seen = new Set();
  const sync = () => clips.forEach((v) => { if (!watching && !still && seen.has(v)) { arm(v); v.play().catch(() => {}); } else v.pause(); });
  if (still) clips.forEach((v) => { v.removeAttribute('autoplay'); v.pause(); });
  if ('IntersectionObserver' in window) {
    const near = new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { cover(x.target); near.unobserve(x.target); } }), { rootMargin: '800px 0px' });
    const on = new IntersectionObserver((es) => { es.forEach((x) => seen[x.isIntersecting ? 'add' : 'delete'](x.target)); sync(); }, { threshold: 0.25 });
    clips.forEach((v) => { near.observe(v); on.observe(v); });
  } else clips.forEach(cover);

  const dlg = document.getElementById('viewer'), stage = dlg.querySelector('.stage');
  const [name, line] = dlg.querySelectorAll('.vcap > *');
  document.querySelectorAll('[data-play]').forEach((a) => a.addEventListener('click', (ev) => {
    if (!dlg.showModal || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
    ev.preventDefault();
    const v = document.createElement('video');
    v.src = a.href; v.controls = v.autoplay = v.playsInline = true;
    v.poster = '../saas/clips/' + a.closest('.work').id + '.webp';
    stage.replaceChildren(v);
    name.textContent = a.dataset.title;
    line.textContent = [a.dataset.line, a.dataset.by].filter(Boolean).join(' ');
    watching = true; sync();
    dlg.showModal();
    v.play().catch(() => {});
  }));
  dlg.addEventListener('close', () => { stage.replaceChildren(); watching = false; sync(); });
  dlg.addEventListener('click', (ev) => { if (ev.target === dlg || ev.target.closest('.close')) dlg.close(); });

  // The link field: puts the product link into a ready message. Nothing is stored or sent by the page itself
  const MAIL = document.body.dataset.mail;
  const note = (link) => `Hi Eugene,\n\nProduct link: ${link}\nWhat the video is for: \nLaunch date: \n`;
  document.querySelectorAll('.ask').forEach((f) => {
    const field = f.querySelector('input'), alt = f.querySelector('.alt'), first = alt.innerHTML;
    f.addEventListener('submit', (ev) => {
      ev.preventDefault();
      location.href = `mailto:${MAIL}?subject=${encodeURIComponent('SaaS video')}&body=${encodeURIComponent(note(field.value.trim()))}`;
      alt.innerHTML = `Your email app should open now. If it doesn't, write to <button type="button">${MAIL}</button>`;
      const b = alt.querySelector('button');
      b.addEventListener('click', async () => {
        try { await navigator.clipboard.writeText(MAIL); b.textContent = 'Address copied'; }
        catch { getSelection().selectAllChildren(b); }
        setTimeout(() => { b.textContent = MAIL; }, 2000);
      });
    });
    field.addEventListener('input', () => { if (alt.querySelector('button')) alt.innerHTML = first; });
    f.addEventListener('click', (ev) => {
      const a = ev.target.closest('[data-chat]');
      if (a) a.href = `${a.dataset.chat}?text=${encodeURIComponent(note(field.value.trim()))}`;
    });
  });

  // Headline: the pink word breaks into pixels and comes back as the next one (same effect as on the main page)
  const roll = document.querySelector('.roll'), flip = roll.querySelector('.flip'), cv = roll.querySelector('.px');
  const words = roll.dataset.words.split('|'), ctx = cv.getContext('2d');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const big = document.createElement('canvas'), tiny = document.createElement('canvas');
  const bctx = big.getContext('2d'), tctx = tiny.getContext('2d');
  const frame = (word, block) => {
    const r = cv.getBoundingClientRect(), f = flip.getBoundingClientRect(), cs = getComputedStyle(flip);
    const dpr = Math.min(2, devicePixelRatio || 1), size = parseFloat(cs.fontSize) * dpr;
    const W = Math.max(1, Math.round(r.width * dpr)), H = Math.max(1, Math.round(r.height * dpr));
    cv.width = big.width = W; cv.height = big.height = H;
    bctx.font = `${cs.fontWeight} ${size}px ${cs.fontFamily}`;
    bctx.fillStyle = cs.color; bctx.textAlign = 'center'; bctx.textBaseline = 'alphabetic';
    const m = bctx.measureText(word), asc = m.fontBoundingBoxAscent || size * 0.8, desc = m.fontBoundingBoxDescent || size * 0.2;
    bctx.fillText(word, W / 2, (f.top - r.top) * dpr + (f.height * dpr - asc - desc) / 2 + asc);
    tiny.width = Math.max(1, Math.round(W / (block * dpr))); tiny.height = Math.max(1, Math.round(H / (block * dpr)));
    tctx.drawImage(big, 0, 0, tiny.width, tiny.height);
    ctx.imageSmoothingEnabled = false;
    ctx.drawImage(tiny, 0, 0, W, H);
  };
  const swap = (next) => {
    const cur = flip.textContent, steps = [3, 6, 10, 15, 22];
    const seq = [...steps.map((b) => [cur, b]), ...steps.slice().reverse().map((b) => [next, b])];
    const done = () => { flip.textContent = next; flip.style.opacity = ''; cv.style.opacity = '0'; };
    let k = 0;
    (function tick() {
      if (k === seq.length) return done();
      try { frame(...seq[k++]); } catch { return done(); }
      cv.style.opacity = '1'; flip.style.opacity = '0';
      setTimeout(tick, 50);
    })();
  };
  let n = 0;
  setInterval(() => {
    if (document.hidden || calm.matches || watching || roll.getBoundingClientRect().bottom < 0) return;
    n = (n + 1) % words.length;
    swap(words[n]);
  }, 2400);
})();
