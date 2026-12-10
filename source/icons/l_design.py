from kit import *
from icons._shared import *
import math
import pathops as po
C = "Design & UI"

# ---------------------------------------------------------------- local helpers
SQ = lambda: rect(3, 3, 18, 18, 3)
CI = lambda: circ(12, 12, 10)


def solid(el):
    """Shape drawn solid (fill + stroke) in BOTH styles."""
    el.f
    el._svg = '<path d="%s" fill="currentColor"/>' % el.d
    return el


def _split_lines(xs=(), ys=(), x0=3, y0=3, x1=21, y1=21, inset=1.75):
    """Divider lines for a frame: full in outline, inset knock-outs in filled."""
    out = []
    for x in xs:
        out += [line(x, y0, x, y1).oo, line(x, y0 + inset, x, y1 - inset).k.fo]
    for y in ys:
        out += [line(x0, y, x1, y).oo, line(x0 + inset, y, x1 - inset, y).k.fo]
    return out


def _bool(op, a, b):
    pa, pb = to_path(a.d), to_path(b.d)
    r = po.op(pa, pb, op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)


def _seg_dashes(x1, y1, x2, y2, n, gap, end_gap=True):
    """n equal dashes along a segment, equal gaps (also at both ends when end_gap)."""
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    ng = n + 1 if end_gap else n - 1
    d = (L - ng * gap) / n
    out, t = [], (gap if end_gap else 0)
    for _ in range(n):
        out.append(line(x1 + ux * t, y1 + uy * t, x1 + ux * (t + d), y1 + uy * (t + d)))
        t += d + gap
    return out


DASH_GAP = 3.0      # one dash gap for every dashed icon (keeps corner dash arms > 0.3, no stubs)


def dashed_rrect(x, y, w, h, r, n=1, gap=DASH_GAP):
    """Rounded rectangle as 4*(n+1) EQUAL dashes with EQUAL gaps: one dash centred on each
    corner arc and n per side. Dash length = perimeter / (4(n+1)) - gap."""
    q = math.pi * r / 2
    segs = []                       # (kind, length, data) clockwise from the top-left arc end
    for (ax, ay, bx, by), (cx, cy, a0) in zip(
            [(x + r, y, x + w - r, y), (x + w, y + r, x + w, y + h - r),
             (x + w - r, y + h, x + r, y + h), (x, y + h - r, x, y + r)],
            [(x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)]):
        segs.append(("L", math.hypot(bx - ax, by - ay), (ax, ay, bx, by)))
        segs.append(("A", q, (cx, cy, a0)))
    per = sum(L for _, L, _ in segs)
    N = 4 * (n + 1); step = per / N; dash = step - gap

    def pt(t):
        t %= per
        for kind, L, dd in segs:
            if t <= L + 1e-9:
                if kind == "L":
                    ax, ay, bx, by = dd; f = t / L if L else 0
                    return ax + (bx - ax) * f, ay + (by - ay) * f
                cx, cy, a0 = dd; a = math.radians(a0 + 90 * t / L)
                return cx + r * math.cos(a), cy + r * math.sin(a)
            t -= L

    def piece(t0, t1):
        # break points at segment joins inside (t0, t1)
        cuts, acc = [], 0
        for kind, L, dd in segs * 2:
            cuts.append((acc, kind, dd, L)); acc += L
        d = "M%.3f %.3f" % pt(t0); t = t0
        for c0, kind, dd, L in cuts:
            c1 = c0 + L
            if c1 <= t + 1e-9 or c0 >= t1 - 1e-9: continue
            e = min(c1, t1); x1, y1 = pt(e)
            d += ("L%.3f %.3f" % (x1, y1)) if kind == "L" else ("A%g %g 0 0 1 %.3f %.3f" % (r, r, x1, y1))
            t = e
        return P(d)

    first = per / 4 - q / 2         # centre of the top-right corner arc
    return [piece(first + k * step - dash / 2, first + k * step + dash / 2) for k in range(N)]


def dashed_circle(cx, cy, r, n=8, gap=DASH_GAP, a0=-90):
    """Circle of n equal arc dashes, centred on a0 + k*360/n."""
    gdeg = math.degrees(gap / r); step = 360 / n; half = (step - gdeg) / 2
    return [arc(cx, cy, r, a0 + k * step - half, a0 + k * step + half) for k in range(n)]


