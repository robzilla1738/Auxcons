from kit import *
from icons._shared import *
import math
import pathops as po
C = "Development"

# ================================================================ local helpers
def solid(el):
    """Shape drawn solid in BOTH styles (outline renders fill + stroke)."""
    el = el.f
    el._svg = '<path d="%s" fill="currentColor"/>' % el.d
    return el

def bigdot(x, y, r=1.0):
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % tuple("%g" % v for v in (x, y, r))
    return e

def sym(els):
    """Elements plus their mirror about x=12."""
    return list(els) + flipx(list(els))

def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def shape_op(a, b, op=po.PathOp.DIFFERENCE):
    """Boolean of two closed elements -> closed element."""
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def F(*marks):
    """Document + marks knocked out of the body in the filled style."""
    return doc() + [m.k for m in marks]

def D(*marks):
    """Folder + marks knocked out of the body in the filled style."""
    return folder() + [m.k for m in marks]

MX, MY = 12, 14.5      # document mark centre (safe x 8..16, y 10..18)
FX, FY = 12, 13.5      # folder mark centre (safe x 8..16, y 10..17)

def chevs(cx, cy, h, gap):
    """< > pair: arms of height h (45 deg legs), inner tips gap apart."""
    a = h / 2
    lx = cx - gap / 2
    return [pl(lx, cy - a, lx - a, cy, lx, cy + a), pl(2 * cx - lx, cy - a, 2 * cx - lx + a, cy, 2 * cx - lx, cy + a)]

def brace(xo, xi, y0, y1, r=1.25):
    """Left curly brace: outer (point) x = xo, inner (ends) x = xi, from y0 to y1."""
    ym = (y0 + y1) / 2
    w = xi - xo
    return P("M{xi} {y0}h-{a}a{r} {r} 0 0 0-{r} {r}V{u}a{r} {r} 0 0 1-{r} {r}a{r} {r} 0 0 1 {r} {r}V{v}"
             "a{r} {r} 0 0 0 {r} {r}h{a}".format(xi=fmt(xi), y0=fmt(y0), a=fmt(w - 2 * r), r=fmt(r),
                                                 u=fmt(ym - r), v=fmt(y1 - r)))

def fmt(v):
    v = round(v, 3)
    return str(int(v)) if v == int(v) else ("%.3f" % v).rstrip("0").rstrip(".")

def ray_circle(p, a, c, r):
    """First point where the ray from p at angle a (deg) meets the circle (c, r)."""
    dx, dy = math.cos(math.radians(a)), math.sin(math.radians(a))
    px, py = p[0] - c[0], p[1] - c[1]
    b = px * dx + py * dy; q = px * px + py * py - r * r
    t = -b + math.sqrt(b * b - q) if q < 0 else -b - math.sqrt(b * b - q)
    return (p[0] + t * dx, p[1] + t * dy)

def bez(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p; u = 1 - t
    return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)

def bez_head(p, c, R):
    """Part of cubic p from its start to where it is first R away from point c (exact de Casteljau split)."""
    f = lambda t: math.hypot(bez(p, t)[0] - c[0], bez(p, t)[1] - c[1]) - R
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        if (f(m) > 0) == (f(lo) > 0): lo = m
        else: hi = m
    t = (lo + hi) / 2
    L = lambda a, b: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    a, b, cc = L(p[0], p[1]), L(p[1], p[2]), L(p[2], p[3]); d, e = L(a, b), L(b, cc)
    return [p[0], a, d, L(d, e)]

def cubic_d(p, move=True):
    return ("M%s %s" % (fmt(p[0][0]), fmt(p[0][1])) if move else "") + "C" + " ".join(
        "%s %s" % (fmt(x), fmt(y)) for x, y in p[1:])

# ---------------------------------------------------------------- git (same as g_tech)
GR = 3
def node(x, y): return circ(x, y, GR).f

