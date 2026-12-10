from kit import *
from icons._shared import *
import math
import pathops as po
C = "Interface"

# ---------------------------------------------------------------- helpers (local)
def bigdot(x, y, r=1.0):
    """Solid round dot whose size scales with the stroke (outline draws it filled)."""
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % tuple(map(lambda v: ("%g" % v), (x, y, r)))
    return e

SQ = lambda: rect(3, 3, 18, 18, 3)
CI = lambda: circ(12, 12, 10)

def star_pts(cx, cy, R, ratio=0.5, n=5):
    pts = []
    for i in range(n * 2):
        a = math.radians(-90 + i * 180 / n)
        r = R if i % 2 == 0 else R * ratio
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

HSL = 3.5 * math.sqrt(2)   # small arrowhead leg on straight shafts (c_arrows HS = 3.5 x 3.5 legs at 45 deg)
ARCH = 4.25                # arrowhead leg on circular arcs (= a_core refresh-cw)

def _clip(el, x0, y0, x1, y1):
    a = to_path(el.d); b = to_path(rect(x0, y0, x1 - x0, y1 - y0).d)
    r = po.op(a, b, po.PathOp.INTERSECTION, fix_winding=True); r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

# ---------------------------------------------------------------- circles / squares / shapes
@icon("plus-circle", C, "add new create")
def _(): return [CI().f, line(12, 7.5, 12, 16.5).k, line(7.5, 12, 16.5, 12).k]

@icon("minus-circle", C, "remove subtract")
def _(): return [CI().f, line(7.5, 12, 16.5, 12).k]

@icon("alert-circle", C, "warning error exclamation")
def _(): return [CI().f, line(12, 7.5, 12, 13).k, dot(12, 16.25).k]

