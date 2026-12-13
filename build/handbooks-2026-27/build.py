"""Build the ISU Ice Dance Handbooks 2026/27 section (same markup, CSS and JS as the Solo Ice Dance Rules Hub).
Output: dist/body/<slug>.html (one Squarespace Code Block each), dist/hub.html, data/handbooks-index.json.
Usage: KS_COMMIT=<commit with assets/handbooks> python3 build.py"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from content import PAGES, DOCS, CORR, ISU_PAGE

COMMIT = os.environ.get("KS_COMMIT", "main")
CDN = "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@%s/" % COMMIT
SIZES = json.load(open(os.path.join(REPO, "assets", "handbooks", "sizes.json")))
OUT = os.path.join(HERE, "dist"); os.makedirs(os.path.join(OUT, "body"), exist_ok=True)
BASE = "/ice-dance-handbooks"
SITE = "https://krigorstudio.com"
SEASON = "Season 2026/27"

EXTRA_CSS = (
  ".ks-rules-hub .ks-rules-kv th[scope=\"row\"]{width:30%;min-width:150px;background:var(--ks-rules-ice-2);color:var(--ks-rules-navy);font-weight:700;}"
  ".ks-rules-hub .ks-rules-table tr:target>*{background:var(--ks-rules-ice);}"
  ".ks-rules-hub .ks-rules-table th[scope=\"row\"].ks-rules-rowhead{background:var(--ks-rules-ice-2);color:var(--ks-rules-navy);}"
  ".ks-rules-hub .ks-rules-table caption{caption-side:top;text-align:left;font-weight:700;color:var(--ks-rules-navy);padding:8px 12px;font-size:14px;}"
  ".ks-rules-hub .ks-rules-table td .ks-rules-list .ks-rules-li{padding:1px 0;}"
  ".ks-rules-hub .ks-rules-note{font-size:14px;color:var(--ks-rules-muted);}"
  ".ks-rules-hub .ks-rules-figure img{background:#fff;display:block;margin:0 auto;width:auto;max-width:100%;height:auto;max-height:760px;}"
  ".ks-rules-hub .ks-hb-wide{min-width:820px;}"
  ".ks-rules-hub .ks-hb-docs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:0 0 8px;padding:0;list-style:none;}"
  ".ks-rules-hub .ks-hb-doc{padding:18px 20px;border:1px solid var(--ks-rules-border);border-left:4px solid var(--ks-rules-gold);border-radius:10px;background:var(--ks-rules-ice-2);}"
  ".ks-rules-hub .ks-hb-doc h3{margin:0 0 6px;font-size:19px;color:var(--ks-rules-navy);}"
  ".ks-rules-hub .ks-hb-doc p{margin:0 0 10px;font-size:15px;}"
  "@media (max-width:767px){.ks-rules-hub .ks-hb-docs{grid-template-columns:minmax(0,1fr);}"
  ".ks-rules-hub .ks-rules-kv,.ks-rules-hub .ks-rules-kv tbody,.ks-rules-hub .ks-rules-kv tr,.ks-rules-hub .ks-rules-kv th,.ks-rules-hub .ks-rules-kv td{display:block;width:100%;}"
  ".ks-rules-hub .ks-rules-kv th[scope=\"row\"]{width:100%;min-width:0;border:0;border-bottom:1px solid var(--ks-rules-border);}.ks-rules-hub .ks-rules-kv td{border:0;border-bottom:2px solid var(--ks-rules-border);}}"
)

esc = lambda s: html.escape(s, quote=True)
def slugify(s): return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")[:48]
def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s
def plain(s): return re.sub(r"\*\*", "", s)

def rich(text):
    out, bl = [], []
    def flush():
        if bl:
            out.append('<ul class="ks-rules-list">' + "".join(
                '<li class="ks-rules-li ks-rules-bullet" data-level="0"><span class="ks-rules-label" aria-hidden="true">•</span><div class="ks-rules-body">%s</div></li>' % inline(b) for b in bl) + "</ul>")
            bl.clear()
    for line in text.split("\n"):
        if line.startswith("• ") or line.startswith("– "): bl.append(line[2:]); continue
        flush()
        if line.strip(): out.append("<p>%s</p>" % inline(line))
    flush()
    return "".join(out)

CUR = {}
def pdf_link(page):
    d = DOCS[CUR["doc"]]
    return '<a class="ks-rules-page" href="%s#page=%d" target="_blank" rel="noopener" aria-label="Official PDF, page %d">p.&nbsp;%d</a>' % (d["url"], page, page, page)
def meta(page, bid):
    return '<span class="ks-rules-meta">%s<button type="button" class="ks-rules-copy" data-ks-copy="%s" hidden aria-label="Copy link to this item">Copy link</button></span>' % (pdf_link(page), bid)

RECORDS = []
CODE_RE = re.compile(r"\b(ExEl|GOE|PDE|OFT|CDE|CuLi|IJM|PEM|RTD|DRO|VRO|TPA|TC|TS1|TS2|1WW|2WW|1GW|WW1Sq1|WW1Sq2|FO1Sq|FO2Sq|FO3Sq|FO4Sq|FT1Sq|FT2Sq|AW1Sq|AW2Sq|PD1Sq|PD2Sq|BL1Sq|BL2Sq)\b")
def codes_in(s): return sorted(set(CODE_RE.findall(s)))
def rec(pg, id, type, title, text, page, codes=()):
    t = re.sub(r"\s+", " ", plain(text)).strip()
    RECORDS.append({"id": id, "type": type, "title": plain(title), "chapter": "%s · %s" % (DOCS[pg["doc"]]["short"], pg["short"]),
        "chapterNumber": 200 + PAGES.index(pg), "sourcePages": [page], "new": False,
        "url": "%s/%s#%s" % (BASE, pg["slug"], id), "text": t[:480], "codes": list(codes)})

def cell(x): return x if isinstance(x, dict) else {"t": x, "colspan": 1, "rowspan": 1, "th": False}

def render_table(b, bid, pg, sec_title):
    head = b["head"]
    spans = any(cell(x)["colspan"] > 1 or cell(x)["rowspan"] > 1 for r in b["rows"] for x in r)
    cards = b["cards"] and head and not spans
    cls = "ks-rules-table" + (" ks-rules-table--cards" if cards else "") + (" ks-hb-wide" if head and len(head) >= 6 else "")
    h = ['<table class="%s">' % cls]
    if b.get("caption"): h.append("<caption>%s</caption>" % esc(b["caption"]))
    if head: h.append('<tr class="ks-rules-thead-row">' + "".join('<th scope="col">%s</th>' % inline(x) for x in head) + "</tr>")
    txt = []
    for n, r in enumerate(b["rows"]):
        tds = []
        for i, x in enumerate(r):
            x = cell(x); txt.append(x["t"])
            span = (' colspan="%d"' % x["colspan"] if x["colspan"] > 1 else "") + (' rowspan="%d"' % x["rowspan"] if x["rowspan"] > 1 else "")
            if x["th"] or (b.get("labels") == "rowhead" and i == 0 and len(r) > 1):
                tds.append('<th scope="row" class="ks-rules-rowhead"%s>%s</th>' % (span, rich(x["t"])))
            else:
                lab = ' data-label="%s"' % esc(plain(head[i])) if cards and head and i < len(head) and head[i] else ""
                tds.append("<td%s%s>%s</td>" % (span, lab, rich(x["t"]) if x["t"] else ""))
        rid = "%s-r%d" % (bid, n + 1)
        rowtxt = " · ".join(plain(cell(x)["t"]) for x in r if cell(x)["t"])
        if len(r) >= 2 and rowtxt:
            first = plain(cell(r[0])["t"]).split("\n")[0][:70] or "row %d" % (n + 1)
            rec(pg, rid, "rule", "%s — %s" % (sec_title, first), rowtxt, b["page"], codes_in(rowtxt))
        h.append('<tr id="%s">' % rid + "".join(tds) + "</tr>")
    h.append("</table>")
    out = '<div class="ks-rules-table-block" id="%s"><div class="ks-rules-table-wrap">%s</div><p class="ks-rules-scroll-hint" aria-hidden="true">Scroll →</p>%s</div>' % (bid, "".join(h), meta(b["page"], bid))
    rec(pg, bid, "table", sec_title + (" — " + b["caption"] if b.get("caption") else " — table"),
        " ".join(plain(x) for x in (head or []) if x) + " " + " ".join(plain(t) for t in txt), b["page"], codes_in(" ".join(txt)))
    return out

def render_kv(b, sid, pg, sec_title):
    rows = []
    for label, text in b["rows"]:
        rid = sid + "-" + slugify(label)[:30]
        rows.append('<tr id="%s"><th scope="row">%s</th><td>%s%s</td></tr>' % (rid, esc(label), rich(text), meta(b["page"], rid)))
        rec(pg, rid, "rule", "%s — %s" % (sec_title, label), text, b["page"], codes_in(text))
    return '<div class="ks-rules-table-block" id="%s-t"><div class="ks-rules-table-wrap"><table class="ks-rules-table ks-rules-kv">%s</table></div></div>' % (sid, "".join(rows))

def render_section(s, pg):
    sid = s["id"]; tag = "h%d" % s["level"]
    parts = ['<%s class="ks-rules-h">%s<a class="ks-rules-anchor" href="#%s" aria-label="Link to this section">#</a></%s>' % (tag, inline(s["title"]), sid, tag)]
    np = nl = nt = nn = 0; sec_text = []
    for b in s["blocks"]:
        k = b["k"]
        if k == "p":
            np += 1; bid = "%s-p%d" % (sid, np)
            parts.append('<div class="ks-rules-p" id="%s">%s%s</div>' % (bid, rich(b["text"]), meta(b["page"], bid)))
            rec(pg, bid, "text", s["title"], b["text"], b["page"], codes_in(b["text"])); sec_text.append(b["text"])
        elif k in ("items", "bullets"):
            lis = []
            for row in b["rows"]:
                nl += 1; bid = "%s-i%d" % (sid, nl)
                label, text = (row if k == "items" else ("•", row))
                body = inline(text) if "\n" not in text else rich(text)
                bl = " ks-rules-bullet" if k == "bullets" else ""
                lis.append('<li class="ks-rules-li%s" data-level="0" id="%s"><span class="ks-rules-label" aria-hidden="%s">%s</span><div class="ks-rules-body">%s %s</div></li>' % (
                    bl, bid, "true" if k == "bullets" else "false", esc(label), body, meta(b["page"], bid)))
                rec(pg, bid, "rule", "%s — %s" % (plain(s["title"]), plain(text).split("\n")[0][:60]), text, b["page"], codes_in(text)); sec_text.append(text)
            parts.append('<ul class="ks-rules-list">%s</ul>' % "".join(lis))
        elif k == "table":
            nt += 1; parts.append(render_table(b, "%s-t%d" % (sid, nt), pg, plain(s["title"])))
        elif k == "kv":
            parts.append(render_kv(b, sid, pg, plain(s["title"])))
        elif k == "ednote":
            nn += 1; bid = "%s-n%d" % (sid, nn)
            parts.append('<div class="ks-rules-p ks-rules-ednote" id="%s" role="note">%s</div>' % (bid, rich(b["text"])))
        elif k == "fig":
            w, hgt = SIZES[b["img"]]; d = DOCS[pg["doc"]]; fid = sid + "-fig"
            parts.append('<figure class="ks-rules-figure" id="%s"><img src="%sassets/handbooks/%s.webp" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"><figcaption>%s. Diagram © ISU, reproduced from the official %s, page %d — <a href="%s#page=%d" target="_blank" rel="noopener">view in PDF</a>.</figcaption></figure>' % (
                fid, CDN, b["img"], w, hgt, esc(b["alt"]), esc(b["caption"]), esc(d["title"]), b["page"], d["url"], b["page"]))
            rec(pg, fid, "illustration", plain(s["title"]) + " — diagram", b["caption"] + " pattern diagram", b["page"])
    rec(pg, sid, "section", s["title"], " ".join(sec_text) or s["title"], s["page"], codes_in(s["title"]))
    return '<section class="ks-rules-section" id="%s">%s</section>' % (sid, "".join(parts))

def corrections_html(pg):
    rows = [c for c in CORR if c[0] == pg["slug"]]
    if not rows: return ""
    li = "".join("<li>p.&nbsp;%d: “%s” → “%s”</li>" % (c[1], esc(c[2]), esc(c[3])) for c in rows)
    return ('<details class="ks-rules-transcript" id="hb-corrections"><summary>Editorial corrections (%d)</summary>'
            '<p>Obvious typos in the official text are corrected on this page. The original wording is listed here so every change can be checked against the ISU PDF.</p><ul>%s</ul></details>') % (len(rows), li)

def ld_for(pg):
    d = DOCS[pg["doc"]]; url = "%s%s/%s" % (SITE, BASE, pg["slug"])
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "ISU Ice Dance Handbooks", "item": SITE + BASE},
            {"@type": "ListItem", "position": 3, "name": pg["title"], "item": url}]},
        {"@type": "TechArticle", "headline": pg["title"] + " — ISU Ice Dance 2026/27", "description": pg["lead"], "inLanguage": "en", "url": url,
         "isBasedOn": {"@type": "DigitalDocument", "name": d["title"], "url": d["url"], "datePublished": d["issued"],
                       "publisher": {"@type": "Organization", "name": "International Skating Union", "url": "https://www.isu.org/"}},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE + "/"},
         "about": ["Ice Dance", "ISU", "Figure skating judging", "Technical Panel", "Season 2026/27"]}]}

def build_page(pg):
    CUR["doc"] = pg["doc"]; d = DOCS[pg["doc"]]
    i = PAGES.index(pg); prev = PAGES[i - 1] if i else None; nxt = PAGES[i + 1] if i + 1 < len(PAGES) else None
    secs = "".join(render_section(s, pg) for s in pg["sections"])
    toc = "".join('<li class="ks-rules-toc-l%d"><a href="#%s">%s</a></li>' % (s["level"], s["id"], esc(plain(s["title"]))) for s in pg["sections"] if s["level"] <= 3)
    p0, p1 = pg["pages"]
    pager = '<nav class="ks-rules-pager" aria-label="Chapters">%s<a class="ks-rules-pn ks-rules-pn--all" href="%s">All Handbook chapters</a>%s</nav>' % (
        '<a class="ks-rules-pn ks-rules-pn--prev" href="%s/%s" rel="prev"><span>Previous</span>%s. %s</a>' % (BASE, prev["slug"], prev["num"], esc(prev["short"])) if prev else "<span></span>",
        BASE + "#ks-hb-chapters",
        '<a class="ks-rules-pn ks-rules-pn--next" href="%s/%s" rel="next"><span>Next</span>%s. %s</a>' % (BASE, nxt["slug"], nxt["num"], esc(nxt["short"])) if nxt else "<span></span>")
    return (
      '<style>%s</style>\n' % EXTRA_CSS +
      '<div class="ks-rules-hub" data-rules-hub data-ks-section="handbooks" data-ks-doc="%s" data-page="hb-%s">' % (pg["doc"], pg["slug"]) +
      '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/figure-skating">Resources</a></li><li><a href="%s">ISU Ice Dance Handbooks</a></li><li aria-current="page">%s</li></ol></nav>' % (BASE, esc(pg["short"])) +
      '<header class="ks-rules-head"><span class="ks-rules-season">%s · %s</span><h1>%s</h1><p class="ks-rules-lead">%s</p>' % (SEASON, esc(d["short"]), esc(pg["title"]), esc(pg["lead"])) +
      '<p class="ks-rules-head-meta">Official PDF: <a href="%s#page=%d" target="_blank" rel="noopener">%s</a> · %s, as of %s</p></header>' % (d["url"], p0, ("p. %d" % p0) if p0 == p1 else "pp. %d–%d" % (p0, p1), esc(d["title"]), d["asof"]) +
      '<div class="ks-rules-layout"><nav class="ks-rules-toc" aria-label="On this page"><button type="button" class="ks-rules-toc-toggle" aria-expanded="false" hidden>On this page</button><p class="ks-rules-toc-title">On this page</p><ol>%s</ol></nav>' % toc +
      '<article class="ks-rules-content">%s<p class="ks-rules-empty" hidden>No items match the current filter.</p></article></div>' % secs +
      '<footer class="ks-rules-foot"><p class="ks-rules-source">Source: ISU, <a href="%s" target="_blank" rel="noopener">%s</a> (as of %s), published on the <a href="%s" target="_blank" rel="noopener">ISU Handbooks Ice Dance page</a>. Text reproduced as published; obvious typos are corrected and listed under “Editorial corrections”. Diagrams © ISU. Krigor Studio is not affiliated with or endorsed by the ISU. Always check the latest ISU Communications and the Q&amp;A before a competition.</p>%s%s</footer></div>\n' % (d["url"], esc(d["title"]), d["asof"], ISU_PAGE, corrections_html(pg), pager) +
      '<script type="application/ld+json">%s</script>' % json.dumps(ld_for(pg), ensure_ascii=False))

def hub():
    cards = {}
    for pg in PAGES:
        p0, p1 = pg["pages"]
        cards.setdefault(pg["doc"], []).append('<li class="ks-rules-card"><a href="%s/%s"><span class="ks-rules-card-num">%s</span><span class="ks-rules-card-title">%s</span><span class="ks-rules-card-facts">%s · %s</span></a></li>' % (
            BASE, pg["slug"], pg["num"], esc(pg["title"]), esc(pg["lead"]), ("p. %d" % p0) if p0 == p1 else "pp. %d–%d" % (p0, p1)))
    docs = "".join('<li class="ks-hb-doc"><h3>%s</h3><p>%s · %s · %d pages · published by the ISU</p><p><a class="ks-rules-btn ks-rules-btn--ghost" href="%s" target="_blank" rel="noopener">View PDF on isu.org</a></p></li>' % (
        esc(d["title"]), SEASON, "as of " + d["asof"], d["pages"], d["url"]) for d in (DOCS["jr"], DOCS["tp"]))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Resources", "item": SITE + "/figure-skating"},
            {"@type": "ListItem", "position": 3, "name": "ISU Ice Dance Handbooks", "item": SITE + BASE}]},
        {"@type": "CollectionPage", "name": "ISU Ice Dance Handbooks 2026/27 — Judges, Referees and Technical Panel", "url": SITE + BASE, "inLanguage": "en",
         "description": "The ISU Ice Dance Handbook for Judges and Referees and the Handbook for the Ice Dance Technical Panel 2026/27 as searchable web pages, with links to every page of the official PDFs.",
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE + "/"},
         "hasPart": [{"@type": "TechArticle", "name": pg["title"], "url": "%s%s/%s" % (SITE, BASE, pg["slug"])} for pg in PAGES],
         "isBasedOn": [{"@type": "DigitalDocument", "name": d["title"], "url": d["url"], "datePublished": d["issued"]} for d in DOCS.values()]}]}
    return (
      '<style>%s</style>\n' % EXTRA_CSS +
      '<div class="ks-rules-hub" data-rules-hub data-ks-section="handbooks" data-ks-doc="both" data-page="hb-hub">' +
      '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/figure-skating">Resources</a></li><li aria-current="page">ISU Ice Dance Handbooks</li></ol></nav>' +
      '<header class="ks-rules-hero"><span class="ks-rules-season">%s · Ice Dance</span><h1>ISU Ice Dance Handbooks 2026/27</h1>' % SEASON +
      '<p class="ks-rules-lead">The two official ISU handbooks for Ice Dance officials — for Judges and Referees, and for the Technical Panel — as readable, searchable pages for skaters, coaches and officials. Every rule links to its page in the ISU PDF.</p></header>' +
      '<div class="ks-rules-search" role="search" data-ks-index="%sdata/handbooks-index.json"><label class="ks-rules-search-label" for="ks-rules-q">Search the handbooks</label>' % CDN +
      '<input id="ks-rules-q" type="search" autocomplete="off" spellcheck="false" placeholder="GOE, Key Point, review process, Paso Doble, Referee…" aria-controls="ks-rules-results" aria-describedby="ks-rules-status">' +
      '<p id="ks-rules-status" class="ks-rules-status" aria-live="polite"></p><ul id="ks-rules-results" class="ks-rules-results" role="listbox" aria-label="Search results"></ul></div>' +
      '<section class="ks-rules-block-sec" id="ks-hb-docs"><h2>Official documents</h2><ul class="ks-hb-docs">%s</ul>' % docs +
      '<p class="ks-rules-note">Both handbooks are published on the <a href="%s" target="_blank" rel="noopener">ISU Handbooks Ice Dance page</a>, together with the ISU Sports Rules and the 2026/27 Q&amp;A, which the ISU updates during the season.</p></section>' % ISU_PAGE +
      '<section class="ks-rules-block-sec" id="ks-hb-chapters"><h2>Handbook for Judges and Referees</h2><ol class="ks-rules-cards">%s</ol>' % "".join(cards["jr"]) +
      '<h2 id="ks-hb-tp" style="margin-top:32px">Handbook for the Technical Panel</h2><ol class="ks-rules-cards">%s</ol></section>' % "".join(cards["tp"]) +
      '<section class="ks-rules-block-sec" id="ks-hb-related"><h2>Related on Krigor Studio</h2><ul class="ks-rules-newlist">'
      '<li><a href="/solo-ice-dance-rules">Solo Ice Dance Rules 2026/27</a> — the ISU International Solo Ice Dance requirements and levels, by category</li>'
      '<li><a href="/pattern-dance-descriptions-charts">Pattern Dance Descriptions &amp; Charts</a> — studio material based on the U.S. Figure Skating Rulebook</li>'
      '<li><a href="/ice-dance-lessons">Ice Dance lessons in New Jersey</a></li></ul></section>' +
      '<footer class="ks-rules-foot"><p class="ks-rules-source">Sources: ISU, <a href="%s" target="_blank" rel="noopener">%s</a> (as of %s) and <a href="%s" target="_blank" rel="noopener">%s</a> (as of %s). Text reproduced as published; obvious typos are corrected and listed on each page. Diagrams © ISU. Krigor Studio is not affiliated with or endorsed by the ISU; the official ISU documents always prevail.</p></footer></div>\n' % (
          DOCS["jr"]["url"], esc(DOCS["jr"]["title"]), DOCS["jr"]["asof"], DOCS["tp"]["url"], esc(DOCS["tp"]["title"]), DOCS["tp"]["asof"]) +
      '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))

def main():
    RECORDS.clear(); info = []
    for pg in PAGES:
        body = build_page(pg)
        open(os.path.join(OUT, "body", pg["slug"] + ".html"), "w", encoding="utf-8").write(body)
        info.append((pg["slug"], len(body)))
    for pg in PAGES:
        RECORDS.append({"id": "hb-page-" + pg["slug"], "type": "category", "title": pg["title"], "chapter": DOCS[pg["doc"]]["short"],
                        "chapterNumber": 199, "sourcePages": [pg["pages"][0]], "new": False, "url": "%s/%s" % (BASE, pg["slug"]),
                        "text": pg["lead"], "codes": []})
    ids = [r["id"] for r in RECORDS]; dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, dup
    open(os.path.join(OUT, "hub.html"), "w", encoding="utf-8").write(hub())
    json.dump(RECORDS, open(os.path.join(REPO, "data", "handbooks-index.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for s, n in info: print("%-34s %7d bytes" % (s, n))
    print("hub", os.path.getsize(os.path.join(OUT, "hub.html")), "records", len(RECORDS), "index", os.path.getsize(os.path.join(REPO, "data", "handbooks-index.json")))

if __name__ == "__main__":
    main()
