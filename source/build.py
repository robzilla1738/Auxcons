import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sheet, kit
from concurrent.futures import ProcessPoolExecutor
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/user/out"
sheet.load()

# Keep the preview's New filter independent of catalog order.
NEW_SERIES = ("q_", "r_", "s_", "t_")
NEW_ICONS = {name for module, names in sheet.MODULE_NAMES.items()
             if module.startswith(NEW_SERIES) for name in names}

def work(name):
    cat, els, tags = kit.REGISTRY[name]
    res = {"name": name, "cat": cat, "tags": tags, "outline": {}, "filled": {}, "diff": {}}
    if name in NEW_ICONS:
        res["new"] = True
    for w in kit.WIDTHS:
        res["outline"][str(w)] = kit.svg_outline(els, w)
        diff, d, fw = kit.best_filled_d(els, w)
        res["filled"][str(w)] = kit.svg_filled(els, w, d=d)
        res["diff"][str(w)] = round(diff, 1)
    return res

if __name__ == "__main__":
    t = time.time()
    with ProcessPoolExecutor() as ex:
        results = list(ex.map(work, kit.ORDER, chunksize=8))
    os.makedirs(OUT, exist_ok=True)
    json.dump(results, open(os.path.join(OUT, "_build.json"), "w"))
    rc = {n for n in kit.ORDER if any(getattr(e, "round_cut", False) for e in kit.REGISTRY[n][1])}
    bad = [(r["name"], w, v) for r in results for w, v in r["diff"].items() if v > (150 if r["name"] in rc else 60)]  # .R rounds corners the raster reference leaves sharp
    print("built", len(results), "in %.0fs" % (time.time() - t)); print("suspect:", bad)
