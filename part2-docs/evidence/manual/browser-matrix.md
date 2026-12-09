# Browser matrix (v2.5, 2026-12-06)
Tester: Mahesh Kumar, Windows 10/11, site served by `src/server.py` on http://localhost:8000. Screenshots (page area only) in `evidence/manual/browsers/`.

| Function | Chrome | Firefox | Safari | Edge |
|---|---|---|---|---|
| Version / OS | 158 (Windows; Lighthouse user agent Chrome/158.0.0.0) | 161.0.1 (64-bit, Windows) | not tested | 158.0.4370.61 (64-bit, Windows) |
| Home: layout, header, hero slider, search, type chips | OK (Lighthouse, axe, WAVE, keyboard, zoom) | OK (screenshot `firefox-home.jpg`) | not tested | OK (screenshot `edge-home.jpg`) |
| Neelum Valley page: hero, quick facts, Save button | OK | OK (`firefox-neelum.jpg`) | not tested | OK (`edge-neelum.jpg`) |
| Other pages (Destinations, Culture, Adventure, Plan, Routes, Seasons, Safety, Contact, My Trip) | OK (Lighthouse on all 17 pages) | not individually checked | not tested | not individually checked |
| Menu at 360 px, Esc closes, focus returns | OK (user, Chrome) | not tested | not tested | not tested |
| Functional pass (search, filter, save, month, form, slider, 360 px menu) | 7 of 7 PASS (`manual/functional/NOTES.md`) | not run | not run | not run |
| Zoom 200 % / 400 % | OK (`keyboard-zoom/`) | not tested | not tested | not tested |
| AVIF / WebP images display | OK | OK (pictures visible) | not tested | OK (pictures visible) |

Limit: Safari (macOS/iOS) was not available to the authors. Firefox and Edge were checked visually on two pages (Home, Neelum Valley), not with the full function list.
