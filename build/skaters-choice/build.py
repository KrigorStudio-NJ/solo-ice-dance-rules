"""Skater's Choice Pattern Dance Timing Chart 2026-27 -> dist/body.html (Code Block for /timing-chart-for-skaters-choice).

Source: data/skaters-choice/2026-27.json (transcribed from the USFS PDF v2.0, Final, October 30, 2026; checked by verify.py).
The chart is one USFS document for both disciplines (Ice Dance and Solo Dance), so the page links only to the
official source — no bridges to discipline-specific tools.
Usage: python3 build/skaters-choice/build.py
"""
import html
import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA = json.load(open(os.path.join(ROOT, "data", "skaters-choice", "2026-27.json"), encoding="utf-8"))
SRC = DATA["source"]
URL = "https://krigorstudio.com/timing-chart-for-skaters-choice"
OUT = os.path.join(os.path.dirname(__file__), "dist")

# Display names (the PDF prints names in capitals)
NAME = {"CHA CHA": "Cha Cha", "CHA CHA CONGELADO": "Cha Cha Congelado", "TEA-TIME FOXTROT": "Tea-Time Foxtrot",
        "WILLOW WALTZ (U.S.)": "Willow Waltz (U.S.)"}
# Previous table on this page (data/skaters-choice/previous-page-2026-12-12.txt), only rows that changed
CHANGED = [
    ("AUSTRIAN WALTZ", "Maximum overall time 2:05", "2:20"),
    ("CHA CHA", "Maximum overall time 1:40", "1:30 (3 sequences)"),
    ("EUROPEAN WALTZ", "Sequence time 0:23.6 – 0:24.4", "0:23.4 – 0:24.6"),
    ("HICKORY HOEDOWN", "Maximum overall time 1:50", "1:40 (3 sequences)"),
    ("KILIAN", "6 sequences, 1:30", "4 sequences, 1:25"),
    ("MIDNIGHT BLUES", "Maximum overall time 2:05", "2:15 (2 sequences)"),
    ("QUICKSTEP", "4 sequences, 1:35", "3 sequences, 1:20"),
    ("ROCKER FOXTROT", "Maximum overall time 1:45", "1:35 (4 sequences)"),
    ("TEA-TIME FOXTROT", "1 sequence, 1:30", "2 sequences, 2:30"),
    ("WESTMINSTER WALTZ", "Maximum sequence time 0:29.5, overall 1:35", "0:29.4, overall 1:45"),
    ("WILLOW WALTZ (U.S.)", "Maximum overall time 1:50", "1:45 (3 sequences)"),
    ("YANKEE POLKA", "Maximum overall time 1:40", "1:30"),
]

e = html.escape


def name(d):
    return NAME.get(d, d.title())


def slug(d):
    return "sc-" + "".join(c if c.isalnum() else "-" for c in d.lower()).strip("-").replace("--", "-")


def t(s):
    """':24.0' -> '0:24.0' (same value, site-wide time format)."""
    return "0" + s if s.startswith(":") else s


def chart_rows():
    out = []
    for r in DATA["dances"]:
        ov = r["overall"]
        seq = " or ".join(str(o["sequences"]) for o in ov)
        if len(ov) == 1:
            over = e(ov[0]["max_overall"])
        else:
            over = "<br>".join("%d seq.: %s" % (o["sequences"], e(o["max_overall"])) for o in ov)
        cells = [
            ("Sequences", seq),
            ("Beats per sequence", str(r["beats_per_seq"])),
            ("Tempo (BPM)", str(r["bpm"])),
            ("Measures per sequence", "%d of %d beats" % (r["measures"], r["beats_per_measure"])),
            ("Sequence time", "%s – %s" % (t(r["min_seq"]), t(r["max_seq"]))),
            ("Maximum overall time", over),
        ]
        out.append('<tr id="%s"><th scope="row">%s</th>%s</tr>' % (
            slug(r["dance"]), e(name(r["dance"])),
            "".join('<td data-label="%s">%s</td>' % (e(k), v) for k, v in cells)))
    return "".join(out)


