#!/usr/bin/env python3
"""Category pages (Basic / Intermediate / Advanced Novice, Junior, Senior) for the Solo Ice Dance Rules Hub.

Each page collects, for one category, the official ISU blocks from the General Rules and Requirements v4.1
(rendered exactly like the canonical pages, same ids and PDF page links) plus links to the Levels v5.0 chapters
for the elements that category skates (data/xlinks.json). Nothing is retyped: every block comes from content.py.

Output: dist/categories/<slug>.html (code-block body) and dist/categories/<slug>.ru.json (Russian, merged from
the translations of the same blocks + the few page-specific strings below).
Usage: python3 build_categories.py  (reads ../solo-ice-dance-rules/data for xlinks + i18n)
"""
import json, os, re, html
import build as B

REPO = os.environ.get("KS_REPO", "/home/claude/solo-ice-dance-rules")
OUT = os.path.join(B.ROOT, "dist", "categories"); os.makedirs(OUT, exist_ok=True)
esc = B.esc; BASE = B.BASE
LEVELS_URL = "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Fansite/Figure-Skating/2026-2027/Events/Solo-Ice-Dance/Documents/Final-PDF-of-2026-2027-International-Solo-Ice-Dance-Levels-Version-5-1787309713-4613.pdf"

# at-a-glance values: same facts as the verified summary on competition-requirements (sections 1.1.2, 1.2, 1.9, 2-4)
CATS = [
 {"key": "bn", "slug": "basic-novice", "name": "Basic Novice",
  "glance": [("Age", "has not reached 14 before July 1 preceding the competition"), ("Segments", "2 Pattern Dances + Free Dance"),
             ("Pattern Dances", "Willow Waltz, Tango Fiesta (2 sequences each) — up to Level 2"), ("Free Dance", "1:30 ± 10 s · up to Level 1"),
             ("Component factors", "PD 0.70 · FD 1.00 · PD score ×0.5")],
  "groups": [("cat-age", "Age and competition segments", ["req-1-1-2", "req-1-2"]),
             ("cat-pd", "Pattern Dances", ["req-2-1-1", "req-2-1-4", "req-bn-pd", "req-pd-ww", "req-pd-tf"]),
             ("cat-fd", "Free Dance", ["req-bn-fd"]),
             ("cat-warmup", "Warm-up", ["req-2-1-6", "req-2-1-7", "req-2-1-8"]),
             ("cat-scoring", "Scoring and deductions", ["req-1-9", "req-1-5"])]},
 {"key": "in", "slug": "intermediate-novice", "name": "Intermediate Novice",
  "glance": [("Age", "has not reached 16 before July 1 preceding the competition"), ("Segments", "2 Pattern Dances + Free Dance"),
             ("Pattern Dances", "Foxtrot, American Waltz (2 sequences each) — 2 Key Points, up to Level 3"), ("Free Dance", "1:50 ± 10 s · up to Level 2"),
             ("Component factors", "PD 0.70 · FD 1.00 · PD score ×0.75")],
  "groups": [("cat-age", "Age and competition segments", ["req-1-1-2", "req-1-2"]),
             ("cat-pd", "Pattern Dances", ["req-2-1-2", "req-2-1-4", "req-in-pd", "req-pd-fox", "req-pd-aw"]),
             ("cat-fd", "Free Dance", ["req-in-fd"]),
             ("cat-warmup", "Warm-up", ["req-2-1-6", "req-2-1-7", "req-2-1-8"]),
             ("cat-scoring", "Scoring and deductions", ["req-1-9", "req-1-5"])]},
 {"key": "an", "slug": "advanced-novice", "name": "Advanced Novice",
  "glance": [("Age", "has reached 10 and has not reached 18 before July 1 preceding the competition"), ("Segments", "2 Pattern Dances + Free Dance"),
             ("Pattern Dances", "Paso Doble + Choreographic Exit, Blues (2 sequences each) — 3 Key Points, up to Level 4"), ("Free Dance", "2:20 ± 10 s · up to Level 3"),
             ("Component factors", "PD 0.93 · FD 1.33 · PD score ×1.0")],
  "groups": [("cat-age", "Age and competition segments", ["req-1-1-2", "req-1-2"]),
             ("cat-pd", "Pattern Dances", ["req-2-1-3", "req-2-1-4", "req-an-pd", "req-pd-paso", "req-pd-blues"]),
             ("cat-fd", "Free Dance", ["req-an-fd"]),
             ("cat-warmup", "Warm-up", ["req-2-1-6", "req-2-1-7", "req-2-1-8"]),
             ("cat-scoring", "Scoring and deductions", ["req-1-9", "req-1-5"])]},
 {"key": "jr", "slug": "junior", "name": "Junior",
  "glance": [("Age", "has reached 13 and has not reached 21 before July 1 preceding the competition"), ("Segments", "Rhythm Dance + Free Dance"),
             ("Rhythm Dance", "2:50 ± 10 s, “Rhythm and Waltz”, PDE Westminster Waltz (1WW + 2WW)"), ("Free Dance", "3:00 ± 10 s"),
             ("Component factors", "RD 1.33 · FD 2.00")],
  "groups": [("cat-age", "Age and competition segments", ["req-1-1-2", "req-1-2"]),
             ("cat-rd", "Rhythm Dance", ["req-jr-rd", "req-pd-jr"]),
             ("cat-fd", "Free Dance", ["req-jr-fd"]),
             ("cat-warmup", "Warm-up", ["req-2-1-7", "req-2-1-8"]),
             ("cat-scoring", "Scoring and deductions", ["req-1-9", "req-1-5"])]},
 {"key": "sr", "slug": "senior", "name": "Senior",
  "glance": [("Age", "has reached 17 before July 1 preceding the competition"), ("Segments", "Rhythm Dance + Free Dance"),
             ("Rhythm Dance", "2:50 ± 10 s, “Rhythm and Waltz”, CDE, PDE Golden Waltz A-Steps 33–20"), ("Free Dance", "3:30 ± 10 s"),
             ("Component factors", "RD 1.33 · FD 2.00")],
  "groups": [("cat-age", "Age and competition segments", ["req-1-1-2", "req-1-2"]),
             ("cat-rd", "Rhythm Dance", ["req-sr-rd", "req-pd-sr"]),
             ("cat-fd", "Free Dance", ["req-sr-fd"]),
             ("cat-warmup", "Warm-up", ["req-2-1-7", "req-2-1-8"]),
             ("cat-scoring", "Scoring and deductions", ["req-1-9", "req-1-5"])]},
]
RU = {  # page-specific strings (everything else comes from the existing translations of the same ISU blocks)
 "Age and competition segments": "Возраст и сегменты соревнований", "Pattern Dances": "Pattern Dances", "Rhythm Dance": "Rhythm Dance",
 "Free Dance": "Free Dance", "Warm-up": "Разминка", "Scoring and deductions": "Оценка и вычеты",
 "Levels for your elements": "Levels для ваших элементов", "At a glance": "Коротко",
 "Age": "Возраст", "Segments": "Сегменты", "Component factors": "Коэффициенты компонентов",
}
RU_GLANCE = {
 "has not reached 14 before July 1 preceding the competition": "до 1 июля перед соревнованием ещё нет 14 лет",
 "has not reached 16 before July 1 preceding the competition": "до 1 июля перед соревнованием ещё нет 16 лет",
 "has reached 10 and has not reached 18 before July 1 preceding the competition": "до 1 июля перед соревнованием уже есть 10 лет и ещё нет 18",
 "has reached 13 and has not reached 21 before July 1 preceding the competition": "до 1 июля перед соревнованием уже есть 13 лет и ещё нет 21",
 "has reached 17 before July 1 preceding the competition": "до 1 июля перед соревнованием уже есть 17 лет",
 "2 Pattern Dances + Free Dance": "2 Pattern Dances + Free Dance", "Rhythm Dance + Free Dance": "Rhythm Dance + Free Dance",
 "Willow Waltz, Tango Fiesta (2 sequences each) — up to Level 2": "Willow Waltz, Tango Fiesta (по 2 круга) — до Level 2",
 "Foxtrot, American Waltz (2 sequences each) — 2 Key Points, up to Level 3": "Foxtrot, American Waltz (по 2 круга) — 2 Key Points, до Level 3",
 "Paso Doble + Choreographic Exit, Blues (2 sequences each) — 3 Key Points, up to Level 4": "Paso Doble + Choreographic Exit, Blues (по 2 круга) — 3 Key Points, до Level 4",
 "1:30 ± 10 s · up to Level 1": "1:30 ± 10 с · до Level 1", "1:50 ± 10 s · up to Level 2": "1:50 ± 10 с · до Level 2",
 "2:20 ± 10 s · up to Level 3": "2:20 ± 10 с · до Level 3", "3:00 ± 10 s": "3:00 ± 10 с", "3:30 ± 10 s": "3:30 ± 10 с",
 "PD 0.70 · FD 1.00 · PD score ×0.5": "PD 0.70 · FD 1.00 · оценка PD ×0.5", "PD 0.70 · FD 1.00 · PD score ×0.75": "PD 0.70 · FD 1.00 · оценка PD ×0.75",
 "PD 0.93 · FD 1.33 · PD score ×1.0": "PD 0.93 · FD 1.33 · оценка PD ×1.0", "RD 1.33 · FD 2.00": "RD 1.33 · FD 2.00",
 "2:50 ± 10 s, “Rhythm and Waltz”, PDE Westminster Waltz (1WW + 2WW)": "2:50 ± 10 с, «Rhythm and Waltz», PDE Westminster Waltz (1WW + 2WW)",
 "2:50 ± 10 s, “Rhythm and Waltz”, CDE, PDE Golden Waltz A-Steps 33–20": "2:50 ± 10 с, «Rhythm and Waltz», CDE, PDE Golden Waltz A-Steps 33–20",
}