def octagon(R=9.5 / math.cos(math.radians(22.5))):
    pts = [(12 + R * math.cos(math.radians(22.5 + 45 * i)), 12 + R * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    return rpoly(pts, 2)

@icon("alert-octagon", C, "stop error warning")
def _(): return [octagon().f, line(12, 7.5, 12, 13).k, dot(12, 16.25).k]

@icon("check-square", C, "done checkbox tick")
def _(): return [SQ().f, pl(8, 12.25, 10.75, 15, 16, 9.5).k]

@icon("x-square", C, "close cancel checkbox")
def _(): return [SQ().f, line(9, 9, 15, 15).k, line(15, 9, 9, 15).k]

@icon("plus-square", C, "add new create")
def _(): return [SQ().f, line(12, 7.5, 12, 16.5).k, line(7.5, 12, 16.5, 12).k]

@icon("minus-square", C, "remove subtract collapse")
def _(): return [SQ().f, line(7.5, 12, 16.5, 12).k]

@icon("square", C, "shape box stop")
def _(): return [SQ().f]

@icon("circle", C, "shape round dot")
def _(): return [CI().f]

@icon("triangle", C, "shape delta")
def _(): return [rpoly([(12, 2), (22, 20), (2, 20)], 2.2).f]

@icon("hexagon", C, "shape polygon")
def _(): return [rpoly([(12, 2.25), (20.5, 7.1), (20.5, 16.9), (12, 21.75), (3.5, 16.9), (3.5, 7.1)], 2).f]

@icon("more-horizontal", C, "ellipsis menu options dots")
def _(): return [bigdot(5, 12), bigdot(12, 12), bigdot(19, 12)]

@icon("more-vertical", C, "ellipsis menu options dots kebab")
def _(): return [bigdot(12, 5), bigdot(12, 12), bigdot(12, 19)]

# ---------------------------------------------------------------- layout
def _split_lines(xs=(), ys=()):
    """Divider lines for a square frame: full in outline, inset knock-outs in filled."""
    out = []
    for x in xs:
        out += [line(x, 3, x, 21).oo, line(x, 4.75, x, 19.25).k.fo]
    for y in ys:
        out += [line(3, y, 21, y).oo, line(4.75, y, 19.25, y).k.fo]
    return out

@icon("grid", C, "table cells layout")
def _(): return [SQ().f] + _split_lines((9, 15), (9, 15))

@icon("layout-grid", C, "tiles apps dashboard")
def _():
    return [rect(3, 3, 7.25, 7.25, 2).f, rect(13.75, 3, 7.25, 7.25, 2).f,
            rect(3, 13.75, 7.25, 7.25, 2).f, rect(13.75, 13.75, 7.25, 7.25, 2).f]

@icon("list", C, "bullets items rows")
def _():
    out = []
    for y in (6, 12, 18):
        out += [dot(4, y), line(8.5, y, 20.5, y)]
    return out

@icon("list-checks", C, "todo tasks checklist")
def _():
    return [pl(3, 6.75, 5.5, 9.25, 10, 4.75), line(13.5, 7, 21, 7),
            pl(3, 16.75, 5.5, 19.25, 10, 14.75), line(13.5, 17, 21, 17)]

@icon("list-ordered", C, "numbered steps")
def _():
    return [P("M3 5.5 5.25 4v6"), line(10.5, 7, 21, 7),
            P("M3 16.25a2.25 2.25 0 0 1 4.5 0c0 1.25-1.25 2.15-4.5 3.75h4.5"), line(10.5, 17, 21, 17)]

@icon("layout-sidebar", C, "panel navigation split")
def _(): return [SQ().f] + _split_lines((9,))

@icon("layout-dashboard", C, "panels widgets overview")
def _():
    return [rect(3, 3, 7.25, 9.75, 2).f, rect(13.75, 3, 7.25, 4.75, 2).f,
            rect(13.75, 11.25, 7.25, 9.75, 2).f, rect(3, 16.25, 7.25, 4.75, 2).f]

@icon("layout-columns", C, "split two columns")
def _(): return [SQ().f] + _split_lines((12,))

@icon("layout-rows", C, "split two rows")
def _(): return [SQ().f] + _split_lines((), (12,))

@icon("filter", C, "funnel sort refine")
def _():
    return [rpoly([(3, 4), (21, 4), (14, 12.5), (14, 20.5), (10, 20.5), (10, 12.5)], [1.5, 1.5, 1, 1, 1, 1]).f]

def _sliders():
    out = []
    for y, kx in ((6, 15), (12, 8.5), (18, 16)):
        r = 2.5
        if kx - r > 3: out.append(line(3, y, kx - r, y))
        if kx + r < 21: out.append(line(kx + r, y, 21, y))
        out.append(circ(kx, y, r).f)
    return out

@icon("sliders-horizontal", C, "settings adjust controls equalizer")
def _(): return _sliders()

@icon("sliders-vertical", C, "settings adjust controls equalizer")
def _(): return T(_sliders(), rot=-90)

@icon("toggle-left", C, "switch off")
def _(): return [rect(2, 5.5, 20, 13, 6.5).f, circ(8.5, 12, 3).oo, circ(8.5, 12, 3).h.fo]

@icon("toggle-right", C, "switch on")
def _(): return [rect(2, 5.5, 20, 13, 6.5).f, circ(15.5, 12, 3).oo, circ(15.5, 12, 3).h.fo]

# ---------------------------------------------------------------- view
EYE = "M2.5 12C4.75 7.4 8.1 5 12 5S19.25 7.4 21.5 12C19.25 16.6 15.9 19 12 19S4.75 16.6 2.5 12Z"

@icon("eye", C, "view show visible")
def _(): return [P(EYE).f, circ(12, 12, 3.25).k]

@icon("eye-off", C, "hide hidden invisible")
def _():
    iris = circ(12, 12, 3.25).oo
    iris.omin = 1.0
    return [P(EYE).f, iris, circ(12, 12, 3.25).h.fo, circ(12, 12, 3.25).k.fo,
            line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

LENS_EDGE = 10.5 + 7.5 / math.sqrt(2)   # handle starts exactly on the lens ring (= a_core search)

@icon("zoom-in", C, "magnify enlarge plus")
def _():
    return [circ(10.5, 10.5, 7.5).f, line(LENS_EDGE, LENS_EDGE, 21, 21), line(10.5, 7.5, 10.5, 13.5).k, line(7.5, 10.5, 13.5, 10.5).k]

@icon("zoom-out", C, "magnify shrink minus")
def _(): return [circ(10.5, 10.5, 7.5).f, line(LENS_EDGE, LENS_EDGE, 21, 21), line(7.5, 10.5, 13.5, 10.5).k]

def _corner(x, y, sx, sy, L=5.5, r=2.5):
    return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)

@icon("maximize", C, "fullscreen expand")
def _(): return [_corner(3, 3, 1, 1), _corner(21, 3, -1, 1), _corner(3, 21, 1, -1), _corner(21, 21, -1, -1)]

@icon("minimize", C, "exit fullscreen shrink")
def _():
    return [rpoly([(8.5, 3), (8.5, 8.5), (3, 8.5)], 2.5, False), rpoly([(15.5, 3), (15.5, 8.5), (21, 8.5)], 2.5, False),
            rpoly([(8.5, 21), (8.5, 15.5), (3, 15.5)], 2.5, False), rpoly([(15.5, 21), (15.5, 15.5), (21, 15.5)], 2.5, False)]

@icon("external-link", C, "open new window outside")
def _():
    box_o = rpoly([(10.5, 5.5), (3, 5.5), (3, 21), (18.5, 21), (18.5, 13.5)], 2.5, closed=False)
    arr, hd = line(11, 13, 21, 3), pl(16, 3, 21, 3, 21, 8)
    box_f = rpoly([(3, 5.5), (11.5, 5.5), (18.5, 12.5), (18.5, 21), (3, 21)], [2.5, 1, 1, 2.5, 2.5])
    return [box_o.oo, box_f.f.fo,
            line(11, 13, 21, 3).G.fo, pl(16, 3, 21, 3, 21, 8).G.fo, arr, hd]

# ---------------------------------------------------------------- links / session
def _chain(bar=True, spread=0):
    a = 10.5 - spread; b = 13.5 + spread
    out = [P("M%g 8.5H%gA3.5 3.5 0 0 0 %g 15.5H%g" % (a, a - 4.5, a - 4.5, a)),
           P("M%g 8.5H%gA3.5 3.5 0 0 1 %g 15.5H%g" % (b, b + 4.5, b + 4.5, b))]
    if bar: out.append(line(8.5, 12, 15.5, 12))
    return out

@icon("link", C, "chain url hyperlink")
def _(): return T(_chain(), rot=-45)

@icon("unlink", C, "broken link detach")
def _(): return T(_chain(False, 1) + [line(12, 3.25, 12, 6.25), line(12, 17.75, 12, 20.75)], rot=-45)

@icon("log-in", C, "sign in enter")
def _():
    return [P("M14.5 3.5H18A3 3 0 0 1 21 6.5v11a3 3 0 0 1-3 3h-3.5"), line(3, 12, 15, 12), head(0, 15, 12, HSL)]

@icon("log-out", C, "sign out exit leave")
def _():
    return [P("M9.5 3.5H6A3 3 0 0 0 3 6.5v11a3 3 0 0 0 3 3h3.5"), line(9, 12, 21, 12), head(0, 21, 12, HSL)]

@icon("power", C, "on off shutdown")
def _(): return [arc(12, 13, 8.5, -58, 238), line(12, 2.75, 12, 11)]

# ---------------------------------------------------------------- edit / objects
@icon("trash", C, "delete remove bin")
def _():
    bp = [(5, 6.5), (6.25, 21.25), (17.75, 21.25), (19, 6.5)]
    return [rpoly(bp, 2.5, closed=False).oo, rpoly(bp, [0, 2.5, 2.5, 0]).f.fo, line(3, 6.5, 21, 6.5),
            P("M8.75 6.5V5a2 2 0 0 1 2-2h2.5a2 2 0 0 1 2 2v1.5"),
            line(10, 11, 10, 17).k, line(14, 11, 14, 17).k]

@icon("pencil", C, "edit write draw")
def _():
    return T(T([P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z").f, line(16.5, 9, 16.5, 15).oo,
                line(16.5, 7.5, 16.5, 16.5).k.fo], rot=-45), -0.5, 0.5)

@icon("copy", C, "duplicate clone")
def _():
    # Two identical 12.5x12.5 rounded squares: back square wraps cleanly lower-left with curved corners at both ends
    return stack_wrap_ll(8.5, 3, 21, 15.5, r=2.5, dx=5.5, dy=5.5) + [rect(8.5, 3, 12.5, 12.5, 2.5).F]

CLIP_O = "M8.5 4H7A2.5 2.5 0 0 0 4.5 6.5v13A2.5 2.5 0 0 0 7 22h10a2.5 2.5 0 0 0 2.5-2.5v-13A2.5 2.5 0 0 0 17 4h-1.5"
def _clipboard():
    return [P(CLIP_O).oo, rect(4.5, 4, 15, 18, 2.5).f.fo, rect(8.5, 2, 7, 4, 1.5).F]

@icon("clipboard", C, "paste board")
def _(): return _clipboard()

@icon("clipboard-check", C, "paste done task")
def _(): return _clipboard() + [pl(8.75, 14, 11, 16.25, 15.25, 12).k]

BOOK = [(5.5, 3), (18.5, 3), (18.5, 21.75), (12, 17.5), (5.5, 21.75)]
@icon("bookmark", C, "save favorite read later")
def _(): return [rpoly(BOOK, [2.5, 2.5, 1, 1, 1]).f]

@icon("bookmark-check", C, "saved favorite")
def _(): return [rpoly(BOOK, [2.5, 2.5, 1, 1, 1]).f, pl(9, 10, 11, 12, 15, 8).k]

@icon("flag", C, "report mark milestone")
def _():
    return [P("M4.75 4.25c2.5-1.5 5-1.5 7.5 0s5 1.5 7.5 0v9.5c-2.5 1.5-5 1.5-7.5 0s-5-1.5-7.5 0Z").f, line(4.75, 4.25, 4.75, 21.25)]

@icon("tag", C, "label price category")
def _():
    return [rpoly([(3, 3), (12, 3), (21.5, 12.5), (12.5, 21.5), (3, 12)], [2.5, 1.5, 2, 2, 1.5]).f,
            circ(7.75, 7.75, 1.75).h]

@icon("pin", C, "pushpin attach thumbtack")
def _():
    pts = [(7, 2.75), (17, 2.75), (17, 5.25), (15, 6.75), (15, 10.75), (18.5, 13.5), (18.5, 15.5),
           (5.5, 15.5), (5.5, 13.5), (9, 10.75), (9, 6.75), (7, 5.25)]
    rs = [1.25, 1.25, 1, 1, 1, 1.25, 1, 1, 1.25, 1, 1, 1]
    return [rpoly(pts, rs).f, line(12, 15.5, 12, 21.5)]

# ---------------------------------------------------------------- share / transfer
@icon("share", C, "export send out")
def _():
    bo = "M8.5 9H7A2.5 2.5 0 0 0 4.5 11.5v7.5A2.5 2.5 0 0 0 7 21.5h10a2.5 2.5 0 0 0 2.5-2.5v-7.5A2.5 2.5 0 0 0 17 9h-1.5"
    return [P(bo).oo, rect(4.5, 9, 15, 12.5, 2.5).f.fo, line(12, 2.5, 12, 14).G.fo,
            line(12, 2.5, 12, 14), head(-90, 12, 2.5, HSL)]

@icon("share-nodes", C, "network social connect")
def _():
    def seg(a, b, r=2.75):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        return line(a[0] + ux * r, a[1] + uy * r, b[0] - ux * r, b[1] - uy * r)
    A, B, Cc = (17.5, 5.75), (6.5, 12), (17.5, 18.25)
    return [seg(B, A), seg(B, Cc), circ(*A, 2.75).f, circ(*B, 2.75).f, circ(*Cc, 2.75).f]

@icon("upload", C, "import send up")
def _(): return [P("M3.5 15v2.5A3 3 0 0 0 6.5 20.5h11a3 3 0 0 0 3-3V15"), line(12, 3.5, 12, 15), pl(7, 8.5, 12, 3.5, 17, 8.5)]

@icon("refresh-ccw", C, "reload sync counterclockwise")
def _(): return flipx(arc_arrow(12, 12, 8.5, 25, 330, ARCH))

ROT = arc_arrow(11.25, 13.75, 8.5, 145, 340, ARCH)
@icon("rotate-cw", C, "rotate clockwise turn")
def _(): return ROT

@icon("rotate-ccw", C, "rotate counterclockwise turn")
def _(): return flipx(ROT)

UNDO = [P("M4 8.5H14.75a5.25 5.25 0 0 1 0 10.5H10"), head(180, 4, 8.5, HSL)]
@icon("undo", C, "back revert")
def _(): return UNDO

@icon("redo", C, "forward repeat")
def _(): return flipx(UNDO)

@icon("loader", C, "loading spinner wait progress")
def _():
    out = []
    for i in range(8):
        a = math.radians(-90 + 45 * i)
        out.append(line(12 + 4.75 * math.cos(a), 12 + 4.75 * math.sin(a), 12 + 9.25 * math.cos(a), 12 + 9.25 * math.sin(a)))
    return out

@icon("history", C, "recent time past clock")
def _():
    return flipx(arc_arrow(12, 12, 8.5, 25, 330, ARCH)) + [pl(12, 7.5, 12, 12, 15, 14)]

# ---------------------------------------------------------------- notifications / rating
BELL = "M4.5 17.5C5.9 16.3 6.5 14.6 6.5 12.5V10a5.5 5.5 0 0 1 11 0v2.5c0 2.1.6 3.8 2 5Z"
def _bell():
    return [P(BELL).f, P("M9.75 20.5a2.5 2.5 0 0 0 4.5 0"), line(12, 2.75, 12, 4.5)]

# Filled bell-off: the slash gap meets the right flare at a shallow angle (needle sliver, and a speck of the
# rim corner left outside the gap at 1.25). The filled body takes the right wall straight down instead, so the
# piece above the slash ends in a clean 45 deg corner like the left piece; everything it drops lies in the gap.
BELL_OFF_F = "M4.5 17.5C5.9 16.3 6.5 14.6 6.5 12.5V10a5.5 5.5 0 0 1 11 0V17.5Z"

@icon("bell-off", C, "mute notifications silent")
def _():
    b = _bell()
    return [P(BELL).oo, P(BELL_OFF_F).f.fo] + b[1:] + [line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

@icon("bell-ring", C, "notification ringing alarm")
def _(): return _bell() + [arc(12, 10, 9, 192, 228), arc(12, 10, 9, 312, 348)]

STAR = lambda: rpoly(star_pts(12, 12.8, 11, 0.48), [1.4, 0.6] * 5)

@icon("star-half", C, "rating half review")
def _():
    s = STAR(); h = _clip(s, 0, 0, 12.02, 24).f
    h._svg = '<path d="%s" fill="currentColor"/>' % h.d
    return [s, h]

def _isect(p, q, r, t):
    """Intersection of line p-q with line r-t."""
    d1 = (q[0] - p[0], q[1] - p[1]); d2 = (t[0] - r[0], t[1] - r[1])
    den = d1[0] * d2[1] - d1[1] * d2[0]
    k = ((r[0] - p[0]) * d2[1] - (r[1] - p[1]) * d2[0]) / den
    return (p[0] + k * d1[0], p[1] + k * d1[1])

def _fillet_corner(p0, p1, p2, r):
    v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
    l1 = math.hypot(*v1); l2 = math.hypot(*v2)
    u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
    ang = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])))
    t = r / math.tan(ang / 2)
    a = (p1[0] + u1[0] * t, p1[1] + u1[1] * t); b = (p1[0] + u2[0] * t, p1[1] + u2[1] * t)
    sw = 1 if (u1[0] * u2[1] - u1[1] * u2[0]) < 0 else 0
    return a, b, r, sw

