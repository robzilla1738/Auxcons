from kit import *
from icons._shared import *
import math
C = "Files & Editing"

# ---------------------------------------------------------------- local helpers
def solid_dot(x, y, r=1.25):
    """Round paint dot: solid in outline, knocked out of the body in filled."""
    # filled: a hole the same size as the outline dot (r + 0.5) at every width; it was r + w/2, which at
    # width 2 left 0.56 bridges between palette dots
    e = circ(x, y, r).oo
    e._svg = '<circle cx="%g" cy="%g" r="%g" fill="currentColor" stroke="none"/>' % (x, y, r + 0.5)
    return [e, circ(x, y, r + 0.5).h.fo]

def ko_disc(x, y, r):
    """Ring in outline, solid knock-out disc in filled."""
    return [circ(x, y, r).oo, circ(x, y, r).k.fo, circ(x, y, r).h.fo]

def F(*marks):
    """Document + marks knocked out of the body in the filled style."""
    return doc() + [m.k for m in marks]

def ko(el):
    """Outline: stroke. Filled: the whole shape (area + stroke) punched out of the body."""
    return [el.oo, T(el).k.fo, T(el).h.fo]

def D(*marks):
    return folder() + [m.k for m in marks]

def fine(el, n=3):
    """Same path with every cubic split in n pieces, so the stroke-to-outline step of the
    filled style follows tight curves accurately. Keeps the element's role."""
    def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    out = []; cur = None
    for c, a in parse_d(el.d):
        if c == "C":
            seg = [cur, a[0:2], a[2:4], a[4:6]]
            for i in range(n, 0, -1):
                t = 1.0 / i
                p, q, r = lerp(seg[0], seg[1], t), lerp(seg[1], seg[2], t), lerp(seg[2], seg[3], t)
                pq, qr = lerp(p, q, t), lerp(q, r, t); m = lerp(pq, qr, t)
                out.append("C%.3f %.3f %.3f %.3f %.3f %.3f" % (p + pq + m))
                seg = [m, qr, r, seg[3]]
            cur = a[4:6]
        elif c == "Z": out.append("Z")
        elif c == "A": out.append("A%g %g %g %d %d %.3f %.3f" % a); cur = a[5:7]
        else: out.append("%s%.3f %.3f" % (c, a[0], a[1])); cur = a
    e = P("".join(out)); e.role = el.role; e.only = el.only
    return e

# document mark centre (safe area x 8..16, y 10..18)
MX, MY = 12, 14.5
# folder mark centre (safe area x 8..16, y 10..17)
FX, FY = 12, 13.5

# ---------------------------------------------------------------- files
@icon("file", C, "document page blank new")
def _(): return doc()

@icon("file-text", C, "document page text lines notes")
def _(): return F(line(8, 10.5, 12, 10.5), line(8, 14.5, 16, 14.5), line(8, 18.5, 16, 18.5))

@icon("file-plus", C, "document new add create")
def _(): return F(line(MX, MY - 3, MX, MY + 3), line(MX - 3, MY, MX + 3, MY))

@icon("file-minus", C, "document remove delete subtract")
def _(): return F(line(MX - 3, MY, MX + 3, MY))

@icon("file-check", C, "document done approved verified")
def _(): return F(pl(8.75, 14.5, 11, 16.75, 15.25, 12.5))

@icon("file-x", C, "document delete remove error")
def _(): return F(line(9.25, 11.75, 14.75, 17.25), line(14.75, 11.75, 9.25, 17.25))

@icon("file-search", C, "document find lookup magnifier")
def _():   # handle starts exactly on the lens ring (was 0.08 off it), 45 deg like a_core search
    e = 11.25 + 2.75 / math.sqrt(2), 13.75 + 2.75 / math.sqrt(2)
    return F(circ(11.25, 13.75, 2.75), line(e[0], e[1], 15.5, 18))

@icon("file-code", C, "document source script developer")
def _(): return F(pl(10.5, 12, 8, 14.5, 10.5, 17), pl(13.5, 12, 16, 14.5, 13.5, 17))