def build():
    n = len(DATA["dances"])
    pdf = e(SRC["pdf"])
    head = (
        '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li>'
        '<li><a href="/resources">Resources</a></li><li aria-current="page">Skater’s Choice Timing Chart</li></ol></nav>'
        '<header class="ks-rules-hero">'
        '<span class="ks-src ks-src--usfs" data-short="USFS · Skater’s Choice · 2026–27">'
        'U.S. Figure Skating · Skater’s Choice timing chart · 2026–27</span>'
        '<h1>Skater’s Choice Pattern Dance Timing Chart 2026–27</h1>'
        '<p class="ks-rules-lead">Tempo, beats, sequence time and maximum overall time for all %d pattern dances in the '
        'U.S. Figure Skating Skater’s Choice Pattern Dance Timing Chart — version %s, final, October 30, 2026. '
        'Use it to check that your pattern dance music has the right tempo and length.</p>'
        '<p class="ks-mitf-source"><b>Source:</b> <a href="%s" target="_blank" rel="noopener">2026–2027 Skater’s Choice '
        'Pattern Dance Timing Chart (PDF, 2 pages)</a>, published on the '
        '<a href="%s" target="_blank" rel="noopener">USFS Ice Dance &amp; Solo Dance rules and resources page</a>. '
        'One chart for both disciplines.</p>'
        '</header>') % (n, e(SRC["version"]), pdf, e(SRC["page"]))

    note = ('<p class="ks-note ks-note--rule" id="sc-note"><strong>USFS note:</strong> for Juvenile – Novice qualifying '
            'partnered dance specifications, “please refer to the referee timing marks on the domestic key point diagrams”.</p>')

    chart = (
        '<section class="ks-rules-section" id="sc-chart"><h2 class="ks-rules-h">Timing chart<a class="ks-rules-anchor" '
        'href="#sc-chart" aria-label="Link to this section">#</a></h2>'
        + note +
        '<div class="ks-rules-table-block" id="sc-chart-b1"><div class="ks-rules-table-wrap">'
        '<table class="ks-rules-table ks-rules-table--cards"><caption>All %d dances, A–Z. Where the chart lists fewer '
        'sequences, each number of sequences has its own maximum overall time.</caption>'
        '<tr class="ks-rules-thead-row"><th scope="col">Dance</th><th scope="col">Sequences</th>'
        '<th scope="col">Beats per sequence</th><th scope="col">Tempo (BPM)</th><th scope="col">Measures per sequence</th>'
        '<th scope="col">Sequence time</th><th scope="col">Maximum overall time</th></tr>%s</table></div>'
        '<span class="ks-rules-meta"><a class="ks-rules-page" href="%s#page=1" target="_blank" rel="noopener">pp.&nbsp;1–2</a></span></div>'
        '<p class="ks-note ks-note--warn" id="sc-austrian"><strong>Check:</strong> Austrian Waltz — the chart gives '
        '<strong>147</strong> beats per sequence but 24 measures of 6 beats (= 144). The sequence-time window '
        '0:48.2 – 0:49.8 fits 147 beats at 180 BPM (0:49.0). Values are shown as printed.</p>'
        '</section>') % (n, chart_rows(), pdf)

    howto = (
        '<section class="ks-rules-section" id="sc-timing"><h2 class="ks-rules-h">How the referee checks the tempo'
        '<a class="ks-rules-anchor" href="#sc-timing" aria-label="Link to this section">#</a></h2>'
        '<ol class="ks-rules-steps">'
        '<li>Take the number of measures per sequence and the allowed sequence-time window from the chart or the Key Point diagram.</li>'
        '<li>Start the stopwatch on beat one of a measure, count the measures of one sequence and stop on beat one of the next measure '
        '(for 4 measures of 4 beats: 1-2-3-4, 2-2-3-4, 3-2-3-4, 4-2-3-4, then stop on “5”).</li>'
        '<li>Compare the time with the window. Time the first sequence, so the check can be repeated if the timing seems off.</li>'
        '<li>If the timing is very close, the benefit goes to the athlete(s). The event referee may give a coach BPM feedback.</li>'
        '</ol><span class="ks-rules-meta"><a class="ks-rules-page" href="%s#page=2" target="_blank" rel="noopener">p.&nbsp;2</a></span>'
        '<p class="ks-note ks-note--studio" id="sc-timing-n"><span class="ks-studio-tag">Krigor Studio</span> Summary of the '
        '“BPM timing procedure” printed under the chart; the PDF prevails.</p></section>') % pdf

    rows = "".join('<tr><th scope="row">%s</th><td data-label="Previous page">%s</td><td data-label="Chart v2.0 (Oct 30, 2026)">%s</td></tr>'
                   % (e(name(d)), e(a), e(b)) for d, a, b in CHANGED)
    changes = (
        '<section class="ks-rules-section" id="sc-changes"><h2 class="ks-rules-h">What changed on this page'
        '<a class="ks-rules-anchor" href="#sc-changes" aria-label="Link to this section">#</a></h2>'
        '<p>On December 12, 2026 this page moved to the 2026–27 chart. Compared with our previous table:</p>'
        '<ul class="ks-rules-list"><li><b>Golden Waltz</b> added (186 BPM, 2 sequences, 2:25).</li>'
        '<li>Every dance with more than one sequence now also shows the maximum time for fewer sequences, as in the chart.</li>'
        '<li>Measures are given the way the chart counts them (for example 16 measures of 6 beats instead of 32 of 3); '
        'the tempo and beats are unchanged.</li>'
        '<li>The old line “Not to be used for Senior RD. Refer to ISU Communication 2393.” is removed — it is not in the 2026–27 chart.</li></ul>'
        '<div class="ks-rules-table-block" id="sc-changes-b1"><div class="ks-rules-table-wrap"><table class="ks-rules-table ks-rules-table--cards">'
        '<caption>Values that changed</caption><tr class="ks-rules-thead-row"><th scope="col">Dance</th>'
        '<th scope="col">Previous page</th><th scope="col">Chart v2.0 (Oct 30, 2026)</th></tr>%s</table></div></div></section>') % rows

    foot = (
        '<div class="ks-prov"><p class="ks-prov-stamp"><span class="ks-prov-ico" aria-hidden="true">✓</span><span>'
        'Checked against the official U.S. Figure Skating PDF <b>2026–2027 Skater’s Choice Pattern Dance Timing Chart %s</b> '
        '(October 30, 2026) on December 12, 2026.</span></p></div>'
        '<p class="ks-mitf-source">Unofficial reference by Krigor Studio. The USFS PDF always prevails. '
        'Krigor Studio is not affiliated with or endorsed by U.S. Figure Skating.</p>') % e(SRC["version"])

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TechArticle", "headline": "Skater’s Choice Pattern Dance Timing Chart 2026–27", "url": URL, "inLanguage": "en",
         "description": "Tempo, beats, sequence time and maximum overall time for all %d dances of the USFS Skater’s Choice "
                        "Pattern Dance Timing Chart 2026–27 (v2.0, October 30, 2026)." % n,
         "dateModified": SRC["checked"], "isBasedOn": SRC["pdf"],
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": "https://krigorstudio.com/"},
         "about": ["Ice dance", "Solo ice dance", "Pattern dance", "Figure skating music tempo"]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://krigorstudio.com/"},
            {"@type": "ListItem", "position": 2, "name": "Resources", "item": "https://krigorstudio.com/resources"},
            {"@type": "ListItem", "position": 3, "name": "Skater’s Choice Timing Chart", "item": URL}]}]}

    body = ('<div class="ks-rules-hub ks-mitf" data-rules-hub data-ks-section="skaters-choice" data-page="skaters-choice">'
            + head + '<article class="ks-rules-content">' + chart + howto + changes + "</article>" + foot + "</div>\n"
            '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n")
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "body.html"), "w", encoding="utf-8").write(body)
    seo = {"slug": "timing-chart-for-skaters-choice",
           "seo_title": "Skater’s Choice Timing Chart 2026–27 (USFS) — Tempo & Sequence Times",
           "seo_description": "USFS Skater’s Choice pattern dance timing chart 2026–27 (v2.0, Oct 30, 2026): tempo, beats, "
                              "sequence time and maximum overall time for all %d dances, checked against the official PDF." % n}
    json.dump(seo, open(os.path.join(OUT, "seo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("body.html", len(body), "dances", n)


if __name__ == "__main__":
    build()
