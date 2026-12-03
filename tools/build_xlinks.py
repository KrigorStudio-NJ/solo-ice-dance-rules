#!/usr/bin/env python3
"""Cross-links between the two ISU documents, generated from data/search-index.json.

Requirements v4.1 element rows (e.g. #req-jr-fd-spin)  ->  Levels v5.0 chapter (dance-spins)
Levels chapter  ->  every category / segment row that requires that element.
Output: data/xlinks.json (loaded by rules-hub.js from the same commit).
Re-run after rebuilding the search index; it fails loudly if a chapter gets no rows.
"""
import json, re, sys
from collections import OrderedDict

ELEMENTS = [  # (row-id suffix regex, Levels chapter slug) — first match wins, so specific names go first
    (r"choreographic-(character-step-sequence|elements?)$", "choreographic-elements"),
    (r"edge-elements?$", "dance-edge-elements"),
    (r"(dance-)?spin$", "dance-spins"),
    (r"step-sequence$", "step-sequences"),
    (r"one-foot-turn-sequence$", "one-foot-turns"),
    (r"twizzle-series$", "twizzles"),
    (r"creative-dance-element$", "creative-dance-element"),
    (r"pattern-dance-element$", "pattern-dance-elements"),
]
CATS = OrderedDict([("bn", "Basic Novice"), ("in", "Intermediate Novice"), ("an", "Advanced Novice"), ("jr", "Junior"), ("sr", "Senior")])
SEGS = {"rd": "RD", "fd": "FD"}
ROW = re.compile(r"^req-(bn|in|an|jr|sr)-(rd|fd)-(.+)$")


def main(index="data/search-index.json", out="data/xlinks.json"):
    recs = json.load(open(index, encoding="utf-8"))
    chapters = {}
    for r in recs:
        slug = r["url"].split("/")[2].split("#")[0]
        if r.get("type") == "section" and r.get("chapter") and slug not in chapters and not slug.endswith("requirements"):
            chapters[slug] = r["chapter"]
    req, back = {}, OrderedDict()
    for r in recs:
        page, _, rid = r["url"].split("/")[2].partition("#")
        m = ROW.match(rid)
        if not m:
            continue
        cat, seg, el = m.groups()
        for rx, ch in ELEMENTS:
            if re.search(rx, el):
                req[rid] = ch
                label = r["title"].split(" — ", 1)[-1]
                back.setdefault(ch, []).append({"url": r["url"], "cat": CATS[cat], "seg": SEGS[seg], "label": label})
                break
    order = list(CATS.values())
    for ch in back:
        back[ch].sort(key=lambda x: (order.index(x["cat"]), x["seg"] != "RD"))
    missing = [ch for _, ch in ELEMENTS if ch not in back]
    if missing:
        sys.exit("no Requirements rows for: %s" % ", ".join(missing))
    data = {"chapters": {ch: chapters.get(ch, ch) for _, ch in ELEMENTS}, "req": req, "back": back}
    json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("rows %d, chapters %d -> %s" % (len(req), len(back), out))
    for ch, rows in back.items():
        print("  %-24s %s" % (ch, ", ".join("%s %s" % (x["cat"], x["seg"]) for x in rows)))


if __name__ == "__main__":
    main(*sys.argv[1:])
