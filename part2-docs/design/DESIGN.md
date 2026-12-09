# Design description – Discover Kashmir (replaces Figma, agreed with the team)

Version 2.1 · 2026-11-30 (redesign; v2.0 kept in `versions/v2.0/`) · Authors: Mahesh Kumar, Krunal Pandya, Shrey

The Part 1 wireframes, storyboards and sitemap (see the documentation) remain the design base. This file describes the decisions that the realised site follows. All values below are used in `src/css/style.css`.

## 1. Visual tone
Modern, image-led and calm: deep mountain green and near-black teal, warm cream and ice-blue section backgrounds, one gold/amber accent for the main call to action. Large hero image with a dark overlay, rounded cards (20 px) with soft shadows, a bento-style featured grid on Home, pill-shaped buttons and chips. System sans-serif type with tight, bold headings; small upper-case "kicker" labels above section titles. Images are computer-generated landscapes (not photographs; see section 8). Plenty of white space, short sentences. The v2.0 look (serif headings, flat drawings) was judged too much like a prototype.

## 2. Colour tokens and allowed pairs
Contrast ratios are computed with the WCAG 2.2 formula. Text must be ≥ 4.5:1 (≥ 3:1 only for large text), interface parts and focus rings ≥ 3:1. Only the pairs below are used for text. The script `design/source/qa.py` re-measures every visible text element on every page (result: `evidence/automated/contrast.txt`).

| Use | Foreground | Background | Ratio |
|---|---|---|---|
| Body text on white | `#12302b` | `#ffffff` | 14.16:1  |
| Muted text on white | `#455a54` | `#ffffff` | 7.39:1  |
| Muted text on cream | `#455a54` | `#f7f3e9` | 6.66:1  |
| Muted text on ice (tint sections) | `#455a54` | `#eef5f4` | 6.68:1  |
| Links and headings (forest) on white | `#0b5347` | `#ffffff` | 8.96:1  |
| Kicker / brand accent (sand) on white | `#8a5f12` | `#ffffff` | 5.64:1  |
| Kicker (sand) on cream | `#8a5f12` | `#f7f3e9` | 5.09:1  |
| Button text | `#ffffff` | `#0b5347` | 8.96:1  |
| Accent button text (gold button) | `#241a00` | `#f2b84b` | 9.60:1  |
| Text on deep green (footer, banner) | `#ffffff` | `#062f2a` | 14.50:1  |
| Banner text | `#d9eae2` | `#062f2a` | 11.62:1  |
| Footer text | `#cde0d6` | `#04201d` | 12.39:1  |
| Gold kicker on deep green | `#f0c36a` | `#062f2a` | 8.79:1  |
| Header notice bar | `#dcebe4` | `#04201d` | 13.86:1  |
| Count badge | `#2a1d00` | `#f2b84b` | 9.21:1  |
| Chip text on mint | `#25453e` | `#eef5f4` | 9.50:1  |
| Error text | `#a4161a` | `#ffffff` | 7.75:1  |
| Error box | `#5c0d10` | `#fdeeee` | 12.26:1  |
| Success box | `#073d1f` | `#e8f5ec` | 11.03:1  |
| Info box | `#254a40` | `#eaf4ee` | 8.76:1  |
| Warning box | `#4d3608` | `#fff6e0` | 10.56:1  |
| Focus ring on light (non-text) | `#b86e00` | `#ffffff` | 3.99:1 |
| Focus ring on dark (non-text) | `#f0c36a` | `#062f2a` | 8.79:1 |
| Form field border (non-text) | `#667b75` | `#ffffff` | 4.51:1 |
| Month bar "on" cell | `#ffffff` | `#0b5347` | 8.96:1  |
| Month bar "off" cell | `#3b5249` | `#d5e2dc` | 6.32:1  |

**Text on hero images.** White text sits on a dark green gradient overlay (72 % to 92 % opacity) over the image; pill-shaped chips and meta labels on the image have their own dark fill. The worst case (brightest pixel behind each text element; for pill controls the 10 % brightest pixels, i.e. the antialiased border arc of the rounded corners, which is a small share of a 44 px high pill, are ignored) is measured by `qa.py` and written to `contrast.txt`.
**Colour is never the only signal:** errors have text and the word "problem", the active page has a bold label and an underline, pressed filter chips are filled and set `aria-pressed`.

## 3. Typography
| Element | Size (mobile → desktop) | Notes |
|---|---|---|
| h1 | 2.3 rem → 3.2 rem (768) → 3.6 rem (1280); hero h1 2.5 → 3.6 → 4.2 rem | system sans-serif, weight 800, tight letter-spacing |
| h2 | 1.8 rem → 2.2 rem | |
| h3 | 1.2 rem | |
| Body | 1 rem, line height 1.65 | system fonts (system-ui, Segoe UI, Roboto …); users' font-size settings are respected (rem units) |
| Small text | ≥ 0.78 rem | notice bar, kickers, month bar |

## 4. Layout and breakpoints (mobile-first)
- Base styles are for 320 px and up; no horizontal scrolling from 320 px.
- Design widths: **360 px** (mobile), **768 px** (tablet), **1100 px** (desktop navigation), **1280 px** (wide).
- 768 px: cards in 2 columns, stat tiles in 4, feature blocks side by side, destination page with a sticky facts column, the Home featured grid becomes a 4-column bento (first tile 2×2).
- 1100 px: navigation becomes a row of links (below that it is behind a "Menu" button); My Trip becomes two columns.
- 1280 px: card grids in 3 columns.
- Layout uses CSS Grid (card grids, bento, footer, facts, month bar, trip layout) and Flexbox (header bar, navigation, buttons, filters, banners).
- Content width is capped at 1200 px; side padding 16 px (mobile) and 28 px (tablet and up).