# ---------------------------------------------------------------- small cog
def gear_pts(cx, cy, R, r, teeth=6, tip=13, root=19):
    pts = []
    step = 360 / teeth
    for i in range(teeth):
        a = -90 + i * step
        for ang, rad in ((a - root, r), (a - tip, R), (a + tip, R), (a + root, r)):
            pts.append(_pt(cx, cy, rad, ang))
    return pts

def cog(cx, cy, R=4, r=2.75, teeth=6, tip=13, root=16):
    n = teeth
    return rpoly(gear_pts(cx, cy, R, r, n, tip, root), [0.4, 0.3, 0.3, 0.4] * n)

COG = (17.75, 17.75)
def cog_mod(cx=None, cy=None):
    """Cog modifier at the bottom-right with a crisp center hole in BOTH outline and filled."""
    x, y = COG if cx is None else (cx, cy)
    d_o = circ(x, y, 0.9)
    d_o._svg = '<circle cx="%g" cy="%g" r="0.95" fill="currentColor" stroke="none"/>' % (x, y)
    return [cog(x, y).f, d_o.oo, dot(x, y).k.fo]

# ================================================================ code & terminal
@icon("terminal-square", C, "console shell command prompt cli square")
def _():
    return [rect(3, 3, 18, 18, 3).f, pl(7, 9, 10, 12, 7, 15).k, line(12.5, 15, 17, 15).k]

@icon("code-xml", C, "html xml markup tag source programming slash")
def _():
    return chevs(12, 12, 9, 10) + [line(13.75, 4, 10.25, 20)]

@icon("brackets", C, "square brackets array list code")
def _():
    b = P("M9 3.5H7a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h2")
    return [b, flipx(b)]

@icon("parentheses", C, "round brackets parens code expression")
def _():
    p = P("M9 3.5C6.25 5.75 4.75 8.75 4.75 12s1.5 6.25 4.25 8.5")
    return [p, flipx(p)]

@icon("variable", C, "var x parameter math code placeholder")
def _():
    p = P("M6.5 3.5C4.25 5.75 3 8.75 3 12s1.25 6.25 3.5 8.5")
    return [p, flipx(p), line(9, 8.5, 15, 15.5), line(15, 8.5, 9, 15.5)]

@icon("function", C, "fx formula method lambda math code")
def _():
    f = rpoly([(17, 6.75), (14.5, 6.75), (11, 17.25), (8.5, 17.25)], 2.25, closed=False)
    return [rect(3, 3, 18, 18, 3).f, f.k, line(10, 11.5, 15.75, 11.5).k]

@icon("regex", C, "regular expression pattern match wildcard asterisk")
def _():
    cx, cy, a = 15.75, 8.75, 5.5
    dx, dy = a * math.cos(math.radians(30)), a * math.sin(math.radians(30))
    return [line(cx, cy - a, cx, cy + a), line(cx - dx, cy - dy, cx + dx, cy + dy),
            line(cx - dx, cy + dy, cx + dx, cy - dy), solid(rect(3.5, 15.25, 5.5, 5.5, 1.75))]

@icon("square-slash", C, "command palette search shortcut slash key")
def _():
    return [rect(3, 3, 18, 18, 3).f, line(14.25, 7.5, 9.75, 16.5).k]

@icon("search-code", C, "find code source lookup magnifier")
def _():
    hx, hy = _pt(10.5, 10.5, 7.5, 45)          # handle starts exactly on the ring
    return [circ(10.5, 10.5, 7.5).f, line(hx, hy, 21, 21)] + [c.k for c in chevs(10.5, 10.5, 4.5, 3.5)]

@icon("replace", C, "find and replace swap substitute exchange")
def _():
    out = [rect(3, 3, 7.5, 7.5, 2).f, rect(13.5, 13.5, 7.5, 7.5, 2).f]
    # arcs end 3.1 clear of both tiles (tips used to sit 1.5 from the target tile and touched it at w2)
    out += arc_arrow(12, 12, 8, -79, -11, 2.75) + arc_arrow(12, 12, 8, 101, 169, 2.75)
    return out

