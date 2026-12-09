/* Destination detail page: save button, gallery lightbox (native dialog), related places. */
import { getDestinations } from '../data.js';
import { el, pictureFor } from '../lib/dom.js';
import { saveButton } from '../trip.js';

export function init() {
  const id = document.body.dataset.id;
  const slot = document.querySelector('[data-save-slot]');
  const name = document.querySelector('[data-name]')?.textContent || id;
  if (slot) slot.append(saveButton(id, name, 'big'));

  // Lightbox
  const dlg = document.querySelector('[data-lightbox]'), thumbs = [...document.querySelectorAll('[data-thumb]')];
  if (dlg && thumbs.length) {
    const img = dlg.querySelector('[data-lb-img]'), cap = dlg.querySelector('[data-lb-cap]'); let index = 0, opener = null;
    const show = i => {
      index = (i + thumbs.length) % thumbs.length; const t = thumbs[index];
      img.src = t.dataset.large; img.alt = t.dataset.alt; cap.textContent = 'Photo ' + (index + 1) + ' of ' + thumbs.length + '. ' + t.dataset.alt;
    };
    thumbs.forEach((t, i) => t.addEventListener('click', () => { opener = t; show(i); dlg.showModal(); }));
    dlg.querySelector('[data-lb-prev]').addEventListener('click', () => show(index - 1));
    dlg.querySelector('[data-lb-next]').addEventListener('click', () => show(index + 1));
    dlg.querySelector('[data-lb-close]').addEventListener('click', () => dlg.close());
    dlg.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') show(index - 1); if (e.key === 'ArrowRight') show(index + 1); });
    dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', () => { if (opener) opener.focus(); });
  }

  // Related places (same category first)
  const rel = document.querySelector('[data-related]');
  if (rel) getDestinations().then(all => {
    const me = all.find(d => d.id === id); if (!me) return;
    const others = all.filter(d => d.id !== id).sort((a, b) => (b.category === me.category) - (a.category === me.category)).slice(0, 3);
    rel.replaceChildren(...others.map(d => el('li', {}, [el('a', { class: 'mini-card', href: 'destination-' + d.id + '.html' }, [
      pictureFor(d.image, d.alt, { sizes: '(min-width: 768px) 30vw, 100vw' }),
      el('span', { class: 'mini-body' }, [el('strong', {}, [d.name]), el('small', {}, [d.categoryLabel + ' · ' + d.duration])])])])));
  }).catch(() => {});
}
