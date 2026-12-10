# Auxcons — 698 icons, outline + filled, 1.25 / 1.5 / 2

**Live Preview:** https://robzilla1738.github.io/Auxcons/

Original drawings on a 24 × 24 grid, in two styles (outline and filled) and three stroke weights. Every icon is drawn once from shared geometry, so the outline and filled versions line up exactly, and every weight shares the same keylines.

## What's inside

```
svg/
  outline/1.25/*.svg   698 icons, editable strokes
  outline/1.5/*.svg
  outline/2/*.svg
  filled/1.25/*.svg    698 icons, single flattened path each
  filled/1.5/*.svg
  filled/2/*.svg
sprite/
  outline-1.25.svg  outline-1.5.svg  outline-2.svg
  filled-1.25.svg   filled-1.5.svg   filled-2.svg
icons.json             name, category and search tags for every icon
preview/index.html     browsable preview (open with icons-data.json beside it, served over http)
contact-sheets/*.png   every icon at a glance, per style and weight
CHANGES-geometry.md    round 3 log: proportions and geometry, one line per icon
CHANGES-joins.md       round 4 log: every join checked, one line per icon
CHANGES-round5.md      round 5 log: the icons you flagged, one line per icon
source/                the generator (Python) and the style guide (STYLE.md)
```

## Categories

Interface (120), Arrows (57), Communication (56), Media (48), Files & Editing (76), Devices & Data (64),
Commerce & Security (49), Weather, Places & Time (65), Life & Objects (50), Development (54) and
Design & UI (59).

## Grid and keylines

- Canvas 24 × 24, `viewBox="0 0 24 24"`. Live area is 2–22 (stroke centerlines), so a 2px stroke never touches the edge.
- Keylines: circle r = 10, square 18 × 18 at (3, 3) with 3 corner radius, portrait rectangle 15 × 20 (radius 2.5), landscape rectangle 20 × 14–16 (radius 2.5).
- Round caps and round joins everywhere. Corners are softened (1.5–3 radius) to match the reference's friendly feel.
- Parallel strokes keep at least 3 units between centerlines, so details stay open at 1.25 and still read at 2.
- Joins are exact: a stroke that meets another ends precisely on its centerline (no bumps or notches), curves meet lines tangentially, and anything meant to stay separate keeps at least 3 units of space. In the filled style, knock-outs either cut cleanly through an edge or stop with a solid margin, so there are no hairline slivers.
- Modifiers (plus, minus, check, x, dot) sit bottom right at (18, 18) with a cleared halo, or inside the container when the icon is a file, folder or calendar.

## Styles

**Outline** — strokes only, `fill="none"`, `stroke="currentColor"`, `stroke-width` 1.25, 1.5 or 2. Strokes stay editable.

**Filled** — the same drawing with the main body made solid and inner details knocked out as gaps of the same weight, flattened to one path with `fill="currentColor"` and even-odd fill. Line-only icons (arrows, chevrons, plus, minus and similar) look the same in both styles by design.

Both styles color with `currentColor`, so they follow the surrounding text color.

## Using them

Inline SVG:

```html
<svg width="24" height="24"><!-- paste the file contents --></svg>
```

Sprite:

```html
<svg width="24" height="24"><use href="sprite/outline-1.5.svg#heart"/></svg>
```

Size them at 16, 20, 24, 32 or 48 for the crispest result; 1.25 suits 16–20px, 1.5 suits 24px, 2 suits 24–32px and bold UI.

## Regenerating

The `source/` folder holds the generator. With Python 3 plus `skia-pathops`, `cairosvg` and `cairocffi`:

```
python3 build.py     # renders and checks every icon (bounds, filled vs raster reference)
python3 review.py OUT <module>   # close-up review sheets for one module
python3 audit.py <module>        # measures size, centring, symmetry and grid fit
python3 family.py OUT.png a,b,c  # compares related icons side by side
python3 joins.py [module]        # finds imperfect joins: near-misses, overshoots, kinks, slivers, hairline gaps
python3 zoom.py OUT [module]     # 7.5x close-ups of every weight and style with join hints marked
python3 export.py    # writes svg/, sprite/, icons.json and preview data
```

Icons are defined in `source/icons/*.py` with a small geometry vocabulary described in `STYLE.md`.

## Originality

Every icon was drawn for this pack. None are copied or traced from existing icon libraries.
