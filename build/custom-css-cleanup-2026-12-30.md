# Custom CSS cleanup — 30.12.2026 (owner asked)
Site: Pages → Website Tools → Custom CSS. Compiled before: static1…/custom-css/…/6/custom.css; after: …/7/custom.css. Source 9200 → 7972 chars.

Removed (no effect anywhere — checked all 256 sitemap pages):
- table.blueTable rules (8 blocks incl. -moz/-webkit gradients): 0 tables with class blueTable on the site. Comment renamed «Базовый стиль таблиц».
- `height: 0%` on table (percentage height with auto parent = no effect).
- `position: relative; left: 0` on table caption (zero offset; captions have no positioned children; caption boxes identical before/after).
Merged duplicates (same selector declared twice):
- `.BlogList-item-title { color: #14191b !important }` folded into the later `.BlogList-item-title` rule.

Kept on purpose:
- table base / caption / ≤1000px horizontal scroll: used by ~420 tables on 90 pages.
- Form, newsletter, system-button rules: Squarespace renders these dynamically (forms, cart, lightbox); no static match but needed when they appear.
- `.Footer .sqs-block-html a`: no footer HTML blocks now; harmless link style for the footer.
- #ks-post-cta: element is created by site-wide script on blog posts.
- `font-family: Futura PT` on table: cells already get futura-pt from the template (our-skaters uses inline Arial), so no visible effect today; left as is.

Verification: computed styles of all table/caption/th/td and blog-list elements, old CSS (v6) vs new (v7), at 1300 and 600 px on levels chart, beginners, our-skaters, rules senior, USFS foxtrot, /blog: 0 differences except caption position relative→static (no layout change).
