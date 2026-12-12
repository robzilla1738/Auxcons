from kit import *
from icons._shared import *
from icons.i_places import crescent_d
import math
import pathops as po
C = "Design & UI"

# ---------------------------------------------------------------- local helpers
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
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    ng = n + 1 if end_gap else n - 1
    d = (L - ng * gap) / n
    out, t = [], (gap if end_gap else 0)
    for _ in range(n):
        out.append(line(x1 + ux * t, y1 + uy * t, x1 + ux * (t + d), y1 + uy * (t + d)))
        t += d + gap
    return out

DASH_GAP = 3.0

def dashed_rrect(x, y, w, h, r, n=1, gap=DASH_GAP):
    q = math.pi * r / 2
    segs = []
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

    first = per / 4 - q / 2
    return [piece(first + k * step - dash / 2, first + k * step + dash / 2) for k in range(N)]

def dashed_circle(cx, cy, r, n=8, gap=DASH_GAP, a0=-90):
    gdeg = math.degrees(gap / r); step = 360 / n; half = (step - gdeg) / 2
    return [arc(cx, cy, r, a0 + k * step - half, a0 + k * step + half) for k in range(n)]

def smooth(d, n=4):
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
    o = El(circ(x, y, r).d, '<circle cx="%g" cy="%g" r="%g" fill="currentColor" stroke="none"/>' % (x, y, r),
           closed=True).oo
    return [o, circ(x, y, r).h.fo]

def dbl_arrow(x1, y1, x2, y2, s=4.0):
    L = math.hypot(x2 - x1, y2 - y1)
    s_eff = min(s, max(3.0, (L - 3.25) / math.sqrt(2)))
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return [line(x1, y1, x2, y2), head(ang, x2, y2, s_eff), head(ang + 180, x1, y1, s_eff)]

# ---------------------------------------------------------------- windows & panels
@icon("app-window", C, "browser window application web page tab")
def _():
    out = [SQ().f] + _split_lines(ys=(10.5,))
    for x in (6.75, 11.25, 15.75):
        out += knock_dot(x, 6.75, 1.15)
    return out

@icon("panel-top", C, "layout header top bar navbar section")
def _(): return [SQ().f] + _split_lines(ys=(9,))

@icon("panel-bottom", C, "layout footer bottom bar section")
def _(): return [SQ().f] + _split_lines(ys=(15,))

@icon("panel-right", C, "layout sidebar right drawer inspector")
def _(): return [SQ().f] + _split_lines(xs=(15,))

@icon("layout-template", C, "wireframe template page header content mockup")
def _():
    return [rect(3, 3, 18, 7.25, 2.5).f, rect(3, 13.75, 7.25, 7.25, 2.5).f,
            line(13.75, 14, 21, 14), line(13.75, 17.25, 21, 17.25), line(13.75, 20.5, 18.25, 20.5)]

@icon("layout-list", C, "list view rows thumbnails media items")
def _():
    out = []
    for y in (3, 13.75):
        out += [rect(3, y, 7.25, 7.25, 2.5).f, line(13.75, y + 2, 21, y + 2), line(13.75, y + 5.25, 18.25, y + 5.25)]
    return out

# ---------------------------------------------------------------- align & distribute objects
def _align_top():
    return [line(3, 3, 21, 3), rect(5, 6.5, 5, 14.5, 1.75).f, rect(14, 6.5, 5, 8.5, 1.75).f]

@icon("align-objects-top", C, "align top edge objects layers design")
def _(): return _align_top()

@icon("align-objects-bottom", C, "align bottom edge objects layers design")
def _(): return flipy(_align_top())

def _align_mid():
    return [line(2, 12, 5, 12), line(10, 12, 14, 12), line(19, 12, 22, 12),
            rect(5, 3, 5, 18, 1.75).f, rect(14, 7, 5, 10, 1.75).f]

@icon("align-objects-middle", C, "align vertical center middle objects design")
def _(): return _align_mid()

@icon("align-objects-center", C, "align horizontal center objects design")
def _(): return T(_align_mid(), rot=90)

def _distribute():
    return [line(3, 3, 3, 21), line(21, 3, 21, 21), rect(9.5, 6, 5, 12, 1.75).f]

@icon("distribute-horizontal", C, "distribute space evenly horizontal objects")
def _(): return _distribute()

@icon("distribute-vertical", C, "distribute space evenly vertical objects")
def _(): return T(_distribute(), rot=90)

# ---------------------------------------------------------------- components & blocks
def _diamond(cx, cy, d, r=1.1):
    return rpoly([(cx, cy - d), (cx + d, cy), (cx, cy + d), (cx - d, cy)], r)

