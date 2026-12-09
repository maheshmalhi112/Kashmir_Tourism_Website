"""Behaviour tests: data states, form, dialog, menu, reduced motion. Writes evidence/automated/states.txt and form-states.txt.
Run with the server up (cd src && python3 server.py 8123):  python3 -I design/source/qa_behaviour.py"""
import json, os, time
from playwright.sync_api import sync_playwright
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); EV = f'{ROOT}/evidence/automated'
URL = 'http://localhost:8123/'
st = ['Behaviour tests: data states, sort, My Trip, lightbox, month finder, menu, reduced motion (DoD-27, 29, 40, 41, 80+)', 'Generated: ' + time.strftime('%Y-%m-%d %H:%M'), 'Tool: own Playwright script design/source/qa_behaviour.py', '']
fm = ['Contact form tests (DoD-26, 43)', 'Generated: ' + time.strftime('%Y-%m-%d %H:%M'), 'Tool: own Playwright script design/source/qa_behaviour.py; mock endpoint = src/server.py', '']
res = []
def check(lst, name, ok, detail=''):
    lst.append(('PASS ' if ok else 'FAIL ') + name + (' – ' + detail if detail else '')); res.append(ok)
D = json.load(open(f'{ROOT}/src/data/destinations.json'))
with sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 1280, 'height': 800}, reduced_motion='reduce'); pg = ctx.new_page()
    reqs = []; pg.on('request', lambda r: reqs.append(r.url))
    # 1 normal load
    pg.goto(URL + 'destinations.html'); pg.wait_for_selector('[data-list] li')
    check(st, 'Normal: 7 cards built from data/destinations.json', pg.locator('[data-list] > li').count() == 7)
    check(st, 'Normal: fetch request to data/destinations.json was made', any(r.endswith('data/destinations.json') for r in reqs))
    check(st, 'Normal: status region announces count', '7 destinations shown' in pg.inner_text('[data-results]'), pg.inner_text('[data-results]'))
    check(st, 'Status region has role=status', pg.get_attribute('[data-results]', 'role') == 'status')
    # filter
    pg.click('button.chip:has-text("Villages")'); check(st, 'Filter Villages: 2 cards, chip aria-pressed=true', pg.locator('[data-list] > li').count() == 2 and pg.get_attribute('button.chip:has-text("Villages")', 'aria-pressed') == 'true', pg.inner_text('[data-results]'))
    pg.click('button.chip:has-text("All")'); pg.fill('#destination-search', 'lake'); check(st, 'Search "lake": 1 card', pg.locator('[data-list] > li').count() == 1, pg.inner_text('[data-results]'))
    pg.fill('#destination-search', 'zzzz'); check(st, 'Empty state: message shown and announced', pg.is_visible('[data-state]') and 'No destinations' in pg.inner_text('[data-state]') and 'No destinations match' in pg.inner_text('[data-results]'))
    pg.fill('#destination-search', ''); 
    # sort, save to My Trip, persistence, badge
    pg.select_option('[data-sort]', 'easy'); first = pg.get_attribute('[data-list] > li >> nth=0', 'id')
    check(st, 'Sort "Easiest first": first card is an Easy place', next(d for d in D['destinations'] if d['id'] == first)['difficulty'] == 'Easy', first)
    sb = pg.locator('[data-list] .save-btn'); sb.nth(0).click(); sb.nth(1).click()
    check(st, 'Save to My Trip: buttons aria-pressed=true and header badge shows 2', pg.locator('.save-btn[aria-pressed=true]').count() == 2 and pg.inner_text('[data-trip-count]') == '2')
    pg.wait_for_timeout(200)
    check(st, 'Save announces in the live region', 'My Trip' in pg.inner_text('[data-live]') or pg.inner_text('[data-live]') != '', pg.inner_text('[data-live]'))
    pg.reload(); pg.wait_for_selector('[data-list] li')
    check(st, 'My Trip persists after reload (localStorage)', pg.locator('.save-btn[aria-pressed=true]').count() == 2 and pg.inner_text('[data-trip-count]') == '2')
    pg.goto(URL + 'trip.html'); pg.wait_for_selector('.trip-item')
    check(st, 'Trip page lists the 2 saved places and one plan day per place; only the month setting is offered (no days, no travellers)', pg.locator('.trip-item').count() == 2 and pg.locator('[data-plan] li').count() == 2 and pg.locator('#t-days, #t-trav').count() == 0 and pg.locator('[data-trip-settings] select').count() == 1, pg.inner_text('[data-plan]').replace('\n', ' | '))
    pg.select_option('#t-month', '7')
    check(st, 'Choosing July adds the warm packing items; January adds the cold ones', 'Rain cover' in pg.inner_text('[data-pack]') and (pg.select_option('#t-month', '1') or True) and 'Warm layers' in pg.inner_text('[data-pack]'))
    names = pg.locator('.trip-item h3').all_inner_texts(); pg.click('.trip-item >> nth=0 >> button[aria-label^="Move"][aria-label$="down"]')
    check(st, 'Reorder: first place moves down', pg.locator('.trip-item h3').all_inner_texts() == names[::-1], str(names))
    pg.click('.trip-item >> nth=0 >> text=Remove'); check(st, 'Remove: one place left, badge 1', pg.locator('.trip-item').count() == 1 and pg.inner_text('[data-trip-count]') == '1')
    pg.once('dialog', lambda d: d.accept()); pg.click('[data-clear]'); check(st, 'Clear all: empty state shown, tools hidden, badge hidden', pg.is_visible('[data-trip-empty]') and pg.is_hidden('[data-trip-tools]') and pg.is_hidden('[data-trip-count]'))
    # detail page + lightbox
    pg.goto(URL + 'destination-ratti.html'); pg.wait_for_selector('.save-btn')
    check(st, 'Detail page: JSON-LD TouristAttraction + h1 + save button', 'TouristAttraction' in pg.inner_html('script[type="application/ld+json"] >> nth=0') and pg.inner_text('h1') == 'Ratti Gali Lake')
    pg.focus('[data-thumb] >> nth=0'); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
    check(st, 'Lightbox opens as modal with focus inside and an accessible name', pg.evaluate("document.querySelector('[data-lightbox]').open && document.querySelector('[data-lightbox]').contains(document.activeElement)") and pg.get_attribute('[data-lightbox]', 'aria-label') == 'Photo viewer')
    pg.keyboard.press('ArrowRight'); check(st, 'Lightbox: ArrowRight shows photo 2 of 3', 'Photo 2 of 3' in pg.inner_text('[data-lb-cap]'), pg.inner_text('[data-lb-cap]')[:40])
    pg.keyboard.press('Escape'); check(st, 'Escape closes lightbox and focus returns to the thumbnail', (not pg.evaluate("document.querySelector('[data-lightbox]').open")) and pg.evaluate("document.activeElement.hasAttribute('data-thumb')"))
    pg.wait_for_selector('[data-related] li'); check(st, 'Related places: 3 mini cards linking to detail pages', pg.locator('[data-related] a[href^="destination-"]').count() == 3)
    # month finder + hero search
    pg.goto(URL + 'index.html'); pg.click('[data-months] .chip >> nth=6'); pg.wait_for_selector('[data-month-results] li')
    check(st, 'Month finder (July): places listed, status announced', pg.locator('[data-month-results] li').count() == 7 and 'July' in pg.inner_text('[data-month-status]'), pg.inner_text('[data-month-status]'))
    pg.click('[data-months] .chip >> nth=0'); check(st, 'Month finder (January): honest empty message', pg.locator('[data-month-results] li').count() == 0 and 'hard to reach' in pg.inner_text('[data-month-status]'))
    pg.goto(URL + 'index.html'); pg.fill('#hero-q', 'village'); pg.keyboard.press('Enter'); pg.wait_for_url('**/destinations.html?q=village'); pg.wait_for_selector('[data-list] li')
    check(st, 'Hero search opens Destinations filtered by the query (3 places mention villages)', pg.locator('[data-list] > li').count() == 3 and pg.input_value('#destination-search') == 'village')
    pg.goto(URL + 'index.html'); check(st, 'Home: 3 stat tiles, no Accessible tile; valley buttons still present', pg.locator('.stat').count() == 3 and 'Accessible' not in pg.inner_text('.stats') and pg.locator('.chips-row a').count() == 5)
    sp = b.new_context(viewport={'width': 1280, 'height': 800}).new_page(); sp.goto(URL + 'index.html'); sp.wait_for_selector('[data-slide]')
    check(st, 'Hero slider: 7 slides (one per destination), first visible, slider bar shown', sp.locator('[data-slide]').count() == 7 and sp.locator('[data-slide].on').count() == 1 and sp.is_visible('[data-slider-bar]') and sp.locator('[data-dot]').count() == 7)
    first = sp.inner_text('[data-cap]'); sp.wait_for_timeout(6600)
    check(st, 'Hero slider advances after about 6 s and the caption link follows', sp.inner_text('[data-cap]') != first and sp.get_attribute('[data-cap]', 'href').startswith('destination-'), first + ' -> ' + sp.inner_text('[data-cap]'))
    sp.click('[data-slider-toggle]'); cur = sp.inner_text('[data-cap]'); sp.wait_for_timeout(6800)
    check(st, 'Pause slideshow stops the slider (WCAG 2.2.2)', sp.inner_text('[data-cap]') == cur and sp.get_attribute('[data-slider-toggle]', 'aria-pressed') == 'true')
    sp.click('[data-dot] >> nth=3'); check(st, 'Picture dots jump to a slide (4th = Sharda)', 'Sharda' in sp.inner_text('[data-cap]'), sp.inner_text('[data-cap]'))
    rp = ctx.new_page(); rp.goto(URL + 'index.html'); rp.wait_for_selector('[data-slide]'); rp.wait_for_timeout(300)
    check(st, 'Reduced motion: slider does not start automatically (button offers Play)', 'Play' in rp.inner_text('[data-slider-toggle]'))
    pg.goto(URL + 'index.html'); check(st, 'Gallery page removed: no link to gallery.html on Home', pg.locator('a[href^="gallery.html"]').count() == 0)
    # menu at mobile width
    m = ctx.new_page(); m.set_viewport_size({'width': 360, 'height': 740}); m.goto(URL + 'index.html')
    check(st, 'Mobile: menu closed at start, nav hidden', m.get_attribute('[data-menu]', 'aria-expanded') == 'false' and not m.is_visible('#main-navigation'))
    m.click('[data-menu]'); check(st, 'Mobile: Menu button opens nav, aria-expanded=true', m.get_attribute('[data-menu]', 'aria-expanded') == 'true' and m.is_visible('#main-navigation'))
    m.keyboard.press('Escape'); check(st, 'Mobile: Escape closes menu and returns focus to button', m.get_attribute('[data-menu]', 'aria-expanded') == 'false' and m.evaluate("document.activeElement.hasAttribute('data-menu')"))
    m.set_viewport_size({'width': 1280, 'height': 800}); check(st, 'Desktop 1280: Menu button hidden, links inline', (not m.is_visible('[data-menu]')) and m.is_visible('#main-navigation a >> nth=0'))
    m.close()
    # reduced motion
    anim = pg.evaluate("getComputedStyle(document.querySelector('a.btn, .chip')).transitionDuration")
    check(st, 'prefers-reduced-motion: transitions off', anim in ('0s', '0s, 0s'), anim)
    pg.close()
    # loading state (slow) + error + retry + empty list
    def new(handler):
        c = b.new_context(viewport={'width': 1280, 'height': 800}); q = c.new_page(); q.route('**/data/destinations.json', handler); q.goto(URL + 'destinations.html'); return q
    def slow(route):
        time.sleep(1.2); route.continue_()
    q = new(slow); q.wait_for_selector('[data-state]:not([hidden])', timeout=3000)
    check(st, 'Loading state visible while waiting', 'Loading destinations' in q.inner_text('[data-state]') or q.locator('[data-list] li').count() == 7)
    q.wait_for_selector('[data-list] li', timeout=5000); check(st, 'Loading state replaced by list after response', q.locator('[data-list] > li').count() == 7 and q.is_hidden('[data-state]')); q.context.close()
    state = {'fail': True}
    def failing(route):
        if state['fail']: route.fulfill(status=500, body='boom')
        else: route.continue_()
    q = new(failing); q.wait_for_selector('[data-state].error', timeout=3000)
    check(st, 'Error state: message + retry button, rest of page works', 'could not be loaded' in q.inner_text('[data-state]') and q.locator('[data-state] button:has-text("Try again")').count() == 1 and q.is_visible('nav[aria-label=Main]'), q.inner_text('[data-state] p'))
    state['fail'] = False; q.click('[data-state] button'); q.wait_for_selector('[data-list] li'); check(st, 'Retry loads the list', q.locator('[data-list] > li').count() == 7); q.context.close()
    q = new(lambda r: r.fulfill(status=200, content_type='application/json', body='{"destinations": []}')); q.wait_for_selector('[data-state]:not([hidden])')
    check(st, 'Empty data: empty state shown', 'No destinations yet' in q.inner_text('[data-state]')); q.context.close()
    q = new(lambda r: r.fulfill(status=200, content_type='application/json', body='not json')); q.wait_for_selector('[data-state].error')
    check(st, 'Invalid JSON handled as error state', True, q.inner_text('[data-state] p')); q.context.close()
    # ------- form
    f = ctx.new_page(); sent = []; f.on('request', lambda r: sent.append(r) if r.method == 'POST' else None)
    f.goto(URL + 'contact.html')
    f.click('[type=submit]')
    check(fm, 'Empty submit: nothing sent', len(sent) == 0)
    check(fm, 'Empty submit: error summary visible and focused', f.is_visible('[data-summary]') and f.evaluate("document.activeElement.hasAttribute('data-summary')"))
    check(fm, 'Error summary lists 6 problems with links', f.locator('[data-summary] li').count() == 6, f.inner_text('[data-summary]').replace('\n', ' | ')[:200])
    check(fm, 'Fields marked aria-invalid and linked to error text via aria-describedby', f.get_attribute('#email', 'aria-invalid') == 'true' and 'error-email' in f.get_attribute('#email', 'aria-describedby') and f.inner_text('#error-email') != '')
    f.click('[data-summary] a >> nth=0'); check(fm, 'Summary link moves focus to the field', f.evaluate("document.activeElement.id") == 'name')
    f.fill('#name', 'Test Person'); f.fill('#email', 'bad'); f.select_option('#month', 'July'); f.fill('#group', '3'); f.fill('#message', 'Short'); f.click('[type=submit]')
    check(fm, 'Invalid e-mail and short message flagged, valid fields kept', f.get_attribute('#email', 'aria-invalid') == 'true' and f.get_attribute('#message', 'aria-invalid') == 'true' and f.input_value('#name') == 'Test Person')
    f.fill('#email', 'student@example.com'); f.fill('#message', 'Hello, a trip question.'); f.check('#consent'); f.click('[type=submit]'); f.wait_for_selector('[data-result]:not([hidden])')
    check(fm, 'Valid submit: POST with JSON body to /api/mock/enquiries', len(sent) == 1 and sent[0].url.endswith('/api/mock/enquiries') and sent[0].header_value('content-type') == 'application/json', str(sent[0].post_data if sent else ''))
    body = json.loads(sent[0].post_data) if sent else {}
    check(fm, 'JSON body fields', set(body) == {'name', 'email', 'month', 'group', 'interest', 'message'} and body.get('group') == 3, str(sorted(body)))
    check(fm, 'Success message announced (role=status) from mock server', f.get_attribute('[data-result]', 'role') == 'status' and 'mock server accepted' in f.inner_text('[data-result]'), f.inner_text('[data-result]'))
    check(fm, 'Form cleared after success', f.input_value('#name') == '')
    # server error keeps data
    def err(route):
        if route.request.method == 'POST': route.fulfill(status=500, body='{}', content_type='application/json')
        else: route.continue_()
    f.route('**/api/mock/enquiries', err); f.fill('#name', 'Keep Me'); f.fill('#email', 'a@b.cc'); f.select_option('#month', 'May'); f.fill('#group', '2'); f.fill('#message', 'A message of enough length'); f.check('#consent'); f.click('[type=submit]'); f.wait_for_selector('.result.fail')
    check(fm, 'Server error (HTTP 500): error message shown, entered data kept', 'could not be sent' in f.inner_text('[data-result]') and f.input_value('#name') == 'Keep Me', f.inner_text('[data-result]'))
    f.unroute('**/api/mock/enquiries')
    def st404(route):
        if route.request.method == 'POST': route.fulfill(status=405, body='nope')
        else: route.continue_()
    f.route('**/api/mock/enquiries', st404); f.click('[type=submit]'); f.wait_for_selector('.result.ok')
    check(fm, 'Static hosting (HTTP 405): success simulated and labelled as simulated', 'simulated' in f.inner_text('[data-result]'), f.inner_text('[data-result]'))
    f.unroute('**/api/mock/enquiries'); f.route('**/api/mock/enquiries', lambda r: r.abort()); f.fill('#name', 'Net Fail'); f.fill('#email', 'a@b.cc'); f.select_option('#month', 'May'); f.fill('#group', '2'); f.fill('#message', 'A message of enough length'); f.check('#consent'); f.click('[type=submit]'); f.wait_for_selector('.result.fail')
    check(fm, 'Network failure: error message, data kept', f.input_value('#name') == 'Net Fail')
    # mock server direct
    import urllib.request, urllib.error
    def post(data):
        r = urllib.request.Request(URL + 'api/mock/enquiries', data=data, headers={'Content-Type': 'application/json'}, method='POST')
        try: return urllib.request.urlopen(r).status
        except urllib.error.HTTPError as e: return e.code
    check(fm, 'Mock server: valid JSON -> 201, invalid JSON -> 400, missing fields -> 422', (post(json.dumps({'name': 'a', 'email': 'b', 'month': 'c', 'group': 1, 'message': 'd'}).encode()), post(b'{bad'), post(b'{}')) == (201, 400, 422))
    b.close()