def smooth(d, n=4):
    """Split every cubic of a path into n pieces (keeps the shape; makes the filled
    stroke follow the curve more closely)."""
    out = []; cur = None
    for c, a in parse_d(d):
        if c == "M": out.append("M%s %s" % a); cur = a
        elif c == "L": out.append("L%s %s" % a); cur = a
        elif c == "C":
            p0, p1, p2, p3 = cur, a[0:2], a[2:4], a[4:6]
            def bz(t):
                u = 1 - t
                return tuple(u**3 * p0[i] + 3 * u * u * t * p1[i] + 3 * u * t * t * p2[i] + t**3 * p3[i] for i in (0, 1))
            def dz(t):
                u = 1 - t
                return tuple(3 * u * u * (p1[i] - p0[i]) + 6 * u * t * (p2[i] - p1[i]) + 3 * t * t * (p3[i] - p2[i]) for i in (0, 1))
            for k in range(n):
                t0, t1 = k / n, (k + 1) / n; h = (t1 - t0) / 3
                q0, q3 = bz(t0), bz(t1); d0, d1 = dz(t0), dz(t1)
                out.append("C%.3f %.3f %.3f %.3f %.3f %.3f" % (q0[0] + d0[0] * h, q0[1] + d0[1] * h,
                                                              q3[0] - d1[0] * h, q3[1] - d1[1] * h, q3[0], q3[1]))
            cur = p3
        elif c == "Z": out.append("Z")
        else: raise ValueError(c)
    return P("".join(out))


def knock_dot(x, y, r=1.0):
    """Dot of a FIXED radius r at every stroke width (dot() grows to r 1.4 at width 2, too big for a
    6-tall header). Outline: a solid disc (fill only). Filled: the same disc cut as a hole."""
    o = El(circ(x, y, r).d, '<circle cx="%g" cy="%g" r="%g" fill="currentColor" stroke="none"/>' % (x, y, r),
           closed=True).oo
    return [o, circ(x, y, r).h.fo]


def dbl_arrow(x1, y1, x2, y2, s=3):
    """Small double arrow (head legs 3, 45 deg: same small head as g_tech / k_dev)."""
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return [line(x1, y1, x2, y2), head(ang, x2, y2, s), head(ang + 180, x1, y1, s)]


# ---------------------------------------------------------------- windows & panels
@icon("app-window", C, "browser window application web page tab")
def _():
    # header 3..9: r1 dots keep 1 unit clear of the frame and divider at width 2 (dot() left 0.6)
    return [SQ().f] + _split_lines(ys=(9,)) + knock_dot(6.5, 6) + knock_dot(10, 6)


@icon("panel-top", C, "layout header top bar navbar section")
def _(): return [SQ().f] + _split_lines(ys=(9,))


@icon("panel-bottom", C, "layout footer bottom bar section")
def _(): return [SQ().f] + _split_lines(ys=(15,))


@icon("panel-right", C, "layout sidebar right drawer inspector")
def _(): return [SQ().f] + _split_lines(xs=(15,))


@icon("layout-template", C, "wireframe template page header content mockup")
def _():
    # same module grid as layout-grid / layout-dashboard (7.25 cells, 3.5 gap)
    return [rect(3, 3, 18, 7.25, 2).f, rect(3, 13.75, 7.25, 7.25, 2).f,
            line(13.75, 14, 21, 14), line(13.75, 17.25, 21, 17.25), line(13.75, 20.5, 18.25, 20.5)]


@icon("layout-list", C, "list view rows thumbnails media items")
def _():
    out = []
    for y in (3, 13.75):         # 7.25 cells, 3.5 gap (layout-grid); lines 3.25 apart, centred on the cell
        out += [rect(3, y, 7.25, 7.25, 2).f, line(13.75, y + 2, 21, y + 2), line(13.75, y + 5.25, 18.25, y + 5.25)]
    return out


# ---------------------------------------------------------------- align & distribute objects
def _align_top():
    return [line(3, 3, 21, 3), rect(5, 6.5, 5, 14.5, 1.5).f, rect(14, 6.5, 5, 8.5, 1.5).f]


@icon("align-objects-top", C, "align top edge objects layers design")
def _(): return _align_top()


