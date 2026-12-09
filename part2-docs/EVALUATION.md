# Evaluation – Discover Kashmir (Part 2)

Version 2.6 (final, official test evidence completed) · 2026-12-06 (earlier versions are kept in `versions/`) · Authors: Mahesh Kumar, Krunal Pandya, Shrey

Evidence paths are relative to the project root. **Rule used: "met" requires checkable evidence; without evidence the item is "not met".** The status is "partly met" when the requirement is covered only in part (for example an official tool was run on some pages, not on all 17) or when only the team's own scripts cover the rest.

**Who ran what.** The code and scripts were drafted with AI assistance (Claude), which could not reach the internet and therefore could not run the official tools. The official tools were run by Mahesh Kumar on his own computer (Windows, Chrome 158 in an Incognito window for Lighthouse; Edge 158; Firefox 161; NVDA) and the reports and screenshots are stored in `evidence/manual/`. The authors' own scripts (`design/source/qa*.py`, Playwright with Chromium) are stored in `evidence/automated/`; they are **not** a replacement for the official tools. Performance numbers are **lab results** (Lighthouse 13.5.0, mobile preset with default throttling, simulated slow 4G, local server), **not field data from real users**.

## 1. Summary

| Group | Met | Partly met | Not met |
|---|---|---|---|
| Guideline items (section 2), 44 | 40 | 3 | 1 |
| DoD items (section 3), 70 | 59 | 8 | 3 |

Gallery items DoD-94 to 97 and DoD-99 (v2.2) were withdrawn when the gallery was removed in v2.3 and are not counted. Official reports now exist for all 17 pages (Lighthouse and Nu HTML Checker), 6 pages (axe), 3 pages (WAVE) and 4 pages (Schema Markup Validator). Main gaps: Neelum Valley mobile LCP is 2.6 s (target 2.5 s); Safari was not tested; two items need the authors themselves (README run-through by a second author, explaining parts); the photographs have no publication licence. Section 4 lists all known limits.

