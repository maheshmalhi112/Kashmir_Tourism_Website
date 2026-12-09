# Lighthouse notes (user's machine, Chrome Incognito, Lighthouse 13.5.0, default throttling)
- v1 reports (before the logo-label and CLS fixes): Home mobile 99/100/100/100 (LCP 2.1 s, TBT 0, CLS 0.037); Home desktop 100/100/100/100 (LCP 0.6 s, CLS 0.042).
- v2 reports (after the fixes): Home mobile 99/100/100/100 (FCP 1.4 s, LCP 2.0 s, TBT 0 ms, CLS 0, SI 1.4 s); Home desktop 97/100/100/100 (FCP 0.4 s, LCP 1.2 s, TBT 0 ms, CLS 0).
- Repeat mobile runs on the same machine, made while the computer was under heavy load (voice call running), gave 88, 90 and 87 with LCP 3.7-3.8 s. Reports for those runs were not saved. Document as run-to-run variance; re-run on an idle machine.
- Own check (Chromium, Playwright): only one LCP candidate (hero-1024.avif) over 14 s, so slider changes do not cause later LCP candidates.
- Known lab-only observations: render-blocking CSS (~300 ms), cache lifetime (local server sends no cache headers), minify CSS (~6 KB, CSS kept readable on purpose).

## Task 3 (screenshots only, no HTML reports yet)
- destinations.html mobile (4:48 PM): 99/100/100/100, FCP 1.1 s, LCP 1.8 s, TBT 0 ms, CLS 0, SI 1.1 s.
- destinations.html desktop (4:50 PM): 100/100/100/100, FCP 0.4 s, LCP 0.6 s, TBT 0 ms, CLS 0, SI 0.4 s.
- destination-neelum.html mobile (4:54 PM): 97/100/100/100 (metrics not visible in the screenshot; HTML report requested).
- destination-neelum.html desktop (4:55 PM): 100/100/100/100, FCP 0.3 s, LCP 0.6 s, TBT 0 ms, CLS 0.

## Task 4 (HTML reports, user's machine, after the gzip server patch)
culture, adventure, plan, trip, contact - mobile: Performance 99-100 (LCP 1.5-1.9 s, TBT 0-20 ms, CLS 0-0.014); desktop: Performance 100 (LCP 0.4-0.5 s). Accessibility, Best Practices, SEO 100 on all.
Neelum mobile repeat runs (not saved): 2.5 / 2.6 s LCP, on the limit; hero picture then re-encoded smaller (patch 3).

## Task 13 (2026-12-06): the remaining 9 pages
Run by Mahesh Kumar: Chrome 158 (Incognito), Lighthouse 13.5.0, http://localhost:8000 served by `src/server.py`, mobile then desktop. HTML report and a screenshot per run (the .jpg files).
All 18 runs: Accessibility, Best Practices and SEO = 100; Performance 99 (mobile) / 100 (desktop); TBT 0 ms; CLS 0.

| Page | Mode | Perf | A11y | BP | SEO | FCP | LCP | TBT | CLS |
|---|---|---|---|---|---|---|---|---|---|
| Routes | mobile | 100 | 100 | 100 | 100 | 1.1 s | 1.4 s | 0 ms | 0 |
| Routes | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.4 s | 0 ms | 0 |
| Seasons | mobile | 100 | 100 | 100 | 100 | 1.1 s | 1.5 s | 0 ms | 0.031 |
| Seasons | desktop | 100 | 100 | 100 | 100 | 0.4 s | 0.5 s | 0 ms | 0 |
| Safety | mobile | 100 | 100 | 100 | 100 | 1.1 s | 1.6 s | 0 ms | 0 |
| Safety | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.4 s | 0 ms | 0 |
| Ratti Gali Lake | mobile | 100 | 100 | 100 | 100 | 1.0 s | 1.9 s | 0 ms | 0 |
| Ratti Gali Lake | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.4 s | 0 ms | 0 |
| Arang Kel | mobile | 99 | 100 | 100 | 100 | 1.4 s | 2.1 s | 0 ms | 0 |
| Arang Kel | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.5 s | 0 ms | 0 |
| Sharda | mobile | 99 | 100 | 100 | 100 | 1.1 s | 2.0 s | 0 ms | 0 |
| Sharda | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.5 s | 0 ms | 0 |
| Baboon Valley | mobile | 99 | 100 | 100 | 100 | 1.4 s | 1.9 s | 0 ms | 0 |
| Baboon Valley | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.4 s | 0 ms | 0 |
| Taobut | mobile | 99 | 100 | 100 | 100 | 1.4 s | 2.2 s | 0 ms | 0 |
| Taobut | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.5 s | 0 ms | 0 |
| LOC Viewpoints | mobile | 99 | 100 | 100 | 100 | 1.1 s | 2.0 s | 0 ms | 0 |
| LOC Viewpoints | desktop | 100 | 100 | 100 | 100 | 0.3 s | 0.5 s | 0 ms | 0 |

With the earlier reports (Home, Neelum Valley, Culture, Adventure, Plan, My Trip, Contact, Destinations) every one of the 17 pages now has a Lighthouse result. The only value above a target is Neelum Valley mobile LCP 2.6 s (target 2.5 s). Seasons mobile CLS 0.031 is below the 0.1 limit (month buttons appear after the script runs). The Destinations page has screenshots only (no HTML report). Values were read from the saved HTML reports and agree with the screenshots.