@icon("diff", C, "compare changes plus minus patch")
def _():
    return [line(12, 3.5, 12, 14.5), line(6.5, 9, 17.5, 9), line(6.5, 20.5, 17.5, 20.5)]

@icon("equal-not", C, "not equal unequal inequality compare operator")
def _():
    return [line(5, 9, 19, 9), line(5, 15, 19, 15), line(15.5, 4, 8.5, 20)]

@icon("option", C, "alt key modifier keyboard mac")
def _():
    return [pl(3, 6, 8.5, 6, 15.5, 18, 21, 18), line(14.5, 6, 21, 6)]

@icon("infinity", C, "loop ci cd continuous forever endless pipeline")
def _():
    lobe = P("M12 12C10.25 9.25 8.75 7.5 6.5 7.5a4.5 4.5 0 0 0 0 9c2.25 0 3.75-1.75 5.5-4.5")
    return [lobe, flipx(lobe)]

# ================================================================ git
@icon("git-fork", C, "version control fork repository copy")
def _():
    return [node(6, 5.5), node(18, 5.5), node(12, 18.5),
            P("M6 8.5v.5a3 3 0 0 0 3 3h6a3 3 0 0 0 3-3v-.5"), line(12, 12, 12, 15.5)]

@icon("git-compare", C, "version control diff compare changes")
def _():
    return [node(6, 5.5), node(18, 18.5),
            P("M6 8.5V14.5a4 4 0 0 0 4 4H12"), head(0, 12, 18.5, 3),
            P("M18 15.5V9.5a4 4 0 0 0-4-4H12"), head(180, 12, 5.5, 3)]

@icon("git-pull-request-closed", C, "version control pr closed rejected declined")
def _():
    return [node(6, 5.5), node(6, 18.5), node(18, 18.5), line(6, 8.5, 6, 15.5),
            line(18, 15.5, 18, 12.5)] + b_x(18, 6, 2.5)

@icon("git-graph", C, "version control history commits network log")
def _():
    return [node(6, 5.5), node(6, 18.5), node(18, 12), line(6, 8.5, 6, 15.5),
            P("M9 5.5h.5c3.5 0 2.5 6.5 5.5 6.5"), P("M9 18.5h.5c3.5 0 2.5-6.5 5.5-6.5")]

@icon("git-branch-plus", C, "version control new branch add create")
def _():
    return [node(6, 5.5), node(6, 18.5), line(6, 8.5, 6, 15.5),
            P("M9 5.5h3a6 6 0 0 1 6 6v.5")] + b_plus()

# ================================================================ infrastructure
def rack(y, marks=True, dot_=True):
    out = [rect(2.5, y, 19, 8, 2.5).f]
    if marks: out.append(line(6.5, y + 4, 10, y + 4).k)
    if dot_: out.append(dot(17.5, y + 4).k)
    return out

@icon("server-cog", C, "server settings configuration admin hosting")
def _():
    # Complete crisp lower rack on left (soft rounded corners on all 4 sides) with generous clearance to cog
    return rack(2.5) + [rect(2.5, 13.5, 8.25, 8, 2.5).f, line(5.75, 17.5, 7.5, 17.5).k] + cog_mod(17.75, 17.5)

@icon("server-off", C, "server down offline outage disconnected")
def _():
    # each rack keeps the `server` mark the slash leaves visible (top: dot, bottom: line); the slash runs
    # exactly corner to corner (T-joins on the rounded corners); filled: its gap stops inside the racks so
    # the corners stay solid (a full-length gap shaved them into slivers)
    a, b = _pt(5, 5, 2.5, 225), _pt(19, 19, 2.5, 45)
    out = [rect(2.5, 2.5, 19, 8, 2.5).f, dot(17.5, 6.5).k,
           rect(2.5, 13.5, 19, 8, 2.5).f, line(6.5, 17.5, 10, 17.5).k.oo,
           line(6.5, 17.5, 8, 17.5).k.fo]   # filled: shorter slot keeps a solid margin to the rounded slash gap
    # filled (round 4b): full-length slash gap with rounded corners, like every other *-off icon
    # round 5: the slash cut each rack into a big piece and a small corner wedge (top rack lower-left,
    # bottom rack upper-right) that read as crumbs at 16-20 px; both wedges are dropped in both styles,
    # so each rack keeps one clean piece with its mark
    out[0].omin = 12; out[2].omin = 12
    return out + [line(3, 3, 21, 21).G.R.fo, pg(0, 0, 0, 12, 12, 12).h.fo, pg(12, 12, 24, 12, 24, 24).h.fo,
                  line(3, 3, 21, 21).O]

