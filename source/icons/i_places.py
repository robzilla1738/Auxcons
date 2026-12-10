from kit import *
from icons._shared import *
import math
import pathops as po
C = "Weather, Places & Time"

# ================================================================ helpers (local)
def _pt(cx, cy, r, a):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))

def _arc_seg(cx, cy, r, a0, a1):
    """SVG 'A' segment (no move) from angle a0 to a1 (clockwise positive)."""
    x, y = _pt(cx, cy, r, a1)
    la = 1 if abs(a1 - a0) > 180 else 0
    sw = 1 if a1 > a0 else 0
    return "A%s %s 0 %d %d %s %s" % (fmt(r), fmt(r), la, sw, fmt(x), fmt(y))

def fmt(v):
    v = round(v, 3)
    return str(int(v)) if v == int(v) else ("%.3f" % v).rstrip("0").rstrip(".")

def _ang(cx, cy, x, y):
    return math.degrees(math.atan2(y - cy, x - cx))

def meet_circle(x0, y0, x1, y1, cx, cy, r):
    """Point where the line through (x0,y0)-(x1,y1) crosses circle (cx,cy,r), nearest to (x0,y0)."""
    dx, dy = x1 - x0, y1 - y0
    fx, fy = x0 - cx, y0 - cy
    a = dx * dx + dy * dy; b = 2 * (fx * dx + fy * dy); c = fx * fx + fy * fy - r * r
    q = math.sqrt(b * b - 4 * a * c)
    t = min(((-b - q) / (2 * a), (-b + q) / (2 * a)), key=abs)
    return x0 + dx * t, y0 + dy * t

def blocker(els, m=3.0):
    """Area (pathops) covered by closed shapes grown by margin m: used to hide
    what sits behind a front object in the OUTLINE style."""
    acc = po.Path()
    for e in els:
        p = to_path(e.d)
        q = po.Path(); q.addPath(p); q.stroke(2 * m, CAP, JOIN, 4); q.convertConicsToQuads()
        acc = po.op(acc, q, po.PathOp.UNION, fix_winding=True)
        if e.closed:
            acc = po.op(acc, p, po.PathOp.UNION, fix_winding=True)
    return acc

def _inside(b, x, y):
    return b.contains((x, y))

def vis_arcs(cx, cy, r, a0, a1, b, step=0.5):
    """Parts of arc (a0->a1) not inside blocker b, as arc elements."""
    n = max(2, int(abs(a1 - a0) / step))
    angs = [a0 + (a1 - a0) * i / n for i in range(n + 1)]
    runs, cur = [], None
    for a in angs:
        ok = not _inside(b, *_pt(cx, cy, r, a))
        if ok and cur is None: cur = [a, a]
        elif ok: cur[1] = a
        elif cur is not None: runs.append(cur); cur = None
    if cur is not None: runs.append(cur)
    return [arc(cx, cy, r, s, e) for s, e in runs if abs(e - s) > 2]

def vis_line(x1, y1, x2, y2, b):
    if _inside(b, x1, y1) or _inside(b, x2, y2): return []
    return [line(x1, y1, x2, y2)]

def crescent_d(cx, cy, R, bx, by, r):
    """Closed crescent: circle (cx,cy,R) minus bite circle (bx,by,r)."""
    d = math.hypot(bx - cx, by - cy)
    a = (R * R - r * r + d * d) / (2 * d)
    h = math.sqrt(max(R * R - a * a, 0))
    ux, uy = (bx - cx) / d, (by - cy) / d
    mx, my = cx + a * ux, cy + a * uy
    p = (mx - h * uy, my + h * ux); q = (mx + h * uy, my - h * ux)
    ab = _ang(cx, cy, bx, by)
    ap, aq = _ang(cx, cy, *p), _ang(cx, cy, *q)
    # outer: from p to q the long way (away from the bite)
    def sweep(a_from, a_to, want_away):
        d1 = (a_to - a_from) % 360          # clockwise amount
        mid_cw = a_from + d1 / 2
        mid_ccw = a_from - (360 - d1) / 2
        def away(m): return math.cos(math.radians(m - ab)) < 0
        if away(mid_cw) == want_away: return a_from, a_from + d1
        return a_from, a_from - (360 - d1)
    o0, o1 = sweep(ap, aq, True)
    # inner arc on bite circle from q back to p, inside the main circle
    bq, bp = _ang(bx, by, *q), _ang(bx, by, *p)
    toc = _ang(bx, by, cx, cy)
    d1 = (bp - bq) % 360
    mid_cw = bq + d1 / 2
    if math.cos(math.radians(mid_cw - toc)) > 0: i0, i1 = bq, bq + d1
    else: i0, i1 = bq, bq - (360 - d1)
    return ("M%s %s" % (fmt(p[0]), fmt(p[1])) + _arc_seg(cx, cy, R, o0, o1) +
            _arc_seg(bx, by, r, i0, i1) + "Z"), (cx, cy, R, o0, o1), (bx, by, r, i0, i1)

