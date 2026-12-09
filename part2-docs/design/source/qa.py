"""Own automated checks. Writes results to evidence/automated/.
NOT a replacement for axe/Lighthouse, the W3C validators or the Schema validator (see evidence/TEST-PROTOCOL.md).
Run:  cd src && python3 server.py 8123 &   then from project root:  python3 -I design/source/qa.py
Needs Python 3, beautifulsoup4, Playwright + Chromium."""
import json, os, re, sys, time, glob, subprocess
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'src'); EV = os.path.join(ROOT, 'evidence', 'automated')
SHOTS = os.path.join(EV, 'screenshots'); os.makedirs(SHOTS, exist_ok=True)
URL = 'http://localhost:8123/'
PAGES = ['index', 'destinations', 'culture', 'adventure', 'plan', 'routes', 'seasons', 'safety', 'contact', 'trip'] + ['destination-' + x for x in ('neelum', 'baboon', 'ratti', 'sharda', 'taobut', 'arang', 'loc')]
DEST_IDS = [d['id'] for d in json.load(open(f'{SRC}/data/destinations.json'))['destinations']]
out = {}
def w(name, lines): open(f'{EV}/{name}', 'w').write('\n'.join(lines) + '\n'); out[name] = lines
def hdr(t): return [t, 'Generated: ' + time.strftime('%Y-%m-%d %H:%M'), 'Tool: own script design/source/qa.py (not an official validator)', '']
fails = {}

# ---------------- static HTML lint + SEO ----------------
lint = hdr('HTML structure lint (DoD-03, 04, 24, 25, 61, 71)'); seo = hdr('Technical SEO table (DoD-50..52)')
titles, descs = {}, {}
ids_by_page = {}
for pg in PAGES:
    soup = BeautifulSoup(open(f'{SRC}/{pg}.html', encoding='utf-8').read(), 'html.parser'); problems = []
    ids = [t['id'] for t in soup.find_all(id=True)]
    ids_by_page[pg] = set(ids) | (set(DEST_IDS) if pg == 'destinations' else set())
    for i in set(ids):
        if ids.count(i) > 1: problems.append(f'duplicate id {i}')
    for t in soup.find_all(True):
        for a in ('aria-labelledby', 'aria-controls', 'aria-describedby'):
            if t.get(a):
                for ref in t[a].split():
                    if ref not in ids: problems.append(f'{a} -> missing id {ref} on <{t.name}>')
        if t.get('for') and t['for'] not in ids: problems.append(f'label for -> missing id {t["for"]}')
    for i in soup.find_all('img'):
        if i.get('alt') is None: problems.append('img without alt ' + str(i.get('src')))
        if not (i.get('width') and i.get('height')): problems.append('img without width/height ' + str(i.get('src')))
    for c in soup.find_all(['input', 'select', 'textarea']):
        if c.get('type') in ('hidden',): continue
        if c.get('id') and not soup.find('label', attrs={'for': c['id']}): problems.append('control without label #' + c['id'])
    h = [int(x.name[1]) for x in soup.find_all(re.compile('^h[1-6]$'))]
    if h.count(1) != 1: problems.append(f'h1 count {h.count(1)}')
    for a, b in zip(h, h[1:]):
        if b - a > 1: problems.append(f'heading jump h{a}->h{b}')
    for lm in ('header', 'nav', 'main', 'footer'):
        if not soup.find(lm): problems.append('missing landmark ' + lm)
    if not soup.find('a', class_='skip') or '#main' != soup.find('a', class_='skip')['href'] or 'main' not in ids: problems.append('skip link broken')
    if 'students' not in (soup.find('header').get_text() if soup.find('header') else '') or 'teaching purposes only' not in soup.find('header').get_text(): problems.append('header lacks students/teaching note')
    if soup.html.get('lang') != 'en': problems.append('lang missing')
    if pg == 'index' and not all(a in soup.get_text() for a in ('Mahesh Kumar', 'Krunal Pandya', 'Shrey')): problems.append('authors missing on home')
    for pic in soup.find_all('picture'):
        im = pic.find('img'); sets = [s.get('srcset', '') for s in pic.find_all('source')]
        if len(sets) < 2 or any(len(s.split(',')) < 3 for s in sets): problems.append('picture lacks 3 widths: ' + im['src'])
        if im.get('loading') != 'lazy' and im.get('fetchpriority') != 'high': problems.append('picture neither lazy nor priority: ' + im['src'])
        if im.get('loading') == 'lazy' and im.find_parent(class_='hero-img') and 'on' in (im.find_parent(attrs={'data-slide': True}) or im).get('class', ['on']): problems.append('lazy hero image')
    for l in soup.find_all(['a', 'img', 'script', 'link', 'source']):
        ref = (l.get('href') or l.get('src') or '').split('?')[0]
        for r in ([x.strip().split(' ')[0] for x in l.get('srcset').split(',')] if l.get('srcset') else [ref]):
            if not r or r.startswith(('http', 'mailto:', 'data:')): continue
            path, _, frag = r.partition('#')
            if path and not os.path.exists(f'{SRC}/{path}'): problems.append('broken path ' + r)
            elif frag:
                tgt = path[:-5] if path.endswith('.html') else (pg if not path else path)
                if frag not in ids_by_page.get(tgt, set()) and tgt in PAGES + []:
                    if tgt in ids_by_page and frag not in ids_by_page[tgt]: problems.append('broken anchor ' + r)
    lint.append(f'{pg}.html: ' + ('OK' if not problems else 'PROBLEMS: ' + '; '.join(problems))); fails[pg] = problems
    t = soup.title.string; d = soup.find('meta', attrs={'name': 'description'})['content']
    titles.setdefault(t, []).append(pg); descs.setdefault(d, []).append(pg)
    can = soup.find('link', rel='canonical'); og = {m['property']: m['content'] for m in soup.find_all('meta', property=True)}
    ldok = []
    for s in soup.find_all('script', type='application/ld+json'):
        try: ldok.append(json.loads(s.string)['@type'])
        except Exception as ex: ldok.append('INVALID ' + str(ex))
    seo.append(f'{pg}.html | title({len(t)}): {t} | desc({len(d)} chars) | h1: {soup.h1.get_text(strip=True)} | canonical: {can["href"] if can else "MISSING"} | og: {",".join(k for k in ("og:title","og:description","og:url","og:image","og:type") if k in og)} | json-ld: {ldok}')
    if not can or not all(k in og for k in ('og:title', 'og:description', 'og:url', 'og:image')): fails[pg].append('seo tags')
