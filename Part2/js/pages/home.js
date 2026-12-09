/* Home: hero slider (7 places, pause control, no autoplay with reduced motion), hero search, month finder. */
import { initMonthFinder } from '../lib/months.js';

function initSlider() {
  const root = document.querySelector('[data-slider]'); if (!root) return;
  const slides = [...root.querySelectorAll('[data-slide]')], dots = [...document.querySelectorAll('[data-dot]')], cap = document.querySelector('[data-cap]'), btn = document.querySelector('[data-slider-toggle]');
  if (slides.length < 2) return;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let i = 0, timer = null, playing = !reduce;
  const show = n => {
    i = (n + slides.length) % slides.length;
    slides.forEach((s, k) => { s.classList.toggle('on', k === i); });
    dots.forEach((d, k) => d.setAttribute('aria-current', k === i ? 'true' : 'false'));
    const s = slides[i]; cap.textContent = s.dataset.name; cap.href = s.dataset.href;
    cap.setAttribute('aria-label', 'Read about ' + s.dataset.name);
  };
  const stop = () => { clearInterval(timer); timer = null; };
  const start = () => { stop(); timer = setInterval(() => show(i + 1), 6000); };
  const sync = () => { btn.textContent = playing ? 'Pause slideshow' : 'Play slideshow'; btn.setAttribute('aria-pressed', playing ? 'false' : 'true'); playing ? start() : stop(); };
  dots.forEach((d, k) => d.addEventListener('click', () => { show(k); }));
  btn.addEventListener('click', () => { playing = !playing; sync(); });
  root.closest('.hero').addEventListener('focusin', stop);
  root.closest('.hero').addEventListener('focusout', () => { if (playing) start(); });
  document.querySelector('[data-slider-bar]').hidden = false;
  show(0); sync();
}

export function init() {
  initSlider();
  const form = document.querySelector('[data-hero-search]');
  if (form) form.addEventListener('submit', e => {
    e.preventDefault();
    const q = form.elements.q.value.trim();
    window.location.href = 'destinations.html' + (q ? '?q=' + encodeURIComponent(q) : '');
  });
  initMonthFinder();
}