## 2. Course guideline items
| ID | Requirement (short) | Status | Evidence / reason |
|---|---|---|---|
| A1 | PRD.md and DoD.md in the root, defined before development | Met | `PRD.md`, `DoD.md` (v0.1 written before the increments, 2026-11-30; updated to v2.5) |
| A2 | Increments with user stories and "When…, then…" criteria | Met | `PRD.md` §6 (increments 1–11) |
| A3 | PRD and DoD updated after every increment | Met | `PRD.md` §8 decision log (v2.0–v2.5), `DoD.md` §8–§11 (items added after bugs and for new features; gallery items withdrawn) |
| A4 | Every DoD item yes/no with verification method | Met | `DoD.md` §1–§11 |
| A5 | AI-LOG.md with tools and key prompts per increment | Met | `AI-LOG.md` |
| A6 | Every author can explain any part | Not met | Cannot be evidenced by files. The authors tick `evidence/manual/readme-run.md` after explaining parts to each other |
| B1 | ≥ 8 subpages with shared nav; one form with validation; one list/table loaded from data; one interactive component | Met | 17 pages (`src/*.html`); form `contact.html` (`form-states.txt`, functional test 5); list from JSON `destinations.html` (`states.txt`); menu, filter, sort, slider, My Trip, accordion, picture viewer (`states.txt`, functional test 7 of 7 pass) |
| B2 | Stack free but stated and justified in PRD "Technical scope" | Met | `PRD.md` §3 |
| B3 | Stack not changed without updating the PRD | Met | PRD decision log; no change after v0.1 |
| B4 | Third-party libraries meet accessibility requirements | Met | No third-party libraries (`page-weight.txt`, `network.txt`: 0 third-party requests) |
| C1 | Design described (Figma replaced by `design/DESIGN.md`, agreed) | Met | `design/DESIGN.md` (colour pairs with ratios, buttons, forms, focus, tone) |
| C2 | Logo and favicon as SVG; photos as optimised WebP or AVIF in several widths | Met | `src/assets/logo.svg`, `favicon.svg`; `src/assets/img/` (258 files, AVIF + WebP in 3 widths); `html-lint.txt`. The photographs are web-collected, see DoD-98 |
| C3 | Sources in `design/source/` | Met | `design/source/` (`make_real_masters.py`, `make_assets.py`, `build_pages.py`, QA scripts, logo and OG sources; the collected source photographs are kept by the authors and are not in the package because they carry no publication licence) |
| C4 | `design/ASSETS.md` origin and licence of every asset | Met | `design/ASSETS.md` (origin of every picture; states that the photographs carry no publication licence) |
| D1 | Mobile-first at about 360, 768, 1280 px | Met | CSS written mobile-first (`style.css` min-width queries); screenshots `evidence/automated/screenshots/` |
| D2 | No horizontal scroll from 320 px | Met | `reflow.txt` (17 pages × widths, 0 problems); 400 % zoom confirmed by the user (`evidence/manual/keyboard-zoom/`) |
| D3 | Flexbox and/or Grid | Met | `style.css` (Grid for card grids, footer, facts; Flexbox for header, nav, buttons) |
| E1 | WCAG 2.2 AA | Met | axe DevTools 0 issues on 6 pages (`manual/axe/`); WAVE 0 errors and 0 contrast errors on 3 pages (`manual/wave/`); Lighthouse Accessibility 100 on all 17 pages (`manual/lighthouse/`); own checks on all 17: contrast 0 failures in 2,872 text elements (lowest 4.98:1), target size, focus, reflow, text spacing. See DoD-20 for the pages not covered by official tools |
| E2 | Semantic HTML first; ARIA only where needed | Met | Landmarks, native `<dialog>`, `<details>`, `<table>`, form labels; `evidence/manual/aria-review.md` (no ARIA that native HTML could replace; WAVE: no ARIA errors). Author confirmation of the review is pending (A6) |
| E3 | Automated tool (axe or Lighthouse, no errors) + manual keyboard and screen-reader checks | Met | axe, WAVE, Lighthouse (above); keyboard walk by script and by hand (`focus-order.txt`, `manual/keyboard-zoom/`); NVDA test by the user (`manual/nvda/`) |
| E4 | Contrast ≥ 4.5:1; `prefers-reduced-motion` respected | Met | `contrast.txt` (lowest 4.98:1); `states.txt` (transitions and slider autoplay off with reduced motion); CSS `@media (prefers-reduced-motion)` |
| F1 | Nu HTML Checker and CSS Validator pass with no errors | Met | Nu HTML Checker: 0 errors and 0 warnings on all 17 pages (10 pages in the first round, 7 more on 2026-12-06; two warnings were fixed in between). CSS Validator: 0 errors, 32 warnings (explained). `manual/validators/` |
| F2 | Clear folder structure; README with local-run instructions | Partly met | `README.md`, `START-WEBSITE.bat/.command`; the "runs from the README on a clean copy" check by a second author is still to be done (`readme-run.md`) |
| F3 | No API keys, passwords or personal data in files | Met | `secrets-scan.txt` (only a test address in a QA script comment); the authors' names are published on purpose by course rule. Browser screenshots in the evidence are cropped to the page area |
| G1 | Lab measurement, Lighthouse mobile, local server: LCP ≤ 2.5 s, CLS ≤ 0.1, TBT ≤ 200 ms | Partly met | All 17 pages measured (Lighthouse 13.5.0, mobile, default throttling, local server). TBT 0 ms on 16 pages and 20 ms at most on all; CLS 0.031 at most on all 17; LCP 1.4–2.2 s on 16 pages. **Neelum Valley mobile LCP 2.6 s (2.63 s) is 0.13 s over the 2.5 s limit** (Performance 97). `manual/lighthouse/` |
| G2 | Lighthouse (mobile) Performance ≥ 90 on every page | Met | All 17 pages have a Lighthouse mobile result; Performance 97–100 (lowest: Neelum Valley 97). `manual/lighthouse/` |
| G3 | Optimised images (WebP/AVIF, srcset, width/height, lazy loading) and fonts | Met | `html-lint.txt` (every `<picture>` has 3 widths, sizes, width/height, lazy or priority); no web fonts (`network.txt`) |
| G4 | Delivered JavaScript size counts; large libraries justified | Met | 30.9 KB of JavaScript in total, no libraries (`page-weight.txt`) |
| G5 | Lighthouse report for every page in the ZIP; stated as lab results | Met | Lighthouse reports (HTML report, or screenshot for Destinations) for all 17 pages, mobile and desktop; the lab-result statement is in this file. `manual/lighthouse/` |
| H1 | JSON mock data via Fetch through one data module | Met | `src/data/destinations.json`, `src/js/data.js`; request seen in `network.txt` |
| H2 | Loading, error and empty states | Met | `states.txt` (loading, HTTP 500 + retry, empty list, empty search, invalid JSON) |
| H3 | All API endpoints in one config file | Met | `src/js/config.js`; `config-scan.txt`: 0 hard-coded paths elsewhere |
| H4 | Forms send JSON to a mock endpoint; success and error handled | Met | `form-states.txt` (201 / 400 / 422 mock responses; 500, 405 and network error handled); functional test 5 (user): empty form shows errors, filled form shows the success message |
| I1 | Unique title and meta description, one h1, correct hierarchy | Met | `seo-table.txt`, `html-lint.txt`; Lighthouse SEO 100 on all 17 pages |
| I2 | `lang`, canonical URLs (planned production domain), Open Graph | Met | `seo-table.txt`; canonical = GitHub Pages address (no own domain) |
| I3 | sitemap.xml and robots.txt | Met | `src/sitemap.xml` (well-formed, 17 URLs), `src/robots.txt`. On GitHub Pages below a repository path they are fully effective only on a domain root |
| I4 | JSON-LD validated with Schema Markup Validator or Rich Results Test | Met | Schema Markup Validator: 0 errors, 0 warnings on Home (WebSite, TouristDestination), Destinations (ItemList, BreadcrumbList), Ratti Gali Lake (TouristAttraction, BreadcrumbList) and Contact (ContactPage, BreadcrumbList). The other destination pages use the same generated template; all pages parse as JSON (`seo-table.txt`). `manual/schema/` |
| J1 | Tested in Chrome, Firefox, Safari, Edge | Partly met | Chrome 158 (all tests), Edge 158 and Firefox 161 (Home and Neelum Valley, screenshots in `manual/browsers/`). Safari not tested |
| J2 | First page lists all real authors | Met | `index.html` "Project team" |
| J3 | Header states students / teaching only | Met | Notice inside `<header>` on every page (`html-lint.txt`) |
| J4 | Git; repository link in README | Met | `README.md` (repository and live site links) |
| K1 | EVALUATION.md marks every criterion and DoD item | Met | this file |
| K2 | Checkable evidence for each | Met | Evidence file or reason given in every row; official-tool reports in `evidence/manual/`, own results in `evidence/automated/` |
| K3 | Half-page reflection | Met | Section 5 below (draft; the authors should rewrite it in their own words) |