# sun: core + 8 rays; ray gap 3, ray length 2.25 (shared by sun, cloud-sun, sunrise, sunset)
RAY_GAP, RAY_LEN = 3.0, 2.25
def sun_rays(cx, cy, r, angles=range(0, 360, 45)):
    return [line(*_pt(cx, cy, r + RAY_GAP, a), *_pt(cx, cy, r + RAY_GAP + RAY_LEN, a)) for a in angles]

# precipitation cloud (smaller, raised)
PC = dict(dx=0, dy=-3.35, s=0.8)
PC_BOTTOM = 12 + 7 * PC["s"] + PC["dy"]     # 14.25 (crisp bottom edge)
def pcloud(): return cloud_el(**PC)

def bigdot(x, y, r=1.0):
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % (fmt(x), fmt(y), fmt(r))
    return e

def spark(cx, cy, R, k=0.22):
    c = R * k
    return P("M{0} {1}Q{2} {3} {4} {5}Q{2} {6} {0} {7}Q{8} {6} {9} {5}Q{8} {3} {0} {1}Z".format(
        *map(fmt, (cx, cy - R, cx + c, cy - c, cx + R, cy, cy + c, cy + R, cx - c, cx - R))))

# moon crescent geometry (shared by moon, moon-star, cloud-moon)
MOON = (12, 12, 9.25, 18, 6, 7.0)

# ================================================================ weather
@icon("sun", C, "weather day light bright")
def _():
    return [circ(12, 12, 4.5).f] + sun_rays(12, 12, 4.5)

@icon("moon", C, "night dark mode sleep")
def _():
    d, _, _ = crescent_d(*MOON)
    return [P(d).f]

@icon("moon-star", C, "night clear sky sleep")
def _():
    # round 5: same crescent as `moon`; the sparkle sits on the bite circle's centre, inside the moon's
    # open side, so all four tips are exactly 3.5 from the bite edge and both horns (was perched beside
    # the upper horn, its tip pointing at it)
    d, _, _ = crescent_d(*MOON)
    return [P(d).f, spark(MOON[3], MOON[4], 3.5).f]

SKY_CLOUD = (3.1, 4.99, 0.68)  # front cloud for cloud-sun / cloud-moon (flat bottom on y 21.75)

@icon("cloud-sun", C, "weather partly cloudy")
def _():
    cl = cloud_el(*SKY_CLOUD)
    b = blocker([cl]); b2 = blocker([cl], 4.25)
    cx, cy, r = 10.25, 10.25, 3
    out = [e.oo for e in vis_arcs(cx, cy, r, 0, 360, b)] + [circ(cx, cy, r).f.fo]
    for a in range(0, 360, 45):
        out += vis_line(*_pt(cx, cy, r + RAY_GAP, a), *_pt(cx, cy, r + RAY_GAP + RAY_LEN, a), b2)
    return out + [cl.F]

@icon("cloud-moon", C, "weather night cloudy")
def _():
    cl = cloud_el(*SKY_CLOUD)
    b = blocker([cl])
    d, o, i = crescent_d(9.5, 10, 7.25, 14.75, 6.5, 5.75)
    return [e.oo for e in vis_arcs(*o, b) + vis_arcs(*i, b)] + [P(d).f.fo, cl.F]

@icon("cloud-rain", C, "weather rain shower")
def _():
    return [pcloud().f] + [line(x + 0.75, 17.5, x - 0.75, 21.5) for x in (8, 12, 16)]

@icon("cloud-drizzle", C, "weather light rain")
def _():
    # short dashes (all 1.5 long), same slant as rain (0.1875 per unit); rows staggered with a
    # 1.75 row gap so that every pair of nearest dash ends is >= 3.08 apart (was 2.96)
    def dash(x, y0, y1):
        h = (y1 - y0) * 0.1875 / 2
        return line(x + h, y0, x - h, y1)
    out = [pcloud().f]
    for x in (6.75, 12, 17.25): out.append(dash(x, 17.25, 18.75))
    for x in (9, 14.25): out.append(dash(x, 20.5, 22))
    return out

