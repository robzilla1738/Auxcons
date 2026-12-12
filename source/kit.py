"""Icon kit: a tiny DSL for drawing 24px icons once and deriving
outline (editable stroke) and filled (flattened boolean) styles."""
import math, re
import pathops as po

GRID = 24
WIDTHS = (1.25, 1.5, 2.0)

# ---------------------------------------------------------------- path parsing
_tok = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")

def _fmt(v):
    v = round(v, 3)
    if v == int(v):
        return str(int(v))
    return ("%.3f" % v).rstrip("0").rstrip(".")

def parse_d(d):
    """Return list of absolute commands: (cmd, args) with cmd in M L C Q A Z."""
    toks = _tok.findall(d)
    out = []
    i = 0; cmd = None
    cx = cy = sx = sy = 0.0
    lc = None  # last control point for S/T
    lcmd = None
    def num():
        nonlocal i
        v = float(toks[i]); i += 1; return v
    while i < len(toks):
        t = toks[i]
        if re.match(r"[A-Za-z]", t):
            cmd = t; i += 1
            if cmd in "Zz":
                out.append(("Z", ())); cx, cy = sx, sy; lcmd = "Z"; continue
        elif cmd is None:
            raise ValueError("bad path " + d)
        rel = cmd.islower(); C = cmd.upper()
        ox, oy = (cx, cy) if rel else (0.0, 0.0)
        if C == "M":
            x, y = num() + ox, num() + oy
            out.append(("M", (x, y))); cx, cy = sx, sy = x, y
            cmd = "l" if rel else "L"; lcmd = "M"; continue
        if C == "L":
            x, y = num() + ox, num() + oy; out.append(("L", (x, y))); cx, cy = x, y
        elif C == "H":
            x = num() + ox; out.append(("L", (x, cy))); cx = x
        elif C == "V":
            y = num() + (cy if rel else 0); out.append(("L", (cx, y))); cy = y
        elif C == "C":
            a = [num() for _ in range(6)]
            x1, y1, x2, y2, x, y = a[0]+ox, a[1]+oy, a[2]+ox, a[3]+oy, a[4]+ox, a[5]+oy
            out.append(("C", (x1, y1, x2, y2, x, y))); lc = (x2, y2); cx, cy = x, y
        elif C == "S":
            a = [num() for _ in range(4)]
            if lcmd in ("C", "S"): x1, y1 = 2*cx-lc[0], 2*cy-lc[1]
            else: x1, y1 = cx, cy
            x2, y2, x, y = a[0]+ox, a[1]+oy, a[2]+ox, a[3]+oy
            out.append(("C", (x1, y1, x2, y2, x, y))); lc = (x2, y2); cx, cy = x, y
        elif C == "Q":
            a = [num() for _ in range(4)]
            x1, y1, x, y = a[0]+ox, a[1]+oy, a[2]+ox, a[3]+oy
            out.append(("Q", (x1, y1, x, y))); lc = (x1, y1); cx, cy = x, y
        elif C == "T":
            if lcmd in ("Q", "T"): x1, y1 = 2*cx-lc[0], 2*cy-lc[1]
            else: x1, y1 = cx, cy
            x, y = num()+ox, num()+oy
            out.append(("Q", (x1, y1, x, y))); lc = (x1, y1); cx, cy = x, y
        elif C == "A":
            rx, ry, rot, la, sw = num(), num(), num(), num(), num()
            x, y = num()+ox, num()+oy
            out.append(("A", (rx, ry, rot, la, sw, x, y))); cx, cy = x, y
        else:
            raise ValueError(cmd)
        lcmd = C
    return out

def _cubic_seg(p0, p1, p2, p3, t0, t1):
    """Control points of the part of a cubic between t0 and t1."""
    def pt(t):
        u = 1 - t
        return tuple(u*u*u*a + 3*u*u*t*b + 3*u*t*t*c + t*t*t*d for a, b, c, d in zip(p0, p1, p2, p3))
    def dv(t):
        u = 1 - t
        return tuple(3*u*u*(b-a) + 6*u*t*(c-b) + 3*t*t*(d-c) for a, b, c, d in zip(p0, p1, p2, p3))
    h = t1 - t0; a, b = pt(t0), pt(t1); da, db = dv(t0), dv(t1)
    return (a[0] + da[0]*h/3, a[1] + da[1]*h/3, b[0] - db[0]*h/3, b[1] - db[1]*h/3, b[0], b[1])