@icon("align-objects-bottom", C, "align bottom edge objects layers design")
def _(): return flipy(_align_top())


def _align_mid():
    # same bars as _align_top (5 wide, 4 apart, r 1.5)
    return [line(2, 12, 5, 12), line(10, 12, 14, 12), line(19, 12, 22, 12),
            rect(5, 3, 5, 18, 1.5).f, rect(14, 7, 5, 10, 1.5).f]


@icon("align-objects-middle", C, "align vertical center middle objects design")
def _(): return _align_mid()


@icon("align-objects-center", C, "align horizontal center objects design")
def _(): return T(_align_mid(), rot=90)


def _distribute():
    return [line(3, 3, 3, 21), line(21, 3, 21, 21), rect(9.5, 6, 5, 12, 1.5).f]


@icon("distribute-horizontal", C, "distribute space evenly horizontal objects")
def _(): return _distribute()


@icon("distribute-vertical", C, "distribute space evenly vertical objects")
def _(): return T(_distribute(), rot=90)


# ---------------------------------------------------------------- components & blocks
def _diamond(cx, cy, d, r=1):
    return rpoly([(cx, cy - d), (cx + d, cy), (cx, cy + d), (cx - d, cy)], r)


@icon("component", C, "component symbol instance design system figma")
def _():
    o, d = 6.25, 3.75
    return [_diamond(12, 12 - o, d).f, _diamond(12 + o, 12, d).f,
            _diamond(12, 12 + o, d).f, _diamond(12 - o, 12, d).f]


@icon("blocks", C, "blocks modules building add-ons integrations")
def _():
    # cells = layout-grid (7.25, gap 3.5). Round 5: the diamond is a 7 x 7 r2 square (same r as the cells; was
    # 6.25 r1.5 = 26% less area, read as smaller) centred on its cell; its rounded tips reach 2.5 / 21.5 (optical
    # overshoot, like a circle beside squares) and stay exactly 3.0 from the neighbouring cells' edges
    return [rect(3, 3, 7.25, 7.25, 2).f, rect(3, 13.75, 7.25, 7.25, 2).f, rect(13.75, 13.75, 7.25, 7.25, 2).f,
            T(rect(13.875, 3.125, 7, 7, 2), rot=45, cx=17.375, cy=6.625).f]


# ---------------------------------------------------------------- vector tools
@icon("bezier-curve", C, "bezier curve vector path pen anchor handles node")
def _():
    # anchor = 4x4 r1 square (same node as vector-square); handle ends r2 circles.
    # Each curve ends ON the anchor's corner arc at its 45 deg point (11-0.7071, 6.5+0.7071) and
    # arrives along that corner's normal (last handle at 45 deg), so it meets the node squarely.
    k = 1 - math.sqrt(0.5)
    ex, ey = 10 + k, 7.5 - k
    return [smooth("M4 20.5C4 14.5 %.4f %.4f %.4f %.4f" % (ex - 3, ey + 3, ex, ey)),
            smooth("M20 20.5C20 14.5 %.4f %.4f %.4f %.4f" % (24 - ex + 3, ey + 3, 24 - ex, ey)),
            line(6, 5.5, 10, 5.5), line(14, 5.5, 18, 5.5),
            circ(4, 5.5, 2).f, circ(20, 5.5, 2).f, rect(10, 3.5, 4, 4, 1).f]


@icon("lasso", C, "lasso select selection freeform tool")
def _():
    # Horizontal selection loop with knot ring on lower-left and dangling rope tail.
    cx, cy, rx, ry = 12.0, 9.25, 9.25, 6.25
    kx, ky, kr = 7.1, 14.55, 2.25
    def ept(deg):
        r_ = math.radians(deg)
        return (cx + rx * math.cos(r_), cy + ry * math.sin(r_))
    def find_hit(a_in, a_out):
        lo, hi = a_in, a_out
        for _ in range(50):
            m = (lo + hi) / 2
            p = ept(m)
            if math.hypot(p[0] - kx, p[1] - ky) < kr: lo = m
            else: hi = m
        return (lo + hi) / 2
    ps, pe = ept(find_hit(122, 180)), ept(find_hit(122, 60))
    loop_d = "M%.3f %.3fA%g %g 0 1 1 %.3f %.3f" % (ps[0], ps[1], rx, ry, pe[0], pe[1])
    tail_d = "M%.3f %.3fC%.3f %.3f %.3f 21.5 %.3f 21.5" % (kx, ky + kr, kx, ky + kr + 2.5, kx + 1.6, kx + 3.9)
    return [P(loop_d), circ(kx, ky, kr).f, P(tail_d)]