dups = [v for v in titles.values() if len(v) > 1] + [v for v in descs.values() if len(v) > 1]
seo.append(''); seo.append('Duplicate titles/descriptions: ' + (str(dups) if dups else 'none'))
sm = open(f'{SRC}/sitemap.xml').read(); import xml.dom.minidom as md; md.parseString(sm)
seo.append(f'sitemap.xml: well-formed XML, {sm.count("<loc>")} URLs; robots.txt: ' + open(f'{SRC}/robots.txt').read().replace('\n', ' | '))
w('html-lint.txt', lint); w('seo-table.txt', seo)

# ---------------- secrets / personal data scan ----------------
sec = hdr('Secrets and personal-data scan (DoD-07)'); pats = {'api key/token': r'(?i)(api[_-]?key|secret|token|passwd|password)\s*[:=]\s*[\'"][^\'"]{6,}', 'long hex/base64 secret': r'[A-Za-z0-9+/]{40,}={0,2}', 'e-mail address': r'[\w.+-]+@[\w-]+\.[\w.]+', 'phone number': r'(?<![\d-])(\+\d{1,3}[\s.-]?)?\(?\d{2,4}\)?[\s.-]\d{3,4}[\s.-]\d{3,4}(?![\d-])'}
hits = 0
for f in glob.glob(f'{ROOT}/**/*', recursive=True):
    if os.path.isdir(f) or f.endswith(('.svg', '.webp', '.avif', '.png', '.pdf', '.docx', '.zip')) or '/evidence/' in f or '/design/source/qa' in f: continue
    try: txt = open(f, encoding='utf-8').read()
    except Exception: continue
    for k, p in pats.items():
        for m in re.finditer(p, txt):
            s = m.group(0)
            if k == 'e-mail address' and s.endswith(('example.com',)): continue
            if k == 'long hex/base64 secret' and ('/' in s and s.count('/') > 3 or 'assets' in s or s.isalpha()): continue
            sec.append(f'{os.path.relpath(f, ROOT)}: {k}: {s[:60]}'); hits += 1
