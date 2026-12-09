# Authors' own automated tests – v2.5 (run 2026-12-05, headless Chromium via Playwright)
NOT a replacement for Lighthouse, W3C validators, axe/WAVE, screen reader or other browsers (see TEST-PROTOCOL.md; those are run by the user).

| Test | Script | Result |
|---|---|---|
| Behaviour: states, form, dialog, menu, slider, hero search, 3 stat tiles, My Trip month only, no gallery | qa_behaviour.py | 56 of 56 passed |
| No-JavaScript fallback | qa.py | all PASS |
| HTML structure lint, 17 pages | qa.py | all OK (lint rule for lazy hero image refined: only the first, visible slide must not be lazy) |
| Colour contrast, 2872 text elements, 360 + 1280 px | qa.py | 0 failures; lowest 4.98:1 |
| Keyboard focus order | qa.py | 708 stops @1280 and 572 @360, 0 problems; first Tab stop = "Skip to main content" |
| Horizontal scroll | qa.py | none on any page/width; also none at 200 % and 400 % zoom (640 / 320 CSS px) |
| Target size | qa.py | 60 stand-alone links 38 px high (below 44, meet WCAG 2.5.8 minimum 24) – listed in target-size.txt |
| Console errors | qa.py, qa_extra.py | none |
| Slider | qa_extra.py | 7 slides, Pause/Play works, dot 4 shows Sharda |
| Hero search "lake" | qa_extra.py | 1 result: Ratti Gali Lake |
| Lightbox | qa_extra.py | opens, closes with Esc |
| My Trip | qa_extra.py | packing list differs Jan vs Jul; no days/travellers fields |
| Page weight | qa.py | HTML+CSS+JS per page 71–84 KB (<100 KB); JS 30.9 KB total, no libraries |
Details: evidence/automated/*.txt; screenshots: evidence/automated/screenshots/
Known limits: pictures are web-collected (not licensed for publication); some source images are small and look soft; 60 links below 44 px.
