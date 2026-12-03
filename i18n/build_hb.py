"""Build data/i18n/hb-<page>.ru.json for the ISU Ice Dance Handbooks pages from tr/_hb_ru.py (one shared string table)."""
import json, re, os, sys, glob
from bs4 import BeautifulSoup
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "tr")); sys.path.insert(0, os.path.join(HERE, "..", "build", "handbooks-2026-27"))
from _hb_ru import RU, PLAIN_SECTIONS
import build as B   # inline() / rich() of the page builder: identical markup
EN = json.load(open(os.path.join(HERE, "src", "hb-strings.json"), encoding="utf-8"))
IDX = {s: i for i, s in enumerate(EN)}
assert set(RU) == set(range(len(EN))), sorted(set(range(len(EN))) - set(RU))
def key(h): return re.sub(r"\s+", " ", BeautifulSoup(h, "html.parser").get_text()).strip()
def ru_html(en):
    r = RU[IDX[en]]
    if r is None: return None
    if en.startswith("<p>") or en.startswith("<ul") or "\n" in r: return B.rich(r)
    return B.inline(r)
def ru_text(en):
    r = RU[IDX[en]]
    return None if r is None else B.inline(r)
OUT = os.path.join(HERE, "..", "data", "i18n"); os.makedirs(OUT, exist_ok=True)
pages = []
for f in sorted(glob.glob(os.path.join(HERE, "src", "hb-*.json"))):
    if f.endswith("hb-strings.json"): continue
    s = json.load(open(f, encoding="utf-8")); slug = s["slug"]
    items = {x["id"]: ru_html(x["en"]) for x in s["items"]}; items = {k: v for k, v in items.items() if v}
    cells = {}
    for c in s["cells"]:
        v = ru_html(c)
        if v: cells[key(c)] = v
    heads = {k: ru_text(v) or v for k, v in s["headings"].items()}
    ps = PLAIN_SECTIONS.get(slug, {})
    for k in ps: assert k in s["headings"], (slug, k)
    d = {"v": 1, "page": slug, "source": "Krigor Studio unofficial translation", "h1": ru_text(s["h1"]), "lead": ru_text(s["lead"]) if s.get("lead") else None,
         "headings": heads, "items": items, "cells": cells, "plain": {}, "plainSections": {k: B.inline(v) for k, v in ps.items()}}
    json.dump(d, open(os.path.join(OUT, slug + ".ru.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    pages.append(slug); print(slug, "items", len(items), "/", len(s["items"]), "cells", len(cells), "/", len(s["cells"]), "plain sections", len(ps))
print(json.dumps(pages))
