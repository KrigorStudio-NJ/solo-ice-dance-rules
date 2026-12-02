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

Always load a **tagged version**, never `@main` (jsDelivr caches branches for up to 12 h; a tag is immutable):

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@v1.0.0/assets/rules-hub.min.css">
<script defer src="https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@v1.0.0/assets/rules-hub.js"></script>
```

Search index (used by the search box via `data-ks-index`):
`https://cdn.jsdelivr.net/gh/KrigorStudio-NJ/solo-ice-dance-rules@v1.0.0/data/search-index.json`

## Releasing a change

1. Edit `assets/rules-hub.css` / `assets/rules-hub.js` / `data/search-index.json`.
2. `python3 tools/minify_css.py`
3. Commit, then tag: `git tag v1.0.1 && git push origin main --tags`.
4. In Squarespace → Website Tools → Code Injection (Header), bump the version in the two URLs above,
   and in the hub page's search box bump `data-ks-index`.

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
