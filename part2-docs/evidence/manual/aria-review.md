# ARIA review (v2.5, 2026-12-06)
Method: search of `src/*.html` and `src/js/**/*.js` for `aria-*` and `role=`, each use compared with what native HTML offers and with the ARIA Authoring Practices. Prepared by the drafting AI; WAVE (Home 47 ARIA items, Neelum 24, My Trip 18) reported no ARIA errors. The authors must confirm the review (A6).

| Where | ARIA used | Why native HTML is not enough | OK? |
|---|---|---|---|
| Menu button | `aria-expanded`, `aria-controls` | Disclosure pattern: no native element reports the open state | OK |
| Filter chips, Save buttons, slider Pause | `aria-pressed` on `<button>` | Toggle buttons | OK (NVDA announced "pressed") |
| Slider dots | `aria-current="true"` on `<button>` | Marks the shown picture | OK |
| Results and save messages | `role="status"` / `aria-live` | Announce changes without moving focus | OK |
| Contact form | `aria-invalid`, `aria-describedby`, error summary `role="group"` + `aria-labelledby`, result `role="status"` | Link errors and hints to fields; announce results. `aria-required` removed in v2.5 (the `required` attribute is enough; W3C warning) | OK |
| Navigation | `aria-label` on each `<nav>`; `aria-current="page"` | Tell several navs apart; mark the current page | OK |
| Logo link | `aria-label="Discover Kashmir Tour planner, home"` | The link text must contain the visible text (WCAG 2.5.3, Lighthouse). Fixed in v2.5 | OK |
| Cards | `aria-labelledby`, visually hidden "view details" text | Unique link names | OK |
| Decorative marks | `aria-hidden="true"` on arrows and icons | Hide purely visual characters | OK |
| Data table region | `role="region"`, `aria-labelledby`, `tabindex="0"` | Keyboard-scrollable region | OK |
| Photo viewer | native `<dialog>` with `aria-labelledby` | Accessible name | OK |
Findings: no ARIA that native HTML could replace. Reviewer: drafting AI. Author confirmation: pending.
