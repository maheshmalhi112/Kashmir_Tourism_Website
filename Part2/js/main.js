/* Entry point. Loads shared behaviour, then the small "controller" module for the current page. */
import { initNav } from './nav.js';
import { renderBadge } from './trip.js';

document.documentElement.classList.remove('no-js');
initNav();
renderBadge();

const page = document.body.dataset.page;
const pages = {
  home: './pages/home.js', destinations: './pages/destinations.js', destination: './pages/destination.js',
  trip: './pages/trip.js', contact: './pages/contact.js', seasons: './pages/seasons.js'
};
if (pages[page]) {
  import(pages[page]).then(m => m.init()).catch(() => {
    const note = document.querySelector('[data-js-error]');
    if (note) note.hidden = false;
  });
}
