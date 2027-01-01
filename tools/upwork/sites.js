// Links to one work, like /saas/#multiplier: open its tab, scroll to it, keep the address
(() => {
  const at = window.AT, grid = document.getElementById('grid');
  let want = '';
  const go = () => {
    const w = at[want];
    if (!w || grid.dataset.tab !== w[0]) return;
    const card = [...grid.querySelectorAll('.card')].find((c) => (c.querySelector('h3') || {}).textContent === w[1]);
    if (!card) return;
    const id = want; want = '';
    setTimeout(() => { card.scrollIntoView({ block: 'center' }); history.replaceState(null, '', '#' + id); }, 80);
  };
  const ask = (h) => {
    if (!at[h]) return false;
    want = h;
    if (grid.dataset.tab === at[h][0]) go(); else location.replace('#' + at[h][0]);
    return true;
  };
  new MutationObserver(go).observe(grid, { childList: true, attributes: true, attributeFilter: ['data-tab'] });
  addEventListener('hashchange', () => ask(location.hash.slice(1)));
  ask(location.hash.slice(1));
})();
