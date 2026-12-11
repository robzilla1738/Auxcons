"""Additional places, tools, nature, food, games, and object icons."""
from kit import *
from icons._shared import *
from icons.d_comms import _hit
import math
import pathops as po

def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def _fmt(v):
    v = round(v, 3)
    return str(int(v)) if v == int(v) else ("%.3f" % v).rstrip("0").rstrip(".")

def _shape_op(a, b, op=po.PathOp.DIFFERENCE):
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def _solid(d):
    e = P(d).f
    e._svg = '<path d="%s" fill="currentColor"/>' % d
    return e

def _lens(bx, by, tx, ty, h):
    L = math.hypot(tx - bx, ty - by); r = (L * L / 4 + h * h) / (2 * h)
    return "M%g %gA%.3f %.3f 0 0 1 %g %gA%.3f %.3f 0 0 1 %g %gZ" % (bx, by, r, r, tx, ty, r, r, bx, by)

# ---------------------------------------------------------------- places & buildings
@icon("earth", "Weather, Places & Time", "planet world globe continents nature")
def _():
    amer = P("M3.34 7H8.5A1.5 1.5 0 0 1 10 8.5V10.5A1.5 1.5 0 0 1 8.5 12H7.5A1.5 1.5 0 0 0 6 13.5V15.5A1.5 1.5 0 0 0 7.5 17H9A1.5 1.5 0 0 1 10.5 18.5V21.887")
    eura = P("M12.5 2.013V5A1.5 1.5 0 0 0 14 6.5H15.5A1.5 1.5 0 0 1 17 8V9A1.5 1.5 0 0 1 15.5 10.5H14.25A1.5 1.5 0 0 0 12.75 12V13.25A1.5 1.5 0 0 0 14.25 14.75H16.5A1.5 1.5 0 0 1 18 16.25V20")
    amer_area = _shape_op(circ(12, 12, 10.2), P(amer.d + "L0 24V7Z"), po.PathOp.INTERSECTION)
    eura_area = _shape_op(circ(12, 12, 10.2), P(eura.d + "L24 24V0H12.5Z"), po.PathOp.INTERSECTION)
    ocean = _shape_op(_shape_op(circ(12, 12, 9.25), amer_area), eura_area)
    return [CI().oo, amer.oo, eura.oo,
            CI().f.fo, ocean.h.fo]

@icon("warehouse", "Weather, Places & Time", "storage logistics depot building garage")
def _():
    body = rpoly([(2.5, 8), (12, 3), (21.5, 8), (21.5, 21), (2.5, 21)], [1.75, 1.75, 1.75, 2.5, 2.5])
    door_o = P("M6.5 21V12.5A1.5 1.5 0 0 1 8 11H16A1.5 1.5 0 0 1 17.5 12.5V21")
    door_f = P("M6.5 22.5V12.5A1.5 1.5 0 0 1 8 11H16A1.5 1.5 0 0 1 17.5 12.5V22.5Z")
    return [body.f, door_o.oo, line(6.5, 14.5, 17.5, 14.5).oo, line(6.5, 18, 17.5, 18).oo,
            door_f.h.fo, line(8.5, 14.5, 15.5, 14.5).fo, line(8.5, 18, 15.5, 18).fo,
            line(5, 21, 19, 21).fo]

@icon("factory", "Weather, Places & Time", "industry manufacturing plant smokestack building")
def _():
    pts = [(3, 20.75), (3, 3.25), (6.5, 3.25), (7.25, 11.25), (13.75, 7.25), (13.75, 11.25), (21, 7.25), (21, 20.75)]
    rs = [2.25, 1.25, 1.25, 0.5, 0.75, 0.5, 0.75, 2.25]
    return [rpoly(pts, rs).f,
            line(6.5, 15.75, 8.5, 15.75).k,
            line(11.25, 15.75, 13.25, 15.75).k,
            line(16.0, 15.75, 18.0, 15.75).k]

