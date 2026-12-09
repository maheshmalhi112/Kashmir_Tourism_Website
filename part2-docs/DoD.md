# Definition of Done (DoD) – Discover Kashmir

Version 2.5 (2026-12-06; v1.0 written 2026-11-30). Extended after every increment (sections 8–11). Current status per item: `EVALUATION.md`.

**Rule.** An increment is done only when every item that applies to it is answered **yes**. Every item is answerable with yes or no and names how it is verified. "Who" is the person or tool that answers it. Evidence goes into the folder named in the last column; an item without evidence counts as **no**.

Tool tags: **[auto]** script run by the team (`evidence/automated/`), **[tool]** online/third-party tool run by an author (`evidence/manual/`), **[manual]** a person checks.

## 1. Code validity and quality

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-01 | All HTML files pass the W3C Nu HTML Checker with no errors. | [tool] Upload each file at validator.w3.org/nu/ (or run the local checker). | `evidence/manual/validators/` |
| DoD-02 | All CSS files pass the W3C CSS Validator with no errors. | [tool] Upload `css/style.css` at jigsaw.w3.org/css-validator/ (profile CSS level 3). | `evidence/manual/validators/` |
| DoD-03 | No HTML file has a duplicate `id`, a broken `aria-labelledby`/`aria-controls`/`for` reference, or a missing `alt`. | [auto] `evidence/automated/html-lint.txt`. | `evidence/automated/` |
| DoD-04 | All internal links, anchors and image/script/style paths resolve. | [auto] link check. | `evidence/automated/` |
| DoD-05 | The browser console shows no errors on any page at 360, 768 and 1280 px. | [auto] test run. | `evidence/automated/` |
| DoD-06 | The project has the folder structure and files listed in the README and runs by following only the README. | [manual] A second author follows the README on a clean copy. | `evidence/manual/readme-run.md` |
| DoD-07 | No API key, password, token or personal data appears in any project file. | [auto] search for key patterns and e-mail/phone patterns; [manual] review. | `evidence/automated/secrets-scan.txt` |
| DoD-08 | The ZIP contains no `node_modules` or other installed dependencies. | [auto] list the ZIP. | `evidence/automated/zip-listing.txt` |

## 2. Responsive design

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-10 | At 320 px width no page scrolls horizontally and no content is cut off. | [auto] measure `scrollWidth`; [manual] look at each page. | `evidence/automated/`, screenshots |
| DoD-11 | At 360, 768 and 1280 px the mobile, tablet and desktop layouts match `design/DESIGN.md`. | [manual] compare screenshots. | `evidence/automated/screenshots/` |
| DoD-12 | Layout is built with Flexbox and/or Grid (no floats or tables for layout). | [manual] CSS review. | `css/style.css` |
| DoD-13 | Text can be enlarged to 200 % and the page reflows at 400 % zoom (320 px equivalent) without loss of content. | [auto] 320 px viewport test; [manual] browser zoom. | `evidence/automated/` |