## 5. Components
**Header.** Sticky. A thin notice bar (short text on mobile: "Student project · teaching purposes only"; full text from 768 px: "Created by students and used for teaching purposes only · Not an official tourism or safety advisory"), then logo and navigation. A sticky header can cover focused content (WCAG 2.4.11); therefore `scroll-padding-top: 130px` is set and `qa.py` walks the keyboard focus on every page and reports any focused element that is covered. A skip link is the first focusable element. A visually hidden `role="status"` region (`data-live`) announces My Trip changes.
**Navigation.** Six links plus "My Trip" (a filled pill with a count badge from 1100 px). Current page: `aria-current="page"`; destination pages mark "Destinations"; the three sub-pages of Plan Your Trip mark that link with `aria-current="true"` and show a breadcrumb. The badge is `aria-hidden`; the link's accessible name carries the count.
**Buttons.** Pill-shaped, minimum height 48 px. Primary: forest fill, white text. Accent: gold fill, dark text (one per view, search/main action). Ghost: transparent with border. Hover darkens or tints. Text links are underlined, bold, 44 px high.
**Hero.** Full-width image (`fetchpriority="high"`, decorative, `alt=""`), dark gradient overlay, eyebrow, h1, lead text. Home adds a search form and type chips; destination pages add breadcrumb, meta pills and the save button.
**Cards.** Image (16:10) with a type badge, h3, short text, meta pills (duration, difficulty), save button. The h3 link covers the whole card through a `::after` overlay (one tab stop per card; the visible link text plus an `sr-only` suffix is the accessible name); the card shows a 3 px focus outline via `:focus-within`.
**Bento tiles (Home).** Image tiles with the title over a dark gradient; each tile is one link.
**Save button.** Toggle with `aria-pressed`, heart symbol (decorative) and the visible word "Save" / "Saved"; the accessible name adds the place name and "to My Trip" (visible text is contained in the name, WCAG 2.5.3); 44 px high.
**Destination page.** Hero, about text, highlights and tips as check lists, gallery of three thumbnails (buttons) opening the viewer, a sticky "Quick facts" panel (definition list, month bar), related places.
**Month bar.** Twelve cells, filled for suitable months; every cell has visually hidden text ("suits this place" / "less suitable") so colour is not the only signal.
**My Trip.** Two columns from 1100 px: saved places (thumbnail, name, note field, up/down/remove buttons with full accessible names) and a side column with settings, the day-by-day plan and the packing checklist; copy, download and print tools; empty state with a link to the destinations.
**Chips (filter).** Toggle buttons with `aria-pressed`; 44 px high.
**Forms.** Visible label above each field, hint text linked with `aria-describedby`, 2 px border (4.21:1), required marked with `*` (hidden from screen readers) and `aria-required`, error text below the field in red with bold weight, error summary box at the top with links to the fields, `autocomplete` on name and e-mail. Success and failure messages use `role="status"` and keep entered data on error.
**Photo viewer.** Native `<dialog>` opened with `showModal()`, `aria-label="Photo viewer"`, previous / next / close buttons, arrow keys, Escape and backdrop click close it, focus returns to the thumbnail. The caption names the picture number ("Photo 2 of 3") and repeats its alt text.
**Accordion.** Native `<details>`/`<summary>`; plus/minus icon is decorative.
**Table.** Real `<table>` with caption, `scope` headers, inside a focusable scroll region so it can be scrolled by keyboard on small screens.
**States.** Loading (spinner + text), error (red box + "Try again" button), empty (dashed box). Status text for the result count is a `role="status"` region.

## 6. Focus
3 px solid outline with 3 px offset on every interactive element (`:focus-visible`): `#b86e00` on light areas and `#f0c36a` on dark areas. Never removed. The main region receives focus from the skip link without a ring.

## 7. Motion
Small hover transitions (card lift, image zoom, button colour), a loading spinner and smooth scrolling. With `prefers-reduced-motion: reduce`, all transitions and animations are switched off and smooth scrolling is disabled.

## 8. Imagery
The pictures are **computer-generated landscapes, not photographs**. A Python script (`design/source/make_photos.py`, written with AI help, seeded and reproducible) builds layered mountains, mist, water, pines, huts and arches with procedural noise; masters are exported by `make_assets.py` to AVIF and WebP in three widths (400/800/1200 px; hero 640/1024/1600 px) – 168 files, about 3.4 MB in total. Real photographs could not be downloaded in the authors' work environment and unlicensed photos are a legal risk; replacing the files with the authors' own or properly licensed photographs is described in `design/ASSETS.md`. Hero backgrounds are decorative (`alt=""`); every other image has a description that says what is shown (and "Generated landscape"). Each destination has three views (different times of day) for the gallery. Logo and favicon are SVG. The footer, the destination pages and *Plan your trip → Sources & image credits* state that the images are generated.

## 9. Logo
A "tour planner" mark: a snow-capped mountain with a dotted route leading to a map pin, in a rounded dark-green square (gold route and pin, off-white mountain). Lockup: mark + "Discover Kashmir" (serif) + "TOUR PLANNER" (spaced capitals). In the page header the wordmark is live text beside the SVG mark, so it scales with the user's text settings and is read by screen readers.
Files: `src/assets/logo-mark.svg`, `src/assets/logo.svg` (lockup), `src/assets/favicon.svg`, `src/assets/apple-touch-icon.png`, sources in `design/source/`.