# ---------------------------------------------------------------- construction & tools
@icon("hard-hat", "Life & Objects", "construction safety helmet builder work")
def _():
    dome = P("M4 16V13.75A8 7.25 0 0 1 20 13.75V16")
    ridge = P("M9.5 16V5A1.5 1.5 0 0 1 11 3.5H13A1.5 1.5 0 0 1 14.5 5V16")
    brim = rect(2, 16, 20, 3.5, 1.75)
    return [dome.oo, P("M4 16V13.75A8 7.25 0 0 1 20 13.75V16Z").f.fo,
            ridge.oo, P("M9.5 16V5A1.5 1.5 0 0 1 11 3.5H13A1.5 1.5 0 0 1 14.5 5V16Z").f.fo,
            line(9.5, 7.75, 9.5, 15).k.fo, line(14.5, 7.75, 14.5, 15).k.fo,
            brim.F]

@icon("drill", "Life & Objects", "power tool diy construction hardware")
def _():
    body = rpoly([(2.5, 4.5), (14.5, 4.5), (14.5, 11.5), (2.5, 11.5)], [2.25, 1.25, 1.25, 2.25])
    chuck = rpoly([(14.5, 6), (17.75, 6.5), (17.75, 9.5), (14.5, 10)], [0, 1, 1, 0])
    handle = rpoly([(6, 11.5), (10, 11.5), (8.75, 19.5), (4.5, 19.5)], [0, 0, 1.5, 1.5])
    return [body.f, T(chuck).oo, chuck.f.fo, line(17.75, 8, 22, 8),
            T(handle).oo, handle.f.fo, line(10, 11.5, 11.75, 14.25)]

@icon("magnet", "Life & Objects", "attract horseshoe physics polarity")
def _():
    outer = "M4.5 4.5A1.5 1.5 0 0 1 6 3H8.5A1.5 1.5 0 0 1 10 4.5V12A2 2 0 0 0 14 12V4.5A1.5 1.5 0 0 1 15.5 3H18A1.5 1.5 0 0 1 19.5 4.5V12A7.5 7.5 0 0 1 4.5 12Z"
    return T([P(outer).f,
              line(4.5, 8.25, 10, 8.25).oo, line(3, 8.25, 11.5, 8.25).k.fo,
              line(14, 8.25, 19.5, 8.25).oo, line(12.5, 8.25, 21, 8.25).k.fo], 0, 0.75)

@icon("lamp-desk", "Life & Objects", "study office light desk lamp")
def _():
    shade = T(rpoly([(11, 3.5), (16, 3.5), (18.5, 9.5), (8.5, 9.5)], [1.25, 1.25, 1, 1]), 1.5, 0.5, rot=-35, cx=13.5, cy=6.5)
    return [shade.f, rpoly([(12, 6), (5.5, 12), (9.5, 20.5)], 1.5, closed=False),
            line(4.5, 20.5, 16.5, 20.5)]

@icon("flag-triangle-right", "Interface", "pennant banner mark milestone flag")
def _():
    return [line(5.5, 2.5, 5.5, 21.5),
            rpoly([(5.5, 3.5), (20, 9.5), (5.5, 15.5)], [0, 1.5, 0]).f]

@icon("goal", "Interface", "target bullseye arrow dart objective")
def _():
    s = round(12 + 2.0 / math.sqrt(2), 3)
    e = round(12 - 2.0 / math.sqrt(2), 3)
    return [arc(12, 12, 9.75, -5, 275), arc(12, 12, 5.75, 0, 270),
            circ(12, 12, 2.0).f, line(s, e, 20.5, 3.5),
            pl(17.25, 3.5, 17.25, 6.75, 20.5, 6.75)]

@icon("pentagon", "Interface", "shape five sides polygon")
def _():
    pts = [_pt(12, round(20.75 - 10 * math.cos(math.radians(36)), 4), 10, -90 + 72 * i) for i in range(5)]
    return [rpoly(pts, 2.5).f]

