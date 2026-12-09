# Product Requirements Document (PRD) – Discover Kashmir

| | |
|---|---|
| Project | Discover Kashmir – tourism website (Internet Technologies – Client Side, Part 2: Realisation) |
| Authors | Mahesh Kumar, Krunal Pandya, Shrey |
| Professor | Ing. Petr Benda, Ph.D. |
| Version | 2.5 (2026-12-06). History: first written 2026-11-30 as v0.1; v2.0 first delivery; v2.1 redesign and front-end functions (increment 9); v2.2 gallery (increment 10, withdrawn); v2.3–v2.5 real photographs, home slider, official test results and fixes (increment 11, decision log) |
| Status of the document | Living document. Statuses in section 6 and the decision log in section 8 are kept current. |

## 1. Product overview

**Product.** Discover Kashmir is an informational tourism website about Neelum Valley and nearby areas of Pakistan-administered Kashmir. It helps a first-time visitor choose destinations, understand the local culture, see which outdoor activities exist and prepare a trip responsibly.

**Origin.** Part 1 produced the analysis, sitemap, storyboards, wireframes, use cases and a five-page prototype (HTML, CSS, small JavaScript). Part 2 turns that prototype into the realised front end for this semester and prepares it for a backend and third-party APIs next semester. The PRD is written after the Part 1 prototype and before the Part 2 increments; it is not back-dated.

**Audience (unchanged from Part 1).** First-time visitors, independent travellers and people interested in the region's heritage, on phones, tablets and desktop computers, including users of keyboards and screen readers.

**Goals**
1. A fully responsive (mobile, tablet, desktop) website of at least eight pages (17 are delivered: nine content pages, seven destination pages and My Trip).
2. Accessible to WCAG 2.2 level AA, built on semantic HTML with WAI-ARIA only where native HTML is not enough.
3. Valid HTML5 and CSS3, built with Flexbox and CSS Grid.
4. Fast pages: small files, optimised images, no render-blocking third-party code.
5. Ready for a Laravel/PHP backend and third-party APIs next semester: content data separated from markup, one data module, one configuration file, loading/error/empty states, and a form that sends JSON to a mock endpoint.
6. Technical SEO in place on every page.
7. A traceable process: this PRD, the DoD, an AI usage log and an evidence-based evaluation.

**Non-goals (this semester).** Real backend, database, authentication, bookings, payments, live weather or route data, user accounts, content management, translation into other languages. The website is an educational prototype and not an official tourism or safety advisory.

## 2. Team and process

- **Authors:** Mahesh Kumar, Krunal Pandya, Shrey. Every author must be able to explain any part of the project at the defence.
- **AI-assisted development:** Claude (Anthropic) was used to draft code, documents and diagrams. Tools and key prompts per increment are in `AI-LOG.md`. The team reviews and is responsible for the result.
- **Increments:** the work is split into eleven increments (section 6). After each increment the PRD status and the decision log are updated, and the DoD is extended with items learned from bugs (section 7 of `DoD.md`).
- **Versions:** every delivered state is kept as a new version (v2.0, v2.1, …); earlier versions are not overwritten. The Part 1 submission is v1.4.
- **Repository:** https://github.com/maheshmalhi112/Kashmir_Tourism_Website. The live website is published with GitHub Pages at https://maheshmalhi112.github.io/Kashmir_Tourism_Website/Part2/ (the project has no other domain; this address is the planned production address used for canonical URLs).

## 3. Technical scope

### 3.1 Stack and justification (requirement B2, B3)

| Choice | Decision | Justification |
|---|---|---|
| Markup | Plain HTML5 | Best basis for accessibility and SEO; no build step; every author can read it. |
| Styling | Plain CSS3 (custom properties, Flexbox, Grid), mobile-first | No framework output to audit; small file; full control of contrast, focus and target sizes. |
| Behaviour | Plain JavaScript (ES modules), no framework, no libraries | Only a menu, a filter, a dialog and a form are needed. Small download, nothing to keep updated. |
| Data | JSON files in `data/`, loaded with the Fetch API through one data module | Mirrors a later REST/JSON backend; required by the guidelines (H1). |
| Images | SVG for logo and favicon; photographs (collected from public web pages, see `design/ASSETS.md`) cut to one shape and exported as AVIF and WebP in three widths | Small downloads on mobile; modern formats with a WebP fallback. |
| Third-party UI libraries | None | Avoids unaudited accessibility problems (B4). |
| Frameworks / CSS frameworks / static site generators | None | Not required; the team prefers fewer moving parts. |
| Local server | Python's `http.server` or PHP's built-in server (one command), plus an optional dependency-free mock-endpoint script | `fetch()` does not work from `file://`; the README explains this. |