@icon("file-image", C, "document picture photo")
def _():
    # 45-degree ridges like `image`; mark spans x 8..16, y 10.75..18.25 (centred on MX, MY). Corner radius
    # 0.625*sqrt2 so the two fillets on the short 1.77 segment meet exactly (r 0.75 left a 0.27 stub).
    return doc() + [rpoly([(8, 18.25), (10.75, 15.5), (13, 17.75), (14.25, 16.5), (16, 18.25)], 0.625 * math.sqrt(2), closed=False).k] + \
        ko(circ(14.25, 12.25, 1.5))

@icon("file-audio", C, "document music sound song")
def _():
    # stem and flag as one path with music-note's 0.75 corner (were two strokes meeting at a sharp corner)
    return doc() + [rpoly([(12.5, 16.25), (12.5, 10.75), (15.5, 12.25)], 0.75, closed=False).k] + ko(circ(10.5, 16.25, 2))

@icon("file-video", C, "document movie film play")
def _(): return doc() + ko(rpoly([(10.25, 11.25), (15.5, 14.5), (10.25, 17.75)], 1))   # play shape and optical shift as e_media

@icon("file-archive", C, "document zip compressed")
def _():
    # round 5: one zipper column at x 9.5, hanging from the top edge in the part left of the fold. Teeth 1.25
    # long alternate left/right of the column 3 apart (caps on the column 3.0 apart, never merging); the right
    # tooth keeps 3.15 from the fold's curve. Pull 4 x 5 centred on the column, 3 below the last tooth like the
    # teeth gaps, 3.0 clear of the left and bottom edges; its counter is 2 x 3 at width 2 (the old 3.5 x 4 tab
    # closed to a dot: "o" look). The whole zipper spans y 5..19, centred top to bottom on the page.
    return F(line(8.25, 5, 9.5, 5), line(9.5, 8, 10.75, 8), line(8.25, 11, 9.5, 11),
             rect(7.5, 14, 4, 5, 1.5))

@icon("file-spreadsheet", C, "document table sheet excel csv")
def _(): return F(rect(8, 11, 8, 7, 1), line(8, 14.5, 16, 14.5), line(12, 11, 12, 18))

@icon("file-lock", C, "document secure private protected")
def _(): return F(P("M10 14V12.5a2 2 0 0 1 4 0V14"), rect(8.5, 14, 7, 4.5, 1))

@icon("file-down", C, "document download save export")
def _(): return F(line(MX, 10.75, MX, 18.25), head(90, MX, 18.25, 3.5 * math.sqrt(2)))   # small arrowhead: legs 3.5 x 3.5

# STACK RULE (round 5; the same rule is used by mails, images, files, folders and copy):
#   - Offset: the back layer sits 3 up and 3 left of the front (3 centreline gap = 1 clear unit at width 2).
#   - Shape: only the back's top-left corner and its two straight edges show. They are the front's own top-left
#     corner and edges offset outward by 3, so the corner is concentric with the front's: radius = front r + 3.
#   - Ends: each arm ends exactly opposite the end of the front's straight edge beside it (the next corner's
#     tangent point, or the fold vertex / tab top end), so both layers' straight edges have the same length.
#     Round caps; the ends are 3 from the front's stroke, never nearer.
#   - Style: the back is a plain stroke in both outline and filled; the front is the solid body.
#   - Size: the front is sized so that the pair fills the live area like a single icon (pair box centred).
# files: two identical 12.5 x 14 folded sheets; back sheet wraps cleanly lower-left with curved ends
FRONT = "M15.75 2.5H10.5A2.5 2.5 0 0 0 8 5v9A2.5 2.5 0 0 0 10.5 16.5H18A2.5 2.5 0 0 0 20.5 14V7.25Z"
FRONT_FOLD = "M15.75 2.5V5.5a1.75 1.75 0 0 0 1.75 1.75h3"
FRONT_FOLD_F = "M15.75 1V5.5a1.75 1.75 0 0 0 1.75 1.75h4.5"

@icon("files", C, "documents multiple copies stack")
def _():
    return stack_wrap_ll(8, 2.5, 20.5, 16.5, r=2.5, dx=4.5, dy=5.0) + [
        P(FRONT).F, P(FRONT_FOLD).k.oo, P(FRONT_FOLD_F).k.R.fo]

# ---------------------------------------------------------------- folders
@icon("folder", C, "directory files")
def _(): return folder()

@icon("folder-plus", C, "directory new add create")
def _(): return D(line(FX, FY - 3, FX, FY + 3), line(FX - 3, FY, FX + 3, FY))

