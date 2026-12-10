from kit import *
from icons._shared import *
import math
C = "Commerce & Security"

# ---------------------------------------------------------------- local helpers
def arc_outside(cx, cy, r, ox, oy, orr, gap):
    """Arc of circle (cx,cy,r) that stays at least `gap` outside circle (ox,oy,orr)."""
    d = math.hypot(ox - cx, oy - cy)
    R = orr + gap
    # angle (from c towards o) where |p - o| = R
    cosv = (r * r + d * d - R * R) / (2 * r * d)
    half = math.degrees(math.acos(max(-1, min(1, cosv))))
    base = math.degrees(math.atan2(oy - cy, ox - cx))
    return arc(cx, cy, r, base + half, base + 360 - half)

def bigdot(x, y, r=1.0):
    e = circ(x, y, r).f
    e._svg = '<circle cx="%s" cy="%s" r="%s" fill="currentColor"/>' % tuple("%g" % v for v in (x, y, r))
    return e

# ---------------------------------------------------------------- shopping
CART_BODY = "M2.5 3h1.75a1.25 1.25 0 0 1 1.22.98L6 6.5"
def _cart():
    # round 4: corner at the handle end is sharp, so the handle runs straight into the basket's left edge
    return [P(CART_BODY), rpoly([(6, 6.5), (21.25, 6.5), (19.75, 14), (7.6, 14)], [0, 1.5, 1.5, 1]).f,
            circ(9.5, 19.25, 1.75).f, circ(17.75, 19.25, 1.75).f]

@icon("shopping-cart", C, "cart buy checkout basket ecommerce")
def _(): return _cart()

@icon("shopping-bag", C, "bag buy purchase shop")
def _():
    return [rpoly([(5, 7), (19, 7), (20, 21.5), (4, 21.5)], [1.5, 1.5, 2.5, 2.5]).f,
            P("M8.5 7V6a3.5 3.5 0 0 1 7 0v1"), P("M8.75 11a3.25 3.25 0 0 0 6.5 0").k]

@icon("shopping-basket", C, "basket groceries buy market")
def _():
    bk = rpoly([(2.5, 10), (21.5, 10), (19.25, 20.25), (4.75, 20.25)], [1, 1, 2, 2])
    return [bk.f, pl(7.5, 10, 10.5, 3.5), pl(16.5, 10, 13.5, 3.5),
            line(9.5, 13.5, 9.5, 17).k, line(14.5, 13.5, 14.5, 17).k]

@icon("store", C, "shop storefront market retail")
def _():
    # G1-smooth vertical awning sides into 3 equal scallops (0 kink!), walls meet exact scallop curve at y=10.449
    awn = ("M4.5 3.5h15a1.5 1.5 0 0 1 1.5 1.5V8.5A3 2.25 0 0 1 15 8.5"
           "A3 2.25 0 0 1 9 8.5A3 2.25 0 0 1 3 8.5V5a1.5 1.5 0 0 1 1.5-1.5Z")
    wall_o = "M4.5 10.449V19a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V10.449"
    wall_f = "M4.5 9.5H19.5V19a2 2 0 0 1-2 2h-11a2 2 0 0 1-2-2Z"
    door = "M9.5 21V16.5a1.5 1.5 0 0 1 1.5-1.5h2a1.5 1.5 0 0 1 1.5 1.5V21"
    hole = "M9.5 22.5V16.5a1.5 1.5 0 0 1 1.5-1.5h2a1.5 1.5 0 0 1 1.5 1.5v6Z"
    return [P(wall_o).oo, P(wall_f).f.fo, P(door).oo, P(hole).h.fo, P(awn).F]

# ---------------------------------------------------------------- money
@icon("credit-card", C, "card payment debit bank")
def _():
    return [rect(2, 5, 20, 14, 2.5).f, line(2, 9.5, 22, 9.5).oo, line(4.5, 9.5, 19.5, 9.5).k.fo,
            line(6, 15, 9.5, 15).k]

