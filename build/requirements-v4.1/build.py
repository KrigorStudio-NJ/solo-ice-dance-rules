"""Build Requirements v4.1 page bodies in the live Rules Hub markup + search records.
Output: dist/body/<slug>.html (hub <div> + small extra <style> + JSON-LD), dist/index-records.json, dist/hub-section.html"""
import html, json, os, re, base64, sys
DIAG_DIR = os.environ.get("KS_DIAG_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "diagrams"))
DIAG_URL = os.environ.get("KS_DIAG_URL", "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@e6939658c01c592ea8c3f8de62de3fae687368bb/assets/diagrams/")
sys.path.insert(0, os.path.dirname(__file__))
from content import PAGES, DOC
from corrections import CORR

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "dist"); os.makedirs(os.path.join(OUT, "body"), exist_ok=True)
BASE = "/solo-ice-dance-rules"
CH_BASE = 100  # search sort: Levels chapters 1-12 first

EXTRA_CSS = (
  ".ks-rules-hub .ks-rules-kv th[scope=\"row\"]{width:26%;min-width:150px;background:var(--ks-rules-ice-2);color:var(--ks-rules-navy);font-weight:700;}"
  ".ks-rules-hub .ks-rules-table tr:target>*{background:var(--ks-rules-ice);}"
  ".ks-rules-hub .ks-rules-kv tr:target>th{box-shadow:inset 3px 0 0 var(--ks-rules-gold);}"
  ".ks-rules-hub .ks-rules-kv td .ks-rules-meta{margin-left:0;margin-top:4px;display:flex;}"
  ".ks-rules-hub .ks-rules-kv .ks-rules-list{margin:.2em 0 .5em;}"
  ".ks-rules-hub .ks-rules-table td .ks-rules-list .ks-rules-li{padding:1px 0;}"
  ".ks-rules-hub .ks-rules-table th[scope=\"row\"].ks-rules-rowhead{background:var(--ks-rules-ice-2);color:var(--ks-rules-navy);}"
  ".ks-rules-hub .ks-rules-table caption{caption-side:top;text-align:left;font-weight:700;color:var(--ks-rules-navy);padding:8px 12px;font-size:14px;}"
  ".ks-rules-hub .ks-rules-goe th[scope=\"col\"]{text-align:center;}"
  ".ks-rules-hub .ks-rules-goe td{font-size:14px;}"
  ".ks-rules-hub .ks-rules-badge-upd{display:inline-block;vertical-align:middle;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--ks-rules-new-fg);background:var(--ks-rules-new-bg);border:1px solid #F0D98A;border-radius:4px;padding:0 6px;line-height:18px;}"
  ".ks-rules-hub .ks-rules-summary{padding:16px 18px;border:1px solid var(--ks-rules-border);border-left:4px solid var(--ks-rules-gold);border-radius:10px;background:var(--ks-rules-ice-2);margin:0 0 28px;}"
  ".ks-rules-hub .ks-rules-summary h2{font-size:22px;margin:0 0 6px;color:var(--ks-rules-navy);border:0;padding:0;}"
  ".ks-rules-hub .ks-rules-summary .ks-rules-table-wrap{margin-top:10px;}"
  ".ks-rules-hub .ks-rules-note{font-size:14px;color:var(--ks-rules-muted);}"
  ".ks-rules-hub .ks-rules-jump{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 22px;padding:0;list-style:none;}"
  ".ks-rules-hub .ks-rules-jump a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid var(--ks-rules-border);border-radius:999px;text-decoration:none;color:var(--ks-rules-navy);font-weight:600;font-size:14px;background:#fff;}"
  ".ks-rules-hub .ks-rules-jump a:hover{background:var(--ks-rules-ice);}"
  ".ks-rules-hub .ks-rules-figure img{background:#fff;}"
  "@media (max-width:767px){.ks-rules-hub .ks-rules-kv,.ks-rules-hub .ks-rules-kv tbody,.ks-rules-hub .ks-rules-kv tr,.ks-rules-hub .ks-rules-kv th,.ks-rules-hub .ks-rules-kv td{display:block;width:100%;}"
  ".ks-rules-hub .ks-rules-kv th[scope=\"row\"]{width:100%;min-width:0;border:0;border-bottom:1px solid var(--ks-rules-border);}.ks-rules-hub .ks-rules-kv td{border:0;border-bottom:2px solid var(--ks-rules-border);}}"
)

