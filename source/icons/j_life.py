from kit import *
from icons._shared import *
import math
import pathops as po
C = "Life & Objects"

# ---------------------------------------------------------------- helpers (local)
def pip(x, y, r=1.0):
    """Solid round spot (pip, chip, pepperoni). Outline: a filled disc. Filled: punched out."""
    e = _Pip(circ(x, y, r).d, closed=True).oo
    e.pip = (x, y, r)
    return [e, circ(x, y, r).k.fo, circ(x, y, r).h.fo]

class _Pip(El):
    """Outline pip drawn as one unstroked disc of radius r + w/2 (same ink as a stroked disc, but a
    stroked circle with r < w/2 rasterises with a pin-hole in its centre)."""
    def svg(self, w):
        x, y, r = self.pip
        return '<circle cx="%g" cy="%g" r="%g" fill="currentColor" stroke="none"/>' % (x, y, round(r + w / 2, 3))

def closed(d):
    """Open path for the outline, same path closed + filled for the filled style."""
    return [P(d).oo, P(d.rstrip() + "Z").f.fo]

def shape_op(a, b, op=po.PathOp.DIFFERENCE):
    r = po.op(to_path(a.d), to_path(b.d), op, fix_winding=True); r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

def arc_pts(cx, cy, r, a0, a1, n=6):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

# ---------------------------------------------------------------- home & food
@icon("bed", C, "sleep bedroom hotel rest night")
def _():
    # Grounded bed: headboard left, cozy pillow cleanly spaced above mattress rail, plump blanket right,
    # and BOTH left & right sturdy legs visible in both outline and filled
    blanket_o = P("M11.0 16.5V10.75A1.5 1.5 0 0 1 12.5 9.25H18.5A3 3 0 0 1 21.5 12.25V16.5")
    blanket_f = P("M11.0 16.5V10.75A1.5 1.5 0 0 1 12.5 9.25H18.5A3 3 0 0 1 21.5 12.25V16.5Z")
    return [line(2.5, 6.0, 2.5, 19.5), line(2.5, 16.5, 21.5, 16.5), line(21.5, 16.5, 21.5, 19.5),
            circ(6.75, 12.0, 1.75).f,
            blanket_o.oo, blanket_f.f.fo]

@icon("bath", C, "bathtub bathroom wash shower")
def _():
    # round 4: rim overhangs the tub by 2 (as the ground lines); legs start exactly on the corner arcs
    # (were 0.39 below them: a bump under the tub)
    return [line(2, 11.5, 22, 11.5),
            closed("M4 11.5v3a5 5 0 0 0 5 5h6a5 5 0 0 0 5-5v-3"),
            line(7.173, 19.154, 6, 21.5), line(16.827, 19.154, 18, 21.5),
            P("M6 11.5V5.25A2.75 2.75 0 0 1 8.75 2.5c1.35 0 2.5 1 2.7 2.3")]

@icon("sofa", C, "couch furniture living room lounge")
def _():
    seat = ("M2 18v-6a2.5 2.5 0 0 1 5 0V14.5h10v-2.5a2.5 2.5 0 0 1 5 0v6"
            "a1.5 1.5 0 0 1-1.5 1.5h-17A1.5 1.5 0 0 1 2 18Z")
    back = "M4.5 9.5V7A2.5 2.5 0 0 1 7 4.5h10a2.5 2.5 0 0 1 2.5 2.5V9.5"
    return [P(back).oo, P(back + "V14.5H4.5Z").f.fo, P(seat).F]

@icon("lamp", C, "light table lamp shade interior")
def _():
    return [rpoly([(8, 3), (16, 3), (19.5, 11.5), (4.5, 11.5)], [1.25, 1.25, 1, 1]).f,
            line(12, 11.5, 12, 21), line(7.5, 21, 16.5, 21)]

@icon("door", C, "entrance exit room open")
def _():
    # round 5: redrawn as an open door (a plain slab on a line read as a box/tombstone, its dot handle
    # vanished at 16 px). Doorway = hospital's portrait frame (15 x 19, r 2.5) on the same ground line
    # (overhang 2); the leaf swings in on the left jamb, seen from floor level: its top starts exactly
    # where the frame's corner arc ends (4.5, 5) and drops 3 to the free edge, its bottom stays on the
    # ground (a rising bottom edge left a needle wedge against the ground line in filled); free edge
    # T-joins the ground, 6 clear of the right jamb; handle 3.5 in from the free edge (at 3 the dot
    # left a hairline gap at width 2), at the free edge's mid-height
    fr = "M4.5 21.5V5A2.5 2.5 0 0 1 7 2.5h10A2.5 2.5 0 0 1 19.5 5V21.5"
    leaf = [(4.5, 5), (13.5, 8), (13.5, 21.5), (4.5, 21.5)]
    return [P(fr), rpoly(leaf, [0, 1, 0, 0]).f, line(2.5, 21.5, 21.5, 21.5), dot(10, 14.5).k]

