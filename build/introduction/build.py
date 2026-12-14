#!/usr/bin/env python3
"""Introduction to Figure Skating — a short guide to the U.S. Figure Skating disciplines and test ladders (2026–27).

Owner decisions (14 Dec 2026): rewrite the old 2020 text against the 2026–27 U.S. Figure Skating Rulebook
(every rule fact carries its rule number and PDF page); cover every discipline briefly, Ice Dance and Solo Dance in detail.
Output: dist/body.html (Squarespace Code Block for /introduction-to-figure-skating) and dist/seo.json.
Facts used (checked in the PDF text, rulebook 2026–27, PDF page in brackets):
  MR 40.00 [44] Learn to Skate USA · 3400/3500 [133] Showcase / Theatre On Ice · 4003 [137] waiting periods incl. figure tests
  4104 [138] virtual testing, not figure tests · 5011/5012 [151] skating skills tests · 6211/6212 [165] singles tests
  7211/7212 [182] pair tests · 8210 [203] four pattern dance tracks · 8211 [204] partnered pattern dance tests
  8214 [205] solo pattern dance track tests · 8311 [211] partnered free dance tests · 8361 [216] solo free dance tests
"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.krigorstudio.com"
PATH = "/introduction-to-figure-skating"
RB = "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/8/13/2026-27_Rulebook.pdf"
RB_NAME = "2026–27 U.S. Figure Skating Rulebook"
HERO = ("https://images.squarespace-cdn.com/content/v1/5682b3d42399a3aa8df0833d/1616320339717-2OKHMWGJ71QY59DRFYR1/"
        "Turin+Winter+Olimpic+Games+2006+-+Kristen+Fraser+%40+Igor+Lukanin+-+Krigor+Dance+%2811%29.jpg")
esc = lambda s: html.escape(s, quote=True)


def R(rule, page):
    """rule reference with a link to the PDF page"""
    return '<a class="ks-intro-rule" href="%s#page=%d" rel="noopener">rule %s, p. %d</a>' % (RB, page, rule, page)


# test ladder: discipline, standard tests (as named in the rule), adult tests, rule ref, our page
LADDER = [
    ("Skating Skills (formerly Moves in the Field)",
     "Pre-preliminary · Preliminary · Pre-bronze · Bronze · Pre-silver · Silver · Pre-gold · Gold",
     "Eight adult classes", ("5011–5012", 151), ("Skating Skills diagrams", "/moves-in-the-field-diagrams")),
    ("Singles",
     "Pre-preliminary · Preliminary · Pre-bronze · Bronze · Pre-silver · Silver · Pre-gold · Gold",
     "Adult pre-bronze · bronze · silver · gold · intermediate · novice · junior · senior", ("6211–6212", 165), None),
    ("Pairs",
     "Bronze · Pre-silver · Silver · Pre-gold · Gold",
     "Adult bronze · silver · gold", ("7211–7212", 182), None),
    ("Pattern dance — partnered (lead or follow)",
     "Preliminary · Pre-bronze · Bronze · Pre-silver · Silver · Pre-gold · Gold · International",
     "Adult classes for 21+ and 50+", ("8210–8212", 203), ("Pattern dance descriptions & charts", "/pattern-dance-descriptions-charts")),
    ("Pattern dance — solo (lead or follow)",
     "Preliminary · Pre-bronze · Bronze · Pre-silver · Silver · Pre-gold · Gold · International",
     "Adult classes for 21+ and 50+", ("8210, 8214", 205), ("Pattern dance descriptions & charts", "/pattern-dance-descriptions-charts")),
    ("Free dance — partnered",
     "Bronze · Pre-silver · Silver · Pre-gold · Gold",
     "Adult pre-bronze · bronze · silver · gold", ("8311–8312", 211), None),
    ("Free dance — solo",
     "Bronze · Pre-silver · Silver · Pre-gold · Gold",
     "Five adult classes", ("8361–8362", 216), None),
]

SECTIONS = []   # (id, title, html)


def S(sid, title, body):
    SECTIONS.append((sid, title, body))


S("start", "Getting started", (
    "<p>Most skaters start in a group class. In the United States the national learn-to-skate program is "
    "<b>Learn to Skate USA</b>: its role, in the words of the rulebook, is the development of basic skills skating, and every "
    "Learn to Skate USA program registers with U.S. Figure Skating (%s). After group classes many skaters join a club and "
    "continue with a coach in private lessons.</p>"
    "<p>Progress is measured by <b>tests</b>. A test is skated in front of U.S. Figure Skating judges at a test session; "
    "a club may also hold virtual test sessions judged by video for skating skills, singles, pairs, pattern dance and free dance tests — but not figure tests (%s). "
    "Tests define the levels skaters compete at, and each discipline has its own ladder — see the table below. "
    "Use our <a href=\"https://finder.krigorstudio.com/\" rel=\"noopener\">USFS Test Session Finder</a> to find a session near you.</p>"
) % (R("MR 40.00", 44), R("4104", 138)))

rows = "".join(
    '<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
    % (esc(d), esc(std), esc(ad), R(r[0], r[1]), ('<a href="%s">%s</a>' % (pg[1], esc(pg[0]))) if pg else "—")
    for d, std, ad, r, pg in LADDER)
S("tests", "The test ladders, 2026–27", (
    "<p>Tests in each column are taken in order, from left to right. Names are as printed in the rulebook.</p>"
    '<div class="ks-rules-table-wrap"><table class="ks-rules-table ks-intro-ladder"><tr><th scope="col">Discipline</th>'
    '<th scope="col">Standard tests</th><th scope="col">Adult tests</th><th scope="col">Rulebook</th><th scope="col">On Krigor Studio</th></tr>%s</table></div>'
    '<p class="ks-rules-ednote" role="note"><b>Krigor Studio note:</b> rule 7211 says the standard pair tests are “divided into six classes”, '
    "but its table lists five (bronze to gold). We show the five tests as listed.</p>"
    "<p>Prerequisites link the ladders: a standard singles test needs the skating skills test of the same level (%s), "
    "a pair test needs a skating skills test (%s), and a free dance test needs a pattern dance test (%s, %s).</p>"
) % (rows, R("6211", 165), R("7211", 182), R("8311", 211), R("8361", 216)))

S("ice-dance", "Ice Dance", (
    "<p>Ice dance is about edges, flow, rhythm and the way two skaters move together to music. "
    "Tests come in two kinds: <b>pattern dances</b>, where every step follows the official diagram, and <b>free dances</b>, "
    "programs the couple choreographs within the requirements for the level.</p>"
    "<p>U.S. Figure Skating offers four separate tracks of pattern dance tests: follow partnered, lead partnered, follow solo and lead solo. "
    "The lead and follow partnered tracks are separate series of tests, and either partnered track satisfies the pattern dance test "
    "requirements for partnered dance competition from pre-juvenile up to senior (%s).</p>"
    '<ul class="ks-intro-links"><li><a href="/pattern-dance-descriptions-charts">Pattern dance descriptions &amp; charts — all 34 dances, 2026–27</a></li>'
    '<li><a href="/timing-chart-for-skaters-choice">Skater’s Choice timing chart 2026–27</a> and the '
    '<a href="/skaters-choice-music-calculator">music tempo calculator</a></li>'
    '<li><a href="/ice-dance-handbooks">ISU Ice Dance handbooks 2026/27</a> — international rules for couples</li></ul>'
) % R("8210", 203))

S("solo-dance", "Solo Dance", (
    "<p>In solo dance one skater performs the dances alone. The solo pattern dance tests are their own series, not related to the partnered "
    "tests; they meet the requirements for solo dance events at nonqualifying competitions and adult solo dance events, "
    "but not for partnered dance competitions (%s). Solo free dance tests run from bronze to gold (%s).</p>"
    '<ul class="ks-intro-links"><li><a href="/usfs-solo-dance">USFS Solo Dance Series 2027</a> — levels, pattern dances, Key Points, deductions</li>'
    '<li><a href="/solo-ice-dance-rules">ISU Solo Ice Dance rules 2026/27</a> — international requirements by category</li>'
    '<li><a href="/usfs-solo-dance/music-calculator">Music tempo calculator — Solo Dance Series 2027</a></li></ul>'
) % (R("8210", 203), R("8361", 216)))

S("skating-skills", "Skating Skills", (
    "<p>Skating Skills — formerly called Moves in the Field — is the technical ladder of stroking, edges, turns and power. "
    "It has eight standard tests from pre-preliminary to gold (%s), and a skating skills test is the prerequisite for the "
    "singles and pair tests of the same level. See every pattern on our <a href=\"/moves-in-the-field-diagrams\">Skating Skills diagrams</a> "
    "page and the <a href=\"/adaptive-skating-moves-in-the-field\">adaptive skating skills</a> page.</p>"
) % R("5011", 151))

S("singles", "Singles", (
    "<p>Singles is the discipline most spectators know: one skater, programs with jumps, spins and step sequences. "
    "There are eight standard singles tests from pre-preliminary to gold, taken in order, each after the skating skills test "
    "of the same level, and eight adult singles tests for skaters 21 and older (%s).</p>"
) % R("6211–6212", 165))

S("pairs", "Pairs", (
    "<p>In pairs two skaters perform together, adding lifts, throws and pair spins to jumps and spins. "
    "The standard pair tests run from bronze to gold; the adult pair tests are bronze, silver and gold, for skaters 21 and older (%s).</p>"
) % R("7211–7212", 182))

S("synchro", "Synchronized Skating", (
    "<p>Synchronized skating is a team discipline: many skaters perform together in formations, blocks, lines and circles. "
    "U.S. Figure Skating runs sectional and national synchronized championships (%s).</p>"
) % R("2800", 122))

S("showcase", "Showcase and Theatre On Ice", (
    "<p>Showcase events focus on performance and storytelling rather than technical difficulty; Theatre On Ice is "
    "skated by teams. Both are run under separate guidelines posted on usfigureskating.org (%s).</p>"
) % R("3400–3500", 133))

S("figures", "Figures", (
    "<p>Figures — tracing circles such as the famous figure eight — gave the sport its name. "
    "Figure tests are still in the rulebook, for example in the rules on waiting periods (%s); "
    "they cannot be taken at virtual test sessions (%s).</p>"
) % (R("4003", 137), R("4104", 138)))

FAQ = [
    ("Which test should a new skater take first?",
     "Usually the pre-preliminary skating skills test, then pre-preliminary singles; dancers start with the preliminary pattern dance test, which has no prerequisite (rules 5011, 6211, 8211)."),
    ("Can I take dance tests without a partner?",
     "Yes. The solo pattern dance tracks and the solo free dance tests are taken alone (rules 8210, 8214, 8361). For partnered tests the partner may be chosen regardless of his or her own dance tests (rule 8222)."),
    ("Are there tests for adults?",
     "Yes. Skating skills, singles, pairs, pattern dance and free dance all have adult tests (rules 5012, 6212, 7212, 8212, 8312). Adult singles, pair and free dance tests are for skaters 21 and older; dance tests also have adult 50+ passing averages."),
    ("Where are the full rules?",
     "In the 2026–27 U.S. Figure Skating Rulebook; every rule number on this page links to its page in the official PDF."),
]

CTA = ('<section class="ks-mitf-guide" id="coaching"><h2>Lessons at Krigor Studio</h2>'
       "<p>Krigor Studio teaches ice dance, solo dance and skating skills, from first lessons to international competition — in Montclair, NJ "
       "and online. Coached by 2-time Olympian Igor Lukanin and World Championship performer Kristina Fraser.</p>"
       '<p><a class="ks-rules-btn" href="/contact-us">Ask about lessons</a></p></section>')


def build():
    items = [("Home", "/"), ("Resources", "/resources"), ("Introduction to Figure Skating", None)]
    crumbs = ('<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol>%s<li aria-current="page">%s</li></ol></nav>'
              % ("".join('<li><a href="%s">%s</a></li>' % (h, esc(n)) for n, h in items[:-1]), esc(items[-1][0])))
    css = ("<style>.ks-intro .ks-intro-hero{margin:20px 0 4px;border-radius:12px;overflow:hidden;aspect-ratio:3/2;max-height:420px}"
           ".ks-intro .ks-intro-hero img{width:100%;height:100%;object-fit:cover;display:block}"
           ".ks-intro .ks-intro-hero figcaption{font-size:13px;color:#555;margin-top:6px}"
           ".ks-intro .ks-intro-rule{white-space:nowrap}"
           ".ks-intro .ks-intro-links{padding-left:1.2em}.ks-intro .ks-intro-links li{margin:4px 0}"
           ".ks-intro .ks-intro-ladder th,.ks-intro .ks-intro-ladder td{white-space:normal}"
           ".ks-intro .ks-intro-ladder td:nth-of-type(1){min-width:14em}"
           # sections full column width so the ladder table fits; prose keeps a readable measure
           ".ks-intro .ks-mitf-guide{max-width:none}.ks-intro .ks-mitf-guide>p,.ks-intro .ks-mitf-guide>ul,"
           ".ks-intro .ks-mitf-guide>h2,.ks-intro .ks-mitf-guide>details{max-width:75ch}</style>")
    toc = "".join('<li><a href="#%s">%s</a></li>' % (sid, esc(t)) for sid, t, _ in SECTIONS)
    toc += '<li><a href="#faq">FAQ</a></li><li><a href="#coaching">Lessons</a></li>'
    o = [css, '<div class="ks-rules-hub ks-mitf ks-intro" data-rules-hub data-ks-section="intro" data-page="intro">', crumbs]
    o.append('<header class="ks-rules-hero ks-mitf-hero"><span class="ks-src ks-src--usfs" data-short="USFS · 2026–27">Krigor Studio guide · U.S. Figure Skating 2026–27</span>'
             "<h1>Introduction to Figure Skating</h1>"
             '<p class="ks-rules-lead">How figure skating is organized in the United States: the disciplines, how tests and levels work, and where '
             "each test ladder starts — checked against the %s, with a link to every rule.</p>"
             '<figure class="ks-intro-hero"><img src="%s?format=1500w" width="1024" height="681" alt="Igor Lukanin and his partner in the ice dance at the Turin 2006 Olympic Winter Games" decoding="async"></figure>'
             '<p class="ks-mitf-source"><b>Source:</b> <a href="%s" rel="noopener">The %s</a>. Text by Krigor Studio; rule quotations and test names as printed.</p></header>'
             % (esc(RB_NAME), esc(HERO), RB, esc(RB_NAME)))
    o.append('<div class="ks-rules-layout"><nav class="ks-rules-toc" aria-label="On this page"><button type="button" class="ks-rules-toc-toggle" aria-expanded="false" hidden>On this page</button>'
             '<p class="ks-rules-toc-title">On this page</p><ol>%s</ol></nav><article class="ks-rules-content">' % toc)
    o.append('<aside class="ks-bridge ks-bridge--hub" aria-label="Rules and tools for the 2026/27 season"></aside>')
    for sid, t, body in SECTIONS:
        o.append('<section class="ks-mitf-guide" id="%s" aria-labelledby="%s-h"><h2 id="%s-h">%s</h2>%s</section>' % (sid, sid, sid, esc(t), body))
    o.append('<section class="ks-mitf-guide ks-mitf-faq" id="faq"><h2>Frequently asked questions</h2>%s</section>'
             % "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ))
    o.append(CTA)
    o.append("</article></div>")
    o.append('<p class="ks-rules-disclaimer">Krigor Studio is not affiliated with U.S. Figure Skating. This guide summarizes the %s; '
             "the current rulebook and official notifications always prevail.</p></div>" % esc(RB_NAME))
    title = "Introduction to Figure Skating — Disciplines, Tests & Levels (USFS 2026–27)"
    desc = ("How figure skating works in the U.S.: ice dance, solo dance, skating skills, singles, pairs, synchro, showcase and figures — "
            "with every 2026–27 test ladder and a link to each rule.")
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": SITE + PATH + "#page", "url": SITE + PATH, "headline": "Introduction to Figure Skating", "name": title,
         "description": desc, "inLanguage": "en", "image": HERO,
         "isBasedOn": {"@type": "CreativeWork", "name": "The " + RB_NAME, "url": RB},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE}, "breadcrumb": {"@id": SITE + PATH + "#crumbs"}},
        {"@type": "BreadcrumbList", "@id": SITE + PATH + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + (h or PATH)} for i, (n, h) in enumerate(items)]},
        {"@type": "FAQPage", "@id": SITE + PATH + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    out = "".join(o) + "\n" + '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    open(os.path.join(HERE, "dist", "body.html"), "w").write(out)
    json.dump({PATH: [title, desc]}, open(os.path.join(HERE, "dist", "seo.json"), "w"), ensure_ascii=False, indent=1)
    print("body.html", len(out), "| sections", len(SECTIONS), "|", title)


if __name__ == "__main__":
    build()
