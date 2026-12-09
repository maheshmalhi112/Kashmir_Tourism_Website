"""Builds logo, favicon, touch icon, OG image and the WebP/AVIF image sets.
Run from the project root:  python3 -I design/source/make_assets.py
Needs: Python 3, Pillow (WebP + AVIF support), Playwright with Chromium (only to rasterise SVG)."""
import os, re, sys, io
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'src', 'assets')
IMG = os.path.join(OUT, 'img')
os.makedirs(IMG, exist_ok=True)

# ---- brand mark: a mountain with a dashed route leading to a map pin (tour planner) ----
MARK = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"{attrs}>{title}<rect width="64" height="64" rx="14" fill="#0b4a40"/><polygon points="6,52 24,20 35,38 42,28 58,52" fill="#e9f3ee"/><polygon points="24,20 30,30 26,29 22,32 19,29" fill="#ffffff"/><path d="M12 50 C 22 46, 30 52, 38 44 S 46 34, 46 27" fill="none" stroke="#e8c577" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="1 5.2"/><path d="M46 8 a7.5 7.5 0 0 1 7.5 7.5 c0 5.6 -7.5 12.5 -7.5 12.5 s-7.5 -6.9 -7.5 -12.5 A7.5 7.5 0 0 1 46 8z" fill="#e8c577"/><circle cx="46" cy="15.5" r="2.8" fill="#0b4a40"/></svg>'''
def write(path, s): open(path, 'w', encoding='utf-8').write(s)
write(f'{OUT}/logo-mark.svg', MARK.format(attrs='', title=''))
write(f'{OUT}/favicon.svg', MARK.format(attrs='', title=''))
# Lockup: mark + wordmark. Text is live <text> with a system serif stack (kept readable in any viewer).
LOCK = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 96" width="420" height="96" role="img" aria-label="Discover Kashmir – tour planner"><title>Discover Kashmir – tour planner</title><g transform="translate(4 8) scale(1.25)"><rect width="64" height="64" rx="14" fill="#0b4a40"/><polygon points="6,52 24,20 35,38 42,28 58,52" fill="#e9f3ee"/><polygon points="24,20 30,30 26,29 22,32 19,29" fill="#fff"/><path d="M12 50 C 22 46, 30 52, 38 44 S 46 34, 46 27" fill="none" stroke="#e8c577" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="1 5.2"/><path d="M46 8 a7.5 7.5 0 0 1 7.5 7.5 c0 5.6 -7.5 12.5 -7.5 12.5 s-7.5 -6.9 -7.5 -12.5 A7.5 7.5 0 0 1 46 8z" fill="#e8c577"/><circle cx="46" cy="15.5" r="2.8" fill="#0b4a40"/></g><text x="98" y="50" font-family="Georgia, 'Times New Roman', serif" font-size="36" font-weight="700" fill="#062f2a">Discover <tspan fill="#8a5f12">Kashmir</tspan></text><text x="100" y="76" font-family="Arial, Helvetica, sans-serif" font-size="14" letter-spacing="3.2" fill="#3d524c">TOUR PLANNER</text></svg>'''
write(f'{OUT}/logo.svg', LOCK)
# source copies for design/source
write(f'{ROOT}/design/source/logo-mark.svg', MARK.format(attrs='', title=''))
write(f'{ROOT}/design/source/logo-lockup.svg', LOCK)

import base64, io
from PIL import Image as _I
MASTER = os.path.join(ROOT, 'design', 'source', 'photos_master')   # PNG masters made by make_photos.py (not shipped in the ZIP)
def _hero_b64():
    im = _I.open(os.path.join(MASTER, 'hero.png')).convert('RGB').resize((1200, 675)); im = im.crop((0, 22, 1200, 652)); buf = io.BytesIO(); im.save(buf, 'JPEG', quality=82); return base64.b64encode(buf.getvalue()).decode()
OG = '''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 630" width="1200" height="630"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#041e1c" stop-opacity=".92"/><stop offset=".62" stop-color="#041e1c" stop-opacity=".55"/><stop offset="1" stop-color="#041e1c" stop-opacity=".1"/></linearGradient></defs><image href="data:image/jpeg;base64,''' + _hero_b64() + '''" width="1200" height="630"/><rect width="1200" height="630" fill="url(#g)"/><g transform="translate(80 90) scale(1.6)"><rect width="64" height="64" rx="14" fill="#e9f3ee"/><polygon points="6,52 24,20 35,38 42,28 58,52" fill="#0b4a40"/><path d="M46 8 a7.5 7.5 0 0 1 7.5 7.5 c0 5.6 -7.5 12.5 -7.5 12.5 s-7.5 -6.9 -7.5 -12.5 A7.5 7.5 0 0 1 46 8z" fill="#e8c577"/><circle cx="46" cy="15.5" r="2.8" fill="#0b4a40"/></g><text x="80" y="270" font-family="Georgia, serif" font-size="84" font-weight="700" fill="#fff">Discover Kashmir</text><text x="84" y="330" font-family="Arial, sans-serif" font-size="32" fill="#e8c577" letter-spacing="4">TOUR PLANNER</text><text x="84" y="400" font-family="Arial, sans-serif" font-size="30" fill="#e8f1ec">Valleys, lakes, heritage and travel guidance</text><text x="84" y="560" font-family="Arial, sans-serif" font-size="24" fill="#d3e6dd">Student project for teaching purposes only</text></svg>'''
write(f'{ROOT}/design/source/og-image.svg', OG)

def raster(pairs, b):
    for svg_text, dst, w, h, scale in pairs:
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=scale)
        pg.set_content(f'<html><body style="margin:0">{svg_text}</body></html>')
        pg.screenshot(path=dst, clip={'x': 0, 'y': 0, 'width': w, 'height': h}); pg.close()

def fit(svg, w, h):  # force the svg to fill the viewport
    return re.sub(r'<svg ', f'<svg style="width:{w}px;height:{h}px;display:block" ', svg, count=1)

# Per-picture AVIF quality (default 48). Neelum's autumn leaves are very detailed (800 px = 63 KB); a lower value such as {'neelum': 34} gives 34 KB and a faster LCP (optional, see EVALUATION.md known limits).
AVIF_Q = {}
SETS = {'card': ([400, 800, 1200], 1200, 750), 'hero': ([640, 1024, 1600], 1600, 900)}
with sync_playwright() as p:
    b = p.chromium.launch()
    raster([(fit(OG, 1200, 630), f'{OUT}/og-image.png', 1200, 630, 1)], b)
    raster([(fit(MARK.format(attrs='', title=''), 180, 180), f'{OUT}/apple-touch-icon.png', 180, 180, 1)], b)
    raster([(fit(MARK.format(attrs='', title=''), 192, 192), f'{OUT}/icon-192.png', 192, 192, 1)], b)
    for fn in sorted(os.listdir(MASTER)):
        if not fn.endswith('.png'): continue
        name = fn[:-4]; widths = [640, 1024, 1600] if (name == 'hero' or name.startswith('slide-')) else [400, 800, 1200]
        im0 = Image.open(os.path.join(MASTER, fn)).convert('RGB')
        for w in widths:
            im = im0.resize((w, round(w * im0.height / im0.width)), Image.LANCZOS)
            im.save(os.path.join(IMG, f'{name}-{w}.webp'), 'WEBP', quality=76, method=6)
            im.save(os.path.join(IMG, f'{name}-{w}.avif'), 'AVIF', quality=AVIF_Q.get(name, 48))
    b.close()
print('done')
