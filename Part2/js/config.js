/* All endpoints, storage keys and feature switches live here and nowhere else.
   When a Laravel backend exists, change the values below; component code stays the same. */
export const CONFIG = {
  /* Base address for API calls. Empty = same origin as the page. */
  apiBase: '',
  endpoints: {
    destinations: 'data/destinations.json',   // later e.g. 'api/destinations'
    enquiries: 'api/mock/enquiries'            // mock endpoint, see server.py
  },
  requestTimeoutMs: 8000,
  mock: {
    /* On static hosting (GitHub Pages) the mock endpoint does not exist (HTTP 404, 405 or 501).
       With this switch on, the form then simulates a success in the browser so the flow can be shown. */
    browserFallback: true
  },
  /* "My Trip" is saved on the visitor's own device (localStorage). Later it can be replaced by an API. */
  storage: { trip: 'dk.trip.v1', settings: 'dk.tripSettings.v1' },
  /* Connection point for a third-party API (for example weather). Switched off: no request is made. */
  thirdParty: {
    weather: { enabled: false, url: '', note: 'Needs an API key kept on the server, never in this file.' }
  }
};
