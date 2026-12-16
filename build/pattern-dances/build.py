#!/usr/bin/env python3
"""USFS pattern dances 2026–27 → hub page + one page per dance (Squarespace Code Blocks).

Data: data/pattern-dances/<season>.json (tools/pd_extract.py, from the rulebook PDF),
      data/pattern-dances/audio.json (practice music already on the Squarespace CDN),
      ISU Solo Ice Dance Requirements v4.1 Appendix A (build/requirements-v4.1/content.py — verified transcription).
Output: dist/hub.html (→ /pattern-dance-descriptions-charts) and dist/dances/<slug>.html (→ /<slug>).
Every rule text is printed as it stands in the source; our own words are limited to labels, the lead,
the FAQ and the USFS/ISU comparison line. verify.py checks the published texts against the PDF.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
SEASON = sys.argv[1] if len(sys.argv) > 1 else "2026-27"
SEASON_UI = SEASON.replace("-", "–")
ASSET_COMMIT = "464dd1529943d685fe71a20494b5417a7035c848"     # commit holding assets/pd/<season>/ and assets/diagrams/
CDN = "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@%s/assets/" % ASSET_COMMIT
IMG = CDN + "pd/%s/" % SEASON
RULEBOOK_URL = "https://usfigureskating.org/sports/2025/8/9/rulebook-bylaws.aspx"   # USFS page that lists the rulebook
# The rulebook PDF itself (USFS CDN; the file usfigureskating.org/documents/2026/8/13/2026-27_Rulebook.pdf serves;
# MD5 b96859e683906c219f2aa5129a73673f = the corrected edition of 15 Oct 2026). Links open the exact page via #page=.
RULEBOOK_PDF = "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/8/13/2026-27_Rulebook.pdf"
RULEBOOK_PDF_SIZE = "9.9 MB"
def rb_page(pdf_page): return "%s#page=%d" % (RULEBOOK_PDF, int(pdf_page))
SITE = "https://www.krigorstudio.com"
HUB = "/pattern-dance-descriptions-charts"
SOURCE = "The %s Official U.S. Figure Skating Rulebook" % SEASON

D = json.load(open(os.path.join(ROOT, "data", "pattern-dances", SEASON + ".json")))
AUDIO = json.load(open(os.path.join(ROOT, "data", "pattern-dances", "audio.json")))["audio"]
VIDEO = json.load(open(os.path.join(ROOT, "data", "pattern-dances", "video.json")))["video"]   # YouTube ids from the archived hub (owner decision 13 Dec)
DANCES = D["dances"]
LEVELS = []
for d in DANCES:
    if d["level"] not in LEVELS: LEVELS.append(d["level"])

esc = lambda s: html.escape(s, quote=True)
LABEL = {"MUSIC RHYTHM": "Music rhythm", "TEMPO": "Tempo", "ISU MUSIC INTRODUCTION": "ISU music introduction",
         "PATTERN-TIMING": "Pattern timing", "DURATION": "Duration", "SKATER’S CHOICE TIMING": "Skater’s choice timing",
         "PATTERN": "Pattern", "TEST": "Test", "SIDE TO START": "Side to start", "SOLO TEST": "Solo test", "NOTE": "Note", "NOTE 2": "Note"}


def F(d, k):
    return next((v for kk, v in d["fields"] if kk == k), "")


def bpm(d):
    m = re.search(r"(\d+) beats per minute", F(d, "TEMPO")); return int(m.group(1)) if m else None


def timing(d):
    return dict(re.findall(r"(\d) = (\d*:\d\d)", F(d, "PATTERN-TIMING")))


def test_duration(d):
    m = re.search(r"^Test (\d) = (\d*:\d\d)", F(d, "DURATION")); return (m.group(1), m.group(2)) if m else ("", "")


def level_label(d):
    return "International" if d["level"] == "International" else d["level"]


SEO_MAX = 155  # Google shows ~155 characters of a description; the title's own part stays ~60 (Squarespace adds " | Krigor Studio")


def seo_dance(d, figs, isu):
    """Title and description for search results, from the rulebook data only (audit v5):
    title "<Dance>: USFS <Level> Pattern Dance <season>"; description = rhythm, tempo, set/optional pattern, and what the
    page really has (diagram/diagrams, step chart only where there is one), shortened step by step to fit SEO_MAX."""
    title = "%s: USFS %s Pattern Dance %s" % (d["name"], d["level"], SEASON_UI)
    n_diag = sum(1 for f in figs if f["kind"] == "diagram")
    has_chart = any(f["kind"] == "chart" for f in figs)
    what = "official diagram%s%s, timing and description" % ("s" if n_diag > 1 else "", ", step chart" if has_chart else "")
    head = "%s (%s, %s BPM, %s pattern)" % (d["name"], F(d, "MUSIC RHYTHM"), bpm(d), kind_of_pattern(d).lower())
    tries = ["%s: %s from the %s USFS rulebook.%s" % (head, what, SEASON_UI, (" Also an ISU Ice Dance %s pattern dance." % isu["cat"]) if isu else ""),
             "%s: %s from the %s USFS rulebook." % (head, what, SEASON_UI),
             "%s: %s, USFS %s." % (head, what, SEASON_UI),
             "%s (%s BPM, %s pattern): %s, USFS %s." % (d["name"], bpm(d), kind_of_pattern(d).lower(), what, SEASON_UI)]
    desc = next(t for t in tries if len(t) <= SEO_MAX)
    return title, desc


def kind_of_pattern(d):
    return F(d, "PATTERN").split(" (")[0]


def duration_html(v):
    parts = re.split(r" (?=(?:Test|Competition|Solo after partnering|Adult Competition)\b)", v)
    out, buf = [], ""
    for p in parts:   # "Adult Competition" must not split before "Competition"
        if buf.endswith("Adult") and p.startswith("Competition"):
            out[-1] += " " + p; buf = p; continue
        out.append(p); buf = p
    return "<br>".join(esc(x) for x in out)


def facts(d):
    rows = []
    for k, v in d["fields"]:
        lab = LABEL.get(k, k.title())
        val = duration_html(v) if k == "DURATION" else esc(v)
        rows.append('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(lab), val))
    for k, lab in (("inventors", d.get("inventorLabel", "Inventor")), ("firstPerformed", "First performed")):
        if d.get(k): rows.append('<div><dt>%s</dt><dd>%s</dd></div>' % (lab, esc(d[k])))
    return '<dl class="ks-mitf-facts ks-pd-facts">' + "".join(rows) + "</dl>" + tempo_note(d)


NUM = {"two": 2, "three": 3, "four": 4}
SC_BPM = {x["dance"]: x["bpm"] for x in json.load(open(os.path.join(ROOT, "data", "skaters-choice", SEASON + ".json")))["dances"]}


def tempo_note(d):
    """Krigor Studio note when the TEMPO line contradicts itself (measures x beats per measure != beats per minute).
    The rulebook text stays as printed; the note only points out the arithmetic (decision 13 Dec: typos kept + marked)."""
    t = F(d, "TEMPO"); b = bpm(d)
    ms = [(int(n), NUM[k]) for n, k in re.findall(r"(\d+) (two|three|four)-beat measures per minute", t)]
    if not ms or not b or any(n * k == b for n, k in ms):
        return ""
    calc = ", ".join("%d × %d = %d" % (n, k, n * k) for n, k in ms)
    sc = SC_BPM.get(d["name"].upper().replace("TANGO CANASTA", "CANASTA TANGO"))
    same = (" The %d beats per minute matches the U.S. Figure Skating Skater’s Choice timing chart %s." % (b, SEASON_UI)) if sc == b else ""
    return ('<p class="ks-rules-ednote" role="note"><b>Krigor Studio note:</b> the tempo line is printed as in the rulebook, but its two numbers do not agree: '
            '%s beats per minute, not %d.%s '
            'We have not changed the rulebook text; check with your coach or the U.S. Figure Skating office if it matters for your test.</p>' % (calc, b, same))


# ---------------------------------------------------------------- ISU (Requirements v4.1, Appendix A)
sys.path.insert(0, os.path.join(ROOT, "build", "requirements-v4.1"))
import content as ISU  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, "build"))
import pdlinks  # noqa: E402
# each dance -> its row in the Skater's Choice timing chart and the calculator with the dance preselected (Ice Dance only)
SC = pdlinks.test_links([x["dance"] for x in json.load(open(os.path.join(ROOT, "data", "skaters-choice", "2026-27.json"), encoding="utf-8"))["dances"]])
ISU_DOC = ISU.DOC
ISU_FIG_DANCE = {"p26": "willow-waltz", "p27": "fiesta-tango", "p28": "foxtrot", "p29": "american-waltz",
                 "p30": "paso-doble", "p31": "blues", "p32": "westminster-waltz", "p33": "golden-waltz"}
ISU_CAT = {"bn": "Basic Novice", "in": "Intermediate Novice", "an": "Advanced Novice", "jr": "Junior", "sr": "Senior"}
ISU_SEC = {}
for pg in ISU.PAGES:
    if pg["slug"] != "pattern-dance-diagrams": continue
    for s in pg["sections"]:
        for b in s["blocks"]:
            if b["k"] == "fig" and b["img"] in ISU_FIG_DANCE:
                ISU_SEC[ISU_FIG_DANCE[b["img"]]] = s


def isu_md(t):
    t = esc(t.replace("{+", "").replace("+}", ""))
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t, flags=re.S)
    return t.replace("\n", "<br>")


def isu_bpm(text):
    m = re.search(r"(\d{2,3})\s*(?:BPM|beats per minute)", text); return int(m.group(1)) if m else None


def isu_block(d):
    s = ISU_SEC.get(d["slug"])
    if not s: return "", None
    cat = ISU_CAT[s["cats"]]
    title = re.sub(r"^\d+(\.\d+)* ", "", s["title"]).replace("{+", "").replace("+}", "")
    texts = [b["text"] for b in s["blocks"] if b["k"] == "p"]
    fig = next(b for b in s["blocks"] if b["k"] == "fig")
    pct = next((b for b in s["blocks"] if b["k"] == "table"), None)
    ib, ub = isu_bpm(" ".join(texts)), bpm(d)
    o = ['<section class="ks-mitf-guide ks-pd-isu" id="isu" aria-labelledby="isu-h"><h2 id="isu-h">ISU Solo Ice Dance %s — %s</h2>' % (ISU_DOC["season"], esc(cat))]
    o.append('<p class="ks-pd-isu-src">From the ISU <a href="%s" rel="noopener">%s</a>, version %s (%s), Appendix A, page %d: <b>%s</b>.</p>'
             % (esc(ISU_DOC["url"]), esc(ISU_DOC["title"]), esc(ISU_DOC["version"]), esc(ISU_DOC["asof"]), s["page"], esc(title)))
    if ib and ub and ib != ub:
        o.append('<p class="ks-pd-diff"><b>Differs from the USFS rulebook:</b> tempo %d beats per minute in ISU Solo Ice Dance, %d in the %s USFS rulebook.</p>' % (ib, ub, SEASON_UI))
    o.append('<div class="ks-pd-isu-grid"><figure class="ks-pd-isu-fig"><a href="%s" rel="noopener"><img src="%s" alt="%s" loading="lazy" decoding="async"></a>'
             '<figcaption>%s — ISU diagram, redrawn 1:1 by Krigor Studio. © ISU</figcaption></figure><div class="ks-pd-isu-text">'
             % (CDN + "diagrams/%s.svg" % fig["img"], CDN + "diagrams/%s.svg" % fig["img"], esc(fig["alt"] + " — ISU Solo Ice Dance " + ISU_DOC["season"]), esc(fig["caption"])))
    o.extend("<p>%s</p>" % isu_md(t) for t in texts)
    o.append("</div></div>")
    if pct:
        o.append('<div class="ks-rules-table-wrap"><table class="ks-rules-table"><caption>%s</caption><tr>%s</tr>%s</table></div>'
                 % (esc(pct["caption"] or ""), "".join('<th scope="col">%s</th>' % esc(h) for h in pct["head"]),
                    "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % esc(str(c)) for c in r) for r in pct["rows"])))
    o.append('<p><a href="/solo-ice-dance-rules/pattern-dance-diagrams#%s">All ISU Solo Ice Dance pattern dances, Key Points and levels →</a></p></section>' % esc(s["id"]))
    return "".join(o), {"cat": cat, "isu_bpm": ib}


# ---------------------------------------------------------------- ISU Ice Dance: one line + link (decision 13 Dec)
# Owner: do not copy ISU tables onto USFS pages — one line naming the ISU Ice Dance category and a link to our ISU page.
# Source: ISU Ice Dance Handbooks 2026/27, Novice pattern dances (build/handbooks-2026-27, page /ice-dance-handbooks/novice-pattern-dances).
ISU_ICE_PAGE = "/ice-dance-handbooks/novice-pattern-dances"
ISU_ICE = {"willow-waltz": ("Basic Novice", "Willow Waltz", "pd-willow-waltz"),
           "hickory-hoedown": ("Basic Novice", "Hickory Hoedown", "pd-hickory-hoedown"),
           "fiesta-tango": ("Basic Novice", "Tango Fiesta", "pd-tango-fiesta"),
           "fourteenstep": ("Intermediate Novice", "Fourteen Step", "pd-fourteenstep"),
           "foxtrot": ("Intermediate Novice", "Foxtrot", "pd-foxtrot"),
           "american-waltz": ("Intermediate Novice", "American Waltz", "pd-american-waltz"),
           "paso-doble": ("Advanced Novice", "Paso Doble", "pd-paso-doble"),
           "blues": ("Advanced Novice", "Blues", "pd-blues")}


def isu_ice_line(d):
    x = ISU_ICE.get(d["slug"])
    if not x:
        return "", None
    cat, name, anchor = x
    return ('<p class="ks-pd-isu-line" id="isu" style="margin:24px 0 8px;padding:12px 16px;border-left:3px solid #0F6E6A;background:#F3FAF9;border-radius:0 8px 8px 0;font-size:15px;line-height:1.55;max-width:75ch"><span class="ks-src ks-src--isu">ISU · Ice Dance 2026/27</span> '
            '%s is an ISU pattern dance for <b>%s</b> couples. ISU requirements, tempo and steps are on our '
            '<a href="%s#%s">ISU Novice pattern dances</a> page (ISU Ice Dance Handbooks 2026/27).</p>'
            % (esc(name), esc(cat), ISU_ICE_PAGE, anchor)), {"cat": cat}


# ---------------------------------------------------------------- dance page
def fig_title(f, d, nth):
    if f["kind"] == "chart":
        n = sum(1 for x in d["figures"] if x["kind"] == "chart")
        return "Step chart" if n == 1 else "Step chart (%d of %d)" % (nth, n)
    return {"lead": "Pattern diagram — lead steps", "follow": "Pattern diagram — follow steps"}.get(f["who"], "Pattern diagram")


def fig_id(f, nth):
    if f["kind"] == "chart": return "step-chart" if nth == 1 else "step-chart-%d" % nth
    return {"lead": "diagram-lead", "follow": "diagram-follow"}.get(f["who"], "diagram")


def figures_html(d):
    # diagrams first (that is what people come for), then the step chart
    figs = sorted(d["figures"], key=lambda f: (f["kind"] != "diagram", f["page"]))
    o, cnt = [], {"chart": 0, "diagram": 0}
    for i, f in enumerate(figs):
        cnt[f["kind"]] += 1
        t = fig_title(f, d, cnt[f["kind"]]); fid = fig_id(f, cnt[f["kind"]])
        alt = "%s %s — %s, page Dance-%d" % (d["name"], t[0].lower() + t[1:], SOURCE, f["page"])
        wide = " ks-mitf-move--wide" if f["kind"] == "chart" else ""
        o.append('<article class="ks-mitf-move%s" id="%s" data-level="figures" aria-labelledby="%s-h">' % (wide, fid, fid))
        o.append('<figure class="ks-mitf-fig"><a class="ks-mitf-zoom" href="%s" data-w="%d" data-h="%d"><img src="%s" width="%d" height="%d" alt="%s" loading="%s" decoding="async">'
                 '<span class="ks-mitf-zoom-hint" aria-hidden="true">Full screen</span></a></figure>'
                 % (esc(IMG + f["img"] + ".webp"), f["w"], f["h"], esc(IMG + f["img"] + "-800.webp"), f["w"], f["h"], esc(alt), "eager" if i == 0 else "lazy"))
        o.append('<div class="ks-mitf-text"><p class="ks-mitf-kicker">%s · %d of %d</p><h3 id="%s-h">%s</h3><div class="ks-mitf-desc">'
                 % (esc(d["name"]), i + 1, len(figs), fid, esc(t)))
        if f["caption"]: o.append('<p class="ks-pd-cap">%s</p>' % esc(f["caption"]))
        o.append('<p class="ks-mitf-src">Rulebook page <a href="%s" target="_blank" rel="noopener">Dance-%d</a> <span class="ks-pdf-size">(PDF, %s)</span></p></div></div></article>' % (rb_page(f["pdfPage"]), f["page"], RULEBOOK_PDF_SIZE))
    return "".join(o), figs


def desc_html(d):
    o, ul = [], False
    for p in d["paras"]:
        if p.startswith("• "):
            if not ul: o.append("<ul>"); ul = True
            o.append("<li>%s</li>" % esc(p[2:])); continue
        if ul: o.append("</ul>"); ul = False
        o.append("<h3>%s</h3>" % esc(p[2:]) if p.startswith("§ ") else "<p>%s</p>" % esc(p))
    if ul: o.append("</ul>")
    return "".join(o)


def crumbs(items):
    lis = "".join('<li><a href="%s">%s</a></li>' % (h, esc(n)) for n, h in items[:-1]) + '<li aria-current="page">%s</li>' % esc(items[-1][0])
    return '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol>%s</ol></nav>' % lis


def crumbs_ld(path, items):
    return {"@type": "BreadcrumbList", "@id": SITE + path + "#crumbs", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + (h or path)} for i, (n, h) in enumerate(items)]}


def dance_page(d, i):
    path = "/" + d["slug"]
    lvl = level_label(d)
    prev_d, next_d = (DANCES[i - 1] if i > 0 else None), (DANCES[i + 1] if i + 1 < len(DANCES) else None)
    isu_html, isu = isu_ice_line(d)
    figs_html, figs = figures_html(d)
    tn, td = test_duration(d)
    pages = sorted({d["page"]} | {f["page"] for f in d["figures"]})
    lead = ("%s — %s, %s beats per minute, %s pattern. The official %s, timing and description from the %s U.S. Figure Skating rulebook (pages Dance-%d to Dance-%d)."
            % (d["name"], F(d, "MUSIC RHYTHM"), bpm(d), kind_of_pattern(d).lower(),
               "diagrams, step chart" if any(f["kind"] == "chart" for f in figs) and sum(1 for f in figs if f["kind"] == "diagram") > 1 else
               "diagram, step chart" if any(f["kind"] == "chart" for f in figs) else "diagram",
               SEASON_UI, pages[0], pages[-1]))
    title = "%s — %s Pattern Dance (%s)" % (d["name"], "International" if lvl == "International" else "USFS " + lvl, SEASON_UI)
    items = [("Home", "/"), ("Resources", "/resources"), ("Pattern Dances", HUB), (d["name"], None)]
    o = ['<div class="ks-rules-hub ks-mitf ks-pd" data-rules-hub data-ks-mitf data-ks-section="pd" data-page="pd-%s">' % esc(d["slug"])]
    if len(figs) < 2:   # the phone figure bar (‹ name ›) has nothing to step through on a one-diagram page
        o.insert(0, "<style>.ks-mitf-bar{display:none!important}</style>")
    o.append(crumbs(items))
    o.append('<header class="ks-rules-hero ks-mitf-hero"><span class="ks-src ks-src--usfs" data-short="USFS · %s · %s">U.S. Figure Skating · %s pattern dance · %s</span>'
             % (esc(lvl), SEASON_UI, esc(lvl), SEASON_UI))
    o.append('<h1>%s <span class="ks-mitf-formerly">%s pattern dance · %s</span></h1>' % (esc(d["name"]), esc("International" if lvl == "International" else "USFS " + lvl), esc(kind_of_pattern(d))))
    o.append('<p class="ks-rules-lead">%s</p>' % esc(lead))
    chips = ['<a href="#diagram-lead">Diagrams</a>' if any(f["who"] for f in figs) else '<a href="#diagram">Diagram</a>']
    if any(f["kind"] == "chart" for f in figs): chips.append('<a href="#step-chart">Step chart</a>')
    chips.append('<a href="#description">Description</a>')
    if VIDEO.get(d["slug"]): chips.append('<a href="#video">Video</a>')
    if isu: chips.append('<a href="#isu">ISU %s</a>' % esc(isu["cat"]))
    o.append('<nav class="ks-pd-chips" aria-label="On this page">%s</nav></header>' % "".join(chips))
    o.append('<section class="ks-pd-top" aria-label="Music and timing">%s' % facts(d))
    media = []
    if AUDIO.get(d["slug"]):
        media.append('<figure class="ks-pd-audio"><figcaption>Practice music — %s</figcaption><audio controls preload="none" src="%s"></audio></figure>' % (esc(d["name"]), esc(AUDIO[d["slug"]])))
    if VIDEO.get(d["slug"]):
        # a Squarespace-style wrapper: rules-hub.js liteVideos() turns it into a light thumbnail button; the player loads on click only
        ifr = '<iframe src="https://www.youtube.com/embed/%s" title="%s — pattern dance video"></iframe>' % (VIDEO[d["slug"]], esc(d["name"]))
        media.append('<figure class="ks-pd-video" id="video" style="margin:16px 0 0"><figcaption style="font-size:14px;margin:0 0 6px;color:#555">Video — %s</figcaption><div class="sqs-video-wrapper" data-html="%s"></div></figure>'
                 % (esc(d["name"]), esc(ifr)))
    if media:   # one grid cell: music above the video, next to the facts table on desktop
        o.append('<div class="ks-pd-media">%s</div>' % "".join(media))
    o.append("</section>")
    o.append('<div class="ks-mitf-main"><section class="ks-mitf-level ks-pd-figs" id="figures" aria-labelledby="figures-h"><h2 id="figures-h">%s</h2>%s</section></div>'
             % ("Pattern diagrams and step chart" if len(figs) > 1 else "Pattern diagram", figs_html))
    o.append('<section class="ks-mitf-guide ks-pd-desc" id="description" aria-labelledby="description-h"><h2 id="description-h">Description</h2>%s'
             '<p class="ks-mitf-src">Rulebook pages <a href="%s" target="_blank" rel="noopener">Dance-%d%s</a> · %s <span class="ks-pdf-size">(PDF, %s)</span></p></section>'
             % (desc_html(d), rb_page(d["pdfPage"]), d["page"], "" if len(pages) < 2 else "–Dance-%d" % pages[-1], esc(SOURCE), RULEBOOK_PDF_SIZE))
    o.append(isu_html)
    sc = SC[d["slug"]]
    o.append('<section class="ks-mitf-guide ks-pd-related" id="related" aria-labelledby="related-h"><h2 id="related-h">Related</h2><ul>'
             '<li><a href="%s">Skater’s Choice timing for the %s</a> — tempo, sequence time and maximum overall time in the USFS timing chart %s</li>'
             '<li><a href="%s">Check your %s music tempo</a> — Skater’s Choice music tempo calculator, pattern dance test</li>'
             '<li><a href="%s#timing">Tempo and pattern timing of all %d pattern dances</a></li></ul></section>'
             % (esc(sc["row"]), esc(d["name"]), SEASON_UI, esc(sc["calc"]), esc(d["name"]), HUB, len(DANCES)))
    nav = []
    if prev_d: nav.append('<a class="ks-pd-prev" href="/%s"><small>Previous</small>%s</a>' % (prev_d["slug"], esc(prev_d["name"])))
    nav.append('<a class="ks-pd-all" href="%s"><small>All</small>Pattern dances</a>' % HUB)
    if next_d: nav.append('<a class="ks-pd-next" href="/%s"><small>Next</small>%s</a>' % (next_d["slug"], esc(next_d["name"])))
    o.append('<nav class="ks-pd-pn" aria-label="More pattern dances">%s</nav>' % "".join(nav))
    o.append(cta(short=True))
    o.append(disclaimer(False))
    o.append("</div>")
    desc = ("%s, %s pattern dance: %s, %s beats per minute, %s pattern. Official diagram%s%s, pattern timing and test duration (%s) from the %s USFS rulebook%s."
            % (d["name"], "international" if lvl == "International" else "USFS " + lvl, F(d, "MUSIC RHYTHM"), bpm(d), kind_of_pattern(d).lower(),
               "s" if sum(1 for f in figs if f["kind"] == "diagram") > 1 else "", ", step chart" if any(f["kind"] == "chart" for f in figs) else "",
               ("%s patterns, %s" % (tn, td)) if tn else "", SEASON_UI,
               ("; also an ISU Ice Dance %s pattern dance" % isu["cat"]) if isu else ""))
    desc = desc.replace(" (, ", " (").replace(" ()", "")
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + path + "#page", "url": SITE + path, "name": title, "inLanguage": "en", "description": desc,
         "isBasedOn": {"@type": "CreativeWork", "name": SOURCE, "url": RULEBOOK_PDF, "publisher": {"@type": "Organization", "name": "U.S. Figure Skating"}},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE}, "breadcrumb": {"@id": SITE + path + "#crumbs"},
         "primaryImageOfPage": {"@type": "ImageObject", "url": IMG + figs[0]["img"] + ".webp", "caption": "%s pattern diagram" % d["name"]},
         "about": {"@type": "Thing", "name": "%s (ice dance pattern dance)" % d["name"]}},
        crumbs_ld(path, items)]}
    out = "".join(o) + "\n" + '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")
    seo_title, seo_desc = seo_dance(d, figs, isu)
    return out, {"path": path, "title": title, "seo": (seo_title, seo_desc)}


# ---------------------------------------------------------------- hub
def cta(short=False):
    o = ['<section class="ks-mitf-guide" id="coaching"><h2>Pattern dance coaching</h2>'
         '<p>Krigor Studio prepares skaters for USFS pattern dance tests, solo or with a partner — private lessons and online video review. '
         'Coached by 2-time Olympian Igor Lukanin and World Championship performer Kristina Fraser.</p><p><a class="ks-rules-btn" href="/contact-us">Ask about lessons</a></p>']
    if not short:
        o.append('<h3>Related on Krigor Studio</h3><ul><li><a href="/timing-chart-for-skaters-choice">Skater’s Choice pattern dance timing chart %s</a></li>'
                 '<li><a href="/skaters-choice-music-calculator">Music tempo calculator — Ice Dance competitions and tests</a></li>'
                 '<li><a href="/ice-dance-handbooks/novice-pattern-dances">ISU Ice Dance 2026/27 — Novice pattern dances</a></li>' % SEASON_UI +
                 '<li><a href="https://finder.krigorstudio.com/" rel="noopener">USFS Test Session Finder</a></li>'
                 '<li><a href="/resources">All figure skating resources</a></li></ul>')
    o.append("</section>")
    return "".join(o)


def disclaimer(isu=False):
    return ('<p class="ks-rules-disclaimer">Krigor Studio is not affiliated with U.S. Figure Skating%s. Diagrams, step charts and descriptions are reproduced from %s%s; '
            'the current rulebook and official notifications always prevail.</p>'
            % (" or the ISU" if isu else "", esc(SOURCE), " and the ISU Solo Ice Dance requirements" if isu else ""))


def hub():
    path = HUB
    n = len(DANCES)
    items = [("Home", "/"), ("Resources", "/resources"), ("Pattern Dances", None)]
    o = ['<style>.ks-pd-hub .ks-pd-tnote{font-size:14px;line-height:1.5;color:#3B4244;margin:10px 0 0;max-width:75ch}'
         '.ks-pd-hub .ks-pd-fn{text-decoration:none;font-weight:700;padding:0 2px}'
         # the table sits in the content column next to "On this page": let text columns wrap so all 10 columns fit at desktop width
         '.ks-pd-hub .ks-pd-ttable td:nth-of-type(2),.ks-pd-hub .ks-pd-ttable td:nth-of-type(4),.ks-pd-hub .ks-pd-ttable td:last-child,'
         '.ks-pd-hub .ks-pd-ttable th,.ks-pd-hub .ks-pd-ttable th[scope=row]{white-space:normal}.ks-pd-hub .ks-pd-ttable th[scope=row]{min-width:6.5em}'
         '.ks-pd-hub .ks-pd-ttable td:nth-of-type(2),.ks-pd-hub .ks-pd-ttable td:nth-of-type(4){min-width:7.5em}'
         # "2 patterns" in full for screen readers and the phone cards; on the desktop table the word is clipped to keep the columns narrow
         '@media (min-width:768px){.ks-pd-hub .ks-pd-ttable .ks-pd-u{font-size:0}}</style>',
         '<div class="ks-rules-hub ks-mitf ks-pd ks-pd-hub" data-rules-hub data-ks-section="pd" data-page="pd-hub">', crumbs(items)]
    o.append('<header class="ks-rules-hero ks-mitf-hero"><span class="ks-src ks-src--usfs" data-short="USFS · Ice Dance tests">USFS · Ice Dance tests · Pattern dances %s</span>' % SEASON_UI)
    o.append('<h1>Pattern Dance Descriptions &amp; Charts <span class="ks-mitf-formerly">USFS %s</span></h1>' % SEASON_UI)
    o.append('<p class="ks-rules-lead">All %d pattern dances of the %s U.S. Figure Skating rulebook, from the Preliminary Dutch Waltz to the international dances: '
             'the official diagrams, step charts, tempo, pattern timing and descriptions for pattern dance tests.</p>' % (n, SEASON_UI))
    o.append('<p class="ks-mitf-source"><b>Source:</b> <a href="%s" target="_blank" rel="noopener">%s</a> — Pattern Dance Diagrams, pages Dance-1 to Dance-%d <span class="ks-pdf-size">(PDF, %s)</span>. '
             'Diagrams and descriptions © U.S. Figure Skating. <a href="%s" target="_blank" rel="noopener">Rulebook page on usfigureskating.org</a></p></header>'
             % (rb_page(D["firstPdfPage"]), esc(SOURCE), max(max(f["page"] for f in d["figures"]) for d in DANCES), RULEBOOK_PDF_SIZE, RULEBOOK_URL))
    toc = "".join('<li><a href="#%s">%s</a></li>' % (lv.lower().replace(" ", "-"), esc(lv)) for lv in LEVELS)
    toc += '<li><a href="#timing">Tempo &amp; timing table</a></li><li><a href="#faq">FAQ</a></li><li><a href="#coaching">Coaching</a></li>'
    o.append('<div class="ks-rules-layout"><nav class="ks-rules-toc" aria-label="On this page"><button type="button" class="ks-rules-toc-toggle" aria-expanded="false" hidden>On this page</button>'
             '<p class="ks-rules-toc-title">On this page</p><ol>%s</ol></nav><article class="ks-rules-content">' % toc)
    # placeholder: rules-hub.js redraws it from BRIDGES["/pattern-dance-descriptions-charts"] at the top of the content column
    o.append('<aside class="ks-bridge ks-bridge--hub" aria-label="Ice Dance: which pattern dance page do you need?"></aside>')
    for lv in LEVELS:
        ds = [d for d in DANCES if d["level"] == lv]
        lid = lv.lower().replace(" ", "-")
        o.append('<section class="ks-pd-level" id="%s" aria-labelledby="%s-h"><h2 id="%s-h">%s <span class="ks-mitf-level-sub">%s · %d dances</span></h2><div class="ks-pd-grid">'
                 % (lid, lid, lid, esc(lv), "International pattern dances" if lv == "International" else "Pattern dance test", len(ds)))
        for d in ds:
            f0 = next(f for f in d["figures"] if f["kind"] == "diagram")
            tn, td = test_duration(d)
            o.append('<article class="ks-pd-card"><a href="/%s"><img src="%s" width="%d" height="%d" alt="%s pattern diagram" loading="lazy" decoding="async">'
                     '<h3>%s</h3><p>%s · %d bpm · %s%s</p></a></article>'
                     % (d["slug"], esc(IMG + f0["img"] + "-800.webp"), 800, round(f0["h"] * 800 / f0["w"]), esc(d["name"]), esc(d["name"]),
                        esc(F(d, "MUSIC RHYTHM")), bpm(d), esc(kind_of_pattern(d).lower()), (" · test %s patterns, %s" % (tn, td)) if tn else ""))
        o.append("</div></section>")
    # timing table
    rows, notes = [], []
    for d in DANCES:
        t = timing(d); tn, td = test_duration(d)
        # a long rule after "N beats, X seconds" (Finnstep) goes under the table, word for word, so the column stays narrow
        mi = re.match(r"(\d+ beats, [\d.]+ seconds)\s+(\S.*)$", F(d, "ISU MUSIC INTRODUCTION"), re.S)
        intro = esc(F(d, "ISU MUSIC INTRODUCTION"))
        if mi:
            notes.append((d, mi.group(2)))
            intro = esc(mi.group(1)) + ' <a class="ks-pd-fn" href="#timing-note-%s" aria-label="Note">*</a>' % d["slug"]
        rows.append("<tr><th scope=\"row\"><a href=\"/%s\">%s</a></th><td>%s</td><td>%s</td><td>%s</td><td>%s</td>%s<td>%s</td></tr>"
                    % (d["slug"], esc(d["name"]), esc(d["level"]), esc(F(d, "MUSIC RHYTHM")), bpm(d), intro,
                       "".join("<td>%s</td>" % esc(t.get(k, "—")) for k in "1234"), esc(("%s = %s" % (tn, td)) if tn else "—")))
    o.append('<section class="ks-pd-timing" id="timing" aria-labelledby="timing-h"><h2 id="timing-h">Tempo and pattern timing of all %d dances</h2>'
             '<p>Timing with ISU music, as printed on each dance page of the rulebook. For Skater’s Choice music, U.S. Figure Skating publishes a separate '
             '<a href="/timing-chart-for-skaters-choice">timing chart</a>; our <a href="/skaters-choice-music-calculator">music tempo calculator</a> uses it.</p>'
             '<div class="ks-rules-table-wrap"><table class="ks-rules-table ks-pd-ttable"><tr><th scope="col">Dance</th><th scope="col">Test</th><th scope="col">Rhythm</th><th scope="col">Tempo (bpm)</th>'
             '<th scope="col">ISU music intro</th><th scope="col">1 pattern</th><th scope="col">2<span class="ks-pd-u"> patterns</span></th><th scope="col">3<span class="ks-pd-u"> patterns</span></th><th scope="col">4<span class="ks-pd-u"> patterns</span></th><th scope="col">Test (patterns = time)</th></tr>%s</table></div>'
             '<p class="ks-rules-scroll-hint" aria-hidden="true">Scroll →</p>%s</section>' % (n, "".join(rows),
             "".join('<p class="ks-pd-tnote" id="timing-note-%s"><b>* %s, ISU music introduction:</b> %s</p>' % (d["slug"], esc(d["name"]), esc(x)) for d, x in notes)))
    fq = [("What is the difference between a set and an optional pattern dance?",
           "In a set pattern dance the steps follow a fixed pattern on the ice, as drawn in the rulebook diagram. In an optional pattern dance the skaters choose where on the ice to place the pattern, within the rules for that dance. Each dance page shows which it is, as printed in the rulebook."),
          ("Can pattern dance tests be skated solo?",
           "Yes. U.S. Figure Skating pattern dance tests can be taken solo or with a partner. Where the rulebook says which steps a solo skater tests, the dance page shows it under “Solo test”."),
          ("Why do some dances have a lead and a follow diagram?",
           "When the partners skate different steps, the rulebook prints one pattern diagram for the lead partner and one for the follow partner; the step chart lists both side by side."),
          ("Are these the rules for Solo Dance Series competitions?",
           "No. This page follows the pattern dance diagrams and descriptions of the U.S. Figure Skating rulebook (Ice Dance tests). The Solo Dance Series has its own handbook, Key Points and timing — see our USFS Solo Dance Series 2027 section."),
          ("How current is this page?",
           "It follows the %s U.S. Figure Skating rulebook, including the corrections published through October 15, 2026 (Golden Waltz timing). We check the rulebook every week for new editions and corrections." % SEASON_UI)]
    o.append('<section class="ks-mitf-guide ks-mitf-faq" id="faq"><h2>Frequently asked questions</h2>%s</section>'
             % "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in fq))
    o.append(cta()); o.append("</article></div>"); o.append(disclaimer(False)); o.append("</div>")
    title = "Pattern Dance Descriptions & Charts — USFS %s" % SEASON_UI
    desc = ("All %d USFS pattern dances for %s with official diagrams, step charts, tempo, pattern timing and descriptions, Preliminary to International, for U.S. Figure Skating pattern dance tests." % (n, SEASON_UI))
    itemlist = [{"@type": "ListItem", "position": i + 1, "url": SITE + "/" + d["slug"], "name": d["name"]} for i, d in enumerate(DANCES)]
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + path + "#page", "url": SITE + path, "name": title, "inLanguage": "en", "description": desc,
         "isBasedOn": {"@type": "CreativeWork", "name": SOURCE, "url": RULEBOOK_PDF}, "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE},
         "breadcrumb": {"@id": SITE + path + "#crumbs"}, "mainEntity": {"@type": "ItemList", "numberOfItems": n, "itemListElement": itemlist}},
        crumbs_ld(path, items),
        {"@type": "FAQPage", "@id": SITE + path + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fq]}]}
    out = "".join(o) + "\n" + '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")
    seo = ("Pattern Dance Descriptions & Charts — All USFS Dances %s" % SEASON_UI,
           "All %d USFS pattern dances for %s, Preliminary to International: official diagrams, step charts, tempo and pattern timing in one table." % (n, SEASON_UI))
    assert len(seo[1]) <= SEO_MAX
    return out, {"path": path, "title": title, "seo": seo}


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "dist", "dances"), exist_ok=True)
    out, meta = hub()
    open(os.path.join(HERE, "dist", "hub.html"), "w").write(out)
    seo = {HUB: meta["seo"]}
    print("hub.html", len(out), "|", meta["seo"][0])
    for i, d in enumerate(DANCES):
        out, meta = dance_page(d, i)
        open(os.path.join(HERE, "dist", "dances", d["slug"] + ".html"), "w").write(out)
        seo[meta["path"]] = meta["seo"]
    json.dump(seo, open(os.path.join(HERE, "dist", "seo.json"), "w"), ensure_ascii=False, indent=1)
    sizes = [os.path.getsize(os.path.join(HERE, "dist", "dances", d["slug"] + ".html")) for d in DANCES]
    print("dance pages:", len(DANCES), "| size min/max KB: %d/%d" % (min(sizes) // 1024, max(sizes) // 1024), "| ISU blocks:", sum(1 for d in DANCES if d["slug"] in ISU_SEC))
