"""Shared building blocks so every category draws common objects the same way."""
from kit import *
import math
import pathops as po

SQ = lambda: rect(3, 3, 18, 18, 4)
CI = lambda: circ(12, 12, 10)

def union_shape(*els):
    """Closed El whose outline is the union of closed shapes (for clouds etc.)."""
    acc = po.Path()
    for e in els:
        acc = po.op(acc, to_path(e.d), po.PathOp.UNION, fix_winding=True)
    acc.convertConicsToQuads()
    return El(path_d(r=acc) if False else path_d(acc, 3), closed=True)

HEART = ("M12 6.5C9 2 2.5 3.75 2.5 9.25C2.5 14.25 7.25 18 11 20.25"
         "Q12 20.85 13 20.25C16.75 18 21.5 14.25 21.5 9.25C21.5 3.75 15 2 12 6.5Z")


def gear(cx=12, cy=12, R_mid=8.85, amp=1.15):
    """Six teeth. Circular tangents at each crest and root give each tooth a soft shoulder."""
    outer, inner = R_mid + amp, R_mid - amp
    points = []
    for i in range(12):
        theta = math.radians(i * 30 - 90)
        r = inner if i % 2 else outer
        x, y = math.cos(theta), math.sin(theta)
        points.append(((cx + r*x, cy + r*y), (-r*y*0.31, r*x*0.31)))

    def coords(p, tangent, sign):
        return " ".join(f"{v + sign*d:.3f}" for v, d in zip(p, tangent))

    path = ["M" + coords(*points[0], 0)]
    for a, b in zip(points, points[1:] + points[:1]):
        path.append(f"C{coords(*a, 1)} {coords(*b, -1)} {coords(*b, 0)}")
    return P("".join(path) + "Z")


def bell():
    dome = P("M6 17.5C4 17.5 3.5 16.25 4.25 14.75C5 13.25 5.5 12 5.5 9.5"
             "A6.5 6.5 0 0 1 18.5 9.5C18.5 12 19 13.25 19.75 14.75"
             "C20.5 16.25 20 17.5 18 17.5Z")
    return [dome.f, P("M9.5 20.5Q12 22.75 14.5 20.5")]


def triangle():
    return rpoly([(12, 1.25), (23, 20), (1, 20)], 2.25).f


def star():
    points = []
    for i in range(10):
        angle = math.radians(-90 + i * 36)
        r = 5.65 if i % 2 else 11
        points.append((12 + r * math.cos(angle), 12.75 + r * math.sin(angle)))
    return rpoly(points, [1.25, 1] * 5)


def pin():
    pts = [(7, 2.75), (17, 2.75), (17, 5.25), (15, 6.75), (15, 10.75), (18.5, 13.5),
           (18.5, 16.5), (5.5, 16.5), (5.5, 13.5), (9, 10.75), (9, 6.75), (7, 5.25)]
    return [rpoly(pts, [1.25, 1.25, 1, 1, 1, 1.25, 1.25, 1.25, 1.25, 1, 1, 1]).f,
            line(12, 16.5, 12, 21.5)]


def arrow_right():
    return [line(3.5, 12, 20.5, 12), pl(14.5, 6, 20.5, 12, 14.5, 18)]


def chevron_right():
    return [pl(9, 6, 15, 12, 9, 18)]


def refresh():
    # The 8 / 15 / 17 right triangle puts both ends exactly on the arrow tip's vertical.
    return [P("M20 16.5A8.5 8.5 0 1 1 20 8.5"), pl(14.5, 8.5, 20, 8.5, 20, 3)]


def magnifier():
    edge = 10.5 + 7.5 / math.sqrt(2)
    return [circ(10.5, 10.5, 7.5).f, line(edge, edge, 21, 21)]


def face():
    return [CI().f, dot(8.25, 9.5).k, dot(15.75, 9.5).k]


def transfer(tail, tip):
    tray = P("M3 14v3.5a3 3 0 0 0 3 3h12a3 3 0 0 0 3-3V14")
    return [tray, line(12, tail, 12, tip), head(90 if tip > tail else -90, 12, tip, 4.5 * math.sqrt(2))]


def cog_mod(cx=17.75, cy=17.75, R_mid=3.6, amp=0.5):
    """Smooth 6-lobe mini cog modifier with wide-open center counter at every weight."""
    c = gear(cx, cy, R_mid, amp)
    d_o = circ(cx, cy, 0.75)
    d_o._svg = '<circle cx="%g" cy="%g" r="0.75" fill="currentColor" stroke="none"/>' % (cx, cy)
    return [c.f, d_o.oo, circ(cx, cy, 1.15).h.fo]

