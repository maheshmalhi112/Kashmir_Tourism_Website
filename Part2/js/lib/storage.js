/* localStorage that never throws (private windows, blocked storage). Falls back to memory. */
const memory = {};
export function load(key, fallback) {
  try { const raw = window.localStorage.getItem(key); return raw === null ? fallback : JSON.parse(raw); }
  catch (e) { return key in memory ? memory[key] : fallback; }
}
export function save(key, value) {
  memory[key] = value;
  try { window.localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* kept in memory only */ }
}