esc = lambda s: html.escape(s, quote=True)
def slugify(s): return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower())).strip("-")[:48]

def inline(s):
    """markup -> html: {+..+} updated, **..** bold, {AST2} literal **."""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = s.replace("{+", '<span class="ks-rules-u">').replace("+}", "</span>")
    return s.replace("{AST2}", "**")
def plain(s): return re.sub(r"\{\+|\+\}|\*\*", "", s).replace("{AST2}", "**")
def is_new(s): return "{+" in s

def rich(text):
    """multi-line text -> paragraphs and bullet lists (live markup)."""
    out, bl = [], []
    def flush():
        if bl:
            out.append('<ul class="ks-rules-list">' + "".join(
                '<li class="ks-rules-li ks-rules-bullet" data-level="0"><span class="ks-rules-label" aria-hidden="true">•</span><div class="ks-rules-body">%s</div></li>' % inline(b) for b in bl) + "</ul>")
            bl.clear()
    for line in text.split("\n"):
        if line.startswith("• "): bl.append(line[2:]); continue
        flush()
        if line.strip(): out.append("<p>%s</p>" % inline(line))
    flush()
    return "".join(out)

def pdf_link(page):
    return '<a class="ks-rules-page" href="%s#page=%d" target="_blank" rel="noopener" aria-label="Official PDF, page %d">p.&nbsp;%d</a>' % (DOC["url"], page, page, page)
def meta(page, bid, new=False):
    b = '<span class="ks-rules-badge-upd">Updated v4.1</span>' if new else ""
    return '<span class="ks-rules-meta">%s%s<button type="button" class="ks-rules-copy" data-ks-copy="%s" hidden aria-label="Copy link to this item">Copy link</button></span>' % (b, pdf_link(page), bid)


def _deep(o, f):
    if isinstance(o, str): return f(o)
    if isinstance(o, list): return [_deep(x, f) for x in o]
    if isinstance(o, tuple): return tuple(_deep(x, f) for x in o)
    if isinstance(o, dict): return {k: (_deep(v, f) if k not in ("k", "id", "img", "slug") else v) for k, v in o.items()}
    return o

def apply_corrections():
    for pg in PAGES:
        for slug, page, a, b, n in [c for c in CORR if c[0] == pg["slug"]]:
            cnt = [0]
            def f(x, a=a, b=b):
                cnt[0] += x.count(a); return x.replace(a, b)
            pg["sections"] = _deep(pg["sections"], f)
            assert cnt[0] == n, (slug, a, cnt[0])

def corrections_html(pg):
    rows = [c for c in CORR if c[0] == pg["slug"]]
    if not rows: return ""
    li = "".join("<li>p.&nbsp;%d: “%s” → “%s”</li>" % (c[1], esc(c[2].replace("\n", " ")), esc(c[3].replace("\n", " "))) for c in rows)
    return ('<details class="ks-rules-transcript" id="req-corrections"><summary>Editorial corrections (%d)</summary>'
            '<p>Obvious typos in the official text are corrected on this page. The original wording is listed here so every change can be checked against the ISU PDF.</p><ul>%s</ul></details>') % (len(rows), li)

RECORDS = []
def rec(pg, id, type, title, text, page, new=False, codes=()):
    t = re.sub(r"\s+", " ", plain(text)).strip()
    RECORDS.append({"id": id, "type": type, "title": plain(title), "chapter": "Requirements · " + pg["short"],
        "chapterNumber": CH_BASE + PAGES.index(pg), "sourcePages": [page], "new": bool(new),
        "url": "%s/%s#%s" % (BASE, pg["slug"], id), "text": t[:480], "codes": list(codes)})

