#!/usr/bin/env python3
"""Krigor Studio — /resources landing page (Resources section entry point), on the ks-rules-hub system.
Output: dist/resources.html (Code Block HTML: page + small <style> + JSON-LD). Run: python3 build.py"""
import html, json, os
import pages_index
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.krigorstudio.com"
ISU_INDEX = "https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@e7095390cd7943e916ce706ddc032750b9e2a6d0/data/search-index.json"
esc = lambda s: html.escape(s, quote=True)

# Three groups, one per discipline + general tools (owner decision, 12–13 Dec 2026): Ice Dance and Solo Ice Dance are
# different disciplines — each group links only its own rules; the badge names the system AND the discipline.
GROUPS = [  # (id, title, intro, cards [(src, badge, title, url, facts, documents)], quick links [(label, url, note)])
  ("ice-dance", "Ice Dance",
   "Couples: ISU officials’ handbooks for international ice dance and the U.S. Figure Skating test pattern dances.",
   [("isu", "ISU · Ice Dance", "ISU Ice Dance Handbooks 2026/27", "/ice-dance-handbooks",
     "What judges and the technical panel look for: GOE evaluation, program components, deductions, calling procedures, Novice and Junior/Senior overviews.",
     "Handbook for Judges and Referees · Handbook for Technical Panel — Ice Dance 2026/27"),
    ("usfs", "USFS · Ice Dance tests", "Pattern Dance Descriptions & Charts", "/pattern-dance-descriptions-charts",
     "U.S. Figure Skating test pattern dances from Preliminary to International: tempo, timing, diagrams and practice music.",
     "U.S. Figure Skating Rulebook 2026–27")],
   [("GOE, components and deductions for ice dance couples", "/ice-dance-handbooks/goe-evaluation", "ISU Handbook for Judges and Referees"),
    ("Novice pattern dances 2026/27: tempo, steps 10–90%, diagrams", "/ice-dance-handbooks/novice-pattern-dances", "ISU Handbook, Chapter 8 and Annex 1")]),
  ("solo-ice-dance", "Solo Ice Dance",
   "Individual skaters: the ISU international rules and the U.S. Solo Dance Series. Use the rules of the competition you enter.",
   [("isu", "ISU · Solo Ice Dance", "ISU Solo Ice Dance Rules 2026/27", "/solo-ice-dance-rules",
     "Requirements, levels, GOE and deductions for international solo ice dance — by element and by category.",
     "General Rules and Requirements v4.1 · Technical Rules and Level Requirements v5.0"),
    ("usfs", "USFS · Solo Dance Series 2027", "USFS Solo Dance Series 2027", "/usfs-solo-dance",
     "The U.S. Series by level: test eligibility, pattern dances, Free Dance, Shadow Dance, deductions.",
     "2027 Solo Dance Series Handbook V2 (last updated December 14, 2026)")],
   [("Rules for my ISU category (Basic Novice to Senior)", "/solo-ice-dance-rules/competition-requirements", "ISU · Solo Ice Dance"),
    ("Rules for my U.S. level (Pre-Juvenile to Senior)", "/usfs-solo-dance", "USFS · Solo Dance Series 2027"),
    ("Pattern dance catalog 2027: tempo, Key Points, steps per level", "/usfs-solo-dance/pattern-dances", "USFS · Solo Dance Series 2027"),
    ("GOE, components and deductions in solo ice dance", "/solo-ice-dance-rules/goe-program-components", "ISU · Solo Ice Dance"),
    ("ISU and USFS solo rules side by side", "/usfs-solo-dance/isu-vs-usfs", "Comparison — each column from its own rulebook"),
    ("Music tempo calculator — Solo Dance Series 2027", "/usfs-solo-dance/music-calculator", "USFS · Solo Dance Series 2027 — Handbook V2 rules and diagrams, incl. Shadow Dance and PDE")]),
  ("general", "General",
   "Tools and references for both disciplines and for families new to the sport.",
   [],
   [("Timing Chart for Skater’s Choice 2026–27", "/timing-chart-for-skaters-choice", "USFS chart v2.0 (Final, October 30, 2026) — tempo, beats and sequence times for every dance"),
    ("Music tempo calculator", "/skaters-choice-music-calculator", "Skater’s Choice music for Ice Dance competitions and pattern dance tests: BPM, tap the beat or time one sequence"),
    ("USFS Test Session Finder", "https://finder.krigorstudio.com/", "Test sessions, virtual and in person, filtered by level and distance"),
    ("Skating Skills Diagrams", "/moves-in-the-field-diagrams", "USFS Skating Skills (formerly Moves in the Field), Pre-Preliminary to Senior and adult tracks"),
    ("Adaptive Skating Moves in the Field", "/adaptive-skating-moves-in-the-field", "Moves in the Field for the adaptive skating tests"),
    ("Introduction to Figure Skating", "/introduction-to-figure-skating", "The disciplines of figure skating — ice dance, freestyle, pairs, synchro — for families starting out"),
    ("Official rule documents 2026–27", "/official-documents", "All 9 ISU and U.S. Figure Skating PDFs our pages use — version, date, pages, file size, direct links")]),
]

