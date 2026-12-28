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