@icon("folder-minus", C, "directory remove delete")
def _(): return D(line(FX - 3, FY, FX + 3, FY))

@icon("folder-check", C, "directory done synced")
def _(): return D(pl(8.75, 13.5, 11, 15.75, 15.25, 11.5))

# Back = the shared folder's left side and tab (tab written without FOLDER's 1.36 deg kinks, see report),
# its bottom-left corner flowing straight into the flap's bottom edge at (5.5, 20); its right side (x 19)
# lands exactly on the flap's top edge, on the straight part. The flap's left side leaves that point at
# 68.5 deg, 3.5 clear of the back's side where the corner arc starts (it used to run along it in a blob).
OPEN_TAB = "M3 6.5A2.5 2.5 0 0 1 5.5 4H8.75Q9.72 4 10.35 4.8L11.65 6.45Q12.28 7.25 13.25 7.25H16.5A2.5 2.5 0 0 1 19 9.75V11"
OPEN_BACK = "M5.5 20A2.5 2.5 0 0 1 3 17.5V6.5" + OPEN_TAB[OPEN_TAB.index("A"):]
# filled: the back stops at y 17 (horizontal cut), where its strip beside the flap is still 1.45 wide at
# width 2, instead of tapering into a needle down the flap's gap; its top-right corner is r1, so the flap's
# gap cuts it square-ish (>= 68 deg) instead of leaving a tapered tip of the r2.5 arc.
OPEN_BACK_F = ("M3 17V6.5" + OPEN_TAB[OPEN_TAB.index("A"):OPEN_TAB.index("H16.5")] +
               "H18A1 1 0 0 1 19 8.25V11H9.25L6.6842 17Z")
OPEN_FLAP = [(9.25, 11), (21.75, 11), (18, 20), (5.5, 20)]   # parallelogram: both sides slope 3.75 in 9.0

@icon("folder-open", C, "directory browse opened")
def _():
    return [P(OPEN_BACK).oo, P(OPEN_BACK_F).f.fo, rpoly(OPEN_FLAP, [1.5, 1.5, 2, 0]).F]

# folders: two identical 14 x 12 folders; back folder wraps cleanly lower-left with curved corners at both ends
FOLD_FRONT = ("M7.5 6A2.5 2.5 0 0 1 10 3.5H12.5Q13.3 3.5 13.85 4.2L14.9 5.55Q15.45 6.25 16.3 6.25H19"
              "A2.5 2.5 0 0 1 21.5 8.75V13.5A2.5 2.5 0 0 1 19 16H10A2.5 2.5 0 0 1 7.5 13.5Z")

@icon("folders", C, "directories multiple stack")
def _():
    return stack_wrap_ll(7.5, 3.5, 21.5, 16, r=2.5, dx=5.0, dy=4.5) + [P(FOLD_FRONT).F]

# ---------------------------------------------------------------- storage / reading
@icon("archive", C, "box storage store old")
def _():
    bo = "M4.5 9V18.5A2.5 2.5 0 0 0 7 21h10a2.5 2.5 0 0 0 2.5-2.5V9"
    # handle 1 lower (y 14): at width 2 its filled knock-out touched the lid's gap; now 1.0 solid between
    return T([P(bo).oo, P(bo + "Z").f.fo, rect(2.5, 3.5, 19, 5.5, 1.5).F, line(10, 14, 14, 14).k], 0, -0.25)

@icon("save", C, "floppy disk store")
def _():
    # outline: shutter and label end exactly on the top / bottom edge centrelines. Filled: both knock-outs run
    # 2.5 past the edges, full-width notches (they stopped on the edge, leaving hairline bridges at the ends).
    return [rpoly([(3, 3), (16.5, 3), (21, 7.5), (21, 21), (3, 21)], [3, 1.5, 1.5, 3, 3]).f,
            P("M7.5 3v3a1.5 1.5 0 0 0 1.5 1.5h5A1.5 1.5 0 0 0 15.5 6V3").k.oo,
            P("M7.5 0.5V6a1.5 1.5 0 0 0 1.5 1.5h5A1.5 1.5 0 0 0 15.5 6V0.5").k.fo,
            P("M7 21v-5.5A1.5 1.5 0 0 1 8.5 14h7a1.5 1.5 0 0 1 1.5 1.5V21").k.oo,
            P("M7 23.5V15.5A1.5 1.5 0 0 1 8.5 14h7a1.5 1.5 0 0 1 1.5 1.5V23.5").k.fo]