## 3. Definition of Done items
| ID | Item | Status | Evidence / reason |
|---|---|---|---|
| DoD-01 | All HTML pass the Nu HTML Checker, no errors | Met | 0 errors and 0 warnings on all 17 pages (see F1) |
| DoD-02 | CSS passes the CSS Validator, no errors | Met | 0 errors, 32 warnings (23 CSS-variable notices, 8 same-colour, 1 vendor prefix) |
| DoD-03 | No duplicate ids / broken references / missing alt | Met | `html-lint.txt` |
| DoD-04 | Links and paths resolve | Met | `html-lint.txt` |
| DoD-05 | No console errors at 360/768/1280 | Met | `console.txt`; user's DevTools console clean on Home (27 requests, 1.0 MB, Incognito); DevTools Issues 0 on all 17 pages (own Audits-protocol run) after the lazy-image fix |
| DoD-06 | README run-through on a clean copy | Not met | Template only (`readme-run.md`) |
| DoD-07 | No secrets or personal data | Met | `secrets-scan.txt` |
| DoD-08 | No node_modules in ZIP | Met | `zip-listing.txt` (regenerated for the final ZIP) |
| DoD-10 | No horizontal scroll at 320 px | Met | `reflow.txt` |
| DoD-11 | Layouts match DESIGN.md at 360/768/1280 | Met | Screenshots in `evidence/automated/screenshots/`; checked by eye at 360 and 1280 px during the functional test |
| DoD-12 | Flexbox/Grid layout | Met | `style.css` |
| DoD-13 | 200 % text / 400 % zoom | Met | `zoom200-*.png`, `zoom400-*.png` (own); user's 200 % screenshots and written 400 % confirmation (`manual/keyboard-zoom/`) |
| DoD-20 | axe / Lighthouse 0 violations on every page | Met | Lighthouse Accessibility 100 on all 17 pages (mobile and desktop); axe 0 issues on 6 pages; WAVE 0 errors on 3 pages |
| DoD-21 | Keyboard-only, focus visible, not hidden | Met | `focus-order.txt` (708 stops at 1280 px, 572 at 360 px, 0 problems); user: Tab order, focus ring, Esc, Enter confirmed |
| DoD-22 | Contrast | Met | `contrast.txt` (2,872 elements, 0 failures, lowest 4.98:1); axe and WAVE: no contrast errors |
| DoD-23 | Target size | Met | `target-size.txt`: 1,244 controls measured; 60 stand-alone links are 38 px high (between 24 and 43 px, none below 24 px, so WCAG 2.5.8 is met); all buttons, chips and menu items reach 44 px |
| DoD-24 | h1, headings, landmarks, skip link | Met | `html-lint.txt`; WAVE structure; first Tab stop is "Skip to main content" |
| DoD-25 | Alt text | Partly met | Presence checked by script and by axe/Lighthouse; wording review by an author pending |
| DoD-26 | Form labels, errors, kept data | Met | `form-states.txt` |
| DoD-27 | Status messages announced | Partly met | `role="status"` regions verified in the DOM (`states.txt`); NVDA announced "pressed" for Save; other messages not heard separately |
| DoD-28 | Screen-reader test | Partly met | NVDA by the user: headings (H), Tab stops and Save button read correctly. Contact form and menu not described in the report; no VoiceOver |
| DoD-29 | Reduced motion | Met | `states.txt`, CSS |
| DoD-30 | Text spacing | Met | `reflow.txt` |
| DoD-31 | ARIA review | Partly met | `aria-review.md` completed by the drafting AI; author confirmation pending |
| DoD-40 | List built from JSON via fetch | Met | `states.txt`, `network.txt` |
| DoD-41 | Loading/error/empty states | Met | `states.txt` |
| DoD-42 | Endpoints only in config.js | Met | `config-scan.txt` |
| DoD-43 | Form sends JSON to mock endpoint | Met | `form-states.txt`; user's test: success message from the mock server |
| DoD-44 | No third-party requests | Met | `network.txt` |
| DoD-50 | Unique title/description, lang, one h1 | Met | `seo-table.txt` |
| DoD-51 | Canonical and Open Graph | Met | `seo-table.txt` |
| DoD-52 | Sitemap and robots | Met | `seo-table.txt` |
| DoD-53 | JSON-LD validated | Met | Schema Markup Validator 0 errors, 0 warnings on 4 pages (`manual/schema/`); all pages parse as JSON |
| DoD-60 | Lighthouse LCP/CLS/TBT on every page | Partly met | All 17 pages measured: CLS ≤ 0.031, TBT ≤ 20 ms, LCP ≤ 2.2 s except Neelum Valley mobile 2.63 s |
| DoD-61 | Lighthouse Performance ≥ 90 on every page | Met | All 17 pages measured, mobile Performance 97–100 |
| DoD-62 | Images WebP/AVIF, 3 widths, lazy; no web fonts | Met | `html-lint.txt`, `network.txt` |
| DoD-63 | JavaScript measured; no library | Met | `page-weight.txt` (30.9 KB) |
| DoD-64 | < 100 KB HTML+CSS+JS per page | Met | `page-weight.txt` (71.8–84.0 KB, uncompressed) |
| DoD-65 | Lighthouse report per page in ZIP + lab-results statement | Met | Lighthouse report or screenshot for all 17 pages in `manual/lighthouse/`; lab-results statement present |
| DoD-66 | Own lab proxy timing recorded | Met | `load-timing.txt` (own proxy, unthrottled, not Lighthouse) |
| DoD-67 | No layout shift from script-dependent classes | Met | `load-timing.txt` CLS 0 at 360 px on 17 pages; Lighthouse CLS 0 on 7 pages, 0.014 on My Trip (limit 0.1). Home was 0.037 before the slider-bar fix |
| DoD-70 | Authors on first page | Met | `index.html` |
| DoD-71 | Students/teaching note in header | Met | `html-lint.txt` |
| DoD-72 | Four browsers | Partly met | Chrome, Edge, Firefox (Home, Neelum); Safari not tested |
| DoD-73 | Repository and live links in README | Met | `README.md` |
| DoD-74 | PRD, DoD, AI-LOG, EVALUATION final and current | Met | All dated 2026-12-06 (v2.5) |
| DoD-75 | DESIGN.md, ASSETS.md, SVG logo/favicon, sources | Met | `design/` |
| DoD-76 | Every author can explain any part | Not met | Not evidenced by files |
| DoD-80 | 17 pages with unique title/description, one h1, canonical, Open Graph, in sitemap | Met | `html-lint.txt`, `seo-table.txt`, `src/sitemap.xml` |
| DoD-81 | Destination JSON-LD parses | Met | Destination pages: TouristAttraction + BreadcrumbList validated on Ratti Gali Lake (`manual/schema/`); same template for the other six; all parse as JSON |
| DoD-82 | Save to My Trip: aria-pressed, badge, status message, survives reload | Met | `states.txt`; user's functional test 3 (also saving from the Destinations page) PASS |
| DoD-83 | My Trip: re-order, remove, clear; month changes the packing list | Met | `states.txt`, `extra-checks.txt` (packing list differs January vs July); functional test 4 PASS |
| DoD-84 | My Trip works without localStorage | Partly met | storage wrapper with in-memory fallback (`src/js/lib/storage.js`); private-window test pending |
| DoD-85 | Picture viewer: modal, name, arrow keys, Escape, focus return | Met | `states.txt`, `extra-checks.txt` |
| DoD-86 | Month finder | Met | `states.txt` |
| DoD-87 | Search + filter + sort, ?q and ?cat | Met | `states.txt`; functional tests 1 and 2 PASS (search "lake" finds only Ratti Gali Lake) |
| DoD-88 | Sticky header never covers focus | Met | `focus-order.txt` (0 problems); 200 % zoom screenshots with focus ring |
| DoD-89 | Text on images ≥ 4.5:1 on all 17 pages | Met | `contrast.txt` (worst-case pixel method) |
| DoD-90 | Source of pictures stated honestly; alt texts describe the picture | Met | Footer on every page, Plan page "Sources & image credits", `design/ASSETS.md`; `wording.txt` |
| DoD-91 | No "prototype" in visible text | Met | `wording.txt` |
| DoD-92 | Usable without JavaScript | Partly met | `no-js.txt`: navigation and destination pages work; list, planner, finder and form need JavaScript and say so |
| DoD-93 | Each page loads only the image sizes it needs | Met | `srcset`/`sizes` on every picture; `load-timing.txt` (Home 273 KB transferred at 360 px). All 258 exported files are about 17 MB in total |
| DoD-98 | No third-party pictures without a licence allowing publication | Not met | The photographs were collected from public web pages and carry no publication licence (`design/ASSETS.md`, footer credit). The teacher's guidance, as reported by the authors, is that real photographs are not required. Replace before the site is made public |
| DoD-100 | Home slider: 7 pictures, caption link, dots, Pause; no autoplay with reduced motion | Met | `states.txt`, `extra-checks.txt`; functional test 6 PASS |
| DoD-101 | Hero search leads to the filtered list (?q=) | Met | `extra-checks.txt` ("lake" gives 1 result); functional test 1 PASS |
| DoD-102 | No layout shift from the slider control bar | Met | Lighthouse CLS 0.037/0.042 → 0 (`manual/lighthouse/`) |
| DoD-103 | Accessible name of every link contains its visible text (WCAG 2.5.3) | Met | Logo link fixed; Lighthouse Accessibility 100 after the fix |
| DoD-104 | No redundant ARIA warnings in the Nu HTML Checker | Met | `aria-hidden` on a hidden badge and `aria-required` with `required` removed; all 17 pages clean |
| DoD-105 | Visible wording matches behaviour (My Trip: month changes the packing list; plan is one place per day) | Met | Wording patch 7 (index, trip, plan); functional test 4 note |
| DoD-106 | Local server sends text files compressed, like GitHub Pages | Met | `src/server.py` (gzip); CSS 34 KB → 7.6 KB |