The stack must not change without updating this section (B3).

### 3.2 Structure prepared for a Laravel (MVC) backend

This is a design goal, not a requirement of the course.

| MVC role | Where it lives now | Where it goes in Laravel |
|---|---|---|
| Model / data | `data/*.json`, `js/data.js` | Eloquent models and a JSON API; `js/data.js` keeps the same functions and only the endpoints change. |
| View | Page templates `*.html` with shared header/footer blocks marked `<!-- partial:header -->` | Blade layouts and `@include` partials. |
| Controller | `js/pages/*.js` (one small controller per page) | Laravel controllers and routes; browser code stays as progressive enhancement. |
| Configuration | `js/config.js` (all endpoints and feature switches) | `.env` and `config/` values exposed to the page. |

### 3.3 Constraints
- No API keys, passwords or personal data in any project file (F3).
- No `node_modules` and no installed dependencies in the ZIP.
- Current versions of Chrome, Firefox, Safari and Edge.
- Breakpoints (mobile-first): base styles for 320 px and up, tablet from 768 px, desktop navigation from 1024 px, wide desktop from 1280 px. Design widths: 360, 768 and 1280 px.

## 4. Pages (requirement B1)

| # | Page | File | Purpose |
|---|---|---|---|
| 1 | Home | `index.html` | Hero slider with 7 pictures (one per destination, caption link, dots, Pause), search box and type chips, featured destinations, month finder, how it works, project team, teaching-purpose statement. |
| 2 | Destinations | `destinations.html` | Searchable, filterable, sortable destination list loaded from JSON; every card links to its own page; save to My Trip. |
| 3 | Culture & Heritage | `culture.html` | Heritage, food, handicrafts, respectful travel. |
| 4 | Adventure & Activities | `adventure.html` | Activity types with links to safety guidance. |
| 5 | Plan Your Trip | `plan.html` | Hub for trip preparation, accommodation advice, sources and image credits. |
| 6 | Routes & Transport | `routes.html` | What to check before choosing a route. |
| 7 | Seasonal Planning | `seasons.html` | Conditions to check, in a data table. |
| 8 | Safety & Permits | `safety.html` | Safety topics (accordion), restrictions, emergency planning. |
| 9 | Contact & Support | `contact.html` | Trip enquiry form with validation (mock endpoint); where to find real support. |
| 10 | My Trip | `trip.html` | Saved places, month of travel, one-place-per-day plan, seasonal packing checklist, copy/download/print. |
| 11–17 | Destination pages (7) | `destination-<id>.html` | One page per place: highlights, planning tips, quick facts, month bar, picture viewer, related places, save to My Trip. Generated from `data/destinations.json`. |

Home plus sixteen further pages. Shared navigation on every page. The form is on page 9, the list loaded from data on page 2, the interactive components (picture viewer, accordion, filter chips, slider, menu, My Trip) on the Home, destination, Safety and My Trip pages and in the header.

## 5. Requirements and traceability

The guideline IDs (A1–K3) come from the course brief. "Where" shows the PRD increment that delivers them. Evidence for each is collected in `EVALUATION.md`.

