"""Word-level QA: content.py vs the official PDF text (pages 3-33)."""
import re, sys, collections, pdfplumber
sys.path.insert(0, "/home/claude/req")
from content import PAGES

def strip(s): return re.sub(r"\{\+|\+\}|\*\*", "", s).replace("{AST2}", "**")
def words(s):
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-").replace("●", " ").replace("•", " ")
    return [w for w in re.findall(r"[A-Za-z0-9#%½¾/+<>*.'-]+", s.lower()) if re.search(r"[a-z0-9½¾<>*]", w)]

def cell_text(x): return x["t"] if isinstance(x, dict) else x
def block_text(b):
    k = b["k"]
    if k == "p": return [b["text"]]
    if k in ("items",): return [l + " " + t for l, t in b["rows"]]
    if k == "bullets": return b["rows"]
    if k == "kv": return [a + "\n" + t for a, t in b["rows"]]
    if k == "table":
        out = [h for h in (b["head"] or []) if h]
        for r in b["rows"]: out += [cell_text(x) for x in r]
        return out
    return []

mine = []
for pg in PAGES:
    for s in pg["sections"]:
        if s["id"] == "req-pc-err":  # our note paragraph is editorial
            pass
        mine.append(s["title"])
        for b in s["blocks"]:
            for t in block_text(b): mine.append(t)
mw = collections.Counter(words(strip("\n".join(mine))))
pdf = pdfplumber.open("/home/claude/req/src/req-v4.1.pdf")
src = "\n".join((pdf.pages[i].extract_text() or "") for i in range(2, 33))
src = re.sub(r"(?m)^\d{1,2}\s*$", "", src)
sw = collections.Counter(words(src))
missing = sw - mw; extra = mw - sw
print("pdf words", sum(sw.values()), "mine", sum(mw.values()))
print("MISSING from site (in PDF):", sum(missing.values())); print(sorted(missing.items(), key=lambda x: -x[1])[:120])
print("EXTRA on site (not in PDF):", sum(extra.values())); print(sorted(extra.items(), key=lambda x: -x[1])[:120])