@icon("wallet", C, "money purse payment funds")
def _():
    # round 4: flap rises at ~30 deg from x=10.5 (the old 15 deg crotch left a long needle of white)
    # with an exact r1.75 fillet; clasp r3.5 so the snap dot keeps 1 unit of white at width 2
    clasp = "M21.5 10h-4a3.5 3.5 0 0 0 0 7H21.5"
    flap = rpoly([(10.5, 6), (17.5, 2), (17.5, 6)], [0, 1.75, 0], closed=False)
    return [flap, rect(2.5, 6, 19, 15, 2.5).f, P(clasp).oo, P(clasp).k.fo,
            line(21.5, 9, 21.5, 18).fo, dot(17.5, 13.5).k]

@icon("banknote", C, "money cash bill payment")
def _():
    return [rect(2, 5.5, 20, 13, 2.5).f, circ(12, 12, 2.75).k, dot(5.75, 12).k, dot(18.25, 12).k]

@icon("coins", C, "money cash change currency")
def _():
    return [arc_outside(8.75, 8.75, 6.25, 15.25, 15.25, 6.25, 3).oo, circ(8.75, 8.75, 6.25).f.fo,
            circ(15.25, 15.25, 6.25).F, circ(15.25, 15.25, 3.25).k]

@icon("receipt", C, "bill invoice payment purchase")
def _():
    pts = [(5, 2.5), (19, 2.5), (19, 21.5), (16.67, 20), (14.33, 21.5), (12, 20), (9.67, 21.5), (7.33, 20), (5, 21.5)]
    return [rpoly(pts, [2, 2, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]).f,
            line(8.5, 7.5, 15.5, 7.5).k, line(8.5, 11.5, 15.5, 11.5).k, line(8.5, 15.5, 12.5, 15.5).k]

# ---------------------------------------------------------------- currency glyphs
@icon("dollar-sign", C, "money usd currency price")
def _(): return [line(12, 2.5, 12, 21.5), P("M16.75 4.5H10a3 3.75 0 0 0 0 7.5h4a3 3.75 0 0 1 0 7.5H7.25")]

@icon("euro", C, "money eur currency price")
def _():
    # elliptical C (6 x 7.5, ~0.8 of cap height), opening at +-45 deg
    a = math.radians(45); x, y = 14 + 6 * math.cos(a), 7.5 * math.sin(a)
    return [P("M%.3f %.3fA6 7.5 0 1 0 %.3f %.3f" % (x, 12 - y, x, 12 + y)), line(6, 10, 13.5, 10), line(6, 14, 13.5, 14)]

@icon("pound", C, "money gbp sterling currency price")
def _(): return [P("M17.31 7.5A4.25 4.25 0 0 0 9 8.75V15a5.625 5.625 0 0 1-2.25 4.5H17.75"), line(6.25, 12.5, 14.25, 12.5)]

@icon("yen", C, "money jpy currency price")
def _():
    return [pl(6.5, 4.5, 12, 11, 17.5, 4.5), line(12, 11, 12, 19.5), line(7.5, 12.5, 16.5, 12.5), line(7.5, 16.5, 16.5, 16.5)]

@icon("bitcoin", C, "crypto btc currency money")
def _():
    return T([P("M5.5 4.5H13a3.75 3.75 0 0 1 0 7.5"), P("M7.5 12H14a3.75 3.75 0 0 1 0 7.5H5.5"), line(7.5, 4.5, 7.5, 19.5),
            line(9.5, 2.5, 9.5, 4.5), line(13, 2.5, 13, 4.5), line(9.5, 19.5, 9.5, 21.5), line(13, 19.5, 13, 21.5)], 0.5)

@icon("percent", C, "discount sale percentage off")
def _(): return [line(5.5, 18.5, 18.5, 5.5), circ(6.75, 6.75, 2.75).f, circ(17.25, 17.25, 2.75).f]

