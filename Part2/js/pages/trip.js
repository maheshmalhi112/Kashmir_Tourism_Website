/* My Trip planner: saved places, month of travel, day-by-day plan (one place per day), packing list, copy / download / print. */
import { getDestinations } from '../data.js';
import { el, pictureFor, announce } from '../lib/dom.js';
import { MONTHS } from '../lib/months.js';
import * as trip from '../trip.js';

const PACK = {
  base: ['Valid ID and any permits or permission papers checked locally', 'Offline map and the contact details of your accommodation', 'Water bottle and snacks', 'Sun protection and a hat', 'Sturdy walking shoes', 'Power bank and charger', 'Personal medicines and a basic first-aid kit', 'A bag for your litter'],
  cold: ['Warm layers, hat and gloves', 'Waterproof jacket and warm socks', 'Check road and snow conditions before every leg'],
  mild: ['Light layers: evenings are cool at altitude', 'Waterproof jacket for sudden rain'],
  warm: ['Light clothes, plus a warm layer for evenings', 'Rain cover: summer afternoons can bring storms']
};
const season = m => (m === 12 || m <= 2) ? 'cold' : (m >= 6 && m <= 8) ? 'warm' : 'mild';

export function init() {
  const listEl = document.querySelector('[data-trip-list]'), emptyEl = document.querySelector('[data-trip-empty]'), planEl = document.querySelector('[data-plan]'), packEl = document.querySelector('[data-pack]');
  const form = document.querySelector('[data-trip-settings]'), tools = document.querySelector('[data-trip-tools]'), summary = document.querySelector('[data-trip-summary]');
  let all = [];
  const s = trip.getSettings();
  form.elements.month.value = s.month;

  const names = () => trip.getIds().map(id => all.find(d => d.id === id)).filter(Boolean);

  function plan() { return names().map((p, i) => ({ day: i + 1, places: [p] })); }
  function textVersion() {
    const st = trip.getSettings(), lines = ['MY TRIP – Discover Kashmir (student project, not official advice)', ''];
    lines.push('Month: ' + (st.month ? MONTHS[Number(st.month) - 1] : 'not chosen'), '');
    plan().forEach(p => { lines.push('Day ' + p.day + ': ' + p.places.map(x => x.name).join(', ')); p.places.forEach(x => { const n = st.notes[x.id]; if (n) lines.push('   - ' + x.name + ': ' + n); }); });
    lines.push('', 'Packing checklist:'); packList().forEach(i => lines.push('[ ] ' + i));
    lines.push('', 'Always confirm access, permits, roads and weather with official local sources before you travel.');
    return lines.join('\n');
  }
  function packList() {
    const m = Number(trip.getSettings().month); return PACK.base.concat(m ? PACK[season(m)] : PACK.mild);
  }
  function render() {
    const places = names(), st = trip.getSettings();
    emptyEl.hidden = places.length > 0; tools.hidden = places.length === 0; planEl.parentElement.hidden = places.length === 0; packEl.parentElement.hidden = false;
    listEl.replaceChildren(...places.map((d, i) => {
      const note = el('textarea', { id: 'note-' + d.id, rows: 2, maxlength: 200, 'aria-label': 'Your note for ' + d.name, placeholder: 'Your note (stays on this device)' }); note.value = st.notes[d.id] || '';
      note.addEventListener('input', () => { trip.setNote(d.id, note.value); });
      const btn = (label, fn, dis) => { const b = el('button', { type: 'button', class: 'icon-btn', disabled: dis }, [label]); b.addEventListener('click', fn); return b; };
      const up = btn('↑', () => { trip.move(d.id, -1); announce(d.name + ' moved up'); }, i === 0); up.setAttribute('aria-label', 'Move ' + d.name + ' up');
      const down = btn('↓', () => { trip.move(d.id, 1); announce(d.name + ' moved down'); }, i === places.length - 1); down.setAttribute('aria-label', 'Move ' + d.name + ' down');
      const rm = el('button', { type: 'button', class: 'btn ghost small' }, ['Remove', el('span', { class: 'sr-only' }, [' ' + d.name])]); rm.addEventListener('click', () => trip.remove(d.id, d.name));
      return el('li', { class: 'trip-item' }, [
        el('div', { class: 'trip-thumb' }, [pictureFor(d.image, d.alt, { sizes: '160px' })]),
        el('div', { class: 'trip-main' }, [el('h3', {}, [el('a', { href: 'destination-' + d.id + '.html' }, [d.name])]), el('p', { class: 'meta-line' }, [d.categoryLabel + ' · ' + d.duration + ' · ' + d.difficulty]), note]),
        el('div', { class: 'trip-actions' }, [up, down, rm])]);
    }));
    planEl.replaceChildren(...plan().map(p => el('li', {}, [el('strong', {}, ['Day ' + p.day + ': ']), document.createTextNode(p.places.map(x => x.name).join(', '))])));
    packEl.replaceChildren(...packList().map((t, i) => el('li', {}, [el('label', { class: 'check-line' }, [el('input', { type: 'checkbox', id: 'pack-' + i }), document.createTextNode(' ' + t)])])));
    summary.textContent = places.length + (places.length === 1 ? ' place' : ' places') + ' · ' + (st.month ? MONTHS[Number(st.month) - 1] : 'month not chosen');
  }
  form.addEventListener('input', e => {
    const f = e.target;
    if (f.name === 'month') trip.setSetting('month', f.value);
  });
  form.addEventListener('submit', e => e.preventDefault());
  tools.querySelector('[data-copy]').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(textVersion()); announce('Trip plan copied to the clipboard.'); } catch (e) { announce('Copying is not available in this browser. Use Download instead.'); }
  });
  tools.querySelector('[data-download]').addEventListener('click', () => {
    const a = el('a', { href: URL.createObjectURL(new Blob([textVersion()], { type: 'text/plain' })), download: 'my-kashmir-trip.txt' }); document.body.append(a); a.click(); a.remove(); announce('Trip plan downloaded.');
  });
  tools.querySelector('[data-print]').addEventListener('click', () => window.print());
  tools.querySelector('[data-clear]').addEventListener('click', () => { if (window.confirm('Remove all places from My Trip?')) trip.clear(); });
  trip.onChange(render);
  getDestinations().then(d => { all = d; render(); }).catch(() => { emptyEl.hidden = false; emptyEl.querySelector('p').textContent = 'Your saved places could not be loaded. Try again later.'; });
}