@icon("gavel", "Commerce & Security", "law judge legal auction court hammer")
def _():
    head_ = rect(5.75, 3.5, 12.5, 6.0, 2.0)
    hdl = P("M10.5 9.5V19.75A1.5 1.5 0 0 0 13.5 19.75V9.5")
    gav = T([hdl.oo, P(hdl.d + "Z").f.fo, head_.F], 1.0, -0.25, 0.92, rot=-45, cx=12, cy=10)
    return gav + [rect(2.75, 18.5, 9.5, 3.0, 1.5).f]

@icon("brush-cleaning", "Life & Objects", "broom sweep clean dust clear tidy")
def _():
    hdl = P("M10.5 9.5V3.5A1.5 1.5 0 0 1 13.5 3.5V9.5")
    head_ = rpoly([(5, 12.5), (7.5, 9.5), (16.5, 9.5), (19, 12.5), (19.5, 21), (4.5, 21)], [1, 1.25, 1.25, 1, 1.75, 1.75])
    return [hdl.oo, P(hdl.d + "Z").f.fo, head_.f,
            line(4.941, 13.5, 19.059, 13.5).oo, line(3.5, 13.5, 20.5, 13.5).k.fo,
            line(9.5, 21, 9.5, 17).oo, line(14.5, 21, 14.5, 17).oo,
            line(9.5, 22.5, 9.5, 17).k.fo, line(14.5, 22.5, 14.5, 17).k.fo]

# ---------------------------------------------------------------- nature & food
@icon("trees", "Weather, Places & Time", "forest woods pines nature park")
def _():
    t1 = rpoly([(8.25, 2.5), (12.75, 9.5), (11, 9.5), (15, 16.5), (2, 16.5), (6, 9.5), (4.25, 9.5)],
               [1, 0.85, 0.6, 1.25, 1.25, 0.6, 0.85])
    t2 = rpoly([(17.25, 6.25), (21, 12), (19.25, 12), (22, 16.5), (13, 16.5), (15.5, 12), (14, 12)],
               [1, 0.75, 0.5, 1, 1, 0.5, 0.75])
    ht_top = _hit(t1, (17.25, 6.25), (14.5, 10.5))
    ht_bot = _hit(t1, (21, 16.5), (14.8, 16.5))
    t2_o = rpoly([ht_top, (17.25, 6.25), (21, 12), (19.25, 12), (22, 16.5), ht_bot],
                 [0, 1, 0.75, 0.5, 1, 0], closed=False)
    return T([t2_o.oo, t2.f.fo, line(17.25, 16.5, 17.25, 21.5), t1.F, line(8.5, 16.5, 8.5, 21.5)], 0, -0.25)

@icon("flower-2", "Weather, Places & Time", "blossom bloom daisy botanical spring")
def _():
    cx, cy, pd, pr = 12, 9.25, 3.75, 2.75
    sx = pd * math.sin(math.radians(30))
    rn = pd * math.cos(math.radians(30)) + math.sqrt(pr * pr - sx * sx)
    d = "M%s %s" % tuple(map(_fmt, _pt(cx, cy, rn, -120)))
    for i in range(6):
        d += "A%s %s 0 0 1 %s %s" % (_fmt(pr), _fmt(pr), *map(_fmt, _pt(cx, cy, rn, -60 + 60 * i)))
    return [P(d + "Z").f, circ(cx, cy, 2).oo, circ(cx, cy, 2).h.fo,
            line(12, cy + pd + pr, 12, 22), line(8, 22, 16, 22)]

