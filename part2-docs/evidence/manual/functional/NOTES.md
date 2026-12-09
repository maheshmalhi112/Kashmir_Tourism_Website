# Functional test (Task 12) - 2026-12-06
Tester: Mahesh Kumar, Chrome, localhost:8000 (written note, no screenshots; all pass, so none requested).
| # | Check | Result |
|---|---|---|
| 1 | Hero search "lake" -> Ratti Gali Lake only | PASS |
| 2 | Destinations filters and sort | PASS |
| 3 | Save to My Trip, refresh, still saved (also from Destinations page) | PASS |
| 4 | My Trip month change | PASS (packing list changes; see note) |
| 5 | Contact form: empty -> errors; filled -> "Thank you. The mock server accepted your enquiry (demo only, nothing is stored)." | PASS |
| 6 | Slider Pause and dots | PASS |
| 7 | 360 px width (DevTools), Menu opens | PASS |
Note on #4: month changes the packing list (season-based), the summary line ("N places - Month") and the Month line in the copied/downloaded plan. The day-by-day plan is one place per day and does not depend on the month (by design, kept simple for the backend).