def find(sid):
    for pg in B.PAGES:
        for s in pg["sections"]:
            if s["id"] == sid: return pg, s
    raise KeyError(sid)

def section_html(sid):
    pg, s = find(sid)
    o, _ = B.render_section(s, pg)
    # inside a category group every ISU section is one level below the group heading (h3)
    o = re.sub(r'^<section([^>]*)><h\d class="ks-rules-h">(.*?)</h\d>', r'<section\1><h3 class="ks-rules-h">\2</h3>', o, count=1, flags=re.S)
    canon = '<p class="ks-cat-canon"><a href="%s/%s#%s">Full section on “%s” →</a></p>' % (BASE, pg["slug"], sid, esc(pg["short"]))
    return o.replace("</section>", canon + "</section>", 1) if o.endswith("</section>") and o.count("</section>") == 1 else o + canon, pg, s

def glance_html(c):
    rows = "".join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (esc(k), esc(v)) for k, v in c["glance"])
    return ('<section class="ks-rules-summary ks-cat-glance" id="cat-glance"><h2 class="ks-rules-h">At a glance</h2>'
            '<div class="ks-rules-table-wrap"><table class="ks-rules-table ks-rules-kv">%s</table></div>'
            '<p class="ks-rules-note">Krigor Studio summary of the sections below; the ISU wording and the official PDFs always prevail.</p></section>') % rows

