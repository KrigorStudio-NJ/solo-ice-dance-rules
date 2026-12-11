#!/usr/bin/env python3
"""Krigor Studio — /resources landing page (Resources section entry point), on the ks-rules-hub system.
Output: dist/resources.html (Code Block HTML: page + small <style> + JSON-LD). Run: python3 build.py"""
import html, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.krigorstudio.com"
ISU_INDEX = "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@e7095390cd7943e916ce706ddc032750b9e2a6d0/data/search-index.json"
esc = lambda s: html.escape(s, quote=True)

TASKS = [  # (what you want to do, where, url, note)
  ("Check my Skater’s Choice music", "Music tempo calculator", "/usfs-solo-dance/music-calculator", "BPM, tap the beat or time one sequence — 29 dances, 2027 rules"),
  ("Find a test session", "Test Session Finder", "https://finder.krigorstudio.com/", "USFS test sessions, virtual and in person, filtered by level and distance"),
  ("Rules for my U.S. level", "USFS Solo Dance Series 2027", "/usfs-solo-dance", "Pre-Juvenile to Senior: tests, pattern dance, Free Dance, deductions"),
  ("Rules for my ISU category", "ISU Solo Ice Dance 2026/27", "/solo-ice-dance-rules", "Basic Novice to Senior: requirements and levels on one page per category"),
  ("Tempo and Key Points of a pattern dance", "Pattern dance catalog 2027", "/usfs-solo-dance/pattern-dances", "All 29 diagrams: tempo, sequence time, Key Points, steps per level"),
  ("Understand GOE, components and deductions", "ISU Ice Dance Handbooks", "/ice-dance-handbooks", "What judges and the technical panel look for, 2026/27"),
  ("Learn a Moves in the Field pattern", "Moves in the Field diagrams", "/moves-in-the-field-diagrams", "USFS diagrams from Pre-Preliminary to Senior, adult tracks"),
]
SYSTEMS = [  # (src, badge, title, url, facts, documents)
  ("isu", "ISU · International · 2026/27", "ISU Solo Ice Dance Rules", "/solo-ice-dance-rules",
   "Requirements, levels, GOE and deductions for international solo ice dance — by element and by category.",
   "General Rules and Requirements v4.1 · Technical Rules and Level Requirements v5.0"),
  ("usfs", "U.S. Figure Skating · National · 2027 Series", "USFS Solo Dance Series 2027", "/usfs-solo-dance",
   "The U.S. Series by level: test eligibility, pattern dances, Free Dance, Shadow Dance, deductions; music calculator.",
   "2027 Solo Dance Series Handbook V1 (November 4, 2026)"),
  ("isu", "ISU · International · 2026/27", "ISU Ice Dance Handbooks", "/ice-dance-handbooks",
   "Officials’ handbooks: GOE evaluation, program components, deductions, calling procedures, technical panel.",
   "ISU Ice Dance handbooks for officials, 2026/27"),
]
STUDIO = [  # (title, url, what it is)
  ("Introduction to Figure Skating", "/introduction-to-figure-skating", "The disciplines of figure skating — ice dance, freestyle, pairs, synchro — for families starting out."),
  ("Pattern Dance Descriptions & Charts", "/pattern-dance-descriptions-charts", "USFS test dances from Preliminary to International with tempo, timing and videos."),
  ("Timing Chart for Skater’s Choice", "/timing-chart-for-skaters-choice", "The full timing chart for Skater’s Choice pattern dance music."),
  ("Moves in the Field Diagrams", "/moves-in-the-field-diagrams", "Interactive USFS Moves in the Field diagrams with search by level."),
  ("Adaptive Skating Moves in the Field", "/adaptive-skating-moves-in-the-field", "Moves in the Field for the adaptive skating tests."),
]