CODE_RE = re.compile(r"\b(CrEe|SpEe|SeEe|InEe|CiSt|MiSt|DiSt|SeSt|SqTw|SoTw|DSp|OFT|CDE|ChSt|ChSl|ChSp|ChTw|ChRS|ExEl|PDE|1WW|2WW|1GW|SOV|GOE)\b")
def codes_in(s): return sorted(set(CODE_RE.findall(s)))

def cell(x): return x if isinstance(x, dict) else {"t": x, "colspan": 1, "rowspan": 1, "th": False}

def render_table(b, bid, pg, sec_title):
    head = b["head"]; cards = b["cards"] and head and not any(cell(x)["colspan"] > 1 or cell(x)["rowspan"] > 1 for r in b["rows"] for x in r)
    goe = head and head[0] == "" and "-5" in head
    cls = "ks-rules-table" + (" ks-rules-table--cards" if cards else "") + (" ks-rules-goe" if goe else "")
    h = ['<table class="%s">' % cls]
    if b.get("caption"): h.append("<caption>%s</caption>" % esc(b["caption"]))
    if head:
        h.append('<tr class="ks-rules-thead-row">' + "".join('<th scope="col">%s</th>' % (inline(x) if x else '<span class="ks-rules-sr" aria-label="Row"></span>') for x in head) + "</tr>")
    new = False; txt = []
    for r in b["rows"]:
        tds = []
        for i, x in enumerate(r):
            x = cell(x); new = new or is_new(x["t"]); txt.append(x["t"])
            span = (' colspan="%d"' % x["colspan"] if x["colspan"] > 1 else "") + (' rowspan="%d"' % x["rowspan"] if x["rowspan"] > 1 else "")
            if x["th"] or (b.get("labels") == "rowhead" and i == 0):
                tds.append('<th scope="row" class="ks-rules-rowhead"%s>%s</th>' % (span, rich(x["t"])))
            else:
                lab = ' data-label="%s"' % esc(plain(head[i])) if cards and head and head[i] else ""
                full = ' class="ks-rules-td-full"' if x["colspan"] >= 3 and x["colspan"] == len(head or r) else ""
                tds.append("<td%s%s%s>%s</td>" % (span, lab, full, rich(x["t"]) if x["t"] else ""))
        rid = ""
        first = plain(cell(r[0])["t"]).strip()
        if not goe and len(r) >= 2 and first and b.get("rowrec", True):
            rid = "%s-r%d" % (bid, len(h))
            rec(pg, rid, "rule", "%s — %s" % (sec_title, first.split("\n")[0][:70]), " · ".join(plain(cell(x)["t"]) for x in r), b["page"], any(is_new(cell(x)["t"]) for x in r), codes_in(" ".join(cell(x)["t"] for x in r)))
        h.append("<tr%s>" % (' id="%s"' % rid if rid else "") + "".join(tds) + "</tr>")
    h.append("</table>")
    out = '<div class="ks-rules-table-block" id="%s"%s><div class="ks-rules-table-wrap">%s</div><p class="ks-rules-scroll-hint" aria-hidden="true">Scroll →</p>%s</div>' % (
        bid, " data-new" if new else "", "".join(h), meta(b["page"], bid, new))
    title = sec_title + (" — " + b["caption"] if b.get("caption") else " — table")
    rec(pg, bid, "level-table" if head and head[0].startswith("Basic Level") else "table", title,
        " ".join(plain(x) for x in (head or []) if x) + " " + " ".join(txt), b["page"], new, codes_in(" ".join(txt)))
    if goe or (head and head[0].startswith("Basic Level")): pass
    return out, new

