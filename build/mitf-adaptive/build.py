#!/usr/bin/env python3
"""Krigor Studio — /adaptive-skating-moves-in-the-field on the ks-rules-hub system.
Output: dist/page.html — the whole page as ONE Squarespace Code Block (styles in rules-hub.css, behaviour in rules-hub.js → mitfHub).
Without JS everything is readable: overview lists, every move with its diagram and description.
Run: python3 build.py"""
import html, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import CDN, LEVELS  # noqa: E402

SITE = "https://www.krigorstudio.com"
PATH = "/adaptive-skating-moves-in-the-field"
TITLE = "Adaptive Skating Moves in the Field"
esc = lambda s: html.escape(s, quote=True)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower().replace("’", "")).strip("-")


def img_url(path, w=None):
    return CDN + path + ("?format=%dw" % w if w else "")


def desc_html(paras):
    """paragraphs; '• x' lines become one list; 'OR' becomes a separator between alternatives"""
    out, items = [], []
    for p in paras:
        if p.startswith("•"):
            items.append(p.lstrip("• ").strip()); continue
        if items:
            out.append('<ul class="ks-mitf-parts">' + "".join("<li>%s</li>" % esc(i) for i in items) + "</ul>"); items = []
        if p.strip().upper() == "OR":
            out.append('<p class="ks-mitf-or"><span>or</span></p>')
        else:
            out.append("<p>%s</p>" % esc(p))
    if items:
        out.append('<ul class="ks-mitf-parts">' + "".join("<li>%s</li>" % esc(i) for i in items) + "</ul>")
    return "".join(out)


def model():
    lv = []
    for name, moves in LEVELS:
        L = {"name": name, "id": "adaptive-" + slug(name), "old": "Adaptive Skating %s Moves in the Field" % name, "moves": []}
        for i, (mname, path, w, h, paras) in enumerate(moves, 1):
            L["moves"].append({"name": mname, "id": slug(mname), "n": i, "img": path, "w": w, "h": h, "paras": paras})
        lv.append(L)
    return lv