@icon("coffee", C, "mug cup drink tea cafe hot")
def _():
    steam = "M%s 3c-1 .75-1 1.5 0 2.25s1 1.5 0 2.25"
    return [P("M3.5 10.5h12.5v5a5 5 0 0 1-5 5H8.5a5 5 0 0 1-5-5Z").f,
            P("M16 11.75h1.25a3 3 0 0 1 0 6H%.3f" % (11 + math.sqrt(25 - 2.25 ** 2))),   # handle ends on the cup arc
            P(steam % 7.75), P(steam % 11.75)]

@icon("utensils", C, "fork knife restaurant food dining eat")
def _():
    # round 5: matched pair, both 2.5..21.5, each handle centred under its head. Knife blade is now a
    # closed shape (straight back, curved edge, r 1 heel) with the handle T-joined at the centre of its
    # flat bottom (was an open blade whose edge stopped in mid-air beside the handle)
    blade = "M19.5 12V2.5C17.25 3.5 15.5 6 15.5 9.5V12a1 1 0 0 0 1 1h2a1 1 0 0 0 1-1Z"
    return [P("M4.5 2.5V7a3 3 0 0 0 6 0V2.5"), line(7.5, 2.5, 7.5, 21.5),
            P(blade).f, line(17.5, 13, 17.5, 21.5)]

@icon("pizza", C, "slice food fast food italian")
def _():
    # round 4: tip is a true r1 fillet between the two sides (was a 1.8-wide arc meeting them at 4 deg);
    # crust line ends exactly on the sides (outline) and runs right through them (filled);
    # pips r 0.5 placed so every pip keeps >= 1 white / solid at width 2 (r 0.8 pips nearly touched)
    dx, dy = 12.9 - 21.25, 20.7 - 6.25                 # right side direction (30 deg off vertical)
    vy = 6.25 + dy * (12 - 21.25) / dx                 # sides meet at (12, vy)
    a = math.atan2(-dx, dy)                            # half angle of the tip
    tl = 1 / math.tan(a)                               # tangent length for r 1
    ux, uy = -dx / math.hypot(dx, dy), -dy / math.hypot(dx, dy)
    tx, ty = 12 + ux * tl, vy + uy * tl
    outer = "M2.75 6.25Q12 .25 21.25 6.25L%.3f %.3fA1 1 0 0 1 %.3f %.3fZ" % (tx, ty, 24 - tx, ty)
    k = 2.3 / 49                                       # crust: y = 7.8 + k (x - 12)^2
    xe = 19
    for _ in range(20):                                # where it meets the side (y ~10.1)
        xe = 21.25 + dx * (7.8 + k * (xe - 12) ** 2 - 6.25) / dy
    def crust(h):
        ye = 7.8 + k * h * h
        return "M%.3f %.3fQ12 %.3f %.3f %.3f" % (12 - h, ye, 15.6 - ye, 12 + h, ye)
    return [P(outer).f, P(crust(xe - 12)).oo, P(crust(9)).k.fo] + pip(10, 11.75, 0.5) + pip(12, 15.25, 0.5)

def _lens(bx, by, tx, ty, h):
    """Pointed leaf (apple): two equal circular arcs from base to tip, half-width h."""
    L = math.hypot(tx - bx, ty - by); r = (L * L / 4 + h * h) / (2 * h)
    return "M%g %gA%.3f %.3f 0 0 1 %g %gA%.3f %.3f 0 0 1 %g %gZ" % (bx, by, r, r, tx, ty, r, r, bx, by)

def _solid(d):
    """Small closed part that is solid in the outline style too (like the pips)."""
    e = P(d).f
    e._svg = '<path d="%s" fill="currentColor"/>' % d
    return e