@icon("notebook", C, "journal notes spiral diary")
def _():
    out = [rect(5.5, 2, 15, 20, 2.5).f]
    for y in (7, 12, 17):
        out.append(line(3, y, 8, y))
    out += [line(12, 8.5, 16.5, 8.5).k, line(12, 12, 15, 12).k]
    return out

@icon("book", C, "read library manual guide")
def _():
    return [P("M19.5 17V4A1.5 1.5 0 0 0 18 2.5H7A2.5 2.5 0 0 0 4.5 5v14.5A2.5 2.5 0 0 1 7 17Z").f,
            P("M19.5 17v3a1.5 1.5 0 0 1-1.5 1.5H7a2.5 2.5 0 0 1-2.5-2.5"), line(9, 7.5, 15, 7.5).k]

# page curves arrive level at the corner arcs (controls 7.8 4 / +3.3 0; were 0.1 off level: 1.74 deg kinks)
PAGE_L = "M12 6.5C10.3 5 7.8 4 4.5 4A1.5 1.5 0 0 0 3 5.5V17a1.5 1.5 0 0 0 1.5 1.5c3.3 0 5.8 1 7.5 2.5Z"

@icon("book-open", C, "read reading pages manual")
def _():
    # filled spine runs out through the top V but stops at 19.6, so the bottom V stays one piece with >= 1.05
    # solid round the slit end (it cut the V into two needle tips)
    return T([P(PAGE_L).f, flipx(P(PAGE_L)).f, line(12, 6.5, 12, 21).oo, line(12, 5, 12, 19.6).k.fo], 0, -0.5)

# round 5: the three equal r1.5 pills read as "00/". Now three book spines of different height (17, 14, 12) on
# one baseline (y 20.5): small r1 corners (square-shouldered, not pills), and two spine bands 4 in from each end.
# The third book leans 11 deg to the right on its bottom-right corner, 3+ clear of the middle book (a lean
# onto it always leaves a needle-thin V). Gaps between books 3.25. Filled: each band is a short slot knocked
# out of the solid spine, 1 in from each side (>= 1.0 solid either side at width 2), so every book stays one
# silhouette (full-width cuts broke the three books into nine blocks at 16-20 px).
LIB_BASE, LIB_TILT, LIB_PX = 20.5, 11, 19.85   # leaning book 3.75 wide: 3.09 clear of the middle one, ink <= 22.97

def _book(x, top, bands, w=4, rot=0, px=0):
    els = [rect(x, top, w, LIB_BASE - top, 1).f]
    for y in bands:
        els += [line(x, y, x + w, y).oo, line(x + 1, y, x + w - 1, y).k.fo]
    return T(els, rot=rot, cx=px, cy=LIB_BASE) if rot else els

@icon("library", C, "books shelf collection")
def _():
    return (_book(2, 3.5, (7.5, 16.5)) + _book(9.25, 6.5, (10.5, 16.5)) +
            _book(LIB_PX - 3.75, 8.5, (12.5, 16.5), w=3.75, rot=LIB_TILT, px=LIB_PX))

NEWS_PAGE = "M6.5 18.5V6A2.5 2.5 0 0 1 9 3.5h9.5A2.5 2.5 0 0 1 21 6v12a2.5 2.5 0 0 1-2.5 2.5H4.5"
NEWS_ROLL = "M6.5 8.5H4A1.5 1.5 0 0 0 2.5 10v8.5a2 2 0 0 0 4 0"

@icon("newspaper", C, "news article press blog")
def _():
    return [P(NEWS_PAGE).oo, P(NEWS_ROLL).oo,
            # filled roll seam starts 1.0 below the roll's top edge (it ended on it: hairline at the corner)
            P(NEWS_PAGE + "a2 2 0 0 1-2-2V10A1.5 1.5 0 0 1 4 8.5h2.5Z").f.fo, line(6.5, 9.5, 6.5, 18.5).k.fo,
            rect(10, 7, 7.5, 4, 1).k, line(10, 14.5, 17.5, 14.5).k, line(10, 17.5, 14.5, 17.5).k]