@icon("vector-square", C, "vector shape anchor points nodes path edit")
def _():
    out = []
    for x, y in ((4.5, 4.5), (19.5, 4.5), (19.5, 19.5), (4.5, 19.5)):
        out.append(rect(x - 2, y - 2, 4, 4, 1).f)
    out += [line(6.5, 4.5, 17.5, 4.5), line(6.5, 19.5, 17.5, 19.5), line(4.5, 6.5, 4.5, 17.5), line(19.5, 6.5, 19.5, 17.5)]
    return out


@icon("pencil-ruler", C, "design tools draft sketch pencil ruler")
def _():
    # round 5: the pencil is now exactly the pack `pencil` (w6, same tip, one band, same -45 deg placement) so
    # the family matches; it was a thinner w5 pencil with two bands (busy). Ruler w5.5 (narrower than the
    # pencil for contrast), 21 long, running under it: its sides end exactly on the pencil's straight edges.
    # One tick per visible end, 2.5 long, 3 from the ruler end and 3 from the far side. Filled: ticks run out
    # through the edge and sit 1 further out so the strip between tick and pencil gap stays 1.5 at w2.
    rul = [P("M9.25 9V3A1.5 1.5 0 0 1 10.75 1.5h2.5A1.5 1.5 0 0 1 14.75 3V9").oo,
           P("M9.25 15V21A1.5 1.5 0 0 0 10.75 22.5h2.5A1.5 1.5 0 0 0 14.75 21V15").oo,
           rect(9.25, 1.5, 5.5, 21, 1.5).f.fo]
    for yo, yf in ((4.5, 3.5), (19.5, 20.5)):
        rul += [line(14.75, yo, 12.25, yo).oo, line(16.75, yf, 12.25, yf).k.fo]
    pen = [P("M0.75 12 5.75 9H20.5a3 3 0 0 1 0 6H5.75Z").F, line(16.5, 9, 16.5, 15).oo,
           line(16.5, 7.5, 16.5, 16.5).k.fo]
    return T(rul, rot=-45) + T(T(pen, rot=-45), -0.5, 0.5)


@icon("drafting-compass", C, "compass draw circle geometry drafting")
def _():
    # each leg starts exactly ON the head circle (was 0.015 inside), on its line to the foot
    hx, hy, hr = 12, 6.5, 2.75
    ux, uy = 10.6 - 5, 8.85 - 21; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    px, py = 5 - hx, 21 - hy; b = px * ux + py * uy
    t = -b - math.sqrt(b * b - (px * px + py * py - hr * hr))
    sx, sy = 5 + t * ux, 21 + t * uy
    return T([line(12, 2.25, 12, 3.75), circ(hx, hy, hr).f, dot(12, 6.5).k.fo,
              line(sx, sy, 5, 21), line(24 - sx, sy, 19, 21), arc(hx, hy, 10.5, 45, 135)], 0, 0.25)


# ---------------------------------------------------------------- selections
@icon("square-dashed", C, "selection marquee select area dashed box")
def _(): return dashed_rrect(3, 3, 18, 18, 3)


@icon("circle-dashed", C, "selection ellipse marquee dashed draft")
def _(): return dashed_circle(12, 12, 10)


@icon("group", C, "group objects selection combine layers")
def _():
    sq, ci = rect(6, 6, 7, 7, 1.5), circ(14.5, 14.5, 3.5)
    # frame listed last so the circle's filled-style gap never clips a dash at width 2
    return [_bool(po.PathOp.DIFFERENCE, sq, ci).oo, sq.f.fo, ci.F] + dashed_rrect(3, 3, 18, 18, 3)


@icon("ungroup", C, "ungroup separate objects selection split")
def _():
    # 9.5 squares r2.5: 4 corner dashes each, same dash length (8.43-gap) as square-dashed (8.36-gap)
    return dashed_rrect(2, 2, 9.5, 9.5, 2.5, n=0) + dashed_rrect(12.5, 12.5, 9.5, 9.5, 2.5, n=0)


