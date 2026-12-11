# Icon pack style guide (for everyone drawing icons)

The pack: 698 original icons, each in OUTLINE (editable strokes) and FILLED (one flattened path),
both exported at stroke widths 1.25, 1.5 and 2. You draw each icon ONCE as geometry; the kit derives
both styles at all widths. Look at `icons/a_core.py` (the reference set) and `icons/_shared.py`
before drawing, and render `a_core` next to your work to match its weight and size.

## Grid
- Canvas 24 x 24. All coordinates are stroke CENTERLINES.
- Live area: centerlines stay inside 2..22 (ink reaches 1..23 at 2px). `sheet.py` flags anything outside.
- Keyline shapes (use these sizes for the main body so icons feel the same size):
  - circle: r = 10 at (12,12)
  - square: 18 x 18 at (3,3), rx 4         (tactile squircle: SQ())
  - portrait: 15 x 20 at (4.5,2), rx 3.25  (documents, phones, badges)
  - landscape: 20 x 14..16 centred, rx 3.25 (screens, cards, mail, folders)
  - triangles / stars / irregular shapes may use the full 20 x 20.
- Prefer coordinates on a 0.25 grid; put horizontal/vertical strokes on .0 or .5 values.
- Optical centring: centre the visual mass, not the bounding box math (see star in a_core).

## Strokes and corners
- Round caps and round joins always (the kit sets these).
- Corner radii: 18x18 squircles 4.0, portrait/landscape containers 3.0-3.25, modular tiles 2.5-2.75, medium shapes 1.5-2, small parts 1.
  No sharp container corners. Arrow/chevron tips are sharp in geometry (round join softens them).
- Parallel strokes: centerline distance >= 3 (so 2px weight still has a 1px gap). Prefer 3.5-4.
- Interior marks: keep >= 3 units from the container's centerline so the filled knock-outs read at 2px.
- Arrowheads: 45 degree legs, length ~4.5 for full-size arrows, ~3 for small ones (use `head()`).
- Keep details few. If it does not read at 16-24px, simplify.
- Visual weight: fewer, larger shapes. Avoid tiny closed loops (< r 1.5) and dense hatching.

## Filled style (roles)
Every element has a role that only matters for the filled style. Elements are processed in order.
- default (stroke): stays a stroke in both styles.
- `.f`  solid body: closed shape filled + its stroke.          e.g. circ(12,12,10).f
- `.k`  knock-out: its stroke is CUT out of what is above it.   e.g. line(...).k inside a .f body
- `.h`  hole: the shape's AREA is cut out.
- `.F`  solid body with a clear gap (= stroke width) around it, for overlapping parts.
- `.G`  gap only: clears space (stroke width around the shape, plus its area if closed).
- `.oo` outline-only element, `.fo` filled-only element (use to draw a trimmed version for outline
  and a full overlapping version + `.F`/`.G` gap for filled).
- `.R`  on a `.F`/`.G` gap: rounds the corners the gap leaves in the solid (radius 0.45 x width)
  and drops any sliver thinner than 0.9 x width next to it. Every "off" slash uses `.G.R.fo`.
- `min_w` on an element: it is drawn only at widths >= min_w (for a detail that would close up
  to a speck at the thinner widths; no icon needs it at the moment).
- `.O`  outline gap: the "off" slash is drawn as `line(3,3,21,21).O`. In the outline style every
  other stroke is trimmed where it comes within w + 1.0 of the slash, so the slash always has 1.0 of
  clear white on each side, at every width (outline geometry is therefore width dependent; the
  preview carries per-width outline markup). Remnants shorter than 2.0 are dropped; set
  `el.omin = n` to change that for one element (wifi-off keeps its short stubs with 1.5, server-off
  drops its corner wedges with 12). Pair it with `.G.R.fo` for the filled style, and cut any wedge
  you dropped in outline with a `.h.fo` polygon so both styles show the same parts.

## Stacks (multiple mails, images, files, folders, copy)
The back layer is the same shape offset 3 up and 3 left, drawn as a plain line in both styles;
its corner (r 5.5) is concentric with the front's corner, and its arms stop exactly opposite the
front's straight edges. Use `stack_back()` (f_files) or the copies in d_comms / e_media.
Good filled icons: the main silhouette is solid, interior details are knock-outs, nothing
important disappears, knock-outs never touch the outer edge unless the notch is intended.
Pure line icons (x, arrows, chevrons, menu) may be identical in both styles; any icon that has a
natural body (bubble, play triangle, document, tag, shield, battery, phone...) must fill it.
For a mark that crosses the body edge, end the knock-out inside the body and draw the outside
part as a normal stroke, or use `.G` to make a gap.

## Primitives (kit.py)
line(x1,y1,x2,y2) · pl(x,y,x,y,...) polyline · pg(...) polygon · circ(cx,cy,r) · ell(cx,cy,rx,ry)
rect(x,y,w,h,r) · P("svg path d") · dot(x,y) (a round dot sized to the stroke) · arc(cx,cy,r,a0,a1)
(degrees, 0 = east, positive = clockwise on screen) · rpoly(points, r, closed=True) rounded polygon/
polyline · head(dir_deg, tip_x, tip_y, size) arrowhead · arc_arrow(cx,cy,r,a0,a1,size) · body(d)
open silhouette (shoulders) · T(els, dx, dy, sx, sy, rot, cx, cy) transform · flipx/flipy.
_shared.py: doc(), DOC_BODY/DOC_FOLD, folder()/FOLDER, cloud()/cloud_el(), person(), badge helpers
b_plus/b_minus/b_x/b_check at (18,18) + badge_clear(), union_shape(), screen().
Register: `@icon("name", C, "tags words")` on a function that returns a list of elements.

## Modifiers (plus/check/x/minus on another object)
Put the modifier at bottom-right, centred (18,18), about 6 x 6. Either draw the main object smaller
and to the upper-left so they do not touch (centerline gap >= 3), or trim the main object in the
outline (.oo path) and use a full shape + badge_clear() in the filled style. Be consistent within
a family (all file-* the same way, all user-* the same way).

## Checking
python3 sheet.py OUT.png <your_module> --w 1.5 --px 64 --cols 8     (also --w 1.25 and --w 2)
Then look at the PNG. Left tile = outline, right tile = filled. `!!` lines are errors to fix.
Every icon must: be recognisable at a glance, match a_core in size and weight, have a filled
version that reads as solid, stay in bounds, and have no lines that collide at 2px.

## Originality
Draw every icon yourself from these rules. Do not copy, trace or look up paths from any existing
icon library (Lucide, Feather, Heroicons, Tabler, Phosphor, Material, Font Awesome, etc.).
python3 zoom.py OUT --names a,b,c --per 7 --px 120     8x views, every style and width, with join hints
python3 ctx.py OUT.png --names a,b,c [--w 1.5]         real size (16, 20, 24 px) on light and dark, next
                                                       to each other: judge a family at the size it is used

## Hands (round 6)
Every hand is one `fpoly` silhouette (icons/_shared.py): corners given as (x, y, r), each r > 0 an exact
tangent arc, cusps allowed between fingertips, nothing built by boolean union. Fingers are 3.5 wide with
semicircle tips (r 1.75) sharing walls (`finger_row`), handshake fingers 3 wide; thumbs are capsules with a
semicircle tip and enter the palm through a soft r 1 crotch; convex palm corners are r 2.5 to 5.5. Cuffs
share the arm's end edge; the filled style sets them off with a rounded knock-out (`.k.R.fo`) along it.