## 4. Known limits (stated honestly)
1. The photographs were collected from public web pages for this teaching project. They carry no licence for publication and some source images are small and look soft when enlarged. Replace them with own or licensed photographs before the site is published (`design/ASSETS.md`).
2. Neelum Valley mobile LCP is 2.6 s (2.63 s) in the saved Lighthouse report, 0.13 s above the 2.5 s target. Cause: the largest hero picture of that page (63 KB AVIF) combined with Lighthouse's slow-4G simulation. A lighter re-encode was prepared (about 34 KB) and not applied by decision of the authors.
3. Lighthouse and the Nu HTML Checker were run on all 17 pages; axe on 6 and WAVE on 3 pages; the Schema Markup Validator on 4 pages (Home, Destinations, Ratti Gali Lake, Contact). The other pages come from the same templates and were covered by Lighthouse accessibility and the own scripts.
4. Run-to-run variance: three repeat Home mobile runs on a heavily loaded computer gave Performance 87, 90 and 88 (LCP 3.7–3.8 s); the saved runs on a quiet machine gave 99. Lighthouse numbers are lab results and vary with the machine.
5. Browsers: Safari was not tested; Firefox and Edge were checked on Home and Neelum Valley only. Screen reader: one tester, NVDA only.
6. The CSS Validator reports 32 warnings, all intentional: 23 "CSS variables are not statically checked", 8 "same colour for background and border" and 1 vendor prefix (`-webkit-text-size-adjust`).
7. 60 stand-alone links are 38 px high (below the 44 px goal; above the WCAG 2.5.8 minimum of 24 px).
8. Lighthouse lab hints that were not acted on: render-blocking CSS (about 300 ms), no cache lifetime (the local server sends no cache headers) and CSS minification (about 6 KB; the CSS is kept readable on purpose).
9. The README run-through by a second author and "every author can explain any part" are not evidenced by files; they need the authors.
10. Destination and guidance texts are short editorial texts that were not checked against official tourism sources. The site is not an official tourism or safety advisory.
11. My Trip: the month changes the packing list; the day-by-day plan lists one saved place per day and does not depend on the month.