| ID | Requirement (short) | Increment |
|---|---|---|
| A1–A6 | PRD, DoD, increments with user stories, PRD/DoD updates, yes/no DoD items, AI log, authors can explain | 1, all, 8 |
| B1–B4 | ≥ 8 subpages, form with validation, list from data, interactive component; stack stated; no unaudited libraries | 2, 3, 4 |
| C1–C4 | Design described in `design/DESIGN.md` (Figma not required by agreement); SVG logo/favicon; WebP/AVIF in several widths; `ASSETS.md` | 2, 7 |
| D1–D3 | Mobile-first responsive; no horizontal scroll from 320 px; Flexbox/Grid | 2 |
| E1–E4 | WCAG 2.2 AA; semantic HTML first; automated + manual checks; contrast 4.5:1; reduced motion | 5 |
| F1–F3 | Valid HTML/CSS; structure and README; no keys or personal data | 5, 8 |
| H1–H4 | JSON + Fetch data module; loading/error/empty states; one config file; form sends JSON to mock endpoint | 3, 4 |
| I1–I4 | Unique title/description, one h1; lang, canonical, Open Graph; sitemap.xml, robots.txt; JSON-LD | 6 |
| J1–J4 | Four browsers; authors on first page; student/teaching note in header; repository link | 2, 5, 8 |
| K1–K3 | `EVALUATION.md` with evidence and reflection | 8 |
| G1–G5 | Performance (section G of the brief): lab measurement with Lighthouse (mobile preset, default throttling) on the production version served by a local HTTP server, never `file://`: LCP ≤ 2.5 s, CLS ≤ 0.1, TBT ≤ 200 ms; Lighthouse Performance ≥ 90 on every page; optimised WebP/AVIF images with `srcset`, width/height, lazy loading, and optimised fonts; JavaScript size counted and any large library justified; Lighthouse report for every page in the ZIP, labelled as lab results | 7, 8 |

Section G was first excluded by the team and then restored on 2026-11-30 (see decision log).

## 6. Increments, user stories and acceptance criteria

Status values: **planned**, **in progress**, **done (evidence)**, **partly done**, **not done**. Statuses are updated after every increment.

### Increment 1 – PRD and DoD
**User story.** As a team, we want written requirements and a definition of done before coding so that everyone knows when the work is finished.
- When the PRD and DoD are opened from the project root, then both exist as `PRD.md` and `DoD.md`.
- When any DoD item is read, then it can be answered yes or no and names how it is verified.
- When an increment ends, then the PRD status and the decision log are updated.
**Status:** done (this document, `DoD.md`).

### Increment 2 – Foundation: structure, design tokens, navigation, responsive layout
**User story.** As a visitor on any device, I want a consistent, readable layout and a navigation that works so that I can reach every page.
- When the page is opened at 320 px width, then there is no horizontal scrolling and no content is cut off.
- When the viewport is below 1100 px, then the navigation is behind a "Menu" button that reports its expanded state and closes with Escape; from 1100 px the links are shown inline (v2.0: 1024 px; changed in v2.1 because seven items, including My Trip, need more width).
- When the viewport is 768 px or wider, then card grids use two columns, and from 1280 px three columns.
- When any page is opened, then the header contains the note that the project was created by students and is used for teaching purposes only.
- When the page is opened, then the logo and favicon are SVG files.
**Status:** done (own-script evidence in `evidence/automated/`; see `EVALUATION.md` for items still needing official tools).

### Increment 3 – Pages and content
**User story.** As a visitor, I want information about destinations, culture, activities and trip planning on separate pages so that I can find things quickly.
- When the site is opened, then the pages exist and each is reachable from the navigation, the footer or a page hub.
- When the Home page is opened, then it lists the names of all authors (Mahesh Kumar, Krunal Pandya, Shrey).
- When a card link is selected, then it leads to a section or page that matches the card text.
**Status:** done (own-script evidence in `evidence/automated/`; see `EVALUATION.md` for items still needing official tools).

### Increment 4 – Data layer and destinations list
**User story.** As a visitor, I want to search and filter destinations and see details so that I can choose a place.
- When the Destinations page loads, then the list is built from `data/destinations.json` using `fetch` through the data module and shows "Loading destinations…" while waiting.
- When the data request fails, then an error message with a retry button appears and the rest of the page still works.
- When the search or filter matches nothing, then an empty-state message is announced.
- When "Details" is selected on a card, then a modal dialog opens with focus inside, Escape closes it, and focus returns to the button.
- When the endpoints are changed in `js/config.js`, then no component code needs to change.
**Status:** done (own-script evidence in `evidence/automated/`; see `EVALUATION.md` for items still needing official tools).

### Increment 5 – Contact form with validation and mock endpoint
**User story.** As a visitor, I want to send a trip enquiry and be told clearly if something is wrong so that I can fix it.
- When the form is submitted with missing or invalid fields, then an error summary receives focus, each invalid field shows a message linked with `aria-describedby`, and nothing is sent.
- When the form is valid, then the data is sent as JSON to the mock endpoint and a success message is announced.
- When the endpoint returns an error or cannot be reached, then an error message is announced and the entered data is kept.
- When the form is used, then fields have visible labels and correct `autocomplete` values.
**Status:** done (own-script evidence in `evidence/automated/`; see `EVALUATION.md` for items still needing official tools).

