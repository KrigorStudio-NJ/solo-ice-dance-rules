# -*- coding: utf-8 -*-
"""USFS 2027 Solo Dance Series — structured reference (owner decision 2026-12-06):
facts in our own words + short quotes, every item linked to its page in the USFS PDF.
Markup: **bold**, "\n" = new line, "• " = bullet, [new] = marked as new for 2027 (underlined in the Handbook),
{{q:...}} = short verbatim quote from the Handbook."""

DOC = {
    "title": "2027 Solo Dance Series Handbook",
    "publisher": "U.S. Figure Skating",
    "version": "V1", "issued": "2026-11-04", "asof": "November 4, 2026 (V1)", "pages": 99,
    "url": "https://usfigureskating.org/documents/2026/11/10/2027_Solo_Dance_Series_Handbook.pdf",
}
USFS_PAGE = "https://usfigureskating.org/sports/2025/9/10/icedance-solodance-rules-resources.aspx"

def sec(id, title, page, *blocks, level=2): return {"id": id, "title": title, "page": page, "level": level, "blocks": list(blocks)}
def p(text, page): return {"k": "p", "text": text, "page": page}
def bullets(rows, page): return {"k": "bullets", "rows": rows, "page": page}
def kv(rows, page): return {"k": "kv", "rows": rows, "page": page}
def table(head, rows, page, caption=None): return {"k": "table", "head": head, "rows": rows, "page": page, "caption": caption}
def note(text, page=None, kind="studio"): return {"k": "note", "text": text, "page": page, "kind": kind}

LEVEL_PAGES = []