def page(lv):
    total = sum(len(L["moves"]) for L in lv)
    o = ['<div class="ks-rules-hub ks-mitf" data-rules-hub data-ks-mitf data-ks-section="mitf" data-page="mitf-adaptive">']
    o.append('<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/figure-skating">Resources</a></li>'
             '<li aria-current="page">Adaptive Skating Moves in the Field</li></ol></nav>')
    o.append('<header class="ks-rules-hero ks-mitf-hero"><span class="ks-src ks-src--usfs">U.S. Figure Skating · Adaptive Skating tests</span>'
             '<h1>%s</h1>' % TITLE +
             '<p class="ks-rules-lead">All %d Moves in the Field of the U.S. Figure Skating adaptive skating tests, from Pre-Bronze to Gold — '
             'the pattern diagram and the description of every move. Open any diagram full screen to read the edges.</p>' % total +
             '<p class="ks-mitf-legend"><b>Diagram labels:</b> R/L — right/left foot · F/B — forward/backward · O/I — outside/inside edge '
             '(LFO = left forward outside) · XS — cross stroke · CE — change of edge.</p></header>')
    # overview: the table of contents, by test level (phones: becomes tabs)
    o.append('<nav class="ks-mitf-overview" aria-label="Moves by test level"><h2 class="ks-mitf-overview-t">Choose your test</h2><div class="ks-mitf-cols">')
    for L in lv:
        o.append('<section class="ks-mitf-col" data-level="%s"><h3><a href="#%s">%s</a> <small>%d moves</small></h3><ol class="ks-mitf-moves">'
                 % (esc(L["id"]), esc(L["id"]), esc(L["name"]), len(L["moves"])))
        for m in L["moves"]:
            o.append('<li><a href="#%s" data-id="%s"><span class="ks-mitf-n">%d</span><span class="ks-mitf-name">%s</span></a></li>'
                     % (esc(m["id"]), esc(m["id"]), m["n"], esc(m["name"])))
        o.append("</ol></section>")
    o.append("</div></nav>")
    o.append('<aside class="ks-bridge ks-bridge--hub" aria-label="Testing or competing this season?"><p class="ks-bridge-t">Testing or competing this season?</p><ul>'
             '<li><span class="ks-bridge-tag ks-bridge-tag--test">Test sessions</span> <a href="https://finder.krigorstudio.com/" rel="noopener">Find a USFS test session near you — virtual and in person.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--isu">ISU · Solo Ice Dance</span> <a href="/solo-ice-dance-rules">International Solo Ice Dance rules: requirements, levels, GOE, by category.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--usfs">USFS · Solo Dance Series 2027</span> <a href="/usfs-solo-dance">U.S. Figure Skating Solo Dance Series 2027: levels, pattern dances, deductions.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--isu">ISU · Ice Dance</span> <a href="/ice-dance-handbooks">ISU Ice Dance (couples) officials’ handbooks 2026/27: GOE, components, calling, deductions.</a></li>'
            '<li><span class="ks-bridge-tag ks-bridge-tag--test">USFS · Ice Dance tests</span> <a href="/pattern-dance-descriptions-charts">USFS pattern dance tests: descriptions and charts by test.</a></li></ul></aside>')
    # body: rail (desktop) + levels
    o.append('<div class="ks-mitf-layout"><nav class="ks-mitf-rail" aria-label="On this page"><p class="ks-mitf-rail-t">On this page</p><ol>')
    for L in lv:
        o.append('<li><a href="#%s" class="ks-mitf-rail-l">%s</a><ol>' % (esc(L["id"]), esc(L["name"])))
        for m in L["moves"]:
            o.append('<li><a href="#%s">%s</a></li>' % (esc(m["id"]), esc(m["name"])))
        o.append("</ol></li>")
    o.append("</ol></nav><div class=\"ks-mitf-main\">")
    for L in lv:
        o.append('<section class="ks-mitf-level" id="%s" data-old-id="%s" aria-labelledby="%s-h"><h2 id="%s-h">%s <span class="ks-mitf-level-sub">Adaptive Moves in the Field · %d moves</span></h2>'
                 % (esc(L["id"]), esc(L["old"]), esc(L["id"]), esc(L["id"]), esc(L["name"]), len(L["moves"])))
        for m in L["moves"]:
            alt = "Pattern diagram: %s — Adaptive Skating %s Moves in the Field" % (m["name"], L["name"])
            o.append('<article class="ks-mitf-move" id="%s" data-old-id="%s" data-level="%s" aria-labelledby="%s-h">'
                     % (esc(m["id"]), esc(m["name"]), esc(L["id"]), esc(m["id"])))
            o.append('<figure class="ks-mitf-fig"><a class="ks-mitf-zoom" href="%s" data-w="%d" data-h="%d">'
                     '<img src="%s" srcset="%s 300w, %s 500w, %s 750w, %s 1000w" sizes="(min-width: 768px) 300px, 70vw" width="%d" height="%d" alt="%s" loading="lazy" decoding="async">'
                     '<span class="ks-mitf-zoom-hint" aria-hidden="true">Full screen</span></a></figure>'
                     % (esc(img_url(m["img"], 1500)), m["w"], m["h"], esc(img_url(m["img"], 500)), esc(img_url(m["img"], 300)), esc(img_url(m["img"], 500)),
                        esc(img_url(m["img"], 750)), esc(img_url(m["img"], 1000)), m["w"], m["h"], esc(alt)))
            o.append('<div class="ks-mitf-text"><p class="ks-mitf-kicker">%s · %d of %d</p><h3 id="%s-h">%s</h3><div class="ks-mitf-desc">%s</div></div></article>'
                     % (esc(L["name"]), m["n"], len(L["moves"]), esc(m["id"]), esc(m["name"]), desc_html(m["paras"])))
        o.append("</section>")
    o.append("</div></div>")
    # sponsor: the site's own "Our sponsor" blocks follow the Code Block on every hub page
    o.append('<p class="ks-rules-disclaimer">Diagrams and descriptions follow the U.S. Figure Skating adaptive skating Moves in the Field tests. '
             'Krigor Studio is not affiliated with U.S. Figure Skating; the current USFS rulebook always prevails.</p></div>')
    return "".join(o)


def jsonld(lv):
    items, pos = [], 0
    for L in lv:
        for m in L["moves"]:
            pos += 1
            items.append({"@type": "ListItem", "position": pos, "url": SITE + PATH + "#" + m["id"],
                          "item": {"@type": "CreativeWork", "name": m["name"], "url": SITE + PATH + "#" + m["id"],
                                   "educationalLevel": "Adaptive Skating " + L["name"],
                                   "description": " ".join(p for p in m["paras"] if p.upper() != "OR").replace("• ", "")[:300],
                                   "image": {"@type": "ImageObject", "contentUrl": img_url(m["img"]), "width": m["w"], "height": m["h"],
                                             "caption": "Pattern diagram: %s" % m["name"]}}})
    g = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + PATH + "#page", "url": SITE + PATH, "name": TITLE, "inLanguage": "en",
         "description": "All 18 U.S. Figure Skating adaptive Moves in the Field, Pre-Bronze to Gold: the pattern diagram and description of every move.",
         "about": {"@type": "Thing", "name": "Adaptive figure skating Moves in the Field tests"},
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": SITE},
         "breadcrumb": {"@id": SITE + PATH + "#crumbs"},
         "mainEntity": {"@type": "ItemList", "name": TITLE, "numberOfItems": pos, "itemListElement": items}},
        {"@type": "BreadcrumbList", "@id": SITE + PATH + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Resources", "item": SITE + "/figure-skating"},
            {"@type": "ListItem", "position": 3, "name": TITLE, "item": SITE + PATH}]}]}
    return '<script type="application/ld+json">%s</script>' % json.dumps(g, ensure_ascii=False).replace("</", "<\\/")


if __name__ == "__main__":
    lv = model()
    os.makedirs(os.path.join(HERE, "dist"), exist_ok=True)
    out = page(lv) + "\n" + jsonld(lv)
    open(os.path.join(HERE, "dist", "page.html"), "w").write(out)
    print("dist/page.html", len(out), "moves", sum(len(L["moves"]) for L in lv))