# --- canonical sculpted pencil (filleted shoulders + soft nib) ----------------
PENCIL_BODY_D = rpoly([(1.25, 12), (5.75, 9), (20.5, 9), (20.5, 15), (5.75, 15)], [0.85, 1.25, 3, 3, 1.25]).d

def pencil_badge(cx, cy):
    """A broader barrel keeps the counter open at the heaviest weight."""
    pen = rpoly([(6, 12), (9, 10.125), (16.5, 10.125), (16.5, 13.875), (9, 13.875)],
                [0.35, 0.75, 1.5, 1.5, 0.75])
    return T(pen, cx - 12, cy - 12, rot=-45)

def pack_pencil(role="f"):
    """Horizontal sculpted pencil before -45 deg tilt (tip at left, rounded eraser at right)."""
    b = P(PENCIL_BODY_D)
    b = b.F if role == "F" else b.f
    return [b, line(16.25, 9, 16.25, 15).oo, line(16.25, 7.5, 16.25, 16.5).k.fo]

# --- document (portrait 15x20, r 3.25, fold 6) -------------------------------
DOC_BODY = "M13.5 2H7.75A3.25 3.25 0 0 0 4.5 5.25v13.5A3.25 3.25 0 0 0 7.75 22h8.5a3.25 3.25 0 0 0 3.25-3.25V8Z"
DOC_FOLD = "M13.5 2V5.75a2.25 2.25 0 0 0 2.25 2.25H19.5"
DOC_FOLD_CUT = "M13.5 0.5V5.75a2.25 2.25 0 0 0 2.25 2.25H21"
def doc():
    """Document with folded corner. Interior safe area for marks: x 8..16, y 10.5..18.5, centred at (12, 14.5)."""
    return [P(DOC_BODY).f, P(DOC_FOLD).oo, P(DOC_FOLD_CUT).k.R.fo]

def doc_plain():
    return [rect(4.5, 2, 15, 20, 3.25).f]

# --- folder (landscape 18x16, exact G1-tangent S-curve tab, r 3.25) -----------
FOLDER = rpoly([(3, 4), (9.5, 4), (11.75, 7), (21, 7), (21, 20), (3, 20)],
               [3.0, 2.0, 2.0, 3.25, 3.25, 3.25]).d
def folder():
    """Folder. Interior safe area for marks: x 8..16, y 10..17."""
    return [P(FOLDER).f]

# --- cloud (wide, centred vertically on y=12: top 4.5, base 19.5) -------------
_CLOUD = None
def cloud_el(dx=0, dy=0, s=1.0):
    global _CLOUD
    if _CLOUD is None:
        raw = El("M18.7500 10.2574A6.25 6.25 0 0 0 6.2840 9.5993A4.75 4.75 0 0 0 7.25 19H17.25"
                 "A4.5 4.5 0 0 0 18.7500 10.2574Z", closed=True)
        _CLOUD = T(raw, 0, 0.5)
    return T(_CLOUD, dx, dy, s)

def cloud():
    return [cloud_el().f]

# --- person (open shoulder arch in outline; soft cushion base in filled) ------
def user_torso(x0, x1, y_top, y_bot, r_sh, r_bot=1.75, role="f"):
    """Open U-arch torso in outline; tactile soft-cornered cushion silhouette in filled (Sheet 2)."""
    o = P("M%g %gV%gA%g %g 0 0 1 %g %gH%gA%g %g 0 0 1 %g %gV%g" % (
        x0, y_bot, y_top + r_sh, r_sh, r_sh, x0 + r_sh, y_top,
        x1 - r_sh, r_sh, r_sh, x1, y_top + r_sh, y_bot)).oo
    # Reserve space for the base first so the shoulders can use the rest of the height.
    shoulder = min(r_sh, y_bot - y_top - r_bot)
    f_el = fpoly([(x0, y_top, shoulder), (x1, y_top, shoulder),
                  (x1, y_bot, r_bot), (x0, y_bot, r_bot)])
    f_el = (f_el.F.R if role == "F" else f_el.f).fo
    return [o, f_el]

def foreground_user(head, torso):
    # Clear both gaps in the back layer before painting the head, or the shoulders clip it at 2px.
    outline, body = torso
    return [P(head.d).G.R.fo, P(body.d).G.R.fo, head.f, outline, body.f]


def person(dx=0, dy=0, s=1.0, role="f"):
    """Head + shoulders (same as 'user'), optionally moved/scaled about (12,12)."""
    h = T(circ(12, 7.25, 4.25), dx, dy, s)
    b = T(user_torso(4.5, 19.5, 14.5, 21.0, 5.75, 1.75, role=role), dx, dy, s)
    if role == "f": h.f
    elif role == "F": h.F
    return [h] + b