# ---------------------------------------------------------------- transforms
def _flip():
    tri = [rpoly([(9, 4), (9, 20), (2, 20)], [1, 1.5, 1]).f, rpoly([(15, 4), (22, 20), (15, 20)], [1, 1, 1.5]).f]
    return tri + _seg_dashes(12, 2.25, 12, 21.75, 4, DASH_GAP, end_gap=False)


@icon("flip-horizontal", C, "mirror flip horizontal reflect")
def _(): return _flip()


@icon("flip-vertical", C, "mirror flip vertical reflect")
def _(): return T(_flip(), rot=90)


@icon("resize", C, "resize scale transform enlarge")
def _():
    return [P("M3 10V5.5A2.5 2.5 0 0 1 5.5 3h13A2.5 2.5 0 0 1 21 5.5v13a2.5 2.5 0 0 1-2.5 2.5H14"),
            rect(3, 14, 7, 7, 2).f, line(13, 11, 17.5, 6.5), pl(13.25, 6.5, 17.5, 6.5, 17.5, 10.75)]


@icon("dimensions", C, "dimensions size width height measure box")
def _():
    # box 12 at 9.75 so the head leg ends (2.12 off the arrow line) keep 3.1 from the box (was 1.9:
    # near-touch at 1.5/2); arrows still span the box edges exactly
    return [rect(9.75, 9.75, 12, 12, 2.5).f] + dbl_arrow(9.75, 4.5, 21.75, 4.5) + dbl_arrow(4.5, 9.75, 4.5, 21.75)


# ---------------------------------------------------------------- colour
@icon("blend", C, "blend mix overlap colors opacity")
def _():
    A, B = circ(8.5, 12, 6.5), circ(15.5, 12, 6.5)
    lens = _bool(po.PathOp.INTERSECTION, A, B)
    # filled: lens arcs stop 20 deg short of the tips; their round ends are then 3.3 apart, a solid
    # bridge >= 1.3 at width 2 (12 deg left a 0.1 hairline bridge between the two cut ends)
    t = math.degrees(math.acos(3.5 / 6.5))        # half-angle of the lens arcs (57.4)
    return [A.oo, B.oo, solid(lens).oo, _bool(po.PathOp.UNION, A, B).f.fo,
            arc(15.5, 12, 6.5, 180 - t + 20, 180 + t - 20).k.fo, arc(8.5, 12, 6.5, -t + 20, t - 20).k.fo]


@icon("contrast", C, "contrast half tone brightness display")
def _():
    return [CI().f, solid(P("M12 5.5A6.5 6.5 0 0 1 12 18.5Z")).oo, P("M12 5.5A6.5 6.5 0 0 0 12 18.5Z").h.fo]


@icon("sun-moon", C, "dark mode light theme toggle appearance")
def _():
    # disc r4.5 and rays (gap 3, length 2.25) exactly as i_places `sun`; rays on the light half only.
    # Shifted right 1 so the solid dark half balances the rays (ink mass ~centred).
    out = [circ(13, 12, 4.5), solid(P("M13 7.5A4.5 4.5 0 0 1 13 16.5Z"))]
    for a in (90, 135, 180, 225, 270):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        out.append(line(13 + 7.5 * c, 12 + 7.5 * s, 13 + 9.75 * c, 12 + 9.75 * s))
    return out


def _cards():
    pv = (6.5, 17.5)
    card = lambda a: T(rect(3, 3, 7, 18, 2), rot=a, cx=pv[0], cy=pv[1])
    return card(0), card(45), card(90)


@icon("swatch-book", C, "swatches colors palette samples fan")
def _():
    c1, c2, c3 = _cards()
    clip = rect(10, 0, 14, 24)
    c2 = _bool(po.PathOp.INTERSECTION, c2, clip); c3 = _bool(po.PathOp.INTERSECTION, c3, clip)
    v2 = _bool(po.PathOp.DIFFERENCE, c2, c1)
    v3 = _bool(po.PathOp.DIFFERENCE, _bool(po.PathOp.DIFFERENCE, c3, c2), c1)
    yb, xb = 9, 15
    bands = pl(3, yb, 10, yb, xb, 14, xb, 21)
    return [v3.oo, v2.oo, c3.f.fo, c2.F.R.fo, c1.F.R, bands.oo, line(4.75, yb, 8.25, yb).k.fo, dot(6.5, 17.5).k]