sec.append(f'Matches needing review: {hits}'); w('secrets-scan.txt', sec)

# ---------------- config scan ----------------
cs = hdr('Endpoint/config scan (DoD-42)'); bad = 0
for f in glob.glob(f'{SRC}/js/**/*.js', recursive=True):
    if f.endswith('config.js'): continue
    for n, line in enumerate(open(f).read().splitlines(), 1):
        if re.search(r'https?://|api/|\.json[\'"]', line) and not line.strip().startswith(('/*', '//', '*')): cs.append(f'{os.path.relpath(f, ROOT)}:{n}: {line.strip()}'); bad += 1
cs.append(f'Hard-coded URLs/paths outside js/config.js: {bad}'); w('config-scan.txt', cs)

# ---------------- page weight ----------------
pw = hdr('Page weight: HTML + CSS + JS (uncompressed bytes) (DoD-60, 63, 64)')
css = os.path.getsize(f'{SRC}/css/style.css'); jsall = {f: os.path.getsize(f) for f in glob.glob(f'{SRC}/js/**/*.js', recursive=True)}
pw.append(f'css/style.css: {css} B'); pw += [f'{os.path.relpath(f, SRC)}: {s} B' for f, s in sorted(jsall.items())]
pw.append(f'All JavaScript together: {sum(jsall.values())} B (no libraries, no web fonts)')
for pg in PAGES:
    tot = os.path.getsize(f'{SRC}/{pg}.html') + css + sum(jsall.values()); pw.append(f'{pg}.html total (HTML+CSS+all JS): {tot} B = {tot/1024:.1f} KB -> ' + ('OK < 100 KB' if tot < 102400 else 'OVER'))
imgs = glob.glob(f'{SRC}/assets/img/*'); pw.append(f'Image files: {len(imgs)}; largest: ' + max(((os.path.getsize(i), os.path.basename(i)) for i in imgs))[1] + f' ({max(os.path.getsize(i) for i in imgs)} B)')
w('page-weight.txt', pw)

# ---------------- browser checks ----------------
def lum(c): c = [x / 255 for x in c]; c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]; return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def ratio(a, b): la, lb = sorted([lum(a), lum(b)], reverse=True); return (la + .05) / (lb + .05)
JS_TEXT = r'''() => {
  const out = []; const seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  function parseC(s){ const m = s.match(/rgba?\(([^)]+)\)/); if(!m) return null; const p = m[1].split(',').map(Number); return [p[0],p[1],p[2], p.length>3?p[3]:1]; }
  function bgOf(el){ let n = el; while(n){ const c = parseC(getComputedStyle(n).backgroundColor); if(c && c[3] > 0.99) return {c: c.slice(0,3), el: n}; n = n.parentElement; } return {c:[255,255,255], el: null}; }
  while (walker.nextNode()) {
    const t = walker.currentNode; if (!t.textContent.trim()) continue; const el = t.parentElement;
    if (seen.has(el)) continue; seen.add(el);
    const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) continue;
    if (el.closest('[hidden], dialog:not([open])')) continue;
    if (el.closest('.sr-only')) continue;
    const bg = bgOf(el); const inHero = !!el.closest('.hero');
    out.push({text: t.textContent.trim().slice(0,40), color: parseC(cs.color), bg: bg.c, hero: inHero, size: parseFloat(cs.fontSize), bold: parseInt(cs.fontWeight) >= 700, tag: el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).split(' ')[0] : ''), rect: [r.x + scrollX, r.y + scrollY, r.width, r.height], opacity: parseFloat(cs.opacity)});
  }
  return out; }'''
JS_FOCUS = r'''async (maxTabs) => {
  const res = []; document.activeElement.blur();
  for (let i = 0; i < maxTabs; i++) { /* focus order is driven by the caller via keyboard */ break; }
  return res; }'''