# ---------------------------------------------------------------- savings / tools
# round 5b redraw: one pig silhouette facing right, as in a side view: a pill-shaped body 15.5 x 11
# (r 5.5), a snout 3.75 x 4.5 (r 1.5) standing out of the face, two short legs 3.5 wide (r 1.25) that
# grow out of the belly with a clear notch between them, a rounded ear leaning forward on top; the tail
# is a small free curl at the back and the eye a dot 3 behind the snout. No coin slot: inside a round
# body a short line reads as a closed eye, and the silhouette alone already says piggy bank.
PIG_PARTS = lambda: [rect(4, 7, 15.5, 11, 5.5), rect(18, 9.75, 3.75, 4.5, 1.5),
                     rect(6.25, 14, 3.5, 7, 1.25), rect(13.75, 14, 3.5, 7, 1.25),
                     rpoly([(12, 8), (14.25, 3.25), (16.75, 8.25)], [0, 1.25, 0])]

@icon("piggy-bank", C, "savings money save deposit")
def _():
    return T([union_shape(*PIG_PARTS()).f, P("M4 12.5C2.75 12.5 2 11.5 2 9.25"), dot(15.75, 11).k], 0, -0.95)

@icon("calculator", C, "math accounting finance numbers")
def _():
    out = [rect(4.5, 2, 15, 20, 2.5).f, rect(8, 5.5, 8, 3.5, 1).k]
    for y in (13.5, 17.5):
        for x in (8, 12, 16):  # 4 apart, aligned with the display (round 4)
            out.append(dot(x, y).k)
    return out

TICKET = ("M2 7A2.5 2.5 0 0 1 4.5 4.5h15A2.5 2.5 0 0 1 22 7V9.5a2.5 2.5 0 0 0 0 5V17"
          "a2.5 2.5 0 0 1-2.5 2.5h-15A2.5 2.5 0 0 1 2 17v-2.5a2.5 2.5 0 0 0 0-5Z")
@icon("ticket", C, "pass admission event coupon")
def _(): return [P(TICKET).f, dot(15, 8).k, dot(15, 12).k, dot(15, 16).k]  # perforation 4 apart (round 4)

def badge_shape():
    pts = []
    for i in range(16):
        a = math.radians(-90 + i * 22.5)
        r = 10 if i % 2 == 0 else 8.25
        pts.append((12 + r * math.cos(a), 12 + r * math.sin(a)))
    return rpoly(pts, [1.6, 1.6] * 8)

@icon("badge-percent", C, "discount sale offer deal")
def _(): return [badge_shape().f, line(9, 15, 15, 9).k, dot(9.25, 9.25).k, dot(14.75, 14.75).k]

@icon("badge-check", C, "verified approved certified")
def _(): return [badge_shape().f, pl(8.25, 12, 10.75, 14.5, 15.75, 9.5).k]

# ---------------------------------------------------------------- shipping
@icon("truck", C, "delivery shipping transport lorry")
def _():
    # round 4: outline is one silhouette whose bottom line lands on the wheels' horizontal diameters,
    # and the chassis joins wheel to wheel (the old free ends sat 1.5 off the wheels)
    pts = [(2, 4.5), (15, 4.5), (15, 8.5), (18.6, 8.5), (21.75, 12.6), (21.75, 17.5), (2, 17.5)]
    rs = [2, 2, 1, 1.75, 1.5, 2, 2]
    sil = rpoly([(4.75, 17.5), (2, 17.5), (2, 4.5), (15, 4.5), (15, 8.5), (18.6, 8.5), (21.75, 12.6),
                 (21.75, 17.5), (19.25, 17.5)], [0, 2, 2, 2, 0, 1.75, 1.5, 2, 0], closed=False)
    out = [sil.oo, line(9.25, 17.5, 14.75, 17.5).oo, line(15, 8.5, 15, 12.5).oo,
           # filled: bottom corners left sharp, so the wheel cut-outs leave blunt corners, not needles
           rpoly(pts, rs[:5] + [0, 0]).f.fo, line(15, 10, 15, 17.5).k.fo]
    for x in (7, 17):
        out += [circ(x, 17.5, 2.25).oo, circ(x, 17.5, 4.25).h.fo, circ(x, 17.5, 2.25).f.fo, dot(x, 17.5).k.fo]
    return out

HEX = [(12, 2.25), (20.5, 7.1), (20.5, 16.9), (12, 21.75), (3.5, 16.9), (3.5, 7.1)]
def _corner_pt(i, r=2):
    vx, vy = HEX[i]; dx, dy = 12 - vx, 12 - vy; L = math.hypot(dx, dy)
    k = r / math.sin(math.radians(60)) - r
    return (vx + dx / L * k, vy + dy / L * k)