def _thumb():
    # Slim cuff (4 x 10), graceful upright thumb with true semicircle tip (r 1.75) rising smoothly
    # from the back of the wrist via a G1-tangent cubic, soft r 1 crotch into a gently tapered fist.
    cuff = rpoly([(2.5, 10.5), (6.5, 10.5), (6.5, 20.5), (2.5, 20.5)], [1.5, 0, 0, 1.5])
    tr_a, tr_b, tr_r, tr_sw = _fillet_corner((14.5, 9.5), (21.6, 9.5), (19.6, 20.5), 2.35)
    br_a, br_b, br_r, br_sw = _fillet_corner((21.6, 9.5), (19.6, 20.5), (6.5, 20.5), 2.75)
    F = lambda p: "%g %g" % (round(p[0], 3), round(p[1], 3))
    body = P(
        "M6.5 20.5V10.5C8.4 9.5 10 7.5 10 4.5A1.75 1.75 0 0 1 13.5 4.5V8.5A1 1 0 0 0 14.5 9.5"
        "L%sA%g %g 0 0 %d %sL%sA%g %g 0 0 %d %sL6.5 20.5Z"
        % (F(tr_a), round(tr_r, 3), round(tr_r, 3), tr_sw, F(tr_b),
           F(br_a), round(br_r, 3), round(br_r, 3), br_sw, F(br_b))
    )
    return T([cuff.f, body.f, line(6.5, 8.5, 6.5, 22).k.R.fo], 0.15, 0.35)