@icon("apple", C, "fruit food healthy nutrition")
def _():
    # round 5: the leaf no longer floats: it grows from the stem's tip (its base point IS the stem's end,
    # so the stem's cap sits inside the leaf's base join). Body exactly mirror-symmetric, 17 x 13.5,
    # shoulders lowered 0.75 so the leaf clears them by > 3. Leaf drawn solid in both styles: a hollow
    # leaf this small closed to a slit at width 2
    b = ("M12 9.25C10.9 8.5 9.75 8 8.25 8C5.25 8 3.5 10.5 3.5 14C3.5 18 6.25 21.5 9 21.5"
         "C10.25 21.5 10.75 21 12 21C13.25 21 13.75 21.5 15 21.5C17.75 21.5 20.5 18 20.5 14"
         "C20.5 10.5 18.75 8 15.75 8C14.25 8 13.1 8.5 12 9.25Z")
    # leaf: 5.1 long, half-width 1.35; top centreline at y 2.12, 3.12 clear of the right shoulder
    return [P(b).f, P("M12 9.25C12 7 12.5 5.25 13.5 4"), _solid(_lens(13.5, 4, 18.5, 3, 1.35))]

@icon("wine", C, "glass drink alcohol bar")
def _():
    # round 4: the sides are now true tangents of the bowl circle (met it with a 3.4 deg kink)
    bowl = "M6.5 2.5h11L17.739 6.398A5.75 5.75 0 1 1 6.261 6.398Z"
    return [P(bowl).f, line(6.25, 6.75, 17.75, 6.75).oo, line(8.5, 6.75, 15.5, 6.75).k.fo,
            line(12, 12.5, 12, 21.5), line(7.5, 21.5, 16.5, 21.5)]

@icon("cake", C, "birthday party celebration dessert")
def _():
    wave = "M3 15c1.5 0 1.5 1.5 3 1.5s1.5-1.5 3-1.5 1.5 1.5 3 1.5 1.5-1.5 3-1.5 1.5 1.5 3 1.5 1.5-1.5 3-1.5"
    wk = "M6 16.5c1.5 0 1.5-1.5 3-1.5s1.5 1.5 3 1.5 1.5-1.5 3-1.5 1.5 1.5 3 1.5"
    out = [rect(3, 10.5, 18, 10.5, 2.5).f, P(wave).oo, P(wk).k.fo]
    for x in (7.5, 12, 16.5):
        out += [line(x, 7, x, 10.5), dot(x, 3.75)]
    return out

@icon("ice-cream", C, "cone dessert sweet summer gelato")
def _():
    scoop = "M5.25 9.75a6.75 6.75 0 0 1 13.5 0c0 1.25-.9 2-2 2h-9.5c-1.1 0-2-.75-2-2Z"
    cone = [(7.5, 11.75), (16.5, 11.75), (12, 21.5)]
    return [P(scoop).f, pl(7.5, 11.75, 12, 21.5, 16.5, 11.75).oo,
            rpoly(cone, [0.5, 0.5, 1.25]).f.fo,
            line(3.5, 11.75, 20.5, 11.75).k.R.fo]

@icon("cookie", C, "biscuit snack sweet dessert cookies")
def _():
    # round 5: the bite meets the rim with two r 1.25 fillets (circles tangent to both the r 10 rim and
    # the r 4.25 bite) instead of two sharp corners; bite a little deeper; five equal chips (r 1) spread
    # evenly over the cookie, each >= 3 clear of the rim and the bite (was four, bunched on the left)
    cx, cy, R = 12.0, 12.0, 10.0
    bx, by, rb, f = 19.5, 4.5, 4.25, 1.25
    d = math.hypot(bx - cx, by - cy); r1, r2 = R - f, rb + f
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(r1 * r1 - a * a)
    ux, uy = (bx - cx) / d, (by - cy) / d
    mx, my = cx + a * ux, cy + a * uy
    fb, fa = (mx + h * uy, my - h * ux), (mx - h * uy, my + h * ux)   # fillet centres: before / after the bite (clockwise)
    def rim(F): return (cx + (F[0] - cx) * R / r1, cy + (F[1] - cy) * R / r1)
    def bite(F): return (bx + (F[0] - bx) * rb / r2, by + (F[1] - by) * rb / r2)
    p = lambda q: "%.3f %.3f" % q
    body = ("M" + p(rim(fa)) + "A10 10 0 1 1 " + p(rim(fb)) + "A%g %g 0 0 1 %s" % (f, f, p(bite(fb))) +
            "A%g %g 0 0 0 %s" % (rb, rb, p(bite(fa))) + "A%g %g 0 0 1 %s" % (f, f, p(rim(fa))) + "Z")
    out = [P(body).f]
    for x, y in ((8.5, 8), (12.75, 11.25), (7.25, 14), (16.25, 15.25), (11.25, 17)):
        out += pip(x, y)
    return out

