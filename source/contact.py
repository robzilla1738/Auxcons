"""Contact sheets from a build. Usage: contact.py build.json out.png weight o|f|of [category] [cols] [px]"""
import io
import json
import math
import sys
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

source, out, weight, style = sys.argv[1:5]
category = sys.argv[5] if len(sys.argv) > 5 else "-"
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 10
px = int(sys.argv[7]) if len(sys.argv) > 7 else 44

items = json.loads(Path(source).read_text())
if category != "-":
    items = [item for item in items if item["cat"] == category]
styles = [{"o": "outline", "f": "filled"}[key] for key in style]
weight = str(float(weight))
font = ImageFont.load_default(size=11)
# Use the same column widths on every sheet so long names remain readable.
label_width = max(font.getlength(item["name"]) for item in items)
cell_width = max(px + 30, math.ceil((label_width + 16) / len(styles)))
cell_height = px + 30
row_height = cell_height + 18
width = cell_width * len(styles)
rows = math.ceil(len(items) / cols)
img = Image.new("RGB", (cols * width + 20, rows * row_height + 20), "#f6f6f8")
draw = ImageDraw.Draw(img)

for index, item in enumerate(items):
    row, col = divmod(index, cols)
    left, top = 10 + col * width, 10 + row * row_height
    for offset, variant in enumerate(styles):
        x = left + offset * cell_width
        bg = "#ffffff" if variant == "outline" else "#ecedf1"
        draw.rounded_rectangle((x + 2, top + 2, x + cell_width - 2, top + cell_height - 2), 8, fill=bg)
        svg = item[variant][weight].replace("currentColor", "#26272b")
        png = cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px)
        icon = Image.open(io.BytesIO(png)).convert("RGBA")
        img.paste(icon, (x + (cell_width - px) // 2, top + 15), icon)
    draw.text((left + width // 2, top + cell_height), item["name"], font=font, fill="#50505a", anchor="ma")

img.save(out)
print(out, img.size)
