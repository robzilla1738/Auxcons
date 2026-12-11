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

# ---------------------------------------------------------------- files & folders
def _doc_pen_base(lines=False):
    """Full portrait document silhouette with sculpted mini pencil hugging the bottom-right corner via .F.R halo."""
    bo = P("M19.5 10.25V8L13.5 2H7.75A3.25 3.25 0 0 0 4.5 5.25v13.5A3.25 3.25 0 0 0 7.75 22H9.5")
    pen_o = T(T(P(PENCIL_BODY_D), rot=-45), 5.35, 5.35, 0.48).oo
    pen_f = T(T(P(PENCIL_BODY_D), rot=-45), 5.35, 5.35, 0.48).F.R.fo
    els = [bo.oo, P(DOC_BODY).f.fo, P(DOC_FOLD).oo, P(DOC_FOLD_CUT).k.R.fo]
    if lines:
        els += [line(8, 10.0, 12.25, 10.0).k, line(8, 13.75, 9.75, 13.75).k]
    els += [pen_o, pen_f]
    return T(els, -0.5, 0)

@icon("file-pen", "Files & Editing", "document edit rename write pen")
def _():
    return _doc_pen_base(False)

@icon("file-pen-line", "Files & Editing", "document edit write text lines pen")
def _():
    return _doc_pen_base(True)

@icon("file-key", "Files & Editing", "document secret key certificate private file-key-2")
def _():
    r = 1.65; cx, cy = 9.5, 11.75
    sx, sy = cx + r / math.sqrt(2), cy + r / math.sqrt(2)
    return doc() + [circ(cx, cy, r).k,
                    pl(sx, sy, 15.5, 17.75, 14.25, 19.0).k,
                    line(13.25, 15.5, 12.0, 16.75).k]

@icon("file-up", "Files & Editing", "document upload export send up")
def _():
    return doc() + [line(12, 18.5, 12, 10.5).k, head(-90, 12, 10.5, 4.25 * math.sqrt(2)).k.R]

@icon("file-warning", "Files & Editing", "document alert error caution warning")
def _():
    return doc() + [line(12, 11, 12, 14.5).k, dot(12, 17.75).k]

@icon("file-type", "Files & Editing", "document typography font text style")
def _():
    return doc() + [line(8.75, 11.25, 15.25, 11.25).k, line(12, 11.25, 12, 18).k, line(10.25, 18, 13.75, 18).k]

@icon("folder-input", "Files & Editing", "directory import move into folder")
def _():
    fo = rpoly([(3, 9.75), (3, 4), (9.5, 4), (11.75, 7), (21, 7), (21, 20), (3, 20), (3, 17.25)],
               [0, 3.0, 2.0, 2.0, 3.25, 3.25, 3.25, 0], closed=False)
    arr = [line(2.25, 13.5, 13.75, 13.5), head(0, 13.75, 13.5, 3.5 * math.sqrt(2))]
    arr_k = [line(1, 13.5, 13.75, 13.5).k.fo, head(0, 13.75, 13.5, 3.5 * math.sqrt(2)).k.R.fo]
    return [fo.oo, P(FOLDER).f.fo] + [e.oo for e in arr] + arr_k

@icon("folder-search", "Files & Editing", "directory find lookup search folder")
def _():
    fo = rpoly([(11, 20), (3, 20), (3, 4), (9.5, 4), (11.75, 7), (21, 7), (21, 11)],
               [0, 3.25, 3.0, 2.0, 2.0, 3.25, 0], closed=False)
    ff = _shape_op(P(FOLDER), circ(17.5, 17.25, 5.75))
    hx, hy = _pt(17.25, 17.25, 2.5, 45)
    return T([fo.oo, ff.f.fo, circ(17.25, 17.25, 2.5), line(hx, hy, 21.25, 21.25)], 0, -0.5)

