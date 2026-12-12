"""Render contact sheets and run checks.
usage: python3 sheet.py OUT.png [module ...] [--w 1.5] [--px 48] [--names a,b]"""
import sys, os, io, importlib, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit, cairosvg
from PIL import Image, ImageDraw, ImageFont

# Lucide/manifest naming aliases attached as search tags on canonical pack icons
ALIASES = {
    "arrows-swap": "arrow-right-left",
    "undo": "undo-2",
    "redo": "redo-2",
    "history": "rotate-ccw-clock",
    "more-horizontal": "ellipsis",
    "pencil-line": "pen-line",
    "align-left": "text-align-start text",
    "alert-circle": "circle-alert",
    "check-circle": "circle-check check-circle-2",
    "plus-circle": "circle-plus",
    "help-circle": "circle-question-mark circle-help",
    "stop-circle": "circle-stop",
    "x-circle": "circle-x",
    "alert-triangle": "triangle-alert",
    "alert-octagon": "octagon-alert",
    "layout-sidebar": "panel-left",
    "check-square": "square-check",
    "plus-square": "square-plus",
    "terminal-square": "square-terminal",
    "union": "squares-unite",
    "smartwatch": "watch",
    "mouse-pointer": "mouse-pointer-2",
    "cursor-click": "mouse-pointer-click",
    "antenna": "radio-tower",
    "volume-high": "volume-2",
    "user-cog": "user-round-cog",
    "user-circle": "circle-user circle-user-round",
    "contact-book": "contact",
    "message-plus": "message-square-plus",
    "messages": "messages-square",
    "wand": "wand-sparkles",
    "bar-chart-horizontal": "chart-bar-big",
    "bar-chart": "chart-column",
    "line-chart": "chart-line",
    "pie-chart": "chart-pie",
    "home": "house",
    "car": "car-front",
    "train": "train-front",
    "door": "door-open",
    "waves": "waves-horizontal",
    "tree": "tree-pine",
    "gamepad": "gamepad-2",
    "music-note": "eighth-note",
    "password": "rectangle-ellipsis",
    "external-link": "square-arrow-out-up-right",
    "file-audio": "file-music",
    "file-video": "file-play",
    "trash": "trash-2",
    "layout-columns": "columns-2",
    "unlock": "lock-open",
    "file-code": "file-code-2",
    "file-key": "file-key-2",
    "folder-git": "folder-git-2",
    "table": "sheet",
    "git-commit": "git-commit-horizontal",
    "code-xml": "code-2",
    "list-checks": "list-todo",
    "sliders-horizontal": "settings-2",
    "test-tube": "test-tube-diagonal",
    "settings": "cog",
    "repeat": "repeat-2",
    "users": "users-round",
}

MODULE_NAMES = {}

def load():
    """Load modules in dependency order and record the icons each registers."""
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")
    names = sorted(f[:-3] for f in os.listdir(d) if f.endswith(".py") and not f.startswith("_"))
    for n in names:
        if n not in MODULE_NAMES:
            start = len(kit.ORDER)
            importlib.import_module("icons." + n)
            MODULE_NAMES[n] = kit.ORDER[start:]
    for name, extra in ALIASES.items():
        if name in kit.REGISTRY:
            cat, els, tags = kit.REGISTRY[name]
            cur = tags.split()
            add = [t for t in extra.split() if t not in cur]
            if add:
                kit.REGISTRY[name] = (cat, els, " ".join(cur + add))

def select_names(mods, names):
    """Select registered icons, including families created by loops and helpers."""
    load()
    if names:
        return [n for n in names.split(",") if n in kit.REGISTRY]
    if not mods:
        return list(kit.ORDER)
    keep = {name for mod in mods for name in MODULE_NAMES[mod]}
    return [n for n in kit.ORDER if n in keep]

def png(svg, px):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=px, output_height=px))).convert("RGBA")

def check(name, els, w=2.0):
    issues = []
    try:
        p = kit.outline_path(els, w)
        x0, y0, x1, y1 = p.bounds
        if x0 < 0.99 or y0 < 0.99 or x1 > 23.01 or y1 > 23.01:
            issues.append("bounds %.2f %.2f %.2f %.2f" % (x0, y0, x1, y1))
        f = kit.filled_path(els, w)
        if f.area < 1: issues.append("filled empty")
    except Exception as e:
        issues.append("ERR %r" % e)
    return issues

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out"); ap.add_argument("mods", nargs="*")
    ap.add_argument("--w", type=float, default=1.5); ap.add_argument("--px", type=int, default=48)
    ap.add_argument("--names", default=""); ap.add_argument("--cols", type=int, default=10)
    ap.add_argument("--styles", default="o,f")
    a = ap.parse_args()
    names = select_names(a.mods, a.names)
    styles = a.styles.split(",")
    cell = a.px + 34; per = len(styles)
    cols = a.cols
    rows = (len(names) + cols - 1) // cols
    W = cols * cell * per + 20; H = rows * (cell + 14) + 20
    img = Image.new("RGB", (W, H), (246, 246, 248))
    dr = ImageDraw.Draw(img)
    try: font = ImageFont.truetype("DejaVuSans.ttf", 10)
    except Exception: font = ImageFont.load_default()
    bad = 0
    for i, n in enumerate(names):
        cat, els, _ = kit.REGISTRY[n]
        iss = check(n, els)
        if iss: bad += 1; print("!!", n, iss)
        r, c = divmod(i, cols)
        for s, st in enumerate(styles):
            x = 10 + (c * per + s) * cell; y = 10 + r * (cell + 14)
            dr.rounded_rectangle([x + 2, y + 2, x + cell - 2, y + cell - 2], 8, fill=(255, 255, 255) if s == 0 else (236, 237, 241))
            try:
                svg = kit.svg_outline(els, a.w) if st == "o" else kit.svg_filled(els, a.w)
                svg = svg.replace("currentColor", "#26272b")
                im = png(svg, a.px)
                img.paste(im, (x + 17, y + 17), im)
            except Exception as e:
                print("render err", n, e)
        dr.text((10 + c * per * cell + 4, y + cell - 1), n[:26], fill=(90, 90, 100), font=font)
    img.save(a.out)
    print("rendered", len(names), "icons;", bad, "with issues ->", a.out)

if __name__ == "__main__":
    main()