def render_kv(b, sid, pg, sec_title):
    rows = []; anynew = False
    for label, text in b["rows"]:
        rid = sid + "-" + slugify(label.split("(")[0])
        new = is_new(text); anynew = anynew or new
        rows.append('<tr id="%s"%s><th scope="row">%s</th><td>%s%s</td></tr>' % (rid, " data-new" if new else "", esc(label), rich(text), meta(b["page"], rid, new)))
        rec(pg, rid, "rule", "%s — %s" % (re.sub(r"^[\d.]+\s*", "", sec_title), label), text, b["page"], new, codes_in(label + " " + text))
    tid = sid + "-t"
    return '<div class="ks-rules-table-block" id="%s"%s><div class="ks-rules-table-wrap"><table class="ks-rules-table ks-rules-kv">%s</table></div></div>' % (tid, " data-new" if anynew else "", "".join(rows)), anynew

def hlevel(s):
    """Heading level from the ISU numbering depth: "3" -> 2, "3.1" -> 3, "3.1.2" -> 4.
    Unnumbered headings keep the level given in content.py."""
    m = re.match(r"^\s*(\d+(?:\.\d+)*)\b", plain(s["title"]))
    return min(4, 1 + len(m.group(1).split("."))) if m else s["level"]

def render_section(s, pg):
    sid = s["id"]; tag = "h%d" % hlevel(s)
    parts = ['<%s class="ks-rules-h">%s<a class="ks-rules-anchor" href="#%s" aria-label="Link to this section">#</a></%s>' % (tag, inline(s["title"]), sid, tag)]
    snew = is_new(s["title"]); np = nl = nt = 0; sec_text = []
    for b in s["blocks"]:
        k = b["k"]
        if k == "p":
            np += 1; bid = "%s-p%d" % (sid, np); new = is_new(b["text"]); snew |= new
            parts.append('<div class="ks-rules-p" id="%s"%s>%s%s</div>' % (bid, " data-new" if new else "", rich(b["text"]), meta(b["page"], bid, new)))
            rec(pg, bid, "text", s["title"], b["text"], b["page"], new, codes_in(b["text"])); sec_text.append(b["text"])
        elif k in ("items", "bullets"):
            lis = []
            for row in b["rows"]:
                nl += 1; bid = "%s-i%d" % (sid, nl)
                label, text = (row if k == "items" else ("•", row))
                new = is_new(text); snew |= new
                body = inline(text) if "\n" not in text else rich(text)
                bl = ' ks-rules-bullet' if k == "bullets" else ""
                lis.append('<li class="ks-rules-li%s" data-level="0" id="%s"%s><span class="ks-rules-label" aria-hidden="%s">%s</span><div class="ks-rules-body">%s %s</div></li>' % (
                    bl, bid, " data-new" if new else "", "true" if k == "bullets" else "false", esc(label), body, meta(b["page"], bid, new)))
                rec(pg, bid, "rule", "%s — %s" % (plain(s["title"]), label if k == "items" else plain(text)[:60]), text, b["page"], new, codes_in(text)); sec_text.append(text)
            parts.append('<ul class="ks-rules-list">%s</ul>' % "".join(lis))
        elif k == "table":
            nt += 1; o, new = render_table(b, "%s-t%d" % (sid, nt), pg, plain(s["title"])); parts.append(o); snew |= new
        elif k == "kv":
            o, new = render_kv(b, sid, pg, plain(s["title"])); parts.append(o); snew |= new
        elif k == "fig":
            # diagrams live in the repo (assets/diagrams/<img>.webp), rendered from the official PDF; served by jsDelivr at a pinned commit
            # 1:1 SVG redraw of the ISU diagram (build/diagrams-svg); intrinsic size from the SVG's width/height
            svg = open(os.path.join(DIAG_DIR, b["img"] + ".svg"), encoding="utf-8").read(2000)
            class _D: pass
            im = _D(); im.width, im.height = [int(v) for v in re.search(r'width="(\d+)" height="(\d+)"', svg).groups()]
            data = DIAG_URL + b["img"] + ".svg"
            fid = sid + "-fig"
            parts.append('<figure class="ks-rules-figure" id="%s"><img src="%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s"><figcaption>%s. Diagram redrawn 1:1 by Krigor Studio from the official ISU document, page %d — <a href="%s#page=%d" target="_blank" rel="noopener">view in PDF</a>.</figcaption></figure>' % (
                fid, data, im.width, im.height, esc(b["alt"]), esc(b["caption"]), b["page"], DOC["url"], b["page"]))
            rec(pg, fid, "illustration", plain(s["title"]) + " — diagram", b["caption"], b["page"])
    rec(pg, sid, "section", s["title"], " ".join(sec_text) or s["title"], s["page"], snew, codes_in(s["title"]))
    return '<section class="ks-rules-section" id="%s"%s>%s</section>' % (sid, " data-new" if snew else "", "".join(parts)), snew

