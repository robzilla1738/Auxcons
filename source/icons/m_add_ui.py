"""Additional UI, controls, status, and layout icons matching the pack keylines."""
from kit import *
from icons._shared import *
import math
import pathops as po

CI = lambda: circ(12, 12, 10)
SQ = lambda: rect(3, 3, 18, 18, 3)

def _bigdot(x, y, r=1.0):
    e = circ(x, y, r).f
    e._svg = '<circle cx="%g" cy="%g" r="%g" fill="currentColor"/>' % (x, y, r)
    return e

def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def _shape_op(a, b, op=po.PathOp.DIFFERENCE):
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def _dashed_circle(cx, cy, r, n=8, gap=3.0, a0=-90):
    gdeg = math.degrees(gap / r); step = 360 / n; half = (step - gdeg) / 2
    return [arc(cx, cy, r, a0 + k * step - half, a0 + k * step + half) for k in range(n)]

def _octagon(R=9.5 / math.cos(math.radians(22.5))):
    pts = [_pt(12, 12, R, 22.5 + 45 * i) for i in range(8)]
    return rpoly(pts, 2)

def _spark(cx, cy, R, k=0.22):
    c = R * k
    return P("M{0} {1}Q{2} {3} {4} {5}Q{2} {6} {0} {7}Q{8} {6} {9} {5}Q{8} {3} {0} {1}Z".format(
        cx, cy - R, cx + c, cy - c, cx + R, cy, cy + c, cy + R, cx - c, cx - R))

def _small_pencil(dx=0, dy=0, s=0.68):
    """Pack pencil scaled down for corner/document modifiers."""
    raw = [P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z").f,
           line(16.5, 9, 16.5, 15).oo, line(16.5, 7.5, 16.5, 16.5).k.fo]
    return T(T(raw, rot=-45), dx, dy, s)

# ---------------------------------------------------------------- arrows & resize
@icon("maximize-2", "Arrows", "expand diagonal fullscreen enlarge resize")
def _():
    return [line(14, 10, 21, 3), pl(15.5, 3, 21, 3, 21, 8.5),
            line(10, 14, 3, 21), pl(8.5, 21, 3, 21, 3, 15.5)]

@icon("minimize-2", "Arrows", "collapse diagonal shrink exit fullscreen resize")
def _():
    return [line(21, 3, 14, 10), pl(19.5, 10, 14, 10, 14, 4.5),
            line(3, 21, 10, 14), pl(4.5, 14, 10, 14, 10, 19.5)]

# ---------------------------------------------------------------- core controls
@icon("grip-vertical", "Interface", "drag handle reorder dots move")
def _():
    return [_bigdot(x, y, 1.0) for x in (9, 15) for y in (5.5, 12, 18.5)]

@icon("pencil-line", "Interface", "edit write rename underline pen-line")
def _():
    # Pencil lifted slightly so full horizontal underline runs directly beneath the pencil tip
    pen = T(T([P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z").f,
               line(16.5, 9, 16.5, 15).oo, line(16.5, 7.5, 16.5, 16.5).k.fo], rot=-45), 0.25, -2.0, 0.86)
    return pen + [line(3.5, 21, 20.5, 21)]

