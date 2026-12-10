"""Icons in context at real sizes, the way people see them in a UI.
usage: python3 ctx.py OUT.png --names a,b,c [--w 1.5] [--zoom 3]
Rows: outline then filled; each row shows every named icon at 16, 20 and 24 px on a light and a dark
strip, rendered at true pixel size and then enlarged zoom x with nearest-neighbour so you see the real pixels.
Put an icon next to the neighbours it should match in size, weight and density (e.g. scissors,pencil,brush,ruler)."""
import sys, os, io, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, sheet, cairosvg
from PIL import Image, ImageDraw, ImageFont

def png(svg, px, color):
    svg = svg.replace("currentColor", color)
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--names", required=True)
    ap.add_argument("--w", type=float, default=1.5); ap.add_argument("--zoom", type=int, default=3)
    a = ap.parse_args(); sheet.load()
    names = [n for n in a.names.split(",") if n in kit.REGISTRY]
    miss = [n for n in a.names.split(",") if n not in kit.REGISTRY]
    if miss: print("unknown:", miss)
    sizes = (16, 20, 24); z = a.zoom; gap = 10
    cell = sum(s + gap for s in sizes)
    try: font = ImageFont.truetype("DejaVuSans.ttf", 11)
    except Exception: font = ImageFont.load_default()
    W = (len(names) * cell + gap) * z; strip = (24 + 2 * gap) * z
    img = Image.new("RGB", (W, 4 * strip + 60 + 16 * len(names) // 12), (255, 255, 255)); dr = ImageDraw.Draw(img)
    y = 0
    for st in ("o", "f"):
        for bg, fg in (((250, 250, 252), "#1b1c20"), ((22, 23, 27), "#ececf0")):
            base = Image.new("RGB", (len(names) * cell + gap, 24 + 2 * gap), bg)
            x = gap
            for n in names:
                els = kit.REGISTRY[n][1]
                svg = kit.svg_outline(els, a.w) if st == "o" else kit.svg_filled(els, a.w)
                for s in sizes:
                    im = png(svg, s, fg); base.paste(im, (x, gap + 24 - s), im); x += s + gap
            img.paste(base.resize((base.width * z, base.height * z), Image.NEAREST), (0, y)); y += strip
    x = gap * z
    for n in names:
        dr.text((x, y + 6), n, fill=(60, 60, 70), font=font); x += cell * z
    img.save(a.out); print("wrote", a.out)

if __name__ == "__main__":
    main()