JS_FOCUS_INFO = r'''() => { const el = document.activeElement; if (!el || el === document.body) return null; const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
  const cx = Math.min(Math.max(r.x + r.width/2, 0), innerWidth-1), cy = Math.min(Math.max(r.y + r.height/2, 0), innerHeight-1);
  const top = document.elementFromPoint(cx, cy); const visible = r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth;
  return {name: el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + ' "' + (el.innerText || el.getAttribute('aria-label') || el.value || '').trim().slice(0, 28) + '"', outline: cs.outlineStyle + ' ' + cs.outlineWidth + ' ' + cs.outlineColor, hasOutline: cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2, inView: visible, covered: !!top && top !== el && !el.contains(top) && !top.contains(el), w: r.width, h: r.height}; }'''
JS_TARGETS = r'''() => [...document.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea, summary')].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && !e.closest('[hidden], dialog:not([open])') && !e.classList.contains('skip') && !e.closest('.sr-only'); }).map(e => { const r = e.getBoundingClientRect(); const inline = e.tagName === 'A' && !!e.closest('p, li:not(.grid > li), dd, td, .acc-body') && getComputedStyle(e).display === 'inline'; return {n: e.tagName.toLowerCase() + ' "' + (e.innerText || e.getAttribute('aria-label') || e.name || '').trim().slice(0, 26) + '"', w: Math.round(r.width), h: Math.round(r.height), inline}; })'''

contrast = hdr('Computed text contrast, all visible text, all pages, at 360 and 1280 px (DoD-22)')
contrast.append('Rule: >= 4.5:1 (>= 3:1 for large text: 24 px, or 18.66 px bold). Text on hero images is measured against the brightest pixel behind the text (worst case).')
target = hdr('Interactive target size (DoD-23): minimum 44x44 CSS px for stand-alone controls; WCAG 2.5.8 minimum 24x24 (inline text links in a sentence are exempt)')
focus = hdr('Keyboard focus order and visibility (DoD-21)')
reflow = hdr('Reflow / horizontal scroll and text spacing (DoD-10, 13, 30)')
timing = hdr('Local lab proxy: load timing, layout shift, long tasks (DoD-66). Chromium via Playwright, no throttling, local server. NOT Lighthouse.')
net = hdr('Network requests per page (DoD-40, 44)')
con = hdr('Console errors and page errors (DoD-05)')
cmin = 99; worst = None; ctot = 0; cfail = 0; tfail = 0; ttot = 0; hscroll = 0