def summary_block():
    """At-a-glance table compiled from the document (Krigor Studio summary, linked to sources)."""
    L = lambda slug, anchor, txt: '<a href="%s/%s#%s">%s</a>' % (BASE, slug, anchor, esc(txt))
    rows = [
      ("Basic Novice", "has not reached 14", "2 Pattern Dances + Free Dance", "Willow Waltz, Tango Fiesta (2 sequences each) — up to Level 2", "1:30 ± 10 s · up to Level 1", "PD 0.70 · FD 1.00 · PD score ×0.5", L("novice-requirements", "req-bn", "2.2")),
      ("Intermediate Novice", "has not reached 16", "2 Pattern Dances + Free Dance", "Foxtrot, American Waltz (2 sequences each) — 2 Key Points, up to Level 3", "1:50 ± 10 s · up to Level 2", "PD 0.70 · FD 1.00 · PD score ×0.75", L("novice-requirements", "req-in", "2.3")),
      ("Advanced Novice", "has reached 10, has not reached 18", "2 Pattern Dances + Free Dance", "Paso Doble + Choreographic Exit, Blues (2 sequences each) — 3 Key Points, up to Level 4", "2:20 ± 10 s · up to Level 3", "PD 0.93 · FD 1.33 · PD score ×1.0", L("novice-requirements", "req-an", "2.4")),
      ("Junior", "has reached 13, has not reached 21", "Rhythm Dance + Free Dance", "RD 2:50 ± 10 s, “Rhythm and Waltz”, PDE Westminster Waltz (1WW + 2WW)", "3:00 ± 10 s", "RD 1.33 · FD 2.00", L("junior-requirements", "req-jr-rd", "3.1–3.2")),
      ("Senior", "has reached 17", "Rhythm Dance + Free Dance", "RD 2:50 ± 10 s, “Rhythm and Waltz”, CDE, PDE Golden Waltz A-Steps 33–20", "3:30 ± 10 s", "RD 1.33 · FD 2.00", L("senior-requirements", "req-sr-rd", "4.1–4.2")),
    ]
    head = ["Category", "Age before July 1 preceding the competition", "Segments", "Pattern Dances / Rhythm Dance", "Free Dance", "Component factors", "Full rules"]
    trs = "".join("<tr>" + '<th scope="row" class="ks-rules-rowhead">%s</th>' % esc(r[0]) + "".join('<td data-label="%s">%s</td>' % (esc(head[i + 1]), (x if i == 5 else esc(x))) for i, x in enumerate(r[1:])) + "</tr>" for r in rows)
    table = '<div class="ks-rules-table-wrap"><table class="ks-rules-table ks-rules-table--cards"><tr class="ks-rules-thead-row">%s</tr>%s</table></div>' % ("".join('<th scope="col">%s</th>' % esc(h) for h in head), trs)
    jump = '<ul class="ks-rules-jump" aria-label="Jump to a category">' + "".join('<li><a href="%s/%s#%s">%s</a></li>' % (BASE, s, a, t) for t, s, a in [
        ("Basic Novice", "novice-requirements", "req-bn"), ("Intermediate Novice", "novice-requirements", "req-in"), ("Advanced Novice", "novice-requirements", "req-an"),
        ("Junior", "junior-requirements", "req-3"), ("Senior", "senior-requirements", "req-4")]) + "</ul>"
    html_ = ('<section class="ks-rules-summary" id="req-at-a-glance"><h2>At a glance: 2026/27 by category</h2>'
             '<p class="ks-rules-note">Krigor Studio summary compiled from sections 1.1.2, 1.2, 1.9, 2.1–2.4, 3.1–3.2 and 4.1–4.2 of the official document. The full wording below and the ISU PDF always prevail.</p>%s%s</section>') % (jump, table)
    txt = " ".join(" ".join(r[:6]) for r in rows)
    return html_, txt