# --- modifier badges (bottom-right, centre 18,18, size 6) ---------------------
BX, BY = 18, 18
def badge_clear(r=5):
    """Filled-style gap that clears room for a badge. Pair with an outline-trimmed main shape."""
    return circ(BX, BY, r).G.fo

def b_plus(cx=BX, cy=BY, s=3):   return [line(cx, cy - s, cx, cy + s), line(cx - s, cy, cx + s, cy)]
def b_minus(cx=BX, cy=BY, s=3):  return [line(cx - s, cy, cx + s, cy)]
def b_x(cx=BX, cy=BY, s=2.5):    return [line(cx - s, cy - s, cx + s, cy + s), line(cx + s, cy - s, cx - s, cy + s)]
def b_check(cx=BX, cy=BY, s=3):  return [pl(cx - s, cy, cx - s / 3, cy + s * 2 / 3 + 0.25, cx + s, cy - s * 2 / 3)]

# --- screens -------------------------------------------------------------------
def screen(x=2, y=3.5, w=20, h=13.5, r=3.25):
    return rect(x, y, w, h, r)

# --- smooth hands (round 6) -------------------------------------------------
def fpoly(items, closed=True):
    """Closed path through corners (x, y, r): each corner with r > 0 becomes a tangent arc of radius r."""
    pts = [(float(x), float(y)) for x, y, _ in items]; rs = [r for _, _, r in items]; n = len(pts)
    cor = []
    for i in range(n):
        p0, p1, p2 = pts[i - 1], pts[i], pts[(i + 1) % n]
        r = rs[i]
        if r <= 0: cor.append(None); continue
        v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1 = math.hypot(*v1); l2 = math.hypot(*v2)
        u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
        ang = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])))
        t = r / math.tan(ang / 2)
        a = (p1[0] + u1[0] * t, p1[1] + u1[1] * t); b = (p1[0] + u2[0] * t, p1[1] + u2[1] * t)
        sw = 1 if (u1[0] * u2[1] - u1[1] * u2[0]) < 0 else 0
        cor.append((a, b, r, sw, t, l1, l2))
    for i in range(n):
        if cor[i] is None: continue
        tn = cor[(i + 1) % n][4] if cor[(i + 1) % n] else 0
        assert cor[i][4] + tn <= cor[i][6] + 1e-6, ("fpoly: edge too short after corner", i, items[i])
    g = lambda v: ("%.3f" % v).rstrip("0").rstrip(".") if abs(v) > 5e-4 else "0"
    f = lambda p: "%s %s" % (g(p[0]), g(p[1]))
    out = []
    first = cor[0][1] if cor[0] else pts[0]
    out.append("M" + f(first))
    def lineto(p):
        if math.hypot(p[0] - cur[0], p[1] - cur[1]) > 1e-6: out.append("L" + f(p))
    cur = first
    for k in range(1, n + 1):
        i = k % n
        c = cor[i]
        if c is None:
            lineto(pts[i]); cur = pts[i]
        else:
            a, b, r, sw = c[:4]
            lineto(a); cur = a
            out.append("A%s %s 0 0 %d %s" % (g(r), g(r), sw, f(b))); cur = b
    out.append("Z")
    return P("".join(out))

def finger_row(xs, tops, r):
    items = []; walls = []
    for k in range(len(tops)):
        x0, x1, t = xs[k], xs[k + 1], tops[k]
        items += [(x0, t, r), (x1, t, r)]
        if k + 1 < len(tops):
            yc = max(t, tops[k + 1]) + r
            items.append((x1, yc, 0)); walls.append((x1, yc))
    return items, walls

def stack_wrap_ll(x0, y0, x1, y1, r=3.0, dx=4.75, dy=4.75, gap=0.0):
    """Real wrapped second card tucked lower-left behind front card (x0,y0)-(x1,y1)."""
    bx0, by0 = x0 - dx, y0 + dy
    bx1, by1 = x1 - dx, y1 + dy
    back_o = P("M%g %gH%gA%g %g 0 0 0 %g %gV%gA%g %g 0 0 0 %g %gH%gA%g %g 0 0 0 %g %gV%g" % (
        x0 - gap, by0, bx0 + r, r, r, bx0, by0 + r,
        by1 - r, r, r, bx0 + r, by1,
        bx1 - r, r, r, bx1, by1 - r, y1 + gap))
    back_f = rect(bx0, by0, x1 - x0, y1 - y0, r)
    return [back_o.oo, back_f.f.fo]