@icon("paint-roller", C, "paint roller wall color decorate")
def _():
    return [rect(3, 3, 14.5, 6, 2).f, rpoly([(17.5, 6), (21, 6), (21, 12), (12, 12), (12, 14)], 1.5, closed=False),
            rect(10, 14, 4, 7, 1.5).f]


@icon("spray-can", C, "spray paint graffiti aerosol color")
def _():
    # nozzle tip 3.5 from the first spray dot (dots grow to r1.4: 3 left 0.6 white at width 2)
    out = [rect(6.25, 4.5, 4, 4, 1).f, rect(3, 8.5, 10.5, 12.5, 2.5).f, line(10.25, 6.5, 11.75, 6.5)]
    out += _split_lines(ys=(13.5,), x0=3, x1=13.5, inset=1.75)
    out += [dot(15.25, 6.5), dot(18.25, 3.5), dot(18.25, 9.5), dot(21.25, 6.5)]
    return T(out, -0.25, 0)                     # re-centre (bbox +0.25 after the dots moved)


# ---------------------------------------------------------------- typography
@icon("case-sensitive", C, "case sensitive match letters Aa text font")
def _():
    # cap height 15 (4.5..19.5) like type/heading/bold; x-height 7
    xb = 2.5 + 5 * (19.5 - 14) / 15          # crossbar ends exactly on the legs (4.3333)
    return [pl(2.5, 19.5, 7.5, 4.5, 12.5, 19.5), line(xb, 14, 15 - xb, 14),
            circ(18, 16, 3.5), line(21.5, 12.5, 21.5, 19.5)]


@icon("letter-spacing", C, "letter spacing tracking kerning text width")
def _():
    return [pl(7.5, 13, 12, 2.5, 16.5, 13), line(9, 9.5, 15, 9.5),
            line(3, 16.5, 3, 21.5), line(21, 16.5, 21, 21.5)] + dbl_arrow(6, 19, 18, 19)


@icon("line-height", C, "line height leading spacing text paragraph")
def _():
    return [line(3, 3, 8, 3), line(3, 21, 8, 21)] + dbl_arrow(5.5, 6, 5.5, 18) + \
        [line(12, 6.5, 21, 6.5), line(12, 12, 21, 12), line(12, 17.5, 17.5, 17.5)]


@icon("line-weight", C, "stroke width thickness line weight border")
def _():
    # thin / medium / thick with equal ink gaps at every weight, centred
    return [line(3, 4.5, 21, 4.5), solid(rect(3, 9.5, 18, 1.5, 0.75)), solid(rect(3, 16, 18, 3.5, 1.75))]


# ---------------------------------------------------------------- form controls & components
@icon("text-input", C, "input field text box form type cursor")
def _():
    return [rect(2, 6, 20, 12, 2.5).f, line(6, 12, 9.5, 12).k, line(12.5, 9, 12.5, 15).k]


@icon("dropdown", C, "select dropdown combobox menu field chevron")
def _():
    return [rect(2, 6, 20, 12, 2.5).f, line(6, 12, 11, 12).k, pl(14, 11, 16, 13, 18, 11).k]


@icon("accordion", C, "accordion collapse expand sections faq")
def _():
    return [line(3, 4, 14, 4), pl(17, 3, 19, 5, 21, 3),
            rect(3, 8, 18, 8, 2).f, line(6.5, 12, 14, 12).k,
            line(3, 20, 14, 20), pl(17, 19, 19, 21, 21, 19)]


@icon("tabs", C, "tabs tabbed navigation browser panes")
def _():
    # Sleek modern browser/UI tab bar: proportional 4.5-unit tabs sitting flush side-by-side (not overly tall)
    # Active left tab flows seamlessly into main panel (solid in filled); inactive right tab stays crisp hollow
    active = rpoly([(2.5, 20.5), (2.5, 3.5), (11.5, 3.5), (11.5, 8.0), (21.5, 8.0), (21.5, 20.5)],
                   [2.5, 2.5, 1.75, 1.0, 0, 2.5])
    inactive = P("M11.5 3.5H19A2.5 2.5 0 0 1 21.5 6V8.0")
    return [active.f, inactive]