@icon("cloud-snow", C, "weather snowfall winter")
def _():
    out = [pcloud().f]
    for x in (8, 12, 16): out.append(dot(x, 18))
    for x in (10, 14): out.append(dot(x, 21.25))
    return out

@icon("cloud-hail", C, "weather ice storm")
def _():
    # stones r 1, centres 5.06 apart: >= 1 unit of white between them at width 2 (was 0.4)
    return [pcloud().f, bigdot(7.75, 18.25, 1), bigdot(16.25, 18.25, 1), bigdot(12, 21, 1)]

@icon("cloud-lightning", C, "weather storm thunder")
def _():
    return [pcloud().f, pl(13.5, PC_BOTTOM, 10.25, 18.25, 14, 18.25, 11, 21.75)]

@icon("cloud-fog", C, "weather mist haze")
def _():
    return [pcloud().f, line(4, 18, 18, 18), line(8, 21.5, 20, 21.5)]

@icon("wind", C, "weather air breeze blow")
def _():
    return [P("M3 9.5H13A2.75 2.75 0 1 0 10.25 6.75"),
            P("M3 13.5H18A3 3 0 1 1 15 16.5"),
            line(3, 17.5, 11, 17.5)]

@icon("snowflake", C, "winter cold frost freeze")
def _():
    out = []
    for a in (-90, -30, 30):
        out.append(line(*_pt(12, 12, 10, a), *_pt(12, 12, 10, a + 180)))
    # chevrons: 45-degree arms 4.25 long from r 5.75, so each arm end is 3.0 off its spoke
    # (was 1.94: the V closed up at width 2 and was a hairline at 1.25)
    for a in range(-90, 270, 60):
        v = _pt(12, 12, 5.75, a)
        out.append(pl(*_pt(*v, 4.25, a - 45), *v, *_pt(*v, 4.25, a + 45)))
    return out

@icon("thermometer", C, "temperature heat weather degrees")
def _():
    return [P("M6.5 13.65V5.25a3 3 0 0 1 6 0v8.4a4.5 4.5 0 1 1-6 0Z").f,
            line(9.5, 8.25, 9.5, 17).k] + [line(15.5, y, 19, y) for y in (5.5, 9, 12.5)]

@icon("droplet", C, "water drop liquid humidity")
def _():
    return [P("M12 2.75C12 2.75 5 9.5 5 14.5a7 7 0 0 0 14 0C19 9.5 12 2.75 12 2.75Z").f,
            arc(12, 14.5, 3.75, 105, 165).k]

@icon("umbrella", C, "rain protection insurance weather")
def _():
    can = "M2.5 13a9.5 9.5 0 0 1 19 0" + "q-2.375-1.6-4.75 0" * 4 + "Z"
    return [P(can).f, P("M12 13v6.25a2.25 2.25 0 0 1-4.5 0"), line(12, 2.75, 12, 3.5)]

@icon("rainbow", C, "weather colors arc pride")
def _():
    cx, cy = 12, 16.75
    band = ("M%s %sA9.5 9.5 0 0 1 %s %sH%sA3 3 0 0 0 %s %sZ" %
            (fmt(cx - 9.5), fmt(cy), fmt(cx + 9.5), fmt(cy), fmt(cx + 3), fmt(cx - 3), fmt(cy)))
    return [arc(cx, cy, 9.5, 180, 360).oo, arc(cx, cy, 6.25, 180, 360).oo, arc(cx, cy, 3, 180, 360).oo,
            # filled: the middle knock-out runs 2 past the flat bottom so it cuts cleanly right
            # through it (it used to stop on the edge and left slivers at the band feet)
            P(band).f.fo, P("M%s %sV%sA6.25 6.25 0 0 1 %s %sV%s" % (fmt(cx - 6.25), fmt(cy + 2), fmt(cy),
                                                                     fmt(cx + 6.25), fmt(cy), fmt(cy + 2))).k.fo]