@icon("thumbs-up", C, "like approve good")
def _(): return _thumb()

@icon("thumbs-down", C, "dislike reject bad")
def _(): return flipy(_thumb())

@icon("smile", C, "happy emoji face")
def _(): return [CI().f, dot(9, 9.5).k, dot(15, 9.5).k, P("M8 14a5 5 0 0 0 8 0").k]

@icon("frown", C, "sad emoji face")
def _(): return [CI().f, dot(9, 9.5).k, dot(15, 9.5).k, P("M8 16a5 5 0 0 1 8 0").k]

def spark(cx, cy, R, k=0.22):
    c = R * k
    return P("M{0} {1}Q{2} {3} {4} {5}Q{2} {6} {0} {7}Q{8} {6} {9} {5}Q{8} {3} {0} {1}Z".format(
        cx, cy - R, cx + c, cy - c, cx + R, cy, cy + c, cy + R, cx - c, cx - R))

@icon("sparkles", C, "magic ai shine new")
def _():
    small = spark(18.5, 5.5, 3).f
    small._svg = '<path d="%s" fill="currentColor"/>' % small.d
    return [spark(10, 13.5, 8).f, small]

@icon("zap", C, "lightning flash power energy")
def _(): return [rpoly([(14, 1.75), (3.25, 14), (11.5, 14), (10, 22.25), (20.75, 10), (12.5, 10)], [0.75, 1, 1, 0.75, 1, 1]).f]