def to_path(d):
    p = po.Path()
    cur = None
    for c, a in parse_d(d):
        if c == "M": p.moveTo(*a); cur = a
        elif c == "L": p.lineTo(*a); cur = a
        elif c == "C":
            # split each cubic into 4 so the stroker approximates it closely
            x0, y0 = cur; x1, y1, x2, y2, x3, y3 = a
            for i in range(4):
                t0, t1 = i / 4, (i + 1) / 4
                p.cubicTo(*_cubic_seg((x0, y0), (x1, y1), (x2, y2), (x3, y3), t0, t1))
            cur = a[-2:]
        elif c == "Q": p.quadTo(*a); cur = a[-2:]
        elif c == "A":
            rx, ry, rot, la, sw, x, y = a
            if rx == 0 or ry == 0: p.lineTo(x, y)
            else:
                p.arcTo(rx, ry, rot, po.ArcSize.LARGE if la else po.ArcSize.SMALL,
                        po.Direction.CW if sw else po.Direction.CCW, x, y)
            cur = (x, y)
        elif c == "Z": p.close()
    p.convertConicsToQuads(0.004)
    return p

def is_closed(d):
    return bool(re.search(r"[Zz]\s*$", d.strip()))

# ---------------------------------------------------------------- elements
class El:
    def __init__(self, d, svg=None, closed=None, dot=None):
        self.d = d
        self._svg = svg      # callable(width)->str for nicer primitives
        self.closed = is_closed(d) if closed is None else closed
        self.dot = dot       # (x, y) if this is a dot
        self.role = "s"
        self.only = None
    def _r(self, r): self.role = r; return self
    # roles (affect the filled style)
    @property
    def f(self): return self._r("f")   # solid body: fill + stroke
    @property
    def k(self): return self._r("k")   # knock-out stroke (cut from fills)
    @property
    def h(self): return self._r("h")   # hole: subtract the shape's area
    @property
    def F(self): return self._r("F")   # solid body with a clear gap around it
    @property
    def G(self): return self._r("G")   # gap only: clear space around shape
    @property
    def R(self): self.round_cut = True; return self   # G/F/k: round the corners the gap (or a knock-out line) leaves (radius 0.45w)
    @property
    def O(self): self.ogap = True; return self   # outline: open a gap in every other stroke around this one (off slash)
    @property
    def oo(self): self.only = "o"; return self   # outline style only
    @property
    def fo(self): self.only = "f"; return self   # filled style only
    def svg(self, w):
        if w < getattr(self, "min_w", 0): return ""
        if self.dot:
            x, y = self.dot
            return '<circle cx="%s" cy="%s" r="%s" fill="currentColor" stroke="none"/>' % (_fmt(x), _fmt(y), _fmt(dot_r(w)))
        if self._svg: return self._svg
        return '<path d="%s"/>' % self.d

def dot_r(w):
    return round(w * 0.7, 3)

def path(d): return El(d)
P = path

def line(x1, y1, x2, y2):
    return El("M%s %s L%s %s" % tuple(map(_fmt, (x1, y1, x2, y2))),
              '<line x1="%s" y1="%s" x2="%s" y2="%s"/>' % tuple(map(_fmt, (x1, y1, x2, y2))), closed=False)

def pl(*pts):
    pts = _pts(pts)
    d = "M" + " L".join("%s %s" % (_fmt(x), _fmt(y)) for x, y in pts)
    return El(d, '<polyline points="%s"/>' % " ".join("%s %s" % (_fmt(x), _fmt(y)) for x, y in pts), closed=False)

def pg(*pts):
    pts = _pts(pts)
    d = "M" + " L".join("%s %s" % (_fmt(x), _fmt(y)) for x, y in pts) + "Z"
    return El(d, '<polygon points="%s"/>' % " ".join("%s %s" % (_fmt(x), _fmt(y)) for x, y in pts), closed=True)

def _pts(pts):
    if len(pts) == 1: pts = pts[0]
    if pts and not isinstance(pts[0], (tuple, list)):
        pts = list(zip(pts[0::2], pts[1::2]))
    return [tuple(map(float, p)) for p in pts]

def circ(cx, cy, r):
    d = "M%s %sA%s %s 0 1 1 %s %sA%s %s 0 1 1 %s %sZ" % tuple(map(_fmt, (cx - r, cy, r, r, cx + r, cy, r, r, cx - r, cy)))
    return El(d, '<circle cx="%s" cy="%s" r="%s"/>' % tuple(map(_fmt, (cx, cy, r))), closed=True)

def ell(cx, cy, rx, ry):
    d = "M%s %sA%s %s 0 1 1 %s %sA%s %s 0 1 1 %s %sZ" % tuple(map(_fmt, (cx - rx, cy, rx, ry, cx + rx, cy, rx, ry, cx - rx, cy)))
    return El(d, '<ellipse cx="%s" cy="%s" rx="%s" ry="%s"/>' % tuple(map(_fmt, (cx, cy, rx, ry))), closed=True)

