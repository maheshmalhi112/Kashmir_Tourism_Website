"""Screenshots of the destination page and the My Trip page (with three saved places) for the documentation.
Run with the server up on port 8123:  python3 -I design/source/shots.py"""
import os
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); S = f'{ROOT}/evidence/automated/screenshots'; U = 'http://localhost:8123/'
with sync_playwright() as p:
    b = p.chromium.launch()
    for vw, vh in [(1280, 800), (360, 740)]:
        c = b.new_context(viewport={'width': vw, 'height': vh}, reduced_motion='reduce'); pg = c.new_page()
        pg.goto(U + 'destination-ratti.html'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(400)
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{S}/destination-ratti-{vw}.png', full_page=True)
        pg.goto(U + 'destinations.html'); pg.wait_for_selector('.card'); b_ = pg.locator('.save-btn')
        for i in (0, 2, 4): b_.nth(i).click()
        pg.goto(U + 'trip.html'); pg.wait_for_selector('.trip-item'); pg.select_option('#t-month', '7'); pg.wait_for_timeout(400)
        pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{S}/trip-{vw}.png', full_page=True); c.close()
    b.close()
print('ok')
