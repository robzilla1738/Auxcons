from kit import *
from icons._shared import *
import math
C = "Arrows"

# ---------------------------------------------------------------- base shapes (match a_core)
def AR():
    """a_core arrow-right: shaft 4..20, head legs 6.5 x 6.5."""
    return [line(4, 12, 20, 12), pl(13.5, 5.5, 20, 12, 13.5, 18.5)]

def CH():
    """a_core chevron-right."""
    return [pl(9, 5.5, 15.5, 12, 9, 18.5)]

def DIAG():
    """Diagonal arrow pointing up-right (axis-aligned head legs), centred on (12,12).
    Shaft 17.7 long (straight arrows: 16): a pure 45-degree rotation of arrow-right reads ~10%
    smaller, so diagonals get that much extra length to match optically."""
    return [line(5.75, 18.25, 18.25, 5.75), pl(9, 5.75, 18.25, 5.75, 18.25, 15)]

def R(els, deg): return T(els, rot=deg)

# ---------------------------------------------------------------- arrowheads (one system, two sizes)
# Every arrowhead in this module has 90-degree-apart legs (45 degrees off the shaft).
#   big   (single-arrow icons, = a_core arrow-right): legs 6.5 x 6.5  (leg length 9.2)
#   small (compound icons: swap, shuffle, repeat, move, sort, trends...): legs 3.5 x 3.5 (leg length 4.95)
# Diagonal arrows use the same leg lengths, axis-aligned (9.25 / 5).
HB, HS = 6.5, 3.5
HBD, HSD = 9.25, 5

def ah(x, y, ux, uy, small=False):
    """Arrowhead with tip (x, y) pointing along (ux, uy), each component -1/0/1."""
    if ux and uy:
        L = HSD if small else HBD
        return pl(x - ux * L, y, x, y, x, y - uy * L)
    o = HS if small else HB
    px, py = -uy, ux
    return pl(x - ux * o + px * o, y - uy * o + py * o, x, y, x - ux * o - px * o, y - uy * o - py * o)

# rotation: 0 = right, 90 = down, 180 = left, -90 = up

@icon("arrow-left", C, "back previous west direction")
def _(): return R(AR(), 180)

@icon("arrow-up", C, "north top direction")
def _(): return R(AR(), -90)

@icon("arrow-down", C, "south bottom direction")
def _(): return R(AR(), 90)

@icon("arrow-up-right", C, "diagonal northeast external")
def _(): return DIAG()

@icon("arrow-up-left", C, "diagonal northwest")
def _(): return R(DIAG(), -90)

@icon("arrow-down-right", C, "diagonal southeast")
def _(): return R(DIAG(), 90)

@icon("arrow-down-left", C, "diagonal southwest")
def _(): return R(DIAG(), 180)

@icon("chevron-left", C, "back previous caret")
def _(): return R(CH(), 180)

@icon("chevron-up", C, "collapse caret top")
def _(): return R(CH(), -90)

@icon("chevron-down", C, "expand caret dropdown")
def _(): return R(CH(), 90)

def CHS():
    return [pl(6, 6.5, 11.5, 12, 6, 17.5), pl(12.5, 6.5, 18, 12, 12.5, 17.5)]

@icon("chevrons-right", C, "forward next double skip")
def _(): return CHS()

@icon("chevrons-left", C, "back previous double rewind")
def _(): return R(CHS(), 180)

@icon("chevrons-up", C, "collapse double top")
def _(): return R(CHS(), -90)

@icon("chevrons-down", C, "expand double bottom")
def _(): return R(CHS(), 90)

@icon("chevrons-up-down", C, "select sort expand unfold")
def _(): return [pl(6.5, 9.5, 12, 4, 17.5, 9.5), pl(6.5, 14.5, 12, 20, 17.5, 14.5)]   # legs 5.5 = chevrons-*

@icon("chevron-first", C, "start beginning first page")
def _(): return [line(6.5, 5.5, 6.5, 18.5), pl(17.5, 5.5, 11, 12, 17.5, 18.5)]

@icon("chevron-last", C, "end last page")
def _(): return [line(17.5, 5.5, 17.5, 18.5), pl(6.5, 5.5, 13, 12, 6.5, 18.5)]

# ---------------------------------------------------------------- carets (solid triangles)
def CARET():
    """Caret pointing down."""
    return [rpoly([(4, 8.75), (20, 8.75), (12, 16.75)], [1, 1, 1.25]).f]

