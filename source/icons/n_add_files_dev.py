"""Additional files, folders, books, text, calendar, security, and dev/AI icons."""
from kit import *
from icons._shared import *
import math
import pathops as po

def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def _shape_op(a, b, op=po.PathOp.DIFFERENCE):
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def _bigdot(x, y, r=1.0):
    e = circ(x, y, r).f
    e._svg = '<circle cx="%g" cy="%g" r="%g" fill="currentColor"/>' % (x, y, r)
    return e

def _gear_pts(cx, cy, R, r, teeth=6, tip=13, root=16):
    pts = []
    step = 360 / teeth
    for i in range(teeth):
        a = -90 + i * step
        for ang, rad in ((a - root, r), (a - tip, R), (a + tip, R), (a + root, r)):
            pts.append(_pt(cx, cy, rad, ang))
    return pts

def _cog_mod(cx=17.75, cy=17.75):
    c = rpoly(_gear_pts(cx, cy, 4, 2.85, 6), [0.4, 0.3, 0.3, 0.4] * 6)
    d_o = circ(cx, cy, 0.9)
    d_o._svg = '<circle cx="%g" cy="%g" r="0.95" fill="currentColor" stroke="none"/>' % (cx, cy)
    return [c.f, d_o.oo, dot(cx, cy).k.fo]

def _mini_pencil(dx=0, dy=0, s=0.48):
    """Compact diagonal pencil modifier placed at bottom-right."""
    raw = [P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z").f,
           line(16.5, 9, 16.5, 15).oo, line(16.5, 7.5, 16.5, 16.5).k.fo]
    return T(T(raw, rot=-45), dx, dy, s)

