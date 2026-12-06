# Solo Ice Dance Rules Hub — krigorstudio.com

Shared front-end assets and build sources for the ISU Solo Ice Dance rules section at
<https://www.krigorstudio.com/solo-ice-dance-rules>.

The pages themselves live in Squarespace (one Code Block per page, the rule text is in the HTML).
This repository holds what every page shares, served through jsDelivr:

| File | What it is |
|---|---|
| `assets/rules-hub.css` | Readable stylesheet (source of truth). Every selector is scoped to `.ks-rules-hub`. |
| `assets/rules-hub.min.css` | Minified build of the stylesheet — **this is what the site loads**. |
| `assets/rules-hub.js` | Progressive enhancement: copy-link buttons, table of contents, filters, search, GA4 search events. |
| `data/search-index.json` | Search index: Levels of Difficulty v5.0 (358 records) + Requirements v4.1 (371 records). |
| `build/requirements-v4.1/` | Python sources that generate the Requirements v4.1 pages and their index records. |
| `build/levels-v5.0/` | Editorial corrections applied to the Levels v5.0 pages and index. |
| `tools/minify_css.py` | Rebuilds `rules-hub.min.css` from `rules-hub.css`. |

## CDN URLs

The site loads files pinned to a **commit hash** (immutable on jsDelivr; `@main` is cached for up to 12 h):

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@<COMMIT>/assets/rules-hub.min.css">
<script defer src="https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@<COMMIT>/assets/rules-hub.js"></script>
```

These two lines live once in Squarespace → Website Tools → Code Injection → Header
(block "SOLO ICE DANCE RULES HUB"). The search box on the hub page loads
`https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@<COMMIT>/data/search-index.json`
through its `data-ks-index` attribute. The page Code Blocks contain only page HTML (and, on the
Requirements pages, a small page-specific `<style>` plus JSON-LD).

Current release: **v2.5.0 = `bb56a5c39bcb89d8dd1dcdfc6fac136b7fbcd0ef`** (2026-12-06) — adds the USFS Solo Dance Series 2027 section (`/usfs-solo-dance`, 12 pages, sources in `build/usfs-solo-2027/`) and the ISU / USFS source badges.

## Releasing a change

1. Edit `assets/rules-hub.css` / `assets/rules-hub.js` / `data/search-index.json`.
2. `python3 tools/minify_css.py`
3. Commit and push to `main`; note the new commit hash.
4. Replace the old hash with the new one in the Code Injection header (2 URLs) and, if the index
   changed, in the hub page's `data-ks-index`.
5. Check a rules page and the hub search in a private window.

## Analytics (GA4, property G-Y7MKTHYNMV)

`rules-hub.js` sends:

| Event | Parameters | When |
|---|---|---|
| `search` | `search_term`, `results_count`, `search_page` | Once per settled query (1.5 s pause, blur, or a result opened) |
| `select_content` | `content_type=rules_search_result`, `item_id`, `search_term`, `result_position`, `search_page` | A search result is opened |

`search_term` appears in GA4's built-in *Search terms* reporting. To report on zero-result queries,
register `results_count` (and optionally `search_page`, `result_position`) as event-scoped custom
dimensions/metrics in GA4 → Admin → Custom definitions.

## Sources

Official documents: ISU Communication — *Requirements for International Solo Ice Dance 2026/27* (v4.1)
and *Levels of Difficulty and Guidelines for Marking GOE, Solo Ice Dance 2026/27* (v5.0), published on isu.org.
Obvious typos are corrected on the site; each page lists its corrections in an "Editorial corrections" block.

## Notice

Unofficial reference; the official ISU wording always prevails. See [NOTICE.md](NOTICE.md).

## ISU Ice Dance Handbooks 2026/27 (`/ice-dance-handbooks`)

A second section built with the same CSS/JS: the ISU *Handbook for Judges and Referees — Ice Dance 2026/27*
and the *Handbook for Ice Dance Technical Panel 2026/27* (isu.org → Figure Skating Rules → Handbooks Ice Dance).

| Path | What it is |
|---|---|
| `build/handbooks-2026-27/content.py` | Transcription of both handbooks (11 chapter pages) + editorial corrections |
| `build/handbooks-2026-27/build.py` | `KS_COMMIT=<commit> python3 build.py` → `dist/body/<slug>.html` (one Code Block each), `dist/hub.html`, `data/handbooks-index.json` |
| `assets/handbooks/*.webp` | Pattern diagrams extracted from the ISU PDFs (© ISU, credited on the page) |
| `i18n/tr/_hb_ru.py`, `i18n/build_hb.py` | Russian translation + plain-language notes → `data/i18n/hb-<slug>.ru.json` |

Pages carry `data-ks-section="handbooks"`, `data-ks-doc="jr|tp|both"` and `data-page="hb-<slug>"`; the JS then uses
`data/handbooks-index.json` for search, `documents.handbook-jr/-tp` and `handbooksChangelog` from `data/meta.json`.
The ISU monitor also watches the Handbooks Ice Dance page.
