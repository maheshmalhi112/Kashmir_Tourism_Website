# Keyboard + zoom (Task 9) - 2026-12-06
Manual (Chrome, localhost:8000):
- Tab order on load: 1) "Skip to main content" 2) logo (Home) 3) Menu button (user report, as expected).
- Visible focus ring: Home nav link (index.html) and Neelum card/title (destinations.html) - amber outline, clearly visible (screenshots).
- Zoom 200%: Home and Destinations show the mobile layout (logo + Menu button), no overlapping or cut-off content, no horizontal scroll visible in screenshots.
Confirmed by the user afterwards (2026-12-06, reported in chat, no screenshot):
- 400% zoom: result correct (no problems).
- Esc closes the menu.
- Enter activates buttons/links/tabs the same way as a mouse click.
Authors' own automated checks (qa_behaviour 56/56; qa_extra zoom 200/400%; focus 708 stops) are additional, not a substitute for manual testing.