### Increment 6 – Technical SEO
**User story.** As the owner, I want search engines to understand each page so that it can be found.
- When any page source is read, then it has a unique `title` and `meta description`, `lang`, one `h1`, a canonical URL and Open Graph tags.
- When `/sitemap.xml` and `/robots.txt` are opened, then both exist and list all pages (17).
- When the JSON-LD is pasted into the Schema Markup Validator, then it reports no errors.
**Status:** done (own-script evidence in `evidence/automated/`; see `EVALUATION.md` for items still needing official tools).

### Increment 7 – Accessibility hardening and performance preparation
**User story.** As a user of assistive technology or a slow connection, I want a site that works for me.
- When the site is used with the keyboard only, then every function is reachable, focus is always visible and never hidden behind other content.
- When contrast is measured, then all text is at least 4.5:1 and interface components at least 3:1.
- When `prefers-reduced-motion` is set, then animations and transitions are switched off.
- When images are loaded, then they are WebP/AVIF in several widths with width and height set, and below-the-fold images load lazily.
- When Lighthouse (mobile, default throttling) is run on every page served locally, then LCP ≤ 2.5 s, CLS ≤ 0.1, TBT ≤ 200 ms and Performance ≥ 90, and the report is saved in `evidence/manual/lighthouse/`.
- When a page is loaded, then HTML + CSS + JavaScript stay below 100 KB per page, no JavaScript library or web font is loaded, and no third-party request is made (so no large library needs justifying, G4).
**Status:** done (own-script evidence in `evidence/automated/`; see `EVALUATION.md` for items still needing official tools).

### Increment 8 – Evaluation and submission
**User story.** As the teacher, I want evidence for every claim so that I can check the result.
- When `EVALUATION.md` is opened, then every acceptance criterion and DoD item is marked met, partly met or not met, with evidence a reader can check.
- When the ZIP is unzipped, then the website runs by following only the README.
- When the ZIP is inspected, then it contains no `node_modules`, API keys or personal data.
**Status:** partly done – documents and ZIP written; official validators, Lighthouse, screen-reader and Firefox/Safari/Edge evidence still to be added by the authors.

### Increment 9 – v2.1 redesign: modern look, realistic imagery, fully working front end
**Trigger.** After v2.0 a reviewer said the site still looked like a prototype: images looked like flat drawings, the design was not modern enough and the front end was not fully functional.
**User story.** As a visitor, I want a modern, image-led site where every control does something useful so that planning a trip feels like using a real product.
- When any page is opened, then a sticky header, hero image, cards and footer follow one modern design (see `design/DESIGN.md`), and nothing on the site is labelled "prototype".
- When a destination card is selected, then its own page opens (`destination-<id>.html`) with highlights, tips, quick facts, a month bar, a photo viewer and related places.
- When "Save to My Trip" is pressed on a card or destination page, then the button reports `aria-pressed="true"`, the header badge shows the count, the change is announced in a status region, and the list is still there after reloading the page.
- When My Trip is opened, then the saved places can be re-ordered, noted and removed; the month changes the packing list (v2.4 removed days and travellers; the plan lists one place per day); the plan can be copied, downloaded as text or printed; the list can be cleared.
- When a month is chosen in the month finder (Home, Seasonal Planning), then the places that usually suit that month are shown, and an honest message is shown when none do.
- When the Destinations list is used, then search, type filter and sort (name, type, easiest first) work together; the address can carry `?q=` and `?cat=` (the Home page search and type chips use this).
- When a destination picture is selected, then a modal viewer opens with focus inside, arrow keys move between pictures, Escape closes it and focus returns to the picture.
- When the page is scrolled, then a back-to-top button appears; the sticky header never hides focused content (WCAG 2.4.11).
- When images are looked at, then the site states honestly where they come from (v2.1 used computer-generated landscapes; since v2.4 they are photographs collected from public web pages, credited in the footer and on the Plan page).
**Status:** done (own-script evidence in `evidence/automated/`: 49 behaviour checks; see `EVALUATION.md`). Official tools, screen reader and other browsers are still to be run by the authors.

