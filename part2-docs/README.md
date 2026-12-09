# Discover Kashmir – tour planner website (Part 2: Realisation)

A responsive, accessible, student-made tourism website about Neelum Valley and nearby areas of Kashmir.
**Created by students and used for teaching purposes only. Not an official tourism or safety advisory.**

- Course: Internet Technologies – Client Side, Czech University of Life Sciences Prague, Faculty of Economics and Management
- Authors: **Mahesh Kumar, Krunal Pandya, Shrey**
- Supervisor: Ing. Petr Benda, Ph.D.
- Version: **2.6** (final, 2026-12-07). Part 2 – Realisation. v2.0 was the first Part 2 delivery, v2.1 the redesign, v2.2 a gallery (removed in v2.3), v2.4 real photographs and the Home slider, v2.5 the fixes after the official tests, v2.6 the online address changed to /Part2/ (so Part 1 stays online) and GIT-DEPLOY.md was added; no other change. Part 1 (prototype) was v1.4. Earlier versions are kept, never overwritten.
- **What the site has:** 17 pages (Home with a 7-picture slider, Destinations, Culture, Adventure, Plan, Routes, Seasons, Safety, Contact, My Trip and 7 destination pages), search + filter + sort, a **My Trip planner** (save places, choose your month, seasonal packing list, one-place-per-day plan, copy/download/print), a month finder, a picture viewer and a validated contact form (mock endpoint).
- **Pictures:** photographs collected by the authors from public web pages for this teaching project; they are not licensed for publication (see `design/ASSETS.md` and the footer).
- **Official test results** (run by the authors, v2.5): Lighthouse (all 17 pages, mobile and desktop) Accessibility, Best Practices, SEO 100 and Performance 97–100; axe 0 issues (6 pages); WAVE 0 errors (3 pages); W3C Nu HTML Checker 0 errors and 0 warnings (all 17 pages); Schema Markup Validator 0 errors, 0 warnings (4 pages); W3C CSS Validator 0 errors; NVDA, keyboard, zoom, Chrome/Edge/Firefox checks. Details, limits and the Neelum Valley LCP note: `EVALUATION.md`.

## Where to find the project online
- **Git repository:** https://github.com/maheshmalhi112/Kashmir_Tourism_Website
- **Live website (GitHub Pages):** https://maheshmalhi112.github.io/Kashmir_Tourism_Website/Part2/
  (The project has no domain of its own. This address is used for the canonical URLs.)
- **Part 1 prototype (unchanged, same repository):** https://maheshmalhi112.github.io/Kashmir_Tourism_Website/Discover_Kashmir_Website/ — both parts stay online side by side. How the repository is laid out and how to publish Part 2 without touching Part 1: `GIT-DEPLOY.md`.

## Run it locally (the site must not be opened with `file://`)
The pages load JSON with `fetch()` and use JavaScript modules, which browsers block on `file://`. Use a local server.

**Option A – Python 3 (recommended; includes the mock endpoint for the contact form)**
```
cd src
python3 server.py            # on Windows: py server.py
```
Open http://localhost:8000/ (another port: `python3 server.py 8080`).

**Option B – any static server** (the form then simulates its success in the browser)
```
cd src
python3 -m http.server 8000
# or, with PHP:  php -S localhost:8000
```
No installation, no `npm`, no build step. Nothing needs a key or an account.

## Contents of this ZIP
```
README.md  PRD.md  DoD.md  AI-LOG.md  EVALUATION.md
design/    DESIGN.md  ASSETS.md  source/   (SVG sources, the Python scripts that generate assets and pages, own QA scripts)
evidence/  TEST-PROTOCOL.md  AUTHOR-TESTS-v2.5.md  automated/ (own check results, screenshots)  manual/ (official tool reports and screenshots: lighthouse, validators, axe, wave, keyboard-zoom, browsers, nvda, functional)
(The documentation of Part 1, Part 2 and Part 3 is a separate package: `Discover_Kashmir_Part3_Documentation_v2.6.zip`.)
src/       the website (open this folder with a server)
  index.html … contact.html   nine content pages (Home, Destinations, Culture, Adventure, Plan, Routes, Seasons, Safety, Contact)
  destination-<id>.html       seven destination pages (generated from data/destinations.json)
  trip.html                   My Trip planner (17 pages in total)
  css/style.css               one stylesheet, mobile-first
  js/config.js                ALL endpoints and feature switches
  js/data.js  js/lib/http.js  the one data module and the fetch wrapper
  js/main.js  nav.js  trip.js  pages/  lib/   page "controllers" (home, destinations, destination, trip, seasons, contact) and small helpers (storage, dom, months)
  data/destinations.json      destination data
  assets/                     logo, favicon, icons, og-image, img/ (WebP + AVIF)
  server.py                   local server with the mock endpoint POST /api/mock/enquiries
  sitemap.xml  robots.txt
```
There is no `dist/` folder because there is no build step: `src/` is deployed as it is.

## Technology (also stated and justified in `PRD.md`, "Technical scope")
Plain HTML5, CSS3 (Flexbox + Grid, mobile-first) and JavaScript (ES modules). No frameworks, no libraries, no web fonts, no third-party requests. The structure is prepared for a Laravel (PHP) backend: data module + one config file, one small script per page, header and footer marked as partials.

## Rebuild generated files (optional)
Needs Python 3 with Pillow, numpy, beautifulsoup4 and Playwright (Chromium).
```
python3 -I design/source/make_real_masters.py              # photographs -> 16:10 / 16:9 masters (sources: the authors' own `design/source/photos_src/` folder, which is not part of the package because the photographs carry no publication licence)
python3 -I design/source/make_assets.py                    # logo, icons, WebP/AVIF
python3 -I design/source/build_pages.py                    # the 17 HTML pages, sitemap, robots
cd src && python3 server.py 8123 &                         # then, from the project root:
python3 -I design/source/qa.py                             # own checks -> evidence/automated/
python3 -I design/source/qa_behaviour.py                   # state/form/dialog/slider tests
python3 -I design/source/qa_extra.py                       # zoom, slider, search, My Trip month
```
Edit the HTML through `build_pages.py` (the HTML files are its output), or edit the HTML files directly and stop using the script.

## Checks and what is still open
The own scripts do **not** replace the official tools. The official tools were run by the authors (results in `evidence/manual/`, summary in `EVALUATION.md`). Still open: Neelum Valley mobile LCP 2.6 s (target 2.5 s), Safari, the README run-through by a second author, and replacing the photographs with licensed ones before publication.

## Privacy and security
No API keys, passwords or personal data are in the files. My Trip is stored only in the visitor's own browser (`localStorage`) and is never sent anywhere. The contact form is a demonstration: it sends JSON to the mock endpoint, which stores nothing. The third-party API connection point in `js/config.js` is switched off.


## Running locally (v2.3)
Do NOT double-click `index.html`: browsers block JavaScript modules and JSON on `file://`, so lists and the month finder stay empty. Double-click `START-WEBSITE.bat` (Windows) or `START-WEBSITE.command` (Mac/Linux), or run `python server.py` inside `src/` and open http://localhost:8000/. With PHP: `php -S localhost:8000 -t src`.
