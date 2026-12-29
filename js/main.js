// Mobile menu. Without JavaScript the links simply stay visible.
document.documentElement.classList.add('js');
const menu = document.getElementById('menu');
const nav = document.getElementById('nav');
const setOpen = (open) => {
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
};
menu.addEventListener('click', () => setOpen(!nav.classList.contains('open')));
nav.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); menu.focus(); }
});

// Year filter on the Photos page. Hidden until JavaScript is available.
const filter = document.querySelector('.filter');
if (filter) {
  filter.hidden = false;
  filter.addEventListener('click', (e) => {
    const button = e.target.closest('button');
    if (!button) return;
    for (const b of filter.children) b.setAttribute('aria-pressed', String(b === button));
    for (const a of document.querySelectorAll('.album')) a.hidden = Boolean(button.dataset.y) && a.dataset.y !== button.dataset.y;
  });
}