# ---------------------------------------------------------------- achievements / objects
@icon("award", C, "medal badge prize ribbon")
def _():
    rib = "M8.81 14.163 7.5 21.5 12 19 16.5 21.5 15.19 14.163"   # outline: leg ends exactly on the r6.5 ring
    rib_f = "M8.75 14.5 7.5 21.5 12 19l4.5 2.5-1.25-7Z"         # filled: top seam on grid, hidden under the medal gap
    return [P(rib).oo, P(rib_f).f.fo, circ(12, 8.5, 6.5).F, circ(12, 8.5, 3).k]

@icon("trophy", C, "winner cup prize champion")
def _():
    return [P("M7 3h10v6a5 5 0 0 1-10 0Z").f,
            P("M7 4.5H5a2.25 2.25 0 0 0 0 4.5H7"), P("M17 4.5h2a2.25 2.25 0 0 1 0 4.5H17"),
            line(12, 14, 12, 18.5), P("M7.5 21.5a3 3 0 0 1 3-3h3a3 3 0 0 1 3 3Z").f]

@icon("crown", C, "king premium vip")
def _():
    return [rpoly([(3, 6.25), (8, 10.75), (12, 3.25), (16, 10.75), (21, 6.25), (19.5, 16.5), (4.5, 16.5)],
                  [1, 1, 1, 1, 1, 1.5, 1.5]).f, line(5, 20, 19, 20)]

