/* Month finder: choose a month, see which destinations suit it. Used on Home and Seasonal Planning. */
import { getDestinations } from '../data.js';
import { el, pictureFor } from './dom.js';
export const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

export function initMonthFinder() {
  const root = document.querySelector('[data-month-finder]');
  if (!root) return;
  const bar = root.querySelector('[data-months]'), out = root.querySelector('[data-month-results]'), status = root.querySelector('[data-month-status]');
  let items = [], current = new Date().getMonth();
  const render = () => {
    const m = current + 1, fit = items.filter(d => d.months.includes(m));
    out.replaceChildren(...fit.map(d => {
      const a = el('a', { class: 'mini-card', href: 'destination-' + d.id + '.html' }, [
        pictureFor(d.image, d.alt, { sizes: '(min-width: 768px) 25vw, 50vw' }),
        el('span', { class: 'mini-body' }, [el('strong', {}, [d.name]), el('small', {}, [d.categoryLabel + ' · ' + d.duration])])]);
      return el('li', {}, [a]);
    }));
    status.textContent = fit.length
      ? fit.length + (fit.length === 1 ? ' place suits ' : ' places suit ') + MONTHS[current] + '.'
      : 'In ' + MONTHS[current] + ' most high places are hard to reach. Choose another month or ask locally.';
  };
  bar.replaceChildren(...MONTHS.map((name, i) => {
    const b = el('button', { type: 'button', class: 'chip', 'aria-pressed': String(i === current) }, [name.slice(0, 3), el('span', { class: 'sr-only' }, [name.slice(3)])]);
    b.addEventListener('click', () => { current = i; bar.querySelectorAll('.chip').forEach(o => o.setAttribute('aria-pressed', String(o === b))); render(); });
    return b;
  }));
  getDestinations().then(d => { items = d; render(); }).catch(() => { status.textContent = 'The month finder could not load. Try again later.'; });
}