# ---------------------------------------------------------------- files & folders
def _doc_pen_base():
    """Clean 45-deg diagonal chamfer parallel to the pencil with crisp white channel (zero circular bite)."""
    bo = P("M19.5 9.75V8L13.5 2H7A2.5 2.5 0 0 0 4.5 4.5v15A2.5 2.5 0 0 0 7 22H9.0")
    bf = _shape_op(P(DOC_BODY), P("M4.35 24L24 4.35V24Z"))
    pen = T(T(P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z"), rot=-45), 5.3, 5.3, 0.49)
    return [bo.oo, bf.f.fo, P(DOC_FOLD).oo, P(DOC_FOLD_CUT).k.R.fo], pen

@icon("file-pen", "Files & Editing", "document edit rename write pen")
def _():
    base, pen = _doc_pen_base()
    return base + [pen.f]

@icon("file-pen-line", "Files & Editing", "document edit write text lines pen")
def _():
    base, pen = _doc_pen_base()
    return base + [line(8, 11.5, 13.5, 11.5).k, line(8, 15.5, 11.5, 15.5).k, pen.f]

@icon("file-key", "Files & Editing", "document secret key certificate private file-key-2")
def _():
    # Key ring + continuous shaft-to-end-tooth polyline + second T-joined tooth (zero overshoot, 2 crisp teeth!)
    r = 1.65; cx, cy = 9.5, 11.75
    sx, sy = cx + r / math.sqrt(2), cy + r / math.sqrt(2)
    return doc() + [circ(cx, cy, r).k,
                    pl(sx, sy, 15.5, 17.75, 14.25, 19.0).k,
                    line(13.25, 15.5, 12.0, 16.75).k]

@icon("file-up", "Files & Editing", "document upload export send up")
def _():
    return doc() + [line(12, 18.25, 12, 10.75).k, head(-90, 12, 10.75, 3.5 * math.sqrt(2)).k]

@icon("file-warning", "Files & Editing", "document alert error caution warning")
def _():
    return doc() + [line(12, 11, 12, 14.5).k, dot(12, 17.75).k]

@icon("file-type", "Files & Editing", "document typography font text style")
def _():
    return doc() + [line(8.75, 11.25, 15.25, 11.25).k, line(12, 11.25, 12, 18).k, line(10.25, 18, 13.75, 18).k]

@icon("folder-input", "Files & Editing", "directory import move into folder")
def _():
    fo = P("M3 10V6.5A2.5 2.5 0 0 1 5.5 4H8.75Q9.72 4 10.35 4.8L11.65 6.45Q12.28 7.25 13.25 7.25H18.5"
           "A2.5 2.5 0 0 1 21 9.75V17.5A2.5 2.5 0 0 1 18.5 20H5.5A2.5 2.5 0 0 1 3 17.5V17")
    arr = [line(2, 13.5, 13, 13.5), head(0, 13, 13.5, 3.0 * math.sqrt(2))]
    arr_k = [line(1, 13.5, 13, 13.5).k.fo, head(0, 13, 13.5, 3.0 * math.sqrt(2)).k.fo]
    return [fo.oo, P(FOLDER).f.fo] + [e.oo for e in arr] + arr_k

@icon("folder-search", "Files & Editing", "directory find lookup search folder")
def _():
    fo = P("M11 20H5.5A2.5 2.5 0 0 1 3 17.5V6.5A2.5 2.5 0 0 1 5.5 4H8.75Q9.72 4 10.35 4.8"
           "L11.65 6.45Q12.28 7.25 13.25 7.25H18.5A2.5 2.5 0 0 1 21 9.75V11")
    ff = _shape_op(P(FOLDER), circ(17.5, 17.25, 5.75))
    hx, hy = _pt(17.25, 17.25, 2.5, 45)
    return [fo.oo, ff.f.fo, circ(17.25, 17.25, 2.5), line(hx, hy, 21.25, 21.25)]

# ---------------------------------------------------------------- books & text
@icon("notepad-text", "Files & Editing", "notes pad journal memo writing")
def _():
    return [rect(4.5, 4, 15, 18, 2.5).f,
            line(7.5, 2, 7.5, 5.5).oo, line(12, 2, 12, 5.5).oo, line(16.5, 2, 16.5, 5.5).oo,
            line(7.5, 2, 7.5, 4).fo, line(12, 2, 12, 4).fo, line(16.5, 2, 16.5, 4).fo,
            line(8.5, 10, 15.5, 10).k, line(8.5, 13.75, 15.5, 13.75).k, line(8.5, 17.5, 12.5, 17.5).k]

PAGE_L = "M12 6.5C10.3 5 7.8 4 4.5 4A1.5 1.5 0 0 0 3 5.5V17a1.5 1.5 0 0 0 1.5 1.5c3.3 0 5.8 1 7.5 2.5Z"
@icon("book-open-text", "Files & Editing", "read book pages docs manual text")
def _():
    # Open book + clean horizontal text strokes on each page
    return T([P(PAGE_L).f, flipx(P(PAGE_L)).f, line(12, 6.5, 12, 21).oo, line(12, 5, 12, 19.6).k.fo,
              line(6.25, 9.5, 8.75, 9.5).k, line(6.25, 13.5, 8.75, 13.5).k,
              line(15.25, 9.5, 17.75, 9.5).k, line(15.25, 13.5, 17.75, 13.5).k], 0, -0.5)

@icon("book-marked", "Files & Editing", "bookmark book saved favorite reading")
def _():
    # Pack book with bookmark ribbon positioned clearly toward the outer right edge (with w=2 breathing room)
    rib_o = P("M11.75 2.5V11L14.0 9.25L16.25 11V2.5")
    rib_f = P("M11.75 1V11L14.0 9.25L16.25 11V1Z")
    return [P("M19.5 17V4A1.5 1.5 0 0 0 18 2.5H7A2.5 2.5 0 0 0 4.5 5v14.5A2.5 2.5 0 0 1 7 17Z").f,
            P("M19.5 17v3a1.5 1.5 0 0 1-1.5 1.5H7a2.5 2.5 0 0 1-2.5-2.5"),
            rib_o.oo, rib_f.h.fo]

@icon("scroll-text", "Files & Editing", "parchment log manuscript transcript history")
def _():
    # Classic S-balanced parchment scroll: top-left curled roll, smooth flowing central parchment sheet,
    # and bottom-right rolled foot. Filled uses ONE continuous unified scroll silhouette with a clean interior
    # crease separating the bottom roll (zero sharp bottom fang!).
    outer_o = P("M7.5 7.5H4A1.25 1.25 0 0 1 2.75 6.25V5A2.5 2.5 0 0 1 5.25 2.5H16A2.5 2.5 0 0 1 18.5 5V16")
    left_o = P("M5.25 2.5A2.5 2.5 0 0 1 7.75 5V18.5A2.5 2.5 0 0 0 10.25 21H18.75")
    bot_o = P("M10.25 21A2.5 2.5 0 0 0 12.75 18.5V17.25A1.25 1.25 0 0 1 14 16H20A1.25 1.25 0 0 1 21.25 17.25V18.5A2.5 2.5 0 0 1 18.75 21")
    # Unified solid scroll silhouette (outer perimeter only!) + clean curved roll seam inside
    solid_f = P("M7.75 7.5H4A1.25 1.25 0 0 1 2.75 6.25V5A2.5 2.5 0 0 1 5.25 2.5H16A2.5 2.5 0 0 1 18.5 5V16"
                "H20A1.25 1.25 0 0 1 21.25 17.25V18.5A2.5 2.5 0 0 1 18.75 21H10.25A2.5 2.5 0 0 1 7.75 18.5Z")
    roll_seam_f = P("M12.75 18.5V17.25A1.25 1.25 0 0 1 14 16H22")
    return [outer_o.oo, left_o.oo, bot_o.oo,
            solid_f.f.fo, roll_seam_f.k.fo,
            line(10.5, 7.0, 15.75, 7.0).k, line(10.5, 11.0, 15.75, 11.0).k]

@icon("text-select", "Design & UI", "select text marquee highlight copy")
def _():
    def cor(x, y, sx, sy, L=4, r=2):
        return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)
    return [cor(3, 3, 1, 1), cor(21, 3, -1, 1), cor(3, 21, 1, -1), cor(21, 21, -1, -1),
            line(10, 3, 14, 3), line(10, 21, 14, 21), line(3, 10, 3, 14), line(21, 10, 21, 14),
            line(7.5, 8.5, 16.5, 8.5), line(7.5, 12, 16.5, 12), line(7.5, 15.5, 13, 15.5)]

@icon("wrap-text", "Files & Editing", "word wrap return line break paragraph")
def _():
    return T([line(3, 5.5, 21, 5.5),
              P("M3 12H17.5A3.25 3.25 0 0 1 17.5 18.5H13"),
              head(180, 13, 18.5, 3.0 * math.sqrt(2)),
              line(3, 18.5, 8.5, 18.5)], 0, -1.0)

@icon("chart-no-axes-column", "Devices & Data", "bar chart columns metrics stats simple")
def _():
    return [line(5, 20, 5, 13).oo, rect(3.75, 13, 2.5, 7, 1.25).f.fo,
            line(12, 20, 12, 4).oo, rect(10.75, 4, 2.5, 16, 1.25).f.fo,
            line(19, 20, 19, 9).oo, rect(17.75, 9, 2.5, 11, 1.25).f.fo]

# ---------------------------------------------------------------- calendar variants
def _cal_trim(cx=18, cy=18, r=6.75):
    """Pack calendar trimmed cleanly at bottom-right for a clock/cog/sync badge."""
    co = P("M10.5 21.5H5.5A2.5 2.5 0 0 1 3 19V6.5A2.5 2.5 0 0 1 5.5 4H18.5A2.5 2.5 0 0 1 21 6.5V10")
    cf = _shape_op(rect(3, 4, 18, 17.5, 2.5), circ(cx, cy, r))
    return [co.oo, cf.f.fo,
            line(3, 10, 21, 10).oo, line(4.75, 10, 19.25, 10).k.fo,
            line(8, 2, 8, 6).oo, line(16, 2, 16, 6).oo,
            line(8, 2, 8, 4.5).fo, line(16, 2, 16, 4.5).fo]

@icon("calendar-clock", "Weather, Places & Time", "date time schedule reminder event")
def _():
    return _cal_trim(18, 18, 6.75) + [circ(18, 18, 4).f, pl(18, 17, 18, 18, 18.8, 18.6).k]

@icon("calendar-cog", "Weather, Places & Time", "date settings schedule config")
def _():
    return _cal_trim(18, 18, 6.75) + _cog_mod(18, 18)

@icon("calendar-minus", "Weather, Places & Time", "date remove event cancel minus")
def _():
    return [rect(3, 4, 18, 17.5, 2.5).f,
            line(3, 10, 21, 10).oo, line(4.75, 10, 19.25, 10).k.fo,
            line(8, 2, 8, 6).oo, line(16, 2, 16, 6).oo,
            line(8, 2, 8, 4.5).fo, line(16, 2, 16, 4.5).fo,
            line(9.25, 15.75, 14.75, 15.75).k]

@icon("calendar-sync", "Weather, Places & Time", "date recurring sync repeat schedule")
def _():
    # Centered at (17.0, 17.75), r=3.5 so arrowhead wings stay strictly inside x<=22 and clear calendar bar cleanly
    cx, cy, r = 17.0, 17.75, 3.5
    p1 = _pt(cx, cy, r, -5); p2 = _pt(cx, cy, r, 175)
    return _cal_trim(cx, cy, 6.75) + [
        arc(cx, cy, r, 215, 355), head(85, p1[0], p1[1], 1.65),
        arc(cx, cy, r, 35, 175), head(-95, p2[0], p2[1], 1.65)]

# ---------------------------------------------------------------- AI, space & security
@icon("orbit", "Development", "space planet satellite ring ai agents")
def _():
    # Open orbital ellipse ending EXACTLY on the orbiting moon's outer rim (r=2.0, zero line inside moon!)
    a = -30
    sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a))
    rx, ry = 10.0, 5.85
    def ept(deg):
        ex, ey = rx * math.cos(math.radians(deg)), ry * math.sin(math.radians(deg))
        return (12 + ex * ca - ey * sa, 12 + ex * sa + ey * ca)
    moon = ept(-18)
    p1 = ept(1.2937)
    p2 = ept(-34.7391)
    orb = P("M%.3f %.3fA%g %g %g 1 1 %.3f %.3f" % (p1[0], p1[1], rx, ry, a, p2[0], p2[1]))
    return [orb, circ(12, 12, 2.85).f, circ(moon[0], moon[1], 2.0).f]

