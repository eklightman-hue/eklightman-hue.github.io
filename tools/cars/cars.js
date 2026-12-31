(() => {
  // the viewer takes the shape of the work; saas.js puts the video in, this puts the pictures in
  const dlg = document.getElementById('viewer'), stage = dlg.querySelector('.stage');
  const [name, line] = dlg.querySelectorAll('.vcap > *');
  const shape = (a) => dlg.style.setProperty('--r', a.dataset.ratio);
  document.querySelectorAll('[data-play]').forEach((a) => a.addEventListener('click', () => shape(a), true));
  document.querySelectorAll('[data-pic]').forEach((a) => a.addEventListener('click', (ev) => {
    if (!dlg.showModal || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
    ev.preventDefault();
    const im = document.createElement('img');
    im.alt = a.querySelector('img').alt; im.src = a.href;
    shape(a); stage.replaceChildren(im);
    name.textContent = a.dataset.title; line.textContent = a.dataset.line;
    dlg.showModal();
  }));
})();