@icon("sticky-note", C, "post-it memo note")
def _():
    # fold ends exactly on the corner fillets (centres 20,14.586 / 14.586,20, r1 meet y 15 / x 15 at 20.910;
    # it stopped 0.35 short). Filled: the fold runs on out through both corners (clean notch, no hairlines).
    return [rpoly([(3, 3), (21, 3), (21, 15), (15, 21), (3, 21)], [3, 3, 1, 1, 3]).f,
            P("M15 20.91V17a2 2 0 0 1 2-2h3.91").k.oo, P("M15 23.5V17a2 2 0 0 1 2-2h6.5").k.R.fo]

CLIP_O = "M8.5 4H7A2.5 2.5 0 0 0 4.5 6.5v13A2.5 2.5 0 0 0 7 22h10a2.5 2.5 0 0 0 2.5-2.5v-13A2.5 2.5 0 0 0 17 4h-1.5"

@icon("clipboard-list", C, "tasks todo checklist paste")
def _():
    out = [P(CLIP_O).oo, rect(4.5, 4, 15, 18, 2.5).f.fo, rect(8.5, 2, 7, 4, 1.5).F]
    # rows 3.65 apart (were 3.5: 0.7 between dots at width 2); first row 0.85 solid below the clip's gap,
    # last dot 0.85 clear of the bottom edge
    for y in (11.35, 15, 18.65):
        out += [dot(8.25, y).k, line(12, y, 16, y).k]
    return out

@icon("signature", C, "sign autograph handwriting contract")
def _():
    return T([fine(P("M3 17C5.5 14 8.5 9.5 8.5 6.75C8.5 4.75 7.25 4 6.25 4C5 4 4.25 5.25 4.25 7.25"
                   "C4.25 11.5 5.75 15.5 8 15.5C10 15.5 10.75 12 12.75 12C14.5 12 14.25 15.5 16 15.5"
                   "C17.5 15.5 18 13 19.5 13C20.25 13 20.75 13.5 21 14")),
            line(3, 20.75, 21, 20.75)], 0, -0.25)


# ---------------------------------------------------------------- text formatting
# cap height 15 (y 4.5..19.5) for all letter glyphs
@icon("bold", C, "text strong format weight")
def _():
    return [P("M6.5 4.5h6.25a3.5 3.5 0 0 1 0 7H6.5Z"), P("M6.5 11.5h7.25a4 4 0 0 1 0 8H6.5Z")]

@icon("italic", C, "text slant format emphasis")
def _(): return [line(10.5, 4.5, 18, 4.5), line(6, 19.5, 13.5, 19.5), line(14.25, 4.5, 9.75, 19.5)]

@icon("underline", C, "text format underscore")
def _(): return [P("M7 3v10a5 5 0 0 0 10 0V3"), line(5, 21, 19, 21)]

@icon("strikethrough", C, "text format cross out delete")
def _():
    sy = 15 / 14.0
    # The S is point-symmetric about (12, 12) and both inner ends land exactly on the strike line, arriving at
    # 33 deg (the lower one started 1.07 under the line and touched it at width 2; the upper met it at 22 deg).
    return [fine(e) for e in T([P("M16.5 8C16 6.2 14.3 5 12 5C9.5 5 7.5 6.4 7.5 8.5C7.5 10.1 9.49 11.18 10.75 12"),
              P("M7.5 16C8 17.8 9.7 19 12 19C14.5 19 16.5 17.6 16.5 15.5C16.5 13.9 14.51 12.82 13.25 12")], sx=1, sy=sy)] + \
        [line(4, 12, 20, 12)]

@icon("type", C, "text font typography letter")
def _(): return [pl(5, 7, 5, 4.5, 19, 4.5, 19, 7), line(12, 4.5, 12, 19.5), line(9, 19.5, 15, 19.5)]

@icon("heading", C, "title text header h1")
def _(): return [line(6, 4.5, 6, 19.5), line(18, 4.5, 18, 19.5), line(6, 12, 18, 12)]

def _align(xs):
    return [line(a, y, b, y) for (a, b), y in zip(xs, (4.5, 9.5, 14.5, 19.5))]

@icon("align-left", C, "text paragraph left")
def _(): return _align([(3, 21), (3, 15), (3, 21), (3, 15)])

@icon("align-center", C, "text paragraph center middle")
def _(): return _align([(3, 21), (6, 18), (3, 21), (6, 18)])

@icon("align-right", C, "text paragraph right")
def _(): return _align([(3, 21), (9, 21), (3, 21), (9, 21)])