# ------------------------------------------------------------------ JUVENILE (sample page)
LEVEL_PAGES.append({
  "slug": "juvenile", "title": "Juvenile Combined Event", "short": "Juvenile",
  "lead": "Pattern Dance (Tango Fiesta) + Free Dance 1:30. Eligibility, Key Point, Free Dance elements, levels and deductions for the 2027 Solo Dance Series.",
  "pages": (9, 11),
  "sections": [
    sec("juv-glance", "At a glance", 11,
      kv([
        ("Segments", "Pattern Dance + Free Dance. Results of both segments are combined."),
        ("Pattern Dance", "**Tango Fiesta**, 2 sequences, all competitors skate the same steps. Max **Level 2**."),
        ("Free Dance", "**1:30 ± 10 seconds**. Five required elements. Max **Level 2**."),
        ("Music", "Skater’s Choice for the Pattern Dance (108 BPM ± 2); any music with a rhythmic beat for the Free Dance."),
        ("Final", "Top 6 per Section (total IJS score) are invited to the National Solo Dance Final, after at least 2 Series competitions in this event."),
        ("Deductions", "Half of the Junior/Senior values — except Illegal Elements, which stay at −2.0."),
      ], 11)),
    sec("juv-elig", "Who can enter", 9,
      table(["Must have passed (either)", "Must NOT have passed"], [
        ["Preliminary Pattern Dance test\n— or —\nBronze Free Dance test",
         "• Silver Pattern Dance test or higher\n• a Free Dance test above Bronze\n• Pre-Gold Skating Skills test or higher"],
      ], 9, caption="Test requirements (standard-track tests; solo or partnered)"),
      bullets([
        "Test status is assessed **as of April 1, 2027**, or on the day the skater submits the Series registration — whichever is earlier. (p. 9)",
        "No age limit for Juvenile (the age rule applies only to Pre-Juvenile). (p. 9)",
        "A skater may **skate up one level** in all events. (p. 5)",
        "After competing at a level in any earlier Series, a skater may not register for a lower level. (p. 5)",
      ], 5)),
    sec("juv-pd", "Pattern Dance: Tango Fiesta", 64,
      kv([
        ("Sequences", "2 sequences, Solo Series Steps (all competitors skate the same steps)"),
        ("Tempo", "108 beats per minute ± 2 · Tango 4/4 · 8 measures of 4 beats per sequence"),
        ("Sequence time", "minimum 0:17.5 · maximum 0:18.1"),
        ("Maximum skating time", "1:10 — timed from the first movement until the skater stops completely"),
        ("Start", "Judges’ left side, unless the rules for the dance say otherwise"),
        ("Key Point 1", "**Step 8, RFOI-sw** — correct edges, correct change of edge, correct timing"),
        ("Maximum level", "Level 2"),
      ], 64),
      table(["Level", "Requirement", "Steps needed (of 16 per sequence)"], [
        ["Base", "50% of the Pattern Dance Element completed", "8"],
        ["Level 1", "75% completed", "12"],
        ["Level 2", "75% completed **and** the Key Point correctly executed", "12 + Key Point"],
      ], 21, caption="How the level is called"),
      bullets([
        "[new] An interruption can now lower the level down to Base, even if 75% of the pattern was completed: −1 level for an interruption of one measure or less (“<”), −2 levels for more than one measure (“<<”). (pp. 5, 20)",
        "A sequence with less than 50% of the steps is ignored. (p. 20)",
        "Touching the ice with the hand(s) at any time during a pattern dance is an illegal element. (p. 6)",
      ], 20),
      note("Music is the skater’s choice: vocal or orchestral, within ±2 BPM of 108, and in tango style. Upload one track per event and bring a labelled backup CD to the rink. (p. 8)", 8, kind="rule")),
    sec("juv-fd", "Free Dance requirements", 11,
      table(["Element", "Requirement"], [
        ["Duration & music", "1:30 ± 10 s. Music must have a rhythmic beat (up to 10 s without a beat at the beginning or end, and another 10 s during the program). Vocal music allowed."],
        ["Edge Element", "One Short Edge Element, held **3–8 seconds**. (Types: Spiral, Crouch, Spread Eagle, Ina Bauer.)"],
        ["Dance Spin", "One Dance Spin, on the spot, on one foot, with or without change of foot. Flying spins or flying entries are illegal."],
        ["Choreographic Character Step Sequence (ChSt)", "On the **short axis**, started with a stop or skidding movement, barrier to barrier.\n[new] One retrogression or loop is now permitted.\n[new] Touching the ice with the hand(s) on purpose is an illegal element."],
        ["Sequential Twizzles (SqTw)", "Two Twizzles one after the other, [new] with up to **two** steps in between (was one)."],
        ["Maximum level", "Level 2"],
      ], 11)),
    sec("juv-new", "What changed for Juvenile in 2027", 11,
      bullets([
        "ChSt: one retrogression or loop permitted; the earlier ban on stops, retrogressions and loops is struck out. (p. 11)",
        "SqTw: up to two steps between the Twizzles instead of one. (p. 11)",
        "Stops in the ChSt: the 5-second limit now applies to every level — the exception for Juvenile and Intermediate is struck out. (p. 38)",
        "Illegal elements: −2.0 for every category — the reduced −1.0 for Juvenile to Novice is struck out. (pp. 41, 96)",
        "Pattern Dance interruption can lower the level to Base. (p. 5)",
        "Music and theme must be age appropriate for Novice and below. (p. 4)",
      ], 11),
      note("Changes are taken from the underlined and struck-through text in the Handbook (V1). Krigor Studio summary — the Handbook prevails.", None)),
    sec("juv-ded", "Deductions for Juvenile", 96,
      table(["Deduction", "Junior/Senior value", "Juvenile"], [
        ["Fall", "−1.0 per fall", "−0.5"],
        ["Program time violation", "−1.0 per 5 s short or over", "−0.5"],
        ["Pattern Dance tempo (music)", "−1.0", "−0.5"],
        ["Extended Edge Element (> 8 s)", "−1.0", "−0.5"],
        ["Late start (30 s – 1 min)", "−1.0", "−0.5"],
        ["Costume / decoration falls on the ice", "−1.0", "−0.5"],
        ["Music requirements", "−2.0", "−1.0"],
        ["Extra Element (ExEl)", "−1.0", "−0.5"],
        ["**Illegal Element / Movement / Pose**", "−2.0", "**−2.0** (not halved)"],
      ], 96, caption="Juvenile values = half of the chart, per the note on pp. 91 and 96"),
      note("The Juvenile column is our calculation from the Handbook rule “half the normal deductions … with the exception of Illegal Elements”. Interruption deductions follow the same chart (p. 96).", 96)),
  ],
})