@icon("radar", "Development", "scan monitor detect sonar signal search")
def _():
    # Open-sector sonar scope (60-deg wedge -35..265) with floating target blip well clear at every weight
    p0 = _pt(12, 12, 1.25, -35)
    p_end = _pt(12, 12, 9.75, -35)
    p_end_f = _pt(12, 12, 10.5, -35)
    blip = _pt(12, 12, 8.0, -66)
    return [arc(12, 12, 9.75, -35, 265).oo, arc(12, 12, 5.5, -35, 265).oo,
            line(p0[0], p0[1], p_end[0], p_end[1]).oo, _bigdot(12, 12, 1.25).oo, _bigdot(blip[0], blip[1], 1.1).oo,
            circ(12, 12, 9.75).f.fo, arc(12, 12, 5.5, -35, 265).k.fo,
            line(12, 12, p_end_f[0], p_end_f[1]).k.fo, circ(12, 12, 1.35).h.fo,
            circ(blip[0], blip[1], 1.35).h.fo]

@icon("telescope", "Development", "explore discover astronomy space science")
def _():
    # Tripod pivot sits directly on the lower tube wall (y=12.95 at x=11.25 after -22 deg rot) so zero hairline gap!
    tube = T([rpoly([(3, 9.5), (16.5, 7), (16.5, 14), (3, 12)], [1, 1.25, 1.25, 1]).f,
              rect(16.5, 6.25, 3.25, 8.5, 1).F], 0, -0.5, rot=-22, cx=11, cy=10.5)
    return [line(11.25, 13.0, 6.5, 21.5), line(11.25, 13.0, 16.5, 21.5), line(11.25, 13.0, 11.25, 21.5)] + tube

SHIELD = ("M11.3 2.76a2 2 0 0 1 1.4 0l6 2.25A2 2 0 0 1 20 6.88V11.5c0 4.75-3.1 8.25-8 10-4.9-1.75-8-5.25-8-10"
          "V6.88a2 2 0 0 1 1.3-1.87Z")
@icon("shield-x", "Commerce & Security", "security blocked error unsafe invalid")
def _():
    return [P(SHIELD).f, line(9.25, 9.25, 14.75, 14.75).k, line(14.75, 9.25, 9.25, 14.75).k]

@icon("vibrate", "Devices & Data", "phone haptic buzz notification mobile")
def _():
    zig = pl(2.5, 8, 4, 10, 2.5, 12, 4, 14, 2.5, 16)
    return [rect(7.5, 3.5, 9, 17, 2).f, line(11, 17.5, 13, 17.5).k, zig, flipx(zig)]
