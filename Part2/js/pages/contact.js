/* Contact form: client-side validation with an error summary, then JSON to the mock endpoint. */
import { submitEnquiry } from '../data.js';

const RULES = {
  name: v => v.trim().length >= 2 ? '' : 'Enter your name (at least 2 characters).',
  email: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? '' : 'Enter an e-mail address in the form name@example.com.',
  month: v => v ? '' : 'Choose the month you plan to travel.',
  group: v => { const n = Number(v); return Number.isInteger(n) && n >= 1 && n <= 20 ? '' : 'Enter a whole number of travellers from 1 to 20.'; },
  message: v => v.trim().length >= 10 ? '' : 'Write a message of at least 10 characters.',
  consent: (v, field) => field.checked ? '' : 'Tick the box to confirm you understand how the demo works.'
};

export function init() {
  const form = document.querySelector('[data-form]');
  if (!form) return;
  const summary = form.querySelector('[data-summary]');
  const result = document.querySelector('[data-result]');
  const submit = form.querySelector('[type="submit"]');

  const fieldError = name => form.querySelector('#error-' + name);

  function check(name) {
    const field = form.elements[name];
    const message = RULES[name](field.value, field);
    const box = fieldError(name);
    box.textContent = message;
    box.classList.toggle('show', Boolean(message));
    field.setAttribute('aria-invalid', message ? 'true' : 'false');
    return message;
  }

  function showSummary(errors) {
    summary.replaceChildren();
    const h = document.createElement('h2'); h.textContent = 'There is a problem'; h.id = 'summary-title';
    const ul = document.createElement('ul');
    errors.forEach(([name, message]) => {
      const li = document.createElement('li'); const a = document.createElement('a');
      a.href = '#' + name; a.textContent = message;
      a.addEventListener('click', e => { e.preventDefault(); form.elements[name].focus(); });
      li.append(a); ul.append(li);
    });
    summary.append(h, ul);
    summary.setAttribute('role', 'group'); summary.setAttribute('aria-labelledby', 'summary-title');
    summary.hidden = false;
    summary.focus();
  }

  form.addEventListener('blur', e => { if (e.target.name in RULES && e.target.getAttribute('aria-invalid') === 'true') check(e.target.name); }, true);
  form.addEventListener('input', e => { if (e.target.name in RULES && e.target.getAttribute('aria-invalid') === 'true') check(e.target.name); });

  form.addEventListener('submit', async event => {
    event.preventDefault();
    result.hidden = true; result.replaceChildren(); result.className = 'result';
    const errors = Object.keys(RULES).map(n => [n, check(n)]).filter(([, m]) => m);
    if (errors.length) { showSummary(errors); return; }
    summary.hidden = true;

    const payload = {
      name: form.elements.name.value.trim(), email: form.elements.email.value.trim(),
      month: form.elements.month.value, group: Number(form.elements.group.value),
      interest: form.elements.interest.value, message: form.elements.message.value.trim()
    };
    submit.disabled = true; submit.textContent = 'Sending…';
    try {
      const res = await submitEnquiry(payload);
      result.className = 'result ok';
      result.textContent = res.simulated
        ? 'Thank you. Demo only: no server received this, the success was simulated in your browser.'
        : 'Thank you. The mock server accepted your enquiry (demo only, nothing is stored).';
      form.reset();
    } catch (err) {
      result.className = 'result fail';
      result.textContent = 'Your enquiry could not be sent (' + err.message + '). Your entries are still in the form; please try again.';
    } finally {
      submit.disabled = false; submit.textContent = 'Send enquiry';
      result.hidden = false;
    }
  });
}