@icon("gift", C, "present box reward")
def _():
    bo = "M4.5 12.5V19A2.5 2.5 0 0 0 7 21.5h10a2.5 2.5 0 0 0 2.5-2.5v-6.5"
    return [P(bo).oo, P(bo + "Z").f.fo, rect(3, 7.5, 18, 5, 1.5).oo, rect(3, 7.5, 18, 5, 1.5).F.fo,
            line(12, 7.5, 12, 21.5).oo, line(12, 6.5, 12, 23).k.fo,
            P("M12 7.5H8.75a2.25 2.25 0 1 1 0-4.5C11 3 12 7.5 12 7.5Z"),
            P("M12 7.5h3.25a2.25 2.25 0 1 0 0-4.5C13 3 12 7.5 12 7.5Z")]

@icon("rocket", C, "launch startup ship")
def _():
    fl = "M7 11.25C4.75 12.75 3.75 14.75 3.75 17.75L7 16.5"
    fr = "M17 11.25C19.25 12.75 20.25 14.75 20.25 17.75L17 16.5"
    body = "M12 2C15.75 4.5 17 8.5 17 12.5V16.5H7V12.5C7 8.5 8.25 4.5 12 2Z"
    flame_o = "M9.5 16.5C9.5 19.25 10.5 21 12 22C13.5 21 14.5 19.25 14.5 16.5"
    flame_f = "M9.75 18C9.75 20 10.75 21.25 12 22C13.25 21.25 14.25 20 14.25 18Z"
    up = [P(fl).oo, P(fl + "Z").f.fo, P(fr).oo, P(fr + "Z").f.fo, P(body).f, P(flame_o).oo, P(flame_f).F.fo]
    out = T(T(up, rot=45, sx=0.94), 0.75, -0.75)
    a = math.radians(45); vx, vy = 0, (10.5 - 12) * 0.94
    wx, wy = 12 + vx * math.cos(a) - vy * math.sin(a) + 0.75, 12 + vx * math.sin(a) + vy * math.cos(a) - 0.75
    wr = 1.6 * 0.94
    return out[:5] + [circ(wx, wy, wr).oo, circ(wx, wy, wr).h.fo] + out[5:]

