"""Author <name>_labels.json from verified OCR: python3 mk.py <name> (reads spec_<name>.py)"""
import json, re, sys, importlib.util
name = sys.argv[1]
ocr = {k: (t, b) for k, t, _, b in json.load(open(name + "_ocr.json"))}
spec = importlib.util.spec_from_file_location("s", "spec_%s.py" % name); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
def U(ix):
    bs = [ocr[i][1] for i in ix]; x0 = min(b[0] for b in bs); y0 = min(b[1] for b in bs)
    return [x0, y0, max(b[0] + b[2] for b in bs) - x0, max(b[1] + b[3] for b in bs) - y0]
def auto(t):
    t = re.sub(r"^(\d+[ab]?)(?=[A-Z(])", r"\1 ", t)
    return t
labels, used = [], set()
for item in S.MERGE:  # (text, [groups], opts)
    text, ix, opts = (item + ({},))[:3]
    used.update(ix); d = {"text": text, "box": opts.pop("box", None) or U(ix)}; d.update(opts); labels.append(d)
KEEP = getattr(S, "KEEP", None)
for k, (t, b) in ocr.items():
    if KEEP is not None:
        if k in used or k not in KEEP: continue
        t = KEEP[k]; d = {"text": t, "box": b}
        if not re.match(r"^\d", t): d["plain"] = True
        labels.append(d); continue
    if k in used or k in S.SKIP or (getattr(S, "SKIPDASH", False) and b[2] <= 5): continue
    t = S.FIX.get(k, auto(t))
    if not t: print("EMPTY", k); continue
    d = {"text": t, "box": b}
    if not re.match(r"^\d", t): d["plain"] = True
    labels.append(d)
for item in getattr(S, "EXTRA", []): labels.append(item)
json.dump({"title": S.TITLE, "desc": S.DESC, "numbold": getattr(S, "NUMBOLD", False), "labels": labels}, open(name + "_labels.json", "w"), indent=0)
print(name, len(labels), "labels")
for L in labels: print("  ", L["text"])
