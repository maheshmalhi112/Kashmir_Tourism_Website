# Screen reader test (v2.5, 2026-12-06)
Tester: Mahesh Kumar. Tool: NVDA (NV Access, Windows). Site: http://localhost:8000 (Home and Destinations mentioned).
Report written by the tester in the task form (no screenshot):
- Pressing H reads the headings one after another in a sensible order.
- Tab: every focused link and button is announced by name.
- Destinations: after activating a Save button, NVDA announces "pressed" (`aria-pressed` works).
Result: no blocking problem found.
Limits: one tester, one screen reader (NVDA); VoiceOver, JAWS and TalkBack not used; the contact form, the menu on a phone and the photo viewer were not described in the report. Status messages (`role=status`) were verified in the DOM by script, not heard separately.