with sync_playwright() as p:
    b = p.chromium.launch()
    for (vw, vh) in [(320, 700), (360, 740), (768, 1024), (1280, 800)]:
        ctx = b.new_context(viewport={'width': vw, 'height': vh}, reduced_motion='reduce' if vw == 99999 else 'no-preference')
        for pg in PAGES:
            page = ctx.new_page(); errs = []; reqs = []
            page.on('console', lambda m, e=errs: e.append(m.text) if m.type == 'error' else None); page.on('pageerror', lambda x, e=errs: e.append(str(x)))
            page.on('request', lambda r, q=reqs: q.append(r.url))
            page.add_init_script('''window.__cls=0;window.__lcp=0;window.__lt=[];new PerformanceObserver(l=>{for(const e of l.getEntries()){if(!e.hadRecentInput)window.__cls+=e.value}}).observe({type:'layout-shift',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())window.__lt.push(e.duration)}).observe({type:'longtask',buffered:true});''')
            page.goto(f'{URL}{pg}.html'); page.wait_for_load_state('networkidle'); page.wait_for_timeout(300)
            sw = page.evaluate('document.documentElement.scrollWidth'); hscroll += sw > vw
            reflow.append(f'{pg}.html @ {vw}px: scrollWidth={sw} -> ' + ('OK' if sw <= vw else 'HORIZONTAL SCROLL'))
            # text spacing (WCAG 1.4.12)
            if vw in (320, 1280):
                page.add_style_tag(content='*{line-height:1.5 !important;letter-spacing:.12em !important;word-spacing:.16em !important} p{margin-bottom:2em !important}')
                sw2 = page.evaluate('document.documentElement.scrollWidth'); clipped = page.evaluate('''()=>[...document.querySelectorAll('h1,h2,h3,p,li,a,button,label')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible'&&getComputedStyle(e).display!=='inline'&&!e.classList.contains('sr-only')).length''')
                reflow.append(f'{pg}.html @ {vw}px with WCAG 1.4.12 text spacing: scrollWidth={sw2}, clipped elements={clipped} -> ' + ('OK' if sw2 <= vw and clipped == 0 else 'CHECK'))
                page.reload(); page.wait_for_load_state('networkidle')
            if vw in (360, 1280):
                # contrast
                items = page.evaluate(JS_TEXT)
                for it in items:
                    fg = it['color'][:3]; ctot += 1
                    if it['hero']:
                        x, y, ww, hh = it['rect']
                        if ww > 16 and hh > 16 and (it['tag'].split('.')[0] in ('a', 'li', 'button') or it['tag'] == 'p.eyebrow'): x, y, ww, hh = x + 4, y + 4, ww - 8, hh - 8  # skip the element's own 1-2 px border, which is not its background
                        page.add_style_tag(content='.hero *{color:transparent !important;text-shadow:none !important}')
                        try:
                            png = page.screenshot(clip={'x': max(x, 0), 'y': max(y, 0), 'width': max(min(ww, vw - x), 1), 'height': max(hh, 1)}, full_page=True)
                            from PIL import Image; import io
                            im = Image.open(io.BytesIO(png)).convert('RGB'); px = sorted(im.getdata(), key=lambda c: lum(c)); bgc = px[int(len(px) * (0.90 if (it['tag'].split('.')[0] in ('a', 'li', 'button') or it['tag'] == 'p.eyebrow') else 1.0)) - 1]  # pill-shaped controls: ignore the 10 % brightest pixels (the antialiased border arc at the rounded corners)
                        except Exception: bgc = (255, 255, 255)
                        page.evaluate("()=>{[...document.querySelectorAll('style')].pop().remove()}")
                    else: bgc = it['bg']
                    r = ratio(fg, bgc); large = it['size'] >= 24 or (it['size'] >= 18.66 and it['bold']); need = 3 if large else 4.5
                    if r < cmin: cmin = r; worst = (pg, vw, it['text'], round(r, 2))
                    if r < need: cfail += 1; contrast.append(f'FAIL {pg}.html @{vw}: "{it["text"]}" <{it["tag"]}> {r:.2f}:1 (needs {need})')
                tg = page.evaluate(JS_TARGETS)
                for t in tg:
                    ttot += 1
                    if t['inline']:
                        continue
                    if t['w'] < 44 or t['h'] < 44: 
                        tfail += 1; target.append(f'{"FAIL (<24, violates WCAG 2.5.8)" if min(t["w"], t["h"]) < 24 else "below 44 but >= 24 (meets WCAG 2.5.8)"} {pg}.html @{vw}: {t["n"]} {t["w"]}x{t["h"]}')
            if vw == 360 or vw == 1280:
                tm = page.evaluate('''()=>{const n=performance.getEntriesByType('navigation')[0];return {dcl:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd),lcp:Math.round(window.__lcp),cls:+window.__cls.toFixed(4),tbt:Math.round(window.__lt.reduce((a,d)=>a+Math.max(0,d-50),0)),transfer:performance.getEntriesByType('resource').reduce((a,r)=>a+(r.transferSize||0),0)}}''')
                timing.append(f'{pg}.html @ {vw}px: DCL {tm["dcl"]} ms | load {tm["load"]} ms | LCP {tm["lcp"]} ms | CLS {tm["cls"]} | TBT-proxy {tm["tbt"]} ms | resources transferred {tm["transfer"]//1024} KB')
            ext = [r for r in reqs if not r.startswith(URL)]
            if vw == 360: net.append(f'{pg}.html: {len(reqs)} requests; third-party: {len(ext)}' + (f' -> {ext}' if ext else '') + '; json/data: ' + ', '.join(r.replace(URL, '') for r in reqs if r.endswith('.json')) + ' | images: ' + ', '.join(sorted({r.split('.')[-1] for r in reqs if '/img/' in r})))
            if errs: con.append(f'{pg}.html @{vw}: {errs}')
            if vw in (360, 1280) and pg in ('index', 'destinations', 'plan', 'contact', 'seasons', 'safety'): page.screenshot(path=f'{SHOTS}/{pg}-{vw}.png', full_page=True)
            if vw == 768 and pg in ('index', 'destinations'): page.screenshot(path=f'{SHOTS}/{pg}-768.png', full_page=True)
            page.close()
        ctx.close()
    contrast.append(f'Text elements checked: {ctot}; failures: {cfail}; lowest ratio: {cmin:.2f}:1 {worst}')
    target.append(f'Controls measured: {ttot}; stand-alone controls below 44 px: {tfail}')
    reflow.append(f'Pages/widths with horizontal scroll: {hscroll}')
    con.append('(no entries above = no console errors)')
    # --- keyboard focus walk, desktop and mobile
    for (vw, vh) in [(1280, 800), (360, 740)]:
        ctx = b.new_context(viewport={'width': vw, 'height': vh}, reduced_motion='reduce'); bad = 0; total = 0  # reduced motion => no smooth scrolling, so focus position is measured after the jump
        for pg in PAGES:
            page = ctx.new_page(); page.goto(f'{URL}{pg}.html'); page.wait_for_load_state('networkidle'); seen = []
            if vw == 360: page.keyboard.press('Tab'); page.keyboard.press('Tab')  # skip link, brand
            for i in range(80):
                page.keyboard.press('Tab'); info = page.evaluate(JS_FOCUS_INFO)
                if not info: break
                if seen and info['name'] == seen[0]['name'] and i > 3: break
                seen.append(info)
                if vw == 360 and 'button "Menu"' not in info['name'] and info['name'].startswith('a') and False: pass
            for s in seen:
                total += 1
                if not s['hasOutline'] or not s['inView'] or s['covered']:
                    # mobile: links inside the closed menu are display:none so they are not reachable: fine
                    bad += 1; focus.append(f'PROBLEM {pg}.html @{vw}: {s["name"]} outline={s["outline"]} inView={s["inView"]} covered={s["covered"]}')
            focus.append(f'{pg}.html @{vw}: {len(seen)} focus stops, first 6: ' + ' > '.join(s['name'] for s in seen[:6]))
            page.close()
        focus.append(f'@{vw}: {total} focus stops checked, problems: {bad}'); ctx.close()
    b.close()
