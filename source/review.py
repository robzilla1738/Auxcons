"""Close-up review renders + checks for one module (or named icons).
usage: python3 review.py OUTPREFIX module [--names a,b] [--per 6]
Writes OUTPREFIX-1.png, -2.png ... Each row = one icon:
  outline 1.25 | 1.5 | 2  (120px, faint 24-grid + keylines) | filled 1.25 | 1.5 | 2 | actual 24px & 16px (outline, filled @1.5)
Also prints bounds/filled problems (filled is checked against a raster reference, diff>60 = suspect)."""
import sys, os, io, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, sheet, cairosvg
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ProcessPoolExecutor
BIG = 120

def grid_bg(px):
    im = Image.new("RGB", (px, px), (255, 255, 255)); d = ImageDraw.Draw(im); s = px / 24
    for i in range(25):
        c = (238, 238, 243) if i % 2 else (228, 228, 236)
        d.line([(i * s, 0), (i * s, px)], fill=c); d.line([(0, i * s), (px, i * s)], fill=c)
    k = (205, 220, 250)
    d.ellipse([2 * s, 2 * s, 22 * s, 22 * s], outline=k)
    d.rounded_rectangle([3 * s, 3 * s, 21 * s, 21 * s], 3 * s, outline=k)
    d.rectangle([1 * s, 1 * s, 23 * s, 23 * s], outline=(250, 200, 200))
    return im

def work(name):
    cat, els, _ = kit.REGISTRY[name]
    out = {"name": name, "o": {}, "f": {}, "issues": sheet.check(name, els), "diff": {}}
    for w in kit.WIDTHS:
        out["o"][w] = kit.svg_outline(els, w)
        diff, d, _ = kit.best_filled_d(els, w)
        out["f"][w] = kit.svg_filled(els, w, d=d); out["diff"][w] = round(diff, 1)
    return out

def png(svg, px): return sheet.png(svg.replace("currentColor", "#26272b"), px)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("mods", nargs="*")
    ap.add_argument("--names", default=""); ap.add_argument("--per", type=int, default=6)
    a = ap.parse_args()
    sheet.load(a.mods or None)
    names = [n for n in kit.ORDER if (not a.names or n in a.names.split(","))
             and (a.names or not a.mods or True)]
    if a.mods and not a.names:
        import importlib
        mod_names = set()
        for m in a.mods:
            src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons", m + ".py")).read()
            mod_names |= {n for n in kit.ORDER if ('"%s"' % n) in src}
        names = [n for n in names if n in mod_names]
    with ProcessPoolExecutor() as ex: res = list(ex.map(work, names))
    try: font = ImageFont.truetype("DejaVuSans.ttf", 13)
    except Exception: font = ImageFont.load_default()
    pad = 8; rowh = BIG + 2 * pad + 18; W = pad + 6 * (BIG + pad) + 110
    for p in range(0, len(res), a.per):
        chunk = res[p:p + a.per]
        img = Image.new("RGB", (W, rowh * len(chunk) + pad), (246, 246, 248)); dr = ImageDraw.Draw(img)
        for i, r in enumerate(chunk):
            y = pad + i * rowh
            dr.text((pad, y), "%s   diffs %s %s" % (r["name"], list(r["diff"].values()), " ".join(r["issues"])), fill=(60, 60, 70), font=font)
            y += 18
            for j, (st, w) in enumerate([("o", 1.25), ("o", 1.5), ("o", 2.0), ("f", 1.25), ("f", 1.5), ("f", 2.0)]):
                x = pad + j * (BIG + pad); bg = grid_bg(BIG); im = png(r[st][w], BIG); bg.paste(im, (0, 0), im)
                img.paste(bg, (x, y))
            x = pad + 6 * (BIG + pad)
            for k, (st, px) in enumerate([("o", 24), ("f", 24), ("o", 16), ("f", 16)]):
                im = png(r[st][1.5], px); img.paste(im, (x + (k % 2) * 40, y + 10 + (k // 2) * 40), im)
        fn = "%s-%d.png" % (a.out, p // a.per + 1); img.save(fn)
    for r in res:
        lim = 150 if any(getattr(e, "round_cut", False) for e in kit.REGISTRY[r["name"]][1]) else 60  # .R rounds corners the reference leaves sharp
        bad = [w for w, v in r["diff"].items() if v > lim]
        if r["issues"] or bad: print("!!", r["name"], r["issues"], "filled suspect at", bad, r["diff"])
    print("reviewed", len(res), "icons ->", a.out + "-N.png", "(%d files)" % ((len(res) + a.per - 1) // a.per))

if __name__ == "__main__": main()