def rect(x, y, w, h, r=0):
    r = min(r, w / 2, h / 2)
    if r <= 0:
        d = "M%s %sH%sV%sH%sZ" % tuple(map(_fmt, (x, y, x + w, y + h, x)))
        svg = '<rect x="%s" y="%s" width="%s" height="%s"/>' % tuple(map(_fmt, (x, y, w, h)))
    else:
        d = ("M%s %sH%sA%s %s 0 0 1 %s %sV%sA%s %s 0 0 1 %s %sH%sA%s %s 0 0 1 %s %sV%sA%s %s 0 0 1 %s %sZ" %
             tuple(map(_fmt, (x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, r, r, x + w - r, y + h,
                              x + r, r, r, x, y + h - r, y + r, r, r, x + r, y))))
        svg = '<rect x="%s" y="%s" width="%s" height="%s" rx="%s"/>' % tuple(map(_fmt, (x, y, w, h, r)))
    return El(d, svg, closed=True)

def dot(x, y):
    e = El("M%s %sZ" % (_fmt(x), _fmt(y)), closed=False, dot=(x, y)); return e

def arc(cx, cy, r, a0, a1):
    """Open circular arc from angle a0 to a1 (degrees, 0=east, clockwise on screen)."""
    sweep = a1 - a0
    x0 = cx + r * math.cos(math.radians(a0)); y0 = cy + r * math.sin(math.radians(a0))
    x1 = cx + r * math.cos(math.radians(a1)); y1 = cy + r * math.sin(math.radians(a1))
    la = 1 if abs(sweep) > 180 else 0
    sw = 1 if sweep > 0 else 0
    return El("M%s %sA%s %s 0 %d %d %s %s" % (_fmt(x0), _fmt(y0), _fmt(r), _fmt(r), la, sw, _fmt(x1), _fmt(y1)), closed=False)

def rpoly(pts, r, closed=True):
    """Polygon / polyline with corners filleted by radius r (r may be list)."""
    pts = _pts(pts)
    n = len(pts)
    rs = r if isinstance(r, (list, tuple)) else [r] * n
    segs = []
    idx = range(n) if closed else range(1, n - 1)
    corners = {}
    for i in idx:
        p0 = pts[i - 1]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        v1 = (p0[0] - p1[0], p0[1] - p1[1]); v2 = (p2[0] - p1[0], p2[1] - p1[1])
        l1 = math.hypot(*v1); l2 = math.hypot(*v2)
        u1 = (v1[0] / l1, v1[1] / l1); u2 = (v2[0] / l2, v2[1] / l2)
        cosang = max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1]))
        ang = math.acos(cosang)
        rr = rs[i]
        if rr <= 0 or ang < 1e-3 or abs(ang - math.pi) < 1e-3:
            corners[i] = None; continue
        t = rr / math.tan(ang / 2)
        t = min(t, l1 * 0.5 if closed or i > 1 else l1, l2 * 0.5 if closed or i < n - 2 else l2)
        rr = t * math.tan(ang / 2)
        a = (p1[0] + u1[0] * t, p1[1] + u1[1] * t); b = (p1[0] + u2[0] * t, p1[1] + u2[1] * t)
        cross = u1[0] * u2[1] - u1[1] * u2[0]
        sw = 1 if cross < 0 else 0
        corners[i] = (a, b, rr, sw)
    out = []
    def P(p): return "%s %s" % (_fmt(p[0]), _fmt(p[1]))
    if closed:
        c0 = corners.get(0)
        start = c0[1] if c0 else pts[0]
        out.append("M" + P(start))
        for k in list(range(1, n)) + [0]:
            c = corners.get(k)
            if c:
                out.append("L" + P(c[0])); out.append("A%s %s 0 0 %d %s" % (_fmt(c[2]), _fmt(c[2]), c[3], P(c[1])))
            else:
                out.append("L" + P(pts[k]))
        out.append("Z")
    else:
        out.append("M" + P(pts[0]))
        for k in range(1, n - 1):
            c = corners.get(k)
            if c:
                out.append("L" + P(c[0])); out.append("A%s %s 0 0 %d %s" % (_fmt(c[2]), _fmt(c[2]), c[3], P(c[1])))
            else:
                out.append("L" + P(pts[k]))
        out.append("L" + P(pts[-1]))
    return El("".join(out), closed=closed)

