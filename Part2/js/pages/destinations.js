/* Destinations page: loads the list from JSON, search + category filter + sort, save to My Trip.
   States: loading, error (with retry), empty. The address can carry ?q= and ?cat= (from the Home page). */
import { getDestinations } from '../data.js';
import { el, pictureFor } from '../lib/dom.js';
import { saveButton } from '../trip.js';

const LABELS = [['all', 'All'], ['Valley', 'Valleys'], ['Lake', 'Lakes'], ['Village', 'Villages'], ['Heritage', 'Heritage'], ['Viewpoint', 'Viewpoints']];
const SORTS = { name: (a, b) => a.name.localeCompare(b.name), category: (a, b) => a.categoryLabel.localeCompare(b.categoryLabel) || a.name.localeCompare(b.name), easy: (a, b) => rank(a) - rank(b) || a.name.localeCompare(b.name) };
const rank = d => ({ Easy: 0, Moderate: 1, Demanding: 2 }[d.difficulty] ?? 3);

function card(item) {
  const li = el('li', { id: item.id });
  const link = el('a', { class: 'card-link', href: 'destination-' + item.id + '.html' }, [item.name, el('span', { class: 'sr-only' }, [', ' + item.categoryLabel + ' – read more'])]);
  li.append(el('article', { class: 'card' }, [
    el('div', { class: 'card-media' }, [pictureFor(item.image, item.alt), el('span', { class: 'badge' }, [item.categoryLabel])]),
    el('div', { class: 'card-body' }, [
      el('h3', {}, [link]),
      el('p', {}, [item.summary]),
      el('ul', { class: 'meta' }, [el('li', {}, [item.duration]), el('li', {}, [item.difficulty])]),
      el('div', { class: 'card-actions' }, [saveButton(item.id, item.name)])
    ])
  ]));
  return li;
}

export function init() {
  const list = document.querySelector('[data-list]'), stateBox = document.querySelector('[data-state]'), status = document.querySelector('[data-results]');
  const search = document.querySelector('[data-search]'), bar = document.querySelector('[data-filters]'), sortBox = document.querySelector('[data-sort]');
  if (!list || !stateBox) return;
  const params = new URLSearchParams(window.location.search);
  let items = [], category = LABELS.some(l => l[0] === params.get('cat')) ? params.get('cat') : 'all';
  search.value = params.get('q') || '';

  const showState = (kind, title, text, withRetry) => {
    stateBox.hidden = false; stateBox.className = 'state-box' + (kind === 'error' ? ' error' : ''); stateBox.replaceChildren();
    if (kind === 'loading') stateBox.append(el('span', { class: 'spinner', 'aria-hidden': 'true' }), document.createTextNode(text));
    else {
      stateBox.append(el('h3', {}, [title]), el('p', {}, [text]));
      if (withRetry) { const b = el('button', { type: 'button', class: 'btn' }, ['Try again']); b.addEventListener('click', load); stateBox.append(b); }
    }
  };
  function render() {
    const q = (search.value || '').trim().toLowerCase();
    const shown = items.filter(i => (category === 'all' || i.category === category) &&
      (i.name + ' ' + i.categoryLabel + ' ' + i.summary + ' ' + i.region).toLowerCase().includes(q)).sort(SORTS[sortBox.value] || SORTS.name);
    list.replaceChildren(...shown.map(card));
    if (shown.length === 0) {
      showState('empty', 'No destinations found', 'Nothing matches your search or filter. Clear the search or choose "All".', false);
      status.textContent = 'No destinations match your search.';
    } else { stateBox.hidden = true; status.textContent = shown.length + (shown.length === 1 ? ' destination shown' : ' destinations shown'); }
  }
  async function load() {
    list.replaceChildren(); status.textContent = ''; showState('loading', '', 'Loading destinations…', false);
    try {
      items = await getDestinations();
      if (items.length === 0) { showState('empty', 'No destinations yet', 'The list is empty at the moment.', false); status.textContent = 'No destinations available.'; return; }
      render();
      if (location.hash) { const t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
    } catch (err) {
      showState('error', 'The destinations could not be loaded', 'Check your connection and try again. (' + err.message + ')', true); status.textContent = 'Loading failed.';
    }
  }
  bar.replaceChildren(...LABELS.map(([key, label]) => {
    const b = el('button', { type: 'button', class: 'chip', 'aria-pressed': String(key === category), 'data-filter': key }, [label]);
    b.addEventListener('click', () => { category = key; bar.querySelectorAll('.chip').forEach(o => o.setAttribute('aria-pressed', String(o === b))); render(); });
    return b;
  }));
  search.addEventListener('input', () => { if (items.length) render(); });
  sortBox.addEventListener('change', () => { if (items.length) render(); });
  load();
}