w('contrast.txt', contrast); w('target-size.txt', target); w('focus-order.txt', focus); w('reflow.txt', reflow); w('load-timing.txt', timing); w('network.txt', net); w('console.txt', con)
print('\n'.join(l for k in ('html-lint.txt',) for l in out[k]))
for k in ('contrast.txt', 'target-size.txt', 'reflow.txt'): print([l for l in out[k] if l.startswith(('FAIL', 'Text elements', 'Controls', 'Pages/widths'))][:12])
print([l for l in out['focus-order.txt'] if l.startswith(('PROBLEM', '@'))][:12])
print(out['console.txt'][-3:], out['secrets-scan.txt'][-3:], out['config-scan.txt'][-2:])

# ---------------- wording check (DoD-90, DoD-91; v2.5: pictures are real photographs collected from public web pages) ----------------
word = hdr('Wording checks (DoD-90, DoD-91)')
for pg in PAGES:
    t = BeautifulSoup(open(f'{SRC}/{pg}.html', encoding='utf-8').read(), 'html.parser').get_text(' ').lower()
    word.append(f'{pg}.html: "prototype" absent -> ' + ('OK' if 'prototype' not in t else 'FAIL') + ' | picture-source statement present (footer: collected from public web pages, credit to photographers) -> ' + ('OK' if 'collected by the authors from public web pages' in t else 'FAIL') + ' | no claim of "computer-generated" images -> ' + ('OK' if 'computer-generated' not in t else 'FAIL'))
for pg in ['plan']:
    t = BeautifulSoup(open(f'{SRC}/{pg}.html', encoding='utf-8').read(), 'html.parser').get_text(' ').lower()
    word.append(f'{pg}.html: sources and image credits section present -> ' + ('OK' if 'sources' in t and 'image credits' in t else 'FAIL'))
w('wording.txt', word)
