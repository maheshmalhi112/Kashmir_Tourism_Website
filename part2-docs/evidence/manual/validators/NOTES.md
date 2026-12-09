# W3C Nu HTML Checker (validator.w3.org/nu, "Validate by Direct Input", page source pasted), user's machine, 2026-12-06
- First round (before patches 4/5): index.html 0 errors, 1 warning (aria-hidden on element with hidden, menu badge); contact.html 0 errors, 6 warnings (aria-required unnecessary with required). Both fixed (patch 4 and 5).
- After patch 4: home, destinations, neelum, ratti, culture, adventure, plan, trip, safety: "Document checking completed. No errors or warnings to show." (checker versions vnu 26.12.5 for adventure, culture, destinations, neelum, ratti, home, plan; vnu 26.11.28 for safety and trip)
- contact.html after patch 5: "Document checking completed. No errors or warnings to show." (vnu 26.12.5). All 10 pages clean (7 more pages added below).
- Own check only: no vnu in the sandbox could be run; these screenshots are the evidence.

# W3C CSS Validator (jigsaw.w3.org, "By direct input", CSS level 3 + SVG), style.css of v2.5-wip, user's machine, 2026-12-06
- Result: "Congratulations! No Error Found." 0 errors, 34 warnings.
- 23 warnings: "Due to their dynamic nature, CSS variables are currently not statically checked" (var(--x), expected, the site uses custom properties on purpose).
- 8 warnings: "Same color for background-color and border-color" (buttons/chips, intentional).
- 1 warning: "-webkit-text-size-adjust is a vendor extension" (kept on purpose for iOS).
- 2 warnings (line 54, .sr-only): "property clip is deprecated" and "invalid separator in shape definition": fixed by replacing clip: rect(0 0 0 0) with clip-path: inset(50%) (patch 6). Expected after fix: 32 warnings (23 + 8 + 1), 0 errors.
- Screenshots: w3c-css-result.png, w3c-css-warnings.png

## CSS re-run after patch 6 (2026-12-06)
- Result: 0 errors, 32 warnings (screenshot: w3c-css-after-fix-warnings.png).
- Counted from screenshot: 23 CSS-variable notices + 8 same-colour (background/border) + 1 vendor extension (-webkit-text-size-adjust) = 32.
- The 2 `.sr-only` warnings (clip deprecated, invalid separator) are gone.

## Task 13 (2026-12-06): Nu HTML Checker on the remaining 7 pages
validator.w3.org/nu, "check by text input" with the page source, vnu 26.12.5 (Taobut: 26.11.28). Result for all seven: "Document checking completed. No errors or warnings to show."
Files: w3c-html-routes, -seasons, -destination-arang, -destination-sharda, -destination-baboon, -destination-taobut, -destination-loc (.jpg).
Routes, Seasons, Arang Kel, Sharda and Baboon Valley show the end of the pasted source (the footer is the same on every page), so the page is identified by the file name given by the author; Taobut and LOC show their own <title>. Browser toolbar (profile picture, extensions) was cropped off the LOC picture for privacy.
With the ten earlier pages all 17 pages have a Nu HTML Checker result of 0 errors, 0 warnings.