DB_FULL = "M3.5 5.5a8.5 3 0 0 1 17 0v12.5a8.5 3 0 0 1-17 0Z"
DB_R = 7          # every db-* modifier sits in a circle of radius 7 around (18, 18)
def db_trim():
    """g_tech `database` (band at 11.75) trimmed for a bottom-right modifier. Outline: the wall, band and
    base end exactly on the r7 circle (>= 3 clear of a r4 badge). Filled: the body minus that circle, as
    one closed shape (its stroke rounds the cut corners), so no gap circle crosses an edge at a shallow
    angle; the band knock-out runs straight through the cut, clean."""
    return [ell(12, 5.5, 8.5, 3).oo, P("M3.5 5.5V18A8.5 3 0 0 0 11.674 20.998").oo, P("M20.5 5.5V11.462").oo,
            P("M3.5 11.75A8.5 3 0 0 0 11.801 14.749").oo,
            shape_op(P(DB_FULL), circ(18, 18, DB_R)).f.fo, P("M5 7.2018A8.5 3 0 0 0 19 7.2018").k.fo,
            P("M5 13.4518A8.5 3 0 0 0 19 13.4518").k.fo]   # same band cuts as g_tech database (stop 1.5 inside)

@icon("database-backup", C, "database backup restore history snapshot time storage")
def _():
    # clock r4 (= cog badge size) with hands 1 long: tips exactly 3 from the rim (r3.5 with 1.75 hands
    # left a hairline at w2)
    return db_trim() + [circ(18, 18, 4).f, pl(18, 17, 18, 18, 18.8, 18.6).k]

@icon("database-search", C, "database query find lookup sql storage")
def _():
    hx, hy = _pt(17.25, 17.25, 2.5, 45)        # handle starts exactly on the lens
    return db_trim() + [circ(17.25, 17.25, 2.5), line(hx, hy, 21.25, 21.25)]

@icon("database-zap", C, "database fast cache power performance storage")
def _():
    return db_trim() + [pl(19.25, 14.5, 15.75, 18, 20.25, 18, 16.75, 21.5)]

@icon("cloud-cog", C, "cloud settings configuration service hosting")
def _():
    # cloud (_shared cloud_el) raised 1.25 so cloud + hanging cog are centred as a whole;
    # outline trimmed 3 clear of the cog teeth.
    # outline trimmed on the r7 circle round the cog (>= 3 clear of the teeth); filled = cloud minus that
    # circle as one closed shape (rounded cut corners; a gap circle used to leave a needle on the right lobe)
    trim = ("M10.75 17.75H7.25A4.75 4.75 0 0 1 6.284 8.349A6.25 6.25 0 0 1 18.75 9.007"
            "A4.5 4.5 0 0 1 21.529 11.858")
    return [P(trim).oo, shape_op(cloud_el(0, -1.25), circ(*COG, 7)).f.fo] + cog_mod()

@icon("container", C, "docker shipping container image deploy package")
def _():
    out = [rect(2, 5, 20, 14, 2.5).f]
    for x in (6.75, 10.25, 13.75, 17.25):
        out.append(line(x, 8.5, x, 15.5).k)
    return out