def _cube(strap=False):
    l, rt, b = _corner_pt(5), _corner_pt(1), _corner_pt(3)
    out = [rpoly(HEX, 2).f,
           pl(l, (12, 12), rt).oo, line(12, 12, 12, b[1]).oo,
           pl((5.5, 8.25), (12, 12), (18.5, 8.25)).k.fo, line(12, 12, 12, 19.25).k.fo]
    if strap:
        out += [line(7.75, 4.675, 16.25, 9.55).oo, line(8.4, 5.6, 15.9, 9.85).k.fo]  # starts on the hex edge (round 4)
    return out

@icon("box", C, "cube product 3d package")
def _(): return _cube()

@icon("package", C, "parcel delivery shipping box")
def _(): return _cube(True)

@icon("package-check", C, "parcel delivered shipping done")
def _():
    # round 4: outline trim ends (B on the bottom-right edge, E on the right edge) both sit >=3 from the
    # check. Filled: a fixed r5.75 cut-out around the badge that crosses the hex edges cleanly; the
    # vertical crease is left out because it would graze that cut-out (0.25 off it) whatever its radius.
    o = _cube(True)
    E = (20.5, 13)
    B = (13.5, 21.75 - 4.85 * 1.5 / 8.5)
    trim = rpoly([B, (12, 21.75), (3.5, 16.9), (3.5, 7.1), (12, 2.25), (20.5, 7.1), E], 2, closed=False)
    o[0] = rpoly(HEX, 2).f.fo
    del o[4]                      # vertical crease knock-out (filled only)
    return [trim.oo] + o + [circ(BX, BY, 5.75).h.fo] + b_check()

# ---------------------------------------------------------------- finance / valuables
@icon("landmark", C, "bank institution government finance")
def _():
    out = [rpoly([(12, 2.5), (21, 7.5), (21, 8.5), (3, 8.5), (3, 7.5)], [1, 1, 0.75, 0.75, 1]).f,
           line(3, 21, 21, 21)]
    for x in (6, 10, 14, 18):
        out.append(line(x, 11.75, x, 17.75))
    return out

@icon("briefcase", C, "work job business bag")
def _():
    return [P("M8.5 7V5.5a2 2 0 0 1 2-2h3a2 2 0 0 1 2 2V7"), rect(2.5, 7, 19, 13.5, 2.5).f,
            line(2.5, 13, 21.5, 13).oo, line(5, 13, 19, 13).k.fo]

@icon("hand-coins", C, "payment money give donate tip")
def _():
    # Graceful open hand with slim cuff holding two staggered coins (>= 3.3 centreline gap between them).
    cuff = rpoly([(2.25, 13.75), (5.5, 13.75), (5.5, 21.25), (2.25, 21.25)], [1.25, 0, 0, 1.25])
    fa = math.radians(35); u = (math.cos(fa), -math.sin(fa)); n = (-math.sin(fa), -math.cos(fa))
    FT = (20.1, 15.05); fr = 1.5
    fb = (FT[0] - fr * n[0], FT[1] - fr * n[1])
    ft = (FT[0] + fr * n[0], FT[1] + fr * n[1])
    fm = (FT[0] + fr * u[0], FT[1] + fr * u[1])
    y_bot = 21.25
    s_bot = (fb[1] - y_bot) / u[1]
    B = (fb[0] - s_bot * u[0], y_bot)
    rb = 3.5; tb = rb / math.tan(math.acos(-u[0]) / 2)
    b_a = (B[0] - tb, y_bot); b_b = (B[0] + tb * u[0], y_bot + tb * u[1])
    TC = (13.25, 16.25); tr = 1.5
    wx, wy = ft[0] - TC[0], ft[1] - TC[1]
    wu = wx * u[0] + wy * u[1]; c_q = wx * wx + wy * wy - tr * tr
    s_hit = wu - math.sqrt(wu * wu - c_q)
    H = (ft[0] - s_hit * u[0], ft[1] - s_hit * u[1])
    F = lambda p: "%g %g" % (round(p[0], 3), round(p[1], 3))
    top_o = P("M5.5 14.35C7.5 13.75 9.2 14 10.6 14.75H13.25A1.5 1.5 0 0 1 14.75 16.25A1.5 1.5 0 0 1 13.25 17.75H10.25")
    low_o = P("M5.5 21.25L%sA%g %g 0 0 0 %sL%sA%g %g 0 0 0 %sA%g %g 0 0 0 %sL%s"
              % (F(b_a), rb, rb, F(b_b), F(fb), fr, fr, F(fm), fr, fr, F(ft), F(H)))
    palm_f = P("M5.5 21.25L%sA%g %g 0 0 0 %sL%sA%g %g 0 0 0 %sA%g %g 0 0 0 %sL%s"
               "A%g %g 0 0 0 13.25 14.75H10.6C9.2 14 7.5 13.75 5.5 14.35Z"
               % (F(b_a), rb, rb, F(b_b), F(fb), fr, fr, F(fm), fr, fr, F(ft), F(H), tr, tr))
    crease_f = P("M%sA%g %g 0 0 1 13.25 17.75H10.25" % (F(H), tr, tr)).k.fo
    cuff_cut = line(5.5, 12.0, 5.5, 22.75).k.R.fo
    coins = [circ(16.75, 5.65, 2.75).f, circ(8.75, 7.9, 2.25).f]
    return T([cuff.f, top_o.oo, low_o.oo, palm_f.f.fo, crease_f, cuff_cut] + coins, 0, -0.35)