def build_page(pg):
    i = PAGES.index(pg); prev = PAGES[i - 1] if i else None; nxt = PAGES[i + 1] if i + 1 < len(PAGES) else None
    secs = []; anynew = False
    for s in pg["sections"]:
        o, n = render_section(s, pg); secs.append(o); anynew |= n
    toc = "".join('<li class="ks-rules-toc-l%d"><a href="#%s">%s</a></li>' % (hlevel(s), s["id"], esc(plain(s["title"]))) for s in pg["sections"] if hlevel(s) <= 3 or len(pg["sections"]) < 26)
    p0, p1 = pg["pages"]
    pre = ""
    if pg["slug"] == "competition-requirements":
        pre, t = summary_block()
        rec(pg, "req-at-a-glance", "table", "At a glance: 2026/27 by category (summary)", t, 3, False, [])
        toc = '<li class="ks-rules-toc-l2"><a href="#req-at-a-glance">At a glance by category</a></li>' + toc
    filt = '<div class="ks-rules-filters" hidden><label class="ks-rules-filter"><input type="checkbox" data-ks-only-new> Show only updates in v4.1</label></div>' if anynew else ""
    pager = '<nav class="ks-rules-pager" aria-label="Chapters">%s<a class="ks-rules-pn ks-rules-pn--all" href="%s">Back to All Rules</a>%s</nav>' % (
        '<a class="ks-rules-pn ks-rules-pn--prev" href="%s/%s" rel="prev"><span>Previous</span>%s. %s</a>' % (BASE, prev["slug"], prev["num"], esc(prev["short"])) if prev else "<span></span>",
        BASE + "#ks-rules-requirements",
        '<a class="ks-rules-pn ks-rules-pn--next" href="%s/%s" rel="next"><span>Next</span>%s. %s</a>' % (BASE, nxt["slug"], nxt["num"], esc(nxt["short"])) if nxt else "<span></span>")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://krigorstudio.com/"},
            {"@type": "ListItem", "position": 2, "name": "Solo Ice Dance Rules", "item": "https://krigorstudio.com" + BASE},
            {"@type": "ListItem", "position": 3, "name": pg["title"], "item": "https://krigorstudio.com%s/%s" % (BASE, pg["slug"])}]},
        {"@type": "TechArticle", "headline": pg["title"] + " — Solo Ice Dance 2026/27", "description": pg["lead"], "inLanguage": "en",
         "url": "https://krigorstudio.com%s/%s" % (BASE, pg["slug"]),
         "isBasedOn": {"@type": "DigitalDocument", "name": DOC["title"] + ", Season 2026/27, Version 4.1", "url": DOC["url"], "publisher": {"@type": "Organization", "name": "International Skating Union"}},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": "https://krigorstudio.com/"},
         "about": ["Solo Ice Dance", "ISU", "Figure skating rules", "Season 2026/27"]}]}
    body = (
      '<style>%s</style>\n' % EXTRA_CSS +
      '<div class="ks-rules-hub" data-rules-hub data-page="%s">' % pg["slug"] +
      '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="%s">Solo Ice Dance Rules</a></li><li aria-current="page">%s</li></ol></nav>' % (BASE, esc(pg["short"])) +
      '<header class="ks-rules-head"><span class="ks-rules-season">Season 2026/27 · Requirements v4.1</span><h1>%s</h1><p class="ks-rules-lead">%s</p>' % (esc(pg["title"]), esc(pg["lead"])) +
      '<p class="ks-rules-head-meta">Official PDF: <a href="%s#page=%d" target="_blank" rel="noopener">pp. %d–%d</a> · General Rules and Requirements, Version 4.1, as of August 5, 2026</p>%s</header>' % (DOC["url"], p0, p0, p1, filt) +
      '<div class="ks-rules-layout"><nav class="ks-rules-toc" aria-label="On this page"><button type="button" class="ks-rules-toc-toggle" aria-expanded="false" hidden>On this page</button><p class="ks-rules-toc-title">On this page</p><ol>%s</ol></nav>' % toc +
      '<article class="ks-rules-content">%s%s<p class="ks-rules-empty" hidden>No items match the current filter.</p></article></div>' % (pre, "".join(secs)) +
      '<footer class="ks-rules-foot"><p class="ks-rules-source">Source: ISU, <a href="%s" target="_blank" rel="noopener">%s</a>, Season 2026/27, Version 4.1, as of August 5, 2026. Text reproduced as published; obvious typos are corrected and listed under “Editorial corrections”. Krigor Studio is not affiliated with or endorsed by the ISU. Always verify the applicable season’s official communication before competition.</p>%s%s</footer></div>\n' % (DOC["url"], esc(DOC["title"]), corrections_html(pg), pager) +
      '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
    return body, anynew

def main():
    apply_corrections()
    RECORDS.clear(); info = []
    for pg in PAGES:
        body, anynew = build_page(pg)
        open(os.path.join(OUT, "body", pg["slug"] + ".html"), "w", encoding="utf-8").write(body)
        n = sum(1 for r in RECORDS if r["url"].startswith("%s/%s#" % (BASE, pg["slug"])))
        info.append((pg, anynew, n, len(body)))
    ids = [r["id"] for r in RECORDS]; dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, dup
    json.dump(RECORDS, open(os.path.join(OUT, "index-records.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    for pg, nw, n, ln in info: print("%-26s %7d bytes  %3d records  new=%s" % (pg["slug"], ln, n, nw))
    print("records", len(RECORDS), "index bytes", os.path.getsize(os.path.join(OUT, "index-records.json")))

if __name__ == "__main__":
    main()

def hub_section():
    cards = []
    for pg in PAGES:
        p0, p1 = pg["pages"]; nw = any("{+" in json.dumps(s, ensure_ascii=False) for s in pg["sections"])
        cards.append('<li class="ks-rules-card"><a href="%s/%s"><span class="ks-rules-card-num">%s</span><span class="ks-rules-card-title">%s</span><span class="ks-rules-card-facts">%s · pp. %d–%d</span>%s</a></li>' % (
            BASE, pg["slug"], pg["num"], esc(pg["title"]), esc(pg["lead"]), p0, p1, '<span class="ks-rules-badge-new">Updated v4.1</span>' if nw else ""))
    upd = "".join('<li><a href="%s/%s#%s">%s</a></li>' % (BASE, s, a, esc(t)) for t, s, a in DOC["changes"])
    return ('<section id="ks-rules-requirements" class="ks-rules-block-sec"><h2>Competition Requirements by Category</h2>'
            '<p>Ages, segments, Pattern Dances, Rhythm Dance and Free Dance requirements, GOE, Program Components and deductions — from the ISU <em>General Rules and Requirements</em>, Season 2026/27, Version 4.1 (as of August 5, 2026). '
            'Start with <a href="%s/competition-requirements#req-at-a-glance">the at-a-glance table by category</a>.</p>'
            '<ol class="ks-rules-cards">%s</ol>'
            '<p style="margin-top:16px"><strong>Updated in Version 4.1:</strong></p><ul class="ks-rules-newlist">%s</ul></section>') % (BASE, "".join(cards), upd)

def hub_official():
    return ('<p><strong>%s</strong><br>Season 2026/27 · Version 4.1 · as of August 5, 2026 · 33 pages · published by the ISU</p>'
            '<p><a class="ks-rules-btn ks-rules-btn--ghost" href="%s" target="_blank" rel="noopener">View Requirements PDF</a></p>') % (esc(DOC["title"]), DOC["url"])

if __name__ == "__main__":
    open(os.path.join(OUT, "hub-section.html"), "w", encoding="utf-8").write(hub_section())
    open(os.path.join(OUT, "hub-official.html"), "w", encoding="utf-8").write(hub_official())