def T(el_or_list, dx=0, dy=0, sx=1, sy=None, rot=0, cx=12, cy=12):
    """Transform elements (translate, scale about (cx,cy), rotate about (cx,cy) in degrees)."""
    sy = sx if sy is None else sy
    if isinstance(el_or_list, (list, tuple)):
        return [T(e, dx, dy, sx, sy, rot, cx, cy) for e in el_or_list]
    e = el_or_list
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    def tp(x, y):
        x, y = (x - cx) * sx, (y - cy) * sy
        x, y = x * ca - y * sa, x * sa + y * ca
        return x + cx + dx, y + cy + dy
    cmds = parse_d(e.d)
    out = []
    for c, a in cmds:
        if c in "ML": out.append(c + "%s %s" % tuple(map(_fmt, tp(*a))))
        elif c == "C":
            q = tp(a[0], a[1]) + tp(a[2], a[3]) + tp(a[4], a[5]); out.append("C" + " ".join(map(_fmt, q)))
        elif c == "Q":
            q = tp(a[0], a[1]) + tp(a[2], a[3]); out.append("Q" + " ".join(map(_fmt, q)))
        elif c == "A":
            rx, ry, r0, la, sw, x, y = a
            x, y = tp(x, y)
            swn = sw if (sx * sy) > 0 else 1 - sw
            out.append("A%s %s %s %d %d %s %s" % (_fmt(abs(rx * sx)), _fmt(abs(ry * sy)), _fmt(r0 + rot), la, swn, _fmt(x), _fmt(y)))
        elif c == "Z": out.append("Z")
    n = El("".join(out), closed=e.closed, dot=(tp(*e.dot) if e.dot else None))
    n.role, n.only = e.role, e.only
    if getattr(e, 'round_cut', False): n.round_cut = True
    if getattr(e, 'ogap', False): n.ogap = True
    if getattr(e, 'min_w', 0): n.min_w = e.min_w
    return n

def flipx(els): return T(els, sx=-1, sy=1)
def flipy(els): return T(els, sx=1, sy=-1)

# ---------------------------------------------------------------- geometry ops
CAP, JOIN = po.LineCap.ROUND_CAP, po.LineJoin.ROUND_JOIN

def _stroke(p, w):
    q = po.Path(); q.addPath(p)
    q.stroke(w, CAP, JOIN, 4)
    q.convertConicsToQuads(0.004)
    q = po.simplify(q, fix_winding=True)
    return q

def _circle_path(x, y, r):
    return to_path(circ(x, y, r).d)

def _fill(e):
    p = to_path(e.d)
    return p

MODE = {"fw": False, "seed": 0}   # fw=True: nonzero/fix_winding ops; False: even-odd ops

def _post(r):
    r.convertConicsToQuads(0.004)
    if not MODE["fw"]: r.fillType = po.FillType.EVEN_ODD
    return r

def _union(a, b):
    return _post(po.op(a, b, po.PathOp.UNION, fix_winding=MODE["fw"]))

def _nudge(p, dx=0.0013, dy=0.0007):
    return p.transform(1, 0, 0, 1, dx, dy)

def _diff(a, b):
    try:
        r = po.op(a, b, po.PathOp.DIFFERENCE, fix_winding=MODE["fw"])
    except po.PathOpsError:
        r = po.op(a, _nudge(b), po.PathOp.DIFFERENCE, fix_winding=MODE["fw"])
    r = _post(r)
    if not MODE["fw"]:
        r = po.simplify(r, fix_winding=True); r.convertConicsToQuads(0.004)
    return r

ROUND_CUTS = {"on": True}

def _outline_band(p, width):
    """Band of the given total width centred on the outline of a closed area path."""
    q = po.Path(); q.addPath(p)
    q.stroke(width, po.LineCap.ROUND_CAP, po.LineJoin.ROUND_JOIN, 4)
    q.fillType = po.FillType.WINDING
    q.convertConicsToQuads(0.004)
    return po.simplify(q, fix_winding=True)

def _round_near(a, gap, r, w):
    """Morphological opening of `a` by a disc of radius r, applied only near the gap's edge:
    convex corners sharper than radius r become radius r; ink thinner than 2r there disappears."""
    a = po.simplify(a, fix_winding=True); gap = po.simplify(gap, fix_winding=True)
    region = _outline_band(gap, 4 * w)
    ero = po.op(a, _outline_band(a, 2 * r), po.PathOp.DIFFERENCE, fix_winding=True)
    if not ero.verbs: return a
    opened = po.op(ero, _outline_band(ero, 2 * r), po.PathOp.UNION, fix_winding=True)
    outside = po.op(a, region, po.PathOp.DIFFERENCE, fix_winding=True)
    res = po.op(outside, opened, po.PathOp.UNION, fix_winding=True)
    res.convertConicsToQuads(0.004)
    return _post(po.simplify(res, fix_winding=True))