def cube(cx, cy, R, rc=1.25):
    """Pointy-top cube drawn like h_commerce `box`: outline edges run to the (rounded) corners,
    filled knock-outs stop short so a solid rim remains."""
    hexp = [_pt(cx, cy, R, -90 + 60 * i) for i in range(6)]
    kc = R - (rc / math.sin(math.radians(60)) - rc)       # centre -> rounded corner apex
    k = R * 0.62
    return [rpoly(hexp, rc).f,
            pl(_pt(cx, cy, kc, 210), (cx, cy), _pt(cx, cy, kc, -30)).oo, line(cx, cy, cx, cy + kc).oo,
            pl(_pt(cx, cy, k, 210), (cx, cy), _pt(cx, cy, k, -30)).k.fo, line(cx, cy, cx, cy + k).k.fo]

@icon("boxes", C, "packages modules stack cubes dependencies")
def _():
    # honeycomb packing: neighbouring parallel edges exactly 3 apart (centreline)
    out = []
    for x, y in ((12, 7.125), (6.375, 16.875), (17.625, 16.875)):
        out += cube(x, y, 4.75)
    return out

@icon("network", C, "topology hub nodes lan infrastructure connections")
def _():
    # nodes r2.75 as b_interface `share-nodes`; hub centre lowered so the 3-fold figure's bbox is centred
    cx, cy, R, rn = 12, 14, 8.25, 2.75
    out = [rect(cx - 3.25, cy - 3.25, 6.5, 6.5, 2).f]
    for a in (-90, 30, 150):
        x, y = _pt(cx, cy, R, a)
        out.append(circ(x, y, rn).f)
        # spoke starts exactly on the hub outline (top edge, or the rounded lower corners: was 0.1 off)
        s0 = (cx, cy - 3.25) if a == -90 else ray_circle((cx, cy), a, (cx + 1.25 * (1 if a == 30 else -1), cy + 1.25), 2)
        out.append(line(*s0, *_pt(x, y, rn, a + 180)))
    return out

@icon("workflow", C, "flow automation pipeline process steps diagram")
def _():
    return [rect(3, 3, 7.5, 7.5, 2).f, rect(13.5, 13.5, 7.5, 7.5, 2).f,
            P("M6.75 10.5v4.25a2.5 2.5 0 0 0 2.5 2.5H13.5")]

@icon("memory-stick", C, "ram memory module hardware dimm")
def _():
    out = [rect(2, 4.5, 20, 12, 2.5).f]
    for x in (5.25, 10.75, 16.25):          # chips 2.5 wide, 3 apart, 3.25 from the body sides
        # outline: solid chips (a 2.5-wide loop closed to a hairline slit at w2); filled: chip holes
        out += [solid(rect(x, 8, 2.5, 5, 1)).oo, rect(x, 8, 2.5, 5, 1).h.fo]
    for x in (4.5, 7.5, 10.5, 13.5, 16.5, 19.5):
        out.append(line(x, 16.5, x, 19.5))
    return out

@icon("cable", C, "cord wire plug connector usb")
def _():
    out = [P("M6 11V14.5a3 3 0 0 0 6 0V9.5a3 3 0 0 1 6 0V13")]
    out += [rect(3, 5.5, 6, 5.5, 1.5).f, line(4.5, 2.5, 4.5, 5.5), line(7.5, 2.5, 7.5, 5.5)]
    out += [rect(15, 13, 6, 5.5, 1.5).f, line(16.5, 18.5, 16.5, 21.5), line(19.5, 18.5, 19.5, 21.5)]
    return out

@icon("ethernet-port", C, "lan network rj45 socket port wired")
def _():
    out = [rpoly([(2.5, 4), (21.5, 4), (21.5, 16.5), (17, 16.5), (17, 20), (7, 20), (7, 16.5), (2.5, 16.5)],
                 [2.5, 2.5, 2.5, 1, 1.5, 1.5, 1, 2.5]).f]
    for x in (7.5, 10.5, 13.5, 16.5):
        out.append(line(x, 7.5, x, 10).k)
    return out