### Increment 10 – v2.2 photo gallery (withdrawn)
A gallery page with 27 pictures, a credit line per picture and a slideshow was built in v2.2 and **removed again in v2.3** at the reviewer's request (gallery page, navigation link, Home strip). Its DoD items DoD-94 to 97 and DoD-99 are withdrawn; DoD-98 (no unlicensed pictures) stays.
**Status:** withdrawn.

### Increment 11 – v2.3 to v2.5: real photographs, Home slider, official tests and fixes
**Trigger.** The reviewer wanted real pictures of every place, a Home slider, a simpler My Trip and evidence from the official tools.
**User story.** As a visitor, I want real pictures and a clear, working planner; as the teacher, I want checkable official evidence.
- When the Home page is opened, then a slider shows 7 pictures (one per destination) behind the heading, with a caption link, dots and a Pause button; with `prefers-reduced-motion` it does not start by itself.
- When the search box on Home is used with "lake", then the Destinations list shows only Ratti Gali Lake.
- When any picture is shown, then it is a photograph cut to 16:10 (slider 16:9), served as AVIF/WebP in three widths; the footer and the Plan page say that the pictures were collected from public web pages and credit belongs to the photographers.
- When My Trip is opened, then only the month of travel can be chosen; the packing list follows the month; the plan lists one saved place per day.
- When the official tools are run (Lighthouse, W3C HTML and CSS, axe, WAVE, keyboard, zoom, Firefox/Edge, NVDA, functional pass), then every finding is fixed or explained: logo link name, slider-bar layout shift, redundant ARIA, `clip` rule, local gzip, wording of the My Trip text.
**Status:** done for the features; official evidence is partly complete (see `EVALUATION.md` section 4 for what is missing).

## 7. Non-functional requirements

| Area | Requirement |
|---|---|
| Accessibility | WCAG 2.2 level AA; semantic landmarks; skip link; target size ≥ 44 px (minimum 24 px by WCAG 2.5.8); focus not obscured (2.4.11); consistent navigation and help (3.2.3, 3.2.6); status messages announced (4.1.3). |
| Performance (brief G1–G5) | Lighthouse mobile preset with default throttling, on the production version served by a local HTTP server (not `file://`): LCP ≤ 2.5 s, CLS ≤ 0.1, TBT ≤ 200 ms, Performance ≥ 90 on every page (measured on all 17 pages, see `EVALUATION.md`). Images WebP/AVIF with `srcset`, width and height, lazy loading below the fold. Team budget: HTML + CSS + JS < 100 KB per page, no JS library, no web fonts (system font stack), no third-party requests. Results are lab results, not field data. |
| Browsers | Current Chrome, Firefox, Safari, Edge. |
| Security/privacy | No keys or personal data in files; the form sends only to the mock endpoint; no cookies, trackers or analytics. |
| Maintainability | Clear folder structure; comments in CSS and JS; one config file; one data module. |

## 8. Decision log and changes since Part 1

| Date | Decision | Reason |
|---|---|---|
| 2026-11-30 | Keep plain HTML, CSS, JavaScript; no frameworks. | See 3.1. |
| 2026-11-30 | Keep JSON data and `fetch` for the destinations list (not static only). | Required by H1–H4 and B1. |
| 2026-11-30 | Figma is not used; the design is described in `design/DESIGN.md`. | Agreed by the team. |
| 2026-11-30 | The five-page structure of Part 1 grows to nine pages; Contact & Support is no longer only a section of Plan Your Trip. | B1 requires at least eight subpages and a form. |
| 2026-11-30 | The Part 1 wireframes and storyboards remain the design base; new pages follow the same patterns. | Continuity with Part 1. |
| 2026-11-30 | Navigation: menu button below 1024 px (not 700 px as in Part 1). | Six items need more width; mobile-first breakpoints. |
| 2026-11-30 | Section G (performance) restored after the brief was re-sent; the earlier exclusion is withdrawn. Targets are those of G1–G5. | The teacher requires it. |
| 2026-11-30 | No JS libraries and no web fonts (system font stack). | G3/G4: smallest possible delivered size. |

