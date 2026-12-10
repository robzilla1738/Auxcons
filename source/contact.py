"""Contact sheets from the build json. usage: contact.py build.json out.png w style(o|f|of) [cat] [cols] [px]"""
import sys, json, io
import cairosvg
from PIL import Image, ImageDraw, ImageFont
B = json.load(open(sys.argv[1])); out = sys.argv[2]; w = sys.argv[3]; style = sys.argv[4]
cat = sys.argv[5] if len(sys.argv) > 5 and sys.argv[5] != "-" else None
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 10; px = int(sys.argv[7]) if len(sys.argv) > 7 else 44
items = [r for r in B if not cat or r["cat"] == cat]
per = len(style); cell = px + 30
rows = (len(items) + cols - 1) // cols
img = Image.new("RGB", (cols * cell * per + 20, rows * (cell + 14) + 20), (246, 246, 248))
dr = ImageDraw.Draw(img)
try: font = ImageFont.truetype("DejaVuSans.ttf", 10)
except Exception: font = ImageFont.load_default()
for i, r in enumerate(items):
    rr, c = divmod(i, cols)
    for s, st in enumerate(style):
        x = 10 + (c * per + s) * cell; y = 10 + rr * (cell + 14)
        dr.rounded_rectangle([x + 2, y + 2, x + cell - 2, y + cell - 2], 8, fill=(255, 255, 255) if st == "o" else (236, 237, 241))
        svg = r["outline" if st == "o" else "filled"][w].replace("currentColor", "#26272b")
        im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")
        img.paste(im, (x + 15, y + 15), im)
    nm = r["name"]; maxw = cell * per - 8
    while dr.textlength(nm, font=font) > maxw and len(nm) > 3: nm = nm.rstrip("…")[:-1] + "…"
    dr.text((10 + c * per * cell + 4, y + cell - 1), nm, fill=(90, 90, 100), font=font)
img.save(out); print(out, img.size)
