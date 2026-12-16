#!/usr/bin/env python3
"""Build data/i18n/usfs-<slug>.ru.json for the USFS pages from build/usfs-solo-2027/content_ru.py + faq_ru.py.
Renders the English and the Russian page with the same build code, then pairs them in a browser (Playwright):
items by id, headings by section id, table cells by position (key = English cell text, as rules-hub.js reads it).
Stops if the two versions differ in structure. Usage: python3 tools/i18n_usfs.py"""
import asyncio, copy, json, os, sys
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "usfs-solo-2027")
sys.path.insert(0, HERE)
import build, content
from content_ru import PAGES
from faq_ru import FAQ_RU, PLAIN
from playwright.async_api import async_playwright

JS = r'''() => {
  const root = document.querySelector('[data-rules-hub]'), norm = t => String(t).replace(/\s+/g, ' ').trim();
  const clean = (el, extra) => { const x = el.cloneNode(true); x.querySelectorAll('.ks-rules-meta, .ks-rules-anchor, .ks-ded-v, .ks-xl' + (extra || '')).forEach(m => m.remove()); return x; };
  const items = {};
  [...root.querySelectorAll('.ks-rules-content [id]')].filter(e => !e.matches('section, tr, table, div.ks-rules-table-block, .ks-calc, .ks-calc *')).forEach(e => {
    items[e.id] = clean(e.querySelector(':scope > .ks-rules-body') || e).innerHTML.trim(); });
  const heads = {};
  root.querySelectorAll('.ks-rules-section').forEach(s => { const h = s.querySelector(':scope > .ks-rules-h'); if (h) heads[s.id] = clean(h).innerHTML.trim(); });
  const cells = [...root.querySelectorAll('table caption, table th, table td')].filter(c => !c.closest('.ks-calc')).map(c => [norm(clean(c).textContent), clean(c).innerHTML.trim()]);
  return { h1: clean(root.querySelector('h1')).innerHTML.trim(), lead: clean(root.querySelector('.ks-rules-lead')).innerHTML.trim(), items, heads, cells };
}'''

async def main():
    REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
    en_pages = {pg["slug"]: pg for pg in content.ALL_PAGES}
    async with async_playwright() as p:
        b = await p.chromium.launch(); page = await b.new_page()
        async def grab(html):
            await page.set_content('<meta charset="utf-8">' + html); return await page.evaluate(JS)
        for slug, ru in PAGES.items():
            en_pg = en_pages[slug]
            ru_pg = dict(copy.deepcopy(en_pg), title=ru["title"], lead=ru["lead"], sections=ru["sections"])
            build.CUR.update(slug=slug, lang="en")   # build helpers depend on the page and language (e.g. chart_alt)
            en = await grab(build.level_page(en_pg))
            saved = build.FAQ
            build.FAQ = dict(saved); build.FAQ[slug] = FAQ_RU[slug]
            assert len(FAQ_RU[slug]) == len(saved[slug]), (slug, "faq count")
            pager = build.pager; build.pager = lambda pg: ""   # the pager is not translated
            build.CUR["lang"] = "ru"
            r = await grab(build.level_page(ru_pg)); build.FAQ = saved; build.pager = pager; build.CUR["lang"] = "en"
            assert set(en["items"]) == set(r["items"]), (slug, "items", set(en["items"]) ^ set(r["items"]))
            assert set(en["heads"]) == set(r["heads"]), (slug, "headings")
            assert len(en["cells"]) == len(r["cells"]), (slug, "cells", len(en["cells"]), len(r["cells"]))
            r["heads"] = {k: ("Частые вопросы" if k.endswith("-faq") else v) for k, v in r["heads"].items()}
            cells, clash = {}, []
            for (k, _), (_, v) in zip(en["cells"], r["cells"]):
                if k in cells and cells[k] != v: clash.append(k); continue
                cells[k] = v
            cells = {k: v for k, v in cells.items() if build.re.sub(r"<[^>]+>", "", v).strip() != k}  # identical text: nothing to translate
            plain = {k: build.inline(v) for k, v in PLAIN.get(slug, {}).items()}
            assert all(k in en["heads"] for k in plain), (slug, "plain ids")
            out = {"v": 1, "page": "usfs-" + slug, "source": "Krigor Studio unofficial translation of the USFS 2027 Solo Dance Series Handbook",
                   "h1": r["h1"], "lead": r["lead"], "headings": r["heads"], "items": r["items"], "cells": cells, "plainSections": plain}
            json.dump(out, open(os.path.join(REPO, "data", "i18n", "usfs-%s.ru.json" % slug), "w"), ensure_ascii=False, indent=1)
            print("%-22s items %3d  cells %3d  plain %2d%s" % (slug, len(r["items"]), len(cells), len(plain), ("  clashes: %s" % clash[:3]) if clash else ""))
        await b.close()

if __name__ == "__main__": asyncio.run(main())