@icon("globe-lock", C, "secure web https internet private vpn")
def _():
    # Outline: right meridian meets equator cleanly at (16, 12) (no floating mid-air endpoints!)
    o = [arc(12, 12, 10, 90, 355).oo, line(2, 12, 16, 12).oo,
         P("M12 2C9.5 4.5 8 8 8 12C8 16 9.5 19.5 12 22").oo,
         P("M12 2C14.5 4.5 16 8 16 12").oo]
    # Filled: same i_places `globe`, cleanly masking only bottom-right lock quadrant along y=12 with clean lock margin
    f = [circ(12, 12, 10).f.fo,
         line(0.5, 12, 23.5, 12).k.R.fo,
         P("M12 0.5C9.2 4 7.75 7.75 7.75 12S9.2 20 12 23.5").k.R.fo,
         P("M12 0.5C14.8 4 16.25 7.75 16.25 12S14.8 20 12 23.5").k.R.fo,
         P("M12.25 12H24V24H12.25Z").h.fo]
    lock = [P("M16.25 16.5V15.75a1.75 1.75 0 0 1 3.5 0v0.75"), rect(14.5, 16.5, 7, 5, 1.5).f]
    return o + f + lock

# ================================================================ debugging & testing
def _bug(line_=True, drop=()):
    """g_tech `bug`, part for part (head dome, body, belly line, legs, antennae).
    drop: indices into the mirrored leg list (0-3 left, 4-7 right: mid, upper, lower, antenna)."""
    hd = "M8.75 10.5a3.25 3.25 0 0 1 6.5 0"
    bd = "M7 12a1.5 1.5 0 0 1 1.5-1.5h7A1.5 1.5 0 0 1 17 12v4a5 5 0 0 1-10 0Z"
    out = [P(hd).oo, P(hd + "Z").f.fo, P(bd).f, line(6.75, 10.5, 17.25, 10.5).k.fo]
    if line_: out.append(line(12, 13.5, 12, 18.5).k)
    # lower leg and antenna start exactly on the body arc / head dome (were 0.15 / 0.03 off)
    lo = ray_circle((4, 21), math.degrees(math.atan2(-2.5, 3.5)), (12, 16), 5)
    an = ray_circle((8.5, 3.5), math.degrees(math.atan2(4.4, 1.5)), (12, 10.5), 3.25)
    legs = sym([line(7, 15.5, 3, 15.5), line(7, 12.5, 3.5, 10), line(*lo, 4, 21), line(*an, 8.5, 3.5)])
    return out + [l for i, l in enumerate(legs) if i not in drop]