## 3. Accessibility (WCAG 2.2 AA)

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-20 | axe DevTools (or Lighthouse accessibility) reports 0 violations on every page. | [tool] Run in Chrome on every page (17). | `evidence/manual/axe/`, `evidence/manual/lighthouse/` |
| DoD-21 | Every function works with the keyboard only; the focus indicator is always visible and never hidden by sticky or overlapping content. | [auto] tab-order and visibility test; [manual] keyboard run-through. | `evidence/automated/focus-order.txt` |
| DoD-22 | Text contrast is at least 4.5:1 (3:1 for large text) and interface components and focus indicators at least 3:1. | [auto] computed contrast of every text element; pairs in `design/DESIGN.md`. | `evidence/automated/contrast.txt` |
| DoD-23 | Interactive targets are at least 44 × 44 px (never below 24 × 24 px). | [auto] bounding boxes. | `evidence/automated/target-size.txt` |
| DoD-24 | Each page has one `h1`, no skipped heading levels, landmarks (`header`, `nav`, `main`, `footer`) and a working skip link. | [auto] structure test. | `evidence/automated/html-lint.txt` |
| DoD-25 | All meaningful images have descriptive `alt`; decorative images have `alt=""`. | [auto] presence; [manual] wording review. | `evidence/automated/html-lint.txt` |
| DoD-26 | Form: every field has a visible label, errors are identified in text, linked to the field and announced, and entered data is kept after an error. | [manual] + [auto] test of the form states. | `evidence/automated/form-states.txt` |
| DoD-27 | Status messages (filter result count, loading, error, success) are announced without moving focus. | [manual] screen reader. | `evidence/manual/screen-reader-notes.md` |
| DoD-28 | A screen reader test (NVDA on Windows or VoiceOver on macOS/iOS) of the menu, the destination filter, the details dialog, the accordion and the contact form finds no blocking problem. | [manual] test with the script in `evidence/TEST-PROTOCOL.md`. | `evidence/manual/screen-reader-notes.md` |
| DoD-29 | With `prefers-reduced-motion: reduce`, no animation or transition runs. | [auto] emulate the setting; CSS review. | `evidence/automated/` |
| DoD-30 | Text spacing can be increased (WCAG 1.4.12) without loss of content. | [auto] injected style test. | `evidence/automated/` |
| DoD-31 | ARIA is used only where native HTML is not sufficient, and each use follows the ARIA Authoring Practices. | [manual] review list in `evidence/TEST-PROTOCOL.md`. | `evidence/manual/aria-review.md` |

## 4. Data, backend and API readiness

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-40 | The destinations list is built from `data/destinations.json` through the data module with `fetch`. | [auto] network log shows the request; code review. | `evidence/automated/` |
| DoD-41 | Loading, error and empty states are shown in the interface and work with the keyboard and screen reader. | [auto] states test (delayed, failing and empty responses). | `evidence/automated/states.txt` |
| DoD-42 | All endpoints and feature switches are defined in `js/config.js` only. | [auto] search for URLs and paths in other JS files. | `evidence/automated/config-scan.txt` |
| DoD-43 | The contact form sends JSON to the mock endpoint and shows success and error responses. | [auto] test against the mock server. | `evidence/automated/form-states.txt` |
| DoD-44 | No third-party request is made by any page (the API connection point is present but switched off). | [auto] network log. | `evidence/automated/` |

## 5. Technical SEO

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-50 | Every page has a unique `title` and `meta description`, `lang`, and exactly one `h1`. | [auto] extraction table. | `evidence/automated/seo-table.txt` |
| DoD-51 | Every page has a canonical URL (planned production address) and Open Graph tags. | [auto] extraction table. | `evidence/automated/seo-table.txt` |
| DoD-52 | `sitemap.xml` and `robots.txt` exist and list all pages; the sitemap is well-formed XML. | [auto] parse. | `evidence/automated/seo-table.txt` |
| DoD-53 | JSON-LD parses as JSON and passes the Schema Markup Validator or Rich Results Test without errors. | [auto] JSON parse; [tool] validator.schema.org. | `evidence/manual/schema/` |

## 6. Performance (brief G1–G5)

