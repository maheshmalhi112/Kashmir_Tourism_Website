# Assets – origin and licence

Version 2.4 · 2026-12-05.

## Pictures (important)
The photographs on the site were **collected by the authors from public web pages** for this university teaching project and were then cropped and resized by `design/source/make_real_masters.py`. They are **not** the authors' own photos and carry **no licence for publication**. Some still show the photographers' names or a stock-site mark. The site is run locally for coursework; **before the site is published anywhere (GitHub Pages included) replace them with own or licensed photographs** (e.g. Wikimedia Commons, with author and licence written in the table below).

Teacher's guidance (as reported by the authors): real photographs are not required because of copyright. Keep the teacher's written message as evidence.

Every picture is cut to one fixed shape: 16:10 (1600×1000 master) for cards, destination pages, thumbnails and banners; 16:9 (1600×900 master) for the Home slider. Exported by `make_assets.py` as WebP and AVIF (400/800/1200 px; slider 640/1024/1600 px).

| Site picture id | Used for | Source file (name in the authors' `photos_src/` folder, not in the package) | Notes |
|---|---|---|---|
| hero, slide-* (7) | Home slider, one per destination; `hero` also the social-share image | ratti_glacier_lake, arang_snow_peaks, neelum_autumn_river, sharda_golden_light, neelum_river_wooden_houses, baboon_meadow_road, loc_river_bend_village | Small sources (Sharda, Baboon, LOC) are enlarged and look softer |
| neelum, neelum-b, neelum-c | Neelum Valley | neelum_autumn_river, neelum_river_forest (photographer's name near the top edge was cropped out by the 16:10 cut), neelum_cabins_path | |
| baboon, -b, -c | Baboon Valley | baboon_meadow_road, alpine_meadow_peaks, alpine_meadow_clouds | **-b and -c: place assumed from the look of the scenery; authors to confirm** |
| ratti, -b, -c | Ratti Gali Lake | ratti_glacier_lake, ratti_teal_lake, ratti_flowers_hiker | |
| sharda, -b, -c | Sharda | sharda_golden_light, sharda_front, sharda_ruins_green | |
| taobut, -b, -c | Taobut | neelum_river_wooden_houses (named "…river-taobat" by the authors), taobat_aerial (stock-site caption strip cut off), a closer crop of the first | -c is a second crop of the same photo |
| arang, -b, -c | Arang Kel | arang_snow_peaks, arang_cabins_cornfield (a photographer's mark may show at the edge), arang_green_mosque_meadow | |
| loc, -b, -c | LOC Viewpoints | loc_valley_river, loc_river_bend_village, loc_river_bend_aerial | Two further photos sent by the authors show a flag across the river and are not used |
| culture | Culture page banner, Home feature | terraced_village_green | |
| food | Culture card and section "Food tells a story" | kashmiri_food_spread | |
| crafts | Culture card and section | collage of papermache_boxes, carpet_rolls, pottery_wall | |
| adventure | Adventure banner | arang_cabins_cornfield | |
| hiking, camping, photography, nature, local, seasonal | Adventure cards | alpine_meadow_peaks, arang_tents_meadow, sunset_wooden_house, stream_valley_village, market_stall, snow_red_hotels | |
| plan, routes, seasons, safety, winter | Plan page cards, banners of Plan/Routes/Seasons/Contact/My Trip | baboon_meadow_road, neelum_cabins_path, four-season collage, alpine_meadow_clouds, neelum_winter_valley | |

## Other assets
| Asset | Files | Origin | Licence / tool |
|---|---|---|---|
| Logo mark and lockup | `design/source/logo-mark.svg`, `logo-lockup.svg`; `src/assets/logo-mark.svg`, `logo.svg` | Own design | Own work |
| Favicon / touch icons | `src/assets/favicon.svg`, `apple-touch-icon.png`, `icon-192.png` | Derived from the logo mark | Own work |
| Open Graph image | `design/source/og-image.svg` → `src/assets/og-image.png` | Own design (uses the first slide as background) | Own work + the photo above |
| Fonts, icons, libraries | none | System font stacks; CSS shapes | – |
| Text content | HTML pages, `data/destinations.json` | Written by the authors with AI assistance, not checked against official tourism sources | – |

## How to rebuild
`python3 -I design/source/make_real_masters.py` → `python3 -I design/source/make_assets.py` → `python3 -I design/source/build_pages.py` (needs Python, Pillow with WebP/AVIF, Playwright with Chromium for the logo rasteriser).
The source photographs were collected from public web pages and carry no publication licence, so they are **not included** in the submission package (the authors keep them; the finished WebP/AVIF files in `src/assets/img/` are included). To swap a picture: create `design/source/photos_src/` and put the new (licensed) file in it, change its name in the table at the top of `make_real_masters.py`, rebuild, and update the alt text in `build_pages.py` (`SCENE_ALT`) or `destinations.json`.
The earlier computer-generated images and their scripts are kept in `design/source/_old_generated/` (v2.0–v2.3).
