"""Join and contact checker: finds places where lines meet imperfectly.
usage: python3 joins.py [module ...] [--names a,b] [--quiet]
Two kinds of checks, both are HINTS to look at, not verdicts.

A. Geometry (outline centerlines, per icon):
   near   an open stroke END lies 0.02..2.5 units from another stroke's centerline or end:
          'over' = it pokes past that centerline (cap shows as a bump on the far side)
          'short'= it stops before it (notch, gap or near-touch)
          A clean T/L join has the end exactly ON the other centerline (d <= 0.02).
   kink   inside one path, direction changes by 1..25 degrees at a segment junction
          (should be smooth (0) or a clear corner).
   stub   a straight segment shorter than 0.3 units inside a path (tiny wobble).
B. Raster at 8 px/unit, for outline and filled at 1.25, 1.5 and 2:
   thin-ink  ink thinner than ~0.8 units (slivers, spikes, needle-thin wedges)
   thin-gap  white gap narrower than ~0.8 units (near-touches, clogging, hairline knock-outs)
   Each is reported with its position in grid units."""
import sys, os, math, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, sheet
import numpy as np

# ---------------------------------------------------------------- geometry
def contours(e):
    """Sampled centerline contours of an element: list of (pts Nx2, closed, junctions[(i, tangent_in, tangent_out)])."""
    p = kit.to_path(e.d)
    out = []; cur = None; pts = []; junc = []; closed = False; start = None
    def flush():
        if len(pts) > 1: out.append((np.array(pts), closed, list(junc)))
    for verb, ps in p:
        v = verb.name
        if v == "MOVE":
            flush(); pts = [ps[0]]; junc = []; closed = False; start = ps[0]; cur = ps[0]; seg_kind = None
        elif v in ("LINE", "QUAD", "CUBIC"):
            seg = [cur] + list(ps)
            n = 1 if v == "LINE" else 8
            new = []
            for k in range(1, n + 1):
                t = k / n
                if v == "LINE": q = ps[0]
                elif v == "QUAD":
                    a, b, c = seg; u = 1 - t
                    q = (u*u*a[0] + 2*u*t*b[0] + t*t*c[0], u*u*a[1] + 2*u*t*b[1] + t*t*c[1])
                else:
                    a, b, c, d = seg; u = 1 - t
                    q = tuple(u**3*a[i] + 3*u*u*t*b[i] + 3*u*t*t*c[i] + t**3*d[i] for i in (0, 1))
                new.append(q)
            # tangents at the junction
            t_out = np.subtract(seg[1], seg[0])
            if np.hypot(*t_out) < 1e-9 and len(seg) > 2: t_out = np.subtract(seg[2], seg[0])
            junc.append((len(pts) - 1, v, t_out, np.subtract(seg[-1], seg[-2]) if np.hypot(*np.subtract(seg[-1], seg[-2])) > 1e-9 else np.subtract(seg[-1], seg[0])))
            pts += new; cur = ps[-1]
        elif v == "CLOSE":
            if start is not None and np.hypot(cur[0] - start[0], cur[1] - start[1]) > 1e-6:
                junc.append((len(pts) - 1, "LINE", np.subtract(start, cur), np.subtract(start, cur))); pts.append(start)
            closed = True; flush(); pts = []; junc = []
    flush()
    return out

def seg_dist(P, A, B):
    """Distance from point P to polyline segments A->B (arrays Mx2). Returns (d, nearest point)."""
    AB = B - A; L2 = (AB ** 2).sum(1); L2[L2 == 0] = 1e-12
    t = np.clip(((P - A) * AB).sum(1) / L2, 0, 1)
    Q = A + AB * t[:, None]; d = np.hypot(*(Q - P).T)
    i = d.argmin(); return d[i], Q[i]