# ---------------------------------------------------------------- health
HEART = ("M16.5 3.75C19.15 3.75 21.25 5.9 21.25 8.6C21.25 14.25 13.75 19.25 12 20.25"
         "C10.25 19.25 2.75 14.25 2.75 8.6C2.75 5.9 4.85 3.75 7.5 3.75C9.5 3.75 11.15 4.9 12 6.6"
         "C12.85 4.9 14.5 3.75 16.5 3.75Z")  # = a_core heart

@icon("heart-pulse", C, "health heartbeat cardio pulse medical vital")
def _():
    return [P(HEART).f, pl(6.75, 11.5, 8.75, 11.5, 10.5, 9.25, 13.25, 14.5, 15, 11.5, 17.25, 11.5).k]   # ends and peak 3 clear of the heart

@icon("stethoscope", C, "doctor medical health exam checkup")
def _():
    return [P("M5.75 3.25H4.5a.75.75 0 0 0-.75.75V8.5a4.25 4.25 0 0 0 8.5 0V4a.75.75 0 0 0-.75-.75h-1.25"),
            P("M8 12.75V15.5a5 5 0 0 0 10 0v-1.75"), circ(18, 11.25, 2.5).f]

@icon("pill", C, "capsule medicine drug pharmacy tablet")
def _():
    # band: exact T-joins in outline; in filled the knock-out runs right through both edges
    return T([rect(2.5, 8.5, 19, 7, 3.5).f, line(12, 8.5, 12, 15.5).oo, line(12, 6, 12, 18).k.fo],
             rot=-45)   # same length as bandage

@icon("syringe", C, "injection vaccine needle shot medical")
def _():
    # round 4: barrel's left end is square and sits on the flange (its rounded corners made notches
    # against the flange); the scale marks run through the barrel's edge in filled
    els = [line(1.5, 9, 1.5, 15), line(1.5, 12, 6, 12), line(6, 7.5, 6, 16.5),
           P("M6 9H16a1.5 1.5 0 0 1 1.5 1.5v3a1.5 1.5 0 0 1-1.5 1.5H6Z").f,
           line(10, 9, 10, 11.5).oo, line(13.5, 9, 13.5, 11.5).oo,
           line(10, 6.5, 10, 11.5).k.fo, line(13.5, 6.5, 13.5, 11.5).k.fo,
           line(17.5, 12, 23, 12)]
    return T(els, rot=-45, dx=0.75, dy=-0.75)   # plunger end is the heavy end: centre the ink

@icon("hospital", C, "clinic medical building health emergency")
def _():
    b = "M4.5 21.5V5A2.5 2.5 0 0 1 7 2.5h10A2.5 2.5 0 0 1 19.5 5v16.5"
    return closed(b) + [line(2.5, 21.5, 21.5, 21.5),
            line(12, 6, 12, 11).k, line(9.5, 8.5, 14.5, 8.5).k,
            P("M9.75 21.5V18a2.25 2.25 0 0 1 4.5 0v3.5").oo, P("M9.75 23.5V18a2.25 2.25 0 0 1 4.5 0v5.5Z").h.fo]

@icon("bandage", C, "plaster band-aid first aid wound adhesive")
def _():
    els = [rect(2.5, 8, 19, 8, 4).f, line(8.5, 8, 8.5, 16).oo, line(15.5, 8, 15.5, 16).oo,
           line(8.5, 5.5, 8.5, 18.5).k.fo, line(15.5, 5.5, 15.5, 18.5).k.fo, dot(12, 12).k]   # as pill
    return T(els, rot=-45)

def _brain_half():
    """Left hemisphere: four lobes merged, clipped at the midline."""
    h = union_shape(circ(8.5, 6.25, 3.75), circ(5.5, 10.75, 3.25), circ(5.75, 15, 3.25),
                    circ(9, 17.75, 3.5), rect(7, 4, 5, 16, 0))
    r = po.op(to_path(h.d), to_path(rect(0, 0, 12, 24).d), po.PathOp.INTERSECTION, fix_winding=True)
    r.convertConicsToQuads()
    return El(path_d(r, 3), closed=True)

