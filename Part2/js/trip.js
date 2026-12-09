/* "My Trip" store: saved destinations, trip settings, header badge. Data stays on this device. */
import { CONFIG } from './config.js';
import { load, save } from './lib/storage.js';
import { announce } from './lib/dom.js';

const listeners = [];
let ids = load(CONFIG.storage.trip, []);
if (!Array.isArray(ids)) ids = [];
let settings = Object.assign({ month: '', notes: {} }, load(CONFIG.storage.settings, {}));

const persist = () => { save(CONFIG.storage.trip, ids); save(CONFIG.storage.settings, settings); listeners.forEach(fn => fn()); renderBadge(); };

export const getIds = () => ids.slice();
export const has = id => ids.includes(id);
export const getSettings = () => settings;
export function onChange(fn) { listeners.push(fn); }

export function toggle(id, name) {
  if (has(id)) { ids = ids.filter(x => x !== id); announce((name || 'Place') + ' removed from My Trip. ' + ids.length + ' saved.'); }
  else { ids.push(id); announce((name || 'Place') + ' added to My Trip. ' + ids.length + ' saved.'); }
  persist(); return has(id);
}
export function remove(id, name) { ids = ids.filter(x => x !== id); announce((name || 'Place') + ' removed from My Trip. ' + ids.length + ' saved.'); persist(); }
export function move(id, delta) {
  const i = ids.indexOf(id), j = i + delta;
  if (i < 0 || j < 0 || j >= ids.length) return false;
  ids.splice(j, 0, ids.splice(i, 1)[0]); persist(); return true;
}
export function clear() { ids = []; settings.notes = {}; announce('My Trip cleared.'); persist(); }
export function setSetting(key, value) { settings[key] = value; persist(); }
export function setNote(id, text) { settings.notes[id] = text; save(CONFIG.storage.settings, settings); }

export function renderBadge() {
  document.querySelectorAll('[data-trip-count]').forEach(b => {
    b.textContent = String(ids.length); b.hidden = ids.length === 0;
  });
  document.querySelectorAll('[data-trip-link]').forEach(a => a.setAttribute('aria-label', 'My Trip, ' + ids.length + (ids.length === 1 ? ' place saved' : ' places saved')));
}

/* Save button used on cards and detail pages. */
export function saveButton(id, name, variant) {
  const b = document.createElement('button');
  b.type = 'button'; b.className = 'save-btn' + (variant ? ' ' + variant : '');
  const paint = () => {
    const on = has(id); b.setAttribute('aria-pressed', String(on));
    b.innerHTML = '<span aria-hidden="true">' + (on ? '♥' : '♡') + '</span> <span>' + (on ? 'Saved' : 'Save') + '</span><span class="sr-only"> ' + name + ' to My Trip</span>';
  };
  paint(); b.addEventListener('click', () => { toggle(id, name); });
  onChange(paint); return b;
}
