# Auxcons — 1,198 icons, outline + filled, 1.25 / 1.5 / 2

[Browse all icons](https://robzilla1738.github.io/Auxcons/) · [See the 500 new icons](https://robzilla1738.github.io/Auxcons/#new)

Each of the 1,198 original drawings uses a 24 × 24 grid. Two styles and three weights give you 7,188 SVGs. Every icon is drawn once from shared geometry, so the outline and filled versions line up exactly, and every weight shares the same keylines.

## What's inside

```
svg/
  outline/1.25/*.svg   1,198 icons, editable strokes
  outline/1.5/*.svg
  outline/2/*.svg
  filled/1.25/*.svg    1,198 icons, single flattened path each
  filled/1.5/*.svg
  filled/2/*.svg
sprite/
  outline-1.25.svg  outline-1.5.svg  outline-2.svg
  filled-1.25.svg   filled-1.5.svg   filled-2.svg
icons.json             name, category and search tags for every icon
preview/index.html     browsable preview (open locally with icons-data.js beside it)
contact-sheets/*.png   every icon at a glance, per style and weight
CHANGES-geometry.md    round 3 log: proportions and geometry, one line per icon
CHANGES-joins.md       round 4 log: every join checked, one line per icon
CHANGES-round5.md      round 5 log: the icons you flagged, one line per icon
source/                the generator (Python) and the style guide (STYLE.md)
```

## Categories

| Category | New icons | Total |
| --- | ---: | ---: |
| Interface | 48 | 168 |
| Arrows | 37 | 94 |
| Communication | 38 | 94 |
| Media | 28 | 76 |
| Files & Editing | 55 | 131 |
| Devices & Data | 54 | 118 |
| Commerce & Security | 40 | 89 |
| Weather, Places & Time | 57 | 122 |
| Life & Objects | 53 | 103 |
| Development | 48 | 102 |
| Design & UI | 42 | 101 |
| **All categories** | **500** | **1,198** |

## Grid and keylines

- Canvas 24 × 24, `viewBox="0 0 24 24"`. Live area is 2–22 (stroke centerlines), so a 2px stroke never touches the edge.
- Keylines: circle r = 10, square 18 × 18 at (3, 3) with radius 4, portrait rectangle 15 × 20 (radius 3.25), landscape rectangle 20 × 14–16 (radius 3.25).
- Round caps and round joins everywhere. Smaller details use tighter corner radii than their containers.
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

Run the generator from `source/` with Python 3, `skia-pathops`, `cairosvg`, `cairocffi`, `numpy` and `Pillow>=10.1`. CairoSVG also needs the Cairo system library.

```
python3 build.py OUT             # builds OUT/_build.json and checks fills against raster references
python3 review.py OUT <module>   # close-up review sheets for one module
python3 audit.py <module>        # measures size, centring, symmetry and grid fit
python3 family.py OUT.png a,b,c  # compares related icons side by side
python3 joins.py [module]        # finds imperfect joins: near-misses, overshoots, kinks, slivers, hairline gaps
python3 zoom.py OUT [module]     # 7.5x close-ups of every weight and style with join hints marked
python3 export.py OUT/_build.json ..   # writes SVGs, sprites, metadata and preview data
python3 contact.py OUT/_build.json ../contact-sheets/outline-1.5.png 1.5 o
```

Repeat the contact sheet command with each weight and style (`o` for outline, `f` for filled), matching the output filename.

Icons are defined in `source/icons/*.py` with a small geometry vocabulary described in `STYLE.md`.

## Originality

Every icon was drawn for this pack. None are copied or traced from existing icon libraries.