@icon("component", C, "component symbol instance design system figma")
def _():
    o, d = 6.25, 3.75
    return [_diamond(12, 12 - o, d).f, _diamond(12 + o, 12, d).f,
            _diamond(12, 12 + o, d).f, _diamond(12 - o, 12, d).f]

@icon("blocks", C, "blocks modules building add-ons integrations")
def _():
    return [rect(3, 3, 7, 7, 2.5).f, rect(3, 14, 7, 7, 2.5).f, rect(14, 14, 7, 7, 2.5).f,
            T(rect(14.5, 3, 6.5, 6.5, 1.25), rot=45, cx=17.75, cy=6.25).f]

# ---------------------------------------------------------------- vector tools
@icon("bezier-curve", C, "bezier curve vector path pen anchor handles node")
def _():
    k = 1.25 * (1 - math.sqrt(0.5))
    ex, ey = 10 + k, 7.5 - k
    return [smooth("M4 20.5C4 14.5 %.4f %.4f %.4f %.4f" % (ex - 3, ey + 3, ex, ey)),
            smooth("M20 20.5C20 14.5 %.4f %.4f %.4f %.4f" % (24 - ex + 3, ey + 3, 24 - ex, ey)),
            line(6, 5.5, 10, 5.5), line(14, 5.5, 18, 5.5),
            circ(4, 5.5, 2).f, circ(20, 5.5, 2).f, rect(10, 3.5, 4, 4, 1.25).f]

@icon("lasso", C, "lasso select selection freeform tool")
def _():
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
        out.append(rect(x - 2, y - 2, 4, 4, 1.25).f)
    out += [line(6.5, 4.5, 17.5, 4.5), line(6.5, 19.5, 17.5, 19.5), line(4.5, 6.5, 4.5, 17.5), line(19.5, 6.5, 19.5, 17.5)]
    return out

@icon("pencil-ruler", C, "design tools draft sketch pencil ruler")
def _():
    rul = [P("M9.25 9V3A1.5 1.5 0 0 1 10.75 1.5h2.5A1.5 1.5 0 0 1 14.75 3V9").oo,
           P("M9.25 15V21A1.5 1.5 0 0 0 10.75 22.5h2.5A1.5 1.5 0 0 0 14.75 21V15").oo,
           rect(9.25, 1.5, 5.5, 21, 1.5).f.fo]
    for yo, yf in ((4.5, 3.5), (19.5, 20.5)):
        rul += [line(14.75, yo, 12.25, yo).oo, line(16.75, yf, 12.25, yf).k.fo]
    return T(rul, rot=-45) + T(T(pack_pencil(role="F"), rot=-45), -0.5, 0.5)

@icon("drafting-compass", C, "compass draw circle geometry drafting")
def _():
    hx, hy, hr = 12, 6.5, 2.75
    ux, uy = 10.6 - 5, 8.85 - 21; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
    px, py = 5 - hx, 21 - hy; b = px * ux + py * uy
    t = -b - math.sqrt(b * b - (px * px + py * py - hr * hr))
    sx, sy = 5 + t * ux, 21 + t * uy
    return T([line(12, 2.25, 12, 3.75), circ(hx, hy, hr).f, dot(12, 6.5).k.fo,
              line(sx, sy, 5, 21), line(24 - sx, sy, 19, 21), arc(hx, hy, 10.5, 45, 135)], 0, 0.25)

# ---------------------------------------------------------------- selections
@icon("square-dashed", C, "selection marquee select area dashed box")
def _(): return dashed_rrect(3, 3, 18, 18, 4.0)

@icon("circle-dashed", C, "selection ellipse marquee dashed draft")
def _(): return dashed_circle(12, 12, 10)

@icon("group", C, "group objects selection combine layers")
def _():
    sq, ci = rect(6, 6, 7, 7, 1.75), circ(14.5, 14.5, 3.5)
    return [_bool(po.PathOp.DIFFERENCE, sq, ci).oo, sq.f.fo, ci.F] + dashed_rrect(2, 2, 20, 20, 3.5, n=0, gap=4)

@icon("ungroup", C, "ungroup separate objects selection split")
def _():
    return [P("M2 10.5V5.5A3.5 3.5 0 0 1 5.5 2H10.5"), rect(5.5, 5.5, 5.75, 5.75, 1.5).f,
            P("M22 13.5V18.5A3.5 3.5 0 0 1 18.5 22H13.5"), circ(15.75, 15.75, 3).f]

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
    return [P("M3 9.75V6.5A3.5 3.5 0 0 1 6.5 3h11A3.5 3.5 0 0 1 21 6.5v11a3.5 3.5 0 0 1-3.5 3.5H14.25"),
            rect(3, 14, 7, 7, 2.25).f, line(12.5, 11.5, 17.5, 6.5), pl(12.25, 6.5, 17.5, 6.5, 17.5, 11.75)]