def _horizon_sun(up):
    cx, cy, r = 12, 20, 5
    hs = 3.5 * math.sqrt(2)          # = c_arrows small arrowhead (offset 3.5, 45 deg legs)
    out = [P("M%s %sA%s %s 0 0 1 %s %sZ" % (fmt(cx - r), fmt(cy), fmt(r), fmt(r), fmt(cx + r), fmt(cy))).f,
           line(2, cy, 22, cy)]
    out += sun_rays(cx, cy, r, (225, 315))
    out += [line(12, 4, 12, 11.5)]
    out += [head(-90, 12, 4, hs)] if up else [head(90, 12, 11.5, hs)]
    return out

@icon("sunrise", C, "morning dawn day start")
def _(): return _horizon_sun(True)

@icon("sunset", C, "evening dusk day end")
def _(): return _horizon_sun(False)

@icon("leaf", C, "nature eco plant green")
def _():
    # round 5: stem and midrib are one line on the leaf's axis (x + y = 24), from the stem end through the
    # base to 3.6 short of the tip (was a short vein floating in the middle). Filled: the stem is a
    # stroke up to the base and the midrib a knock-out that starts and ends >= 3 inside the outline
    return [P("M5.5 18.5C4.5 10.5 9.5 4 20 4C20 14.5 13.5 19.5 5.5 18.5Z").f,
            line(3, 21, 16, 8).oo, line(3, 21, 5.5, 18.5).fo, line(8.5, 15.5, 16, 8).k.fo]

@icon("tree", C, "nature forest pine park")
def _():
    # both tiers share one slope (dx 5.25-5.75 per dy 7-7.75, ~53 deg); 2.5 notch each side
    return [rpoly([(12, 2.25), (17.75, 10), (15.25, 10), (20.5, 17), (3.5, 17), (8.75, 10), (6.25, 10)],
                  [1.25, 1, 0.75, 1.5, 1.5, 0.75, 1]).f, line(12, 17, 12, 22)]

@icon("flower", C, "nature bloom garden spring")
def _():
    cx, cy, pd, pr = 12, 8.5, 3.5, 3
    # petals r 3 at 3.5 from the centre: the notches between petals sit 5.02 from the centre,
    # so the r 2 centre ring keeps a clear 3-unit gap (was 2.68); outer reach unchanged (6.5)
    # outline drawn analytically (one exact arc per petal between the notch points), so there is
    # no inner loop and no tangent breaks from a boolean union
    sx = pd * math.sin(math.radians(36))
    rn = pd * math.cos(math.radians(36)) + math.sqrt(pr * pr - sx * sx)   # notch radius (5.02)
    d = "M%s %s" % tuple(map(fmt, _pt(cx, cy, rn, -126)))
    for i in range(5):
        d += "A%s %s 0 0 1 %s %s" % (
            fmt(pr), fmt(pr), *map(fmt, _pt(cx, cy, rn, -54 + 72 * i)))
    petals = P(d + "Z")
    # stem starts exactly in the bottom notch and ends on the leaf base; the leaf sits at the
    # bottom (same shape, 1.5 lower), so it stays >= 3 from the petals (was 1.8)
    return [petals.f, circ(cx, cy, 2).oo, circ(cx, cy, 2).h.fo, line(12, cy + rn, 12, 22),
            P("M12 22c0-2.75 2-4.5 5-4.5 0 2.75-2 4.5-5 4.5Z").f]

@icon("sprout", C, "plant grow seedling eco")
def _():
    return [line(12, 20.5, 12, 10.5),
            P("M12 12C12 8.25 9.75 6 5.5 6c0 3.75 2.25 6 6.5 6Z").f,
            P("M12 10.5C12 6 14.5 3.5 19 3.5c0 4.5-2.5 7-7 7Z").f]

@icon("mountain", C, "nature peak landscape hike")
def _():
    pk, L, Rt = (9, 3.75), (2.5, 18.5), (13.25, 13.25)
    ys, yv = 10, 12.5                      # snow line meets the slopes at ys, dips to yv (2.5 deep: reads at width 2)
    xl = pk[0] + (L[0] - pk[0]) * (ys - pk[1]) / (L[1] - pk[1])
    xr = pk[0] + (Rt[0] - pk[0]) * (ys - pk[1]) / (Rt[1] - pk[1])
    w = [(xl, ys), ((xl + pk[0]) / 2, yv), (pk[0], ys), ((xr + pk[0]) / 2, yv), (xr, ys)]
    # filled: the W knock-out runs 2 units past both slopes, so it cuts cleanly through the
    # silhouette edge (a clean separate snow cap); stopping short of the edge left slivers
    t = -2 / math.hypot(w[1][0] - w[0][0], w[1][1] - w[0][1])
    wk = [(w[0][0] + (w[1][0] - w[0][0]) * t, w[0][1] + (w[1][1] - w[0][1]) * t)] + w[1:4] + \
         [(w[4][0] + (w[3][0] - w[4][0]) * t, w[4][1] + (w[3][1] - w[4][1]) * t)]
    return [rpoly([L, pk, Rt, (16, 9), (21.5, 18.5)], [1.25, 1.25, 1, 1, 1.25]).f,
            pl(*w).oo, pl(*wk).k.R.fo]