@icon("caret-down", C, "dropdown triangle expand")
def _(): return CARET()

@icon("caret-up", C, "triangle collapse")
def _(): return R(CARET(), 180)

@icon("caret-left", C, "triangle back")
def _(): return R(CARET(), 90)

@icon("caret-right", C, "triangle play next")
def _(): return R(CARET(), -90)

# ---------------------------------------------------------------- double / swap
def DBL():
    """Double-headed horizontal arrow (big heads, same as arrow-right)."""
    return [line(3, 12, 21, 12), ah(3, 12, -1, 0), ah(21, 12, 1, 0)]

@icon("arrow-left-right", C, "horizontal resize width both")
def _(): return DBL()

@icon("arrow-up-down", C, "vertical resize height both")
def _(): return R(DBL(), 90)

@icon("arrows-swap", C, "exchange switch transfer trade")
def _():
    return [line(4, 7.5, 20, 7.5), ah(20, 7.5, 1, 0, True),
            line(20, 16.5, 4, 16.5), ah(4, 16.5, -1, 0, True)]

# ---------------------------------------------------------------- arrow in circle
def ACIRC(deg):
    return [circ(12, 12, 10).f] + [e.k for e in R([line(7, 12, 17, 12), ah(17, 12, 1, 0, True)], deg)]

@icon("arrow-circle-right", C, "next forward go")
def _(): return ACIRC(0)

@icon("arrow-circle-left", C, "back previous")
def _(): return ACIRC(180)

@icon("arrow-circle-up", C, "upload top north")
def _(): return ACIRC(-90)

@icon("arrow-circle-down", C, "download bottom south")
def _(): return ACIRC(90)

# ---------------------------------------------------------------- corners
def CORNER():
    """corner-down-right: comes down from the top, turns right (big head)."""
    return [P("M4.5 3v6.5a5 5 0 0 0 5 5H20"), ah(20, 14.5, 1, 0)]

@icon("corner-down-right", C, "turn indent reply")
def _(): return CORNER()

@icon("corner-down-left", C, "turn return enter")
def _(): return flipx(CORNER())

@icon("corner-up-right", C, "turn forward")
def _(): return flipy(CORNER())

@icon("corner-up-left", C, "turn back reply")
def _(): return flipx(flipy(CORNER()))

# ---------------------------------------------------------------- move / shuffle / repeat
@icon("move", C, "drag pan arrows four directions")
def _():
    out = [line(12, 2.5, 12, 21.5), line(2.5, 12, 21.5, 12)]
    for d in (0, 90, 180, 270):
        out.append(R(ah(12, 2.5, 0, -1, True), d))
    return out

def _shuf():
    # two crossing paths with rounded corners; B has a gap where it passes under A
    A = rpoly([(3, 17.5), (6.5, 17.5), (14.5, 6.5), (20.5, 6.5)], 2.5, closed=False)
    ux, uy = 8 / math.hypot(8, 11), 11 / math.hypot(8, 11)
    g = 3.25   # B's ends stop 3.09 (centerline) off A: 1 unit of white at width 2
    B1 = rpoly([(3, 6.5), (6.5, 6.5), (10.5 - ux * g, 12 - uy * g)], 2.5, closed=False)
    B2 = rpoly([(10.5 + ux * g, 12 + uy * g), (14.5, 17.5), (20.5, 17.5)], 2.5, closed=False)
    return [A, B1, B2, ah(20.5, 6.5, 1, 0, True), ah(20.5, 17.5, 1, 0, True)]

@icon("shuffle", C, "random mix")
def _(): return _shuf()

def _rep():
    return [P("M3.5 11.5V10a3.5 3.5 0 0 1 3.5-3.5h13"), ah(20, 6.5, 1, 0, True),
            P("M20.5 12.5V14a3.5 3.5 0 0 1-3.5 3.5H4"), ah(4, 17.5, -1, 0, True)]

@icon("repeat", C, "loop cycle again")
def _(): return _rep()

@icon("repeat-once", C, "loop one single")
def _(): return _rep() + [pl(10.5, 10.5, 12.25, 9.75, 12.25, 14.25)]

# ---------------------------------------------------------------- big arrows
def BIG():
    pts = [(12, 2.75), (20.75, 11.5), (15.5, 11.5), (15.5, 21), (8.5, 21), (8.5, 11.5), (3.25, 11.5)]
    return [rpoly(pts, [1.5, 1.25, 0.75, 1.5, 1.5, 0.75, 1.25]).f]