def page():
    o = ['<div class="ks-rules-hub" data-rules-hub data-ks-section="isu" data-page="resources">']
    o.append('<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Resources</li></ol></nav>')
    o.append('<header class="ks-rules-hero ks-res-hero"><h1>Figure Skating Resources</h1>'
             '<p class="ks-rules-lead">Rules, diagrams and tools for skaters, parents and coaches — the ISU and U.S. Figure Skating rules for solo ice dance, '
             'pattern dance and Moves in the Field references, a music tempo calculator and a test session finder. Kept current by Krigor Studio.</p></header>')
    o.append('<div class="ks-rules-search" role="search" data-ks-index="%s"><label class="ks-rules-search-label" for="ks-rules-q">Search the rules: ISU International + USFS Solo Dance 2027</label>'
             '<input id="ks-rules-q" type="search" autocomplete="off" spellcheck="false" placeholder="Juvenile, twizzle, Key Point, GOE, deductions…" aria-controls="ks-rules-results" aria-describedby="ks-rules-status">'
             '<p id="ks-rules-status" class="ks-rules-status" aria-live="polite"></p><ul id="ks-rules-results" class="ks-rules-results" role="listbox" aria-label="Search results"></ul></div>' % ISU_INDEX)
    # 1. by task
    o.append('<section class="ks-rules-block-sec" id="res-tasks"><h2>What do you need?</h2><ul class="ks-res-tasks">')
    for want, where, url, note in TASKS:
        ext = url.startswith("http")
        o.append('<li><a href="%s"%s><span class="ks-res-want">%s</span><span class="ks-res-where">%s<span aria-hidden="true"> →</span></span><span class="ks-res-note">%s</span></a></li>'
                 % (esc(url), ' rel="noopener"' if ext else "", esc(want), esc(where), esc(note)))
    o.append('</ul></section>')
    # 2. by system
    o.append('<section class="ks-rules-block-sec" id="res-systems"><h2>Rules by system</h2>'
             '<p class="ks-res-intro">ISU rules apply to international solo ice dance; the U.S. Series has its own levels and rules. Each page links every rule to its page in the official PDF.</p><ul class="ks-res-systems">')
    for src, badge, title, url, facts, docs in SYSTEMS:
        o.append('<li class="ks-res-sys ks-res-sys--%s"><a href="%s"><span class="ks-src ks-src--%s">%s</span><span class="ks-res-sys-t">%s</span><span class="ks-res-sys-f">%s</span><span class="ks-res-sys-d">%s</span></a></li>'
                 % (src, esc(url), src, esc(badge), esc(title), esc(facts), esc(docs)))
    o.append('</ul></section>')
    # 3. studio materials
    o.append('<section class="ks-rules-block-sec" id="res-studio"><h2>Krigor Studio materials</h2>'
             '<p class="ks-res-intro">Our references for tests and for families new to the sport. For 2026/27 competition rules use the pages above.</p><ul class="ks-res-studio">')
    for title, url, what in STUDIO:
        o.append('<li><a href="%s">%s</a><span>%s</span></li>' % (esc(url), esc(title), esc(what)))
    o.append('</ul></section>')
    o.append('<p class="ks-rules-disclaimer">Krigor Studio is not affiliated with the International Skating Union or U.S. Figure Skating. The official documents always prevail.</p></div>')
    return "".join(o)