@icon("waves", C, "water sea ocean beach")
def _():
    return [P("M2.5 %sq2.375-2 4.75 0t4.75 0t4.75 0t4.75 0" % fmt(y)) for y in (6.5, 12, 17.5)]

@icon("flame", C, "fire hot trending burn")
def _():
    # left lobe raised 1 and its notch moved up-left from (11, 11) to (9.75, 9.25): the inner drop's
    # tip is now 3.2 from the notch (was 1.1, the two touched at every width)
    return [P("M12 21.5a7 7 0 0 1-7-7c0-3.5 1.5-6.25 3.25-8.25.25 1.6.75 2.6 1.5 3C9.75 6.25 12.25 4.25 14.5 2.5c.5 3.75 4.5 6.25 4.5 12a7 7 0 0 1-7 7Z").f,
            P("M12 18.5a2.75 2.75 0 0 1-2.75-2.75c0-1.75 1.5-3 2.75-4.25 1.25 1.25 2.75 2.5 2.75 4.25A2.75 2.75 0 0 1 12 18.5Z").k]

# ================================================================ places
@icon("map", C, "atlas location travel folded")
def _():
    pts = [(3, 6), (9, 3.5), (15, 6), (21, 3.5), (21, 18), (15, 20.5), (9, 18), (3, 20.5)]
    # the fold corners are filleted (r 1), so the fold lines end on the fillet's midpoint,
    # 1/sin(a) - 1 = 0.083 below the convex vertices and past the reflex ones
    # (they poked 0.08 past / stopped 0.08 short)
    e = 1 / math.sin(math.atan2(6, 2.5)) - 1
    return [rpoly(pts, [1.5, 1, 1, 1.5, 1.5, 1, 1, 1.5]).f,
            line(9, 3.5 + e, 9, 18 + e).oo, line(9, 6.5, 9, 15.5).k.fo,
            line(15, 6 - e, 15, 20.5 - e).oo, line(15, 8.5, 15, 18).k.fo]

PIN = "M12 21.75S4.5 15.5 4.5 9.75a7.5 7.5 0 0 1 15 0C19.5 15.5 12 21.75 12 21.75Z"

@icon("map-pin", C, "location place marker address")
def _(): return [P(PIN).f, circ(12, 9.75, 2.75).k]

@icon("map-pin-plus", C, "add location new place marker")
def _(): return [P(PIN).f, line(12, 6.75, 12, 12.75).k, line(9, 9.75, 15, 9.75).k]

@icon("globe", C, "world earth internet language")
def _():
    lens = lambda y0, y1: [P("M12 %sC9.5 4.5 8 8 8 12S9.5 19.5 12 %s" % (y0, y1)),
                           P("M12 %sC14.5 4.5 16 8 16 12S14.5 19.5 12 %s" % (y0, y1))]
    kl = [P("M12 0.5C9.2 4 7.75 7.75 7.75 12S9.2 20 12 23.5"),
          P("M12 0.5C14.8 4 16.25 7.75 16.25 12S14.8 20 12 23.5")]
    return [circ(12, 12, 10).f, line(2, 12, 22, 12).oo, line(0.5, 12, 23.5, 12).k.R.fo] + \
        [e.oo for e in lens(2, 22)] + [e.k.R.fo for e in kl]

@icon("route", C, "path directions trip journey")
def _():
    return [circ(5.5, 19, 2.5).f, circ(18.5, 5, 2.5).f,
            P("M8 19h7.75a3.5 3.5 0 0 0 0-7h-7.5a3.5 3.5 0 0 1 0-7H16")]

@icon("signpost", C, "direction way sign crossroads")
def _():
    return [rpoly([(4.5, 4), (17, 4), (19.75, 6.75), (17, 9.5), (4.5, 9.5)], [1.25, 1, 1, 1, 1.25]).f,
            rpoly([(19.5, 12.5), (7, 12.5), (4.25, 15.25), (7, 18), (19.5, 18)], [1.25, 1, 1, 1, 1.25]).f,
            line(12, 2, 12, 4), line(12, 9.5, 12, 12.5), line(12, 18, 12, 22)]