def levels_html(c, xl):
    chs = [(ch, xl["chapters"][ch], [r for r in rows if r["cat"] == c["name"]]) for ch, rows in xl["back"].items()]
    chs = [x for x in chs if x[2]]
    lis = "".join('<li><a href="%s/%s"><strong>%s</strong></a> <span class="ks-cat-seg">%s</span></li>' % (
        BASE, ch, esc(title), esc(" · ".join(sorted({r["seg"] for r in rows}, key=lambda s: s != "RD")))) for ch, title, rows in chs)
    extra = ('<li><a href="%s/basic-principles"><strong>Basic Principles of Calling</strong></a></li>'
             '<li><a href="%s/falls-illegal-elements"><strong>Falls and Illegal Elements</strong></a></li>'
             '<li><a href="%s/goe-program-components"><strong>GOE &amp; Program Components</strong></a></li>'
             '<li><a href="%s/deductions-symbols"><strong>Deduction chart and symbols</strong></a></li>') % (BASE, BASE, BASE, BASE)
    return ('<section class="ks-rules-section" id="cat-levels"><h2 class="ks-rules-h">Levels for your elements</h2>'
            '<p id="cat-levels-p1">Level features for the elements this category skates, from the ISU <em>Technical Rules and Level Requirements</em> v5.0, and the scoring chapters.</p>'
            '<ul class="ks-cat-levels">%s%s</ul></section>') % (lis, extra)