def filled_path(els, w):
    acc = po.Path()
    buf = []          # pending additions, merged in one simplify pass (robust for touching strokes)
    def flush():
        nonlocal acc, buf
        if buf:
            p = po.Path(); p.addPath(acc) if acc.verbs else None
            for b in buf: p.addPath(b)
            res = None
            for att in range(5):
                q = po.Path()
                if acc.verbs: q.addPath(acc)
                for i, b in enumerate(buf):
                    q.addPath(b if att == 0 else _nudge(b, 0.0007 * att * ((i % 7) - 3), 0.0005 * att * ((i % 5) - 2)))
                try:
                    res = po.simplify(q, fix_winding=True); break
                except po.PathOpsError:
                    continue
            if res is None:
                res = acc
                for b in buf:
                    for k in range(6):
                        try:
                            res = po.op(res, _nudge(b, 0.0011 * k, 0.0009 * k), po.PathOp.UNION, fix_winding=True); break
                        except po.PathOpsError:
                            continue
            acc = res
            acc.convertConicsToQuads(0.004)
            buf = []
    def add(p): buf.append(p)
    def cut(p):
        nonlocal acc
        flush(); acc = _diff(acc, p)
    def round_cut(gap):
        """Round the corners a gap leaves where it cuts an edge (radius 0.45w, a hair under the
        w/2 that every other filled corner has, so nothing else changes and width-w strokes survive)."""
        nonlocal acc
        if not ROUND_CUTS["on"]: return
        try:
            acc = _round_near(acc, gap, 0.45 * w, w)
        except po.PathOpsError:
            pass
    sd = MODE["seed"]
    for i, e in enumerate(els):
        if e.only == "o": continue
        if w < getattr(e, "min_w", 0): continue
        ox = sd * 0.0009 * ((i * 7) % 11 - 5); oy = sd * 0.0007 * ((i * 5) % 13 - 6)
        if e.dot:
            shp = _circle_path(e.dot[0] + ox, e.dot[1] + oy, dot_r(w))
            if e.role in ("k", "h"): cut(shp)
            else: add(shp)
            continue
        g = to_path(e.d)
        if sd: g = _nudge(g, ox, oy)
        st = _stroke(g, w)
        r = e.role
        _fill = (lambda e, g=g: g)
        if r == "s": add(st)
        elif r == "f": add(po.simplify(_fill(e), fix_winding=True)); add(st)
        elif r == "k":
            cut(st)
            if getattr(e, 'round_cut', False): round_cut(st)
        elif r == "h": cut(_fill(e))
        elif r == "F":
            gap = _union(po.simplify(_fill(e), fix_winding=True), _stroke(g, w * 3))
            cut(gap)
            if getattr(e, 'round_cut', False): round_cut(gap)
            add(po.simplify(_fill(e), fix_winding=True)); add(st)
        elif r == "G":
            gap = _stroke(g, w * 3)
            if e.closed: gap = _union(gap, po.simplify(_fill(e), fix_winding=True))
            cut(gap)
            if getattr(e, 'round_cut', False): round_cut(gap)
    flush()
    return acc

def outline_path(els, w):
    """Stroke-expanded outline geometry (used for checks/metrics)."""
    acc = po.Path()
    for e in outline_els(els, w):
        if e.dot: acc = _union(acc, _circle_path(e.dot[0], e.dot[1], dot_r(w))); continue
        acc = _union(acc, _stroke(to_path(e.d), w))
    return acc

class _Pen:
    def __init__(self, nd=2): self.o = []; self.nd = nd; self.cur = None
    def f(self, *v): return " ".join(("%.*f" % (self.nd, x)).rstrip("0").rstrip(".") if round(x, self.nd) != 0 else "0" for x in v)
    def moveTo(self, p): self.o.append("M" + self.f(*p)); self.cur = p
    def lineTo(self, p): self.o.append("L" + self.f(*p)); self.cur = p
    def curveTo(self, *pts):
        self.o.append("C" + self.f(*[c for p in pts for c in p])); self.cur = pts[-1]
    def qCurveTo(self, *pts):
        offs = pts[:-1]; end = pts[-1]
        if end is None:
            offs = list(offs)
            st = ((offs[-1][0] + offs[0][0]) / 2, (offs[-1][1] + offs[0][1]) / 2)
            self.moveTo(st); end = st
        for i, c in enumerate(offs):
            if i < len(offs) - 1:
                n = offs[i + 1]; e = ((c[0] + n[0]) / 2, (c[1] + n[1]) / 2)
            else: e = end
            self.o.append("Q" + self.f(c[0], c[1], e[0], e[1])); self.cur = e
    def closePath(self): self.o.append("Z")
    def endPath(self): pass

def path_d(p, nd=2):
    pen = _Pen(nd); p.draw(pen); return "".join(pen.o)