All measurements are lab results on the production version served by a local HTTP server (`python3 -m http.server` in `src/`), never via `file://`.

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-60 | Lighthouse (mobile preset, default throttling) reports LCP ≤ 2.5 s, CLS ≤ 0.1 and TBT ≤ 200 ms on every page. | [tool] Lighthouse in Chrome, local server, one report per page. | `evidence/manual/lighthouse/` |
| DoD-61 | Lighthouse Performance score is at least 90 on every page (mobile). | [tool] same reports. | `evidence/manual/lighthouse/` |
| DoD-62 | Illustrations are WebP/AVIF in at least three widths with `srcset`, `sizes`, width and height; images below the fold use `loading="lazy"`; no web fonts are loaded (system font stack). | [auto] markup and network check. | `evidence/automated/html-lint.txt` |
| DoD-63 | Delivered JavaScript is measured and listed; no JavaScript library is loaded (so none needs justifying in the PRD). | [auto] file sizes and network log. | `evidence/automated/page-weight.txt` |
| DoD-64 | HTML + CSS + JS per page is below 100 KB (uncompressed) – team budget. | [auto] file sizes. | `evidence/automated/page-weight.txt` |
| DoD-65 | A Lighthouse report for every page is included in the ZIP, and `EVALUATION.md` states that these are lab results, not field data from real users. | [manual]. | `evidence/manual/lighthouse/`, `EVALUATION.md` |
| DoD-66 | Local lab proxy: load timing, layout shift and long tasks recorded for every page with Playwright (not a replacement for Lighthouse). | [auto] run on local server. | `evidence/automated/load-timing.txt` |
| DoD-67 | No layout shift from script-dependent classes: CLS = 0 at 360 px on every page. | [auto] timing run. | `evidence/automated/load-timing.txt` |

## 7. Project identity, browsers and documents

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-70 | The first page lists the names of all authors who collaborated. | [manual] Home page check. | screenshot |
| DoD-71 | The header of every page states that the project was created by students and is used for teaching purposes only. | [auto] text present inside `header` on every page. | `evidence/automated/html-lint.txt` |
| DoD-72 | The site works in current Chrome, Firefox, Safari and Edge (menu, filter, dialog, form). | [manual] browser matrix. | `evidence/manual/browser-matrix.md` |
| DoD-73 | The repository link and the live website link are in the README. | [manual]. | `README.md` |
| DoD-74 | `PRD.md`, `DoD.md`, `AI-LOG.md` and `EVALUATION.md` are final and up to date. | [manual] dates and statuses reviewed. | files |
| DoD-75 | `design/DESIGN.md` and `design/ASSETS.md` exist; logo and favicon are SVG; source files are in `design/source/`. | [auto] file check. | `evidence/automated/` |
| DoD-76 | Every author can explain any part of the project. | [manual] each author explains a part to another author. | `evidence/manual/readme-run.md` |

## 8. Items added during the semester

Items below are added when a bug or review shows a gap (rule A3). Each entry gives the date, the increment, the problem found and the new item.

| Date | Increment | Problem found | New item |
|---|---|---|---|
| 2026-11-30 | 7 | Mobile menu showed as an open list until JavaScript ran, then collapsed: layout shift CLS 0.27 | **DoD-67** No layout shift from script-dependent classes: CLS = 0 at 360 px on every page (own timing run; Lighthouse CLS ≤ 0.1). |
| 2026-11-30 | 7 | Eyebrow text on hero images fell to 4.4:1 on bright parts of the picture | DoD-22 now also measures text on images against the brightest pixel behind it. |
| 2026-11-30 | 7 | Error-summary container referred to a heading that did not exist before the first error (`aria-labelledby` broken) | DoD-03 now checks every `aria-*` reference; reference is added only when the summary is shown. |
| 2026-11-30 | 7 | Breadcrumb links were 39 px high | DoD-23 re-checked for all pages; breadcrumb links are 44 px. |

