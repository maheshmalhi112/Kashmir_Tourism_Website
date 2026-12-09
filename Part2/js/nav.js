/* Mobile menu: button with aria-expanded, closes with Escape, resets on desktop width. Back-to-top button. */
export function initNav() {
  const toggle = document.querySelector('[data-menu]');
  const links = document.querySelector('[data-links]');
  if (toggle && links) {
    const setOpen = open => { links.classList.toggle('open', open); toggle.setAttribute('aria-expanded', String(open)); };
    toggle.addEventListener('click', () => setOpen(!links.classList.contains('open')));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && links.classList.contains('open')) { setOpen(false); toggle.focus(); }
    });
    window.matchMedia('(min-width: 1100px)').addEventListener('change', e => { if (e.matches) setOpen(false); });
  }
  const top = document.querySelector('[data-top]');
  if (top) {
    const update = () => { top.hidden = window.scrollY < 700; };
    window.addEventListener('scroll', update, { passive: true }); update();
    top.addEventListener('click', () => { window.scrollTo(0, 0); const s = document.querySelector('.skip'); if (s) s.focus(); });
  }
}
