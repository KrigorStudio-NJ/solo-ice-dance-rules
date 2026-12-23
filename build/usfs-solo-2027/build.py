"""Build the USFS 2027 Solo Dance Series section (/usfs-solo-dance) with the shared Rules Hub CSS/JS.
Output: dist/hub.html, dist/body/<slug>.html (one Squarespace Code Block each), dist/preview.html (all pages, for review).
Usage: KS_COMMIT=<release commit> python3 build.py"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from content import DOC, USFS_PAGE, LEVEL_PAGES, GUIDE_PAGES, REF_PAGES, ALL_PAGES
from faq import FAQ
from i18n_ru import RU

COMMIT = os.environ.get("KS_COMMIT", "43bc45e96edbfdbb6f5b165383a324c0feb90952")
CDN = "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@%s/" % COMMIT
BASE, SITE = "/usfs-solo-dance", "https://krigorstudio.com"
OUT = os.path.join(HERE, "dist")
BADGE = '<span class="ks-src ks-src--usfs"><span aria-hidden="true">🇺🇸</span> U.S. Figure Skating · National · 2027 Series</span>'

# Source system: navy/red for USFS (ISU pages get the teal "ISU · International · 2026/27" badge from the shared CSS later)
CSS = (
  ".ks-rules-hub[data-ks-src=usfs]{--ks-rules-gold:#B22234;--ks-rules-link:#1F3A93;--ks-rules-blue:#1F3A93;--ks-rules-ice:#EEF1FA;--ks-rules-ice-2:#F6F7FC;border-top:5px solid #1F3A93;box-shadow:inset 0 5px 0 #B22234;padding-top:14px;}"
  ".ks-rules-hub .ks-src{display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:700;letter-spacing:.05em;text-transform:uppercase;border-radius:999px;padding:4px 12px;}"
  ".ks-rules-hub .ks-src--usfs{background:#1F3A93;color:#fff;}"
  ".ks-rules-hub .ks-src--isu{background:#0F6E6A;color:#fff;}"
  ".ks-rules-hub .ks-src-alt{margin:12px 0 0;font-size:14px;color:var(--ks-rules-muted);}"
  ".ks-rules-hub .ks-new{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;background:var(--ks-rules-new-bg);color:var(--ks-rules-new-fg);border-radius:4px;padding:1px 6px;margin-right:4px;vertical-align:1px;}"
  ".ks-rules-hub .ks-note{margin:12px 0;padding:10px 14px;border-left:3px solid #1F3A93;background:var(--ks-rules-ice-2);font-size:14px;border-radius:0 8px 8px 0;}"
  ".ks-rules-hub .ks-note--studio{border-left-color:#0F7A75;}.ks-rules-hub .ks-note--warn{border-left-color:#B22234;background:#FDF2F3;}"
  ".ks-rules-hub .ks-usfs-pager{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin:24px 0 0;font-size:15px;}"
  ".ks-rules-hub .ks-rules-kv th[scope=row]{width:30%;min-width:150px;background:var(--ks-rules-ice-2);color:var(--ks-rules-navy);font-weight:700;}"
  ".ks-rules-hub .ks-rules-table caption{caption-side:top;text-align:left;font-weight:700;padding:8px 12px;font-size:14px;}"
  ".ks-rules-hub .ks-keydates{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;list-style:none;padding:0;margin:0 0 8px;}"
  ".ks-rules-hub .ks-keydates li{border:1px solid var(--ks-rules-border);border-radius:10px;padding:14px 16px;background:#fff;}"
  ".ks-rules-hub .ks-keydates b{display:block;font-size:20px;color:#1F3A93;}"
  ".ks-rules-hub .ks-rules-card--soon{opacity:.55;}"
  ".ks-rules-hub .ks-rules-card--soon .ks-rules-card-facts:after{content:' · coming soon';font-weight:700;}"
  "@media (max-width:767px){.ks-rules-hub .ks-keydates{grid-template-columns:minmax(0,1fr);}"
  ".ks-rules-hub .ks-rules-kv,.ks-rules-hub .ks-rules-kv tbody,.ks-rules-hub .ks-rules-kv tr,.ks-rules-hub .ks-rules-kv th,.ks-rules-hub .ks-rules-kv td{display:block;width:100%;}"
  ".ks-rules-hub .ks-rules-kv th[scope=row]{width:100%;min-width:0;border:0;border-bottom:1px solid var(--ks-rules-border);}}"
)

esc = lambda s: html.escape(s, quote=True)
def inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[link:([^|\]]+)\|([^\]]+)\]", r'<a href="\1">\2</a>', s)
    s = s.replace("[new] ", '<span class="ks-new" title="New for 2027 (underlined in the Handbook)">New 2027</span>')
    s = re.sub(r"\(pp?\. ([\d,– ]+)\)", lambda m: "(" + ", ".join(pdf_rng(x.strip()) for x in m.group(1).split(",")) + ")", s)
    if s.count('href="%s"' % CHART_TEXT) > 1:  # the sentence already links the chart as text
        s = re.sub(r' · <a class="ks-rules-page ks-rules-page--text"[^>]*>[^<]*</a>', "", s)
    return s
def plain(s): return re.sub(r"\[link:[^|\]]+\|([^\]]+)\]", r"\1", re.sub(r"\*\*|\[new\] ", "", s))
# Handbook pp. 98–99 are the Skater's Choice timing chart printed as an image (no text in the PDF): next to a link to
# them goes a link to the same chart as text on our catalog page (audit v5). Not on the catalog page itself.
CUR = {"slug": None, "lang": "en"}
CHART_PAGES, CHART_TEXT = (98, 99), BASE + "/pattern-dances#pd-timing"
def chart_alt(a, b):
    if CUR["slug"] == "pattern-dances" or a < CHART_PAGES[0] or b > CHART_PAGES[1]: return ""  # only refs to the chart pages themselves
    t = ("та же таблица текстом", "Таблица Skater’s Choice со страниц 98–99 Handbook (в PDF это изображение) — текстом на нашем сайте") if CUR["lang"] == "ru" else \
        ("as text", "The Skater’s Choice timing chart on Handbook pp. 98–99 is an image in the PDF — the same chart as text on this site")
    return ' · <a class="ks-rules-page ks-rules-page--text" href="%s" title="%s">%s</a>' % (CHART_TEXT, t[1], t[0])
def pdf_rng(x):
    if "–" in x:
        a, b = x.split("–"); return '<a class="ks-rules-page" href="%s#page=%d" target="_blank" rel="noopener">pp.&nbsp;%s–%s</a>' % (DOC["pdf"], int(a), a, b) + chart_alt(int(a), int(b))
    return pdf_a(int(x))
def pdf_a(n): return '<a class="ks-rules-page" href="%s#page=%d" target="_blank" rel="noopener">p.&nbsp;%d</a>' % (DOC["pdf"], n, n) + chart_alt(n, n)
def rich(t):
    out, bl = [], []
    def flush():
        if bl: out.append('<ul class="ks-rules-list">' + "".join('<li class="ks-rules-li ks-rules-bullet"><span class="ks-rules-label" aria-hidden="true">•</span><div class="ks-rules-body">%s</div></li>' % inline(b) for b in bl) + "</ul>"); bl.clear()
    for line in t.split("\n"):
        if line.startswith("• "): bl.append(line[2:]); continue
        flush()
        if line.strip(): out.append("<p>%s</p>" % inline(line))
    flush(); return "".join(out)
def pages_html(page):
    """page: 21, or a list such as [21, 68] / [8, (10, 17)] when a table combines facts from several Handbook pages."""
    if not isinstance(page, (list, tuple)): return pdf_a(page)
    out = []
    for p in page:
        if isinstance(p, tuple):
            out.append('<a class="ks-rules-page" href="%s#page=%d" target="_blank" rel="noopener">pp.&nbsp;%d–%d</a>' % (DOC["pdf"], p[0], p[0], p[1]) + chart_alt(p[0], p[1]))
        else:
            out.append(pdf_a(p))
    return " ".join(out)
def first_page(page):
    if isinstance(page, (list, tuple)):
        p = page[0]; return p[0] if isinstance(p, tuple) else p
    return page
def meta(page, bid):
    return '<span class="ks-rules-meta">%s<button type="button" class="ks-rules-copy" data-ks-copy="%s" hidden aria-label="Copy link to this item">Copy link</button></span>' % (pages_html(page), bid)

def _svg_size(src):
    """width/height of an SVG in the repo (for <img> layout); fails loudly if the file is missing"""
    import re as _re, os as _os
    s = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", src)).read(400)
    m = _re.search(r'width="(\d+)" height="(\d+)"', s); return int(m.group(1)), int(m.group(2))
def block(b, bid):
    k = b["k"]
    if k == "p": return '<div class="ks-rules-p" id="%s">%s%s</div>' % (bid, rich(b["text"]), meta(b["page"], bid))
    if k == "bullets":
        return '<ul class="ks-rules-list">%s</ul>' % "".join('<li class="ks-rules-li ks-rules-bullet" id="%s-%d"><span class="ks-rules-label" aria-hidden="true">•</span><div class="ks-rules-body">%s</div></li>' % (bid, i + 1, inline(r)) for i, r in enumerate(b["rows"]))
    if k == "kv":
        rows = "".join('<tr id="%s-%d"><th scope="row">%s</th><td>%s</td></tr>' % (bid, i + 1, esc(a), rich(t)) for i, (a, t) in enumerate(b["rows"]))
        return '<div class="ks-rules-table-block" id="%s"><div class="ks-rules-table-wrap"><table class="ks-rules-table ks-rules-kv">%s</table></div>%s</div>' % (bid, rows, meta(b["page"], bid))
    if k == "table":
        h = ['<table class="ks-rules-table ks-rules-table--cards">']
        if b.get("caption"): h.append("<caption>%s</caption>" % esc(b["caption"]))
        h.append('<tr class="ks-rules-thead-row">' + "".join('<th scope="col">%s</th>' % inline(x) for x in b["head"]) + "</tr>")
        for i, r in enumerate(b["rows"]):
            h.append('<tr id="%s-r%d">' % (bid, i + 1) + "".join('<td data-label="%s">%s</td>' % (esc(plain(b["head"][j])), rich(x)) for j, x in enumerate(r)) + "</tr>")
        h.append("</table>")
        return '<div class="ks-rules-table-block" id="%s"><div class="ks-rules-table-wrap">%s</div>%s</div>' % (bid, "".join(h), meta(b["page"], bid))
    if k == "calc":
        opts, grp = [], None
        groups = [("Solo Pattern Dance events", 47, 62), ("Combined events", 64, 68), ("Shadow Dance", 70, 77)]
        for g, lo, hi in groups:
            opts.append('<optgroup label="%s">' % esc(g) + "".join('<option value="%s">%s — %s</option>' % (esc(d["id"]), esc(d["name"]), esc(d["event"])) for d in b["data"] if lo <= d["page"] <= hi) + "</optgroup>")
        data = json.dumps(b["data"], ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        return ('<div class="ks-calc" id="%s" data-ks-calc data-pdf="%s">'
                '<script type="application/json" class="ks-calc-data">%s</script>'
                '<div class="ks-calc-row"><label for="ks-calc-dance">Dance</label><select id="ks-calc-dance">%s</select></div>'
                '<p class="ks-calc-facts" aria-live="polite"></p>'
                '<div class="ks-calc-modes" role="tablist" aria-label="How to measure">'
                '<button type="button" role="tab" data-mode="bpm" aria-selected="true">I know the BPM</button>'
                '<button type="button" role="tab" data-mode="tap" aria-selected="false">Tap the beat</button>'
                '<button type="button" role="tab" data-mode="seq" aria-selected="false">Time one sequence</button></div>'
                '<div class="ks-calc-pane" data-pane="bpm"><label for="ks-calc-bpm">Beats per minute of your music</label><input id="ks-calc-bpm" type="number" inputmode="decimal" min="40" max="260" step="0.1"></div>'
                '<div class="ks-calc-pane" data-pane="tap" hidden><button type="button" class="ks-calc-tap">Tap on every beat</button><p class="ks-calc-hint">Tap at least 8 beats while the music plays (or press the space bar). <button type="button" class="ks-calc-reset">Reset</button></p></div>'
                '<div class="ks-calc-pane" data-pane="seq" hidden><label for="ks-calc-sec">Seconds for one sequence, from beat one to beat one of the next measure</label><input id="ks-calc-sec" type="number" inputmode="decimal" min="1" max="200" step="0.01"></div>'
                '<div class="ks-calc-out" aria-live="polite"></div>'
                '<noscript><p>The calculator needs JavaScript. The same numbers are in the <a href="%s/pattern-dances#pd-timing">timing chart</a>.</p></noscript>'
                '</div>') % (bid, DOC["pdf"], data, "".join(opts), BASE)
    if k == "figure":
        return ('<figure class="ks-rules-figure ks-var-fig" id="%s">'
                '<img src="%s%s" alt="%s" loading="lazy" decoding="async" width="%d" height="%d"><figcaption>%s</figcaption></figure>'
                % ((bid, CDN, b["src"], esc(b["alt"])) + _svg_size(b["src"]) + (inline(b["caption"]),)))
    if k == "note":
        tag = {"studio": '<span class="ks-studio-tag">Krigor Studio</span> ', "warn": '<strong>Check:</strong> '}.get(b["kind"], "")
        return '<p class="ks-note ks-note--%s" id="%s">%s%s</p>' % (b["kind"], bid, tag, inline(b["text"]))

def faq_text(a):  # answer text for JSON-LD: page refs spelled out, no markup
    return re.sub(r"\((pp?)\. ([^)]+)\)", r"(USFS 2027 Solo Dance Series Handbook, \1. \2)", plain(a))
def faq_ld(items, url):
    return {"@type": "FAQPage", "@id": SITE + url + "#faq", "url": SITE + url, "inLanguage": "en",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": faq_text(a)}} for q, a in items]}
def faq_section(items, prefix):
    rows = "".join('<div class="ks-rules-p ks-faq-item" id="%s-faq-%d"><h3 class="ks-rules-h">%s<a class="ks-rules-anchor" href="#%s-faq-%d" aria-label="Link to this question">#</a></h3>%s</div>'
                   % (prefix, i + 1, esc(q), prefix, i + 1, rich(a)) for i, (q, a) in enumerate(items))
    return ('<section class="ks-rules-section ks-faq" id="%s-faq"><h2 class="ks-rules-h">Frequently asked questions<a class="ks-rules-anchor" href="#%s-faq" aria-label="Link to this section">#</a></h2>%s</section>' % (prefix, prefix, rows))
def ld(title, desc, url, crumbs, faq=None):
    return '<script type="application/ld+json">%s</script>' % json.dumps({"@context": "https://schema.org", "@graph": ([faq_ld(faq, url)] if faq else []) + [
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(crumbs)]},
        {"@type": "TechArticle", "headline": title, "description": desc, "inLanguage": "en", "url": SITE + url,
         "isBasedOn": {"@type": "DigitalDocument", "name": DOC["title"], "url": DOC["pdf"], "datePublished": DOC["issued"],
                       "publisher": {"@type": "Organization", "name": "U.S. Figure Skating", "url": "https://www.usfigureskating.org/"}},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE + "/"},
         "about": ["Solo Ice Dance", "U.S. Figure Skating", "National Solo Dance Series 2027"]}]}, ensure_ascii=False).replace("</", "<\\/")

# links go to the official file itself (the USFS CDN copy that usfigureskating.org serves; same file, verified by MD5),
# so "#page=N" works; the usfigureskating.org /documents/ address is an HTML viewer page (audit v5, P0-1)
FOOT = ('<footer class="ks-rules-foot"><p class="ks-rules-source">Source: U.S. Figure Skating, <a href="%s" target="_blank" rel="noopener">%s</a> (%s; PDF, 27.5 MB), published on the '
        '<a href="%s" target="_blank" rel="noopener">USFS Ice Dance &amp; Solo Dance documents page</a>. This page is an unofficial structured summary with short quotes; the full text is in the USFS PDF, which always prevails. '
        'Krigor Studio is not affiliated with or endorsed by U.S. Figure Skating.</p></footer>') % (DOC["pdf"], DOC["title"], DOC["asof"], USFS_PAGE)
ALT = '<p class="ks-src-alt">These are the <b>U.S. national</b> rules for the 2027 Solo Dance Series. Competing internationally? See the <a href="/solo-ice-dance-rules">ISU International Solo Ice Dance Rules 2026/27</a>.</p>'

def pager(pg):
    i = ALL_PAGES.index(pg); pr = ALL_PAGES[i - 1] if i else None; nx = ALL_PAGES[i + 1] if i + 1 < len(ALL_PAGES) else None
    a = lambda q, w: '<a href="%s/%s" rel="%s">%s %s</a>' % (BASE, q["slug"], w, "←" if w == "prev" else "", esc(q["short"])) if w == "prev" else '<a href="%s/%s" rel="next">%s →</a>' % (BASE, q["slug"], esc(q["short"]))
    return '<nav class="ks-usfs-pager" aria-label="Pages">%s<a href="%s">All USFS Solo Dance 2027 pages</a>%s</nav>' % (a(pr, "prev") if pr else "<span></span>", BASE, a(nx, "next") if nx else "<span></span>")

def level_page(pg):
    secs = "".join('<section class="ks-rules-section" id="%s"><h%d class="ks-rules-h">%s<a class="ks-rules-anchor" href="#%s" aria-label="Link to this section">#</a></h%d>%s</section>' % (
        s["id"], s.get("level", 2), esc(s["title"]), s["id"], s.get("level", 2), "".join(block(b, "%s-b%d" % (s["id"], i + 1)) for i, b in enumerate(s["blocks"]))) for s in pg["sections"])
    faq = FAQ.get(pg["slug"]); pre = pg["sections"][0]["id"].split("-")[0]
    if faq: secs += faq_section(faq, pre)
    toc = "".join('<li class="ks-rules-toc-l%d"><a href="#%s">%s</a></li>' % (s.get("level", 2), s["id"], esc(s["title"])) for s in pg["sections"])
    if faq: toc += '<li class="ks-rules-toc-l2"><a href="#%s-faq">Frequently asked questions</a></li>' % pre
    p0, p1 = pg["pages"]; url = "%s/%s" % (BASE, pg["slug"])
    return ('<div class="ks-rules-hub" data-rules-hub data-ks-section="usfs-solo" data-ks-src="usfs" data-page="usfs-%s">' % pg["slug"] +
      '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/figure-skating">Resources</a></li><li><a href="%s">USFS Solo Dance 2027</a></li><li aria-current="page">%s</li></ol></nav>' % (BASE, esc(pg["short"])) +
      '<header class="ks-rules-head">%s<h1>%s</h1><p class="ks-rules-lead">%s</p>' % (BADGE, esc(pg["title"] if "2027" in pg["title"] else pg["title"] + " — 2027 Solo Dance Series"), esc(pg["lead"])) +
      '<p class="ks-rules-head-meta">USFS PDF: <a href="%s#page=%d" target="_blank" rel="noopener">%s</a> · %s, %s</p>%s</header>' % (DOC["pdf"], p0, ("p. %d" % p0) if p0 == p1 else "pp. %d–%d" % (p0, p1), DOC["title"], DOC["asof"], ALT) +
      '<div class="ks-rules-layout"><nav class="ks-rules-toc" aria-label="On this page"><button type="button" class="ks-rules-toc-toggle" aria-expanded="false" hidden>On this page</button><p class="ks-rules-toc-title">On this page</p><ol>%s</ol></nav>' % toc +
      '<article class="ks-rules-content">%s</article></div>%s%s</div>\n' % (secs, pager(pg), FOOT) +
      ld(pg["title"] + " — USFS 2027 Solo Dance Series", pg["lead"], url, [("Home", "/"), ("USFS Solo Dance 2027", BASE), (pg["short"], url)], faq))

CARDS = [  # (slug, title, facts, ready)
  ("whats-new-2027", "What’s new in 2027", "All changes marked in the Handbook, in one list", False),
  ("general-information", "General information & the Final", "Registration, Sections, invitations to the National Solo Dance Final, costumes, music", False),
  ("pattern-dance-events", "Solo Pattern Dance events", "Preliminary → International: test levels, two dances per level, Variation Dances", False),
  ("shadow-dance", "Shadow Dance", "Two skaters side by side, new levels with Key Points", False),
  ("combined-events", "Combined events & test eligibility", "Pre-Juvenile → Senior: which tests you need and must not have", False),
]
LEVELS = [("pre-juvenile", "Pre-Juvenile", "Free Dance 1:30 · pilot event · under 13"), ("juvenile", "Juvenile", "Tango Fiesta + Free Dance 1:30 · up to Level 2"),
          ("intermediate", "Intermediate", "Foxtrot + Free Dance 1:50 · up to Level 3"), ("novice", "Novice", "Paso Doble + choreo exit + Free Dance 2:20 · up to Level 4"),
          ("junior", "Junior", "Rhythm Dance (Westminster Waltz) + Free Dance 3:00"), ("senior", "Senior", "Rhythm Dance (Golden Waltz, CDE) + Free Dance 3:30")]
MORE = [("technical-rules", "Technical rules & levels", "Spins, Edge Elements, Twizzles, Step Sequences, CDE, choreographic elements, illegal elements"),
        ("pattern-dances", "Pattern dance catalog & timing chart", "29 dance diagrams: tempo, sequence times, Key Points, steps needed per level"),
        ("variation-dances", "Variation Dances", "Bronze → International: Hickory Hoedown, European Waltz, Tango, Blues, Quickstep, Midnight Blues — diagram, Sequence 1, Variation rules"),
        ("officials", "Officials, GOE & deductions", "Panels, referee procedure, GOE charts, program components, who deducts what"),
        ("music-calculator", "Music tempo calculator", "Check your Skater’s Choice music: BPM, tap tempo or Referee timing of one sequence"),
        ("isu-vs-usfs", "ISU vs USFS — differences", "What changes between the U.S. Series and International Solo Ice Dance"),
        ("glossary", "Glossary & element codes", "C Step = Mohawk, S Step = Choctaw, SqTw, ChSt, CDE, Key Point…")]
READY = {pg["slug"] for pg in ALL_PAGES}

def card(slug, title, facts, n):
    soon = slug not in READY
    inner = '<span class="ks-rules-card-num">%s</span><span class="ks-rules-card-title">%s</span><span class="ks-rules-card-facts">%s</span>' % (n, esc(title), esc(facts))
    if soon: return '<li class="ks-rules-card ks-rules-card--soon"><div class="ks-rules-card-in">%s</div></li>' % inner
    return '<li class="ks-rules-card"><a href="%s/%s">%s</a></li>' % (BASE, slug, inner)

def hub():
    return ('<div class="ks-rules-hub" data-rules-hub data-ks-section="usfs-solo" data-ks-src="usfs" data-page="usfs-hub">' +
      '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/figure-skating">Resources</a></li><li aria-current="page">USFS Solo Dance 2027</li></ol></nav>' +
      '<header class="ks-rules-hero">%s<h1>U.S. Figure Skating Solo Dance Series 2027 — Rules</h1>' % BADGE +
      '<p class="ks-rules-lead">The 2027 Solo Dance Series Handbook of U.S. Figure Skating as a clear, mobile-friendly reference for skaters, parents and coaches: events and levels, test eligibility, required elements, pattern dance timing and deductions. Every item links to its page in the official USFS PDF.</p>%s</header>' % ALT +
      '<div class="ks-rules-search" role="search" data-ks-index="%sdata/usfs-solo-index.json"><label class="ks-rules-search-label" for="ks-rules-q">Search the rules: USFS Solo Dance 2027 + ISU International</label>' % CDN +
      '<input id="ks-rules-q" type="search" autocomplete="off" spellcheck="false" placeholder="Juvenile, Tango Fiesta, Shadow, Key Point, deductions…" aria-controls="ks-rules-results" aria-describedby="ks-rules-status">' +
      '<p id="ks-rules-status" class="ks-rules-status" aria-live="polite"></p><ul id="ks-rules-results" class="ks-rules-results" role="listbox" aria-label="Search results"></ul></div>' +
      '<section class="ks-rules-block-sec" id="usfs-dates"><h2>Key dates</h2><ul class="ks-keydates">'
      '<li><b>Jan 4, 2027</b>Series registration opens %s</li><li><b>Apr 1, 2027</b>Registration closes, 11:59 p.m. MT · test levels for Combined events are assessed</li><li><b>May 1, 2027</b>Late entries close · late fee $150 on top of the registration fee</li></ul></section>' % pdf_a(3) +
      '<section class="ks-rules-block-sec" id="usfs-levels"><h2>Rules by level (Combined events)</h2><ol class="ks-rules-cards">%s</ol></section>' % "".join(card(s, t, f, i + 1) for i, (s, t, f) in enumerate(LEVELS)) +
      '<section class="ks-rules-block-sec" id="usfs-start"><h2>Start here</h2><ol class="ks-rules-cards">%s</ol></section>' % "".join(card(s, t, f, chr(65 + i)) for i, (s, t, f, _) in enumerate(CARDS)) +
      '<section class="ks-rules-block-sec" id="usfs-more"><h2>Reference</h2><ol class="ks-rules-cards">%s</ol></section>' % "".join(card(s, t, f, chr(70 + i)) for i, (s, t, f) in enumerate(MORE)) +
      '<section class="ks-rules-block-sec" id="usfs-doc"><h2>Official document</h2><p><b>%s</b> · %s · %d pages · published by U.S. Figure Skating. Changes for 2027 are underlined in the PDF; later updates are shown in red.</p>' % (DOC["title"], DOC["asof"], DOC["pages"]) +
      '<p><a class="ks-rules-btn ks-rules-btn--ghost" href="%s" target="_blank" rel="noopener">Open the USFS PDF <span class="ks-pdf-size">· 27.5 MB</span></a> '
      '<a href="%s" target="_blank" rel="noopener" style="margin-left:14px;display:inline-block;padding:8px 0">Document page on usfigureskating.org</a></p></section>' % (DOC["pdf"], DOC["url"]) +
      faq_section(FAQ["hub"], "usfs") + FOOT + '</div>\n' +
      ld("U.S. Figure Skating Solo Dance Series 2027 — Rules", "Structured reference to the 2027 USFS Solo Dance Series Handbook.", BASE, [("Home", "/"), ("USFS Solo Dance 2027", BASE)], FAQ["hub"]))

def main():
    os.makedirs(os.path.join(OUT, "body"), exist_ok=True)
    CUR["slug"] = None; h = hub(); open(os.path.join(OUT, "hub.html"), "w").write(h); bodies = [("Hub", h)]
    for pg in ALL_PAGES:
        CUR["slug"] = pg["slug"]; b = level_page(pg); open(os.path.join(OUT, "body", pg["slug"] + ".html"), "w").write(b); bodies.append((pg["short"], b))
    # review preview: both pages on one page, shared CSS/JS from the current release
    pv = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>USFS Solo Dance 2027 — preview</title>'
          '<link rel="stylesheet" href="%sassets/rules-hub.min.css"><style>body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:#fff;}'
          '.pv{max-width:1100px;margin:0 auto;padding:16px;}.pv-sep{margin:48px 0 16px;padding:10px 14px;background:#111;color:#fff;font:600 13px/1.3 system-ui;border-radius:8px;}</style></head><body><div class="pv">' % CDN +
          "".join('<div class="pv-sep">Preview · page: %s</div>%s' % (n, re.sub(r'<script type="application/ld\+json">.*?</script>', "", b, flags=re.S)) for n, b in bodies) +
          '</div></body></html>')
    open(os.path.join(OUT, "preview.html"), "w").write(pv)
    print("hub", len(h)); [print("%-24s %6d" % (pg["slug"], os.path.getsize(os.path.join(OUT, "body", pg["slug"] + ".html")))) for pg in ALL_PAGES]

if __name__ == "__main__": main()

# ---------------------------------------------------------------- search index (data/usfs-solo-index.json)
CODES = re.compile(r"\b(ChSt|ChSl|ChSp|ChTw|CDE|SqTw|SoTw|OFT|DSp|PDE|1WW|2WW|1GW|ExEl|GOE|IJS|PPC|SpEe|CrEe|SeEe|IBEe|MiSt|DiSt|CiSt|SeSt)\b")
def index_records():
    REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
    recs = []
    def add(pg, rid, typ, title, text, page):
        t = re.sub(r"\s+", " ", plain(text)).strip()
        recs.append({"id": rid, "type": typ, "title": plain(title), "chapter": "USFS 2027 · " + pg["short"],
                     "chapterNumber": 300 + ALL_PAGES.index(pg), "sourcePages": [first_page(page) or pg["pages"][0]], "new": "[new]" in text,
                     "url": "%s/%s#%s" % (BASE, pg["slug"], rid), "text": t[:480], "codes": sorted(set(CODES.findall(t)))})
    for pg in ALL_PAGES:
        recs.append({"id": "usfs-page-" + pg["slug"], "type": "category", "title": pg["title"], "chapter": "USFS Solo Dance 2027",
                     "chapterNumber": 299, "sourcePages": [pg["pages"][0]], "new": False, "url": "%s/%s" % (BASE, pg["slug"]), "text": pg["lead"], "codes": []})
        for s in pg["sections"]:
            add(pg, s["id"], "section", s["title"], s["title"], s["page"])
            for i, b in enumerate(s["blocks"]):
                bid = "%s-b%d" % (s["id"], i + 1)
                if b["k"] == "kv":
                    for j, (a, t) in enumerate(b["rows"]): add(pg, "%s-%d" % (bid, j + 1), "rule", "%s — %s" % (s["title"], a), t, b["page"])
                elif b["k"] == "bullets":
                    for j, t in enumerate(b["rows"]): add(pg, "%s-%d" % (bid, j + 1), "rule", "%s — %s" % (s["title"], re.sub(r"\(pp?\..*?\)", "", plain(t))[:60]), t, b["page"])
                elif b["k"] == "table":
                    for j, r in enumerate(b["rows"]): add(pg, "%s-r%d" % (bid, j + 1), "rule", "%s — %s" % (s["title"], r[0].split("\n")[0][:60]), " · ".join(r), b["page"])
                elif b["k"] in ("p", "note"): add(pg, bid, "text", s["title"], b["text"], b.get("page"))
        pre = pg["sections"][0]["id"].split("-")[0]
        for i, (q, a) in enumerate(FAQ.get(pg["slug"], [])):
            m = re.search(r"\(pp?\. (\d+)", a)
            add(pg, "%s-faq-%d" % (pre, i + 1), "faq", q, a, int(m.group(1)) if m else None)
    ids = [r["id"] for r in recs]; assert len(ids) == len(set(ids))
    json.dump(recs, open(os.path.join(REPO, "data", "usfs-solo-index.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print("index records", len(recs))

if __name__ == "__main__": index_records()

# ---------------------------------------------------------------- Russian versions (data/i18n/usfs-<slug>.ru.json)
def ru_html(t):
    studio = t.startswith("STUDIO ")
    if studio: t = t[7:]
    return ('<span class="ks-studio-tag">Krigor Studio</span> ' if studio else "") + (rich(t) if "\n" in t else inline(t))
def i18n_files():
    REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
    CUR["lang"] = "ru"
    for slug, d in RU.items():
        CUR["slug"] = slug
        page = open(os.path.join(OUT, "body", slug + ".html")).read()
        ids = set(re.findall(r'id="([^"]+)"', page))
        bad = [k for k in list(d["items"]) + list(d["headings"]) + list(d.get("plainSections", {})) if k not in ids]
        assert not bad, (slug, bad)
        items = {}
        for k, v in d["items"].items():
            if "|||" in v:
                q, a = v.split("|||"); items[k] = '<h3 class="ks-rules-h">%s</h3>%s' % (esc(q), rich(a))
            else: items[k] = ru_html(v)
        out = {"v": 1, "page": "usfs-" + slug, "source": "Krigor Studio unofficial translation of the USFS 2027 Solo Dance Series Handbook",
               "h1": esc(d["h1"]), "lead": inline(d["lead"]), "headings": {k: esc(v) for k, v in d["headings"].items()},
               "items": items, "cells": {k: ru_html(v) for k, v in d["cells"].items()},
               "plainSections": {k: inline(v) for k, v in d.get("plainSections", {}).items()}}
        json.dump(out, open(os.path.join(REPO, "data", "i18n", "usfs-%s.ru.json" % slug), "w"), ensure_ascii=False, indent=1)
        print("i18n usfs-%s: %d items, %d cells" % (slug, len(items), len(out["cells"])))

if __name__ == "__main__": i18n_files()
