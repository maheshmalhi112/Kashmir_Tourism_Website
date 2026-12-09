"""Replace the generated pictures with real photographs (the authors' own, or licensed for reuse).
1. Put photos in a folder, named after the picture id: neelum.jpg, neelum-b.jpg, neelum-c.jpg, ratti.jpg, hero.jpg ...
   (ids are listed in src/data/photos.json; 'hero' is the home banner).
2. Fill a credits file (CSV, header: id,credit,licence,source,alt). Create a template with --template.
3. Run:   python3 -I design/source/import_photos.py <photo_folder> [credits.csv]
   then: python3 -I design/source/make_assets.py   (exports WebP/AVIF in all sizes), then python3 -I design/source/build_pages.py
Only use photographs you own or that carry a licence allowing reuse; write the author and licence in the credits file.
Photos are centre-cropped to 16:10 and saved as master PNGs in design/source/photos_master/."""
import csv, json, os, sys
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CAT = f'{ROOT}/src/data/photos.json'; MASTER = f'{ROOT}/design/source/photos_master'
cat = json.load(open(CAT, encoding='utf-8')); by = {p['id']: p for p in cat['photos']}; ids = list(by) + ['hero']
if len(sys.argv) > 1 and sys.argv[1] == '--template':
    with open('credits-template.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['id', 'credit', 'licence', 'source', 'alt']); [w.writerow([i, '', '', '', by[i]['alt'] if i in by else '']) for i in ids]
    print('written credits-template.csv'); sys.exit()
if len(sys.argv) < 2: sys.exit(__doc__)
folder = sys.argv[1]; done = []
for fn in sorted(os.listdir(folder)):
    stem, ext = os.path.splitext(fn)
    if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp') or stem not in ids: continue
    im = Image.open(os.path.join(folder, fn)).convert('RGB'); w, h = im.size; tw = min(w, int(h * 1.6)); th = int(tw / 1.6)
    im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((1600, 1000), Image.LANCZOS)
    os.makedirs(MASTER, exist_ok=True); im.save(f'{MASTER}/{stem}.png'); done.append(stem)
    if stem in by: by[stem]['generated'] = False
if len(sys.argv) > 2:
    for r in csv.DictReader(open(sys.argv[2], encoding='utf-8')):
        p = by.get(r['id'])
        if p and r['id'] in done:
            p['credit'] = r['credit'] or p['credit']; p['licence'] = r['licence']; p['source'] = r.get('source', '')
            if r.get('alt'): p['alt'] = r['alt']
json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('imported', len(done), 'photos:', ', '.join(done)); print('not replaced (still generated):', ', '.join(i for i in by if i not in done) or 'none')
missing = [i for i in done if i in by and not by[i]['credit'].strip()]
if missing: print('WARNING: no credit for', ', '.join(missing))
print('Next: make_assets.py, build_pages.py. Update alt texts so they describe each real photograph; remove the "generated" sentences in build_pages.py, ASSETS.md and the footer.')