# ---------------------------------------------------------------- books & text
@icon("notepad-text", "Files & Editing", "notes pad journal memo writing")
def _():
    return [rect(4.5, 4, 15, 18, 3.25).f,
            line(8, 2, 8, 5.5).oo, line(12, 2, 12, 5.5).oo, line(16, 2, 16, 5.5).oo,
            line(8, 2, 8, 4).fo, line(12, 2, 12, 4).fo, line(16, 2, 16, 4).fo,
            line(8.5, 10, 15.5, 10).k, line(8.5, 13.75, 15.5, 13.75).k, line(8.5, 17.5, 12.5, 17.5).k]

PAGE_L = "M12 6.5C10.3 5 7.8 4 4.5 4A1.5 1.5 0 0 0 3 5.5V17a1.5 1.5 0 0 0 1.5 1.5c3.3 0 5.8 1 7.5 2.5Z"
@icon("book-open-text", "Files & Editing", "read book pages docs manual text")
def _():
    return T([P(PAGE_L).f, flipx(P(PAGE_L)).f, line(12, 6.5, 12, 21).oo, line(12, 5, 12, 19.6).k.fo,
              line(6.25, 9.5, 8.75, 9.5).k, line(6.25, 13.5, 8.75, 13.5).k,
              line(15.25, 9.5, 17.75, 9.5).k, line(15.25, 13.5, 17.75, 13.5).k], 0, -0.5)

@icon("book-marked", "Files & Editing", "bookmark book saved favorite reading")
def _():
    rib_o = P("M11.75 2.5V11L14.0 9.25L16.25 11V2.5")
    rib_f = P("M11.75 1V11L14.0 9.25L16.25 11V1Z")
    return [P("M19.5 17V4.5A2 2 0 0 0 17.5 2.5H7.25A2.75 2.75 0 0 0 4.5 5.25V19.5A2.5 2.5 0 0 1 7 17Z").f,
            P("M19.5 17v2.75a1.75 1.75 0 0 1-1.75 1.75H7a2.5 2.5 0 0 1-2.5-2.5"),
            rib_o.oo, rib_f.h.fo]

@icon("scroll-text", "Files & Editing", "parchment log manuscript transcript history")
def _():
    outer_o = P("M7.5 7.5H4A1.25 1.25 0 0 1 2.75 6.25V5A2.5 2.5 0 0 1 5.25 2.5H16A2.5 2.5 0 0 1 18.5 5V16")
    left_o = P("M5.25 2.5A2.5 2.5 0 0 1 7.75 5V18.5A2.5 2.5 0 0 0 10.25 21H18.75")
    bot_o = P("M10.25 21A2.5 2.5 0 0 0 12.75 18.5V17.25A1.25 1.25 0 0 1 14 16H20A1.25 1.25 0 0 1 21.25 17.25V18.5A2.5 2.5 0 0 1 18.75 21")
    solid_f = P("M7.75 7.5H4A1.25 1.25 0 0 1 2.75 6.25V5A2.5 2.5 0 0 1 5.25 2.5H16A2.5 2.5 0 0 1 18.5 5V16"
                "H20A1.25 1.25 0 0 1 21.25 17.25V18.5A2.5 2.5 0 0 1 18.75 21H10.25A2.5 2.5 0 0 1 7.75 18.5Z")
    roll_seam_f = P("M12.75 18.5V17.25A1.25 1.25 0 0 1 14 16H22")
    return [outer_o.oo, left_o.oo, bot_o.oo,
            solid_f.f.fo, roll_seam_f.k.fo,
            line(10.5, 7.0, 15.75, 7.0).k, line(10.5, 11.0, 15.75, 11.0).k]

@icon("text-select", "Design & UI", "select text marquee highlight copy")
def _():
    def cor(x, y, sx, sy, L=4, r=2.25):
        return rpoly([(x, y + sy * L), (x, y), (x + sx * L, y)], r, closed=False)
    return [cor(3, 3, 1, 1), cor(21, 3, -1, 1), cor(3, 21, 1, -1), cor(21, 21, -1, -1),
            line(10, 3, 14, 3), line(10, 21, 14, 21), line(3, 10, 3, 14), line(21, 10, 21, 14),
            line(7.5, 8.5, 16.5, 8.5), line(7.5, 12, 16.5, 12), line(7.5, 15.5, 13, 15.5)]

