"""Additional UI, controls, status, and layout icons matching the pack keylines."""
from kit import *
from icons._shared import *
import math
import pathops as po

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
    return rpoly(pts, 2.25)

def _spark(cx, cy, R, k=0.22):
    c = R * k
    return P("M{0} {1}Q{2} {3} {4} {5}Q{2} {6} {0} {7}Q{8} {6} {9} {5}Q{8} {3} {0} {1}Z".format(
        cx, cy - R, cx + c, cy - c, cx + R, cy, cy + c, cy + R, cx - c, cx - R))

# ---------------------------------------------------------------- arrows & resize
@icon("maximize-2", "Arrows", "expand diagonal fullscreen enlarge resize")
def _():
    return [line(14, 10, 21, 3), pl(14.5, 3, 21, 3, 21, 9.5),
            line(10, 14, 3, 21), pl(9.5, 21, 3, 21, 3, 14.5)]

@icon("minimize-2", "Arrows", "collapse diagonal shrink exit fullscreen resize")
def _():
    return [line(21, 3, 13.75, 10.25), pl(19.75, 10.25, 13.75, 10.25, 13.75, 4.25),
            line(3, 21, 10.25, 13.75), pl(4.25, 13.75, 10.25, 13.75, 10.25, 19.75)]

# ---------------------------------------------------------------- core controls
@icon("grip-vertical", "Interface", "drag handle reorder dots move")
def _():
    return [_bigdot(x, y, 1.0) for x in (9, 15) for y in (5.5, 12, 18.5)]

@icon("pencil-line", "Interface", "edit write rename underline pen-line")
def _():
    pen = T(T(pack_pencil(), rot=-45), 0.25, -2.0, 0.86)
    return pen + [line(3.5, 21, 20.5, 21)]

@icon("square-pen", "Interface", "edit compose write note square")
def _():
    # Open-corner rx=4 squircle + compact sculpted diagonal stylus (Sheet 1 row 1 col 1!)
    box_o = P("M12 4.25H7A4 4 0 0 0 3 8.25V17A4 4 0 0 0 7 21H15.75A4 4 0 0 0 19.75 17V12")
    box_f = rpoly([(3, 4.25), (12.75, 4.25), (19.75, 11.25), (19.75, 21), (3, 21)], [4, 1.25, 1.25, 4, 4])
    pen_o = T(T(pack_pencil(), rot=-45), 3.75, -3.75, 0.60)
    pen_f = T(T(pack_pencil(role="F"), rot=-45), 3.75, -3.75, 0.60)
    return T([box_o.oo, box_f.f.fo, pen_o[0].oo, pen_o[1], pen_f[0].R.fo, pen_f[2]], 0.5, -0.5)

@icon("link-2", "Interface", "chain url hyperlink horizontal connect")
def _():
    return [P("M9.5 8H6.5A4 4 0 0 0 6.5 16H9.5"),
            P("M14.5 8H17.5A4 4 0 0 1 17.5 16H14.5"),
            line(8, 12, 16, 12)]

@icon("pin-off", "Interface", "unpin detach pushpin thumbtack off")
def _():
    pts = [(7.25, 2.75), (16.75, 2.75), (16.75, 5.25), (15, 6.75), (15, 10.75), (18.25, 13.5), (18.25, 15.5),
           (5.75, 15.5), (5.75, 13.5), (9, 10.75), (9, 6.75), (7.25, 5.25)]
    rs = [1.25, 1.25, 1, 1, 1, 1.25, 1, 1, 1.25, 1, 1, 1]
    return [rpoly(pts, rs).f, line(12, 15.5, 12, 21.5),
            line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

@icon("loader-circle", "Interface", "spinner loading progress wait circle")
def _():
    return [arc(12, 12, 9, -90, 180)]

@icon("check-check", "Interface", "double check read receipt verified all done")
def _():
    # Exact mathematical parallelism: both short legs +45 deg, both long legs (+9.0, -10.0)
    return [pl(2.25, 12.75, 6.25, 16.75, 15.25, 6.75),
            pl(11.5, 15.5, 12.75, 16.75, 21.75, 6.75)]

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
    box_o = P("M11.5 21H7A4 4 0 0 1 3 17V7A4 4 0 0 1 7 3H17A4 4 0 0 1 21 7V11.5")
    box_f = _shape_op(SQ(), rect(10.25, 10.25, 13.5, 13.5, 3.5))
    cur = rpoly([(12.5, 12.5), (21.5, 16.0), (17.5, 17.5), (16.0, 21.5)], [0.95, 0.95, 0.8, 0.95]).f
    return [box_o.oo, box_f.f.fo, cur]

@icon("scan-search", "Devices & Data", "inspect zoom scan find magnifier")
def _():
    def cor(x, y, sx, sy, L=4.5, r=2.5):
        return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)
    r = 3.25
    e = 11.25 + r / math.sqrt(2)
    return [cor(3, 3, 1, 1), cor(21, 3, -1, 1), cor(3, 21, 1, -1), cor(21, 21, -1, -1),
            circ(11.25, 11.25, r).f, line(e, e, 16.5, 16.5)]

@icon("picture-in-picture-2", "Design & UI", "pip floating window overlay video screen")
def _():
    fr = P("M21 10.25V6.75A3.25 3.25 0 0 0 17.75 3.5H5.25A3.25 3.25 0 0 0 2 6.75V15.25A3.25 3.25 0 0 0 5.25 18.5H9.25")
    pip = rect(12.5, 13.5, 9.5, 7, 2.0)
    return [fr.oo, rect(2, 3.5, 19, 15, 3.25).f.fo,
            line(5.25, 6.5, 9.0, 10.25).k, pl(5.25, 10.25, 9.0, 10.25, 9.0, 6.5).k.R,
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
            line(12, 6.5, 12, 13.75).k, head(90, 12, 13.75, 4.25 * math.sqrt(2)).k.R]