@icon("gem", C, "diamond jewel premium value")
def _():
    # Classic brilliant-cut diamond: exact girdle & culet endpoints (0 near-short), table-to-girdle crown + full pavilion facets
    g = rpoly([(6.5, 3.5), (17.5, 3.5), (21.5, 9.5), (12, 21.0), (2.5, 9.5)], [1.25, 1.25, 1.0, 1.25, 1.0])
    # Exact boundary hits: girdle (2.746..21.254, 9.5), bottom culet (12, 20.287)
    girdle_o = line(2.746, 9.5, 21.254, 9.5).oo
    facets_o = [pl(9.5, 3.5, 8.25, 9.5, 12, 20.287).oo, pl(14.5, 3.5, 15.75, 9.5, 12, 20.287).oo]
    # Filled: clean wide facets stopping cleanly before the culet pinch so zero razor slivers at any weight
    girdle_f = line(4.0, 9.5, 20.0, 9.5).k.fo
    crown_f = [line(9.5, 2.2, 8.25, 9.5).k.fo, line(14.5, 2.2, 15.75, 9.5).k.fo]
    pav_f = [line(8.25, 9.5, 11.1, 17.6).k.fo, line(15.75, 9.5, 12.9, 17.6).k.fo]
    return [g.f, girdle_o, girdle_f] + facets_o + crown_f + pav_f

@icon("safe", C, "vault strongbox secure deposit")
def _():
    return [rect(2.5, 3, 19, 16.5, 2.5).f, line(6.5, 19.5, 6.5, 21.25), line(17.5, 19.5, 17.5, 21.25),
            circ(13.75, 11.25, 3.5).k, dot(13.75, 11.25).k, line(6.75, 7.5, 6.75, 9).k, line(6.75, 13.5, 6.75, 15).k]

@icon("scale", C, "balance justice law weigh legal")
def _():
    out = [line(12, 3.5, 12, 21), line(7.5, 21, 16.5, 21), line(5, 7, 19, 7), dot(12, 3.5)]
    for x in (5, 19):
        out += [pl(x - 2.25, 15, x, 7, x + 2.25, 15), P("M%g 15a2.5 2.5 0 0 0 5 0Z" % (x - 2.5)).f]  # apex on the beam
    return out

