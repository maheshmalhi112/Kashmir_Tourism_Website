# WAVE (Task 8) - 2026-12-06
Tool: WAVE browser extension (WebAIM), Chrome, http://localhost:8000.
| Page | Errors | Contrast errors | Alerts | Features | Structure | ARIA | AIM score |
|---|---|---|---|---|---|---|---|
| index.html | 0 | 0 | 3 | 25 | 32 | 47 | 10/10 |
| destination-neelum.html | 0 | 0 | 2 | 13 | 25 | 24 | 10/10 |
| trip.html (empty state) | 0 | 0 | 3 | 18 | 19 | 18 | 10/10 |
Alerts (all intentional, not errors):
- Redundant link (1 per page): logo link and "Home" nav link (and on Home the slider caption/cards) point to the same page; each has its own accessible name.
- Noscript element (Home 2, My Trip 2, Neelum 1): noscript fallbacks (slider-bar CSS, month finder / My Trip text for no-JS users).
WAVE says manual testing is still necessary.