## 5. Reflection (draft prepared with AI help – authors, please rewrite in your own words)
Part 2 turned the five-page prototype into a 17-page site with a data layer, a validated form, a working My Trip planner and a structure that a Laravel backend can take over: data in JSON behind one module, endpoints in one config file, one small script per page. Writing the PRD and DoD first helped: every later decision had a yes/no test, and problems found while checking became new DoD items instead of being forgotten. In v2.5 the official tools found real issues that our own scripts had not: a logo link whose accessible name did not contain its visible text, a layout shift caused by the slider bar, two redundant ARIA attributes and an invalid `clip` rule. All were fixed and the tools were run again.

What worked well: keeping the stack small. With no framework, no web fonts and 31 KB of JavaScript, every page is 72–84 KB before images, and Lighthouse gave Accessibility, Best Practices and SEO 100 on all 17 pages, with Performance between 97 and 100. Native elements (`dialog`, `details`, `table`, form labels) gave keyboard and screen-reader behaviour for free, and NVDA read the headings, links and the pressed state of the Save button correctly.

What is still weak: axe covers 6 and WAVE 3 pages, the Neelum Valley page is slightly over the mobile LCP target because of its heavy hero picture, Safari was not tested, and the photographs were collected from the web and are not licensed for publication. Next steps: replace the photographs with own or licensed ones, test in Safari, replace the mock endpoint and the JSON file with a Laravel API, and check the texts against official sources.
