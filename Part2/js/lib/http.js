/* Small wrapper around fetch(): timeout, JSON in and out, readable errors. */
export class HttpError extends Error {
  constructor(message, status) { super(message); this.name = 'HttpError'; this.status = status || 0; }
}

async function request(url, options, timeoutMs) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const response = await fetch(url, Object.assign({}, options, { signal: controller.signal }));
    if (!response.ok) throw new HttpError('Request failed with status ' + response.status, response.status);
    return response;
  } catch (err) {
    if (err instanceof HttpError) throw err;
    throw new HttpError(err.name === 'AbortError' ? 'The request timed out.' : 'The network request failed.', 0);
  } finally {
    clearTimeout(timer);
  }
}

export async function getJSON(url, timeoutMs) {
  const response = await request(url, { headers: { Accept: 'application/json' } }, timeoutMs);
  try { return await response.json(); } catch (e) { throw new HttpError('The response was not valid JSON.', response.status); }
}

export async function postJSON(url, body, timeoutMs) {
  const response = await request(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify(body)
  }, timeoutMs);
  try { return await response.json(); } catch (e) { return {}; }
}