@icon("building", C, "office company business city")
def _():
    out = [rect(4.5, 2, 15, 20, 2.5).f,
           P("M10 22v-2a2 2 0 0 1 4 0v2").oo, P("M10 24.5V20a2 2 0 0 1 4 0v4.5Z").h.fo]
    for y in (6, 10, 14):
        for x in (10, 14):
            out.append(dot(x, y).k)
    return out

@icon("building-2", C, "apartment city office company")
def _():
    # one closed outline (same as the filled silhouette) + the party wall; the separate ground line
    # stuck out only 1 past the walls and read as two bumps at the bottom corners
    body = "M3 21.5V4.5A2.5 2.5 0 0 1 5.5 2h6A2.5 2.5 0 0 1 14 4.5V8.5h4.5A2.5 2.5 0 0 1 21 11v10.5Z"
    out = [P(body).f, line(14, 8.5, 14, 21.5).oo]
    for y in (6.5, 10.5, 14.5):
        out += [dot(6.5, y).k, dot(10.5, y).k]
    for y in (13, 17):
        out.append(dot(17.5, y).k)
    return out

# ---------------------------------------------------------------- vehicles (front views, shared wheels)
WHEEL_W, WHEEL_H, BASE = 3.5, 3, 18.5
def wheel(x, base=BASE):
    """Wheel / tyre stub under a front-view vehicle, left edge at x (same size on car and bus)."""
    d = "M%s %sv%sa1.25 1.25 0 0 0 1.25 1.25h1a1.25 1.25 0 0 0 1.25-1.25V%s" % (
        fmt(x), fmt(base), fmt(WHEEL_H - 1.25), fmt(base))
    return [P(d).oo, P(d + "Z").f.fo]

@icon("car", C, "vehicle drive auto transport")
def _():
    # car is 3 units shorter than the bus, so it is centred in the tile (wheels sit 1 higher)
    # roof: same side slope as before, top corners now true r 2 fillets tangent to the sides
    vx = 1.65 / 4.6 * 6
    roof = rpoly([(5.5, 9.5), (5.5 + vx, 3.5), (18.5 - vx, 3.5), (18.5, 9.5)], 2, closed=False).d
    windshield = rpoly([(7.5, 8.75), (8.6, 5.25), (15.4, 5.25), (16.5, 8.75)], [0.6, 1.0, 1.0, 0.6])
    return [rect(3, 9.5, 18, 8, 2.5).f, P(roof).oo, P(roof + "Z").f.fo,
            windshield.h.fo,
            dot(7, 13.5).k, dot(17, 13.5).k] + wheel(5.5, 17.5) + wheel(15, 17.5)

def wheel_on(x, ys):
    """Wheel whose two sides start exactly on the body edge at heights ys = (left, right)."""
    d = "M%s %sV%sa1.25 1.25 0 0 0 1.25 1.25h1a1.25 1.25 0 0 0 1.25-1.25V%s" % (
        fmt(x), fmt(ys[0]), fmt(BASE + WHEEL_H - 1.25), fmt(ys[1]))
    return [P(d).oo, P(d + "Z").f.fo]

@icon("bus", C, "vehicle transit public transport")
def _():
    # body 14 wide (5..19, as train) so the mirror drops at x 2 / 22 keep a clear 3 from the walls
    # (they were 2.25 off and closed up at width 2); window 8 wide (as train) keeps its 3 margin,
    # lights 3.5 in from the walls
    x0, x1, r = 5, 19, 2.5
    yc = 18.5 - r + math.sqrt(r * r - (x0 + r - 6.5) ** 2)     # body edge on the corner arc at x 6.5
    return [rect(x0, 2, x1 - x0, 16.5, r).f, rect(8, 5, 8, 6.5, 1.5).oo, rect(8, 5, 8, 6.5, 1.5).h.fo,
            dot(8.5, 15).k, dot(15.5, 15).k,
            P("M5 6.5H3a1 1 0 0 0-1 1V10"), P("M19 6.5h2a1 1 0 0 1 1 1V10")] + \
        wheel_on(6.5, (yc, BASE)) + wheel_on(14, (BASE, yc))   # outer wheel sides start on the corner arc

