#!/usr/bin/env python3
"""Official documents library page (/official-documents) — one card per official PDF our rules pages are built on.

Source of truth: data/library.json (versions, dates, pages and sizes read from the PDFs themselves; see
claude/document-library-verification.md). Output: build/library/dist/body.html (the Code Block) and dist/seo.json.
Usage: python3 build/library/build.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "dist")
URL = "https://krigorstudio.com/official-documents"
D = json.load(open(os.path.join(ROOT, "data", "library.json"), encoding="utf-8"))


def esc(s):
    return html.escape(s, quote=True)


def size(b):
    """Decimal units, as the federations print them (USFS: “27.5 MB”)."""
    if b >= 1_000_000:
        return "%.1f MB" % (b / 1_000_000)
    return "%d KB" % round(b / 1000)


def card(g, d):
    facts = [("Version", d["version"]), ("Date", d["date"]), ("Pages", str(d["pages"])), ("File", "PDF · " + size(d["bytes"]))]
    facts = [(k, v) for k, v in facts if v and v != "—"]
    ours = "".join('<li><a href="%s">%s</a></li>' % (esc(u), esc(t)) for t, u in d["ours"])
    note = '<p class="ks-lib-note">%s</p>' % esc(d["note"]) if d.get("note") else ""
    return (
        '<article class="ks-lib-doc" id="%s">' % esc(d["id"]) +
        '<p class="ks-lib-cover">%s</p>' % esc(d["cover"]) +
        '<h3 class="ks-lib-title">%s</h3>' % esc(d["title"]) +
        '<dl class="ks-lib-facts">%s</dl>' % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(k), esc(v)) for k, v in facts) +
        '<p class="ks-lib-actions"><a class="ks-lib-btn" href="%s" target="_blank" rel="noopener">Open the PDF · %s ↗</a>'
        '<a class="ks-lib-link" href="%s" target="_blank" rel="noopener">%s ↗</a></p>' % (esc(d["pdf"]), size(d["bytes"]), esc(d["official"]), esc(d["official_label"])) +
        note +
        '<div class="ks-lib-ours"><p class="ks-lib-ours-h">On our site</p><ul>%s</ul></div>' % ours +
        "</article>")


def jsonld():
    items = []
    for g in D["groups"]:
        for d in g["docs"]:
            pub = "International Skating Union" if g["src"] == "isu" else "U.S. Figure Skating"
            it = {"@type": "DigitalDocument", "name": d["title"], "url": d["pdf"], "encodingFormat": "application/pdf",
                  "contentSize": size(d["bytes"]), "publisher": {"@type": "Organization", "name": pub}}
            if d["version"] != "—":
                it["version"] = d["version"]
            items.append({"@type": "ListItem", "position": len(items) + 1, "item": it})
    return {"@context": "https://schema.org", "@type": "CollectionPage", "@id": URL, "url": URL,
            "name": "Official rule documents 2026–27: ISU and U.S. Figure Skating",
            "dateModified": D["checked"],
            "publisher": {"@type": "Organization", "name": "Krigor Studio", "url": "https://krigorstudio.com/"},
            "mainEntity": {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": items}}


CSS = """<style>
.ks-rules-hub .ks-src--lib{background:#2F3A45;color:#fff}
.ks-rules-hub .ks-lib-group{margin:0 0 40px}
.ks-rules-hub .ks-lib-group>p{margin:0 0 16px;color:var(--ks-rules-muted,#5C6366);max-width:68ch}
.ks-rules-hub .ks-lib-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}
.ks-rules-hub .ks-lib-doc{border:1px solid var(--ks-rules-border,#d9e2e2);border-radius:12px;padding:18px 18px 16px;background:#fff;display:flex;flex-direction:column;gap:10px}
.ks-rules-hub .ks-lib-cover{margin:0;font-size:13px;letter-spacing:.02em;color:var(--ks-rules-muted,#5C6366)}
.ks-rules-hub .ks-lib-title{margin:0;font-size:19px;line-height:1.3}
.ks-rules-hub .ks-lib-facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 16px;margin:0}
.ks-rules-hub .ks-lib-facts div{min-width:0}
.ks-rules-hub .ks-lib-facts dt{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--ks-rules-muted,#5C6366)}
.ks-rules-hub .ks-lib-facts dd{margin:2px 0 0;font-weight:600}
.ks-rules-hub .ks-lib-actions{display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center;margin:4px 0 0}
.ks-rules-hub .ks-lib-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:10px;background:var(--ks-rules-link,#0F6E6A);color:#fff!important;font-weight:700;text-decoration:none}
.ks-rules-hub .ks-lib-btn:hover{filter:brightness(1.1)}
.ks-rules-hub .ks-lib-link{display:inline-flex;align-items:center;min-height:44px}
.ks-rules-hub .ks-lib-note{margin:0;font-size:15px;padding:10px 12px;border-left:3px solid var(--ks-rules-gold,#c9a227);background:var(--ks-rules-ice-2,#f2f7f7)}
.ks-rules-hub .ks-lib-ours{border-top:1px solid var(--ks-rules-border,#d9e2e2);padding-top:10px;margin-top:auto}
.ks-rules-hub .ks-lib-ours-h{margin:0 0 4px;font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--ks-rules-muted,#5C6366)}
.ks-rules-hub .ks-lib-ours ul{margin:0;padding:0;list-style:none}
.ks-rules-hub .ks-lib-ours li{margin:0}
.ks-rules-hub .ks-lib-ours a{display:inline-flex;align-items:center;min-height:32px}
@media (max-width:640px){.ks-rules-hub .ks-lib-grid{grid-template-columns:1fr}.ks-rules-hub .ks-lib-btn{width:100%;justify-content:center}}
@media print{.ks-rules-hub .ks-lib-btn{background:none;color:inherit!important;padding:0;min-height:0}}
</style>"""


def body():
    total = sum(len(g["docs"]) for g in D["groups"])
    toc = "".join('<li><a href="#%s">%s</a></li>' % (g["id"], esc(g["title"])) for g in D["groups"])
    groups = "".join(
        '<section class="ks-rules-block-sec ks-lib-group" id="%s"><h2>%s</h2><p>%s</p><div class="ks-lib-grid">%s</div></section>'
        % (g["id"], esc(g["title"]), esc(g["intro"]), "".join(card(g, d) for d in g["docs"]))
        for g in D["groups"])
    return (CSS +
        '<div class="ks-rules-hub" data-rules-hub data-ks-section="library" data-ks-search="off" data-ks-prov="off" data-page="library">'
        '<nav class="ks-rules-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/resources">Resources</a></li>'
        '<li aria-current="page">Official documents</li></ol></nav>'
        '<header class="ks-rules-head">'
        '<span class="ks-src ks-src--lib" data-short="ISU + USFS · 2026–27">ISU + U.S. Figure Skating · Official documents · 2026–27</span>'
        '<h1>Official Rule Documents 2026–27: ISU and U.S. Figure Skating</h1>'
        '<p class="ks-rules-lead">The %d official PDFs our rules pages are built on. For each: the version and date printed in the document, '
        'the number of pages and the file size, a direct link to the PDF and to the page where the federation publishes it, and our pages based on it.</p>'
        '<p class="ks-rules-head-meta">Checked against the files on %s: version, date, pages and size are taken from the PDFs themselves. '
        'File sizes in MB and KB (1 MB = 1,000,000 bytes). If a federation replaces a file, this page is updated.</p>'
        '</header>'
        '<nav class="ks-lib-toc" aria-label="On this page"><ul class="ks-rules-list">%s</ul></nav>'
        '%s'
        '<footer class="ks-rules-foot"><p>Krigor Studio links to the official files of the International Skating Union and U.S. Figure Skating; '
        'the documents belong to their publishers. Krigor Studio is not affiliated with or endorsed by the ISU or U.S. Figure Skating.</p></footer>'
        '</div>'
        '<script type="application/ld+json">%s</script>'
        % (total, D["checked_ui"], toc, groups, json.dumps(jsonld(), ensure_ascii=False)))


SEO = {"title": "Official Rule Documents 2026–27 — ISU & U.S. Figure Skating PDFs",
       "description": "All 9 official PDFs for ISU and USFS ice dance and solo ice dance 2026–27: version, date, pages and file size, with direct links."}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    b = body()
    open(os.path.join(OUT, "body.html"), "w", encoding="utf-8").write(b)
    json.dump(SEO, open(os.path.join(OUT, "seo.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("body.html", len(b), "| seo title", len(SEO["title"]), "desc", len(SEO["description"]))