# ---------------------------------------------------------------- outline gaps (off slashes)
def _arc_cubics(p0, rx, ry, rot, la, sw, p1):
    """SVG arc -> list of cubic segments (p0, c1, c2, p3)."""
    x1, y1 = p0; x2, y2 = p1
    if rx == 0 or ry == 0 or (x1, y1) == (x2, y2):
        return [(p0, p0, p1, p1)]
    phi = math.radians(rot); c, s = math.cos(phi), math.sin(phi)
    dx, dy = (x1 - x2) / 2, (y1 - y2) / 2
    xp, yp = c * dx + s * dy, -s * dx + c * dy
    rx, ry = abs(rx), abs(ry)
    lam = xp * xp / (rx * rx) + yp * yp / (ry * ry)
    if lam > 1: rx *= math.sqrt(lam); ry *= math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * yp * yp - ry * ry * xp * xp
    den = rx * rx * yp * yp + ry * ry * xp * xp
    co = math.sqrt(max(0, num / den)) * (-1 if la == sw else 1)
    cxp, cyp = co * rx * yp / ry, -co * ry * xp / rx
    cx, cy = c * cxp - s * cyp + (x1 + x2) / 2, s * cxp + c * cyp + (y1 + y2) / 2
    def ang(ux, uy, vx, vy):
        return math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    t1 = ang(1, 0, (xp - cxp) / rx, (yp - cyp) / ry)
    dt = ang((xp - cxp) / rx, (yp - cyp) / ry, (-xp - cxp) / rx, (-yp - cyp) / ry)
    if not sw and dt > 0: dt -= 2 * math.pi
    elif sw and dt < 0: dt += 2 * math.pi
    n = max(1, int(math.ceil(abs(dt) / (math.pi / 2) - 1e-9))); h = dt / n
    k = 4 / 3 * math.tan(h / 4); out = []
    def P(t): return (cx + rx * math.cos(t) * c - ry * math.sin(t) * s, cy + rx * math.cos(t) * s + ry * math.sin(t) * c)
    def D(t): return (-rx * math.sin(t) * c - ry * math.cos(t) * s, -rx * math.sin(t) * s + ry * math.cos(t) * c)
    for i in range(n):
        a0, a1 = t1 + i * h, t1 + (i + 1) * h
        q0, q3 = P(a0), P(a1); d0, d1 = D(a0), D(a1)
        out.append((q0, (q0[0] + k * d0[0], q0[1] + k * d0[1]), (q3[0] - k * d1[0], q3[1] - k * d1[1]), q3))
    out[0] = ((x1, y1),) + out[0][1:]; out[-1] = out[-1][:3] + ((x2, y2),)
    return out

def _subpaths(d):
    """Path -> list of (cubic segments, closed). Lines become straight cubics."""
    subs = []; segs = None; cur = st = None
    def line(a, b): return (a, (a[0] + (b[0] - a[0]) / 3, a[1] + (b[1] - a[1]) / 3), (a[0] + 2 * (b[0] - a[0]) / 3, a[1] + 2 * (b[1] - a[1]) / 3), b)
    for c, a in parse_d(d):
        if c == "M":
            if segs: subs.append((segs, False))
            segs = []; cur = st = a
        elif c == "L": segs.append(line(cur, a)); cur = a
        elif c == "C": segs.append((cur, a[0:2], a[2:4], a[4:6])); cur = a[4:6]
        elif c == "Q":
            q1, e = a[0:2], a[2:4]
            segs.append((cur, (cur[0] + 2 / 3 * (q1[0] - cur[0]), cur[1] + 2 / 3 * (q1[1] - cur[1])),
                         (e[0] + 2 / 3 * (q1[0] - e[0]), e[1] + 2 / 3 * (q1[1] - e[1])), e)); cur = e
        elif c == "A": segs += _arc_cubics(cur, *a[:5], a[5:7]); cur = a[5:7]
        elif c == "Z":
            if math.hypot(cur[0] - st[0], cur[1] - st[1]) > 1e-6: segs.append(line(cur, st))
            subs.append((segs, True)); segs = []; cur = st
    if segs: subs.append((segs, False))
    return subs

def _bz(s, t):
    u = 1 - t; p0, p1, p2, p3 = s
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])

def _dseg(p, caps):
    best = 1e9
    for (ax, ay), (bx, by) in caps:
        vx, vy = bx - ax, by - ay; L = vx * vx + vy * vy
        t = max(0, min(1, ((p[0] - ax) * vx + (p[1] - ay) * vy) / L)) if L else 0
        best = min(best, math.hypot(p[0] - ax - t * vx, p[1] - ay - t * vy))
    return best

def _plen(segs):
    return sum(math.hypot(_bz(s, (i + 1) / 16)[0] - _bz(s, i / 16)[0], _bz(s, (i + 1) / 16)[1] - _bz(s, i / 16)[1])
               for s in segs for i in range(16))