@icon("train", C, "railway metro subway transport")
def _():
    return [rect(5, 2, 14, 16.5, 4.5).f, rect(8, 5.5, 8, 6, 1.5).oo, rect(8, 5.5, 8, 6, 1.5).h.fo,
            dot(9, 15).k, dot(15, 15).k,
            # rails start exactly on the r 4.5 corner arcs (were 0.03 below them)
            line(*meet_circle(9, 18.5, 7, 21.75, 9.5, 14, 4.5), 7, 21.75),
            line(*meet_circle(15, 18.5, 17, 21.75, 14.5, 14, 4.5), 17, 21.75)]

@icon("plane", C, "flight airplane travel airport")
def _():
    pts = [(14, 9), (20.25, 12.6), (20.25, 15.25), (14, 13.75), (14, 18), (16.25, 19.75), (16.25, 21.25),
           (12, 20.25), (7.75, 21.25), (7.75, 19.75), (10, 18), (10, 13.75), (3.75, 15.25), (3.75, 12.6), (10, 9)]
    rr = [1, 1, 0.75, 1, 1, 0.75, 0.75, 1, 0.75, 0.75, 1, 1, 0.75, 1, 1]
    body = rpoly(pts, rr, closed=False)
    d = body.d + "V5a2 2 0 0 1 4 0Z"
    return [T(P(d), 1.25, -1.25, rot=45).f]

@icon("bike", C, "bicycle cycle ride sport")
def _():
    # round 4: bottom bracket raised 4.25 above the axles so every tube clears both rims by >= 3
    # (on the axle line it sat 2 from each rim and the down tube passed 1.06 from the front rim);
    # chain stay and down tube now meet at a clear 34 deg corner; frame is one closed polygon.
    R, F = (6, 16.25), (18, 16.25)
    B, S, H = (12, 12.5), (9, 7), (14.5, 7)
    yt = 4
    post = (S[0] + (S[0] - B[0]) * (S[1] - yt) / (B[1] - S[1]), yt)     # seat post = seat tube extended
    stem = (H[0] + (H[0] - F[0]) * (H[1] - yt) / (F[1] - H[1]), yt)     # stem = fork extended
    return [circ(*R, 4), circ(*F, 4), pg(*R, *S, *H, *B), line(*B, *S),
            line(*S, *post), line(post[0] - 1.5, yt, post[0] + 1.5, yt), pl(*F, *H, *stem, stem[0] + 2, yt)]

@icon("ship", C, "boat cruise ferry sea travel")
def _():
    return [rpoly([(2.5, 12.5), (21.5, 12.5), (18.5, 17), (5.5, 17)], [1, 1, 1.5, 1.5]).f,
            P("M7 12.5V9a1.5 1.5 0 0 1 1.5-1.5h7A1.5 1.5 0 0 1 17 9v3.5").oo,
            rect(7, 7.5, 10, 5, 1.5).f.fo, line(12, 2.75, 12, 7.5),
            P("M2.5 20.75q2.375-1.5 4.75 0t4.75 0t4.75 0t4.75 0")]

@icon("anchor", C, "marine harbor dock sea")
def _():
    return [circ(12, 4.75, 2.25), line(12, 7, 12, 21.5), line(8, 10.25, 16, 10.25),
            P("M4 13.5a8 8 0 0 0 16 0"),
            # round 4: open chevron barbs left their inner leg end 1.5 off the arc; solid flukes close it
            pg(2.25, 15.25, 4, 13.5, 5.75, 15.25).f, pg(18.25, 15.25, 20, 13.5, 21.75, 15.25).f]

@icon("fuel", C, "gas station petrol pump energy")
def _():
    bo = "M4 21.5V4.5A2 2 0 0 1 6 2.5h5.5a2 2 0 0 1 2 2v17"
    return [P(bo).oo, P(bo + "Z").f.fo, line(2, 21.5, 15.5, 21.5),   # overhang 2 each side, as hospital
            line(4, 10, 13.5, 10).oo, line(5.75, 10, 11.75, 10).k.fo,
            P("M13.5 9H15.5a2 2 0 0 1 2 2v6.25a1.75 1.75 0 0 0 3.5 0V8.25L18.75 6")]

@icon("parking", C, "car park lot garage")
def _():
    return [rect(3, 3, 18, 18, 3).f, P("M9 17V7h3.75a3.25 3.25 0 0 1 0 6.5H9").k]