@icon("brain", C, "mind think psychology neurology intelligence")
def _():
    L = _brain_half()
    fold = "M8.25 9.25c-1 .9-1 2 0 2.75s1 1.9 0 2.75"   # 3 clear of the midline (was 2.5)
    return [L.f, flipx(L).f, line(12, 4, 12, 20).oo, line(12, 1, 12, 23).k.fo,
            P(fold).k, flipx(P(fold)).k]

def _qx(p0, c, p1, y):
    """x on quadratic segment p0-c-p1 at height y."""
    a = p0[1] - 2 * c[1] + p1[1]; b = 2 * (c[1] - p0[1]); k = p0[1] - y
    ts = [-k / b] if abs(a) < 1e-9 else [(-b + s * math.sqrt(max(b * b - 4 * a * k, 0))) / (2 * a) for s in (1, -1)]
    for t in ts:
        if -1e-9 <= t <= 1 + 1e-9:
            return (1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c[0] + t * t * p1[0]

@icon("dna", C, "genetics helix biology science gene")
def _():
    # strand: quadratic S-curves; extremes at y 2 / 12 / 22, crossings at y 7 / 17
    segs = [((7, 2), (7, 5), (12, 7)), ((12, 7), (17, 9), (17, 12)),
            ((17, 12), (17, 15), (12, 17)), ((12, 17), (7, 19), (7, 22))]
    a = "M7 2" + "".join("Q%g %g %g %g" % (*c, *e) for _, c, e in segs)
    lens = "M12 7Q17 9 17 12T12 17Q7 15 7 12T12 7Z"
    def hw(y):
        for s0, c, e in segs:
            if min(s0[1], e[1]) <= y <= max(s0[1], e[1]):
                return abs(_qx(s0, c, e, y) - 12)
    out = [P(a).oo, flipx(P(a)).oo, P(a).fo, flipx(P(a)).fo, P(lens).f.fo]
    for y in (10.25, 13.75):
        w = hw(y)
        out += [line(12 - w, y, 12 + w, y).oo, line(13.5 - w, y, w + 10.5, y).k.fo]
    # round 4: the end rungs (y 3.25 / 20.75) left the strand tips as 1.25 stubs past them; dropped,
    # so outline and filled both show the two rungs inside the middle loop
    return out

@icon("accessibility", C, "a11y universal access disability inclusive")
def _():
    return [circ(12, 12, 10).f, dot(12, 6.75).k,
            pl(7.25, 8.75, 12, 10.5, 16.75, 8.75).k, line(12, 10.5, 12, 13.5).k,
            pl(8.5, 17.75, 12, 13.5, 15.5, 17.75).k]

# ---------------------------------------------------------------- personal
@icon("glasses", C, "spectacles eyewear vision reading")
def _():
    # Temples leave each lens tangentially and curve softly inward at the earpieces.
    cx, cy, r = 6.5, 14.5, 4.0
    a = math.radians(194)
    p0 = (cx + r * math.cos(a), cy + r * math.sin(a))
    tx, ty = -math.sin(a), math.cos(a)
    p1 = (p0[0] + 7.4 * tx, p0[1] + 7.4 * ty)
    p2 = (p1[0] + 2.6, p1[1] - 0.1)
    tL = rpoly([p0, p1, p2], 1.75, closed=False)
    return [circ(6.5, 14.5, 4).f, circ(17.5, 14.5, 4).f,
            P("M10.469 14a1.531 1.531 0 0 1 3.062 0"), tL, flipx(tL)]

@icon("shirt", C, "t-shirt clothes clothing apparel fashion")
def _():
    pts = [(9.25, 3), (2.75, 6), (4.5, 11.25), (6.5, 10.25), (6.5, 21), (17.5, 21), (17.5, 10.25),
           (19.5, 11.25), (21.25, 6), (14.75, 3)]
    body = rpoly(pts, [0, 1.25, 1, 1, 2, 2, 1, 1, 1.25, 0], closed=False)
    return [P(body.d + "A2.9 2.9 0 0 1 9.25 3Z").f]

@icon("paw-print", C, "pet dog cat animal footprint")
def _():
    pad = ("M12 12.25c-2.75 0-6 3.75-6 6.25 0 1.85 1.3 3 3 3 1.2 0 1.75-.5 3-.5s1.8.5 3 .5"
           "c1.7 0 3-1.15 3-3 0-2.5-3.25-6.25-6-6.25Z")
    toe = lambda x, y, rx, ry, rot: T(ell(x, y, rx, ry), rot=rot, cx=x, cy=y)
    # round 4: toes 0.95 size and nudged so every toe keeps >= 3 from the pad and its neighbours
    # (were 2.55 / 2.72 / 2.96: closed up at 2)
    toes = [toe(4.25, 10.5, 1.805, 2.28, -25), toe(8.5, 4.75, 1.9, 2.47, -10),
            toe(15.5, 4.75, 1.9, 2.47, 10), toe(19.75, 10.5, 1.805, 2.28, 25)]
    return [P(pad).f] + [t.f for t in toes]

@icon("dumbbell", C, "gym fitness weight workout exercise training")
def _():
    out = [line(8.5, 12, 15.5, 12)]
    for s in (1, -1):
        # small plate: square inner end sitting on the big plate (its round corners notched it)
        small = "M5 8.5H3.5A1.5 1.5 0 0 0 2 10v4a1.5 1.5 0 0 0 1.5 1.5H5"
        out += T([P(small).oo, P(small + "Z").f.fo, rect(5, 5.5, 3.5, 13, 1.75).f], sx=s, sy=1)
    return out

@icon("ball", C, "sport tennis game play")
def _():
    # round 4: seams end exactly on the ring (outline); in filled they run on, along their own tangent,
    # right through the ring (they stopped on it and left slivers)
    y0 = 12 - math.sqrt(100 - 6.75 ** 2)        # seam x 5.25 is 6.75 off the centre
    seam = "M5.25 %.3fC7.65 6.7 9 9.2 9 12S7.65 17.3 5.25 %.3f" % (y0, 24 - y0)
    ext = "M3.746 3.306L5.25 4.6C7.65 6.7 9 9.2 9 12S7.65 17.3 5.25 19.4L3.746 20.694"
    return [circ(12, 12, 10).f, P(seam).oo, flipx(P(seam)).oo, P(ext).k.fo, flipx(P(ext)).k.fo]

@icon("dice", C, "game random chance board games roll")
def _():
    out = [rect(3, 3, 18, 18, 3).f]
    for x, y in ((7.75, 7.75), (16.25, 7.75), (12, 12), (7.75, 16.25), (16.25, 16.25)):
        out += pip(x, y, 0.9)
    return out

@icon("graduation-cap", C, "education school university student academic diploma")
def _():
    base = "M6.5 11.75V16.5c0 1.66 2.46 3 5.5 3s5.5-1.34 5.5-3v-4.75"
    # round 4: side corners r 0.75 so the tassel starts on the straight edge, exactly on it
    # (it started 0.6 short of the r 1.5 corner arc)
    dia = rpoly([(12, 4.5), (22, 9.5), (12, 14.5), (2, 9.5)], [1.5, 0.75, 1.5, 0.75])
    return [P(base).oo, P(base + "L12 14.5Z").f.fo, dia.F, line(20.5, 10.25, 20.5, 15)]

@icon("carrot", C, "vegetable food healthy veggie")
def _():
    body = rpoly([(6.75, 9), (17.25, 9), (12, 24.25)], [2.25, 2.25, 1.25])
    els = [body.f, line(12, 9, 12, 2.25), P("M12 9C12 6.5 13.5 4.5 16 3.75"), P("M12 9C12 6.5 10.5 4.5 8 3.75"),   # 3.2 from the centre tip
           # ridges start exactly on the body edge (outline) / notch it (filled)
           line(6.75 + 3 / 15.25 * 5.25, 12, 10.5, 12).oo, line(6, 12, 10.5, 12).k.fo,
           line(17.25 - 6.5 / 15.25 * 5.25, 15.5, 12.5, 15.5).oo, line(17, 15.5, 12.5, 15.5).k.fo]
    return T(els, rot=45, dx=-1, dy=1)

@icon("fish", C, "seafood animal sea ocean food aquarium")
def _():
    b = "M2.75 12C4.75 8.4 7.75 6.5 11 6.5s5.75 2.1 6.75 5.5C16.75 15.4 14.25 17.5 11 17.5S4.75 15.6 2.75 12Z"
    # round 4: tail tip sharp so it meets the body's corner exactly (r 0.5 left it 0.19 off);
    # eye 1.1 clear of the body at 2 (was 0.6)
    tail = rpoly([(17.75, 12), (21.5, 8), (21.5, 16)], [0, 1, 1])
    return [P(b).f, tail.f, dot(7.75, 11.25).k]
