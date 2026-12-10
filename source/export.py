import json, os, re, shutil, sys
B = json.load(open(sys.argv[1])); OUT = sys.argv[2]
WL = {"1.25": "1.25", "1.5": "1.5", "2.0": "2"}
def inner(s): return re.sub(r'^<svg[^>]*>|</svg>$', '', s)
def head(s): return re.match(r'^<svg([^>]*)>', s).group(1)
for st in ("outline", "filled"):
    for w, wn in WL.items():
        d = os.path.join(OUT, "svg", st, wn); os.makedirs(d, exist_ok=True)
        sym = []
        for r in B:
            open(os.path.join(d, r["name"] + ".svg"), "w").write(r[st][w] + "\n")
            attrs = head(r[st][w]); attrs = re.sub(r' (xmlns|width|height)="[^"]*"', "", attrs)
            sym.append('<symbol id="%s"%s>%s</symbol>' % (r["name"], attrs, inner(r[st][w])))
        os.makedirs(os.path.join(OUT, "sprite"), exist_ok=True)
        open(os.path.join(OUT, "sprite", "%s-%s.svg" % (st, wn)), "w").write(
            '<svg xmlns="http://www.w3.org/2000/svg" style="display:none">\n' + "\n".join(sym) + "\n</svg>\n")
meta = [{"name": r["name"], "category": r["cat"], "tags": r["tags"].split()} for r in B]
json.dump(meta, open(os.path.join(OUT, "icons.json"), "w"), indent=1)
# compact data for the preview page
def oin(r, w="1.5"):  # outline inner with dot radius placeholder
    return re.sub(r'r="[\d.]+" fill="currentColor" stroke="none"', 'r="{D}" fill="currentColor" stroke="none"', inner(r["outline"][w]))
def fd(r, w): return re.search(r' d="([^"]*)"', r["filled"][w]).group(1)
def ovr(r):  # outline markup for weights whose parts differ from 1.5 (elements gated by min_w)
    return {WL[w]: oin(r, w) for w in ("1.25", "2.0") if oin(r, w) != oin(r)}
data = [[r["name"], r["cat"], r["tags"], oin(r), fd(r, "1.25"), fd(r, "1.5"), fd(r, "2.0")] + ([ovr(r)] if ovr(r) else []) for r in B]
os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
body = "[\n" + ",\n".join(json.dumps(x, separators=(",", ":")) for x in data) + "\n]\n"
with open(os.path.join(OUT, "preview", "icons-data.json"), "w") as f:
    f.write(body)
with open(os.path.join(OUT, "preview", "icons-data.js"), "w") as f:
    f.write("window.ICON_PACK_DATA=" + body.rstrip() + ";\n")
print("exported", len(B))