@icon("dimensions", C, "dimensions size width height measure box")
def _():
    return [rect(10.5, 10.5, 11.25, 11.25, 3.0).f] + dbl_arrow(10.5, 4.75, 21.5, 4.75, 3.85) + dbl_arrow(4.75, 10.5, 4.75, 21.5, 3.85)

# ---------------------------------------------------------------- colour
@icon("blend", C, "blend mix overlap colors opacity")
def _():
    A, B = circ(8.5, 12, 6.5), circ(15.5, 12, 6.5)
    lens = _bool(po.PathOp.INTERSECTION, A, B)
    t = math.degrees(math.acos(3.5 / 6.5))
    return [A.oo, B.oo, solid(lens).oo, _bool(po.PathOp.UNION, A, B).f.fo,
            arc(15.5, 12, 6.5, 180 - t + 20, 180 + t - 20).k.fo, arc(8.5, 12, 6.5, -t + 20, t - 20).k.fo]

@icon("contrast", C, "contrast half tone brightness display")
def _():
    return [CI().f, solid(P("M12 5.5A6.5 6.5 0 0 1 12 18.5Z")).oo, P("M12 5.5A6.5 6.5 0 0 0 12 18.5Z").h.fo]

@icon("sun-moon", C, "dark mode light theme toggle appearance")
def _():
    # Centered plump crescent moon crowned by 8 symmetric sun rays (harmonized with sun & moon)
    md, _, _ = crescent_d(12.25, 12, 4.85, 15.65, 9.5, 3.85)
    out = [P(md).f]
    for i in range(8):
        a = math.radians(i * 45)
        out.append(line(12 + 7.75 * math.cos(a), 12 + 7.75 * math.sin(a),
                        12 + 9.5 * math.cos(a), 12 + 9.5 * math.sin(a)))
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
    return [rect(3, 3, 14.5, 6, 2.25).f, rpoly([(17.5, 6), (21, 6), (21, 12), (12, 12), (12, 14)], 1.5, closed=False),
            rect(10, 14, 4, 7, 1.75).f]

@icon("spray-can", C, "spray paint graffiti aerosol color")
def _():
    out = [rect(6.25, 4.5, 4, 4, 1.25).f, rect(3, 8.5, 10.5, 12.5, 2.75).f, line(10.25, 6.5, 11.75, 6.5)]
    out += _split_lines(ys=(13.5,), x0=3, x1=13.5, inset=1.75)
    out += [dot(15.25, 6.5), dot(18.25, 3.5), dot(18.25, 9.5), dot(21.25, 6.5)]
    return T(out, -0.25, 0)

# ---------------------------------------------------------------- typography
@icon("case-sensitive", C, "case sensitive match letters Aa text font")
def _():
    return [pl(2.5, 19, 7, 4, 11.5, 19), line(4, 14, 10, 14),
            circ(18, 15.5, 3.5), line(21.5, 12, 21.5, 19)]

@icon("letter-spacing", C, "letter spacing tracking kerning text width")
def _():
    return [pl(7.5, 12.5, 12, 2.5, 16.5, 12.5), line(8.85, 9.5, 15.15, 9.5),
            line(3, 15.5, 3, 20.5), line(21, 15.5, 21, 20.5)] + dbl_arrow(6.25, 18, 17.75, 18, 3.75)

@icon("line-height", C, "line height leading spacing text paragraph")
def _():
    return [line(2.75, 2.75, 8.25, 2.75), line(2.75, 21.25, 8.25, 21.25)] + dbl_arrow(5.5, 6, 5.5, 18, 3.85) + \
        [line(12, 6.5, 22, 6.5), line(12, 12, 22, 12), line(12, 17.5, 18.5, 17.5)]

@icon("line-weight", C, "stroke width thickness line weight border")
def _():
    return [line(3, 4.5, 21, 4.5), solid(rect(3, 10, 18, 1.5, 0.75)), solid(rect(3, 16, 18, 3.5, 1.75))]

# ---------------------------------------------------------------- form controls & components
@icon("text-input", C, "input field text box form type cursor")
def _():
    return [rect(2, 6, 20, 12, 3.25).f, line(6, 12, 11, 12).k, line(15, 9, 15, 15).k]