# ---------------------------------------------------------------- locks / keys
# round 5: one padlock for lock / unlock / lock-keyhole. Body 16 x 11.5 (was 17 wide and squat); shackle
# a clean U (r4.5, legs 9 apart = 56% of the body) whose legs end exactly on the body's top centreline.
# Open shackle = the same U lifted 0.5, free end 3.5 above the body (white stays >= 1 px at 16 px, w2).
LOCK_BODY = lambda: rect(4, 10, 16, 11.5, 2.5)
SHACKLE = "M7.5 10V7a4.5 4.5 0 0 1 9 0v3"
SHACKLE_OPEN = "M7.5 10V6.5a4.5 4.5 0 0 1 9 0"
def _keyhole_o():
    e = circ(12, 14.75, 1.4).f
    e._svg = '<circle cx="12" cy="14.75" r="1.4" fill="currentColor"/>'
    return e

@icon("lock", C, "locked secure private padlock")
def _(): return [P(SHACKLE), LOCK_BODY().f]

@icon("unlock", C, "unlocked open padlock access")
def _(): return [P(SHACKLE_OPEN), LOCK_BODY().f]

@icon("lock-keyhole", C, "locked secure padlock keyhole")
def _():
    return [P(SHACKLE), LOCK_BODY().f, _keyhole_o().oo,
            circ(12, 14.75, 1.4).h.fo, circ(12, 14.75, 1.4).k.fo, line(12, 14.75, 12, 17.75).oo,
            line(12, 14.75, 12, 17.75).k.fo]

@icon("key", C, "password access unlock credential")
def _():
    # round 5 redraw at full size, diagonal (the flat one was 19.5 x 10 and its bit clogged at 16 px):
    # bow r5.5 ring at (8.75,7.5) with an open counter (filled: solid bow, r2 hole); blade at 45 deg aimed
    # at the bow centre, starting exactly on the ring; end tooth 3.5 long turns off the tip as one
    # polyline, second tooth 2.8 long 3.5 up the blade. Blade sits 1.25 below the diagonal so the whole
    # key centres on (12,12) (box 3.25..20.75 x 2..22). Plain ring bow, up-left (key-round: dotted bow, up-right).
    return [circ(8.75, 7.5, 5.5).oo, circ(8.75, 7.5, 5.5).f.fo, circ(8.75, 7.5, 2).h.fo,
            P("M12.639 11.389L20.75 19.5L18.25 22"), line(18.25, 17, 16.25, 19)]

@icon("key-round", C, "password access credential login")
def _():
    # shaft at 45 deg; two teeth perpendicular to it, 3.5 apart
    return [circ(15, 9, 6).f, dot(16.75, 7.25).k, line(10.757, 13.243, 3, 21),  # shaft starts on the ring (round 4)
            line(5.25, 18.75, 7.75, 21.25), line(7.75, 16.25, 10.25, 18.75)]

@icon("password", C, "pin secret field credential asterisk")
def _():
    return [rect(2, 6.5, 20, 11, 2.5).f, dot(7, 12).k, dot(12, 12).k, dot(17, 12).k]

# ---------------------------------------------------------------- shields
SHIELD = ("M11.3 2.76a2 2 0 0 1 1.4 0l6 2.25A2 2 0 0 1 20 6.88V11.5c0 4.75-3.1 8.25-8 10-4.9-1.75-8-5.25-8-10"
          "V6.88a2 2 0 0 1 1.3-1.87Z")
def shield(): return P(SHIELD)

@icon("shield", C, "security protection safe guard")
def _(): return [shield().f]

@icon("shield-check", C, "security verified protected safe")
def _(): return [shield().f, pl(8.25, 11.75, 10.75, 14.25, 15.75, 9.25).k]

@icon("shield-alert", C, "security warning threat risk")
def _(): return [shield().f, line(12, 7.5, 12, 12).k, dot(12, 15.5).k]

@icon("shield-off", C, "security disabled unprotected")
def _(): return [shield().f, line(3, 3, 21, 21).G.R.fo, line(3, 3, 21, 21).O]

@icon("shield-user", C, "security account protected admin")
def _():
    # Natural head-to-shoulder proportion inside the shield (head r=2.0 at cy=8.5, shoulders top at 13.5 -> 3.0 clean gap)
    head = circ(12, 8.5, 2.0)
    body = "M8.5 16.25A3.25 2.75 0 0 1 11.75 13.5h.5A3.25 2.75 0 0 1 15.5 16.25"
    return [shield().f, head.oo, T(head).h.fo, T(head).k.fo, P(body).oo,
            P(body + "Z").h.fo, P(body + "Z").k.fo]