@icon("bug-off", C, "no bugs fixed resolved debug off")
def _():
    # Complete symmetric bug (both antennae, upper & mid legs on BOTH sides, left lower leg) sliced cleanly by slash
    hd = "M8.75 10.5a3.25 3.25 0 0 1 6.5 0"
    bd = "M7 12a1.5 1.5 0 0 1 1.5-1.5h7A1.5 1.5 0 0 1 17 12v4a5 5 0 0 1-10 0Z"
    lo = ray_circle((4, 21), math.degrees(math.atan2(-2.5, 3.5)), (12, 16), 5)
    an = ray_circle((9.5, 3.0), math.degrees(math.atan2(4.75, 0.9)), (12, 10.5), 3.25)
    legs = sym([line(7, 14.75, 3, 14.75), line(7, 12.25, 3.5, 9.25), line(*lo, 4, 21), line(*an, 9.5, 3.0)])
    # Drop only lower-right leg (index 6) which is colinear with the slash; keep ALL other 7 appendages!
    kept = [l for i, l in enumerate(legs) if i != 6]
    for e in kept: e.omin = 1.5
    return [P(hd).oo, P(hd + "Z").f.fo, P(bd).f] + kept + [line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

@icon("bug-play", C, "debug run start debugger test")
def _():
    # bug at 3/4 size, up-left (offsets keep its horizontals on the grid); lower-right leg dropped; belly
    # line dropped (at 3/4 size it ended 1.9 / 2.25 from the body outline and clogged at w2)
    b = T(_bug(line_=False, drop=(6,)), -2.75, -3.125, 0.75, cx=12, cy=12)
    return b + [rpoly([(15.25, 14), (22.25, 18), (15.25, 22)], 1.25).f]

@icon("flask-conical", C, "lab experiment chemistry test science beaker")
def _():
    body = rpoly([(10, 3), (14, 3), (14, 9), (20.5, 20.5), (3.5, 20.5), (10, 9)], [0, 0, 1, 1.5, 1.5, 1])
    yl = 14.5
    def xl(y): return 10 - 6.5 * (y - 9) / 11.5
    return [line(8.5, 3, 15.5, 3), body.f, line(xl(yl), yl, 24 - xl(yl), yl).oo, line(1, yl, 23, yl).k.R.fo]

TT_DX, TT_DY = -1.25, 1.25          # slides along its own 45-degree axis (x+y=24) to centre the bbox

@icon("test-tube", C, "lab experiment chemistry science sample test")
def _():
    tube = "M8.75 3V18a3.25 3.25 0 0 0 6.5 0V3"
    up = [line(6.75, 3, 17.25, 3), P(tube).oo, P(tube + "Z").f.fo, line(8.75, 11, 15.25, 11).oo,
          line(5, 11, 19, 11).k.fo]
    return T(up, TT_DX, TT_DY, sx=0.95, rot=45)

# ================================================================ files & folders
@icon("file-json", C, "document json data object braces config")
def _():
    b = brace(8, 10.5, 10.75, 18.25, 1)
    return F(b, flipx(b))

@icon("file-terminal", C, "document script shell console command")
def _(): return F(pl(8, 12, 10.5, 14.5, 8, 17), line(13, 17, 16, 17))

@icon("file-diff", C, "document changes patch compare plus minus")
def _(): return F(line(12, 10.5, 12, 15.5), line(9.5, 13, 14.5, 13), line(9.5, 18.5, 14.5, 18.5))

@icon("folder-git", C, "directory repository version control git")
def _(): return D(circ(FX, FY, 2.25), line(7.5, FY, FX - 2.25, FY), line(FX + 2.25, FY, 16.5, FY))

@icon("folder-code", C, "directory source project code")
def _(): return D(*chevs(FX, FY, 5, 3))

# same body and page block as f_files `book`
BOOK = "M19.5 17V4A1.5 1.5 0 0 0 18 2.5H7A2.5 2.5 0 0 0 4.5 5v14.5A2.5 2.5 0 0 1 7 17Z"
PAGES = "M19.5 17v3a1.5 1.5 0 0 1-1.5 1.5H7a2.5 2.5 0 0 1-2.5-2.5"
def book(*marks):
    return [P(BOOK).f, P(PAGES)] + [m.k for m in marks]

@icon("repository", C, "repo git project source book version control")
def _(): return book(circ(12, 9.75, 2.25), line(7.5, 9.75, 9.75, 9.75), line(14.25, 9.75, 16.5, 9.75))

@icon("book-code", C, "documentation docs manual programming reference")
def _(): return book(*chevs(12, 9.75, 5, 3))

@icon("list-tree", C, "hierarchy tree outline nested structure")
def _():
    return [line(3, 5, 21, 5), line(11, 12, 21, 12), line(11, 19, 21, 19),
            P("M5.5 5V16.5A2.5 2.5 0 0 0 8 19"), line(5.5, 12, 8, 12)]

def mini_folder(x, y, w, h, r=1.5):
    t = w * 0.42
    return P("M{x} {a}A{r} {r} 0 0 1 {b} {y}H{c}L{d} {e}H{f}A{r} {r} 0 0 1 {g} {i}V{j}A{r} {r} 0 0 1 {f} {k}H{b}"
             "A{r} {r} 0 0 1 {x} {j}Z".format(x=fmt(x), y=fmt(y), r=fmt(r), a=fmt(y + r), b=fmt(x + r),
                                              c=fmt(x + t - 0.75), d=fmt(x + t + 0.5), e=fmt(y + 1.25),
                                              f=fmt(x + w - r), g=fmt(x + w), i=fmt(y + 1.25 + r),
                                              j=fmt(y + h - r), k=fmt(y + h)))

@icon("folder-tree", C, "directory hierarchy structure explorer nested")
def _():
    # All 3 folders identical size (8.5 x 5.25) with 3.0 breathing room between child folders
    return [mini_folder(2.5, 2.25, 8.5, 5.25).f,
            mini_folder(13.0, 8.5, 8.5, 5.25).f,
            mini_folder(13.0, 16.75, 8.5, 5.25).f,
            P("M6.75 7.5V17.125a2.25 2.25 0 0 0 2.25 2.25H13.0"),
            line(6.75, 11.125, 13.0, 11.125)]

@icon("logs", C, "log output console history events lines")
def _():
    out = []
    for y, x1 in ((4.5, 21), (9.5, 17), (14.5, 19.5), (19.5, 14)):
        out += [line(3, y, 5, y), line(9, y, x1, y)]
    return out

# ================================================================ tools & misc
def _diag(els, dx=0, dy=0, rot=45):
    return T(T(els, rot=rot), dx, dy)

@icon("wrench", C, "tool fix settings repair maintenance spanner")
def _():
    # Classic balanced mechanic's spanner: sleek proportional open-jaw head (r=4.35) + longer slender handle
    head = circ(12, 6.25, 4.35)
    handle = rect(10.4, 8.5, 3.2, 15.25, 1.6)
    slot = rect(10.0, 0.5, 4.0, 6.5, 1.4)
    w = shape_op(shape_op(head, handle, po.PathOp.UNION), slot)
    return _diag([w.f], -0.75, 0.75)

@icon("hammer", C, "tool build construct fix make")
def _():
    hd = rect(5.5, 3.5, 13, 6, 1.5)
    hdl = "M10.5 9.5V20a1.5 1.5 0 0 0 3 0V9.5"
    return _diag([P(hdl).oo, P(hdl + "Z").f.fo, hd.F], -1.25, 1.25)   # centred along its axis

@icon("construction", C, "barrier roadwork under construction wip maintenance")
def _():
    # posts at 4.5 / 19.5 meet the outer stripe ends exactly on the board edges (at 6 / 18 they sat 1.5 off
    # them, a jog at every weight); filled stripes stop 1.25 inside the board edges (run-through cuts left
    # 60-degree slivers and nicked the posts at w2)
    out = [line(4.5, 3.5, 4.5, 6.5), line(19.5, 3.5, 19.5, 6.5), line(4.5, 13.5, 4.5, 20.5),
           line(19.5, 13.5, 19.5, 20.5), rect(2, 6.5, 20, 7, 2).f]
    for b in (4.5, 10, 15.5):
        x = lambda y: b + (13.5 - y) * 4 / 7
        out += [line(b, 13.5, b + 4, 6.5).oo, line(x(12.25), 12.25, x(7.75), 7.75).k.fo]
    return out


@icon("atom", C, "science react physics nucleus orbit")
def _():
    # round 5 redesign: two orbits crossed at +-45 degrees around a solid nucleus. Three orbits always
    # leave six tiny pockets round the centre (largest inscribed radius 1.12 whatever the ellipse ratio),
    # which close to specks at width 2 and made the middle a knot; two orbits at 90 degrees cross only
    # four times, far out, with no small cells, so it is clean at every weight (the round-4b solid-pocket
    # patch is gone). Orbit tips reach the keyline circle's diagonals (rx 10.5); nucleus r1.5 leaves 2
    # of white to the orbits at width 2. Orbits are exact rotated ellipses starting at the minor vertices.
    def orbit(a, rx=10.5, ry=4.5):
        sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a))
        p, q = (12 + ry * sa, 12 - ry * ca), (12 - ry * sa, 12 + ry * ca)
        return P("M{0} {1}A{4} {5} {6} 1 1 {2} {3}A{4} {5} {6} 1 1 {0} {1}Z".format(
            *map(fmt, (p[0], p[1], q[0], q[1], rx, ry, a))))
    return [orbit(45), orbit(135), bigdot(12, 12, 1.5)]