def _trim_d(d, caps, D, minlen=None):
    """Remove the parts of path d whose centreline lies within D of any capsule axis in caps.
    Returns (new d, changed)."""
    out = []; changed = False
    for segs, closed in _subpaths(d):
        pieces = []; cur = None  # cur: list of segments being built
        for s in segs:
            N = 48; ts = [i / N for i in range(N + 1)]
            ins = [_dseg(_bz(s, t), caps) < D for t in ts]
            if not any(ins):
                cur = (cur or []) + [s]; continue
            changed = True
            # find boundaries by bisection
            edges = []
            for i in range(N):
                if ins[i] != ins[i + 1]:
                    lo, hi = ts[i], ts[i + 1]
                    for _ in range(40):
                        m = (lo + hi) / 2
                        if (_dseg(_bz(s, m), caps) < D) == ins[i]: lo = m
                        else: hi = m
                    edges.append((lo + hi) / 2)
            bounds = [0.0] + edges + [1.0]; inside = ins[0]
            for j in range(len(bounds) - 1):
                t0, t1 = bounds[j], bounds[j + 1]
                if not inside and t1 - t0 > 1e-6:
                    part = _cubic_seg(s[0], s[1], s[2], s[3], t0, t1)
                    seg = (_bz(s, t0), part[0:2], part[2:4], part[4:6])
                    cur = (cur or []) + [seg]
                    if t1 < 1.0: pieces.append(cur); cur = None
                elif inside:
                    if cur: pieces.append(cur); cur = None
                inside = not inside
        if cur: pieces.append(cur)
        if not changed:
            out.append((segs, closed)); continue
        if closed and len(pieces) > 1 and pieces[0][0][0] == segs[0][0] and pieces[-1][-1][3] == segs[-1][3]:
            pieces[0] = pieces.pop() + pieces[0]
        out += [(p, False) for p in pieces if _plen(p) >= (OGAP_MIN if minlen is None else minlen)]
    if not changed: return d, False
    f = lambda *v: " ".join(_fmt(x) for x in v)
    o = []
    for segs, closed in out:
        o.append("M" + f(*segs[0][0]))
        for p0, p1, p2, p3 in segs:
            straight = all(abs((q[0] - p0[0]) * (p3[1] - p0[1]) - (q[1] - p0[1]) * (p3[0] - p0[0])) < 1e-6 for q in (p1, p2))
            o.append(("L" + f(*p3)) if straight else ("C" + f(*p1, *p2, *p3)))
        if closed: o.append("Z")
    return "".join(o), True

OGAP = 1.0   # clear white between an off slash and the strokes it cuts, at every weight
OGAP_MIN = 2.0   # cut-off remnants shorter than this (centreline length) are dropped

def outline_els(els, w):
    """The outline-visible elements at width w, with other strokes opened around any .O slash."""
    vis = [e for e in els if e.only != "f" and w >= getattr(e, "min_w", 0)]
    caps = []
    for e in vis:
        if getattr(e, "ogap", False):
            for segs, _ in _subpaths(e.d): caps += [(s[0], s[3]) for s in segs]
    if not caps: return vis
    D = w + OGAP; res = []
    for e in vis:
        if getattr(e, "ogap", False): res.append(e); continue
        if e.dot:
            if _dseg(e.dot, caps) >= D - w / 2 + dot_r(w): res.append(e)
            continue
        nd, ch = _trim_d(e.d, caps, D, getattr(e, 'omin', None))
        if not ch: res.append(e)
        elif nd: n = El(nd, closed=False); res.append(n)
    return res

# ---------------------------------------------------------------- svg output
def svg_outline(els, w, size=24):
    body = "".join(e.svg(w) for e in outline_els(els, w))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 24 24" fill="none" '
            'stroke="currentColor" stroke-width="%s" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
            % (size, size, _fmt(w), body))

def svg_filled(els, w, size=24, d=None):
    if d is None:
        _, d, _ = best_filled_d(els, w)
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 24 24" fill="currentColor">'
            '<path fill-rule="evenodd" clip-rule="evenodd" d="%s"/></svg>' % (size, size, d))

# ---------------------------------------------------------------- registry
REGISTRY = {}   # name -> (category, els, tags)
ORDER = []

def icon(name, cat, tags=""):
    def deco(fn):
        if name in REGISTRY: raise ValueError("duplicate icon " + name)
        els = fn()
        els = _flatten(els)
        REGISTRY[name] = (cat, els, tags); ORDER.append(name)
        return fn
    return deco

def _flatten(x):
    out = []
    for e in x:
        if isinstance(e, (list, tuple)): out += _flatten(e)
        else: out.append(e)
    return out

def reg(name, cat, els, tags=""):
    if name in REGISTRY: raise ValueError("duplicate icon " + name)
    REGISTRY[name] = (cat, _flatten(els), tags); ORDER.append(name)

# ---------------------------------------------------------------- helpers
def body(d):
    """Open silhouette (e.g. shoulders). Outline draws the open path; the filled
    style fills it as a closed shape."""
    return [P(d).oo, P(d.rstrip() + "Z").f.fo]

def head(d, x, y, size=4.5, spread=45):
    """Arrowhead chevron with tip at (x,y) pointing towards angle d (degrees, 0=east, 90=south)."""
    a1 = math.radians(d + 180 - spread); a2 = math.radians(d + 180 + spread)
    return pl((x + size * math.cos(a1), y + size * math.sin(a1)), (x, y),
              (x + size * math.cos(a2), y + size * math.sin(a2)))

