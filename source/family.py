"""Side-by-side family comparison at large size, keylines overlaid.
usage: python3 family.py OUT.png name1,name2,... [--w 1.5] [--px 150] [--cols 6]
Row pairs: outline then filled for each icon."""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, sheet, review
from PIL import Image, ImageDraw, ImageFont
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("names")
ap.add_argument("--w", type=float, default=1.5); ap.add_argument("--px", type=int, default=150); ap.add_argument("--cols", type=int, default=6)
a = ap.parse_args(); sheet.load()
names = [n for n in a.names.split(",") if n]
missing = [n for n in names if n not in kit.REGISTRY]
if missing: print("unknown:", missing); names = [n for n in names if n in kit.REGISTRY]
P, pad = a.px, 8; cols = a.cols; rows = (len(names) + cols - 1) // cols
img = Image.new("RGB", (pad + cols * (P + pad), pad + rows * (2 * P + pad + 18)), (246, 246, 248)); dr = ImageDraw.Draw(img)
try: font = ImageFont.truetype("DejaVuSans.ttf", 12)
except Exception: font = ImageFont.load_default()
for i, n in enumerate(names):
    r, c = divmod(i, cols); x = pad + c * (P + pad); y = pad + r * (2 * P + pad + 18)
    els = kit.REGISTRY[n][1]; _, d, _ = kit.best_filled_d(els, a.w)
    dr.text((x, y), n, fill=(60, 60, 70), font=font)
    for k, svg in enumerate([kit.svg_outline(els, a.w), kit.svg_filled(els, a.w, d=d)]):
        bg = review.grid_bg(P); im = review.png(svg, P); bg.paste(im, (0, 0), im); img.paste(bg, (x, y + 16 + k * P))
img.save(a.out); print("wrote", a.out, len(names), "icons")
