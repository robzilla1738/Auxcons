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
    """Diagonal arrow pointing up-right (axis-aligned head legs), centred on (12,12)."""
    return [line(5.75, 18.25, 18.25, 5.75), pl(9, 5.75, 18.25, 5.75, 18.25, 15)]

def R(els, deg): return T(els, rot=deg)

# ---------------------------------------------------------------- arrowheads (one system, bold & clear)
HB, HS = 6.5, 4.5
HBD, HSD = 9.25, 6.75

def ah(x, y, ux, uy, small=False, size=None):
    """Arrowhead with tip (x, y) pointing along (ux, uy), each component -1/0/1."""
    if ux and uy:
        L = size if size is not None else (HSD if small else HBD)
        return pl(x - ux * L, y, x, y, x, y - uy * L)
    o = size if size is not None else (HS if small else HB)
    px, py = -uy, ux
    return pl(x - ux * o + px * o, y - uy * o + py * o, x, y, x - ux * o - px * o, y - uy * o - py * o)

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
def _(): return [pl(6.5, 9.5, 12, 4, 17.5, 9.5), pl(6.5, 14.5, 12, 20, 17.5, 14.5)]

@icon("chevron-first", C, "start beginning first page")
def _(): return [line(6.5, 5.5, 6.5, 18.5), pl(17.5, 5.5, 11, 12, 17.5, 18.5)]

@icon("chevron-last", C, "end last page")
def _(): return [line(17.5, 5.5, 17.5, 18.5), pl(6.5, 5.5, 13, 12, 6.5, 18.5)]

# ---------------------------------------------------------------- carets (solid triangles, centred on 12,12)
def CARET():
    """Caret pointing down, ink box centred on (12, 12)."""
    return [rpoly([(4.25, 8.25), (19.75, 8.25), (12, 16.25)], [1.25, 1.25, 1.5]).f]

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
    return [line(3, 12, 21, 12), ah(3, 12, -1, 0), ah(21, 12, 1, 0)]

@icon("arrow-left-right", C, "horizontal resize width both")
def _(): return DBL()

@icon("arrow-up-down", C, "vertical resize height both")
def _(): return R(DBL(), 90)

@icon("arrows-swap", C, "exchange switch transfer trade")
def _():
    return [line(4, 7.25, 20, 7.25), ah(20, 7.25, 1, 0, size=4.75),
            line(20, 16.75, 4, 16.75), ah(4, 16.75, -1, 0, size=4.75)]

# ---------------------------------------------------------------- arrow in circle (.k.R eliminates 45-deg armpit slivers)
def ACIRC(deg):
    shaft, hd = R([line(6.75, 12, 17.25, 12), ah(17.25, 12, 1, 0, True)], deg)
    return [circ(12, 12, 10).f, shaft.k, hd.k.R]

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
    out = [line(12, 2.25, 12, 21.75), line(2.25, 12, 21.75, 12)]
    for d in (0, 90, 180, 270):
        out.append(R(ah(12, 2.25, 0, -1, size=3.75), d))
    return out

def _shuf():
    A = rpoly([(3, 17.75), (6.5, 17.75), (14.5, 6.25), (20.5, 6.25)], 2.5, closed=False)
    ux, uy = 8 / math.hypot(8, 11.5), 11.5 / math.hypot(8, 11.5)
    g = 3.25
    B1 = rpoly([(3, 6.25), (6.5, 6.25), (10.5 - ux * g, 12 - uy * g)], 2.5, closed=False)
    B2 = rpoly([(10.5 + ux * g, 12 + uy * g), (14.5, 17.75), (20.5, 17.75)], 2.5, closed=False)
    return [A, B1, B2, ah(20.5, 6.25, 1, 0, size=4.25), ah(20.5, 17.75, 1, 0, size=4.25)]

@icon("shuffle", C, "random mix")
def _(): return _shuf()

def _rep():
    return [P("M3.5 11.5V10.25a3.5 3.5 0 0 1 3.5-3.5h13"), ah(20, 6.75, 1, 0, True),
            P("M20.5 12.5V13.75a3.5 3.5 0 0 1-3.5 3.5H4"), ah(4, 17.25, -1, 0, True)]

@icon("repeat", C, "loop cycle again")
def _(): return _rep()

@icon("repeat-once", C, "loop one single")
def _(): return _rep() + [pl(10.75, 10.75, 12.25, 10, 12.25, 14)]

# ---------------------------------------------------------------- big arrows
def BIG():
    pts = [(12, 2.75), (20.75, 11.5), (15.5, 11.5), (15.5, 21), (8.5, 21), (8.5, 11.5), (3.25, 11.5)]
    return [rpoly(pts, [1.65, 1.35, 0.85, 1.75, 1.75, 0.85, 1.35]).f]

@icon("arrow-big-up", C, "upload increase bold")
def _(): return BIG()

@icon("arrow-big-down", C, "download decrease bold")
def _(): return R(BIG(), 180)

# ---------------------------------------------------------------- to-line
def TOLINE():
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
    return [rpoly([(20, 4), (12.75, 21.5), (10.5, 13.5), (2.5, 11.25)], [1.4, 1.65, 1.1, 1.65]).f]

@icon("navigation-north", C, "location direction heading up")
def _():
    return [rpoly([(12, 2.75), (19.5, 20.75), (12, 16.75), (4.5, 20.75)], [1.4, 1.65, 1.1, 1.65]).f]

@icon("compass", C, "explore direction north")
def _():
    # Crisp rounded diamond needle + center pivot dot in filled (Sheet 2 row 1 col 7: zero clogs/slivers!)
    pts_o = [(17.25, 6.75), (14.5, 14.5), (6.75, 17.25), (9.5, 9.5)]
    pts_f = [(17.5, 6.5), (14.6, 14.6), (6.5, 17.5), (9.4, 9.4)]
    return [circ(12, 12, 10).f,
            rpoly(pts_o, [1.0, 0.85, 1.0, 0.85]).oo,
            rpoly(pts_f, [1.15, 1.0, 1.15, 1.0]).h.fo, circ(12, 12, 1.35).f.fo]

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
    x = 12 + sx
    return P("M12 21V16C12 12.5 %g 12 %g 8.5V3.25" % (x, x))

@icon("merge", C, "combine join converge")
def _():
    br = lambda x: P("M%g 21V17C%g 13.5 12 13 12 9.5V3" % (x, x))
    return [br(6.5), br(17.5), ah(12, 3, 0, -1, size=4.75)]

@icon("split", C, "diverge fork branch")
def _():
    return [_branch(-5.75), _branch(5.75), ah(6.25, 3.25, 0, -1, size=4.25), ah(17.75, 3.25, 0, -1, size=4.25)]

# ---------------------------------------------------------------- sort
def _sort_arrow(up):
    a = [line(6.75, 3.75, 6.75, 20.25), ah(6.75, 3.75, 0, -1, True)]
    return a if up else flipy(a)

@icon("sort-asc", C, "ascending order increase")
def _():
    return _sort_arrow(True) + [line(14.25, 6, 16.75, 6), line(14.25, 12, 19, 12), line(14.25, 18, 21.25, 18)]

@icon("sort-desc", C, "descending order decrease")
def _():
    return _sort_arrow(False) + [line(14.25, 6, 21.25, 6), line(14.25, 12, 19, 12), line(14.25, 18, 16.75, 18)]