def geom_issues(els):
    items = []
    for ei, e in enumerate(els):
        if e.only == "f" or e.dot or not getattr(e, "d", None): continue
        for ci, (pts, closed, junc) in enumerate(contours(e)):
            items.append((ei, ci, pts, closed, junc))
    iss = []
    for (ei, ci, pts, closed, junc) in items:
        # kinks and stubs
        for k in range(1, len(junc)):
            i, v, tin_next, _ = junc[k]
            tout_prev = junc[k - 1][3]
            a = math.degrees(math.atan2(tout_prev[0]*tin_next[1] - tout_prev[1]*tin_next[0], tout_prev[0]*tin_next[0] + tout_prev[1]*tin_next[1]))
            if 1.0 < abs(a) < 25: iss.append(("kink", abs(a), tuple(pts[i])))
        for k in range(len(pts) - 1):
            pass
        for k, (i, v, _, _) in enumerate(junc):
            if v == "LINE":
                L = np.hypot(*(pts[i + 1] - pts[i])) if i + 1 < len(pts) else 9
                if 1e-6 < L < 0.3: iss.append(("stub", L, tuple(pts[i])))
        if closed: continue
        for end, inner in ((pts[0], pts[1]), (pts[-1], pts[-2])):
            tdir = end - inner; n = np.hypot(*tdir); tdir = tdir / n if n else tdir
            best = None
            for (ej, cj, q, cl, _) in items:
                if ej == ei and cj == ci:
                    # same contour: ignore the part near this end (arc length 3)
                    seglen = np.hypot(*np.diff(pts, axis=0).T); s = np.concatenate([[0], np.cumsum(seglen)])
                    far = s > 3 if end is pts[0] else s < s[-1] - 3
                    if far.sum() < 2: continue
                    idx = np.nonzero(far)[0]; q = pts[idx[0]:idx[-1] + 1]
                if len(q) < 2: continue
                A, B = q[:-1], q[1:]
                if cl: pass
                d, Q = seg_dist(end, A, B)
                if best is None or d < best[0]: best = (d, Q, ej)
            if best and 0.02 < best[0] < 2.5:
                d, Q, ej = best
                kind = "over" if np.dot(end - Q, tdir) > 0 else "short"
                iss.append(("near-" + kind, d, tuple(end)))
    return iss

# ---------------------------------------------------------------- raster
PX = 192; S = PX / 24
def disk(r):
    o = []
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if dx*dx + dy*dy <= r*r: o.append((dy, dx))
    return o
def erode(m, K):
    out = np.ones_like(m); pad = max(max(abs(a), abs(b)) for a, b in K)
    P = np.pad(m, pad, constant_values=False)
    for dy, dx in K: out &= P[pad+dy:pad+dy+m.shape[0], pad+dx:pad+dx+m.shape[1]]
    return out
def dilate(m, K):
    out = np.zeros_like(m); pad = max(max(abs(a), abs(b)) for a, b in K)
    P = np.pad(m, pad, constant_values=False)
    for dy, dx in K: out |= P[pad+dy:pad+dy+m.shape[0], pad+dx:pad+dx+m.shape[1]]
    return out
K = disk(3)  # radius 3px = 0.375u -> features thinner than ~0.75u are flagged
def blobs(mask, minpx=6, pix=False):
    """Connected components (4-neighbour) with at least minpx pixels -> list of (cx, cy, n) in grid units."""
    seen = np.zeros_like(mask); res = []
    ys, xs = np.nonzero(mask)
    for y0, x0 in zip(ys, xs):
        if seen[y0, x0]: continue
        st = [(y0, x0)]; seen[y0, x0] = True; pix_ = []
        while st:
            y, x = st.pop(); pix_.append((y, x))
            for ny, nx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                if 0 <= ny < mask.shape[0] and 0 <= nx < mask.shape[1] and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True; st.append((ny, nx))
        if len(pix_) >= minpx:
            a = np.array(pix_)
            res.append((a[:, 1].mean() / S, a[:, 0].mean() / S, len(pix_)) + ((pix_,) if pix else ()))
    return res
