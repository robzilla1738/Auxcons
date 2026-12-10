"""Shared building blocks so every category draws common objects the same way."""
from kit import *
import pathops as po

def union_shape(*els):
    """Closed El whose outline is the union of closed shapes (for clouds etc.)."""
    acc = po.Path()
    for e in els:
        acc = po.op(acc, to_path(e.d), po.PathOp.UNION, fix_winding=True)
    acc.convertConicsToQuads()
    return El(path_d(acc, 3), closed=True)

# --- document (portrait 15x20, fold 5.5) ------------------------------------
DOC_BODY = "M13.5 2H7A2.5 2.5 0 0 0 4.5 4.5v15A2.5 2.5 0 0 0 7 22h10a2.5 2.5 0 0 0 2.5-2.5V8Z"
DOC_FOLD = "M13.5 2V6a2 2 0 0 0 2 2H19.5"          # outline: both ends exactly on the body's fold corners
DOC_FOLD_CUT = "M13.5 0.5V6a2 2 0 0 0 2 2H21"     # filled: the knock-out runs right through both edges
def doc():
    """Document with folded corner. Interior safe area for marks: x 8..16, y 10.5..18.5, centred at (12, 14.5)."""
    return [P(DOC_BODY).f, P(DOC_FOLD).oo, P(DOC_FOLD_CUT).k.R.fo]

def doc_plain():
    return [rect(4.5, 2, 15, 20, 2.5).f]

# --- folder (landscape 18x16) -------------------------------------------------
FOLDER = ("M3 6.5A2.5 2.5 0 0 1 5.5 4H8.75Q9.72 4 10.35 4.8L11.65 6.45Q12.28 7.25 13.25 7.25H18.5"
          "A2.5 2.5 0 0 1 21 9.75V17.5A2.5 2.5 0 0 1 18.5 20H5.5A2.5 2.5 0 0 1 3 17.5Z")
def folder():
    """Folder. Interior safe area for marks: x 8..16, y 10..17."""
    return [P(FOLDER).f]

# --- cloud (wide, sits on y=19) -----------------------------------------------
_CLOUD = None
def cloud_el(dx=0, dy=0, s=1.0):
    global _CLOUD
    if _CLOUD is None:
        # exact arcs of the three lobes (r4.75 at 7.25,14.25 / r6.25 at 12.5,10.25 / r4.5 at 17.25,14.5),
        # meeting at their computed intersections; both side lobes are tangent to the flat base at y=19.
        _CLOUD = El("M18.7500 10.2574A6.25 6.25 0 0 0 6.2840 9.5993A4.75 4.75 0 0 0 7.25 19H17.25"
                    "A4.5 4.5 0 0 0 18.7500 10.2574Z", closed=True)
    return T(_CLOUD, dx, dy, s)

def cloud():
    return [cloud_el().f]

# --- person -------------------------------------------------------------------
def person(dx=0, dy=0, s=1.0, role="f"):
    """Head + shoulders (same as 'user'), optionally moved/scaled about (12,12)."""
    h = T(circ(12, 7.25, 4.25), dx, dy, s)
    b = T([P("M4.5 21v-.75A5.75 5.75 0 0 1 10.25 14.5h3.5A5.75 5.75 0 0 1 19.5 20.25V21").oo,
           P("M4.5 21v-.75A5.75 5.75 0 0 1 10.25 14.5h3.5A5.75 5.75 0 0 1 19.5 20.25V21Z").f.fo], dx, dy, s)
    if role == "f": h.f
    elif role == "F": h.F; b[1].F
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
def screen(x=2, y=3.5, w=20, h=13.5, r=2.5):
    return rect(x, y, w, h, r)

# --- smooth hands (round 6) -------------------------------------------------
def fpoly(items, closed=True):
    """Closed path through corners (x, y, r): each corner with r > 0 becomes a tangent arc of radius r,
    exact (no clipping: it asserts the neighbouring edges are long enough). A corner with r = 0 is sharp;
    a reversal (cusp, e.g. between two fingertips) is allowed with r = 0. Every curve is a true arc of at
    most 180 degrees minus a hair, so the curve is G1-smooth everywhere a radius is given."""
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
    """Contour items for a row of fingers (left to right) sharing walls at xs[1:-1]: the left side goes up
    the first finger, then each tip (two r corners) and the cusp to the next finger. Returns (items, walls)
    where walls are the (x, y_cusp) tops of the shared walls."""
    items = []; walls = []
    for k in range(len(tops)):
        x0, x1, t = xs[k], xs[k + 1], tops[k]
        items += [(x0, t, r), (x1, t, r)]
        if k + 1 < len(tops):
            yc = max(t, tops[k + 1]) + r          # the cusp: where the shorter finger's tip arc meets the wall
            items.append((x1, yc, 0)); walls.append((x1, yc))
    return items, walls

def stack_wrap_ll(x0, y0, x1, y1, r=2.5, dx=4.75, dy=4.75, gap=0.0):
    """Real wrapped second card tucked lower-left behind front card (x0,y0)-(x1,y1).
    Outline: wraps smoothly around the front card with real r-radius curved corners at BOTH top-left and
    bottom-right ends (never a flat open L-stick).
    Filled: full solid back card rendered behind the front card's .F white halo."""
    bx0, by0 = x0 - dx, y0 + dy
    bx1, by1 = x1 - dx, y1 + dy
    # Outline: starts at front left wall (x0 - gap, by0) -> curves around top-left corner -> down left wall ->
    # bottom-left corner -> across bottom -> curves around bottom-right corner -> up to front bottom wall (bx1, y1 + gap)
    back_o = P("M%g %gH%gA%g %g 0 0 0 %g %gV%gA%g %g 0 0 0 %g %gH%gA%g %g 0 0 0 %g %gV%g" % (
        x0 - gap, by0, bx0 + r, r, r, bx0, by0 + r,
        by1 - r, r, r, bx0 + r, by1,
        bx1 - r, r, r, bx1, by1 - r, y1 + gap))
    back_f = rect(bx0, by0, x1 - x0, y1 - y0, r)
    return [back_o.oo, back_f.f.fo]