## 9. Items added in v2.1 (redesign and working front end)

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-80 | The site has 17 pages; each is in `sitemap.xml`, has a unique title and description, one `h1`, canonical and Open Graph tags. | [auto] `qa.py` over all pages. | `html-lint.txt`, `seo-table.txt` |
| DoD-81 | Each destination page carries `TouristAttraction` and `BreadcrumbList` JSON-LD that parses. | [auto] JSON parse; [tool] Schema Markup Validator. | `seo-table.txt`, `evidence/manual/` |
| DoD-82 | "Save to My Trip" toggles with `aria-pressed`, updates the header badge, is announced in a `role=status` region and survives a reload. | [auto] Playwright. | `states.txt` |
| DoD-83 | My Trip: re-order, remove, clear; the month changes the packing list (days and travellers were removed in v2.4). | [auto] Playwright. | `states.txt` |
| DoD-84 | My Trip works if `localStorage` is unavailable (in-memory fallback, no error). | [auto] storage wrapper uses try/catch; [manual] private-window check. | `src/js/lib/storage.js`, `evidence/manual/` |
| DoD-85 | The photo viewer is a modal `dialog` with an accessible name, focus inside, arrow keys, Escape and focus return. | [auto] Playwright. | `states.txt` |
| DoD-86 | Month finder lists matching places per month and gives an honest message when none match. | [auto] Playwright. | `states.txt` |
| DoD-87 | Destinations list: search, type filter and sort work together; `?q=` and `?cat=` in the address are honoured. | [auto] Playwright. | `states.txt` |
| DoD-88 | The sticky header never covers a focused element (WCAG 2.4.11). | [auto] focus walk on every page at 360 and 1280 px; [manual] keyboard check. | `focus-order.txt` |
| DoD-89 | Text on images has at least 4.5:1 contrast against the brightest pixel behind it, on every page including the 7 destination pages. | [auto] screenshot-based measure. | `contrast.txt` |
| DoD-90 | The source of the pictures is stated honestly (footer, Plan page "Sources & image credits", `ASSETS.md`); `alt` texts describe what is shown. (v2.1 to v2.3: computer-generated images; since v2.4: photographs collected from public web pages.) | [auto] text present; [manual] review. | `design/ASSETS.md`, pages |
| DoD-91 | No page contains the word "prototype" in visible text. | [auto] text search. | `evidence/automated/` |
| DoD-92 | Without JavaScript, every page is readable, navigation works and the destination list falls back to links to the seven pages. | [manual] JavaScript disabled. | `evidence/manual/` |
| DoD-93 | Each page loads only the image sizes it needs (`srcset`/`sizes`); the transferred weight per page is recorded (the 258 exported files are about 17 MB in total). | [auto] file sizes and network log. | `network.txt` |

Items added to explain why: v2.0 left the site looking like a prototype (flat images, few working functions); DoD-80 to DoD-93 make the redesign checkable.

## 10. Items from v2.2 (gallery) – status
The gallery was removed in v2.3. **DoD-94, DoD-95, DoD-96, DoD-97 and DoD-99 are withdrawn.** DoD-98 stays and is now answered for the web-collected photographs.

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-98 | No picture of a third party is used without a licence that allows publication. | [manual] authors confirm. | `design/ASSETS.md` |

## 11. Items added in v2.5 (official tools, slider, fixes)

| ID | Item | Verification | Evidence |
|---|---|---|---|
| DoD-100 | Home slider: 7 pictures, caption link, dots and a Pause button; no automatic start with `prefers-reduced-motion`. | [auto] Playwright; [manual] functional test. | `states.txt`, `extra-checks.txt`, `evidence/manual/functional/` |
| DoD-101 | The Home search box leads to the filtered list (`?q=`); "lake" finds only Ratti Gali Lake. | [auto] + [manual]. | `extra-checks.txt`, `evidence/manual/functional/` |
| DoD-102 | The slider control bar causes no layout shift (CLS 0). | [tool] Lighthouse. | `evidence/manual/lighthouse/` |
| DoD-103 | The accessible name of every link contains its visible text (WCAG 2.5.3). | [tool] Lighthouse, axe. | `evidence/manual/lighthouse/`, `evidence/manual/axe/` |
| DoD-104 | The Nu HTML Checker shows no warning for redundant ARIA (`aria-required` with `required`, `aria-hidden` with `hidden`). | [tool] Nu HTML Checker. | `evidence/manual/validators/` |
| DoD-105 | Visible wording matches behaviour: in My Trip the month changes the packing list; the plan lists one place per day. | [manual] functional test. | `evidence/manual/functional/` |
| DoD-106 | The local server sends text files compressed, so lab results are comparable with GitHub Pages. | [auto] response headers. | `src/server.py` |

Added because: official tools found issues that the own scripts had not (logo link name, layout shift of the slider bar, redundant ARIA), and the functional test showed a wording that promised more than the page does.