def build_cat(c, i, xl):
    prev = CATS[i - 1] if i else None; nxt = CATS[i + 1] if i + 1 < len(CATS) else None
    parts, toc, src_pages, used = [glance_html(c)], ['<li class="ks-rules-toc-l2"><a href="#cat-glance">At a glance</a></li>'], set(), []
    for gid, gtitle, sids in c["groups"]:
        inner = []
        sub = []
        for sid in sids:
            o, pg, s = section_html(sid); inner.append(o); used.append((pg["slug"], sid)); src_pages.add(pg["slug"])
            sub.append('<li class="ks-rules-toc-l3"><a href="#%s">%s</a></li>' % (sid, esc(B.plain(s["title"]))))
        parts.append('<section class="ks-rules-section ks-cat-group" id="%s"><h2 class="ks-rules-h">%s</h2>%s</section>' % (gid, esc(gtitle), "".join(inner)))
        toc.append('<li class="ks-rules-toc-l2"><a href="#%s">%s</a></li>' % (gid, esc(gtitle)) + "".join(sub))
    parts.append(levels_html(c, xl)); toc.append('<li class="ks-rules-toc-l2"><a href="#cat-levels">Levels for your elements</a></li>')
    title = "%s — Solo Ice Dance 2026/27" % c["name"]
    lead = ("Everything %s skaters need for the 2026/27 season on one page: age, segments, %s, Free Dance requirements, warm-up, "
            "scoring and links to the Levels for each element. Collected from the official ISU documents.") % (
            c["name"], "Pattern Dances with diagrams" if c["key"] in ("bn", "in", "an") else "Rhythm Dance and the Pattern Dance Element diagram")
    url = "https://krigorstudio.com%s/%s" % (BASE, c["slug"])
    pager = '<nav class="ks-rules-pager" aria-label="Categories">%s<a class="ks-rules-pn ks-rules-pn--all" href="%s">Back to All Rules</a>%s</nav>' % (
        '<a class="ks-rules-pn ks-rules-pn--prev" href="%s/%s" rel="prev"><span>Previous category</span>%s</a>' % (BASE, prev["slug"], prev["name"]) if prev else "<span></span>",
        BASE + "#ks-rules-categories",
        '<a class="ks-rules-pn ks-rules-pn--next" href="%s/%s" rel="next"><span>Next category</span>%s</a>' % (BASE, nxt["slug"], nxt["name"]) if nxt else "<span></span>")
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://krigorstudio.com/"},
            {"@type": "ListItem", "position": 2, "name": "Solo Ice Dance Rules", "item": "https://krigorstudio.com" + BASE},
            {"@type": "ListItem", "position": 3, "name": c["name"], "item": url}]},
        {"@type": "TechArticle", "headline": title, "description": lead, "inLanguage": "en", "url": url,
         "audience": {"@type": "Audience", "audienceType": "%s solo ice dance skaters and coaches" % c["name"]},
         "isBasedOn": [
            {"@type": "DigitalDocument", "name": B.DOC["title"] + ", Season 2026/27, Version 4.1", "url": B.DOC["url"], "publisher": {"@type": "Organization", "name": "International Skating Union"}},
            {"@type": "DigitalDocument", "name": "International Solo Ice Dance Competition Guidelines — Technical Rules and Level Requirements, Season 2026/27, Version 5.0", "url": LEVELS_URL, "publisher": {"@type": "Organization", "name": "International Skating Union"}}],
         "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": "https://krigorstudio.com/"},
         "about": ["Solo Ice Dance", c["name"], "ISU", "Season 2026/27"]}]}
    body = (
      '<style>%s%s</style>\n' % (B.EXTRA_CSS, CAT_CSS) +
      '<div class="ks-rules-hub" data-rules-hub data-page="%s" data-ks-category="%s">' % (c["slug"], c["key"]) +
      '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="%s">Solo Ice Dance Rules</a></li><li aria-current="page">%s</li></ol></nav>' % (BASE, esc(c["name"])) +
      '<header class="ks-rules-head"><span class="ks-rules-season">Season 2026/27 · %s</span><h1>%s</h1><p class="ks-rules-lead">%s</p>' % (esc(c["name"]), esc(title), esc(lead)) +
      '<p class="ks-rules-head-meta">Sources: <a href="%s" target="_blank" rel="noopener">General Rules and Requirements v4.1</a> (August 5, 2026) · <a href="%s" target="_blank" rel="noopener">Technical Rules and Level Requirements v5.0</a> (August 6, 2026)</p></header>' % (B.DOC["url"], LEVELS_URL) +
      '<nav class="ks-cat-switch" aria-label="Categories"><ul>%s</ul></nav>' % "".join(
          '<li><a href="%s/%s"%s>%s</a></li>' % (BASE, x["slug"], ' aria-current="page"' if x is c else "", esc(x["name"])) for x in CATS) +
      '<div class="ks-rules-layout"><nav class="ks-rules-toc" aria-label="On this page"><button type="button" class="ks-rules-toc-toggle" aria-expanded="false" hidden>On this page</button><p class="ks-rules-toc-title">On this page</p><ol>%s</ol></nav>' % "".join(toc) +
      '<article class="ks-rules-content">%s</article></div>' % "".join(parts) +
      '<footer class="ks-rules-foot"><p class="ks-rules-source">Sources: ISU, <a href="%s" target="_blank" rel="noopener">%s</a>, Version 4.1, and <a href="%s" target="_blank" rel="noopener">Technical Rules and Level Requirements</a>, Version 5.0, Season 2026/27. '
      'ISU text reproduced as published on the full pages linked from each section; obvious typos are corrected there and listed under “Editorial corrections”. Krigor Studio is not affiliated with or endorsed by the ISU. Always verify the applicable season’s official communication before competition.</p>%s</footer></div>\n' % (B.DOC["url"], esc(B.DOC["title"]), LEVELS_URL, pager) +
      '<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))
    return body, used, title, lead

CAT_CSS = (
  ".ks-rules-hub .ks-cat-switch ul{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0 0 20px;padding:0;}"
  ".ks-rules-hub .ks-cat-switch a{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid var(--ks-rules-border);border-radius:999px;text-decoration:none;color:var(--ks-rules-navy);font-weight:600;font-size:14px;background:#fff;}"
  ".ks-rules-hub .ks-cat-switch a[aria-current=page]{background:var(--ks-rules-navy);border-color:var(--ks-rules-navy);color:#fff;}"
  ".ks-rules-hub .ks-cat-group{margin-top:28px;}"
  ".ks-rules-hub .ks-cat-group>.ks-rules-h{font-size:24px;border-bottom:2px solid var(--ks-rules-border);padding-bottom:6px;}"
  ".ks-rules-hub .ks-cat-canon{margin:6px 0 0;font-size:14px;}"
  ".ks-rules-hub .ks-cat-canon a{color:var(--ks-rules-muted);}"
  ".ks-rules-hub .ks-cat-levels{list-style:none;margin:8px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:8px;}"
  ".ks-rules-hub .ks-cat-levels a{display:block;padding:10px 14px;border:1px solid var(--ks-rules-border);border-radius:10px;text-decoration:none;color:var(--ks-rules-navy);background:#fff;}"
  ".ks-rules-hub .ks-cat-levels li{display:flex;flex-direction:column;}"
  ".ks-rules-hub .ks-cat-levels a:hover{background:var(--ks-rules-ice);}"
  ".ks-rules-hub .ks-cat-seg{font-size:12px;color:var(--ks-rules-muted);margin:2px 0 0 14px;}"
  ".ks-rules-hub .ks-cat-glance th[scope=row]{width:30%;}"
)

def ru_json(c, used, title, lead):
    src = {}
    for slug in {u[0] for u in used}:
        src[slug] = json.load(open(os.path.join(REPO, "data", "i18n", slug + ".ru.json"), encoding="utf-8"))
    d = {"v": 1, "page": c["slug"], "source": "Krigor Studio unofficial translation", "h1": "%s — Solo Ice Dance 2026/27" % c["name"],
         "lead": ("Всё, что нужно фигуристам %s на сезон 2026/27, на одной странице: возраст, сегменты, %s, требования к Free Dance, разминка, "
                  "оценка и ссылки на Levels для каждого элемента. Собрано из официальных документов ISU.") % (
                  c["name"], "Pattern Dances со схемами" if c["key"] in ("bn", "in", "an") else "Rhythm Dance и схема Pattern Dance Element"),
         "headings": {}, "items": {}, "cells": {}, "plain": {}, "plainSections": {}}
    for slug, sid in used:
        s = src[slug]
        for k, v in s["headings"].items():
            if k == sid or k.startswith(sid + "-"): d["headings"][k] = v
        for k, v in s["items"].items():
            if k.startswith(sid + "-"): d["items"][k] = v
        for k, v in s.get("plain", {}).items():
            if k.startswith(sid + "-"): d["plain"][k] = v
        if sid in s.get("plainSections", {}): d["plainSections"][sid] = s["plainSections"][sid]
        d["cells"].update(s["cells"])
    for gid, gtitle, _ in c["groups"]: d["headings"][gid] = RU[gtitle]
    d["headings"]["cat-glance"] = RU["At a glance"]; d["headings"]["cat-levels"] = RU["Levels for your elements"]
    d["items"]["cat-levels-p1"] = "Признаки уровней для элементов этой категории — из ISU <em>Technical Rules and Level Requirements</em> v5.0 — и главы об оценке."
    for k, v in c["glance"]:
        d["cells"][k] = RU.get(k, k); d["cells"][v] = RU_GLANCE[v]
    return d

def main():
    B.apply_corrections()
    xl = json.load(open(os.path.join(REPO, "data", "xlinks.json"), encoding="utf-8"))
    for i, c in enumerate(CATS):
        body, used, title, lead = build_cat(c, i, xl)
        open(os.path.join(OUT, c["slug"] + ".html"), "w", encoding="utf-8").write(body)
        d = ru_json(c, used, title, lead)
        json.dump(d, open(os.path.join(OUT, c["slug"] + ".ru.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print("%-20s %7d bytes  sections %d  ru items %d headings %d" % (c["slug"], len(body), len(used), len(d["items"]), len(d["headings"])))

if __name__ == "__main__":
    main()