@icon("wrap-text", "Files & Editing", "word wrap return line break paragraph")
def _():
    return T([line(3, 4.25, 21, 4.25),
              P("M3 11H17.25A3.75 3.75 0 0 1 17.25 18.5H12.75"),
              head(180, 12.75, 18.5, 3.75 * math.sqrt(2)),
              line(3, 18.5, 8.25, 18.5)], 0, -0.75)

@icon("chart-no-axes-column", "Devices & Data", "bar chart columns metrics stats simple")
def _():
    return [line(5, 20, 5, 13).oo, rect(3.75, 13, 2.5, 7, 1.25).f.fo,
            line(12, 20, 12, 4).oo, rect(10.75, 4, 2.5, 16, 1.25).f.fo,
            line(19, 20, 19, 9).oo, rect(17.75, 9, 2.5, 11, 1.25).f.fo]

# ---------------------------------------------------------------- calendar variants
def _cal_trim(cx=18, cy=18, r=7.0):
    """Pack calendar trimmed cleanly at bottom-right for a clock/cog/sync badge."""
    co = P("M10.25 21.5H6.25A3.25 3.25 0 0 1 3 18.25V7.25A3.25 3.25 0 0 1 6.25 4H17.75A3.25 3.25 0 0 1 21 7.25V10")
    cf = _shape_op(rect(3, 4, 18, 17.5, 3.25), circ(cx, cy, r))
    return [co.oo, cf.f.fo,
            line(3, 10, 21, 10).oo, line(4.75, 10, 13.5, 10).k.fo,
            line(8, 2, 8, 6).oo, line(16, 2, 16, 6).oo,
            line(8, 2, 8, 4.5).fo, line(16, 2, 16, 4.5).fo]

@icon("calendar-clock", "Weather, Places & Time", "date time schedule reminder event")
def _():
    return _cal_trim(18, 18, 7.0) + [circ(18, 18, 4).f, pl(18, 17, 18, 18, 18.8, 18.6).k]

@icon("calendar-cog", "Weather, Places & Time", "date settings schedule config")
def _():
    return _cal_trim(17.75, 17.75, 7.0) + cog_mod(17.75, 17.75)

@icon("calendar-minus", "Weather, Places & Time", "date remove event cancel minus")
def _():
    return [rect(3, 4, 18, 17.5, 3.25).f,
            line(3, 10, 21, 10).oo, line(4.75, 10, 19.25, 10).k.fo,
            line(8, 2, 8, 6).oo, line(16, 2, 16, 6).oo,
            line(8, 2, 8, 4.5).fo, line(16, 2, 16, 4.5).fo,
            line(9.25, 15.75, 14.75, 15.75).k]

@icon("calendar-sync", "Weather, Places & Time", "date recurring sync repeat schedule")
def _():
    co = P("M10 21.5H6.25A3.25 3.25 0 0 1 3 18.25V7.25A3.25 3.25 0 0 1 6.25 4H17.75A3.25 3.25 0 0 1 21 7.25V10")
    cf = _shape_op(rect(3, 4, 18, 17.5, 3.25), circ(18, 17.75, 8.25))
    sync_hooks = [pl(14.25, 15.75, 21.25, 15.75, 18.75, 13.25),
                  pl(21.25, 19.25, 14.25, 19.25, 16.75, 21.75)]
    return [co.oo, cf.f.fo, line(3, 10, 21, 10).oo, line(4.75, 10, 12.0, 10).k.fo,
            line(8, 2, 8, 6).oo, line(16, 2, 16, 6).oo,
            line(8, 2, 8, 4.5).fo, line(16, 2, 16, 4.5).fo] + sync_hooks

# ---------------------------------------------------------------- AI, space & security
@icon("orbit", "Development", "space planet satellite ring ai agents")
def _():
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
    return T([orb, circ(12, 12, 2.85).f, circ(moon[0], moon[1], 2.0).f], 0, 0.35)

@icon("radar", "Development", "scan monitor detect sonar signal search")
def _():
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
    return [rect(7.5, 3.5, 9, 17, 2.5).f, line(11, 17.5, 13, 17.5).k, zig, flipx(zig)]