@icon("modal", C, "modal dialog popup overlay lightbox window")
def _():
    return [SQ().f, rect(6.5, 8, 11, 8, 2).k, line(9.5, 12, 14.5, 12).k]


@icon("carousel", C, "carousel slider gallery slideshow cards")
def _():
    return [rect(7, 3, 10, 14, 2).f,
            rpoly([(4, 6), (2, 6), (2, 14), (4, 14)], 1.5, closed=False),
            rpoly([(20, 6), (22, 6), (22, 14), (20, 14)], 1.5, closed=False),
            dot(7.5, 20.5), line(11, 20.5, 13, 20.5), dot(16.5, 20.5)]


@icon("progress", C, "progress bar loading percent status")
def _():
    return [rect(2, 8, 20, 8, 4).f, solid(P("M6 11h6v2H6a1 1 0 0 1 0-2Z")).oo,
            P("M12 10h6a2 2 0 0 1 0 4h-6Z").h.fo]


@icon("sitemap", C, "sitemap hierarchy pages structure navigation org")
def _():
    # round 5: four identical pages 7 x 5.5 r1.5 (the three 4.5-wide children were smaller than the root and
    # their counters clogged at 16 px), so two children, 4 apart, mirrored about x 12. Trunk ends exactly on the
    # bus centerline (T-join), drops end on the boxes' straight top edges, bus corners r1.5.
    return [rect(8.5, 2.5, 7, 5.5, 1.5).f, line(12, 8, 12, 12),
            rpoly([(6.5, 16), (6.5, 12), (17.5, 12), (17.5, 16)], 1.5, closed=False),
            rect(3, 16, 7, 5.5, 1.5).f, rect(14, 16, 7, 5.5, 1.5).f]


@icon("breakpoints", C, "breakpoints responsive widths viewport screen sizes media query")
def _():
    out = []
    for y, x0, x1 in ((5, 2.5, 21.5), (12, 5.5, 18.5), (19, 8, 16)):
        out += dbl_arrow(x0, y, x1, y)
    return out


def _spacing():
    # bars 3.25 wide (outline slot 1.25 clear at width 2) so the arrow can be 7.5 long: its two heads'
    # leg ends are then 3.26 apart (7 left 2.76: near-touch at 2); tips 3 from the bars
    return [rect(2, 5, 3.25, 14, 1.625).f, rect(18.75, 5, 3.25, 14, 1.625).f] + dbl_arrow(8.25, 12, 15.75, 12)


@icon("spacing-horizontal", C, "spacing gap padding margin horizontal")
def _(): return _spacing()


@icon("spacing-vertical", C, "spacing gap padding margin vertical")
def _(): return T(_spacing(), rot=90)


@icon("radius", C, "corner radius rounded border round")
def _():
    # round 5: the loose corner dot read as a stray mark. Now the concept is explicit: a rounded corner plus its
    # radius, a line from the arc's centre (13,13) that ends exactly on the arc at 45 deg, with a centre dot
    c, R = 13, 9.5
    e = c - R * math.sqrt(0.5)
    return [P("M3.5 21V13A9.5 9.5 0 0 1 13 3.5H21"), line(e, e, c, c), dot(c, c)]


# ---------------------------------------------------------------- boolean operations
BA = lambda: rect(3, 3, 12.5, 12.5, 2.5)
BB = lambda: rect(8.5, 8.5, 12.5, 12.5, 2.5)


@icon("union", C, "boolean union combine merge shapes")
def _(): return [_bool(po.PathOp.UNION, BA(), BB()).f]


@icon("subtract", C, "boolean subtract minus front shapes")
def _(): return [BB(), solid(_bool(po.PathOp.DIFFERENCE, BA(), BB()))]


@icon("intersect", C, "boolean intersect overlap shapes")
def _(): return [BA(), BB(), solid(_bool(po.PathOp.INTERSECTION, BA(), BB()))]


@icon("exclude", C, "boolean exclude difference xor shapes")
def _(): return [solid(_bool(po.PathOp.XOR, BA(), BB()))]


@icon("diamond", C, "diamond rhombus shape gem")
def _(): return [rpoly([(12, 2), (22, 12), (12, 22), (2, 12)], 2.5).f]