@icon("feather", "Life & Objects", "quill write light bird pen soft")
def _():
    body = P("M6.5 17.5C6.5 11.5 10.5 5 20.5 3.5C20 8 18.5 11.25 16.5 13.25L14.75 13.75L15.25 15.25C13 16.75 10 17.5 6.5 17.5Z")
    return [body.f, line(3, 21, 16, 8).oo, line(3, 21, 6.5, 17.5).fo, line(9.5, 14.5, 16, 8).k.fo]

@icon("cherry", "Life & Objects", "fruit berry food sweet red")
def _():
    return T([circ(7.5, 16.5, 3.85).f, circ(16.5, 17, 3.85).f,
              P("M7.5 12.65C7.5 8 10 5 12.5 3.5"), P("M16.5 13.15C16.5 8.5 14.5 5.5 12.5 3.5"),
              _solid(_lens(12.5, 3.5, 18, 3.75, 1.4))], 0, 0.65)

@icon("egg", "Life & Objects", "food breakfast oval easter shell")
def _():
    d = "M12 2.5C16.25 2.5 19.5 9.25 19.5 14A7.5 7.5 0 0 1 4.5 14C4.5 9.25 7.75 2.5 12 2.5Z"
    return [P(d).f]

@icon("hamburger", "Life & Objects", "burger food fast food meal sandwich")
def _():
    top_bun = P("M3.5 10.5A8.5 7 0 0 1 20.5 10.5Z")
    bot_bun = P("M4 18.5H20V19A2.5 2.5 0 0 1 17.5 21.5H6.5A2.5 2.5 0 0 1 4 19Z")
    return T([top_bun.f, line(2.5, 14.5, 21.5, 14.5), bot_bun.f], 0, -0.5)

@icon("footprints", "Life & Objects", "walk steps trail track path feet")
def _():
    left = [ell(7.5, 6.5, 2.75, 3.75).f, circ(8, 15.25, 1.85).f]
    right = [ell(16.5, 10.75, 2.75, 3.75).f, circ(16, 19.5, 1.85).f]
    return left + right

# ---------------------------------------------------------------- games, entertainment & safety
@icon("dices", "Life & Objects", "game random chance dice board games")
def _():
    front = rect(2.5, 9.5, 11.5, 11.5, 2.75)
    back = T(rect(10.25, 3, 11, 11, 2.75), rot=12, cx=15.75, cy=8.5)
    p_tl = T(dot(10.25, 3), rot=12, cx=15.75, cy=8.5).dot
    p_tr = T(dot(21.25, 3), rot=12, cx=15.75, cy=8.5).dot
    p_br = T(dot(21.25, 14), rot=12, cx=15.75, cy=8.5).dot
    hd_l = _hit(front, p_tl, (9.65, 10.0))
    hd_b = _hit(front, p_br, (13.8, 13.68))
    back_o = rpoly([hd_l, p_tl, p_tr, p_br, hd_b], [0, 2.75, 2.75, 2.75, 0], closed=False)
    return [back_o.oo, back.f.fo, front.F,
            dot(6.25, 13.25).k, dot(10.25, 17.25).k, dot(17.5, 7.0).k]

@icon("drama", "Life & Objects", "theater masks comedy tragedy acting")
def _():
    m1 = P("M2.25 5.5A2 2 0 0 1 4.25 3.5H11.25A2 2 0 0 1 13.25 5.5V10.5A5.5 5.5 0 0 1 2.25 10.5Z")
    m2 = P("M10.75 9.5A2 2 0 0 1 12.75 7.5H19.75A2 2 0 0 1 21.75 9.5V14.5A5.5 5.5 0 0 1 10.75 14.5Z")
    m1_o = P("M10.75 15.11A5.5 5.5 0 0 1 2.25 10.5V5.5A2 2 0 0 1 4.25 3.5H11.25A2 2 0 0 1 13.25 5.5V7.5")
    return T([m1_o.oo, m1.f.fo, m2.F,
              dot(5.5, 7.75).k, dot(14.25, 11.5).k, dot(18.25, 11.5).k,
              P("M14.25 15.25a2.5 2.5 0 0 0 4 0").k], 0, 0.25)

