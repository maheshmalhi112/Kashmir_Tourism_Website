"""Extra evidence (v2.5): 200 % / 400 % zoom (as narrow viewport), keyboard focus, slider, lightbox, hero search, My Trip month. Server on 8123.
Run:  python3 -I design/source/qa_extra.py"""
import os
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); S = f'{ROOT}/evidence/automated/screenshots'; U = 'http://localhost:8123/'; out = []
with sync_playwright() as p:
    b = p.chromium.launch()
    # 200 % zoom of a 1280 window = 640 CSS px; 400 % = 320 CSS px (WCAG 1.4.4 / 1.4.10)
    for name, w in (('zoom200', 640), ('zoom400', 320)):
        c = b.new_context(viewport={'width': w, 'height': 720}, reduced_motion='reduce'); pg = c.new_page()
        for page in ('index', 'destinations', 'trip'):
            pg.goto(U + page + '.html'); pg.wait_for_load_state('networkidle'); pg.wait_for_timeout(300)
            sw = pg.evaluate('document.documentElement.scrollWidth'); out.append(f'{name} {page}: viewport {w}, scrollWidth {sw} -> {"OK no horizontal scroll" if sw <= w else "HORIZONTAL SCROLL"}')
            pg.screenshot(path=f'{S}/{name}-{page}.png'); 
        c.close()
    c = b.new_context(viewport={'width': 1280, 'height': 800}); pg = c.new_page(); errs = []
    pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(U + 'index.html'); pg.wait_for_load_state('networkidle')
    for _ in range(3): pg.keyboard.press('Tab')
    pg.screenshot(path=f'{S}/keyboard-focus-home.png'); out.append('keyboard: focus after 3 Tab on home -> ' + pg.evaluate('document.activeElement.outerHTML.slice(0,90)'))
    # skip link
    pg.goto(U + 'index.html'); pg.keyboard.press('Tab'); out.append('keyboard: first Tab stop -> ' + pg.evaluate('document.activeElement.textContent.trim().slice(0,40)'))
    # slider
    n = pg.locator('[data-slide]').count(); pg.locator('[data-slider-toggle]').click(); pg.wait_for_timeout(300)
    out.append(f'slider: {n} slides; pause button label after click: ' + pg.locator('[data-slider-toggle]').inner_text().strip())
    pg.locator('.dot').nth(3).click(); pg.wait_for_timeout(900); pg.screenshot(path=f'{S}/slider-slide4.png')
    out.append('slider: dot 4 shows -> ' + pg.evaluate("document.querySelector('[data-slide].on')?.dataset.name"))
    # hero search
    pg.fill('#hero-q', 'lake'); pg.keyboard.press('Enter'); pg.wait_for_selector('.card'); pg.wait_for_timeout(400)
    out.append(f'hero search "lake": {pg.locator(".card:visible").count()} result card(s) -> ' + ' | '.join(pg.locator('.card:visible h3, .card:visible h2').all_inner_texts())); pg.screenshot(path=f'{S}/search-lake.png')
    # lightbox
    pg.goto(U + 'destination-neelum.html'); pg.wait_for_load_state('networkidle'); pg.locator('.gallery button, .gallery a').first.click(); pg.wait_for_timeout(400)
    out.append('lightbox open: ' + str(pg.evaluate("!!document.querySelector('dialog[open]')"))); pg.screenshot(path=f'{S}/lightbox-neelum.png'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    out.append('lightbox closed with Esc: ' + str(pg.evaluate("!document.querySelector('dialog[open]')")))
    # my trip month -> packing list
    pg.goto(U + 'destinations.html'); pg.wait_for_selector('.card'); pg.locator('.save-btn').nth(0).click(); pg.goto(U + 'trip.html'); pg.wait_for_selector('.trip-item')
    lists = {}
    for m in ('1', '7'):
        pg.select_option('#t-month', m); pg.wait_for_timeout(300); lists[m] = pg.evaluate("[...document.querySelectorAll('#pack li, .pack li, [data-pack] li')].map(x=>x.textContent.trim()).join('; ')")
    out.append('trip: packing list Jan vs Jul differ -> ' + str(lists['1'] != lists['7'])); out.append('trip: days/travellers fields present -> ' + str(pg.locator('#t-days, #t-people, #t-travellers').count() > 0))
    pg.screenshot(path=f'{S}/trip-july.png', full_page=True)
    out.append('console errors during these tests: ' + (str(errs) if errs else 'none'))
    b.close()
open(f'{ROOT}/evidence/automated/extra-checks.txt', 'w').write('Extra checks (v2.5)\nTool: own script design/source/qa_extra.py (not an official validator)\n\n' + '\n'.join(out) + '\n'); print('\n'.join(out))
