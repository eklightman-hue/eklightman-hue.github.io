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
    v.poster = 'clips/' + a.closest('.work').id + '.webp';
    stage.replaceChildren(v);
    name.textContent = a.dataset.title;
    line.textContent = [a.dataset.line, a.dataset.by].filter(Boolean).join(' ');
    watching = true; sync();
    dlg.showModal();
    v.play().catch(() => {});
  }));
  dlg.addEventListener('close', () => { stage.replaceChildren(); watching = false; sync(); });
  dlg.addEventListener('click', (ev) => { if (ev.target === dlg || ev.target.closest('.close')) dlg.close(); });

  const copy = document.querySelector('[data-copy]'), note = copy.querySelector('small');
  copy.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(copy.dataset.copy); note.textContent = 'Copied'; }
    catch { getSelection().selectAllChildren(copy.firstElementChild); note.textContent = 'Selected'; }
    setTimeout(() => { note.textContent = 'Copy'; }, 2000);
  });
})();