@icon("align-justify", C, "text paragraph justify block")
def _(): return _align([(3, 21)] * 4)

@icon("indent", C, "text increase indent tab")
def _(): return _align([(3, 21), (11, 21), (11, 21), (3, 21)]) + [pl(3.5, 8.5, 7, 12, 3.5, 15.5)]

@icon("outdent", C, "text decrease indent")
def _(): return _align([(3, 21), (11, 21), (11, 21), (3, 21)]) + [pl(7, 8.5, 3.5, 12, 7, 15.5)]

@icon("pilcrow", C, "paragraph mark text format")
def _():
    # bar runs from the bowl to the right stem (no overhang); glyph x 5.75..18.25 ink, centred
    # stems and bar are one path (two continuous corners instead of three strokes meeting)
    return [P("M13.5 4.5h-2.5a4.25 4.25 0 0 0 0 8.5h2.5Z").f, pl(13.5, 19.5, 13.5, 4.5, 17.5, 4.5, 17.5, 19.5)]

@icon("superscript", C, "text exponent power format")
def _():
    # x sits on the cap baseline 19.5; the pair is centred as a block
    return T([line(3.5, 8, 12.5, 19), line(12.5, 8, 3.5, 19),
              P("M15.5 6a2.25 2.25 0 0 1 4.5 0c0 1.35-1.1 2.25-4.5 4.5h4.5")], 0.25, 0.5)

@icon("subscript", C, "text index format chemistry")
def _():
    return T([line(3.5, 5, 12.5, 16), line(12.5, 5, 3.5, 16),
              P("M15.5 16.25a2.25 2.25 0 0 1 4.5 0c0 1.35-1.1 2.25-4.5 4.5h4.5")], 0.25, -0.75)

@icon("text-cursor", C, "ibeam caret type input")
def _():
    return [P("M8.5 3.5h1A2.5 2.5 0 0 1 12 6"), P("M15.5 3.5h-1A2.5 2.5 0 0 0 12 6"),
            P("M8.5 20.5h1A2.5 2.5 0 0 0 12 18"), P("M15.5 20.5h-1A2.5 2.5 0 0 1 12 18"),
            line(12, 6, 12, 18), line(9, 12, 15, 12)]   # crossbar arms 3 (were 2.25)

# ---------------------------------------------------------------- tools
def _diag(els, dx=0, dy=0):
    """Draw upright (tip down), then tilt 45 deg so the tip points bottom-left."""
    return T(T(els, rot=45), dx, dy)

@icon("highlighter", C, "marker highlight text emphasis")
def _():
    # round 5: one silhouette (barrel w7 -> 37 deg neck -> chisel w4 with a slanted edge), 19.5 long, running
    # corner to corner; the chisel edge lies almost parallel to the mark line (3 clear) so it reads as marking.
    # The barrel/neck line ends on the two sharp shoulder vertices; filled: it is a full-width notch.
    o = [(8.5, 13.5), (8.5, 1.5), (15.5, 1.5), (15.5, 13.5), (14, 15.5), (14, 19), (10, 21), (10, 15.5)]
    up = [rpoly(o, [0, 2, 2, 0, 1, 0.75, 0.75, 1]).f, line(8.5, 13.5, 15.5, 13.5).oo, line(7, 13.5, 17, 13.5).k.fo]
    return _diag(up, -0.25, -0.25) + [line(3, 21.5, 11, 21.5)]

@icon("eraser", C, "erase rubber delete clear")
def _():
    # round 5: block 8 x 16.5 (was 8 x 16, set high and small), sleeve line on the straight sides; the erased
    # line (9 long, same y 21.5 as highlighter) sits 3 under the lowest corner; whole group centred
    up = [rect(8, 2, 8, 16.5, 2.5).f, line(8, 12, 16, 12).oo, line(6, 12, 18, 12).k.fo]
    return _diag(up, -1.25, -1) + [line(6.5, 21.5, 15.5, 21.5)]