@icon("luggage", C, "suitcase travel baggage trip")
def _():
    # upright wheeled case: portrait body 13 x 14, handle 5 wide, stripes centred on the body
    return [rect(5.5, 6, 13, 14, 2.5).f, P("M9.5 6V4a1.5 1.5 0 0 1 1.5-1.5h2A1.5 1.5 0 0 1 14.5 4V6"),
            line(9.5, 9.5, 9.5, 16.5).k, line(14.5, 9.5, 14.5, 16.5).k,
            line(8.5, 20, 8.5, 21.75), line(15.5, 20, 15.5, 21.75)]

@icon("tent", C, "camping outdoor shelter trip")
def _():
    # round 4: tent 1 narrower each side so the ground line overhangs the corners by 2 (was 1: bumps
    # at the filleted corners); door still parallel to the sides; ground drawn last so the filled
    # door hole no longer cuts it to a half-width sliver
    # round 5: the walls now land on the ground as plain line ends exactly on its centreline (the r 1
    # filleted bottom corners showed as little nubs where they sat on the ground line); slope 1:2,
    # door flap parallel to the walls with its feet 4.5 in from theirs; apex 3 / ground 19 so the ink
    # (rounded apex top at 3.8) is centred
    L, A, R = (4, 19), (12, 3), (20, 19)
    door = (8.5, 19, 12, 12, 15.5, 19)
    return [rpoly([L, A, R], [0, 1.25, 0], closed=False).oo, rpoly([L, A, R], [0, 1.25, 0]).f.fo,
            pl(*door).oo, pg(*door).h.fo, line(2, 19, 22, 19)]

# ================================================================ time
@icon("clock", C, "time hour watch schedule")
def _(): return [circ(12, 12, 10).f, pl(12, 6.5, 12, 12, 15.5, 14).k]

@icon("alarm-clock", C, "wake time morning reminder")
def _():
    return [circ(12, 13, 8).f, pl(12, 8.5, 12, 13, 14.75, 14.5).k,
            line(2.5, 6, 5.5, 3), line(21.5, 6, 18.5, 3),
            line(6.841, 19.114, 5.25, 21), line(17.159, 19.114, 18.75, 21)]   # legs radial, start exactly on the ring

@icon("timer", C, "stopwatch countdown time duration")
def _():
    return [circ(12, 13.5, 8.5).f, line(12, 2.5, 12, 5), line(9.5, 2.5, 14.5, 2.5),
            line(18.01, 7.49, 19.75, 5.75), line(12, 13.5, 12, 8.75).k]   # hand 0.56 r, as clock / alarm-clock

@icon("hourglass", C, "wait time loading sand")
def _():
    # round 4: waist 3 wide (was 2.5: closed up at 2) and sand line 3 above the base (was 2.75);
    # end bars overhang the glass by 2 on purpose
    g = ("M6.5 2.5h11v3c0 2.5-1.75 4.4-4 6.5 2.25 2.1 4 4 4 6.5v3h-11v-3c0-2.5 1.75-4.4 4-6.5"
         "C8.25 9.9 6.5 8 6.5 5.5Z")
    return [line(4.5, 2.5, 19.5, 2.5), line(4.5, 21.5, 19.5, 21.5), P(g).f, line(9.5, 18.5, 14.5, 18.5).k]

# ---------------------------------------------------------------- calendar family
def calendar():
    return [rect(3, 4, 18, 17.5, 2.5).f,
            line(3, 10, 21, 10).oo, line(4.75, 10, 19.25, 10).k.fo,
            line(8, 2, 8, 6).oo, line(16, 2, 16, 6).oo, line(8, 2, 8, 4.5).fo, line(16, 2, 16, 4.5).fo]

@icon("calendar", C, "date schedule event month")
def _(): return calendar()

@icon("calendar-days", C, "date schedule month grid")
def _():
    return calendar() + [dot(x, y).k for y in (13.75, 17.75) for x in (8, 12, 16)]

@icon("calendar-check", C, "date scheduled confirmed done")
def _(): return calendar() + [pl(9, 15.75, 11, 17.75, 15, 13.75).k]

@icon("calendar-plus", C, "date add event new")
def _(): return calendar() + [line(12, 13.25, 12, 18.25).k, line(9.5, 15.75, 14.5, 15.75).k]

@icon("calendar-x", C, "date cancel remove event")
def _(): return calendar() + [line(9.75, 13.5, 14.25, 18).k, line(14.25, 13.5, 9.75, 18).k]
