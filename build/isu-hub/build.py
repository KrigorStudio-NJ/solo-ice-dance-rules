#!/usr/bin/env python3
"""ISU Solo Ice Dance hub (/solo-ice-dance-rules) -> dist/hub.html (its one Code Block).

Source: source-live-2026-12-14.html — the hub's Code Block exactly as published on 14 Dec 2026
(taken from the live page, MD5 8703f9aed592bb9b186076efd75e5c1e). The hub was edited by hand before, so this build
starts from that snapshot and applies only the changes below; everything else stays byte for byte.

Change (audit v5, owner rule "all our links lead to the primary source", 14 Dec 2026):
  each chapter card that names its pages ("· pp. 3–5", "p. 24") gets a second link, next to the card, that opens
  the ISU PDF at the first page of that chapter (#page=N). The card itself still opens our page.
  Page numbers printed in both PDFs equal the PDF page index (checked with PyMuPDF on 14 Dec 2026), and every
  chapter's first page was checked against the PDF text: Levels v5.0 — 12 cards, Requirements v4.1 — 7 cards.
Usage: python3 build/isu-hub/build.py
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source-live-2026-12-14.html")
OUT = os.path.join(HERE, "dist")

s = open(SRC, encoding="utf-8").read()
PDF = {
    "req": re.search(r'href="([^"]+Requirements-for-2026-27-International-Solo-Ice-Dance-V4-1[^"]+\.pdf)"', s).group(1),
    "lev": re.search(r'href="([^"]+International-Solo-Ice-Dance-Levels-Version-5[^"]+\.pdf)"', s).group(1),
}
# pages of the General Rules and Requirements v4.1; every other chapter card is Technical Rules and Level Requirements v5.0
REQ = {"competition-requirements", "novice-requirements", "junior-requirements", "senior-requirements",
       "goe-program-components", "deductions-symbols", "pattern-dance-diagrams"}
DOC = {"req": "ISU General Rules and Requirements v4.1", "lev": "ISU Technical Rules and Level Requirements v5.0"}

CSS = ("<style>.ks-rules-hub .ks-rules-card--pdf{position:relative}"
       ".ks-rules-hub .ks-rules-card--pdf>a:first-child{padding-bottom:46px}"
       ".ks-rules-hub .ks-rules-card a.ks-card-pdf{position:absolute;left:18px;bottom:10px;display:inline-block;height:auto;padding:6px 0;"
       "border:0;border-radius:0;background:none;font-size:13px;font-weight:600;color:var(--ks-rules-link);text-decoration:underline;text-underline-offset:2px}"
       ".ks-rules-hub .ks-rules-card a.ks-card-pdf:hover{background:none;border:0;color:var(--ks-rules-navy)}</style>")

n = {"req": 0, "lev": 0}


def card(m):
    href, inner = m.group(1), m.group(2)
    facts = re.search(r'class="ks-rules-card-facts">([^<]*)</span>', inner)
    pg = re.search(r'\bpp?\. (\d+)(?:–(\d+))?\s*$', facts.group(1)) if facts else None
    if not pg:
        return m.group(0)
    doc = "req" if href.rsplit("/", 1)[-1] in REQ else "lev"
    first = int(pg.group(1))
    title = html.unescape(re.search(r'card-title">([^<]*)<', inner).group(1))
    n[doc] += 1
    link = ('<a class="ks-card-pdf" href="%s#page=%d" target="_blank" rel="noopener" aria-label="%s — %s, PDF page %d">ISU PDF, p. %d ↗︎</a>'
            % (PDF[doc], first, html.escape(title), DOC[doc], first, first))
    return '<li class="ks-rules-card ks-rules-card--pdf"><a href="%s">%s</a>%s</li>' % (href, inner, link)


out = re.sub(r'<li class="ks-rules-card"><a href="([^"]+)">(.*?)</a></li>', card, s, flags=re.S)
assert n == {"req": 7, "lev": 12}, n
out = out.replace('<div class="ks-rules-hub ks-rules-hub--home"', CSS + '<div class="ks-rules-hub ks-rules-hub--home"', 1)

# Change 2 (audit v5 item 3, 17 Dec 2026): file size on every link that opens a whole ISU PDF, and the SOV date as printed.
# Sizes come from data/library.json (read from the files on 16 Dec 2026, re-checked 17 Dec: same sha256), the same data
# as /official-documents. Decimal units, as on our other pages (1 MB = 1,000,000 bytes).
import json
LIB = json.load(open(os.path.join(HERE, "..", "..", "data", "library.json"), encoding="utf-8"))
BYTES = {d["pdf"]: d["bytes"] for g in LIB["groups"] for d in g["docs"]}


def size(b):
    return "%.1f MB" % (b / 1_000_000) if b >= 1_000_000 else "%d KB" % round(b / 1000)


SOV = re.search(r'href="([^"]+International-Solo-Dance-SOV-Final[^"]+\.pdf)"', out).group(1)
SZ = {k: size(BYTES[u]) for k, u in (("lev", PDF["lev"]), ("req", PDF["req"]), ("sov", SOV))}


def rep(old, new, count=1):
    global out
    assert out.count(old) == count, (old, out.count(old))
    out = out.replace(old, new)


A = ' target="_blank" rel="noopener">'
rep('href="%s"%sLevels PDF (v5.0)</a>' % (PDF["lev"], A), 'href="%s"%sLevels PDF (v5.0) · %s</a>' % (PDF["lev"], A, SZ["lev"]))
rep('href="%s"%sRequirements PDF (v4.1)</a>' % (PDF["req"], A), 'href="%s"%sRequirements PDF (v4.1) · %s</a>' % (PDF["req"], A, SZ["req"]))
rep('href="%s"%sView Official PDF</a>' % (PDF["lev"], A), 'href="%s"%sView Levels PDF · %s</a>' % (PDF["lev"], A, SZ["lev"]))
rep('href="%s"%sView Requirements PDF</a>' % (PDF["req"], A), 'href="%s"%sView Requirements PDF · %s</a>' % (PDF["req"], A, SZ["req"]))
rep('href="%s"%sView SOV PDF</a>' % (SOV, A), 'href="%s"%sView SOV PDF · %s</a>' % (SOV, A, SZ["sov"]))
rep('href="%s"%sPDF</a></td>' % (SOV, A), 'href="%s"%sPDF, %s</a></td>' % (SOV, A, SZ["sov"]))
# the SOV says "version as of: June 7, 2026"; the ISU file is dated July 10, 2026; "July 7" matched neither
rep('Base values of all elements · published by the ISU on July 7, 2026',
    'Base values of all elements · Season 2026/27 · version as of June 7, 2026 · 4 pages · published by the ISU')
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "hub.html"), "w", encoding="utf-8").write(out)
print("hub.html", len(out), "pdf links", n)