@icon("pen-tool", C, "vector bezier draw design path")
def _():
    # round 5: one nib silhouette on the portrait keyline (y 2.5..22, x 4.5..19.5): a straight grip section
    # (9 wide) flaring to the shoulders and the point. The old floating cap bar is gone; the grip line ends on the
    # two sharp vertices. Breather hole r2.25 (counter 2.5 at w2), slit from the hole's bottom exactly to the tip
    # fillet's lowest point (computed); filled: hole cut, slit runs out through the tip.
    nib = [(7.5, 2.5), (16.5, 2.5), (16.5, 8), (19.5, 13.5), (12, 22), (4.5, 13.5), (7.5, 8)]
    h = math.atan2(19.5 - 12, 22 - 13.5)                    # half-angle of the point
    ty = 22 - 1 / math.sin(h) + 1                            # lowest point of its r1 fillet
    return [rpoly(nib, [1.5, 1.5, 0, 2, 1, 2, 0]).f, line(7.5, 8, 16.5, 8).oo, line(5.5, 8, 18.5, 8).k.fo,
            circ(12, 14.25, 2.25).oo, circ(12, 14.25, 2).h.fo,
            line(12, 16.5, 12, ty).oo, line(12, 16.5, 12, 23.5).k.fo]

@icon("brush", C, "paint art draw paintbrush")
def _():
    # round 5: a real handle (capsule w4, was a bare line: spidery), ferrule w6.5, full bristle that bellies and
    # comes to a point; total 22.5 long on the 45 deg axis like pencil. Outline: handle ends on the ferrule's
    # top edge, ferrule line ends on the straight sides. Filled: handle | ferrule | bristle split by rounded gaps.
    handle = "M10 9.5V3a2 2 0 0 1 4 0V9.5"
    bris = "M8.75 14V15.5c0 3.25 1.25 5.75 3.25 8c2-2.25 3.25-4.75 3.25-8V14"
    up = [P(handle).oo, P(handle + "Z").f.fo,
          P("M15.25 14V10.5a1 1 0 0 0-1-1h-4.5a1 1 0 0 0-1 1V15.5c0 3.25 1.25 5.75 3.25 8c2-2.25 3.25-4.75 3.25-8Z").oo,
          line(8.75, 14, 15.25, 14).oo,
          P(bris + "Z").f.fo, rect(8.75, 9.5, 6.5, 4.5, 1).F.R.fo]
    return _diag(up, -0.1, 0.1)

def _rot_pts(cx, cy, pts, deg):
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(cx + x * c - y * s_, cy + x * s_ + y * c) for x, y in pts]

@icon("paint-bucket", C, "fill color paint pour")
def _():
    # tapered pail tipped 45 deg (mouth to the upper right), handle hooked to the rim, paint drop below the lip
    body = _rot_pts(10.5, 12, [(-5.5, -3.5), (5.5, -3.5), (3.5, 7), (-3.5, 7)], 45)
    rimL, rimR = body[0], body[1]
    hc = ((rimL[0] + rimR[0]) / 2, (rimL[1] + rimR[1]) / 2)
    a0 = math.degrees(math.atan2(rimR[1] - hc[1], rimR[0] - hc[0]))
    # handle r 4.25 so both ends land on the rim's straight part (r 4.5 ended 0.21 into the corner fillets,
    # 0.02 off the rim)
    return T([rpoly(body, [1, 1, 2, 2]).f, arc(hc[0], hc[1], 4.25, a0 - 180, a0),
              P("M19.75 15c-1.1 1.6-2 2.75-2 4a2 2 0 0 0 4 0c0-1.25-.9-2.4-2-4Z").f], -0.75, -1)

PALETTE = ("M12 2a10 10 0 0 0 0 20c1.1 0 1.75-.8 1.75-1.75 0-.5-.2-.9-.5-1.25-.3-.35-.5-.75-.5-1.25"
           " 0-1 .8-1.75 1.75-1.75H16.5a5.5 5.5 0 0 0 5.5-5.5C22 6 17.5 2 12 2Z")

@icon("palette", C, "colors paint art theme design")
def _():
    return [P(PALETTE).f] + solid_dot(7, 12.5) + solid_dot(8.75, 7.75) + solid_dot(13.5, 6.5) + solid_dot(17.25, 9.5)

@icon("pipette", C, "eyedropper color picker sample")
def _():
    bulb = "M9.5 7.5V3.5a2.5 2.5 0 0 1 5 0V7.5"
    tube = "M10 10.5V17.5l2 4 2-4V10.5"
    up = [P(bulb).oo, P(bulb + "Z").f.fo, P(tube).oo, P(tube + "Z").f.fo, rect(7, 7.5, 10, 3, 1.5).F]
    return _diag(T(up, sx=1.1, cy=11.25), -1, 1)   # same length and centring as pencil