def page():
    o = ['<div class="ks-rules-hub" data-rules-hub data-ks-section="isu" data-page="resources">']
    o.append('<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Resources</li></ol></nav>')
    o.append('<header class="ks-rules-hero ks-res-hero"><h1>Figure Skating Resources</h1>'
             '<p class="ks-rules-lead">Rules, diagrams and tools for skaters, parents and coaches, grouped by discipline: Ice Dance (couples), '
             'Solo Ice Dance and general tools. Kept current by Krigor Studio.</p>'
             '<nav class="ks-res-jump" aria-label="Groups"><a href="#ice-dance">Ice Dance</a><a href="#solo-ice-dance">Solo Ice Dance</a><a href="#general">General</a></nav></header>')
    # one box, two labelled result groups: pages of the whole Resources section (every discipline, each page labelled),
    # then the Solo Ice Dance rules text (ISU + USFS, the shared search from rules-hub.js, unchanged)
    o.append('<div class="ks-rules-search" role="search" data-ks-index="%s"><label class="ks-rules-search-label" for="ks-rules-q">Search Resources: pages for every discipline, and the Solo Ice Dance rules text (ISU + USFS Solo Dance Series 2027)</label>'
             '<input id="ks-rules-q" type="search" autocomplete="off" spellcheck="false" placeholder="Skating skills, Ten-Fox, tempo calculator, twizzle, GOE…" aria-controls="ks-rules-results" aria-describedby="ks-res-pstatus ks-rules-status">'
             '<div class="ks-res-pages" hidden><h3 class="ks-res-rh">Pages</h3><p id="ks-res-pstatus" class="ks-res-pstatus" aria-live="polite"></p>'
             '<ul id="ks-res-plist" class="ks-res-plist"></ul><button type="button" class="ks-res-pmore" hidden></button></div>'
             '<h3 class="ks-res-rh ks-res-rh--rules" hidden>Solo Ice Dance rules text <span>ISU + USFS Solo Dance Series 2027</span></h3>'
             '<p id="ks-rules-status" class="ks-rules-status" aria-live="polite"></p><ul id="ks-rules-results" class="ks-rules-results" role="listbox" aria-label="Search results"></ul></div>' % ISU_INDEX)
    for gid, title, intro, cards, links in GROUPS:
        o.append('<section class="ks-rules-block-sec ks-res-group ks-res-group--%s" id="%s"><h2>%s</h2><p class="ks-res-intro">%s</p>' % (gid, gid, esc(title), esc(intro)))
        if cards:
            o.append('<ul class="ks-res-systems">')
            for src, badge, t, url, facts, docs in cards:
                o.append('<li class="ks-res-sys ks-res-sys--%s"><a href="%s"><span class="ks-src ks-src--%s">%s</span><span class="ks-res-sys-t">%s</span><span class="ks-res-sys-f">%s</span><span class="ks-res-sys-d">%s</span></a></li>'
                         % (src, esc(url), src, esc(badge), esc(t), esc(facts), esc(docs)))
            o.append('</ul>')
        o.append('<ul class="ks-res-studio">')
        for label, url, note in links:
            ext = url.startswith("http")
            o.append('<li><a href="%s"%s>%s</a><span>%s</span></li>' % (esc(url), ' rel="noopener"' if ext else "", esc(label), esc(note)))
        o.append('</ul></section>')
    o.append('<p class="ks-rules-disclaimer">Krigor Studio is not affiliated with the International Skating Union or U.S. Figure Skating. The official documents always prevail.</p>')
    o.append(pages_index.html_block(GROUPS))
    o.append('</div>')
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
/* hover: one rule for all cards in rules-hub.css (v2.18) */
.ks-rules-hub .ks-res-sys .ks-src{align-self:flex-start}
.ks-rules-hub .ks-res-sys-t{font-weight:700;font-size:19px;line-height:1.25}
.ks-rules-hub .ks-res-sys-f{font-size:15px;line-height:1.45}
.ks-rules-hub .ks-res-sys-d{margin-top:auto;padding-top:6px;font-size:13px;color:#555;border-top:1px dashed #d9e2e4}
.ks-rules-hub .ks-res-studio li{display:grid;grid-template-columns:minmax(0,18em) minmax(0,1fr);gap:2px 24px;padding:10px 4px;margin:0;border-top:1px solid #eef2f3}
.ks-rules-hub .ks-res-studio a{font-weight:600;color:#0F6E6A}
.ks-rules-hub .ks-res-studio span{color:#444;font-size:15px}
.ks-rules-hub .ks-res-systems{grid-template-columns:repeat(2,minmax(0,1fr));margin-bottom:12px}
.ks-rules-hub .ks-res-jump{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.ks-rules-hub .ks-res-jump a{display:inline-block;padding:8px 14px;border:1px solid var(--ks-rules-border,#d9e2e4);border-radius:999px;font-weight:600;color:#0F6E6A;text-decoration:none;background:#fff}
.ks-rules-hub .ks-res-jump a:hover,.ks-rules-hub .ks-res-jump a:focus-visible{border-color:#0F6E6A}
.ks-rules-hub .ks-res-group{scroll-margin-top:90px}
.ks-rules-hub .ks-res-group h2{display:flex;align-items:center;gap:10px}
.ks-rules-hub .ks-res-group h2::before{content:"";width:6px;height:1.1em;border-radius:3px;background:#0F6E6A}
.ks-rules-hub .ks-res-group--solo-ice-dance h2::before{background:#1F3A93}
.ks-rules-hub .ks-res-group--general h2::before{background:#8A8F98}
@media (max-width:860px){.ks-rules-hub .ks-res-systems{grid-template-columns:minmax(0,1fr)}}
@media (max-width:640px){.ks-rules-hub .ks-res-studio li{grid-template-columns:minmax(0,1fr)}}
@media print{.ks-rules-hub .ks-res-sys a{border-top-width:2px}}
""" + pages_index.CSS + """
</style>"""

def jsonld():
    items = [(t, SITE + u) for g in GROUPS for (_, _, t, u, _, _) in g[3]] + [(l, SITE + u if u.startswith("/") else u) for g in GROUPS for (l, u, _) in g[4]]
    seen, lst = set(), []
    for n, u in items:
        if u in seen: continue
        seen.add(u); lst.append({"@type": "ListItem", "position": len(lst) + 1, "name": n, "url": u})
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + "/resources#page", "url": SITE + "/resources", "name": "Figure Skating Resources", "inLanguage": "en",
         "description": "Figure skating resources grouped by discipline: Ice Dance (ISU Ice Dance Handbooks, U.S. Figure Skating test pattern dances), Solo Ice Dance (ISU and U.S. Solo Dance Series 2027 rules) and general tools — Skater’s Choice timing chart, music tempo calculator, test session finder, Skating Skills diagrams.",
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE}, "mainEntity": {"@type": "ItemList", "itemListElement": lst}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                                                        {"@type": "ListItem", "position": 2, "name": "Resources", "item": SITE + "/resources"}]}]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    out = CSS + "\n" + page() + "\n" + jsonld()
    open(os.path.join(HERE, "dist", "resources.html"), "w").write(out)
    print("dist/resources.html", len(out))
