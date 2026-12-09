# Testing protocol – Discover Kashmir (Part 2)

Version 1.0 · 2026-11-30. Test object: the website in `src/`, served by a local server (never `file://`). Each test has an ID, steps, expected result, who runs it and where the evidence goes. Results (pass/fail, date, tester) are entered in the "Result" column or in the files named below.

Legend – **Own**: run by script, results already in `evidence/automated/`. **Author**: must be run by a team member (tools the AI assistant could not run: no network, tools not installable).

## A. Preparation
1. Unzip the project. `cd src && python3 server.py` and open http://localhost:8000/.
2. Use a current Chrome (axe, Lighthouse) plus Firefox, Edge and Safari for section F.
3. Record browser version, OS, date and tester in each result file.

## B. Code validity (DoD-01, 02, 03, 04)
| ID | Steps | Expected | Run by | Evidence |
|---|---|---|---|---|
| T-B1 | Open https://validator.w3.org/nu/ → "Check by file upload" → upload each `src/*.html` (9 files). | "Document checking completed. No errors or warnings to show." (Info messages are fine.) | Author | save a screenshot per page in `evidence/manual/validators/html-<page>.png` |
| T-B2 | Open https://jigsaw.w3.org/css-validator/ → "By file upload" → `src/css/style.css`; profile CSS level 3 + SVG. | "Congratulations! No error found." (Warnings about vendor prefixes or `var()` are acceptable and must be listed.) | Author | `evidence/manual/validators/css.png` |
| T-B3 | Run `python3 -I design/source/qa.py`. | `evidence/automated/html-lint.txt`: every page OK. | Own | `evidence/automated/html-lint.txt` |

## C. Automated accessibility (DoD-20, 22, 23, 24, 25)
| ID | Steps | Expected | Run by | Evidence |
|---|---|---|---|---|
| T-C1 | Install axe DevTools (Chrome extension). On each of the 9 pages: F12 → axe DevTools → "Scan ALL of my page". | 0 violations ("Automatic issues"). Review "Needs review" items by hand. | Author | export JSON/screenshot to `evidence/manual/axe/<page>.png` |
| T-C2 | Chrome → DevTools → Lighthouse → Mode: Navigation, Device: **Mobile**, category Accessibility (see also G). | Score 100 or at least no failed audits. | Author | `evidence/manual/lighthouse/` |
| T-C3 | `qa.py` → `contrast.txt`, `target-size.txt`. | 0 contrast failures; no control below 24 px. | Own | `evidence/automated/` |

## D. Keyboard and screen reader (DoD-21, 27, 28, 31)
| ID | Steps | Expected | Run by | Evidence |
|---|---|---|---|---|
| T-D1 | Keyboard only (no mouse). On every page press Tab from the top. | First stop is "Skip to main content"; focus is always visible; order follows the page; nothing is skipped or trapped. | Own (`focus-order.txt`) + Author spot check | `focus-order.txt`, notes |
| T-D2 | At 360 px (DevTools device mode): Tab to "Menu", Enter, Tab through links, Esc. | Menu opens, `aria-expanded` changes, Esc closes and focus returns to the button. | Own (`states.txt`) + Author | `states.txt` |
| T-D3 | Destinations page: tab to a "Details" button, Enter; Tab inside the dialog; Esc. | Focus moves into the dialog, cannot leave it, Esc closes it and focus is back on "Details". | Own + Author | `states.txt` |
| T-D4 | **NVDA** (Windows, free) with Firefox or Chrome, or **VoiceOver** (macOS: Cmd+F5) with Safari. Script: (1) open Home, press `H` through the headings; (2) press `D` through the landmarks; (3) open Menu on a phone-width window; (4) Destinations: type "lake" in the search and listen for "1 destination shown"; (5) open Details and listen for the dialog title; (6) Plan → Safety: open and close an accordion item; (7) Contact: press Send with empty fields and listen for the error summary; fill in the form and listen for the success message. | Every step is understandable and announced; no unlabeled control; no keyboard trap. | Author | `evidence/manual/screen-reader-notes.md` (use the template there) |
| T-D5 | ARIA review: search `src` for `aria-` and `role=`. For each use, confirm native HTML would not do it and that it matches the ARIA Authoring Practices. | Each use has a reason (list in the template). | Author | `evidence/manual/aria-review.md` |

## E. Responsive (DoD-10, 11, 13, 30)
| ID | Steps | Expected | Run by | Evidence |
|---|---|---|---|---|
| T-E1 | `qa.py` measures `scrollWidth` at 320, 360, 768 and 1280 px for all pages. | No horizontal scroll. | Own | `evidence/automated/reflow.txt` |
| T-E2 | Look at the screenshots in `evidence/automated/screenshots/` (360, 768, 1280) and compare with `design/DESIGN.md` §4. | Layout as described. | Author | tick in `EVALUATION.md` |
| T-E3 | Browser zoom 200 % and 400 % on Home and Contact. | Content reflows; no loss of content or function. | Author | note in `evidence/manual/browser-matrix.md` |

## F. Browsers (DoD-72)
Fill in `evidence/manual/browser-matrix.md`: for Chrome, Firefox, Safari (macOS or iOS) and Edge test: menu, destination filter, details dialog, accordion, contact form (error and success), table scroll. Mark each cell ✔ or describe the problem.

