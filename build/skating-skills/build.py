#!/usr/bin/env python3
"""Krigor Studio — USFS Skating Skills (formerly Moves in the Field) pages, built from the rulebook extraction.

Input : data/skating-skills/<season>.json  (tools/ss_extract.py: diagram pages SS-3…; tests from rules 5101–5124)
Output: dist/skating-skills.html  → /moves-in-the-field-diagrams        (standard 5101–5108 + adult 5111–5114)
        dist/adaptive.html        → /adaptive-skating-moves-in-the-field (adaptive 5121–5124)
Every rule text on the pages (descriptions, focus, expectations, element names, totals, times) is copied from the JSON,
which is copied from the rulebook; verify.py re-checks the built HTML against the rulebook text before publishing.
Run: python3 build.py [season]"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SEASON = sys.argv[1] if len(sys.argv) > 1 else "2026-27"
SEASON_UI = SEASON.replace("-", "–")
ASSET_COMMIT = "fd3f0ec63e51a84f0a3b1becedfcc8721173f2b3"   # commit that holds assets/ss/<season>/
IMG = "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@%s/assets/ss/%s/" % (ASSET_COMMIT, SEASON)
RULEBOOK_URL = "https://usfigureskating.org/sports/2025/8/9/rulebook-bylaws.aspx"
SITE = "https://www.krigorstudio.com"
esc = lambda s: html.escape(s, quote=True)
D = json.load(open(os.path.join(ROOT, "data", "skating-skills", SEASON + ".json")))
PAGES = {p["ss"]: p for p in D["pages"]}
TESTS = {t["rule"]: t for t in D["tests"]}
SOURCE = "The %s Official U.S. Figure Skating Rulebook" % SEASON
PUBLISHED = "July 2026" if "July 2026" in D.get("publishedLine", "") else D.get("publishedLine", "")

# ---- test structure (names are the rulebook's; short names are UI labels)
STANDARD = [("5101", "Pre-Preliminary", "Pre-Prelim"), ("5102", "Preliminary", "Prelim"), ("5103", "Pre-Bronze", "Pre-Bronze"),
            ("5104", "Bronze", "Bronze"), ("5105", "Pre-Silver", "Pre-Silver"), ("5106", "Silver", "Silver"),
            ("5107", "Pre-Gold", "Pre-Gold"), ("5108", "Gold", "Gold")]
ADULT = [("5111", "Adult Pre-Bronze", "Pre-Bronze"), ("5112", "Adult Bronze", "Bronze"), ("5113", "Adult Silver", "Silver"), ("5114", "Adult Gold", "Gold")]
ADAPTIVE = [("5121", "Pre-Bronze", "Pre-Bronze"), ("5122", "Bronze", "Bronze"), ("5123", "Silver", "Silver"), ("5124", "Gold", "Gold")]
ALSO = {"5102": "Skate United Preliminary", "5103": "Skate United Pre-Bronze", "5104": "Skate United Bronze",
        "5105": "Skate United Pre-Silver · Adult Intermediate", "5106": "Skate United Silver · Adult Novice",
        "5107": "Skate United Pre-Gold · Adult Junior", "5108": "Skate United Gold · Adult Senior"}
# rule 5011 (standard) and 5012 (adult) prerequisites, word for word
PREREQ = {
    "5101": "None", "5102": "Pre-preliminary skating skills test", "5103": "Standard preliminary skating skills test",
    "5104": "Standard pre-bronze skating skills test",
    "5105": "Standard bronze skating skills test or adult gold skating skills test (adult 21+ or adult 50+ passing average)",
    "5106": "Standard pre-silver skating skills test", "5107": "Standard silver skating skills test", "5108": "Standard pre-gold skating skills test",
    "5111": "None",
    "5112": "Adult pre-bronze skating skills test or pre-preliminary skating skills test (adult 21+ and adult 50+)",
    "5113": "Adult 21+: adult bronze skating skills test (adult 21+ passing average) or standard preliminary skating skills test. Adult 50+: adult bronze skating skills test (adult 21+ or adult 50+ passing average) or standard preliminary skating skills test",
    "5114": "Adult 21+: adult silver skating skills test (adult 21+ passing average) or standard pre-bronze skating skills test. Adult 50+: adult silver skating skills test (adult 21+ or adult 50+ passing average) or standard pre-bronze skating skills test",
}
ADULT_PREREQ_5105_8 = {  # rule 5012, adult intermediate–senior (these tests are rules 5105–5108)
    "5105": ("Adult intermediate", "adult gold", "standard bronze"), "5106": ("Adult novice", "adult intermediate", "standard pre-silver"),
    "5107": ("Adult junior", "adult novice", "standard silver"), "5108": ("Adult senior", "adult junior", "standard pre-gold")}
NO_DIAGRAM = "(There is no diagram for this move.)"


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("’", "").replace("é", "e")).strip("-")


def norm(s):
    s = re.sub(r"\([^)]*\)", "", s.lower()).replace("’", "'")
    s = re.sub(r"\bin a figure eight\b", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def test_moves(rule, level_name):
    """element list of a test → its diagram pages (in order, from the test's first diagram page); no-diagram moves stay empty"""
    t = TESTS[rule]; ss = int(t["firstDiagram"].split("-")[1]); out = []
    for i, el in enumerate(t["elements"], 1):
        if NO_DIAGRAM in el:
            out.append({"n": i, "element": el, "page": None}); continue
        pg = PAGES[ss]
        if not norm(el).startswith(norm(pg["title"])) and norm(pg["title"]) not in norm(el):
            raise SystemExit("MISMATCH rule %s #%d: %r vs SS-%d %r" % (rule, i, el, ss, pg["title"]))
        if not re.search(r"\b%s\b" % re.escape(str(i)), pg["header"]):
            raise SystemExit("MISMATCH number rule %s #%d vs header %r" % (rule, i, pg["header"]))
        out.append({"n": i, "element": el, "page": pg}); ss += 1
    return out


def title_of(m):
    if m["page"]: return m["page"]["title"]
    el = m["element"].replace(NO_DIAGRAM, "").strip()
    if el.startswith("A right forward inside edge to left backward inside edge open C step"):
        return "Right Forward Inside to Left Backward Inside Open C Step"
    return re.sub(r"\s*\(.*?\)\s*$", "", el).strip().title().replace("Three-Turns", "Three-Turns")


def paras_html(paras):
    out, items = [], []
    for p in paras:
        if p.startswith("•"): items.append(p.lstrip("• ").strip()); continue
        if items: out.append('<ul class="ks-mitf-parts">' + "".join("<li>%s</li>" % esc(i) for i in items) + "</ul>"); items = []
        out.append('<p class="ks-mitf-or"><span>or</span></p>' if p.strip() == "OR" else "<p>%s</p>" % esc(p))
    if items: out.append('<ul class="ks-mitf-parts">' + "".join("<li>%s</li>" % esc(i) for i in items) + "</ul>")
    return "".join(out)


def model(spec, prefix):
    lv = []
    for rule, name, short in spec:
        L = {"rule": rule, "name": name, "short": short, "id": prefix + slug(name.replace("Adult ", "")), "test": TESTS[rule]}
        L["moves"] = test_moves(rule, name)
        for m in L["moves"]:
            m["title"] = title_of(m)
            m["id"] = (prefix if prefix != "std-" else "") + slug(name.replace("Adult ", "")) + "-" + slug(m["title"])
        lv.append(L)
    return lv


def marking_html(t):
    if t["marking"] == "points":
        return ("Each element −3 to +3 (0 = passing average) · Pass %s · Honors %s · Distinction %s" % (t["pass"], t["honors"], t["distinction"]))
    if t["marking"] == "pass/honors/retry":
        return "Whole test: pass, pass with honors or retry (no individual marks)"
    return "Whole test: pass or retry (no individual marks)"


def level_facts(L, adaptive=False):
    t = L["test"]; r = []
    r.append(("Marking", marking_html(t)))
    r.append(("Reskate", "All elements may be reskated once at the request of the judge-in-charge (rule 5039)" if adaptive else "One element may be reskated, if necessary (rule 5040)"))
    r.append(("Approximate time", t["time"]))
    if not adaptive:
        r.append(("Prerequisite", PREREQ[L["rule"]] + "."))
        if L["rule"] in ADULT_PREREQ_5105_8:
            n, a, s = ADULT_PREREQ_5105_8[L["rule"]]
            r.append(("%s prerequisite" % n, "Adult 21+: %s skating skills test (adult 21+ passing average) or %s skating skills test. Adult 50+: %s skating skills test (adult 21+ or adult 50+ passing average) or %s skating skills test." % (a, s, a, s)))
    h = '<dl class="ks-mitf-facts">' + "".join('<div><dt>%s</dt><dd>%s</dd></div>' % (esc(k), esc(v)) for k, v in r) + "</dl>"
    return h + '<p class="ks-mitf-expect"><b>Test expectations (rule %s).</b> %s</p>' % (L["rule"], esc(t["expectations"]))


def move_html(L, m, nmoves):
    kick = "%s%s · %d of %d" % ("" if L["name"].startswith("Adult") or L.get("adaptive") else "", L["name"], m["n"], nmoves)
    o = ['<article class="ks-mitf-move" id="%s" data-level="%s" aria-labelledby="%s-h"%s>' % (esc(m["id"]), esc(L["id"]), esc(m["id"]), (' data-old-id="%s"' % esc(m["old"])) if m.get("old") else "")]
    pg = m["page"]
    if pg:
        alt = "Pattern diagram: %s — %s skating skills test, %s" % (m["title"], L["name"], SOURCE)
        full, small = IMG + pg["img"] + ".webp", IMG + pg["img"] + "-640.webp"
        o.append('<figure class="ks-mitf-fig"><a class="ks-mitf-zoom" href="%s" data-w="%d" data-h="%d">'
                 '<img src="%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">'
                 '<span class="ks-mitf-zoom-hint" aria-hidden="true">Full screen</span></a></figure>'
                 % (esc(full), pg["w"], pg["h"], esc(small), pg["w"], pg["h"], esc(alt)))
    else:
        o.append('<figure class="ks-mitf-fig ks-mitf-nofig"><p>The rulebook has no diagram for this move.</p></figure>')
    o.append('<div class="ks-mitf-text"><p class="ks-mitf-kicker">%s</p><h3 id="%s-h">%s</h3><div class="ks-mitf-desc">' % (esc(kick), esc(m["id"]), esc(m["title"])))
    el = m["element"].replace(NO_DIAGRAM, "").strip()
    if pg:
        o.append(paras_html(pg["paras"]))
        if norm(el) != norm(pg["title"]) or "(" in el:
            o.append('<p class="ks-mitf-el"><b>As listed for the test:</b> %s</p>' % esc(el))
        if pg["focus"]:
            o.append('<p class="ks-mitf-focus">%s</p>' % " · ".join(
                ('<b>%s focus:</b> %s' % tuple(esc(x) for x in f.split(": ", 1))) if re.match(r"^(Forward|Backward): ", f) else '<b>Focus:</b> %s' % esc(f) for f in pg["focus"]))
        o.append('<p class="ks-mitf-src">Rulebook page <a href="%s" rel="noopener">SS-%d</a></p>' % (RULEBOOK_URL, pg["ss"]))
    else:
        o.append("<p>%s</p>" % esc(el))
        o.append('<p class="ks-mitf-src">Rule %s, element %d · %s</p>' % (L["rule"], m["n"], esc(SOURCE)))
    o.append("</div></div></article>")
    return "".join(o)


def overview(groups):
    o = ['<nav class="ks-mitf-overview" aria-label="Moves by test level"><h2 class="ks-mitf-overview-t">Choose your test</h2>']
    for label, lv in groups:
        if len(groups) > 1: o.append('<p class="ks-mitf-track-t">%s</p>' % esc(label))
        o.append('<div class="ks-mitf-cols" data-track-label="%s">' % esc(label))
        for L in lv:
            o.append('<section class="ks-mitf-col" data-level="%s" data-short="%s"><h3><a href="#%s">%s</a> <small>%d moves</small></h3><ol class="ks-mitf-moves">'
                     % (esc(L["id"]), esc(L["short"]), esc(L["id"]), esc(L["name"]), len(L["moves"])))
            for m in L["moves"]:
                o.append('<li><a href="#%s" data-id="%s"><span class="ks-mitf-n">%d</span><span class="ks-mitf-name">%s</span></a></li>' % (esc(m["id"]), esc(m["id"]), m["n"], esc(m["title"])))
            o.append("</ol></section>")
        o.append("</div>")
    o.append("</nav>")
    return "".join(o)


def rail(groups):
    o = ['<nav class="ks-mitf-rail" aria-label="On this page"><p class="ks-mitf-rail-t">On this page</p><ol>']
    for label, lv in groups:
        if len(groups) > 1: o.append('<li class="ks-mitf-rail-track">%s</li>' % esc(label))
        for L in lv:
            o.append('<li><a href="#%s" class="ks-mitf-rail-l">%s</a><ol>' % (esc(L["id"]), esc(L["name"])))
            o.extend('<li><a href="#%s">%s</a></li>' % (esc(m["id"]), esc(m["title"])) for m in L["moves"])
            o.append("</ol></li>")
    o.append("</ol></nav>")
    return "".join(o)


def levels_html(groups, adaptive=False):
    o = []
    for label, lv in groups:
        if len(groups) > 1: o.append('<h2 class="ks-mitf-track-h" id="%s">%s</h2>' % (slug(label), esc(label)))
        for L in lv:
            also = ALSO.get(L["rule"])
            o.append('<section class="ks-mitf-level" id="%s"%s aria-labelledby="%s-h"><h2 id="%s-h">%s <span class="ks-mitf-level-sub">%s · rule %s · %d moves</span></h2>'
                     % (esc(L["id"]), (' data-old-id="%s"' % esc(L["old"])) if L.get("old") else "", esc(L["id"]), esc(L["id"]), esc(L["name"]),
                        "Adaptive skating skills" if adaptive else "Skating skills", L["rule"], len(L["moves"])))
            if also: o.append('<p class="ks-mitf-also">Same elements for: %s.</p>' % esc(also))
            o.append(level_facts(L, adaptive))
            o.extend(move_html(L, m, len(L["moves"])) for m in L["moves"])
            o.append("</section>")
    return "".join(o)


LEGEND = ('<p class="ks-mitf-legend"><b>Diagram labels:</b> R/L — right/left foot · F/B — forward/backward · O/I — outside/inside edge '
          '(LFO = left forward outside) · XF — cross in front · XS — cross stroke · CSt — C step · 3 — three-turn · RK — rocker · CTR — counter · '
          'TW — twizzle · CE — change of edge.</p>')


def bridge(isu_tests=True):
    return ('<aside class="ks-bridge ks-bridge--hub" aria-label="Testing or competing this season?"><p class="ks-bridge-t">Testing or competing this season?</p><ul>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--test">Test sessions</span> <a href="https://finder.krigorstudio.com/" rel="noopener">Find a USFS test session near you — virtual and in person.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--isu">ISU · Solo Ice Dance</span> <a href="/solo-ice-dance-rules">International Solo Ice Dance rules: requirements, levels, GOE, by category.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--usfs">USFS · Solo Dance Series 2027</span> <a href="/usfs-solo-dance">U.S. Figure Skating Solo Dance Series 2027: levels, pattern dances, deductions.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--isu">ISU · Ice Dance</span> <a href="/ice-dance-handbooks">ISU Ice Dance (couples) officials’ handbooks 2026/27: GOE, components, calling, deductions.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--test">USFS · Ice Dance tests</span> <a href="/pattern-dance-descriptions-charts">USFS pattern dance tests: descriptions and charts by test.</a></li></ul></aside>')


def crumbs(name):
    return ('<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/resources">Resources</a></li>'
            '<li aria-current="page">%s</li></ol></nav>' % esc(name))


def judged_html():
    """how the tests are judged — rules 5021–5040, 4003, 4104, 4320 (paraphrased, rule numbers given)"""
    return ('<section class="ks-mitf-guide" id="how-skating-skills-tests-are-judged"><h2>How skating skills tests are judged</h2>'
            '<p>Skating skills are basic skating moves not set to music; soft background music is permitted (rule 5021). The elements are skated in the order listed for the test, '
            'in general accordance with the diagrams and descriptions.</p><ul>'
            '<li><b>Start.</b> Each element starts from a standing, stationary position with at most seven introductory steps, unless the element says otherwise (rule 5021).</li>'
            '<li><b>Marks.</b> From Preliminary and Adult Bronze up, every element gets a mark from −3 to +3 in whole numbers, 0 being passing average for the test level; '
            'Pre-Preliminary and Adult Pre-Bronze are marked pass, pass with honors or retry for the whole test; adaptive tests are pass or retry (rule 5031). '
            'A test is passed with a pass total (or a pass) from a majority of the judges (rule 5038).</li>'
            '<li><b>What the judges consider</b> (rule 5032): accuracy, edge quality, turn execution, extension, quickness, power, continuous flow, posture and carriage, bilateral movement and strength. '
            'Each diagram lists the focus for that element.</li>'
            '<li><b>Mandatory deductions</b> of one point (rule 5036, not on Pre-Preliminary, Adult Pre-Bronze or adaptive tests): more than seven introductory steps; '
            'not starting from a standing, stationary position when required; incorrect execution of a second fresh start.</li>'
            '<li><b>Wrong foot or wrong move</b> is treated as a false start; one fresh start per move is allowed without penalty (rule 5035).</li>'
            '<li><b>Reskate.</b> After the test, one element (or part of it) may be reskated if needed to mark a pass — not for honors or distinction (rule 5040). On adaptive tests every element may be reskated once (rule 5039).</li>'
            '<li><b>Adult and Skate United candidates</b> (rule 5034): adult 21+ (Adult Intermediate–Senior) and Skate United candidates should show the level of a standard candidate one test below; '
            'adult 50+ at Adult Intermediate–Senior, two tests below; adult 50+ at Adult Bronze–Gold, the level of an adult 21+ candidate one test below.</li>'
            '<li><b>Retry.</b> A skating skills test marked retry may not be retaken before the 13th day after the original test (rule 4003).</li>'
            '<li><b>Coaching.</b> A skater may briefly speak with their coach between elements, but not while changing directions or feet of an element (rule 4320). Painted lines and marks on the ice may be used (rule 5022).</li>'
            '<li><b>Virtual testing.</b> A club may host virtual skating skills tests instead of in-person judges (rule 4104).</li>'
            '</ul></section>')


def coach_html():
    return ('<section class="ks-mitf-guide" id="coach-notes"><h2>Coach’s notes: five mistakes we see at test sessions</h2>'
            '<p class="ks-mitf-note">Our experience from preparing skaters for USFS tests — advice, not rules.</p><ol>'
            '<li><b>Treating the test like a performance.</b> A skating skills test is a technical exam. Skate the pattern as the rulebook describes it, with the listed focus as your priority; save the performance energy for your free skate.</li>'
            '<li><b>Sloppy introductory steps.</b> “Introductory steps are optional,” but the judges watch them, and more than seven is a mandatory one-point deduction (rule 5036). A clear edge and posture from the first push set the tone for the element.</li>'
            '<li><b>Not knowing the rink.</b> Patterns that cover “the length of the rink” or “the width” feel different on a 200×85 ft rink than on a 200×100 ft one. If you can, skate on the test rink before the session.</li>'
            '<li><b>Catch steps.</b> An extra step to save a dying edge is not on the list of mandatory deductions, but it costs edge quality and continuous flow — exactly what most elements are judged on. In practice, hold edges longer than feels comfortable.</li>'
            '<li><b>Skipping the basics.</b> Perimeter stroking and consecutive edges build the edge quality every higher test needs. Skaters who keep practicing fundamentals keep improving.</li>'
            '</ol><h3>How to use this page</h3><ul>'
            '<li>Learn the diagrams for your test until you can draw them from memory.</li>'
            '<li>Read the official description word for word — “four to six half circles,” “may start on either foot” are the details the judges check.</li>'
            '<li>Practice against the listed focus, and ask your coach for feedback on that focus.</li>'
            '<li>Walk the patterns off ice, then run the whole test once, in order, the way you will skate it on test day.</li>'
            '</ul></section>')


def faq(adaptive=False):
    Q = [("Are Skating Skills the same as Moves in the Field?",
          "Yes. The %s U.S. Figure Skating rulebook calls these tests skating skills tests (rules 5000–5124); this page used to be titled Moves in the Field. The levels are Pre-Preliminary, Preliminary, Pre-Bronze, Bronze, Pre-Silver, Silver, Pre-Gold and Gold, with separate adult, Skate United and adaptive tracks." % SEASON_UI),
         ("How often do the requirements change?",
          "U.S. Figure Skating publishes a new rulebook every membership year, which begins July 1, and posts corrections and clarifications online. This page follows the %s rulebook; always confirm with your coach and the current rulebook before a test session." % SEASON_UI),
         ("Is there a minimum age?",
          "Standard skating skills tests have no age requirement in rule 5011 — only the prerequisite test. Adult tests require age 21 or older, and age 50 or older to test as an adult 50+ candidate (rule 5012)."),
         ("What happens if a test is marked retry?",
          "A skating skills test marked retry may not be retaken before the 13th day after the original test (rule 4003). The judges’ sheets show which elements to work on."),
         ("Do I need skating skills tests to compete?",
          "Skating skills tests are taken and passed independently of singles, pair, pattern dance and free dance tests; competitors should check the competition rules for the test and age requirements of each event (rule 5010)."),
         ("Can an adult move to the standard track?",
          "Equivalencies run one way, from the standard track to the adult track — except that adults who passed the adult gold skating skills test may take the standard pre-silver test without the lower standard tests (rule 5012)."),
         ("How do I find a test session?",
          'Use our <a href="https://finder.krigorstudio.com/" rel="noopener">USFS Test Session Finder</a> — virtual and in-person sessions.')]
    if adaptive:
        Q = [("Who can take adaptive skating skills tests?",
              "Any Special Olympics or adaptive skating athlete registered with a Special Olympics or adaptive skating program. Skaters may begin at any level; passing an adaptive test does not qualify a skater for the next standard, Skate United or adult test (rule 5014)."),
             ("How are adaptive tests marked?",
              "Pass or retry for the whole test. There is no focus for any element, every element may be reskated once at the request of the judge-in-charge, and a coach or another athlete may assist from the boards or on the ice (rule 5039)."),
             ("Why do two moves have no diagram?",
              "The %s rulebook lists Pre-Bronze element 4 (forward outside three-turns) and Bronze element 5 (an RFI to LBI open C step) without diagrams — “There is no diagram for this move.”" % SEASON_UI),
             ("What happens if a test is marked retry?",
              "A skating skills test marked retry may not be retaken before the 13th day after the original test (rule 4003)."),
             ("How do I find a test session?",
              'Use our <a href="https://finder.krigorstudio.com/" rel="noopener">USFS Test Session Finder</a> — virtual and in-person sessions.')]
    o = ['<section class="ks-mitf-guide ks-mitf-faq" id="faq"><h2>Frequently asked questions</h2>']
    for q, a in Q:
        o.append("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), a if "<a " in a else esc(a)))
    o.append("</section>")
    return "".join(o), Q


def cta():
    return ('<section class="ks-mitf-guide" id="coaching"><h2>Personal coaching for your next test</h2>'
            '<p>Krigor Studio prepares skaters for USFS skating skills tests at every level, including the adult track — private lessons, semi-private preparation and pre-test camps, with online video review for skaters outside New Jersey. '
            'Coached by 2-time Olympian Igor Lukanin and World Championship performer Kristina Fraser.</p>'
            '<p><a class="ks-rules-btn" href="/contact-us">Ask about lessons</a></p>'
            '<h3>Related on Krigor Studio</h3><ul>'
            '<li><a href="https://finder.krigorstudio.com/" rel="noopener">USFS Test Session Finder</a></li>'
            '<li><a href="/pattern-dance-descriptions-charts">Pattern Dance Descriptions &amp; Charts</a></li>'
            '<li><a href="/adaptive-skating-moves-in-the-field">Adaptive Skating Skills diagrams</a></li>'
            '<li><a href="/moves-in-the-field-diagrams">USFS Skating Skills diagrams (standard and adult)</a></li>'
            '<li><a href="/resources">All figure skating resources</a></li></ul></section>')


def jsonld(path, title, desc, groups, faqq):
    items, pos = [], 0
    for _, lv in groups:
        for L in lv:
            for m in L["moves"]:
                pos += 1
                it = {"@type": "CreativeWork", "name": m["title"], "url": SITE + path + "#" + m["id"], "educationalLevel": L["name"] + " skating skills test"}
                if m["page"]:
                    it["image"] = IMG + m["page"]["img"] + ".webp"
                items.append({"@type": "ListItem", "position": pos, "url": it["url"], "item": it})
    fq = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqq]
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + path + "#page", "url": SITE + path, "name": title, "inLanguage": "en", "description": desc,
         "isBasedOn": {"@type": "CreativeWork", "name": SOURCE, "url": RULEBOOK_URL, "publisher": {"@type": "Organization", "name": "U.S. Figure Skating"}},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE}, "breadcrumb": {"@id": SITE + path + "#crumbs"},
         "mainEntity": {"@type": "ItemList", "name": title, "numberOfItems": pos, "itemListElement": items}},
        {"@type": "BreadcrumbList", "@id": SITE + path + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Resources", "item": SITE + "/resources"},
            {"@type": "ListItem", "position": 3, "name": title, "item": SITE + path}]},
        {"@type": "FAQPage", "@id": SITE + path + "#faq", "mainEntity": fq}]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")


