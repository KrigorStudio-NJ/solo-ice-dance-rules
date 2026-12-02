# Russian translation and plain-language notes

The English page HTML in Squarespace stays canonical (indexed, official wording).
`assets/rules-hub.js` adds a switch **Official (EN) · Русский · Простыми словами** to pages listed in
`I18N_PAGES` and loads `data/i18n/<page>.ru.json` from the same commit only when a Russian mode is chosen.

- `src/<page>.json` — English units extracted from the page (`extract.py`): headings by section id, items by element id, unique table cells.
- `tr/<page>.py` — the translation: `HEADINGS`, `ITEMS`, `CELLS` (same order as `src`), `PLAIN` (notes per rule id), `PLAIN_SECTIONS`.
- `build_i18n.py <page>` — validates ids/cell counts and writes `data/i18n/<page>.ru.json` (cells keyed by normalised text, as the browser sees them).

Conventions: ISU defined terms (Twizzle, Level, Basic Level, Feature, Fall, Interruption, Technical Panel, element names…) stay in English inside the Russian text.
Plain-language notes use everyday Russian and are always labelled "Пояснение Krigor Studio, не текст ISU". The official English text prevails.
After adding a page: add it to `I18N_PAGES` in `assets/rules-hub.js`, commit, bump the commit hash in Code Injection.
