"""Underline/strike detection v2: a mark is a thin horizontal line whose extent hugs a run of words
(table borders that extend into empty cell padding are rejected).  python3 -I marks2.py in.pdf out.json"""
import sys, json, pymupdf as fitz
doc = fitz.open(sys.argv[1]); res = []
for pno, page in enumerate(doc, 1):
    segs = []
    for d in page.get_drawings():
        for it in d["items"]:
            if it[0] == "l" and abs(it[1].y-it[2].y) < .8 and abs(it[2].x-it[1].x) > 3:
                segs.append((min(it[1].x,it[2].x), max(it[1].x,it[2].x), (it[1].y+it[2].y)/2))
            elif it[0] == "re" and it[1].height < 1.6 and it[1].width > 3:
                segs.append((it[1].x0, it[1].x1, (it[1].y0+it[1].y1)/2))
    words = page.get_text("words")
    for sx0, sx1, sy in segs:
        for kind, lo, hi in (("strike", .35, .75), ("under", .80, 1.15)):
            cov = [w for w in words if w[2] > sx0+1 and w[0] < sx1-1 and lo <= (sy-w[1])/max(w[3]-w[1],1) <= hi]
            if not cov: continue
            wx0 = min(w[0] for w in cov); wx1 = max(w[2] for w in cov)
            if sx0 < wx0 - 4 or sx1 > wx1 + 4: continue   # border / rule, not a text mark
            cov.sort(key=lambda w: w[0])
            res.append({"page": pno, "kind": kind, "y": round(cov[0][1],1), "text": " ".join(w[4] for w in cov)})
res.sort(key=lambda o:(o["page"], o["y"]))
# merge consecutive same-line marks
merged=[]
for o in res:
    if merged and merged[-1]["page"]==o["page"] and merged[-1]["kind"]==o["kind"] and abs(merged[-1]["y"]-o["y"])<1 and o["text"] not in merged[-1]["text"]:
        merged[-1]["text"] += " " + o["text"]
    elif not (merged and merged[-1]["page"]==o["page"] and abs(merged[-1]["y"]-o["y"])<1 and o["text"]==merged[-1]["text"]):
        merged.append(o)
json.dump(merged, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for o in merged: print(o["page"], o["kind"][0], o["text"][:110])