def page(kind):
    adaptive = kind == "adaptive"
    if adaptive:
        groups = [("Adaptive", model(ADAPTIVE, "adaptive-"))]
        for L in groups[0][1]:
            L["adaptive"] = True; L["old"] = "Adaptive Skating %s Moves in the Field" % L["name"]
            for m in L["moves"]:
                if m["page"]: m["old"] = m["page"]["title"].replace("C Step", "Mohawk")
        path, h1 = "/adaptive-skating-moves-in-the-field", "Adaptive Skating Skills Diagrams %s" % SEASON_UI
        title = h1 + " (formerly Adaptive Moves in the Field)"
        nd = sum(1 for _, lv in groups for L in lv for m in L["moves"] if m["page"]); nm = sum(len(L["moves"]) for _, lv in groups for L in lv)
        lead = ("All %d elements of the four U.S. Figure Skating adaptive skating skills tests — Pre-Bronze, Bronze, Silver and Gold — with the %d official diagrams and their descriptions. "
                "Open any diagram full screen to read the edges." % (nm, nd))
        badge = '<span class="ks-src ks-src--usfs" data-short="USFS · Adaptive · %s">U.S. Figure Skating · Adaptive skating skills · %s</span>' % (SEASON_UI, SEASON_UI)
        desc = "All U.S. Figure Skating adaptive skating skills tests %s (formerly Adaptive Moves in the Field), Pre-Bronze to Gold: every element with its official diagram and description." % SEASON_UI
    else:
        groups = [("Standard tests", model(STANDARD, "std-")), ("Adult tests", model(ADULT, "adult-"))]
        path, h1 = "/moves-in-the-field-diagrams", "USFS Skating Skills Diagrams %s" % SEASON_UI
        title = h1 + " (formerly Moves in the Field)"
        nm = sum(len(L["moves"]) for _, lv in groups for L in lv)
        lead = ("Every U.S. Figure Skating skating skills test for %s — the eight standard tests from Pre-Preliminary to Gold and the four adult tests from Adult Pre-Bronze to Adult Gold: "
                "%d diagrams with the official description and judging focus, plus marking, prerequisites and test times. Open any diagram full screen to read the edges." % (SEASON_UI, nm))
        badge = '<span class="ks-src ks-src--usfs" data-short="USFS · Skating skills · %s">U.S. Figure Skating · Skating skills · %s</span>' % (SEASON_UI, SEASON_UI)
        desc = "USFS skating skills diagrams %s (formerly Moves in the Field): all standard tests Pre-Preliminary to Gold and adult tests, each diagram with its official description, focus, pass totals and test times." % SEASON_UI
    fq_html, fq = faq(adaptive)
    o = ['<div class="ks-rules-hub ks-mitf" data-rules-hub data-ks-mitf data-ks-section="mitf" data-page="%s">' % ("mitf-adaptive" if adaptive else "mitf-skating-skills")]
    o.append(crumbs("Adaptive Skating Skills" if adaptive else "Skating Skills Diagrams"))
    o.append('<header class="ks-rules-hero ks-mitf-hero">%s<h1>%s <span class="ks-mitf-formerly">(formerly %sMoves in the Field)</span></h1>' % (badge, esc(h1), "Adaptive " if adaptive else ""))
    o.append('<p class="ks-rules-lead">%s</p>' % esc(lead))
    o.append('<p class="ks-mitf-source"><b>Source:</b> <a href="%s" rel="noopener">%s</a>, published %s — rules 50%s and diagrams SS-%d to SS-%d. Diagrams and descriptions © U.S. Figure Skating.</p>'
             % (RULEBOOK_URL, esc(SOURCE), esc(PUBLISHED), "14 and 5120–5124" if adaptive else "11–5114", min(m["page"]["ss"] for _, lv in groups for L in lv for m in L["moves"] if m["page"]),
                max(m["page"]["ss"] for _, lv in groups for L in lv for m in L["moves"] if m["page"])))
    o.append(LEGEND + "</header>")
    o.append(overview(groups))
    o.append(bridge())
    o.append('<div class="ks-mitf-layout">%s<div class="ks-mitf-main">%s</div></div>' % (rail(groups), levels_html(groups, adaptive)))
    if not adaptive:
        o.append(judged_html()); o.append(coach_html())
    else:
        o.append('<section class="ks-mitf-guide" id="adaptive-tests"><h2>About the adaptive tests</h2><ul>'
                 '<li>Adaptive skating skills tests are a separate series. Skaters may begin at any level; passing a lower adaptive test does not qualify the candidate for the next standard, Skate United or adult test (rule 5014).</li>'
                 '<li>Adaptive candidates may also take standard and adult skating skills tests at any level, regardless of age; to pass, they should achieve a comfortable level of performance with the new concepts introduced at each level (rules 5014, 5039).</li>'
                 '<li>Guidelines on verbal cues, translations and prompting are in the Adaptive Skating Manual on usfigureskating.org (rule 5039).</li></ul></section>')
    o.append(fq_html)
    o.append(cta())
    o.append('<p class="ks-rules-disclaimer">Krigor Studio is not affiliated with U.S. Figure Skating. Diagrams, descriptions and requirements are reproduced from %s; the current rulebook and USFS technical notifications always prevail.</p></div>' % esc(SOURCE))
    out = "".join(o) + "\n" + jsonld(path, title, desc, groups, fq)
    # Squarespace SEO fields (set by hand in Page Settings > SEO; " | Krigor Studio" is appended by Squarespace).
    # They lead with "Moves in the Field" because that is still what people search for.
    if adaptive:
        seo = ("Adaptive Moves in the Field Diagrams %s (Skating Skills)" % SEASON_UI,
               "All 20 U.S. Figure Skating adaptive skating skills elements for %s (formerly Adaptive Moves in the Field), Pre-Bronze to Gold: official diagrams, descriptions and pass rules." % SEASON_UI)
    else:
        seo = ("Moves in the Field Diagrams %s (USFS Skating Skills)" % SEASON_UI,
               "Moves in the field diagrams for %s, now USFS Skating Skills: every standard test from Pre-Preliminary to Gold plus adult tests, with official descriptions, focus and pass totals." % SEASON_UI)
    return out, {"title": title, "desc": desc, "groups": groups, "seo": seo}


if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    for kind, fn in (("standard", "skating-skills.html"), ("adaptive", "adaptive.html")):
        out, meta = page(kind)
        open(os.path.join(HERE, "dist", fn), "w").write(out)
        n = sum(len(L["moves"]) for _, lv in meta["groups"] for L in lv)
        print(fn, len(out), "moves", n, "| SEO title:", meta["seo"][0], "| SEO description:", meta["seo"][1])
