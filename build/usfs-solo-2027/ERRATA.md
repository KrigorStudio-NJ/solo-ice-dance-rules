# 2027 Solo Dance Series Handbook V1 (11/4/2026) — verification log

Method: text layer + `tools/pdf_marks.py` (drawn-line detection of underline = new for 2027 and strikethrough = removed),
plus visual check of image pages (17, 92, 93, 98, 99). Timing chart pp. 98–99 transcribed to `data/timing-chart-v2.0.csv`
and cross-checked against every diagram page (47–77).

## Resolved by strikethrough (not real contradictions — the struck text is deleted)
| Page | Struck text | Meaning |
|---|---|---|
| 11, 12 | "stops, pattern retrogressions, loops" (ChSt, Juvenile/Intermediate) | one retrogression or loop now permitted |
| 11, 12, 13 | "up to **one** two (2) steps" (SqTw) | two steps between Twizzles |
| 38 | "(except for Juvenile and Intermediate levels)" — stops in ChSt | 5-sec stop limit applies to all |
| 41 | "1.0 for Juvenile through Novice" | Illegal element = −2.0 for all categories (matches pp. 91, 96) |
| 46, 63, 69 | "An interruption cannot drop the level below a Level 1 if 75%…" | level can go to Base (matches p. 5) |

## Open inconsistencies (show as editorial notes, do not silently fix)
| Page | Issue |
|---|---|
| 41 vs 97 | p. 41 bans all Illusions; deduction chart p. 97 lists "Illusions of more than one rotation" (ISU wording). p. 5 says U.S. ban on illusions of any kind remains → p. 97 looks stale. |
| 17 | Senior FD: "Three (2) Different Choreographic Elements" — number unclear (Junior = Two). |
| 59 | Viennese Waltz "Maximum sequence time 0:35.7" — Timing chart p. 99: :23.4 (35.7 is the Argentine Tango value). |
| 48, 72, 75, 59 | Diagrams say ±3 BPM for Dutch, Willow, Starlight, Viennese Waltz, but the min/max sequence times correspond to ±2 BPM (European Waltz does use ±3). |
| 98 | Austrian Waltz: 147 beats/sequence vs 24 measures × 6 = 144. |
| 41 | "ChSl, ChSt and CDE for 20227". |
| 55 | "Kay Point 2". |
| 58 | "0:025.2". |
| 62 | Midnight Blues Section 1 = steps 5–15 but "# of Steps 16". |
| 91 | "Date Operator". |
| 41 | "(including introductions or exist)" → exit. |
| 17 | Superscript "1st/2nd" detected as strike by the line detector — false positive. |

## Detector notes
Table rows on pp. 22, 34, 69 are reported as underlined (cell borders hugging text) — check visually before marking "new".