@icon("square-pen", "Interface", "edit compose write note square")
def _():
    box_o = P("M12 4.5H5.5A2.5 2.5 0 0 0 3 7V18.5A2.5 2.5 0 0 0 5.5 21H17A2.5 2.5 0 0 0 19.5 18.5V12")
    box_f = rpoly([(3, 4.5), (11, 4.5), (19.5, 13), (19.5, 21), (3, 21)], [2.5, 1, 1, 2.5, 2.5])
    pen_raw = [P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z"),
               line(16.5, 9, 16.5, 15).oo, line(16.5, 7.5, 16.5, 16.5).k.fo]
    pen_o = T(T(pen_raw, rot=-45), 3.0, -2.75, 0.72)
    pen_f_body = T(T(P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z"), rot=-45), 3.0, -2.75, 0.72).F
    pen_f_cut = T(T(line(16.5, 7.5, 16.5, 16.5), rot=-45), 3.0, -2.75, 0.72).k.fo
    return [box_o.oo, box_f.f.fo, pen_o[0].oo, pen_o[1], pen_f_body.fo, pen_f_cut]

@icon("link-2", "Interface", "chain url hyperlink horizontal connect")
def _():
    return [P("M9.5 8H6.5A4 4 0 0 0 6.5 16H9.5"),
            P("M14.5 8H17.5A4 4 0 0 1 17.5 16H14.5"),
            line(8, 12, 16, 12)]

@icon("pin-off", "Interface", "unpin detach pushpin thumbtack off")
def _():
    # Exact symmetric `pin` silhouette in BOTH outline and filled (no lopped-off right flange!)
    pts = [(7, 2.75), (17, 2.75), (17, 5.25), (15, 6.75), (15, 10.75), (18.5, 13.5), (18.5, 15.5),
           (5.5, 15.5), (5.5, 13.5), (9, 10.75), (9, 6.75), (7, 5.25)]
    rs = [1.25, 1.25, 1, 1, 1, 1.25, 1, 1, 1.25, 1, 1, 1]
    return [rpoly(pts, rs).f, line(12, 15.5, 12, 21.5),
            line(3, 3, 21, 21).G.fo, line(3, 3, 21, 21).O]

@icon("loader-circle", "Interface", "spinner loading progress wait circle")
def _():
    return [arc(12, 12, 9, -90, 180)]

@icon("check-check", "Interface", "double check read receipt verified all done")
def _():
    # Two unmistakable complete checkmarks with generous clearance at w=2 (second check clearly shows left hook!)
    return [pl(2.0, 13.0, 5.5, 16.5, 13.0, 7.25),
            pl(11.0, 14.25, 13.25, 16.5, 22.0, 7.25)]

@icon("asterisk", "Interface", "star wildcard required footnote")
def _():
    cx, cy, r = 12, 12, 9
    dx, dy = r * math.cos(math.radians(30)), r * math.sin(math.radians(30))
    return [line(cx, cy - r, cx, cy + r),
            line(cx - dx, cy - dy, cx + dx, cy + dy),
            line(cx - dx, cy + dy, cx + dx, cy - dy)]

@icon("sparkle", "Interface", "star magic ai highlight shine single")
def _():
    return [_spark(12, 12, 9.5).f]

# ---------------------------------------------------------------- status & alerts
@icon("circle-dot-dashed", "Interface", "status pending progress circle dot dashed")
def _():
    return _dashed_circle(12, 12, 10) + [_bigdot(12, 12, 2.5).oo, circ(12, 12, 2.5).f.fo]

@icon("circle-off", "Interface", "disabled none empty circle slash off")
def _():
    return [CI().f, line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

@icon("octagon-x", "Interface", "error stop block close cancel octagon")
def _():
    return [_octagon().f, line(9, 9, 15, 15).k, line(15, 9, 9, 15).k]

@icon("clock-3", "Weather, Places & Time", "time hour three oclock schedule")
def _():
    return [CI().f, pl(12, 6.5, 12, 12, 16.5, 12).k]

@icon("clock-alert", "Weather, Places & Time", "overdue deadline late time warning")
def _():
    co = arc(12, 12, 10, 95, 345).oo
    cf = _shape_op(CI(), circ(19, 17.25, 6.75)).f.fo
    hands = pl(12, 6.5, 12, 12, 14.5, 13.5).k
    return [co, cf, hands, line(19, 13.75, 19, 17.75), dot(19, 21.25)]

# ---------------------------------------------------------------- layout & screens
@icon("square-play", "Media", "video play button media square")
def _():
    tri = rpoly([(9.5, 7.5), (16.5, 12), (9.5, 16.5)], [1, 1.25, 1])
    return [SQ().f, tri.oo, T(tri).h.fo, T(tri).k.fo]

@icon("square-mouse-pointer", "Design & UI", "select click area cursor square")
def _():
    box_o = P("M12 21H6A3 3 0 0 1 3 18V6A3 3 0 0 1 6 3H18A3 3 0 0 1 21 6V11.5")
    box_f = _shape_op(SQ(), rect(10.25, 10.25, 13.5, 13.5, 3.25))
    cur = rpoly([(12.5, 12.5), (21.5, 16.0), (17.5, 17.5), (16.0, 21.5)], [0.85, 0.85, 0.75, 0.85]).f
    return [box_o.oo, box_f.f.fo, cur]

@icon("scan-search", "Devices & Data", "inspect zoom scan find magnifier")
def _():
    def cor(x, y, sx, sy, L=4.5, r=2.25):
        return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)
    r = 3.25
    e = 11.25 + r / math.sqrt(2)
    return [cor(3, 3, 1, 1), cor(21, 3, -1, 1), cor(3, 21, 1, -1), cor(21, 21, -1, -1),
            circ(11.25, 11.25, r).f, line(e, e, 16.5, 16.5)]

@icon("picture-in-picture-2", "Design & UI", "pip floating window overlay video screen")
def _():
    fr = P("M21 10V6A2.5 2.5 0 0 0 18.5 3.5H4.5A2.5 2.5 0 0 0 2 6V16A2.5 2.5 0 0 0 4.5 18.5H9.25")
    pip = rect(12.5, 13.5, 9.5, 7, 1.75)
    return [fr.oo, rect(2, 3.5, 19, 15, 2.5).f.fo,
            line(5.75, 7.25, 9.25, 10.75).k, pl(6.25, 10.75, 9.25, 10.75, 9.25, 7.75).k,
            pip.F]

@icon("columns-3", "Design & UI", "three columns layout grid split")
def _():
    return [SQ().f,
            line(9, 3, 9, 21).oo, line(9, 4.75, 9, 19.25).k.fo,
            line(15, 3, 15, 21).oo, line(15, 4.75, 15, 19.25).k.fo]

@icon("panels-top-left", "Design & UI", "layout dashboard app header sidebar")
def _():
    return [SQ().f,
            line(3, 9, 21, 9).oo, line(4.75, 9, 19.25, 9).k.fo,
            line(9, 9, 9, 21).oo, line(9, 9, 9, 19.25).k.fo]

@icon("monitor-down", "Devices & Data", "download desktop screen install save")
def _():
    return [screen(2, 3.5, 20, 13.5).f, line(12, 17, 12, 21), line(7.5, 21, 16.5, 21),
            line(12, 7.25, 12, 13.5).k, head(90, 12, 13.5, 3.25 * math.sqrt(2)).k]
