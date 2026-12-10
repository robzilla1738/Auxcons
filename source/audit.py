"""Geometry audit: measures every icon so odd proportions stand out.
usage: python3 audit.py [module ...] [--names a,b] [--all]
Per icon (outline @1.5, measured on a 240px raster = 10px per unit):
  box   ink bounding box in grid units (x0 y0 x1 y1) and its width x height
  ctr   offset of the ink bbox centre from (12,12)        (flag if > 0.5)
  mass  offset of the ink centre of mass from (12,12)      (flag if > 1.0, optical drift)
  ink   ink coverage % outline / filled                    (flag vs category median)
  sym   mirror mismatch % left-right and top-bottom        (flag 'near-sym' if 1-8%: almost but not exactly symmetric)
  grid  points off the 0.25 grid (endpoints of M/L/C/Q/A)
Flags are hints, not verdicts: look at the icon before changing anything."""
import sys, os, argparse, statistics, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, sheet
import numpy as np
PX = 240; S = PX / 24

def arr(svg):
    im = sheet.png(svg.replace("currentColor", "#000"), PX)
    return (np.asarray(im)[:, :, 3] > 127)

def offgrid(els):
    """Horizontal/vertical straight segments whose constant coordinate is off the 0.25 grid."""
    def og(v): return abs(v * 4 - round(v * 4)) > 0.02
    n = 0; tot = 0
    for e in kit._flatten(els):
        d = getattr(e, "d", None)
        if not d: continue
        try: cmds = kit.parse_d(d)
        except Exception: continue
        cur = start = None
        for c, a in cmds:
            if c == "M": cur = start = (a[0], a[1])
            elif c in "LZ":
                p = (a[0], a[1]) if c == "L" else start
                if cur and p:
                    if abs(p[0] - cur[0]) < 1e-6 and abs(p[1] - cur[1]) > 0.3: tot += 1; n += og(p[0])
                    elif abs(p[1] - cur[1]) < 1e-6 and abs(p[0] - cur[0]) > 0.3: tot += 1; n += og(p[1])
                cur = p
            elif len(a) >= 2: cur = (a[-2], a[-1])
    return n, tot

def measure(name):
    cat, els, _ = kit.REGISTRY[name]
    o = arr(kit.svg_outline(els, 1.5))
    _, d, _ = kit.best_filled_d(els, 1.5)
    f = arr(kit.svg_filled(els, 1.5, d=d))
    ys, xs = np.nonzero(o)
    x0, x1, y0, y1 = xs.min() / S, (xs.max() + 1) / S, ys.min() / S, (ys.max() + 1) / S
    cx, cy = (x0 + x1) / 2 - 12, (y0 + y1) / 2 - 12
    mx, my = xs.mean() / S + 0.5 / S - 12, ys.mean() / S + 0.5 / S - 12
    a, b, c, e = int(round(x0 * S)), int(round(x1 * S)), int(round(y0 * S)), int(round(y1 * S))
    crop = o[c:e, a:b]; ink = crop.sum()
    symx = (crop ^ crop[:, ::-1]).sum() / (2 * ink) * 100
    symy = (crop ^ crop[::-1, :]).sum() / (2 * ink) * 100
    og, tot = offgrid(els)
    return dict(name=name, cat=cat, box=(x0, y0, x1, y1), w=x1 - x0, h=y1 - y0, ctr=(cx, cy), mass=(mx, my),
                inko=o.mean() * 100, inkf=f.mean() * 100, symx=symx, symy=symy, og=og, pts=tot)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("mods", nargs="*"); ap.add_argument("--names", default="")
    ap.add_argument("--all", action="store_true", help="print every icon, not only flagged ones")
    a = ap.parse_args()
    sheet.load()
    names = list(kit.ORDER)
    if a.names: names = [n for n in names if n in a.names.split(",")]
    elif a.mods:
        keep = set()
        for m in a.mods:
            src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", m + ".py")).read()
            keep |= {n for n in names if '@icon("%s"' % n in src}
        names = [n for n in names if n in keep]
    from concurrent.futures import ProcessPoolExecutor
    allm = list(ProcessPoolExecutor().map(measure, kit.ORDER, chunksize=8))
    med = {}
    for r in allm: med.setdefault(r["cat"], []).append(r["inko"])
    med = {k: statistics.median(v) for k, v in med.items()}
    gmed = statistics.median(r["inko"] for r in allm)
    print("%-26s %-23s %-11s %-11s %-11s %-11s %-13s %s" % ("icon", "box x0 y0 x1 y1", "w x h", "ctr", "mass", "ink o/f", "sym lr/tb", "flags"))
    for r in allm:
        if r["name"] not in names: continue
        fl = []
        if abs(r["ctr"][0]) > 0.5 or abs(r["ctr"][1]) > 0.5: fl.append("off-centre")
        if abs(r["mass"][0]) > 1.0 or abs(r["mass"][1]) > 1.0: fl.append("mass-drift")
        if max(r["w"], r["h"]) < 16.5: fl.append("small")
        if r["inko"] < gmed * 0.6: fl.append("light")
        if r["inko"] > gmed * 1.6: fl.append("heavy")
        if 1.0 < r["symx"] < 8: fl.append("near-sym-lr")
        if 1.0 < r["symy"] < 8: fl.append("near-sym-tb")
        if r["og"]: fl.append("offgrid %d/%d" % (r["og"], r["pts"]))
        if fl or a.all:
            b = r["box"]
            print("%-26s %5.2f %5.2f %5.2f %5.2f  %5.2fx%-5.2f %+5.2f%+5.2f %+5.2f%+5.2f %4.1f/%-5.1f %4.1f/%-6.1f %s" % (
                r["name"], b[0], b[1], b[2], b[3], r["w"], r["h"], r["ctr"][0], r["ctr"][1], r["mass"][0], r["mass"][1],
                r["inko"], r["inkf"], r["symx"], r["symy"], ", ".join(fl)))
    print("median outline ink %% overall %.1f; by category: %s" % (gmed, ", ".join("%s %.1f" % kv for kv in med.items())))

if __name__ == "__main__": main()