@icon("arrow-big-up", C, "upload increase bold")
def _(): return BIG()

@icon("arrow-big-down", C, "download decrease bold")
def _(): return R(BIG(), 180)

# ---------------------------------------------------------------- to-line
def TOLINE():
    """arrow-up-to-line: bar on top, arrow (= arrow-up) rising to it."""
    return [line(4, 3.5, 20, 3.5), line(12, 8, 12, 21), ah(12, 8, 0, -1)]

@icon("arrow-up-to-line", C, "top upload align")
def _(): return TOLINE()

@icon("arrow-down-to-line", C, "bottom download align")
def _(): return R(TOLINE(), 180)

@icon("arrow-left-to-line", C, "start begin align")
def _(): return R(TOLINE(), -90)

@icon("arrow-right-to-line", C, "end finish align")
def _(): return R(TOLINE(), 90)

# ---------------------------------------------------------------- trends
def TREND():
    return [pl(3, 17, 9, 11, 13, 15, 21, 7), ah(21, 7, 1, -1, True)]

@icon("trending-up", C, "growth increase chart stocks")
def _(): return TREND()

@icon("trending-down", C, "decline decrease chart stocks")
def _(): return flipy(TREND())

# ---------------------------------------------------------------- navigation
@icon("navigation", C, "location gps direction pointer")
def _():
    # kite symmetric about x + y = 24; placed so the rounded ink box is centred (tip-ward by ~0.15)
    return [rpoly([(20, 4), (12.75, 21.5), (10.5, 13.5), (2.5, 11.25)], [1.25, 1.5, 1, 1.5]).f]

@icon("navigation-north", C, "location direction heading up")
def _():
    return [rpoly([(12, 2.75), (19.5, 20.75), (12, 16.75), (4.5, 20.75)], [1.25, 1.5, 1, 1.5]).f]

@icon("compass", C, "explore direction north")
def _():
    pts = [(17, 7), (14.25, 14.25), (7, 17), (9.75, 9.75)]
    needle = lambda: rpoly(pts, [1.0, 0.85, 1.0, 0.85])
    south = rpoly(pts[1:], [0, 1.0, 0])
    return [circ(12, 12, 10).f, needle().oo, needle().k.fo, south.h.fo]

@icon("locate", C, "gps position my location target")
def _():
    return [circ(12, 12, 7.5).f, circ(12, 12, 3).oo, circ(12, 12, 3).k.fo,
            line(12, 2, 12, 4.5), line(12, 19.5, 12, 22), line(2, 12, 4.5, 12), line(19.5, 12, 22, 12)]

@icon("crosshair", C, "target aim focus scope")
def _():
    out = [circ(12, 12, 10).f]
    for d in (0, 90, 180, 270):
        out += [R(line(12, 2, 12, 7.5), d).oo, R(line(12, 5, 12, 8), d).k.fo]
    return out

# ---------------------------------------------------------------- branches
def _branch(sx):
    """One branch: shared stem at the bottom, S-curve out to x = 12 + sx, then straight up."""
    x = 12 + sx
    return P("M12 21V16C12 12.5 %g 12 %g 8.5V3.5" % (x, x))

@icon("merge", C, "combine join converge")
def _():
    br = lambda x: P("M%g 21V17C%g 13.5 12 13 12 9.5V3" % (x, x))
    return [br(6.5), br(17.5), ah(12, 3, 0, -1, True)]

@icon("split", C, "diverge fork branch")
def _():
    return [_branch(-5.5), _branch(5.5), ah(6.5, 3.5, 0, -1, True), ah(17.5, 3.5, 0, -1, True)]

# ---------------------------------------------------------------- sort
def _sort_arrow(up):
    a = [line(7, 4, 7, 20), ah(7, 4, 0, -1, True)]
    return a if up else flipy(a)

@icon("sort-asc", C, "ascending order increase")
def _():
    return _sort_arrow(True) + [line(14, 6, 16.5, 6), line(14, 12, 18.75, 12), line(14, 18, 21, 18)]

@icon("sort-desc", C, "descending order decrease")
def _():
    return _sort_arrow(False) + [line(14, 6, 21, 6), line(14, 12, 18.75, 12), line(14, 18, 16.5, 18)]
