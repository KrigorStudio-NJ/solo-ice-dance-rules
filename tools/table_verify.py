#!/usr/bin/env python3
"""Every table on the published pages vs the official PDFs of its own discipline — cell by cell.

Usage (on the VPS):
  PYTHONPATH=/opt/rulebook-monitor/lib AUDIT_OCR=1 python3 tools/table_verify.py <html dir> [--only usfs|isu-solo|isu-ice]
<html dir> holds the pages as served by krigorstudio.com (file names: the URL path with "/" -> "_", e.g.
usfs_solo_dance_senior.html). For every <table> in the page's own content each cell is read on its own, and every
number in it (12, 0.5, 3:30, 90%, :28.8, −1.0) must occur in the PDF text — first on the pages the table cites
(p. N / pp. N–M next to it: OK), else anywhere in the document set (ELSEWHERE: reviewed by hand), else MISSING.
Cells with no number (names, wording) are listed only with --words, where their words must occur in the PDFs.
Independent of our build data: it reads the live HTML. Output: one line per table + every cell that is not OK.
"""
import argparse, html, os, re, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_site_vs_pdf import N, NUM, WORD, pdf_text  # noqa: E402  (same normalisation and OCR cache as the page audit)

DOCS = {
    "usfs": {"prefix": "usfs_solo_dance", "pdf": ["/opt/rulebook-monitor/cache/usfs-solo/hb_2026-12-14.pdf"], "paged": True},
    "isu-solo": {"prefix": "solo_ice_dance_rules", "paged": False, "pdf": [
        "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Fansite/Figure-Skating/2026-2027/Events/Solo-Ice-Dance/Documents/Final-PDF-of-Requirements-for-2026-27-International-Solo-Ice-Dance-V4-1-1787309712-9296.pdf",
        "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Fansite/Figure-Skating/2026-2027/Events/Solo-Ice-Dance/Documents/Final-PDF-of-2026-2027-International-Solo-Ice-Dance-Levels-Version-5-1787309713-4613.pdf"]},
    "isu-ice": {"prefix": "ice_dance_handbooks", "paged": False, "pdf": [
        "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Corporate-Site/Sports-Rules/Figure-Skating-Rules/Handbooks-Ice-Dance/Handbook-for-Judges-and-Referees---2026-27-1785741165-3802.pdf",
        "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Corporate-Site/Sports-Rules/Figure-Skating-Rules/Handbooks-Ice-Dance/Handbook-Ice-Dance-Technical-Panel-2026-27-update-10-8-26-1786538287-0359.pdf"]},
}


def pdf_pages(src):
    """pdf_text joins pages with \\n; re-read per page so cited pages can be checked (OCR text included)."""
    import pymupdf
    path = src
    if src.startswith("http"):
        import hashlib
        path = os.path.join(os.environ.get("AUDIT_CACHE", "/opt/rulebook-monitor/cache/audit"), hashlib.sha1(src.encode()).hexdigest()[:12] + ".pdf")
        if not os.path.exists(path):
            pdf_text(src)
    out = []
    for i, pg in enumerate(pymupdf.open(path)):
        t = pg.get_text()
        cf = path + ".ocr%d.txt" % (i + 1)
        if os.path.exists(cf):
            t += "\n" + open(cf).read()
        out.append(N(t))
    return out


def nums(text):
    s = set()
    for x in NUM.findall(text):
        s.add(x); s.add(x.rstrip("%").lstrip("0") or "0")
    return s


def cell_text(c):
    c = re.sub(r"(?s)<(script|style)\b.*?</\1>", " ", c)
    c = re.sub(r'(?s)<a[^>]*class="[^"]*ks-rules-page[^"]*"[^>]*>.*?</a>', " ", c)  # our page chips "p. 21"
    return N(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c)))).strip()


PAGE_REF = re.compile(r"\b(?:p|pp)\.\s*(\d+)(?:\s*[–-]\s*(\d+))?")


