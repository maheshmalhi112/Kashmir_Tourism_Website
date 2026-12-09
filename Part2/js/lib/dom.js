/* Tiny DOM helpers shared by the page scripts. */
export function el(tag, attrs, children) {
  const node = document.createElement(tag);
  Object.entries(attrs || {}).forEach(([k, v]) => { if (v !== null && v !== undefined && v !== false) node.setAttribute(k, v === true ? '' : v); });
  (children || []).forEach(c => node.append(c));
  return node;
}
export function pictureFor(name, alt, opts) {
  const o = Object.assign({ sizes: '(min-width: 1280px) 360px, (min-width: 768px) 45vw, 100vw', eager: false }, opts || {});
  const set = ext => [400, 800, 1200].map(w => 'assets/img/' + name + '-' + w + '.' + ext + ' ' + w + 'w').join(', ');
  const pic = el('picture');
  pic.append(el('source', { type: 'image/avif', srcset: set('avif'), sizes: o.sizes }));
  pic.append(el('source', { type: 'image/webp', srcset: set('webp'), sizes: o.sizes }));
  pic.append(el('img', { src: 'assets/img/' + name + '-800.webp', alt: alt, width: 1200, height: 750, loading: o.eager ? null : 'lazy', decoding: 'async' }));
  return pic;
}
let liveRegion;
/* Announce a message to screen readers without moving focus. */
export function announce(message) {
  if (!liveRegion) liveRegion = document.querySelector('[data-live]');
  if (!liveRegion) return;
  liveRegion.textContent = '';
  window.setTimeout(() => { liveRegion.textContent = message; }, 40);
}