@icon("target", C, "goal aim bullseye focus")
def _(): return [CI().f, circ(12, 12, 6).k, circ(12, 12, 2).k]

@icon("lightbulb", C, "idea tip hint")
def _():
    return [P("M9.25 18V16.75C9.25 15.75 8.504 15.196 7.404 14.096A6.5 6.5 0 1 1 16.596 14.096C15.496 15.196 14.75 15.75 14.75 16.75V18Z").f,
            line(9.5, 21, 14.5, 21), arc(12, 9.5, 3.5, 200, 255).k]

def _puzzle(x0=4, y0=6.5, x1=17.5, y1=20, R=2.25, off=1.75, fr=0.75, rr=2.25):
    """Jigsaw piece with filleted knobs on top & right and a matching concave socket on the left."""
    f = lambda v: "%.3f" % v
    dd = math.sqrt((R + fr) ** 2 - (off - fr) ** 2)
    t = R / (R + fr)
    cx = (x0 + x1) / 2; cy = (y0 + y1) / 2
    kx, ky = cx, y0 - off
    a1, a2 = (kx - dd, y0 - fr), (kx + dd, y0 - fr)
    ta, tb = (kx + (a1[0] - kx) * t, ky + (a1[1] - ky) * t), (kx + (a2[0] - kx) * t, ky + (a2[1] - ky) * t)
    rx, ry = x1 + off, cy
    b1, b2 = (x1 + fr, ry - dd), (x1 + fr, ry + dd)
    tc, td = (rx + (b1[0] - rx) * t, ry + (b1[1] - ry) * t), (rx + (b2[0] - rx) * t, ry + (b2[1] - ry) * t)
    Ri, offi, fri = 2.1, 1.5, 0.75
    ddi = math.sqrt((Ri + fri) ** 2 - (offi - fri) ** 2)
    ti = Ri / (Ri + fri)
    lx, ly = x0 + offi, cy
    c1, c2 = (x0 + fri, ly + ddi), (x0 + fri, ly - ddi)
    te, tf = (lx + (c1[0] - lx) * ti, ly + (c1[1] - ly) * ti), (lx + (c2[0] - lx) * ti, ly + (c2[1] - ly) * ti)
    d = ("M%s %sH%sA%s %s 0 0 0 %s %sA%s %s 0 1 1 %s %sA%s %s 0 0 0 %s %sH%sA%s %s 0 0 1 %s %s"
         "V%sA%s %s 0 0 0 %s %sA%s %s 0 1 1 %s %sA%s %s 0 0 0 %s %sV%sA%s %s 0 0 1 %s %sH%s"
         "A%s %s 0 0 1 %s %sV%sA%s %s 0 0 1 %s %sA%s %s 0 1 0 %s %sA%s %s 0 0 1 %s %s"
         "V%sA%s %s 0 0 1 %s %sZ") % tuple(map(f, (
        x0 + rr, y0, a1[0], fr, fr, ta[0], ta[1], R, R, tb[0], tb[1], fr, fr, a2[0], y0, x1 - rr, rr, rr, x1, y0 + rr,
        b1[1], fr, fr, tc[0], tc[1], R, R, td[0], td[1], fr, fr, x1, b2[1], y1 - rr, rr, rr, x1 - rr, y1, x0 + rr,
        rr, rr, x0, y1 - rr, c1[1], fri, fri, te[0], te[1], Ri, Ri, tf[0], tf[1], fri, fri, x0, c2[1],
        y0 + rr, rr, rr, x0 + rr, y0)))
    return T(P(d), 0.25, 0.25)

@icon("puzzle", C, "plugin extension piece")
def _():
    return [_puzzle().f]

@icon("command", C, "cmd key shortcut mac")
def _():
    return [P("M15 6v12a3 3 0 1 0 3-3H6a3 3 0 1 0 3 3V6a3 3 0 1 0-3 3h12a3 3 0 1 0-3-3Z")]

@icon("circle-dot", C, "radio selected record")
def _(): return [CI().f, bigdot(12, 12, 2.5).oo, circ(12, 12, 2.5).h.fo, circ(12, 12, 2.5).k.fo]