def raster_issues(svg):
    im = sheet.png(svg.replace("currentColor", "#000"), PX); ink = np.asarray(im)[:, :, 3] > 127
    opened = dilate(erode(ink, K), K); thin_ink = ink & ~opened
    # ignore the outer 1px ring of each shape (antialias staircase) by requiring >= minpx
    closed = erode(dilate(ink, K), K); thin_gap = closed & ~ink
    gaps = [b for b in blobs(thin_gap, 10, pix=True) if not _crotch(ink, b)]
    return blobs(thin_ink, 10), [(x, y, n) for (x, y, n, _) in gaps]

def _label(m):
    lab = np.zeros(m.shape, int); k = 0
    for y0, x0 in zip(*np.nonzero(m)):
        if lab[y0, x0]: continue
        k += 1; st = [(y0, x0)]; lab[y0, x0] = k
        while st:
            y, x = st.pop()
            for ny, nx in ((y+1, x), (y-1, x), (y, x+1), (y, x-1), (y+1, x+1), (y-1, x-1), (y+1, x-1), (y-1, x+1)):
                if 0 <= ny < m.shape[0] and 0 <= nx < m.shape[1] and m[ny, nx] and not lab[ny, nx]:
                    lab[ny, nx] = k; st.append((ny, nx))
    return lab

def _crotch(ink, b):
    """True if the gap blob sits in the angle of one locally connected piece of ink (a V or a corner),
    False if it separates two pieces of ink that come close (a real near-touch)."""
    x, y, n, pix = b; R = int(1.25 * S)
    cy, cx = int(y * S), int(x * S)
    y0, y1, x0, x1 = max(cy - R, 0), min(cy + R, ink.shape[0]), max(cx - R, 0), min(cx + R, ink.shape[1])
    win = ink[y0:y1, x0:x1]; lab = _label(win)
    bm = np.zeros_like(win)
    for (py, px) in pix:
        if y0 <= py < y1 and x0 <= px < x1: bm[py - y0, px - x0] = True
    ring = dilate(bm, disk(2)) & win
    ids = set(np.unique(lab[ring])) - {0}
    return len(ids) <= 1

def check(name):
    cat, els, _ = kit.REGISTRY[name]
    g = geom_issues(kit._flatten(els))
    r = []
    for w in kit.WIDTHS:
        _, d, _ = kit.best_filled_d(els, w)
        for st, svg in (("o", kit.svg_outline(els, w)), ("f", kit.svg_filled(els, w, d=d))):
            ti, tg = raster_issues(svg)
            for (x, y, n) in ti: r.append(("thin-ink", st, w, x, y, n))
            for (x, y, n) in tg: r.append(("thin-gap", st, w, x, y, n))
    return name, g, r

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("mods", nargs="*"); ap.add_argument("--names", default="")
    a = ap.parse_args(); sheet.load()
    names = list(kit.ORDER)
    if a.names: names = [n for n in names if n in a.names.split(",")]
    elif a.mods:
        keep = set()
        for m in a.mods:
            src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", m + ".py")).read()
            keep |= {n for n in names if '@icon("%s"' % n in src}
        names = [n for n in names if n in keep]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor() as ex: res = list(ex.map(check, names, chunksize=4))
    clean = 0
    for name, g, r in res:
        if not g and not r: clean += 1; continue
        print("==", name)
        for kind, v, (x, y) in g: print("   %-11s %5.2f at (%.2f, %.2f)" % (kind, v, x, y))
        agg = {}
        for kind, st, w, x, y, n in r:
            key = (kind, st, round(x * 2) / 2, round(y * 2) / 2); agg.setdefault(key, []).append(w)
        for (kind, st, x, y), ws in sorted(agg.items()):
            print("   %-11s %s at (%.1f, %.1f) widths %s" % (kind, "outline" if st == "o" else "filled", x, y, ",".join("%g" % w for w in ws)))
    print("checked", len(res), "icons;", clean, "with no hints")

if __name__ == "__main__": main()