@icon("theater", "Life & Objects", "stage curtains cinema drama show")
def _():
    return [line(2.5, 3.5, 21.5, 3.5), line(2.5, 20.5, 21.5, 20.5),
            P("M4 3.5V20.5H8.5C8.5 15 10.5 10.5 12 3.5Z").f,
            P("M20 3.5V20.5H15.5C15.5 15 13.5 10.5 12 3.5Z").f]

@icon("ghost", "Life & Objects", "halloween spooky spirit boo fun")
def _():
    body = ("M4.5 20.5V10.5A7.5 7.5 0 0 1 19.5 10.5V20.5"
            "L17 18.5L14.5 20.5L12 18.5L9.5 20.5L7 18.5Z")
    return [P(body).f, dot(9.5, 10.5).k, dot(14.5, 10.5).k]

@icon("cassette-tape", "Media", "audio retro music tape podcast")
def _():
    return [rect(2, 4.5, 20, 15, 3.25).f,
            circ(7.75, 10.75, 2.0).k, circ(16.25, 10.75, 2.0).k,
            line(7.75, 12.75, 16.25, 12.75).oo,
            rpoly([(6.5, 19.5), (8, 16), (16, 16), (17.5, 19.5)], [0, 1, 1, 0], closed=False).oo,
            rpoly([(6.5, 21), (8, 16.5), (16, 16.5), (17.5, 21)], [0, 1, 1, 0]).h.fo]

@icon("concierge-bell", "Life & Objects", "service hotel reception desk bell help")
def _():
    return [line(10, 4.5, 14, 4.5), line(12, 4.5, 12, 8.5),
            P("M3.5 17A8.5 8.5 0 0 1 20.5 17Z").f,
            line(2, 20, 22, 20)]

@icon("fire-extinguisher", "Life & Objects", "safety emergency fire rescue tool")
def _():
    tank = P("M7.5 12.5A4.5 4.5 0 0 1 16.5 12.5V19.5A2 2 0 0 1 14.5 21.5H9.5A2 2 0 0 1 7.5 19.5Z")
    return [tank.f, line(12, 3.25, 12, 8),
            line(12, 3.25, 19.25, 2.25), line(12, 5.5, 18.5, 6.25),
            P("M12 5.5H7.5A3.5 3.5 0 0 0 4 9V14.5")]

@icon("life-buoy", "Life & Objects", "help support rescue lifering safety")
def _():
    out = [CI().f, circ(12, 12, 4.25).oo, circ(12, 12, 4.25).h.fo, circ(12, 12, 4.25).k.fo]
    for a in (45, 135, 225, 315):
        p0 = _pt(12, 12, 4.25, a); p1 = _pt(12, 12, 10, a)
        p0k = _pt(12, 12, 3.5, a); p1k = _pt(12, 12, 11, a)
        out += [line(*p0, *p1).oo, line(*p0k, *p1k).k.R.fo]
    return out

@icon("volleyball", "Life & Objects", "sport ball beach game play")
def _():
    out = [CI().f]
    spoke_o = P("M12 12Q9.75 7.25 12 2")
    spoke_f = P("M12 12Q9.75 7.25 12 2L12.5 0.8")
    p_rim = _pt(12, 12, 10, -44)
    p_ext = _pt(12, 12, 11.4, -43)
    rib_o = P("M11.15 7.25Q15.25 5.75 %.3f %.3f" % p_rim)
    rib_f = P("M11.15 7.25Q15.25 5.75 %.3f %.3fL%.3f %.3f" % (*p_rim, *p_ext))
    for rot in (0, 120, 240):
        out += [T(spoke_o, rot=rot).oo, T(spoke_f, rot=rot).k.R.fo,
                T(rib_o, rot=rot).oo, T(rib_f, rot=rot).k.R.fo]
    return out