def cited(block_html):
    pages = set()
    for a, b in PAGE_REF.findall(N(html.unescape(re.sub(r"<[^>]+>", " ", block_html)))):
        a = int(a); b = int(b) if b else a
        if 0 < b - a < 15: pages.update(range(a, b + 1))
        else: pages.add(a)
    return pages


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("dir"); ap.add_argument("--only"); ap.add_argument("--words", action="store_true")
    a = ap.parse_args()
    grand = Counter()
    for key, doc in DOCS.items():
        if a.only and a.only != key: continue
        pages = [p for src in doc["pdf"] for p in pdf_pages(src)]
        allnums = set().union(*(nums(p) for p in pages))
        allwords = set(WORD.findall(" ".join(pages).lower()))
        files = sorted(f for f in os.listdir(a.dir) if f.startswith(doc["prefix"]) and f.endswith(".html"))
        print("\n==== %s: %d PDF pages, %d site pages" % (key, len(pages), len(files)))
        tot = Counter()
        for f in files:
            h = open(os.path.join(a.dir, f), encoding="utf-8").read()
            i = h.find('class="Main-content'); j = h.find("<footer", i)
            h = h[i:j] if i >= 0 and j > i else h
            for bm in re.finditer(r'(?s)<table\b[^>]*>.*?</table>', h):
                tbl = bm.group(0)
                # the table's own block: caption, page chips right after it
                after = h[bm.end():bm.end() + 600]
                ref = cited(re.search(r"(?s)<caption>.*?</caption>", tbl).group(0) if "<caption>" in tbl else "") | cited(after.split("<table")[0].split('class="ks-rules-section')[0])
                cells = re.findall(r"(?s)<t([hd])\b[^>]*>(.*?)</t\1>", tbl)
                stat = Counter(); issues = []
                for kind, c in cells:
                    t = cell_text(c)
                    if not t: continue
                    stat["cells"] += 1
                    for n in NUM.findall(t):
                        stat["nums"] += 1
                        base = n.rstrip("%").lstrip("0") or "0"
                        if doc["paged"] and ref:
                            on = any(n in nums(pages[p - 1]) or base in nums(pages[p - 1]) for p in ref if 0 < p <= len(pages))
                        else:
                            on = n in allnums or base in allnums
                        if on: stat["ok"] += 1; continue
                        if n in allnums or base in allnums:
                            where = [str(k + 1) for k, pg in enumerate(pages) if n in nums(pg) or base in nums(pg)] if doc["paged"] else []
                            stat["elsewhere"] += 1
                            issues.append(("ELSEWHERE", n + (" @p" + ",".join(where[:6]) + ("…" if len(where) > 6 else "") if where else ""), t))
                        else:
                            stat["missing"] += 1; issues.append(("MISSING", n, t))
                    if a.words:
                        extra = [w for w in WORD.findall(t.lower()) if w not in allwords]
                        if extra: issues.append(("WORDS", ",".join(extra), t))
                cap = re.search(r"(?s)<caption>(.*?)</caption>", tbl)
                capt = cell_text(cap.group(1))[:50] if cap else ""
                tot.update(stat); tot["tables"] += 1
                flag = "OK " if not any(x[0] == "MISSING" for x in issues) else "!! "
                print("%s%s | %-50s | cells %d nums %d ok %d elsewhere %d missing %d | cited %s" % (
                    flag, f.replace(".html", ""), capt, stat["cells"], stat["nums"], stat["ok"], stat["elsewhere"], stat["missing"],
                    ",".join(map(str, sorted(ref))) or "-"))
                seen = set()
                for st, n, t in issues:
                    if (st, n, t[:40]) in seen: continue
                    seen.add((st, n, t[:40]))
                    print("     %-9s %-16s %s" % (st, n, t[:150]))
        print("TOTAL %s %s" % (key, dict(tot)))
        grand.update({key + ":" + k: v for k, v in tot.items()})


if __name__ == "__main__":
    main()