# ---------------------------------------------------------------- identity
@icon("fingerprint", C, "biometric identity touch id auth")
def _():
    # round 5 redesign (was nested arches with arbitrary leg lengths): three concentric loop ridges
    # (r 9 / 6 / 3 about (12,11), spacing 3) around a 6-long core, every ridge end cut exactly by the
    # fingertip's implied outline (circle r10 at (12,12)), so the ends step down deliberately towards
    # the middle; the whole print is tilted 10 deg, which gives the gentle asymmetry of a real loop.
    out = []
    for r in (9, 6, 3):
        yb = 12 + math.sqrt(100 - r * r)          # leg end on the implied outline
        out.append(P("M%g %gV11A%g %g 0 0 1 %g 11V%g" % (12 - r, round(yb, 3), r, r, 12 + r, round(yb, 3))))
    out.append(line(12, 11, 12, 17))
    return T(out, rot=-10, cx=12, cy=12)

def _corners(L=5, r=2.5, a=3, b=21):
    return [rpoly([(a, a + L), (a, a), (a + L, a)], r, False), rpoly([(b - L, a), (b, a), (b, a + L)], r, False),
            rpoly([(a, b - L), (a, b), (a + L, b)], r, False), rpoly([(b - L, b), (b, b), (b, b - L)], r, False)]

@icon("scan-face", C, "face id biometric recognition auth")
def _():
    return _corners() + [dot(9, 9.25), dot(15, 9.25), P("M9 13.75a3.75 3.75 0 0 0 6 0")]

@icon("id-card", C, "identity license badge profile")
def _():
    # Natural head-to-shoulder proportion (head r=1.6 at cy=9.75, shoulders top at 14.25 -> 2.9 clean gap)
    head = circ(8.5, 9.75, 1.6)
    return [rect(2, 5, 20, 14, 2.5).f, head.oo, T(head).h.fo, T(head).k.fo, P("M5.5 16.25a3 2 0 0 1 6 0").k,
            line(14, 9.75, 18.5, 9.75).k, line(14, 14.5, 17, 14.5).k]

@icon("siren", C, "alarm alert emergency police")
def _():
    dome = "M6.5 18v-5a5.5 5.5 0 0 1 11 0v5"
    return [P(dome).oo, P(dome + "Z").f.fo, rect(3.5, 18, 17, 3.5, 1.5).F,
            P("M9.75 13a2.25 2.25 0 0 1 2.25-2.25").k,  # concentric with the dome (round 4)
            line(12, 2, 12, 3.75), line(4.25, 5.25, 5.5, 6.5), line(19.75, 5.25, 18.5, 6.5)]

@icon("ban", C, "block forbidden prohibited cancel")
def _():
    a = math.cos(math.radians(45))
    slash_rect = T(rect(3, 11.25, 18, 1.5, 0.75), rot=45)
    return [circ(12, 12, 10).f, circ(12, 12, 6.25).h.fo,
            line(12 - 10 * a, 12 - 10 * a, 12 + 10 * a, 12 + 10 * a).oo,
            slash_rect.f.fo]

@icon("tags", C, "labels prices categories")
def _():
    # Two identical overlapping tags: back tag wraps cleanly behind front tag with curved corners + thick clean filled strip
    pts = [(2.25, 4), (9.0, 4), (16.75, 11.75), (10.25, 18.25), (2.25, 10.25)]
    rs = [2.25, 1.5, 2, 2, 1.5]
    front = rpoly(pts, rs)
    dx = 5.0
    back_f = T(rpoly(pts, rs), dx, 0)
    # Exact contacts on front tag's upper-right diagonal (x-y = 5.0 -> at y=5.5, x=10.5) & lower-right diagonal (x+y = 28.5)
    back_o = rpoly([(11.5, 6.5), (9.0 + dx, 4), (16.75 + dx, 11.75), (10.25 + dx, 18.25), (13.0, 15.5)],
                   [0, 1.5, 2, 2, 0], closed=False)
    return T([back_o.oo, back_f.f.fo, front.F, circ(6.75, 8.6, 1.35).h], 0, 0.75)