CSS = """<style>
/* /resources landing — index of the section, printed-programme feel: lists, rules, no icons */
.ks-rules-hub .ks-res-hero h1{margin-bottom:10px}
.ks-rules-hub .ks-res-tasks,.ks-rules-hub .ks-res-systems,.ks-rules-hub .ks-res-studio{list-style:none;margin:0;padding:0}
.ks-rules-hub .ks-res-tasks li{margin:0;border-top:1px solid var(--ks-rules-border,#d9e2e4)}
.ks-rules-hub .ks-res-tasks li:last-child{border-bottom:1px solid var(--ks-rules-border,#d9e2e4)}
.ks-rules-hub .ks-res-tasks li::before,.ks-rules-hub .ks-res-systems li::before,.ks-rules-hub .ks-res-studio li::before{content:none;display:none}
.ks-rules-hub .ks-res-tasks a{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:2px 24px;padding:14px 4px;text-decoration:none;color:inherit}
.ks-rules-hub .ks-res-tasks a:hover .ks-res-where,.ks-rules-hub .ks-res-tasks a:focus-visible .ks-res-where{text-decoration:underline}
.ks-rules-hub .ks-res-want{font-weight:700;font-size:17px;line-height:1.35}
.ks-rules-hub .ks-res-where{color:#0F6E6A;font-weight:600;text-underline-offset:3px}
.ks-rules-hub .ks-res-note{grid-column:2;color:#555;font-size:14px;line-height:1.4}
.ks-rules-hub .ks-res-intro{max-width:68ch;color:#444;margin:0 0 14px}
.ks-rules-hub .ks-res-systems{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.ks-rules-hub .ks-res-sys{margin:0}
.ks-rules-hub .ks-res-sys a{display:flex;flex-direction:column;gap:8px;height:100%;padding:16px 16px 14px;border:1px solid var(--ks-rules-border,#d9e2e4);border-top:4px solid #0F6E6A;border-radius:8px;text-decoration:none;color:inherit;background:#fff}
.ks-rules-hub .ks-res-sys--usfs a{border-top-color:#1F3A93}
.ks-rules-hub .ks-res-sys a:hover,.ks-rules-hub .ks-res-sys a:focus-visible{border-color:#121212}
.ks-rules-hub .ks-res-sys .ks-src{align-self:flex-start}
.ks-rules-hub .ks-res-sys-t{font-weight:700;font-size:19px;line-height:1.25}
.ks-rules-hub .ks-res-sys-f{font-size:15px;line-height:1.45}
.ks-rules-hub .ks-res-sys-d{margin-top:auto;padding-top:6px;font-size:13px;color:#555;border-top:1px dashed #d9e2e4}
.ks-rules-hub .ks-res-studio li{display:grid;grid-template-columns:minmax(0,18em) minmax(0,1fr);gap:2px 24px;padding:10px 4px;margin:0;border-top:1px solid #eef2f3}
.ks-rules-hub .ks-res-studio a{font-weight:600;color:#0F6E6A}
.ks-rules-hub .ks-res-studio span{color:#444;font-size:15px}
@media (max-width:860px){.ks-rules-hub .ks-res-systems{grid-template-columns:minmax(0,1fr)}}
@media (max-width:640px){.ks-rules-hub .ks-res-tasks a,.ks-rules-hub .ks-res-studio li{grid-template-columns:minmax(0,1fr)}.ks-rules-hub .ks-res-note{grid-column:1}}
@media print{.ks-rules-hub .ks-res-sys a{border-top-width:2px}}
</style>"""

def jsonld():
    items = [(w, SITE + u if u.startswith("/") else u) for _, w, u, _ in TASKS] + [(t, SITE + u) for _, _, t, u, _, _ in SYSTEMS] + [(t, SITE + u) for t, u, _ in STUDIO]
    seen, lst = set(), []
    for n, u in items:
        if u in seen: continue
        seen.add(u); lst.append({"@type": "ListItem", "position": len(lst) + 1, "name": n, "url": u})
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + "/resources#page", "url": SITE + "/resources", "name": "Figure Skating Resources", "inLanguage": "en",
         "description": "ISU and U.S. Figure Skating solo ice dance rules, pattern dance and Moves in the Field references, a music tempo calculator and a test session finder.",
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE}, "mainEntity": {"@type": "ItemList", "itemListElement": lst}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                        {"@type": "ListItem", "position": 2, "name": "Resources", "item": SITE + "/resources"}]}]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    out = CSS + "\n" + page() + "\n" + jsonld()
    open(os.path.join(HERE, "dist", "resources.html"), "w").write(out)
    print("dist/resources.html", len(out))
