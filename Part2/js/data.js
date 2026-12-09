/* The one data module: every page gets its data from here.
   Maps to a Laravel API later: keep the function names, change CONFIG.endpoints. */
import { CONFIG } from './config.js';
import { getJSON, postJSON, HttpError } from './lib/http.js';

const url = key => CONFIG.apiBase + CONFIG.endpoints[key];

export async function getDestinations() {
  const data = await getJSON(url('destinations'), CONFIG.requestTimeoutMs);
  return Array.isArray(data.destinations) ? data.destinations : [];
}

/* Sends an enquiry as JSON. Resolves with { ok, simulated } or throws HttpError. */
export async function submitEnquiry(payload) {
  try {
    const result = await postJSON(url('enquiries'), payload, CONFIG.requestTimeoutMs);
    return { ok: true, simulated: false, id: result.id || null };
  } catch (err) {
    const staticHost = err instanceof HttpError && [404, 405, 501].includes(err.status);
    if (staticHost && CONFIG.mock.browserFallback) return { ok: true, simulated: true, id: null };
    throw err;
  }
}