@icon("dropdown", C, "select dropdown combobox menu field chevron")
def _():
    return [rect(2, 6, 20, 12, 3.25).f, line(6, 12, 11, 12).k, pl(14, 11, 16, 13, 18, 11).k]

@icon("accordion", C, "accordion collapse expand sections faq")
def _():
    return [line(3, 4, 14, 4), pl(17, 3, 19, 5, 21, 3),
            rect(3, 8, 18, 8, 2.5).f, line(6.5, 12, 17.5, 12).k,
            line(3, 20, 14, 20), pl(17, 19, 19, 21, 21, 19)]

@icon("tabs", C, "tabs tabbed navigation browser panes")
def _():
    return [rect(2.5, 3.5, 19, 17, 3.25).f,
            P("M11.5 3.5V7a1.5 1.5 0 0 0 1.5 1.5H21.5").oo,
            P("M11.5 5.25V7a1.5 1.5 0 0 0 1.5 1.5H19.75V6.75a1.5 1.5 0 0 0-1.5-1.5Z").h.fo]

@icon("modal", C, "modal dialog popup overlay lightbox window")
def _():
    return [SQ().f, rect(6.5, 8, 11, 8, 2.25).k, line(9.5, 12, 14.5, 12).k]

@icon("carousel", C, "carousel slider gallery slideshow cards")
def _():
    return [rect(7, 3, 10, 14, 2.5).f,
            rpoly([(4, 6), (2, 6), (2, 14), (4, 14)], 2.0, closed=False),
            rpoly([(20, 6), (22, 6), (22, 14), (20, 14)], 2.0, closed=False),
            dot(7.5, 20.5), line(11, 20.5, 13, 20.5), dot(16.5, 20.5)]

@icon("progress", C, "progress bar loading percent status")
def _():
    return [rect(2, 8, 20, 8, 4).f, solid(P("M6 11h6v2H6a1 1 0 0 1 0-2Z")).oo,
            P("M12 10h6a2 2 0 0 1 0 4h-6Z").h.fo]

@icon("sitemap", C, "sitemap hierarchy pages structure navigation org")
def _():
    return [rect(8.5, 2.5, 7, 5.5, 1.75).f, line(12, 8, 12, 12),
            rpoly([(6.5, 16), (6.5, 12), (17.5, 12), (17.5, 16)], 1.75, closed=False),
            rect(3, 16, 7, 5.5, 1.75).f, rect(14, 16, 7, 5.5, 1.75).f]

@icon("breakpoints", C, "breakpoints responsive widths viewport screen sizes media query")
def _():
    out = []
    for y, x0, x1 in ((4.5, 2.5, 21.5), (12, 5, 19), (19.5, 6.75, 17.25)):
        out += dbl_arrow(x0, y, x1, y, 3.1)
    return out

def _spacing():
    return [rect(2, 5, 3.0, 14, 1.5).f, rect(19, 5, 3.0, 14, 1.5).f] + dbl_arrow(8, 12, 16, 12, 3.4)

@icon("spacing-horizontal", C, "spacing gap padding margin horizontal")
def _(): return _spacing()

@icon("spacing-vertical", C, "spacing gap padding margin vertical")
def _(): return T(_spacing(), rot=90)

@icon("radius", C, "corner radius rounded border round")
def _():
    start = 15 - 11 * math.sqrt(0.5)
    end = 15 - 2 * math.sqrt(0.5)
    return [P("M4 21V15A11 11 0 0 1 15 4H21"), line(start, start, end, end), circ(15, 15, 2).f]

# ---------------------------------------------------------------- boolean operations
BA = lambda: rect(3, 3, 12.5, 12.5, 3.0)
BB = lambda: rect(8.5, 8.5, 12.5, 12.5, 3.0)

@icon("union", C, "boolean union combine merge shapes")
def _(): return [_bool(po.PathOp.UNION, BA(), BB()).f]

@icon("subtract", C, "boolean subtract minus front shapes")
def _(): return [BB(), solid(_bool(po.PathOp.DIFFERENCE, BA(), BB()))]

@icon("intersect", C, "boolean intersect overlap shapes")
def _(): return [BA(), BB(), solid(_bool(po.PathOp.INTERSECTION, BA(), BB()))]

@icon("exclude", C, "boolean exclude difference xor shapes")
def _(): return [solid(_bool(po.PathOp.XOR, BA(), BB()))]

@icon("diamond", C, "diamond rhombus shape gem")
def _(): return [rpoly([(12, 2), (22, 12), (12, 22), (2, 12)], 3.0).f]
