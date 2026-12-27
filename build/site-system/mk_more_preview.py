"""Variation Dances preview: EN pages + RU pages rendered statically (RU = same block structure from content_ru/faq_ru)."""
import os, sys, re
sys.path.insert(0, "/home/claude/solo-ice-dance-rules/build/usfs-solo-2027"); os.chdir("/home/claude/solo-ice-dance-rules/build/usfs-solo-2027")
os.environ["KS_COMMIT"] = "PREVIEW"
import build, content, content_ru, faq_ru
_pager = build.pager
build.pager = lambda pg: _pager(pages[pg["slug"]])
out = "/home/claude/solo-ice-dance-rules/build/site-system/more-preview"; os.makedirs(out + "/assets/diagrams/usfs", exist_ok=True)
slugs = ["tango-fiesta", "foxtrot", "paso-doble-novice", "westminster-waltz", "golden-waltz", "tango-canasta", "tango-fiesta-shadow", "willow-waltz", "foxtrot-shadow", "american-waltz", "starlight-waltz", "argentine-tango", "tea-time-foxtrot"]
pages = {p["slug"]: p for p in content.ALL_PAGES}
html = []
for lang in ("en", "ru"):
    for s in slugs:
        pg = pages[s]
        if lang == "ru":
            pg = dict(pg); pg.update(content_ru.PAGES[s]); build.FAQ[s + "__ru"] = faq_ru.FAQ_RU[s]
            saved = build.FAQ[s]; build.FAQ[s] = faq_ru.FAQ_RU[s]
        build.CUR["slug"] = s; b = build.level_page(pg)
        if lang == "ru": build.FAQ[s] = saved
        b = re.sub(r"<script type=\"application/ld\+json\">.*?</script>", "", b, flags=re.S)
        html.append('<div class="pv-sep" id="%s-%s">%s · %s</div>%s' % (lang, s, lang.upper(), pg.get("short", pg["title"]), b))
nav = " · ".join('<a href="#%s-%s">%s %s</a>' % (l, s, l.upper(), s.replace("-", " ")) for l in ("en", "ru") for s in slugs)
doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Combined and Shadow dances 2027 — preview</title><meta name="claude:search" content="Preview of thirteen reference pages on the USFS Solo Ice Dance Combined and Shadow pattern dances for 2027 (Appendices C and D), in English and Russian. Each page shows a redrawn pattern diagram, Key Points, level thresholds and music timing. A rulebook-style reference for skaters and coaches.">'
       '<link rel="stylesheet" href="rules-hub.min.css"><style>body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;background:#fff}.pv{max-width:1100px;margin:0 auto;padding:16px}'
       '.pv-sep{margin:48px 0 16px;padding:10px 14px;background:#111;color:#fff;font:600 13px/1.3 system-ui;border-radius:8px}.pv-nav{font:13px/1.8 system-ui;padding:12px;background:#f4f4f5;border-radius:8px}'
       '.ks-var-fig img{max-width:100%;height:auto;max-height:90vh;width:auto;display:block;margin:0 auto}</style></head><body><div class="pv">'
       '<p class="pv-nav"><b>Preview — Combined (Appendix C) and Shadow (Appendix D) dances 2027 (13 pages, EN + RU). Links to other pages of the site do not work in the preview.</b><br>' + nav + '</p>' + "".join(html) + '</div></body></html>')
doc = doc.replace(build.CDN, "")
open(out + "/index.html", "w").write(doc)
import shutil
shutil.copy("/home/claude/solo-ice-dance-rules/assets/rules-hub.min.css", out + "/rules-hub.min.css")
for f in os.listdir("/home/claude/solo-ice-dance-rules/assets/diagrams/usfs"): shutil.copy("/home/claude/solo-ice-dance-rules/assets/diagrams/usfs/" + f, out + "/assets/diagrams/usfs/" + f)
print(len(doc) // 1024, "KB")