## G. Performance, lab measurement (brief G1–G5; DoD-60…66)
Lab results on the production version served by a **local HTTP server**, not `file://`.
| ID | Steps | Expected | Run by | Evidence |
|---|---|---|---|---|
| T-G1 | `cd src && python3 server.py`. In Chrome open an **Incognito** window (no extensions), http://localhost:8000/<page>.html → DevTools → Lighthouse → Mode: Navigation, Device: **Mobile**, throttling: **default (Simulated)**, category Performance → Analyze. Repeat for all 9 pages. | Performance ≥ 90; LCP ≤ 2.5 s; CLS ≤ 0.1; TBT ≤ 200 ms. | Author | save each report ("Save as HTML") to `evidence/manual/lighthouse/<page>.html` |
| T-G2 | `qa.py` → `page-weight.txt`, `network.txt`, `load-timing.txt`. | < 100 KB HTML+CSS+JS per page; no third-party request; WebP/AVIF in three widths. | Own | `evidence/automated/` |
These are **lab results, not field data from real users**; say so in `EVALUATION.md`.

## H. Technical SEO (DoD-50…53)
| ID | Steps | Expected | Run by | Evidence |
|---|---|---|---|---|
| T-H1 | `qa.py` → `seo-table.txt`. | Unique title and description, one h1, canonical, Open Graph on all pages; sitemap well-formed; robots.txt present. | Own | `evidence/automated/seo-table.txt` |
| T-H2 | Open https://validator.schema.org/ → "Fetch URL" with the live page URL (or "Code snippet": paste the `<script type="application/ld+json">` content of each page). Test at least Home, Destinations, Contact. | No errors. | Author | screenshots in `evidence/manual/schema/` |
| T-H3 | Open the live sitemap and robots.txt in the browser. Optional: Google Rich Results Test. | Both load. | Author | notes |

## I. Data states and form (DoD-40…44)
Own script `qa_behaviour.py` tests: normal load, slow load (loading state), HTTP 500 (error state + retry), empty list, invalid JSON, form validation, success, server error, 405 (static host), network failure, mock server status codes. Results: `evidence/automated/states.txt`, `form-states.txt`. Author check: repeat two of them by hand (DevTools → Network → "Offline" then reload Destinations; submit the contact form).

## J. Project checks (DoD-06, 07, 08, 70–76)
- Another author unzips a clean copy and follows only `README.md`; write the result in `evidence/manual/readme-run.md` (also: each author explains one part of the project to another).
- `evidence/automated/secrets-scan.txt` and `zip-listing.txt` show no secrets and no `node_modules`.

## K. v2.1 features (DoD-80…93) – what the authors check by hand
1. **My Trip (DoD-82, 83, 84):** on Destinations press Save on two places; the header count changes; reload – still saved; open My Trip, move one place down, add a note, remove one, change days and month, press Copy, Download and Print; Clear all. Repeat in a private window (storage may be blocked: nothing may crash).
2. **Screen reader (NVDA/VoiceOver):** Save announces "added to My Trip" (status region); the pressed state is read; the month finder announces "7 places suit July"; the photo viewer announces its name and picture number; arrow keys move between pictures.
3. **Keyboard only (DoD-88):** Tab through Home, a destination page and My Trip at 360 px and 1280 px zoomed to 200 %. The sticky header must never cover the element that has focus; every card has one tab stop.
4. **No JavaScript (DoD-92):** switch JavaScript off in the browser. Navigation, text and the links to the seven destination pages must still work; the Destinations page shows the list of links.
5. **Official tools on all 17 pages:** W3C Nu HTML Checker, W3C CSS Validator on `css/style.css`, axe DevTools, Lighthouse (mobile) per page, Schema Markup Validator for `TouristAttraction`. Save results in `evidence/manual/`.
6. **Browsers (DoD-72):** repeat points 1 and the photo viewer in Firefox, Safari and Edge (native `<dialog>`, `localStorage`, AVIF/WebP support).
7. **Images (DoD-90):** decide whether to keep the generated images or replace them (`design/ASSETS.md`); if you replace them, rewrite the alt texts.

## Results summary (v2.5, 2026-12-06) - what was run, by whom
| Test | Who | Result | Evidence |
|---|---|---|---|
| T-B1 Nu HTML Checker | Author (Mahesh) | All 17 pages: 0 errors, 0 warnings (after 2 fixes) | `evidence/manual/validators/` |
| T-B2 CSS Validator | Author | 0 errors, 32 warnings (variables, same colour, one vendor prefix; explained) | `evidence/manual/validators/` |
| T-C1 axe DevTools | Author | 6 pages (Home, Destinations, Neelum, Culture, My Trip, Contact): 0 issues, WCAG 2.1 AA | `evidence/manual/axe/` |
| WAVE | Author | Home, Neelum, My Trip: 0 errors, 0 contrast errors, AIM 10/10 | `evidence/manual/wave/` |
| T-C2/T-G1 Lighthouse | Author | All 17 pages, mobile and desktop: Accessibility, Best Practices, SEO 100; Performance 97-100 (Neelum Valley mobile LCP 2.6 s) | `evidence/manual/lighthouse/` |
| T-D1/T-D2 Keyboard | Own script + Author | 708/572 focus stops, 0 problems; Tab order, focus ring, Esc, Enter confirmed | `evidence/manual/keyboard-zoom/` |
| T-D4 NVDA | Author | headings, Tab, Save "pressed" OK | `evidence/manual/nvda/` |
| T-E3 Zoom | Author | 200 % screenshots, 400 % confirmed in writing | `evidence/manual/keyboard-zoom/` |
| T-F Browsers | Author | Chrome 158, Edge 158, Firefox 161 (Home, Neelum); Safari not tested | `evidence/manual/browsers/` |
| Functional pass | Author | 7 of 7 PASS | `evidence/manual/functional/` |
| T-H2 Schema validator | Author | Home, Destinations, Ratti Gali Lake, Contact: 0 errors, 0 warnings | `evidence/manual/schema/` |
| README run-through, authors explain parts | - | not done | `evidence/manual/readme-run.md` |