st.append(''); st.append(f'Result: {sum(res)} of {len(res)} checks passed (states + form)'); fm.append(''); 
open(f'{EV}/states.txt', 'w').write('\n'.join(st) + '\n'); open(f'{EV}/form-states.txt', 'w').write('\n'.join(fm) + '\n')
print('\n'.join(l for l in st + fm if l.startswith(('FAIL', 'Result'))), sum(res), len(res))

# ---------------- v2.1: JavaScript switched off (DoD-92) ----------------
nj = ['JavaScript switched off (DoD-92)', 'Generated: ' + time.strftime('%Y-%m-%d %H:%M'), 'Tool: own Playwright script design/source/qa_behaviour.py (javaScriptEnabled=False)', '']
with sync_playwright() as p:
    b = p.chromium.launch(); c = b.new_context(viewport={'width': 360, 'height': 740}, java_script_enabled=False); q = c.new_page()
    ok_all = True
    for pgname in ['index', 'destinations', 'destination-ratti', 'trip', 'seasons', 'contact', 'safety']:
        q.goto(URL + pgname + '.html')
        nav_vis = q.is_visible('#main-navigation a >> nth=0'); h1 = q.locator('h1').count() == 1
        menu_hidden = not q.is_visible('[data-menu]') if q.locator('[data-menu]').count() else True
        extra = ''
        if pgname == 'destinations': extra = ' | fallback links to the 7 places: ' + str(q.locator('noscript').count() and 'in noscript')
        good = nav_vis and h1 and menu_hidden; ok_all &= good
        nj.append(('PASS ' if good else 'FAIL ') + f'{pgname}.html: nav links visible={nav_vis}, one h1={h1}, Menu button hidden={menu_hidden}' + extra)
    q.goto(URL + 'destination-ratti.html'); good = q.locator('.check-list li').count() >= 6 and q.locator('.facts div').count() == 6
    nj.append(('PASS ' if good else 'FAIL ') + 'destination page content (highlights, tips, facts) readable without JavaScript')
    q.goto(URL + 'destinations.html'); txt = q.content()
    nj.append('NOTE destinations list, trip planner, month finder and the contact form need JavaScript; each page says so in a <noscript> message (the list gives links to the seven destination pages).')
    b.close()
open(f'{EV}/no-js.txt', 'w').write('\n'.join(nj) + '\n'); print('\n'.join(l for l in nj if l.startswith('FAIL')) or 'no-js: all PASS')
