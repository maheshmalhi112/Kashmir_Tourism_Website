"""Builds the picture masters from the real photographs the authors collected (design/source/photos_src/).
Run from the project root:  python3 -I design/source/make_real_masters.py
then:  python3 -I design/source/make_assets.py   and   python3 -I design/source/build_pages.py
Every picture is cut to ONE shape per use, so all thumbnails look alike:
  16:10 (1600x1000)  cards, destination pages, gallery thumbnails, page banners
  16:9  (1600x900)   the Home slider ('hero' and 'slide-*')
Small sources are enlarged gently (Lanczos + light sharpening); the dark banner overlay hides most of the softness."""
import os
from PIL import Image, ImageFilter, ImageOps
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = f'{ROOT}/design/source/photos_src'; OUT = f'{ROOT}/design/source/photos_master'
os.makedirs(OUT, exist_ok=True)

def load(fn):
    stem = os.path.splitext(fn)[0]   # the extension in the table is only a hint; the file may be .jpg, .webp or .avif
    hit = [f for f in os.listdir(SRC) if os.path.splitext(f)[0] == stem][0]
    return Image.open(f'{SRC}/{hit}').convert('RGB')

def cut(im, ratio, fx=0.5, fy=0.5, zoom=1.0, box=None):
    """Crop to ratio (w/h) around focus point (fx, fy as fractions). zoom>1 crops tighter. box=(l,t,r,b) pixels limits the usable area first."""
    if box: im = im.crop(box)
    w, h = im.size
    cw = min(w, h * ratio); ch = cw / ratio
    cw /= zoom; ch /= zoom
    x = min(max(fx * w - cw / 2, 0), w - cw); y = min(max(fy * h - ch / 2, 0), h - ch)
    return im.crop((round(x), round(y), round(x + cw), round(y + ch)))

def fin(im, w, h):
    up = w / im.width
    im = im.resize((w, h), Image.LANCZOS)
    if up > 1.15: im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=60, threshold=2))
    return im

def master(name, fn, ratio=1.6, **kw):
    w, h = (1600, 1000) if ratio == 1.6 else (1600, 900)
    fin(cut(load(fn), ratio, **kw), w, h).save(f'{OUT}/{name}.png')

# ---- destinations: main picture + two gallery pictures each (16:10) ----
D = {
 'neelum':   [('neelum_autumn_river.jpg', {}), ('neelum_river_forest.jpg', dict(fy=0.55)), ('neelum_cabins_path.jpg', {})],
 'baboon':   [('baboon_meadow_road.jpg', {}), ('alpine_meadow_peaks.jpg', {}), ('alpine_meadow_clouds.jpg', {})],
 'ratti':    [('ratti_glacier_lake.jpg', {}), ('ratti_teal_lake.jpg', {}), ('ratti_flowers_hiker.jpg', {})],
 'sharda':   [('sharda_golden_light.jpg', dict(fy=0.55)), ('sharda_front.jpg', {}), ('sharda_ruins_green.jpg', {})],
 'taobut':   [('neelum_river_wooden_houses.jpg', {}), ('taobat_aerial.jpg', dict(box=(0, 0, 461, 258))), ('neelum_river_wooden_houses.jpg', dict(fx=0.33, fy=0.6, zoom=1.5))],
 'arang':    [('arang_snow_peaks.jpg', dict(fy=0.62)), ('arang_cabins_cornfield.jpg', dict(fy=0.4)), ('arang_green_mosque_meadow.jpg', {})],
 'loc':      [('loc_valley_river.jpg', {}), ('loc_river_bend_village.jpg', {}), ('loc_river_bend_aerial.jpg', dict(fy=0.45))],
}
for pid, lst in D.items():
    for k, (fn, kw) in enumerate(lst):
        master(pid if k == 0 else f'{pid}-{"bc"[k - 1]}', fn, **kw)

# ---- page banners and card thumbnails (16:10) ----
for name, fn, kw in [
    ('culture', 'terraced_village_green.jpg', {}), ('food', 'kashmiri_food_spread.avif', {}),
    ('adventure', 'arang_cabins_cornfield.jpg', dict(fy=0.4)), ('winter', 'neelum_winter_valley.jpg', {}), ('plan', 'baboon_meadow_road.jpg', {}),
    ('hiking', 'alpine_meadow_peaks.jpg', {}), ('camping', 'arang_tents_meadow.jpg', dict(fy=0.55)), ('photography', 'sunset_wooden_house.jpg', {}),
    ('nature', 'stream_valley_village.jpg', {}), ('local', 'market_stall.jpg', {}), ('seasonal', 'snow_red_hotels.jpg', {}),
    ('routes', 'neelum_cabins_path.jpg', dict(fy=0.75, zoom=1.25)), ('safety', 'alpine_meadow_clouds.jpg', {})]:
    master(name, fn, **kw)

# ---- mosaics (16:10) ----
def mosaic(name, cells, gap=8, bg=(246, 239, 226)):
    sheet = Image.new('RGB', (1600, 1000), bg)
    for (fn, x, y, w, h, kw) in cells:
        sheet.paste(fin(cut(load(fn), w / h, **kw), w, h), (x, y))
    sheet.save(f'{OUT}/{name}.png')
mosaic('crafts', [('papermache_boxes.jpg', 0, 0, 796, 1000, dict(fy=0.45)), ('carpet_rolls.jpg', 804, 0, 796, 496, {}), ('pottery_wall.jpg', 804, 504, 796, 496, {})])
mosaic('seasons', [('neelum_snow_village_spring.jpg', 0, 0, 796, 496, {}), ('terraced_village_green.jpg', 804, 0, 796, 496, {}),
                   ('neelum_autumn_river.jpg', 0, 504, 796, 496, {}), ('neelum_winter_valley.jpg', 804, 504, 796, 496, {})])

# ---- Home slider (16:9): the first slide is also the social-share image ----
for name, fn, kw in [('hero', 'ratti_glacier_lake.jpg', dict(fy=0.55)), ('slide-arang', 'arang_snow_peaks.jpg', dict(fy=0.62)), ('slide-neelum', 'neelum_autumn_river.jpg', {}),
                     ('slide-sharda', 'sharda_golden_light.jpg', dict(fy=0.6)), ('slide-taobut', 'neelum_river_wooden_houses.jpg', {}),
                     ('slide-baboon', 'baboon_meadow_road.jpg', dict(fy=0.55)), ('slide-loc', 'loc_river_bend_village.jpg', {})]:
    master(name, fn, ratio=16 / 9, **kw)
print('masters:', len(os.listdir(OUT)))