def arc_arrow(cx, cy, r, a0, a1, size=4.5, at_end=True, spread=45):
    """Arc with a chord-balanced arrowhead at its end (a1) or start."""
    out = [arc(cx, cy, r, a0, a1)]
    a = a1 if at_end else a0
    sgn = 1 if (a1 - a0) > 0 else -1
    if not at_end: sgn = -sgn
    x = cx + r * math.cos(math.radians(a)); y = cy + r * math.sin(math.radians(a))
    h = size * math.cos(math.radians(spread))
    d_chord = math.degrees(math.asin(min(0.95, h / (2.0 * r))))
    tang = a + 90 * sgn - sgn * d_chord
    out.append(head(tang, x, y, size, spread=spread))
    return out


# ---------------------------------------------------------------- raster reference
def raster_ref(els, w, px=96):
    """Ground-truth raster of the filled style, painted op by op (alpha array)."""
    import cairocffi as cairo, numpy as np
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, px, px)
    ctx = cairo.Context(surf); ctx.scale(px / 24, px / 24)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(0, 0, 0, 1)
    class Pen:
        def moveTo(s, p): ctx.move_to(*p)
        def lineTo(s, p): ctx.line_to(*p)
        def curveTo(s, *q): ctx.curve_to(*[c for p in q for c in p])
        def qCurveTo(s, *q):
            offs = list(q[:-1]); end = q[-1]
            if end is None:
                st = ((offs[-1][0] + offs[0][0]) / 2, (offs[-1][1] + offs[0][1]) / 2); ctx.move_to(*st); end = st
            for i, c in enumerate(offs):
                e = ((c[0] + offs[i + 1][0]) / 2, (c[1] + offs[i + 1][1]) / 2) if i < len(offs) - 1 else end
                x0, y0 = ctx.get_current_point()
                ctx.curve_to(x0 + 2 / 3 * (c[0] - x0), y0 + 2 / 3 * (c[1] - y0), e[0] + 2 / 3 * (c[0] - e[0]), e[1] + 2 / 3 * (c[1] - e[1]), *e)
        def closePath(s): ctx.close_path()
        def endPath(s): pass
    def setp(e):
        ctx.new_path()
        if e.dot: ctx.arc(e.dot[0], e.dot[1], dot_r(w), 0, 6.2832); return
        to_path(e.d).draw(Pen())
    for e in els:
        if e.only == "o" or w < getattr(e, "min_w", 0): continue
        r = e.role
        if e.dot:
            ctx.set_operator(cairo.OPERATOR_CLEAR if r in "kh" else cairo.OPERATOR_OVER); setp(e); ctx.fill(); continue
        if r == "s":
            ctx.set_operator(cairo.OPERATOR_OVER); setp(e); ctx.set_line_width(w); ctx.stroke()
        elif r == "f":
            ctx.set_operator(cairo.OPERATOR_OVER); setp(e); ctx.fill_preserve(); ctx.set_line_width(w); ctx.stroke()
        elif r == "k":
            ctx.set_operator(cairo.OPERATOR_CLEAR); setp(e); ctx.set_line_width(w); ctx.stroke()
        elif r == "h":
            ctx.set_operator(cairo.OPERATOR_CLEAR); setp(e); ctx.fill()
        elif r in "FG":
            ctx.set_operator(cairo.OPERATOR_CLEAR); setp(e)
            if e.closed: ctx.fill_preserve()
            ctx.set_line_width(3 * w); ctx.stroke()
            if r == "F":
                ctx.set_operator(cairo.OPERATOR_OVER); setp(e); ctx.fill_preserve(); ctx.set_line_width(w); ctx.stroke()
    surf.flush()
    a = np.frombuffer(surf.get_data(), dtype=np.uint8).reshape(px, px, 4)[..., 3].astype(float) / 255
    return a.copy()

def best_filled_d(els, w, px=96):
    """Build the filled path both ways and keep the one matching the raster reference."""
    import numpy as np, io, cairosvg
    from PIL import Image
    ref = raster_ref(els, w, px)
    best = None
    for seed in (0, 1, 2, 3, 5):
        for fw in (True, False):
            MODE["fw"] = fw; MODE["seed"] = seed
            try:
                d = path_d(filled_path(els, w))
            except Exception:
                continue
            svg = svg_filled(els, w, d=d).replace("currentColor", "#000")
            im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")
            diff = float(np.abs(np.asarray(im)[..., 3] / 255 - ref).sum())
            if best is None or diff < best[0]: best = (diff, d, (fw, seed))
        if best and best[0] < 30: break
    MODE["fw"] = False; MODE["seed"] = 0
    return best
