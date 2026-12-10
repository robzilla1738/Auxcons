"""Zoomed join inspection with hint markers.
usage: python3 zoom.py OUTPREFIX [module ...] [--names a,b] [--per 4] [--px 180] [--nomark]
Each row = one icon at 7.5x (180px tiles): outline 1.25 | 1.5 | 2 | filled 1.25 | 1.5 | 2.
Red rings mark joins.py hints (geometry hints on all outline tiles, raster hints on their own tile).
Writes OUTPREFIX-1.png, -2.png ...  Look at every join, not only the marked ones."""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, sheet, review, joins
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor

def work(name):
    n, g, r = joins.check(name)
    els = kit.REGISTRY[name][1]; svgs = {}
    for w in kit.WIDTHS:
        _, d, _ = kit.best_filled_d(els, w)
        svgs[("o", w)] = kit.svg_outline(els, w); svgs[("f", w)] = kit.svg_filled(els, w, d=d)
    return name, g, r, svgs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("mods", nargs="*")
    ap.add_argument("--names", default=""); ap.add_argument("--per", type=int, default=4)
    ap.add_argument("--px", type=int, default=180); ap.add_argument("--nomark", action="store_true")
    a = ap.parse_args(); sheet.load()
    names = list(kit.ORDER)
    if a.names: names = [n for n in a.names.split(",") if n in kit.REGISTRY]
    elif a.mods:
        keep = set()
        for m in a.mods:
            src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", m + ".py")).read()
            keep |= {n for n in names if '@icon("%s"' % n in src}
        names = [n for n in names if n in keep]
    with ProcessPoolExecutor() as ex: res = list(ex.map(work, names))
    P = a.px; s = P / 24; pad = 6
    try: font = ImageFont.truetype("DejaVuSans.ttf", 12)
    except Exception: font = ImageFont.load_default()
    rowh = P + 34; W = pad + 6 * (P + pad)
    order = [("o", 1.25), ("o", 1.5), ("o", 2.0), ("f", 1.25), ("f", 1.5), ("f", 2.0)]
    for p in range(0, len(res), a.per):
        chunk = res[p:p + a.per]
        img = Image.new("RGB", (W, rowh * len(chunk) + pad), (246, 246, 248)); dr = ImageDraw.Draw(img)
        for i, (name, g, r, svgs) in enumerate(chunk):
            y = pad + i * rowh
            hint = "; ".join("%s %.2f@(%.1f,%.1f)" % (k, v, x, yy) for k, v, (x, yy) in g)[:150]
            dr.text((pad, y), name + ("   " + hint if hint else ""), fill=(60, 60, 70), font=font)
            y += 16
            for j, key in enumerate(order):
                x = pad + j * (P + pad)
                bg = review.grid_bg(P); im = review.png(svgs[key], P); bg.paste(im, (0, 0), im)
                d2 = ImageDraw.Draw(bg)
                if not a.nomark:
                    marks = []
                    if key[0] == "o": marks += [(xx, yy) for k, v, (xx, yy) in g]
                    marks += [(xx, yy) for (k, st, w, xx, yy, n) in r if st == key[0] and w == key[1]]
                    for (mx, my) in marks:
                        d2.ellipse([mx * s - 9, my * s - 9, mx * s + 9, my * s + 9], outline=(235, 40, 40), width=2)
                img.paste(bg, (x, y))
                dr.text((x + 2, y + P + 1), "%s %g" % ("outline" if key[0] == "o" else "filled", key[1]), fill=(140, 140, 150), font=font)
        img.save("%s-%d.png" % (a.out, p // a.per + 1))
    print("wrote", (len(res) + a.per - 1) // a.per, "sheets for", len(res), "icons ->", a.out + "-N.png")

if __name__ == "__main__": main()