| 2026-11-30 | Increment 7 finding: navigation uses a tiny inline script in `<head>` to switch `no-js` to `js` before first paint. | Avoids layout shift (CLS 0.27 → 0). |
| 2026-11-30 | Header is not sticky. (**Reversed in v2.1, see below.**) | A sticky header can hide focused content (WCAG 2.4.11). |
| 2026-11-30 | The form falls back to a simulated success when the mock endpoint answers 404, 405 or 501 (static hosting). | Lets the GitHub Pages site demonstrate the flow; clearly labelled as simulated. |
| 2026-11-30 | Nav labels are shortened (Culture, Adventure) while page titles stay full. | Six links must fit at 1024 px. |
| 2026-11-30 | Tooling: own QA scripts added to `design/source/`; they do not replace axe/Lighthouse/W3C tools. | No network in the drafting environment. |

| 2026-11-30 | v2.1: the header is sticky again, with `scroll-padding-top` and a focus-order test that checks no focused element is covered by it. | Modern look and easy navigation; WCAG 2.4.11 is covered by the test (`focus-order.txt`). |
| 2026-11-30 | v2.1: images are replaced by computer-generated landscape images (`make_photos.py`) and are declared as such. | Real photographs could not be downloaded in the authors' work environment, and unlicensed photos are a legal risk. Replacement steps are in `design/ASSETS.md`. |
| 2026-11-30 | v2.1: My Trip is stored in `localStorage` only; nothing is sent to a server. | Front-end-only function now; later a Laravel backend can store it per user. |
| 2026-11-30 | v2.1: destination detail pages are generated from `data/destinations.json` by `build_pages.py`. | One source of truth; each place gets its own indexable URL, title, description and JSON-LD (`TouristAttraction`). |
| 2026-11-30 | v2.1: the details dialog on the list is dropped; cards link to the destination pages. | A page is better for SEO, sharing and the back button than a dialog. The native dialog is kept for the photo viewer. |
| 2026-11-30 | v2.1: navigation switches to inline links at 1100 px (was 1024 px). | Seven items including My Trip. |

| 2026-12-05 | v2.2: pictures of a commercial site are not copied; the gallery and import tool support own or licensed photographs with a credit line. | Copyright: the example site states all rights reserved and gives no licence for its photos. |
| 2026-12-05 | v2.2: the slideshow is hidden when `prefers-reduced-motion` is set and always has a Pause button. | WCAG 2.2.2 Pause, Stop, Hide. |
| 2026-12-05 | v2.3: gallery page, Home "Kashmir in pictures" strip and gallery links removed. | Reviewer request; destination pages keep their own small viewer. |
| 2026-12-05 | v2.4: photographs collected from public web pages replace the generated images; Home slider with 7 pictures; My Trip keeps only the month; `START-WEBSITE.bat/.command` added. | Reviewer request for real pictures; the teacher's guidance (as reported by the authors) is that real photographs are not required because of copyright, so the licence limit is documented, not hidden. |
| 2026-12-06 | v2.5: logo link label contains its visible text; slider bar keeps its space (CLS 0); `aria-hidden` and `aria-required` redundancies removed; `.sr-only` uses `clip-path`; `src/server.py` compresses text files. | Findings of Lighthouse, the Nu HTML Checker and the CSS Validator run by the authors. |
| 2026-12-06 | v2.5: the lighter Neelum Valley hero picture (34 KB) was prepared but not applied; the original (63 KB) stays. | Decision of the authors; the Lighthouse results in the documentation were measured with the original. Neelum mobile LCP is therefore 2.6 s (limit 2.5 s). |
| 2026-12-06 | v2.5: visible My Trip wording changed to "seasonal packing list and a simple one-place-per-day plan". | The functional test showed that the month changes only the packing list. |

## 9. Risks and limits
- The pictures are web-collected and carry no licence for publication. Replace them with own or licensed photographs before the site is made public (`design/ASSETS.md`).
- Official reports: Lighthouse and Nu HTML Checker on all 17 pages, axe on 6, WAVE on 3, Schema Markup Validator on 4; Neelum Valley mobile LCP 2.6 s; Safari was not tested; the NVDA test was done by one person. Items without evidence are marked "partly met" or "not met" in `EVALUATION.md`.
- Neelum Valley mobile LCP is 2.6 s against a target of 2.5 s (see the decision log).
- Lighthouse results are lab results and vary with the load of the computer (87–99 observed on the Home page).
- Destination and guidance texts are short editorial texts that have not been checked against official tourism sources.
- GitHub Pages serves the site below a repository path, so `robots.txt` and `sitemap.xml` are only fully effective on a domain root.
