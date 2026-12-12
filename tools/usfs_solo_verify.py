#!/usr/bin/env python3
"""Audit the USFS Solo Dance section (/usfs-solo-dance) against a Handbook PDF text.

Usage: python3 tools/usfs_solo_verify.py <handbook.txt (pages split by \\f)> [--v1map]
The section is a structured reference (owner decision 2026-12-06), not a verbatim copy, so the check is by facts:
every number-like fact in a block — times, tempos, step ranges, Key Point step refs, seconds, percentages,
table cells — must occur on the Handbook page the block cites "(p. N)" / page=N.
Output: page map V1→V2 (from data/handbook-v1-marks.json), then per block: OK, MOVED (fact found on another page),
MISSING (fact found nowhere in the handbook). Studio notes (our own words) are skipped.
"""
import json, os, re, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build", "usfs-solo-2027"))
import content as C  # noqa

TXT = open(sys.argv[1], encoding="utf-8").read().split("\f")


def N(s):
    s = s.replace(" ", " ").replace("’", "'").replace("“", '"').replace("”", '"').replace("–", "-").replace("—", "-").replace("−", "-")
    return re.sub(r"\s+", " ", s)


PAGES = [N(t) for t in TXT]                      # PAGES[i] = page i+1
PAGES_NS = [re.sub(r"\s+", "", p) for p in PAGES]

# ---- 1. V1 → V2 page map from the V1 underline marks
marks = json.load(open(os.path.join(ROOT, "build", "usfs-solo-2027", "data", "handbook-v1-marks.json")))
votes = defaultdict(Counter)
for m in marks:
    t = re.sub(r"\s+", "", N(m["text"]))
    if len(t) < 25: continue
    hits = [i + 1 for i, p in enumerate(PAGES_NS) if t in p]
    if len(hits) == 1: votes[m["page"]][hits[0]] += 1
pmap = {v1: c.most_common(1)[0][0] for v1, c in votes.items()}
print("V1→V2 page map (from %d marked lines):" % sum(sum(c.values()) for c in votes.values()))
print("  " + ", ".join("%d→%d" % (k, pmap[k]) for k in sorted(pmap) if k != pmap[k]) or "  (no shifts)")
shifts = sorted({pmap[k] - k for k in pmap})
print("  shifts seen:", shifts)

# ---- 2. facts per block
FACT = re.compile(r"\d+:\d\d(?:\.\d+)?|\b\d+\s*(?:BPM|bpm|beats per minute)|\bSteps?\s+\d+[a-z]?(?:\s*(?:-|to|through)\s*\d+[a-z]?)?|\b\d+(?:\s*-\s*\d+)?\s*seconds|\b\d+(?:\.\d+)?%|\b\d+\s+of\s+\d+\s+beats")


def texts(b):
    k = b["k"]
    if k == "p": return [b["text"]]
    if k == "bullets": return list(b["rows"])
    if k == "kv": return [str(x) for r in b["rows"] for x in r]
    if k == "table":
        out = []
        for r in b["rows"]:
            for c in r: out.append(c["t"] if isinstance(c, dict) else str(c))
        return out
    return []


def cited_pages(txt, default):
    ps = [int(x) for x in re.findall(r"\(p\. (\d+)\)", txt)]
    for a, b in re.findall(r"\(pp\. (\d+)[-–](\d+)\)", txt): ps += list(range(int(a), int(b) + 1))
    for a in re.findall(r"\(pp\. ([\d, ]+)\)", txt): ps += [int(x) for x in re.findall(r"\d+", a)]
    return ps or ([default] if default else [])


def where(fact):
    f = re.sub(r"\s+", "", N(fact))
    return [i + 1 for i, p in enumerate(PAGES_NS) if f in p]


res = Counter(); rows = []
for pg in C.ALL_PAGES:
    for s in pg["sections"]:
        for b in s["blocks"]:
            if b["k"] == "note" and b.get("kind", "studio") == "studio": continue
            for t in texts(b):
                t = re.sub(r"\*\*|\[new\] |\[link:[^|]*\|([^\]]*)\]", r"\1", t)
                facts = FACT.findall(N(t))
                if b["k"] == "table":   # bare numeric cells count as facts too
                    if re.fullmatch(r"\s*\d+(?:\.\d+)?\s*", t): facts.append(t.strip())
                if not facts: continue
                cps = cited_pages(t, b.get("page") or s.get("page"))
                for f in facts:
                    ws = where(f)
                    if not ws: st = "MISSING"
                    elif any(c in ws for c in cps): st = "OK"
                    else: st = "MOVED"
                    res[st] += 1
                    if st != "OK": rows.append((st, pg.get("slug", "?"), s["id"], cps, f, ws[:6], N(t)[:110]))
print("\nfacts checked:", sum(res.values()), dict(res))
for r in rows: print("%-7s %-18s %-26s cites p%s | %r found on %s | %s" % r)