@icon("ruler", C, "measure length scale size")
def _():
    hz = [rect(2.25, 8.25, 19.5, 7.5, 2).f]
    # ticks start exactly on the top edge (outline); filled they start 2 above it, full-width notches (they
    # stopped on the edge: hairline bridges). Short ticks are 2 long by design (near-over 2.0 hint).
    for x, l in ((6.5, 3), (10, 2), (13.5, 3), (17, 2)):
        hz += [line(x, 8.25, x, 8.25 + l).k.oo, line(x, 6.25, x, 8.25 + l).k.fo]
    return T(hz, rot=-45)

@icon("scissors", C, "cut clip trim")
def _():
    # round 5: loops r3.5 (were 3.25), blades reach x 21.5 and open wider (tips y 6.25 / 17.75), crossing at
    # ~72 deg; each blade starts exactly on its ring, on the ring-centre-to-tip line
    c1, c2, R = (6.25, 6.5), (6.25, 17.5), 3.5
    def blade(c, t):
        dx, dy = t[0] - c[0], t[1] - c[1]; L = math.hypot(dx, dy)
        return line(c[0] + R * dx / L, c[1] + R * dy / L, *t)
    return [circ(*c1, R).f, circ(*c2, R).f, circ(*c1, 1.75).h.fo, circ(*c2, 1.75).h.fo,
            blade(c1, (21.5, 17.75)), blade(c2, (21.5, 6.25))]

@icon("crop", C, "trim cut image resize")
def _():
    return [rpoly([(6, 2), (6, 18), (22, 18)], 2, closed=False), rpoly([(2, 6), (18, 6), (18, 22)], 2, closed=False)]

def _corner(x, y, sx, sy, L=5, r=2.5):
    return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)

@icon("scan", C, "scanner qr capture document")
def _():
    return [_corner(3, 3, 1, 1), _corner(21, 3, -1, 1), _corner(3, 21, 1, -1), _corner(21, 21, -1, -1),
            line(3, 12, 21, 12)]

def spark(cx, cy, R, k=0.22):
    c = R * k
    return P("M{0} {1}Q{2} {3} {4} {5}Q{2} {6} {0} {7}Q{8} {6} {9} {5}Q{8} {3} {0} {1}Z".format(
        cx, cy - R, cx + c, cy - c, cx + R, cy, cy + c, cy + R, cx - c, cx - R))

def solid(e):
    """Small closed mark drawn solid in the outline style too (a tiny loop would clog)."""
    e = e.f; e._svg = '<path d="%s" fill="currentColor"/>' % e.d
    return e

@icon("wand", C, "magic tool auto enhance")
def _():
    # wand ends 3.1 clear of the big sparkle (was 2.8)
    return T([line(3, 21, 12.75, 11.25), spark(16.75, 7.25, 5).f, solid(spark(7.25, 5, 2.5)), solid(spark(19.5, 17, 2.5))], -0.5, 0.5)

@icon("layers", C, "stack arrange levels depth")
def _():
    # Sleek 2:1 dimetric stack: crisp diamond corners (r=0.75 on acute sides) + 2 exact parallel chevrons (dy=4.25)
    return [rpoly([(12, 3.0), (21.5, 7.75), (12, 12.5), (2.5, 7.75)], [1.25, 0.75, 1.25, 0.75]).f,
            rpoly([(2.5, 12.0), (12, 16.75), (21.5, 12.0)], 1.25, closed=False),
            rpoly([(2.5, 16.25), (12, 21.0), (21.5, 16.25)], 1.25, closed=False)]

@icon("frame", C, "artboard design layout grid")
def _():
    return [rect(6.5, 6.5, 11, 11, 0).f.fo,
            line(2.5, 6.5, 21.5, 6.5), line(2.5, 17.5, 21.5, 17.5),
            line(6.5, 2.5, 6.5, 21.5), line(17.5, 2.5, 17.5, 21.5)]

@icon("shapes", C, "geometry objects circle square triangle")
def _():
    return T([rpoly([(12, 2.5), (17, 10.5), (7, 10.5)], 1.5).f, circ(6.75, 17.25, 3.75).f,
              rect(13.5, 13.5, 7.5, 7.5, 2).f], 0, -0.5)
