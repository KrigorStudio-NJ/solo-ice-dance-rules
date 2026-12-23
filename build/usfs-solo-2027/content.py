# -*- coding: utf-8 -*-
"""USFS 2027 Solo Dance Series — structured reference (owner decision 2026-12-06):
facts in our own words + short quotes, every item linked to its page in the USFS PDF.
Markup: **bold**, "\n" = new line, "• " = bullet, [new] = marked as new for 2027 (underlined in the Handbook),
{{q:...}} = short verbatim quote from the Handbook."""

DOC = {
    "title": "2027 Solo Dance Series Handbook",
    "publisher": "U.S. Figure Skating",
    "version": "V2", "issued": "2026-12-14", "asof": "V2, last updated December 14, 2026", "pages": 101,
    "url": "https://usfigureskating.org/documents/2026/11/10/2027_Solo_Dance_Series_Handbook.pdf",
    # The usfigureskating.org /documents/ URL is an HTML viewer page, so "#page=N" is ignored there.
    # The file itself (same sha256) is served as application/pdf from the USFS CDN; page links use it.
    "pdf": "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/11/10/2027_Solo_Dance_Series_Handbook.pdf",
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
      ], [21, 64], caption="How the level is called"),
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
      note("Changes are taken from the underlined and struck-through text in the Handbook; rules changed after the first edition (V2: December 7 and 14, 2026) are printed in red. Krigor Studio summary — the Handbook prevails.", None)),
    sec("juv-ded", "Deductions for Juvenile", 96),
  ],
})

# ------------------------------------------------------------------ shared pieces
def lvl_table(max_level, steps, kp_word="the Key Point", page=21, n_kp=None):
    """Level chart for Pattern Dance Elements (p. 21). steps = (base, 75%, 90%, total)."""
    b, s75, s90, tot = steps
    rows = [["Base", "50% of the Pattern Dance Element completed", str(b)],
            ["Level 1", "75% completed", str(s75)],
            ["Level 2", "75% completed **and** 1 Key Point correctly executed", "%d + 1 Key Point" % s75]]
    if max_level >= 3: rows.append(["Level 3", "90% completed **and** 2 Key Points correctly executed", "%d + 2 Key Points" % s90])
    if max_level >= 4: rows.append(["Level 4", "100% completed without interruption **and** 3 Key Points correctly executed", "%d + 3 Key Points" % tot])
    return table(["Level", "Requirement", "Steps needed (of %d per sequence)" % tot], rows, page, caption="How the level is called (up to Level %d)" % max_level)

PD_NOTES = lambda page: bullets([
    "[new] An interruption can lower the level down to Base, even if 75% of the pattern was completed: −1 level for one measure or less (“<”), −2 levels for more than one measure (“<<”). (pp. 5, 20)",
    "A sequence with less than 50% of the steps is ignored. (p. 20)",
    "Touching the ice with the hand(s) at any time during a pattern dance is an illegal element. (p. 6)",
], page)

def deductions(level_name, half=True):
    rows = [["Fall", "−1.0 per fall"], ["Program time violation", "−1.0 per 5 s short or over"], ["Pattern Dance / PDE tempo", "−1.0"],
            ["Extended Edge Element (short > 8 s, combination > 13 s)", "−1.0"], ["Late start (30 s – 1 min)", "−1.0"],
            ["Costume / decoration falls on the ice", "−1.0"], ["Costume / prop violation (panel majority)", "−1.0"],
            ["Music requirements (panel majority)", "−2.0"], ["Choreography restrictions, e.g. stops (panel majority)", "−1.0"],
            ["Extra Element (ExEl)", "−1.0"], ["Interruption 10–20 s / 20–30 s / 30–40 s", "−1.0 / −2.0 / −3.0"],
            ["**Illegal Element / Movement / Pose**", "−2.0"]]
    if not half:
        return table(["Deduction", level_name], rows, 96, caption="Deductions — full values (pp. 96–97)")
    def h(v):
        if "Illegal" in v[0]: return "**−2.0** (not halved)"
        return " / ".join("−%s" % ("%.1f" % (float(x.strip().lstrip("−").split()[0]) / 2)) for x in v[1].split("/")) + (" per fall" if "fall" in v[1] else "") + (" per 5 s" if "per 5 s" in v[1] else "")
    return table(["Deduction", "Junior/Senior value", level_name], [[r[0], r[1], h(r)] for r in rows], 96,
                 caption="%s values = half of the chart, except Illegal Elements (pp. 91, 96)" % level_name)

HALF_NOTE = note("The halved column is our calculation from the Handbook rule: deductions for Pre-Juvenile to Novice are “half the normal deductions for Junior/Senior” — Illegal Elements stay at −2.0. (pp. 91, 96)", 96)
FD_MUSIC = "Music must have a rhythmic beat (up to 10 s without a beat at the beginning or end, and another 10 s during the program). Vocal music allowed; it must suit ice dance as a sport discipline."
EDGE_SHORT = "One Short Edge Element, held **3–8 seconds**. Types: Spiral, Crouch, Spread Eagle, Ina Bauer."
SPIN = "One Dance Spin, on the spot, on one foot, with or without change of foot. Flying spins or flying entries are illegal."
SQTW = "Two Twizzles one after the other, [new] with up to **two** steps in between (was one). Each push, scooter push, hop or weight transfer on two feet counts as a step."

def fd_rows(dur, extra):
    return [["Duration & music", dur + " " + FD_MUSIC]] + extra

LEVEL_PAGES[0]["sections"][-1]["blocks"] = [deductions("Juvenile"), HALF_NOTE]

# ------------------------------------------------------------------ PRE-JUVENILE
LEVEL_PAGES.insert(0, {
  "slug": "pre-juvenile", "title": "Pre-Juvenile Free Dance (pilot)", "short": "Pre-Juvenile",
  "lead": "A 2027 pilot event: one Free Dance of 1:30 for skaters under 13. No Series registration, no Final, no national ranking.",
  "pages": (4, 10),
  "sections": [
    sec("pj-glance", "At a glance", 10,
      kv([("Segments", "Free Dance only, **1:30 ± 10 seconds**."),
          ("Status", "Pilot program at Series events in 2027. Not offered at the National Solo Dance Final; Series registration is not required; no national ranking is published. (p. 4)"),
          ("Age", "Must not have reached **13 years of age as of January 1, 2027**. (p. 9)"),
          ("Maximum level", "Level 1"),
          ("Warm-up", "3 minutes, up to 8 skaters per group. (p. 85)"),
          ("Deductions", "Half of the Junior/Senior values — except Illegal Elements, which stay at −2.0.")], 10)),
    sec("pj-elig", "Who can enter", 9,
      table(["Must have passed", "Must NOT have passed"], [
        ["No test requirement", "• Pre-Silver Pattern Dance test or higher\n• a Free Dance test above Bronze\n• Silver Skating Skills test or higher"]], 9,
        caption="Test requirements (standard-track tests; solo or partnered)"),
      bullets(["Pre-Juvenile status is assessed **as of April 1, 2027**. (p. 9)"], 9)),
    sec("pj-fd", "Free Dance requirements", 10,
      table(["Element", "Requirement"], fd_rows("1:30 ± 10 s.", [
        ["Edge Element", EDGE_SHORT], ["Dance Spin", SPIN],
        ["Choreographic Character Step Sequence (ChSt)", "On the **short axis**, started with a stop or skidding movement, barrier to barrier.\nNot permitted: touching the ice with any part of the body other than the blades (or one knee).\n[new] One retrogression or loop is permitted."],
        ["Sequential Twizzles (SqTw)", "Two Twizzles one after the other, with up to two steps in between."],
        ["Maximum level", "Level 1"]]), 10)),
    sec("pj-ded", "Deductions for Pre-Juvenile", 96, deductions("Pre-Juvenile"), HALF_NOTE),
  ]})

# ------------------------------------------------------------------ INTERMEDIATE
LEVEL_PAGES.append({
  "slug": "intermediate", "title": "Intermediate Combined Event", "short": "Intermediate",
  "lead": "Pattern Dance (Foxtrot, A- and B-Steps) + Free Dance 1:50 with one extra choreographic element. Eligibility, Key Points, levels up to 3 and deductions.",
  "pages": (9, 12),
  "sections": [
    sec("int-glance", "At a glance", 12,
      kv([("Segments", "Pattern Dance + Free Dance. Results of both segments are combined."),
          ("Pattern Dance", "**Foxtrot**, 2 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps. Max **Level 3**."),
          ("Free Dance", "**1:50 ± 10 seconds**. Six required elements. Max **Level 3**."),
          ("Music", "Skater’s Choice for the Pattern Dance (100 BPM ± 2, foxtrot style); any music with a rhythmic beat for the Free Dance."),
          ("Warm-up", "Pattern Dance and Free Dance: 3 minutes, up to 8 skaters per group. (p. 85)"),
          ("Final", "Top 6 per Section (total IJS score) are invited to the National Solo Dance Final, after at least 2 Series competitions in this event. (p. 4)"),
          ("Deductions", "Half of the Junior/Senior values — except Illegal Elements, which stay at −2.0.")], 12)),
    sec("int-elig", "Who can enter", 9,
      table(["Must have passed (either)", "Must NOT have passed"], [
        ["Bronze Pattern Dance test\n— or —\nPre-Silver Free Dance test", "• Pre-Gold Pattern Dance test or higher\n• a Free Dance test above Silver\n• Gold Skating Skills test"]], 9,
        caption="Test requirements (standard-track tests; solo or partnered)"),
      bullets(["Test status is assessed **as of April 1, 2027**, or when the Series registration is submitted — whichever is earlier. (p. 9)",
               "A skater may **skate up one level**; after competing at a level in an earlier Series, a lower level is closed. (p. 5)"], 9)),
    sec("int-pd", "Pattern Dance: Foxtrot", 65,
      kv([("Sequences", "2 sequences: Sequence 1 **A-Steps**, Sequence 2 **B-Steps** (pattern optional)"),
          ("Tempo", "100 beats per minute ± 2 · Foxtrot 4/4 · 7 measures of 4 beats per sequence"),
          ("Sequence time", "minimum 0:16.5 · maximum 0:17.1"),
          ("Maximum skating time", "1:10"),
          ("Key Point 1", "Sequence 1, A-Steps 5–6 (**CR-LFO3, RBO**) · Sequence 2, B-Steps 3–4b (**LFO, CR-RFO3, LBO**)"),
          ("Key Point 2", "Sequences 1 and 2, Steps 13–14 (**LFI, RFI**)"),
          ("Key Point features", "Correct turns, edges, foot placement and timing; additional feature: correct cross rolls"),
          ("Maximum level", "Level 3")], 65),
      lvl_table(3, (7, 11, 13, 14), page=[21, 65]), PD_NOTES(20)),
    sec("int-fd", "Free Dance requirements", 12,
      table(["Element", "Requirement"], fd_rows("1:50 ± 10 s.", [
        ["Edge Element", EDGE_SHORT], ["Dance Spin", SPIN],
        ["Choreographic Character Step Sequence (ChSt)", "On the **long axis**, started with a stop or skidding movement, barrier to barrier.\n[new] One retrogression or loop is now permitted.\n[new] Touching the ice with the hand(s) on purpose is an illegal element."],
        ["Sequential Twizzles (SqTw)", SQTW],
        ["One additional Choreographic Element", "Choose one: Choreographic Sliding Movement (ChSl), Spinning Movement (ChSp) or Twizzling Movement (ChTw)."],
        ["Maximum level", "Level 3"]]), 12),
      note("If the ChSt is not among the first two Choreographic Elements performed, the second one gets the * symbol (not according to requirements); a ChSt skated later is not identified. (p. 12)", 12, kind="rule")),
    sec("int-new", "What changed for Intermediate in 2027", 12,
      bullets(["ChSt: one retrogression or loop permitted; the earlier ban on stops, retrogressions and loops is struck out. (p. 12)",
               "SqTw: up to two steps between the Twizzles instead of one. (p. 12)",
               "Stops in the ChSt: 5-second limit for every level — the exception for Juvenile and Intermediate is struck out. (p. 38)",
               "Illegal elements: −2.0 for every category. (pp. 41, 96)",
               "Pattern Dance interruption can lower the level to Base. (p. 5)",
               "Music and theme must be age appropriate for Novice and below. (p. 4)"], 12)),
    sec("int-ded", "Deductions for Intermediate", 96, deductions("Intermediate"), HALF_NOTE),
  ]})

# ------------------------------------------------------------------ NOVICE
LEVEL_PAGES.append({
  "slug": "novice", "title": "Novice Combined Event", "short": "Novice",
  "lead": "Pattern Dance (Paso Doble + choreographic exit) + Free Dance 2:20 with a Style B Step Sequence and two choreographic elements. Up to Level 4.",
  "pages": (9, 13),
  "sections": [
    sec("nov-glance", "At a glance", 13,
      kv([("Segments", "Pattern Dance + Free Dance. Results of both segments are combined."),
          ("Pattern Dance", "**Paso Doble**, 2 sequences (A-Steps, then B-Steps) **+ a Choreographic Exit Element**. Max **Level 4**."),
          ("Free Dance", "**2:20 ± 10 seconds**, with at least one obvious change of tempo/rhythm and expression. Max **Level 4**."),
          ("Warm-up", "Pattern Dance: 3 minutes, up to 8 per group. Free Dance: 3 minutes, up to 6 per group. (p. 85)"),
          ("Final", "Top 6 per Section are invited to the National Solo Dance Final, after at least 2 Series competitions in this event. (p. 4)"),
          ("Deductions", "Half of the Junior/Senior values — except Illegal Elements, which stay at −2.0. Extra Element −0.5.")], 13)),
    sec("nov-elig", "Who can enter", 9,
      table(["Must have passed (either)", "Must NOT have passed"], [
        ["At least one dance of the Silver Pattern Dance test\n— or —\nSilver Free Dance test", "No restrictions"]], 9,
        caption="Test requirements (standard-track tests; solo or partnered)"),
      bullets(["Test status is assessed **as of April 1, 2027**, or when the Series registration is submitted — whichever is earlier. (p. 9)"], 9)),
    sec("nov-pd", "Pattern Dance: Paso Doble + Choreographic Exit", 66,
      kv([("Sequences", "2 sequences: Sequence 1 **A-Steps**, Sequence 2 **B-Steps**, then the Choreographic Exit Element"),
          ("Tempo", "112 beats per minute ± 2 · Paso Doble 4/4 · 8 measures of 4 beats per sequence"),
          ("Sequence time", "minimum 0:16.8 · maximum 0:17.5"),
          ("Maximum skating time", "1:10"),
          ("Key Point 1", "Seq. 1 A-Steps 3–6 (**RBO, LBI-Ch, RBO, LBI-Ch**) · Seq. 2 B-Steps 3–6 (**LFO, RFI-Ch, LFO, RFI-Ch**)"),
          ("Key Point 2", "Seq. 1 A-Steps 12–17 (**XB-LBI, RBO, XB-LBI, RBO, XF-LFI, RFI**) · Seq. 2 B-Steps 12–18 (**XF-RFI, LFO, RFI-Pr, XB-LFO OpCSt, RBO, LBI, RBO**)"),
          ("Key Point 3", "Sequences 1 and 2, Steps 25–28 (**LFO, CR-RFO, CR-LFO, CR-RFO-SwR**). The Open C Step in Sequence 2 is not part of a Key Point."),
          ("Key Point features", "Correct turns, edges, foot placement and timing"),
          ("Choreographic Exit Element", "One of: Choreographic Sliding Movement (ChSl), Spinning Movement (ChSp) or Twizzling Movement (ChTw). It must reflect the character of the Paso Doble, or its GOE is capped at −1, and it may not be repeated in the Free Dance."),
          ("Maximum level", "Level 4")], 66),
      lvl_table(4, (14, 21, 25, 28), page=[21, 66]), PD_NOTES(20)),
    sec("nov-fd", "Free Dance requirements", 13,
      table(["Element", "Requirement"], fd_rows("2:20 ± 10 s. At least one obvious change of tempo/rhythm and expression (gradual or immediate).", [
        ["Edge Element", EDGE_SHORT], ["Dance Spin", SPIN],
        ["Step Sequence (Style B)", "One: Midline, Diagonal or Circular. Must keep the basic shape of the pattern and differ from the ChSt pattern, if a ChSt is chosen. Not permitted: stops, loops, retrogressions."],
        ["Sequential Twizzles (SqTw)", SQTW],
        ["Two Choreographic Elements", "Choose two different: Choreographic Character Step Sequence (stop/skid start; [new] one retrogression or loop permitted), Sliding Movement, Spinning Movement, Twizzling Movement. The element used as the Paso Doble exit may not be repeated — a repeat gets * and no value."],
        ["Maximum level", "Level 4"]]), 13),
      note("In the ChSt, controlled touching of the ice with any part of the body is allowed for Novice, Junior and Senior. (p. 38)", 38, kind="rule")),
    sec("nov-new", "What changed for Novice in 2027", 13,
      bullets(["SqTw: up to two steps between the Twizzles instead of one. (p. 13)",
               "ChSt (as a Choreographic Element): one retrogression or loop permitted. (p. 13)",
               "Illegal elements: −2.0 for every category, including Novice. (pp. 41, 96)",
               "Pattern Dance interruption can lower the level to Base. (p. 5)",
               "Music and theme must be age appropriate for Novice and below. (p. 4)"], 13)),
    sec("nov-ded", "Deductions for Novice", 96, deductions("Novice"), HALF_NOTE),
  ]})

# ------------------------------------------------------------------ JUNIOR
LEVEL_PAGES.append({
  "slug": "junior", "title": "Junior Combined Event", "short": "Junior",
  "lead": "Rhythm Dance “Rhythm and Waltz” with the Westminster Waltz Pattern Dance Element + Free Dance 3:00. Required elements, Key Points and deductions.",
  "pages": (9, 15),
  "sections": [
    sec("jr-glance", "At a glance", 14,
      kv([("Segments", "Rhythm Dance + Free Dance. Results of both segments are combined."),
          ("Rhythm Dance", "**2:50 ± 10 seconds**. Theme “Rhythm and Waltz”. PDE: **Westminster Waltz** (1WW + 2WW)."),
          ("Free Dance", "**3:00 ± 10 seconds**. Starting order: reverse of the Rhythm Dance results. (p. 3)"),
          ("Warm-up", "4 minutes, up to 6 skaters per group. (p. 85)"),
          ("Large events", "More than 18 skaters: the event is split into sections of up to 18, same officials, no final round. (p. 3)"),
          ("Final", "Top 6 per Section are invited to the National Solo Dance Final, after at least 2 Series competitions in this event. (p. 4)"),
          ("Deductions", "Full values (see below).")], 14)),
    sec("jr-elig", "Who can enter", 9,
      table(["Must have passed (either)", "Must NOT have passed"], [
        ["At least two dances of the Pre-Gold Pattern Dance test\n— or —\nPre-Gold Free Dance test", "No restrictions"]], 9, caption="Test requirements")),
    sec("jr-rd", "Rhythm Dance requirements", 14,
      table(["Element", "Requirement"], [
        ["Duration & music", "2:50 ± 10 s. [new] Theme **“Rhythm and Waltz”**: any style of waltz in 3/4 or 6/8 time, plus at least one additional rhythm and dance style that supports the concept. Remixes, covers and AI-created music are permitted; up to 5 s without a beat at the start; no aggressive or offending lyrics. Not to be skated in the style of a Free Dance."],
        ["Edge Element", "One Short Edge Element, held 3–8 seconds."],
        ["Step Sequence (Style B)", "Any dance rhythm. Pattern: **Midline or Diagonal only**. No loops or retrogressions. The one permitted stop (up to 5 s) may be performed during the Step Sequence."],
        ["Sequential Twizzles (SqTw)", "Two Twizzles with up to **one** step in between. “C” features attempted here may not be repeated in the Free Dance for level."],
        ["Pattern Dance Element", "[new] One sequence of the **Westminster Waltz**, evaluated as two sections: 1WW (steps 1–12) followed immediately by 2WW (steps 13–22). Step 1 on the judges’ left side and on beat one of a musical phrase. Any waltz music with a constant tempo of **at least 162 BPM** (54 measures per minute), 3/4 or 6/8. Pattern optional."],
        ["Stops", "No more than 5 s in one place at the beginning and/or end. During the program, one full stop of up to 5 s. A stationary spinning movement is not a stop."],
        ["Touching the ice", "Touching the ice with the hands is an illegal element. Kneeling or sliding on two knees counts as a fall."],
      ], 14)),
    sec("jr-pde", "Westminster Waltz — Key Points", 67,
      table(["Section", "Key Point", "Steps"], [
        ["1WW", "Key Point 1", "A-Step 3 (LFOI)"], ["1WW", "Key Point 2", "A-Steps 5–7 (LFI OpCSt, RBI, LBO)"], ["1WW", "Key Point 3", "A-Steps 9–10b (LFO, CR-RFO3, LBO)"],
        ["2WW", "Key Point 1", "A-Steps 13–14 (RFI-SwRk, LBO)"], ["2WW", "Key Point 2", "A-Steps 16–19 (CR-LBO, RBI-Pr, Wd-LBI, RBO)"], ["2WW", "Key Point 3", "A-Step 22 (RFOI-SwR)"],
      ], 67, caption="Features: correct turns, edges, foot placement and timing · one full sequence should take no more than 0:28.89"),
      lvl_table(4, (6, 9, 11, 12), page=[21, 67]),
      note("Steps needed are shown for Section 1 (12 steps). Section 2 has 10 steps: 5 / 8 / 9 / 10. (p. 67)", 67, kind="rule"),
      note("USFS also published [link:https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/12/2/2026_-_2027_Solo_Ice_Dance_-_Jr._and_Sr._PDE_TI_Diagrams.pdf|TI diagrams for the Junior and Senior PDEs] (reference only, dated November 1, 2026, posted December 2). For the Westminster Waltz they match the Handbook: same Key Points and the same step counts. They add a timing check: at 162 BPM, 6.75 measures of 6 beats fit into 15 seconds. Handbook V2 adds “Junior and Senior PDE Timing Diagrams” as its last pages.", 100)),
    sec("jr-fd", "Free Dance requirements", 15,
      table(["Element", "Requirement"], [
        ["Duration & music", "3:00 ± 10 s. " + FD_MUSIC + " At least one change of tempo/rhythm and expression."],
        ["Edge Elements", "Either **one Combination Edge Element** (max 13 s in total) **or two different types of Short Edge Elements** (max 8 s each; Spiral type may be repeated once in a different position)."],
        ["Dance Spin", "One Dance Spin, minimum three revolutions on one foot, with or without change of foot. Flying spins or entries are illegal."],
        ["Step Sequence (Style B)", "Serpentine, Circular, Midline or Diagonal — a different pattern from the ChSt. No stops, loops or retrogressions."],
        ["One Foot Turns Sequence (OFT)", "Rocker, Bracket, Counter and Twizzle (single Twizzle counts for Levels 1–2, double for 1–4). Not ending with the Twizzle is a positive GOE feature."],
        ["Solo Twizzle Series (SoTw)", "Two Twizzles with **2 to 4 steps** between them. “C” features already attempted in the Rhythm Dance are ignored for level."],
        ["Two Choreographic Elements", "Two different: Character Step Sequence ([new] one retrogression or loop permitted), Sliding, Spinning, Twizzling Movement (only after the required Twizzles)."],
      ], 15)),
    sec("jr-ded", "Deductions for Junior", 96, deductions("Junior / Senior", half=False)),
  ]})

# ------------------------------------------------------------------ SENIOR
LEVEL_PAGES.append({
  "slug": "senior", "title": "Senior Combined Event", "short": "Senior",
  "lead": "Rhythm Dance “Rhythm and Waltz” with the Golden Waltz and the new Creative Dance Element + Free Dance 3:30 with three Solo Twizzles.",
  "pages": (9, 17),
  "sections": [
    sec("sr-glance", "At a glance", 16,
      kv([("Segments", "Rhythm Dance + Free Dance. Results of both segments are combined."),
          ("Rhythm Dance", "**2:50 ± 10 seconds**. Theme “Rhythm and Waltz”. PDE: **Golden Waltz** (A-Steps 33 → 20). New: **Creative Dance Element (CDE)**."),
          ("Free Dance", "**3:30 ± 10 seconds**. Starting order: reverse of the Rhythm Dance results. (p. 3)"),
          ("Warm-up", "4 minutes, up to 6 skaters per group. (p. 85)"),
          ("Final", "Top 6 per Section are invited to the National Solo Dance Final, after at least 2 Series competitions in this event. (p. 4)"),
          ("Deductions", "Full values (see below).")], 16)),
    sec("sr-elig", "Who can enter", 9,
      table(["Must have passed (either)", "Must NOT have passed"], [["Gold Pattern Dance test\n— or —\nGold Free Dance test", "No restrictions"]], 9, caption="Test requirements")),
    sec("sr-rd", "Rhythm Dance requirements", 16,
      table(["Element", "Requirement"], [
        ["Duration & music", "2:50 ± 10 s. [new] Theme **“Rhythm and Waltz”**: waltz section in 3/4 or 6/8 plus at least one other rhythm and dance style. Remixes, covers and AI music permitted; up to 5 s without a beat at the start; no aggressive or offending lyrics."],
        ["Edge Element", "One Short Edge Element, held 3–8 seconds."],
        ["Step Sequence (Style B)", "[new] Pattern: **Circular, clockwise only**. No loops, retrogressions or stops."],
        ["Sequential Twizzles (SqTw)", "Two Twizzles with up to **one** step in between. “C” features attempted here may not be repeated in the Free Dance for level."],
        ["Creative Dance Element (CDE)", "[new] Any dance rhythm/style. Starts with a brief stop or skid, then barrier to barrier (within 2 m of each barrier) on either axis. Required for levels: a dance stop of up to 5 s, a moving Choreographic Sliding Movement of at least 2 s, and presentation to all four sides of the rink. Loops and retrogressions permitted. Touching the ice is allowed only during the sliding movement."],
        ["Pattern Dance Element", "[new] **Golden Waltz**, A-Step 33 (LFO, cross roll not required) through the restart to A-Step 20, started on the judges’ **right** side past the short axis, on beat one. Any waltz music with a constant tempo of **at least 186 BPM**, 3/4 or 6/8. Pattern optional."],
        ["Stops", "No more than 5 s in one place at the beginning and/or end. During the program: one brief stop and one full stop of up to 5 s, **only within the CDE**."],
        ["Touching the ice", "Touching the ice with the hand(s) on purpose is illegal, except in the CDE. Kneeling or sliding on two knees counts as a fall, except where permitted in the CDE."],
      ], 16)),
    sec("sr-pde", "Golden Waltz — Key Points and levels", 68,
      table(["Key Point", "Steps"], [
        ["Key Point 1", "A-Steps 34–35 (RFI Sw OpSSt, LBO)"], ["Key Point 2", "A-Step 7 (CR-LBO-Tw1 / LBO-Sw)"],
        ["Key Point 3", "A-Step 15 (XB-LFI-Br)"], ["Key Point 4", "A-Step 20 (RFI3 / RBO3)"]], 68,
        caption="Features: correct turns, edges, foot placement and timing · one section should take no more than 0:33.87"),
      table(["Level", "Requirement", "Steps needed (of 35)"], [
        ["Base", "50% completed", "18"], ["Level 1", "75% completed **and** 1 Key Point", "27 + 1 Key Point"],
        ["Level 2", "75% completed **and** 2 Key Points", "27 + 2 Key Points"], ["Level 3", "90% completed **and** 3 Key Points", "32 + 3 Key Points"],
        ["Level 4", "100% without interruption **and** 4 Key Points", "35 + 4 Key Points"]], [21, 68], caption="[new] Separate level chart for the Golden Waltz (4 Key Points)"),
      note("[new] Handbook V2 corrected 75% of the Golden Waltz to **27** steps (V1 said 26). This now matches the USFS [link:https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/12/2/2026_-_2027_Solo_Ice_Dance_-_Jr._and_Sr._PDE_TI_Diagrams.pdf|TI diagram for the Golden Waltz PDE]. (p. 68)", 68, kind="rule"),
      note("Timing check from the same TI diagram: at 186 BPM, 7.75 measures of 6 beats fit into 15 seconds, and six measures of 6 beats take at most 0:11.61. Everything else (Key Points, 105 beats, 0:33.87 per section, start on the judges’ right side) matches the Handbook.", None)),
    sec("sr-cde", "Creative Dance Element — levels", 37,
      table(["Level", "Requirement"], [
        ["Base", "Brief stop or skid, then steps and movements around the chosen axis reaching at least half way across."],
        ["Level 1", "Requirement 1: barrier to barrier (within 2 m of each barrier)."],
        ["Level 2", "Level 1 + one more requirement (stop · sliding movement · presentation to four sides)."],
        ["Level 3", "Level 1 + two more requirements."],
        ["Level 4", "Level 1 + all three requirements."]], 37)),
    sec("sr-fd", "Free Dance requirements", 17,
      table(["Element", "Requirement"], [
        ["Duration & music", "3:30 ± 10 s. " + FD_MUSIC + " At least one change of tempo/rhythm and expression."],
        ["Edge Elements", "Either **one Combination Edge Element + one Short Edge Element of a different type**, or **three different types of Short Edge Elements** (Spiral may be repeated once in a different position). Combination max 13 s; short max 8 s."],
        ["Dance Spin", "One Dance Spin, minimum three revolutions on one foot. Flying spins or entries are illegal."],
        ["Step Sequence (Style B)", "Serpentine, Circular, Midline or Diagonal — a different pattern from the ChSt. No stops, loops or retrogressions."],
        ["One Foot Turns Sequence (OFT)", "Rocker, Bracket, Counter, Twizzle (single Twizzle: Levels 1–2, double: 1–4). [new] A Twizzle performed as the last turn is not considered for level."],
        ["Solo Twizzle Series (SoTw)", "[new] **Three Twizzles**, at least **four rotations each**; 2–4 steps between the 1st and 2nd, up to 1 step between the 2nd and 3rd. Levels 3–4 need a different skating foot on one of them; Levels 2–4 need different entry edges and two different directions of rotation."],
        ["Choreographic Elements", "**Two** different elements from: Character Step Sequence ([new] one retrogression or loop permitted), Sliding, Spinning, Twizzling Movement (only after the required Twizzles)."],
      ], 17),),
    sec("sr-ded", "Deductions for Senior", 96, deductions("Junior / Senior", half=False)),
  ]})

ORDER = ["pre-juvenile", "juvenile", "intermediate", "novice", "junior", "senior"]
LEVEL_PAGES.sort(key=lambda pg: ORDER.index(pg["slug"]))

# ================================================================== GUIDE PAGES
GUIDE_PAGES = []

GUIDE_PAGES.append({
  "slug": "whats-new-2027", "title": "What’s new in 2027", "short": "What’s new 2027",
  "lead": "Every rule change for the 2027 Solo Dance Series in one list: Rhythm and Free Dance, Shadow Dance, Pattern Dance and all events.",
  "pages": (5, 5),
  "sections": [
    sec("new-how", "How changes are marked", 3,
      p("In the Handbook, new rules for 2027 are **underlined** and removed rules are **struck through**. Rules changed after the first edition (V2: December 7 and 14, 2026) are printed in red. On our pages, new rules carry the [new] label and the PDF page. (p. 3)", 3)),
    sec("new-rdfd", "Rhythm Dance and Free Dance", 5,
      bullets([
        "Junior and Senior Rhythm Dance theme: **“Rhythm and Waltz”** — a waltz section in 3/4 or 6/8 plus at least one more rhythm and dance style. (p. 5)",
        "Pattern Dance Elements: **Westminster Waltz** for Junior, **Golden Waltz** for Senior. The Pattern Dance type Step Sequence is retired. (p. 5)",
        "The Golden Waltz has its own level chart with **4 Key Points**, up to Level 4. (pp. 5, 21)",
        "Senior Rhythm Dance Step Sequence: **Circular, clockwise only**, no stops. (p. 5)",
        "New for Senior: the **Creative Dance Element (CDE)** with a choreographic slide. (pp. 5, 37)",
        "Senior Free Dance Solo Twizzles: **three Twizzles, at least four rotations each**. (pp. 5, 17)",
        "Charlotte position in Dance Spins: **45 degrees or less** between torso and skating leg (was “less than 45”). (pp. 5, 24)",
        "Choreographic Character Step Sequence: **one retrogression or loop** is now permitted. (pp. 5, 38)",
        "New **“e” symbol**: a choreographic element with an error gets its GOE reduced by one grade, capped at +4. (pp. 5, 40)",
      ], 5)),
    sec("new-shadow", "Shadow Dance", 5,
      bullets(["Shadow Dance now has **levels, Base to Level 4**, built on the percentage of steps, correct cross tracking, distance between partners (no more than two arm lengths) and, from Pre-Gold up, a Key Point skated correctly by both partners. (pp. 5, 22)"], 5)),
    sec("new-all", "All events", 5,
      bullets([
        "Pattern Dance: after an interruption the level can now go down to Base, even if 75% of the pattern was completed. (pp. 5, 46)",
        "Touching the ice is now an **illegal element** (−2.0) instead of a choreographic violation — except in the ChSl, the ChSt (not for Juvenile and Intermediate) and the CDE. (pp. 5, 41)",
        "Illegal elements are −2.0 in every category; the reduced −1.0 for Juvenile to Novice is struck out. (pp. 41, 96)",
        "The U.S. ban on illusions of any kind stays. International Solo Ice Dance (ISU) now permits illusions of a single rotation. (p. 5)",
        "All pattern dance selections are new for 2027. (pp. 6–7, 46–77)",
        "Pre-Gold Pattern Dance: **three Key Points**, scored up to Level 4. (pp. 5, 57)",
        "Sequential Twizzles (Pre-Juvenile to Novice): up to **two** steps between the Twizzles. (pp. 10–13)",
        "Music and theme must be age appropriate for Novice and below. (p. 4)",
        "Earbuds and headphones are not allowed on any Series practice or warm-up — risk of disqualification. (p. 4)",
        "A skater may compete in only one Shadow Dance event. (p. 7)",
        "Pre-Juvenile Free Dance is offered as a pilot at Series events. (p. 4)",
        "The Series Officials’ Manual is now part of the Handbook (Appendix F). (p. 5)",
      ], 5)),
    sec("new-v2", "Corrections in Handbook V2 (December 7 and 14, 2026)", 4,
      bullets([
        "IJS Micro systems may be used **provided that they run with a wired AMX data panel**; non-AMX judge panels run over WiFi must be connected to a router, not WAP. Added in the update of December 14, 2026; the December 7 text required non-AMX judge panels to be hard-wired to a switch. (p. 3)",
        "Declining an invitation to the Final: contact Skating Programs as soon as possible, so the next skater in line can be invited. (p. 4)",
        "Senior Free Dance: **Two (2)** different Choreographic Elements (V1 printed “Three (2)”). (p. 17)",
        "Twizzle levels: the first chart now applies to **Pre-Juvenile – Junior** events; Senior Rhythm Dance and Senior Free Dance keep their own charts. (p. 34)",
        "Midnight Blues: Section 1 is **Steps 5–14, 10 steps**; steps needed for 10% / 25% / 50% / 75% / 90%: 1 / 3 / 5 / 8 / 9. (p. 62)",
        "Golden Waltz PDE: 75% is **27** steps (V1 said 26). (p. 68)",
        "Technical panel: a qualified Technical Controller or Specialist may serve in either role, TC or TS, at all Series and Final events. (p. 83)",
        "New last pages: Junior and Senior PDE Timing Diagrams. (p. 100)",
      ], 4),
      note("V2 keeps the page numbers of V1 (pp. 1–99) and prints the corrections in red. Krigor Studio summary — the Handbook prevails.", None)),
    sec("new-open", "Open questions in Handbook V2", 19,
      bullets([
        "Illegal element deduction: p. 19 still reads “2.0 for Junior and Senior, and 1.0 for Novice categories”, while p. 41 strikes out the 1.0 and the deduction chart gives −2.0 per violation. (pp. 19, 41, 97)",
        "Illusions: banned outright on p. 41 and p. 5, but the deduction chart lists “Illusions of more than one rotation” (ISU wording). (pp. 41, 97)",
        "Viennese Waltz diagram: maximum sequence time 0:35.7; the timing chart gives 0:23.4. (pp. 59, 99)",
        "Midnight Blues: the step line says Section 1 “Steps 5-15”, but the Section 1 heading and level table give Steps 5–14 (10 steps). (p. 62)",
      ], 19),
      note("Our verification notes for Handbook V2 (last updated December 14, 2026). V2 corrected the Senior Free Dance “Three (2)” to “Two (2)” choreographic elements. Until USFS publishes a corrected version, check with the event Referee.", None)),
  ]})

GUIDE_PAGES.append({
  "slug": "general-information", "title": "General information & the National Solo Dance Final", "short": "General information",
  "lead": "Registration, how skaters qualify for the National Solo Dance Final, costumes, music, behavior, warm-up groups and competition basics.",
  "pages": (3, 5),
  "sections": [
    sec("gen-scope", "Who the Handbook applies to", 3,
      bullets(["Series and non-Series (Nonqualifying, “NQ”) events use the same pattern dance selections and technical rules. An NQ event may add its own specifications in its announcement. (p. 3)",
               "No formal critiques or feedback during Series competitions. Coaches may ask the Referee about deductions or time/tempo, and the Technical Controller about levels or technical deductions — for their own athlete only. (p. 3)"], 3)),
    sec("gen-reg", "Registration", 3,
      kv([("Series registration", "**January 4 – April 1, 2027**, 11:59 p.m. Mountain Time"),
          ("Late entries", "until **May 1, 2027**, 11:59 p.m. MT, with a **$150 late fee** on top of the registration fee"),
          ("Why register", "Only registered skaters have their scores counted toward the National Solo Dance Final"),
          ("Section", "Set by the skater’s Home Club and fixed for the whole Series. For Shadow Dance: the Section of the skater who registers the team"),
          ("Changing level", "Skaters may test during the season, but may not change their Series level once registered (Pattern Dance events)")], 3)),
    sec("gen-final", "Qualifying for the National Solo Dance Final", 3,
      table(["Event", "Invited from each Section"], [
        ["Solo Pattern Dance and Combined events", "Top **6** by total IJS score in each level"],
        ["Shadow Pattern Dance", "Top **3** teams by total IJS score in each level"]], 4),
      bullets([
        "Qualification uses the skater’s **two highest combined IJS scores** from designated Series competitions. (p. 3)",
        "The skater must compete **in that same event** at 2 or more Series competitions — Pattern Dance at one and Combined at another does not count. (p. 3)",
        "After the invitation, the skater has **48 hours** to register in EMS; otherwise the next skater in the Section is invited and has 24 hours. (p. 4)",
        "With no alternates left in a Section, a skater from another Section may fill the spot (higher score first). A fill-up rule may be used when fewer than 6 skaters (3 teams) qualify. (p. 4)",
        "Skaters who qualify are expected to compete at the Final. (p. 4)",
        "[new] Not accepting the invitation? Contact Skating Programs as soon as possible, so the next skater in line can be invited. (p. 4, V2)",
      ], 3)),
    sec("gen-rules", "Costumes, behavior and music", 4,
      bullets([
        "Costumes: Ice Dance rules of the 2026–27 U.S. Figure Skating Rulebook (Rule 8020). (p. 4)",
        "Behavior and IJS Call to Start: Rulebook Rule 1321. (p. 4)",
        "[new] No earbuds or headphones on any Series practice session or warm-up — a skater found wearing them may be disqualified (Rule 1322). (p. 4)",
        "[new] Music and theme must be age appropriate for Novice and below. (p. 4)",
        "Pattern Dances start on the judges’ left side unless the dance rules or the Referee say otherwise. (p. 4)",
        "Rhythm and Free Dance: more than two consecutive crossovers lower the Composition and Skating Skills marks. (p. 5)",
        "Lip synching is not permitted and counts as a choreographic deduction. (p. 5)",
        "Planned Program Content (PPC) sheet: a skater cannot take the ice if the Technical Panel has no PPC. (p. 5)",
      ], 4)),
    sec("gen-elig", "Levels, tests and skating up", 5,
      bullets([
        "Pattern Dance events: the level is set by passing **all** Pattern Dance tests of that level. (p. 5)",
        "No skater may enter an event if they have passed the Skating Skills test **three levels above** that event level. (p. 5)",
        "Skaters may **skate up one level** in all events. (p. 5)",
        "Once a skater has competed at a level in an earlier Series, they may not register for a lower level. (p. 5)",
      ], 5)),
    sec("gen-warmup", "Warm-up groups", 85,
      table(["Event", "Warm-up", "Skaters per group"], [
        ["Pattern Dance: Preliminary – Bronze, Juvenile Combined", "3 min", "10"],
        ["Pattern Dance: Pre-Silver – International, Intermediate and Novice Combined", "3 min", "8"],
        ["Shadow Dance", "3 min", "5 teams"],
        ["Free Dance: Pre-Juvenile – Intermediate", "3 min", "8"],
        ["Free Dance: Novice", "3 min", "6"],
        ["Junior and Senior Rhythm Dance and Free Dance", "4 min", "6"]], 85,
        caption="One extra skater may be added to one group at the Referee’s discretion")),
    sec("gen-comp", "How competitions run", 3,
      bullets([
        "IJS Mini systems for all Series events (IJS Micro allowed under conditions); paper system only in emergencies; ijsLive is required. (p. 3)",
        "Junior and Senior Free Dance start in reverse order of the Rhythm Dance results, including at the Final. (p. 3)",
        "Junior and Senior Combined with more than 18 skaters are split into sections of up to 18; the same officials judge all sections; no final rounds. (p. 3)",
      ], 3)),
  ]})

PD_LEVELS = [
  ("Preliminary", "No test, or the complete Preliminary Dance test; not the Bronze Skating Skills test", "Rhythm Blues (3 seq.)", "Dutch Waltz (3 seq.)", "2"),
  ("Pre-Bronze", "Complete Preliminary or Pre-Bronze Dance test; not the Pre-Silver Skating Skills test", "Swing Dance (1 seq., A-Steps, 2 sections)", "Cha Cha (3 seq.)", "2"),
  ("Bronze", "Complete Pre-Bronze or Bronze Dance test; not the Silver Skating Skills test", "Ten Fox (3 seq., A-Steps)", "Hickory Hoedown — Variation (Seq. 1 A-Steps, Seq. 2 Variation)", "2"),
  ("Pre-Silver", "Complete Bronze or Pre-Silver Dance test", "Fourteenstep (4 seq., A-Steps)", "European Waltz — Variation (Seq. 1 B-Steps, Seq. 2 Variation)", "3"),
  ("Silver", "Complete Pre-Silver or Silver Dance test", "Rocker Foxtrot (3 seq.: A, B, A)", "Tango — Variation (Seq. 1 A-Steps, Seq. 2 Variation)", "3"),
  ("Pre-Gold", "Complete Silver or Pre-Gold Dance test", "Paso Doble (3 seq.: A, B, A)", "Blues — Variation (Seq. 1 A-Steps, Seq. 2 Variation)", "4"),
  ("Gold", "Complete Pre-Gold or Gold Dance test", "Viennese Waltz (2 seq.: B-Steps #24–#25, then A-Steps)", "Quickstep — Variation (Seq. 1 A-Steps, Seq. 2 Variation)", "4"),
  ("International", "Complete Gold or International Dance test", "Silver Samba (2 seq., A-Steps)", "Midnight Blues — Variation (1 seq.: Section 1 A-Steps 5–14, Section 2 Variation)", "4"),
]
MORE_SLUGS = ("tango-fiesta", "foxtrot", "paso-doble-novice", "westminster-waltz", "golden-waltz", "tango-canasta", "tango-fiesta-shadow", "willow-waltz", "foxtrot-shadow", "american-waltz", "starlight-waltz", "argentine-tango", "tea-time-foxtrot")
FIRST_SLUGS = ("rhythm-blues", "dutch-waltz", "swing-dance", "cha-cha", "ten-fox", "fourteenstep", "rocker-foxtrot", "paso-doble", "viennese-waltz", "silver-samba")
def _pd_link(r):  # link the set dances of a level to their own pages (23 Dec 2026)
    r = list(r)
    for i in (2, 3):
        for n, s in _PD_LINK.items():
            if r[i].startswith(n + " ("):
                r[i] = "[link:/usfs-solo-dance/%s|%s]%s" % (s, n, r[i][len(n):]); break
        for n, s in _VAR_LINK.items():   # second dances from Bronze up: the Variation Dance pages
            if r[i].startswith(n + " — Variation ("):
                k = len(n + " — Variation")
                r[i] = "[link:/usfs-solo-dance/%s-variation|%s]%s" % (s, r[i][:k], r[i][k:]); break
    return r
_VAR_LINK = {"Hickory Hoedown": "hickory-hoedown", "European Waltz": "european-waltz", "Tango": "tango", "Blues": "blues", "Quickstep": "quickstep", "Midnight Blues": "midnight-blues"}
_PD_LINK = {'Rhythm Blues': 'rhythm-blues', 'Dutch Waltz': 'dutch-waltz', 'Swing Dance': 'swing-dance', 'Cha Cha': 'cha-cha', 'Ten Fox': 'ten-fox', 'Fourteenstep': 'fourteenstep', 'Rocker Foxtrot': 'rocker-foxtrot', 'Paso Doble': 'paso-doble', 'Viennese Waltz': 'viennese-waltz', 'Silver Samba': 'silver-samba'}
VAR_SLUGS = ("hickory-hoedown", "european-waltz", "tango", "blues", "quickstep", "midnight-blues")
VARIATION_TURNS = [
  ("[link:/usfs-solo-dance/hickory-hoedown-variation|Hickory Hoedown (Bronze)]", "first forward outside 3-Turn"),
  ("[link:/usfs-solo-dance/european-waltz-variation|European Waltz (Pre-Silver)]", "first left forward outside 3-Turn and first right forward outside 3-Turn"),
  ("[link:/usfs-solo-dance/tango-variation|Tango (Silver)]", "first back outside C Step and first single Twizzle (only the first Twizzle attempted counts)"),
  ("[link:/usfs-solo-dance/blues-variation|Blues (Pre-Gold)]", "first S Step, first forward Counter and first forward outside 3-Turn"),
  ("[link:/usfs-solo-dance/quickstep-variation|Quickstep (Gold)]", "first forward S Step, first forward Counter and first double Twizzle"),
  ("[link:/usfs-solo-dance/midnight-blues-variation|Midnight Blues (International)]", "first forward Bracket, first forward Rocker and first triple Twizzle"),
]
GUIDE_PAGES.append({
  "slug": "pattern-dance-events", "title": "Solo Pattern Dance events", "short": "Pattern Dance events",
  "lead": "Eight levels from Preliminary to International: test requirements, the two dances of each level, Variation Dance rules, Key Points and how levels are called.",
  "pages": (6, 23),
  "sections": [
    sec("pde-levels", "Levels and dances", 6,
      table(["Level", "Test requirement", "1st dance", "2nd dance", "Max level"], [_pd_link(r) for r in PD_LEVELS], 6,
            caption="Two pattern dances per level; the results are combined"),
      bullets(["All skaters use the same **Solo Series Dance Steps** shown on the diagrams. (p. 6)",
               "From Bronze up, the second dance is a **Variation Dance**. (p. 6)",
               "Music is Skater’s Choice (see below); every dance has Key Points that count toward the level. (p. 6)",
               "Touching the ice with the hand(s) at any time is an illegal element. (p. 6)"], 6)),
    sec("pde-music", "Skater’s Choice music", 8,
      bullets(["Upload a separate track for each event and keep a backup CD rinkside, labelled with the skater’s name and the dance. (p. 8)",
               "Original music or the selections on USFS Members Only; vocal or orchestral. (p. 8)",
               "Tempo within **± 2 BPM** of the required tempo (**± 3** for waltzes), and in the style of the dance — otherwise a music deduction may apply. (p. 8)",
               "Skating time runs from the first movement until the skater stops completely; the maximum is on each diagram. (p. 8)"], 8),
      note("Check your track with the [link:/usfs-solo-dance/music-calculator|music tempo calculator] — BPM, tap tempo or Referee timing of one sequence.", None)),
    sec("pde-variation", "Variation Dances", 23,
      bullets([
        "The skater first skates one sequence (or section) of the dance with the Solo Series Steps, starting on the judges’ side. (p. 23)",
        "Then a creative, pattern-dance-like step sequence follows immediately, within the maximum time on the diagram. A repeated variation must match the first one exactly. (p. 23)",
        "The pattern travels in the direction of the dance and crosses the long axis only at the ends; it must not loop over itself. (p. 23)",
        "The variation ends where step 1 of the dance would be, with a short ending of about 4 measures. (p. 23)",
        "Not permitted in the variation: retrogressions, spins, stops, jumps of ½ revolution and anything that meets a basic-level Edge Element. (p. 23)",
        "Basic Level for the variation needs at least 50% of the distance from the last step of the dance back to step 1. (p. 23)",
        "In the variation, **required turns** act as Key Points; turns outside the prescribed pattern do not count. (p. 23)",
      ], 23),
      table(["Variation Dance", "Required turns (Key Points)"], [list(r) for r in VARIATION_TURNS], 52),
      note("Each Variation Dance has its own page with the diagram, Key Points and timing: [link:/usfs-solo-dance/variation-dances|Variation Dances 2027].", None)),
    sec("pde-levelchart", "How levels are called", 21,
      table(["Level", "Requirement"], [
        ["Base", "50% of the steps completed"], ["Level 1", "75% completed"], ["Level 2", "75% **and** 1 Key Point correctly executed"],
        ["Level 3", "90% **and** 2 Key Points"], ["Level 4", "100% without interruption **and** 3 Key Points"]], 21,
        caption="Preliminary – Bronze up to Level 2 · Pre-Silver, Silver up to Level 3 · Pre-Gold – International up to Level 4"),
      bullets([
        "A Key Point is called **Yes** (all features, correct beats), **Timing** (features met, beats wrong), **No** or **X** (not attempted). Only “Yes” counts. (p. 20)",
        "[new] Interruption: −1 level for one measure or less (“<”), −2 levels for more (“<<”); the level can go down to Base. (pp. 20, 46)",
        "A wrong step, wrong number of beats or incorrect free leg is not an interruption — it is reflected in the GOE and in that Key Point. (p. 20)",
        "Starting on the wrong side: the Referee whistles and the skater restarts on the correct side, without penalty. (p. 20)",
      ], 20)),
  ]})

_SH = {"Tango Canasta": "tango-canasta", "Tango Fiesta": "tango-fiesta-shadow", "Willow Waltz": "willow-waltz", "Foxtrot": "foxtrot-shadow", "American Waltz": "american-waltz",
       "Starlight Waltz": "starlight-waltz", "Argentine Tango": "argentine-tango", "Tea-Time Foxtrot": "tea-time-foxtrot"}
def _sh_link(r):
    r = list(r); r[2] = "[link:/usfs-solo-dance/%s|%s]" % (_SH[r[2]], r[2]); return r
SHADOW = [
  ("Preliminary", "One partner has passed no higher than the complete Preliminary Dance test", "Tango Canasta", "3 seq.", "104 ± 2", "Steps 10–14", "3"),
  ("Pre-Bronze", "One partner no higher than the complete Pre-Bronze Dance test", "Tango Fiesta", "3 seq.", "108 ± 2", "Steps 10–16", "3"),
  ("Bronze", "One partner no higher than the complete Bronze Dance test", "Willow Waltz", "Seq. 1 B-Steps (#20–#21), Seq. 2 A-Steps", "138 ± 3", "Steps 4–7", "3"),
  ("Pre-Silver", "One partner no higher than the complete Pre-Silver Dance test", "Foxtrot", "3 seq.: A, B, A", "100 ± 2", "Steps 8–14", "3"),
  ("Silver", "One partner no higher than the complete Silver Dance test", "American Waltz", "Seq. 1 A-Steps, Seq. 2 B-Steps", "198 ± 3", "Steps 10–14", "3"),
  ("Pre-Gold", "One partner no higher than the complete Pre-Gold Dance test", "Starlight Waltz", "Seq. 1 A, Seq. 2 B (2 sections each)", "174 ± 3", "Steps 13–17 and 29–32", "4"),
  ("Gold", "One partner no higher than the complete Gold Dance test", "Argentine Tango", "Seq. 1 A, Seq. 2 B (2 sections each)", "96 ± 2", "Steps 1–7 and 17–22", "4"),
  ("International", "Open, no restrictions", "Tea-Time Foxtrot", "1 seq. A-Steps (2 sections)", "108 ± 2", "Steps 12–23 and 43–50", "4"),
]
GUIDE_PAGES.append({
  "slug": "shadow-dance", "title": "Shadow Dance", "short": "Shadow Dance",
  "lead": "Two skaters side by side, one pattern dance per level. New for 2027: levels with Key Points for cross tracking, distance and required turns.",
  "pages": (7, 22),
  "sections": [
    sec("sh-basics", "The event", 7,
      bullets(["A team is **two skaters of any gender**; Solo Series Steps are used. (p. 7)",
               "[new] A skater may compete in **only one** Shadow Dance event. (p. 7)",
               "One pattern dance per level; Skater’s Choice music provided by the skaters. (p. 7)",
               "Top **3 teams** per Section are invited to the Final; the team’s Section is that of the skater who registers it. (pp. 3–4)",
               "Warm-up: 3 minutes, 5 teams per group. (p. 85)"], 7)),
    sec("sh-levels", "Levels and dances", 7,
      table(["Level", "Eligibility", "Dance", "Sequences", "BPM", "Cross Tracking", "Max level"], [_sh_link(r) for r in SHADOW], 7)),
    sec("sh-kp", "Key Points", 22,
      kv([("Key Point 1 — Cross Tracking", "Skaters dance down the length of the rink side by side without intentionally touching, then cross each other’s track on the end pattern so they are on opposite sides for the next sequence. Once per sequence or section. “Follow the leader” down the sides does not count (allowed on the end pattern to change sides)."),
          ("Key Point 2 — Distance", "No more than **two arm lengths** apart, measured between the nearer shoulders (fingertips can touch), for at least 50% of the sequence or section."),
          ("Key Point 3 — Required Turn/Steps", "Pre-Gold and above only: the required turn or steps executed correctly **by both partners**; a “No” or “Timing” for either partner means the Key Point is not met.")], 22),
      table(["Level", "Requirement"], [
        ["Base", "50% of the steps completed"], ["Level 1", "75% completed"], ["Level 2", "75% **and** 1 Key Point"],
        ["Level 3", "90% **and** 2 Key Points"], ["Level 4", "100% without interruption **and** 3 Key Points"]], 22,
        caption="[new] Levels for Shadow Dance"),
      bullets(["The percentage of steps is counted on the partner who completes **fewer** steps; a step counts only if both partners skate it. (p. 22)",
               "A sequence with less than 50% of the steps is ignored. (p. 22)"], 22)),
    sec("sh-req", "Required Turn/Steps from Pre-Gold", 75,
      table(["Dance", "Section", "Required Turn/Steps"], [
        ["Starlight Waltz (Pre-Gold)", "Seq. 1, Section 1 (A)", "Step 9 RBOI — free leg must not pass the skating leg in the first 3 beats before the change of edge"],
        ["Starlight Waltz", "Seq. 1, Section 2 (A)", "Steps 21–23 LFI OpCSt RBI, LBO-SwR"],
        ["Starlight Waltz", "Seq. 2, Section 1 (B)", "Step 9 LFOI (same free-leg rule)"],
        ["Starlight Waltz", "Seq. 2, Section 2 (B)", "Steps 21–23 RFO LFI-Ch, RFO-SwR"],
        ["Argentine Tango (Gold)", "Seq. 1, Section 1 (A)", "Step 13 CR-RFO3"], ["Argentine Tango", "Seq. 1, Section 2 (A)", "Step 23 LFO Sw-“Tw”"],
        ["Argentine Tango", "Seq. 2, Section 1 (B)", "Step 13 CR-LBO"], ["Argentine Tango", "Seq. 2, Section 2 (B)", "Step 23 LFO Sw-OpSSt"],
        ["Tea-Time Foxtrot (International)", "Section 1", "Step 11 RFI Tw2 (two full rotations)"], ["Tea-Time Foxtrot", "Section 2", "Steps 40–41 RFI-Pr3-ClCSt, LFO"],
      ], 75, caption="Features: correct turns, edges, foot placement and timing")),
  ]})

GUIDE_PAGES.append({
  "slug": "combined-events", "title": "Combined events & test eligibility", "short": "Combined events",
  "lead": "Which segments each Combined level skates and which tests a skater must have — and must not have — passed for the 2027 Series.",
  "pages": (8, 9),
  "sections": [
    sec("cmb-seg", "Segments", 8,
      table(["Level", "First segment", "Free Dance"], [
        ["Pre-Juvenile (pilot)", "—", "1:30"], ["Juvenile", "Pattern Dance: [link:/usfs-solo-dance/tango-fiesta|Tango Fiesta]", "1:30"], ["Intermediate", "Pattern Dance: [link:/usfs-solo-dance/foxtrot|Foxtrot]", "1:50"],
        ["Novice", "Pattern Dance: [link:/usfs-solo-dance/paso-doble-novice|Paso Doble] + choreographic exit", "2:20"], ["Junior", "Rhythm Dance 2:50 ([link:/usfs-solo-dance/westminster-waltz|Westminster Waltz] PDE)", "3:00"],
        ["Senior", "Rhythm Dance 2:50 ([link:/usfs-solo-dance/golden-waltz|Golden Waltz] PDE, CDE)", "3:30"]], [8, (10, 17)], caption="All durations ± 10 seconds")),
    sec("cmb-tests", "Test qualifications", 9,
      table(["Event", "Must have passed (either)", "Must NOT have passed: Pattern Dance", "… Free Dance", "… Skating Skills"], [
        ["Pre-Juvenile", "No test requirement", "Pre-Silver or higher", "Above Bronze", "Silver or higher"],
        ["Juvenile", "Preliminary PD or Bronze FD", "Silver or higher", "Above Bronze", "Pre-Gold or higher"],
        ["Intermediate", "Bronze PD or Pre-Silver FD", "Pre-Gold or higher", "Above Silver", "Gold"],
        ["Novice", "1+ dance of Silver PD, or Silver FD", "No restrictions", "No restrictions", "No restrictions"],
        ["Junior", "2+ dances of Pre-Gold PD, or Pre-Gold FD", "No restrictions", "No restrictions", "No restrictions"],
        ["Senior", "Gold PD or Gold FD", "No restrictions", "No restrictions", "No restrictions"]], 9),
      bullets(["Tests may be solo or partnered; all are standard-track tests. (p. 9)",
               "Assessed **as of April 1, 2027**, or when the Series registration is submitted — whichever is earlier. Pre-Juvenile: as of April 1, 2027. (p. 9)",
               "Pre-Juvenile only: under 13 on January 1, 2027. (p. 9)",
               "Rule 8361: a standard solo free dance test may be taken only after the prerequisites of that level. (p. 9)",
               "No skater may enter where they have passed the Skating Skills test three levels above the event level; skating up one level is allowed. (p. 5)"], 9)),
    sec("cmb-music", "Pattern Dance music in Combined events", 8,
      bullets(["Skater’s Choice; tempo within ± 2 BPM (± 3 for waltzes) and in the style of the dance. (p. 8)",
               "One track per event uploaded, plus a labelled backup CD rinkside. (p. 8)"], 8)),
  ]})

ALL_PAGES = GUIDE_PAGES + LEVEL_PAGES

# ================================================================== REFERENCE PAGES (stage 3)
from dances import D as DANCES
import csv as _csv, os as _os

def _dance_sec(x):
    rows = [("Event", x["event"]), ("What is skated", x["skate"]), ("Tempo", x["bpm"] + " beats per minute"), ("Measures per sequence", x["meas"]),
            ("Sequence time", "minimum %s · maximum %s" % (x["tmin"], x["tmax"]) if x["tmin"] != "—" else "maximum %s" % x["tmax"]),
            ("Maximum skating time", x["overall"]), ("Maximum level", "Level %d" % x["maxlv"])]
    rows.append(("Key Points" if not x["kps"][0].startswith("Cross") else "Key Points (Shadow)", "\n".join("• " + k for k in x["kps"])))
    blocks = [kv(rows, x["page"]),
              table(["Part", "Steps", "No. of steps", "Base (50%)", "75%", "90%"], [[a, b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], x["page"],
                    caption="Steps needed for each level threshold")]
    if x.get("note"): blocks.append(note(x["note"] + " (p. %d)" % x["page"], x["page"], kind="warn"))
    if x["slug"] in VAR_SLUGS:
        blocks.append(note("Diagram, Key Points, variation rules and required turns on one page: [link:/usfs-solo-dance/%s-variation|%s Variation Dance]." % (x["slug"], x["name"]), None))
    if x["slug"] in FIRST_SLUGS or x["slug"] in MORE_SLUGS:
        blocks.append(note("Diagram, Key Points, level thresholds and timing on one page: [link:/usfs-solo-dance/%s|%s]." % (x["slug"], x["name"]), None))
    return sec("pd-" + x["slug"], x["name"], x["page"], *blocks, level=3)

_tc = list(_csv.DictReader(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data", "timing-chart-v2.0.csv"))))
REF_PAGES = []
REF_PAGES.append({
  "slug": "pattern-dances", "title": "Pattern dance catalog & timing chart", "short": "Pattern dance catalog",
  "lead": "All 29 pattern dance diagrams of the 2027 Series in one place: tempo, sequence times, maximum skating time, Key Points and how many steps each level needs — plus the Skater’s Choice timing chart.",
  "pages": (46, 99),
  "sections": [
    sec("pd-how", "How to read this page", 46,
      bullets(["Every dance uses the **Solo Series Dance Steps** shown on its diagram; the diagrams themselves are in the USFS PDF (link at each dance). (p. 44)",
               "**Sequence time** is the window the Referee checks when timing your music: start the watch on beat one and stop on beat one of the measure after the last measure of the sequence. (p. 86)",
               "**Maximum skating time** runs from the first movement to the final stop; going over costs a program-time deduction. (p. 8)",
               "Steps needed are the Handbook’s own numbers for 50%, 75% and 90% of the steps; Level 4 needs 100% without interruption. (pp. 46, 63, 69)"], 46)),
    sec("pd-calc", "Check your music", 8, note("Enter your track’s BPM or tap the beat in the [link:/usfs-solo-dance/music-calculator|music tempo calculator] to see whether it fits the tempo and sequence-time window of your dance.", None)),
    sec("pd-b", "Solo Pattern Dance events (Appendix B)", 46, p("Preliminary to International — first dance and second (Variation) dance of each level.", 46)),
    *[_dance_sec(x) for x in DANCES if 47 <= x["page"] <= 62],
    sec("pd-c", "Combined events (Appendix C)", 63, p("The Pattern Dance of Juvenile, Intermediate and Novice, and the Pattern Dance Elements of the Junior and Senior Rhythm Dance.", 63)),
    *[_dance_sec(x) for x in DANCES if 64 <= x["page"] <= 68],
    sec("pd-d", "Shadow Dance (Appendix D)", 69, p("One dance per Shadow level. Key Points: cross tracking, distance and — from Pre-Gold — the required turn/steps.", 69)),
    *[_dance_sec(x) for x in DANCES if x["page"] >= 70],
    sec("pd-timing", "Skater’s Choice timing chart (v2.0, October 30, 2026)", 98,
      table(["Dance", "Sequences", "BPM", "Measures × beats", "Min. sequence", "Max. sequence", "Max. overall"],
            [[r["dance"], r["sequences"], r["bpm"], "%s × %s" % (r["measures_per_sequence"], r["beats_per_measure"]), ":" + r["min_seq"], ":" + r["max_seq"], r["max_overall"]] for r in _tc], 98,
            caption="All dances in the chart, including dances not skated in the 2027 Series"),
      note("For Juvenile–Novice qualifying partnered dances the chart refers to the referee timing marks on the domestic key point diagrams. If the timing is very close, the benefit goes to the athlete. (pp. 98–99)", 99, kind="rule"),
      note("Cross-check: every sequence time on the diagrams matches this chart except the Viennese Waltz maximum (diagram 0:35.7, chart 0:23.4). For the Dutch, Willow, Starlight and Viennese Waltz the time windows correspond to ±2 BPM, although the diagrams say ±3.", None)),
  ]})

ISU = "/solo-ice-dance-rules"
REF_PAGES.append({
  "slug": "isu-vs-usfs", "title": "ISU vs USFS Solo Ice Dance — differences", "short": "ISU vs USFS",
  "lead": "The U.S. Series and International Solo Ice Dance share most technical rules, but not all. Where they differ in 2026/27 and 2027 — categories, pattern dances, illusions, deductions and more.",
  "pages": (5, 41),
  "sections": [
    sec("cmp-why", "Why this matters", 5,
      p("Most of the USFS Handbook follows the ISU Solo Ice Dance texts — often word for word — and uses the same element codes. A skater who competes in both systems can still lose points on the differences below. The USFS Handbook itself warns about one of them: illusions. (p. 5)", 5)),
    sec("cmp-table", "Side by side", 5,
      table(["Topic", "ISU International Solo Ice Dance 2026/27", "USFS Solo Dance Series 2027"], [
        ["Season", "2026/27 (ISU season)", "“2027” Series: registration Jan 4 – Apr 1, 2027, ending with the National Solo Dance Final"],
        ["How the category is set", "By **age** (before July 1): Basic Novice under 14 · Intermediate Novice under 16 · Advanced Novice 10–17 · Junior 13–20 · Senior 17+", "By **tests passed** (and not passed): Pre-Juvenile (under 13, pilot) · Juvenile · Intermediate · Novice · Junior · Senior"],
        ["Novice-level segments", "**Two** Pattern Dances + Free Dance", "**One** Pattern Dance + Free Dance"],
        ["Pattern dances", "Basic Novice: Willow Waltz, Tango Fiesta · Intermediate Novice: Foxtrot, American Waltz · Advanced Novice: Paso Doble + choreographic exit, Blues", "Juvenile: Tango Fiesta · Intermediate: Foxtrot · Novice: Paso Doble + choreographic exit"],
        ["Free Dance duration", "1:30 / 1:50 / 2:20 / 3:00 / 3:30", "Same: 1:30 (Pre-Juvenile, Juvenile) / 1:50 / 2:20 / 3:00 / 3:30"],
        ["Free Dance maximum level (novice levels)", "Basic Novice L1 · Intermediate Novice L2 · Advanced Novice L3", "Pre-Juvenile L1 · Juvenile L2 · Intermediate L3 · Novice L4"],
        ["Junior / Senior Rhythm Dance", "“Rhythm and Waltz”; Westminster Waltz (Junior), Golden Waltz + CDE (Senior)", "Same theme, same Pattern Dance Elements and CDE"],
        ["Senior Free Dance choreographic elements", "**Two** different", "Same: **two** different (corrected in V2) (p. 17)"],
        ["Illusions", "Illegal only if **more than one rotation** — a single-rotation illusion is allowed", "**All illusions are illegal** (U.S. ban stays)"],
        ["Illegal element deduction", "−2.0 Junior/Senior, **−1.0** Novice categories", "**−2.0 for every category** (the −1.0 is struck out on p. 41; p. 19 still mentions 1.0 for Novice categories)"],
        ["Other deductions", "Half for Novice categories", "Half for Pre-Juvenile to Novice and for Preliminary–Silver pattern, Variation and Shadow events"],
        ["Turn names", "Mohawk, Choctaw", "C Step (= Mohawk), S Step (= Choctaw) on the diagrams"],
        ["Events only in the U.S.", "—", "Solo Pattern Dance events Preliminary–International, Variation Dances, Shadow Dance (pairs of skaters), Pre-Juvenile Free Dance pilot"],
      ], 5, caption="ISU column: ISU General Rules and Requirements v4.1 and Technical Rules v5.0 as published on our ISU pages")),
    sec("cmp-same", "What is the same", 18,
      bullets(["Characteristics of levels for Dance Spins, Edge Elements, Twizzles, Step Sequences, One Foot Turns, CDE and choreographic elements follow the ISU texts. (pp. 18–41)",
               "One retrogression or loop in the Choreographic Character Step Sequence, the “e” symbol for choreographic elements, the Charlotte “45 degrees or less”. (p. 5)",
               "Sequential Twizzles at novice levels: up to two steps between the Twizzles. (pp. 11–13)"], 18)),
    sec("cmp-links", "Read the full rules", 5,
      bullets(["ISU: [link:/solo-ice-dance-rules|Solo Ice Dance Rules 2026/27] — by category: [link:/solo-ice-dance-rules/basic-novice|Basic Novice], [link:/solo-ice-dance-rules/intermediate-novice|Intermediate Novice], [link:/solo-ice-dance-rules/advanced-novice|Advanced Novice], [link:/solo-ice-dance-rules/junior|Junior], [link:/solo-ice-dance-rules/senior|Senior].",
               "USFS: [link:/usfs-solo-dance/juvenile|Juvenile], [link:/usfs-solo-dance/intermediate|Intermediate], [link:/usfs-solo-dance/novice|Novice], [link:/usfs-solo-dance/junior|Junior], [link:/usfs-solo-dance/senior|Senior]."], 5),
      note("Comparison prepared by Krigor Studio from both official documents. Each federation’s own text prevails for its competitions.", None)),
  ]})

GLOSS = [
  ("A-Steps / B-Steps", "The “woman’s” (follow) and “man’s” (lead) steps of a pattern dance. Solo skaters skate the steps named for each dance.", 45),
  ("Solo Series Dance Steps", "The set of steps every competitor skates for a dance in the Series, as shown on the diagram.", 44),
  ("Sequence / Section", "One full pattern of a dance; some dances are judged in two sections per sequence.", 45),
  ("Key Point", "A group of steps checked for correct edges, turns, foot placement and timing; called Yes, Timing, No or X. Only “Yes” counts for level.", 44),
  ("Interruption", "Prescribed steps are missed because of a fall, stumble, loss of balance or touchdown. A wrong step or wrong timing alone is not an interruption.", 44),
  ("C Step (Mohawk)", "A turn from one foot to the other, forward to backward or back, on the same kind of edge (outside to outside or inside to inside). Open and Closed C Steps differ in where the free foot is placed.", 43),
  ("S Step (Choctaw)", "A turn from one foot to the other that changes the edge (outside to inside or inside to outside). Open, Closed and Swing S Steps exist.", 44),
  ("Cross Roll (CR)", "The free leg passes the skating foot and is placed on the ice for a new outside curve, creating a rolling movement.", 43),
  ("Cross Stroke (XS)", "A step started with the feet crossed so the push comes from the outside edge of the foot becoming free.", 44),
  ("Crossed step in front / behind (XF / XB)", "The free foot is placed on the ice crossed tightly in front of / behind the skating leg (crossed below the knees).", 44),
  ("Swing Roll / Swing Rocker / Swing Counter", "Steps or turns where the free leg swings past the skating foot before or after.", 45),
  ("Slip Step", "A straight-line step with both blades flat while the free foot slides forward to full extension.", 45),
  ("Twizzle", "A travelling turn on one foot with one or more quick continuous rotations. Single = 1–1.5, double = 2–2.5, triple = 3–3.5 rotations.", 45),
  ("Cross Tracking (Shadow)", "Partners skate side by side down the rink and cross each other’s track on the end pattern so they change sides for the next sequence.", 45),
  ("Variation Dance", "One sequence of a pattern dance followed by the skater’s own pattern-dance-like step sequence with required turns.", 23),
  ("PDE", "Pattern Dance Element — the part of a pattern dance skated inside the Junior/Senior Rhythm Dance (1WW, 2WW, 1GW).", 89),
  ("CDE", "Creative Dance Element — new Senior Rhythm Dance element with a stop, a sliding movement and presentation to all four sides.", 37),
  ("ChSt · ChSl · ChSp · ChTw", "Choreographic Character Step Sequence · Sliding Movement · Spinning Movement · Twizzling Movement.", 89),
  ("SpEe · CrEe · SeEe · IBEe", "Edge Elements: Spiral · Crouch · Spread Eagle · Ina Bauer type.", 89),
  ("DSp", "Dance Spin.", 89),
  ("MiSt · DiSt · CiSt · SeSt", "Step Sequences: Midline · Diagonal · Circular · Serpentine.", 89),
  ("OFT", "One Foot Turns Sequence: Rocker, Bracket, Counter and Twizzle on one foot.", 89),
  ("SqTw · SoTw", "Sequential Twizzles (two Twizzles, few steps between) · Solo Twizzle Series (Junior/Senior Free Dance).", 89),
  ("ExEl", "Extra Element — an element beyond the allowed number, or a spin/edge element inside a step sequence: no value and a deduction.", 91),
  ("* (asterisk)", "Element not according to requirements: no value, but no deduction.", 91),
  ("e", "A confirmed choreographic element with an error: GOE reduced by one grade, capped at +4.", 91),
  ("< / <<", "Pattern Dance Element interrupted for one measure or less / more than one measure: level −1 / −2.", 91),
  ("F / Fx", "Fall in an element / multiple falls in an element.", 91),
  ("PPC", "Planned Program Content sheet — required before the skater may take the ice.", 5),
  ("NQ", "Nonqualifying (non-Series) event; same pattern dances and technical rules unless its announcement adds specifications.", 3),
  ("NSDF", "National Solo Dance Final — the end of the Series; invitations go to the top skaters of each Section.", 3),
  ("IJS · ijsLive", "International Judging System; ijsLive publishes results live and is required at Series events.", 3),
]
REF_PAGES.append({
  "slug": "glossary", "title": "Glossary & element codes", "short": "Glossary",
  "lead": "Terms and codes used in the 2027 Solo Dance Series Handbook, in plain words — from C Step and Key Point to ExEl and the “e” symbol.",
  "pages": (43, 91),
  "sections": [
    sec("gl-terms", "Terms and codes", 43,
      table(["Term / code", "Meaning", "Handbook page"], [[a, b, "(p. %d)" % pg] for a, b, pg in GLOSS], 43)),
  ]})

ALL_PAGES = GUIDE_PAGES + LEVEL_PAGES + REF_PAGES

# ================================================================== TECHNICAL RULES
LV = lambda rows, page, cap=None: table(["Level", "Requirements"], rows, page, caption=cap)
REF_PAGES.insert(0, {
  "slug": "technical-rules", "title": "Technical rules & levels", "short": "Technical rules",
  "lead": "How the Technical Panel calls every required element in the 2027 Series: basic principles, Dance Spins, Edge Elements, Twizzles, Step Sequences, One Foot Turns, CDE, choreographic elements, illegal elements and falls.",
  "pages": (18, 41),
  "sections": [
    sec("tr-basic", "Basic principles of calling", 19,
      bullets([
        "The panel calls **what is skated**, whatever the Planned Program Content sheet says. (p. 19)",
        "An element gets a level only if it meets the Basic Level requirements; movements that do not meet them are not identified. (p. 19)",
        "Loss of control with extra support (touchdown of free foot or hand) after the element started: −1 level per error for Dance Spin, Edge Elements, Twizzles, One Foot Turns and CDE. More than one touchdown or uncontrolled step with a weight shift is an interruption. (p. 19)",
        "An element started within the program time (+10 s) is called until it stops; one started later is not identified. (p. 19)",
        "A Dance Spin (FD) or Edge Element inside a step sequence when not permitted: the sequence keeps its level, plus ExEl and −1.0 (−0.5 Novice and below), e.g. MiSt4+ExEl. A spin inside a Rhythm Dance step sequence is simply ignored. (p. 19)",
        "An illegal element during an element: the element is still called (or ignored if below Basic Level) **and** the illegal-element deduction applies. (p. 19)",
        "Entry, middle and exit features count only if performed continuously with the element, without a pause. (p. 19)",
        "A step is complete when the skating foot leaves the ice; every push or weight transfer on two feet (scooter push included) is a step. (p. 19)",
        "A difficult turn inside a retrogression (entry and exit edge) is not counted for level. (p. 19)",
      ], 19)),
    sec("tr-spin", "Dance Spins", 24,
      p("A Dance Spin is performed **on the spot** on one foot, with or without change of foot; it needs at least three continuous rotations on one foot. (pp. 24–25)", 24),
      bullets([
        "Only the first Dance Spin counts; another spin of three or more rotations is ExEl (−1.0, −0.5 Novice and below). (p. 24)",
        "Travelling across the ice turns it into a Twizzle-like movement (choreography); a flying entry is illegal. (p. 24)",
        "Touchdown or a push without changing feet: −1 level; a touchdown longer than ½ rotation is an interruption. (p. 24)",
        "Dance Spins in the Rhythm Dance are ignored. A Difficult Variation needs 3 continuous rotations. (p. 24)",
        "Changing feet: only from one foot to the other — extra steps create a separate spin. (p. 25)",
      ], 24),
      table(["Basic position", "Difficult variations (examples)"], [
        ["Upright", "Biellmann · full layback or sideways bend · split with free boot above the head · doughnut/ring · [new] Charlotte (torso to skating leg at **45° or less**)"],
        ["Sit", "Skating thigh at least parallel to the ice with free leg forward, backward, to the side, or crossed behind"],
        ["Camel", "Shoulders turned up ≥45° past vertical · doughnut · heel pulled above head · near-full split · free leg above horizontal (one position for 3 rotations)"],
        ["Entry / exit", "Unexpected entry (an illusion is not “unexpected” and is illegal in the U.S.) · complex creative steps directly before or after"],
        ["Direction", "Change of spinning direction with at least three rotations each way"]], 24, caption="Positions and features (pp. 24–25)"),
      LV([["Base", "At least 3 rotations on one foot"],
          ["Level 1", "1 Difficult Variation **or** a change of direction"],
          ["Level 2", "2 Difficult Variations from 2 basic positions **or** 1 Difficult Variation + change of direction"],
          ["Level 3", "3 Difficult Variations from 3 basic positions **or** 2 from 2 positions + change of direction"],
          ["Level 4", "4 Difficult Variations from 3 positions **or** 3 from 3 positions + change of direction (including a Difficult Variation) **or** 3 from 3 positions + difficult entry or exit"]], 26, "Characteristics of levels — Dance Spin")),
    sec("tr-edge", "Edge Elements", 27,
      table(["Type", "What it is"], [
        ["Spiral (SpEe)", "One blade on the ice, free leg (knee and foot) above the hip — arabesque, split, Biellmann, Kerrigan, 135° Fan, attitude…"],
        ["Crouch (CrEe)", "Two knees bent with thighs at least parallel to the ice, or one bent with the other leg extended; Shoot the Duck; an inside spread eagle in a full crouch"],
        ["Spread Eagle (SeEe)", "Forward and backward edge on the same curve — only an **outside** spread eagle counts as a short edge element"],
        ["Ina Bauer (IBEe)", "Forward and backward edge on different parallel tracings"]], 27),
      bullets([
        "**Short Edge Element:** one continuous edge held 3–8 s in position. **Combination:** two short edge elements on two curves (S-shape), each at least 3 s, at most 13 s in total, up to 2 steps between them. (p. 27)",
        "Held less than 3 s: not identified. More than 2 steps between the parts: called as two short elements. (pp. 28–29)",
        "Repeating a type is * (no value) — except the second part of a combination; Spiral type at most twice, in different positions. (p. 28)",
        "Touchdown by hand: −1 level per touchdown (only the affected part of a combination). Any deviation from the established edge: −1 level. Done entirely on a flat: Basic Level only. (pp. 28, 31)",
        "A Difficult Position counts the first time only (except when kept through a Change of Edge in a combination). (p. 28)",
      ], 27),
      table(["Feature", "Examples"], [
        ["Difficult position", "Spiral: full split, doughnut, Biellmann, Kerrigan (= split held behind), 135° Fan · Crouch: Hydroblade · any outside Spread Eagle · any outside Ina Bauer (held 3 s)"],
        ["Entry", "Complex creative steps directly before · difficult/transitional entry (e.g. from a Twizzle or jump) · unexpected entry"],
        ["Exit", "Complex creative steps directly after · straight into a Twizzle or difficult turn · into a different position or a brief different edge-element type"],
        ["Arm / upper body", "Significant continuous arm movement for 3 s · spiral with shoulders turned up ≥45° · back arched with head tilted in Ina Bauer or 135°"],
        ["Combination only", "Difficult turn (Rocker, Counter, Twizzle, Bracket) as the connecting step · clean change of edge between the two parts"]], 29, caption="Features (pp. 29–30)"),
      LV([["Base", "Any type established for at least 3 seconds"], ["Level 1", "+ 1 feature (entry, exit or arm)"],
          ["Level 2", "+ 2 features **or** 1 Difficult Position"], ["Level 3", "+ 3 features **or** Difficult Position + 1 feature"],
          ["Level 4", "Difficult Position + 2 features"]], 31, "Characteristics of levels — Edge Elements"),
      note("Spiral positions with descriptions are in Appendix E of the Handbook (pp. 79–81); the photos there are not reproduced here.", 79, kind="rule")),
    sec("tr-twz", "Twizzles", 32,
      bullets([
        "The first set of Twizzles is the required one; a second set after it is a Choreographic Twizzling Movement. (p. 32)",
        "One uncontrolled step = −1 level; more is an interruption. Entry from a stand-still or a full stop between Twizzles: −1 level. (p. 32)",
        "A Twizzle that becomes a pirouette or checked 3-turns: −1 level per Twizzle affected. Too many or too few steps between Twizzles: −1 level. (p. 32)",
        "[new] Senior Solo Twizzles: a different skating foot on one of the three Twizzles is required for Levels 3 and 4. (p. 32)",
        "A feature counts once, when done correctly, established within the first half rotation and held for the rotations needed for that level. (p. 33)",
        "“C” features attempted in the Rhythm Dance cannot be reused in the Free Dance for level. (p. 33)",
      ], 32),
      table(["Group", "Features"], [
        ["A — arms", "Elbows at or above shoulder level · continuous arm motion · hands joined behind and away from the body · hands joined in front with straight arms"],
        ["B — legs", "Coupé (≥45° open hip) · holding the blade or boot · free foot crossed behind near the ice · free leg extended >45° · sit position · up-down wave of the skating knee"],
        ["C — upper body, entry, exit", "Additional Twizzle (≥3 rotations, different entry edge, max 1 step before) · Dance Jump entry (Jr/Sr) · two Twizzles on one foot with a change of direction (Jr/Sr) · creative/difficult/unexpected entry · body core off the vertical axis"]], 32, caption="Feature groups (pp. 32–33)"),
      table(["Level", "Pre-Juvenile – Junior", "Senior RD", "Senior FD (3 Twizzles)"], [
        ["Base", "1 rotation each", "1 rotation each", "1 rotation each"],
        ["Level 1", "2 rotations + 1 feature", "2 rotations + 1 feature", "2 rotations + 1 feature"],
        ["Level 2", "2 rotations + 2 features (2 groups); different entry edge and direction", "3 rotations + 2 features; different edge and direction", "2 rotations + 2 features; different entry edges, 2 directions"],
        ["Level 3", "3 rotations + 3 features (3 groups)", "4 rotations + 3 features", "3 rotations + 3 features + different skating foot"],
        ["Level 4", "4 rotations + 4 features (3 groups)", "5 rotations + 4 features", "4 rotations + 4 features + different skating foot"]], 34, caption="Characteristics of levels — Twizzles (p. 34)")),
    sec("tr-step", "Step Sequences (Style B)", 35,
      bullets([
        "The first step sequence of a required group counts; a wrong pattern (e.g. Circular when Midline/Diagonal is required) is * with no value and no deduction. (p. 35)",
        "Percentages refer to the overall pattern (straight line, circle, serpentine…). (p. 35)",
        "Difficult turns: Rocker, Counter, Bracket, Twizzle (Levels 1–2), double Twizzle (Levels 1–4), forward outside C Step or S Step. Only the first attempt of each counts. (p. 35)",
      ], 35),
      LV([["Base", "Interruptions in no more than 50% of the pattern"], ["Level 1", "≤ 50% interrupted; at least 1 type of difficult turn"],
          ["Level 2", "≤ 25%; at least 3 types; multidirectional steps/turns"], ["Level 3", "≤ 10%; at least 4 types; multidirectional"],
          ["Level 4", "No interruptions; at least 5 types; multidirectional; all steps and turns 100% clean"]], 35, "Characteristics of levels — Style B Step Sequence")),
    sec("tr-oft", "One Foot Turns Sequence (OFT)", 36,
      bullets(["Rocker, Bracket, Counter and Twizzle on one foot; called when all four were attempted or one or two were missed by an error. Extra one-foot turns and power pulls are allowed. (p. 36)",
               "An error anywhere in a turn means the turn does not count — a flawed double Twizzle does not count even as a single. Levels 3–4 need a double Twizzle; for Senior a Twizzle as the last turn is not counted. (p. 36)"], 36),
      LV([["Base", "At least 2 types executed"], ["Level 1", "1 type correct"], ["Level 2", "2 different types correct"], ["Level 3", "3 different types correct"],
          ["Level 4", "All 4 types correct and 100% clean"]], 36, "Characteristics of levels — OFT")),
    sec("tr-cde", "Creative Dance Element (Senior RD)", 37,
      p("Starts with a brief stop or skid; barrier to barrier on either axis; levels come from a dance stop of up to 5 s, a moving sliding movement of at least 2 s and presentation to all four sides. An edge element inside the CDE is ExEl. Full details on the [link:/usfs-solo-dance/senior#sr-cde|Senior page]. (p. 37)", 37)),
    sec("tr-choreo", "Choreographic elements", 38,
      table(["Element", "Confirmed when…", "Key rules"], [
        ["Spinning Movement (ChSp)", "At least 3 continuous rotations, stationary or travelling", "On two feet, alternating feet, or one foot and one knee — not two knees; must not meet Dance Spin requirements; a pause in the first 3 rotations breaks it"],
        ["Twizzling Movement (ChTw)", "Two parts of at least 2 travelling rotations each", "Only after the required Twizzles; up to 3 steps between the parts in the definition, more than 5 steps = interruption, ignored"],
        ["Character Step Sequence (ChSt)", "Steps around the short or long axis, barrier to barrier", "Starts with a stop or skid within 2 m of a barrier; pattern different from the Style B sequence; [new] one retrogression or loop permitted; controlled touching of the ice allowed for Novice, Junior, Senior only; stops up to 5 s"],
        ["Sliding Movement (ChSl)", "Controlled slide of at least 2 s", "Any part of the body; ending on two knees or sitting/lying is called with a fall/illegal deduction; a simple lunge is not a slide"]], 40),
      bullets(["Only the first required number of different choreographic elements are identified. A choreographic movement used as an entry/exit of another element counts only as that feature. (p. 39)",
               "[new] **“e” symbol:** a confirmed element with an error (e.g. more than 2 m from a barrier, a forbidden retrogression, a stop too long) loses one GOE grade, capped at +4. (p. 40)"], 39)),
    sec("tr-illegal", "Illegal elements and falls", 41,
      bullets([
        "**Fall:** loss of control with most of the body weight on the ice on anything other than the blades. Kneeling on both knees is a fall unless it is a permitted slide or allowed in the ChSt/CDE. (p. 41)",
        "Illegal in all Solo Ice Dance: jumps of more than ½ revolution (incl. back flips) · two or more consecutive ½-rotation jumps · lying or sitting on the ice where not permitted · ½-rotation jumps or edge split jumps with ≥90° at the thighs · flying entries to Dance Spins · [new] touching the ice with the hand(s) on purpose (except ChSl, ChSt, CDE) · **illusions**. (p. 41)",
        "In Pattern, Variation and Shadow Dances, also illegal in the opening or exit: any edge element or spin that would meet a basic level. (p. 41)",
        "Deduction: **−2.0 per violation for every category**. (pp. 41, 96)",
      ], 41)),
  ]})

# ================================================================== OFFICIALS
REF_PAGES.insert(1, {
  "slug": "officials", "title": "Officials, GOE & deductions", "short": "Officials & GOE",
  "lead": "The Series Officials’ Manual and charts: panel requirements, judge and referee duties, technical panel protocol, element codes, symbols, GOE guides, program components and who applies each deduction.",
  "pages": (82, 97),
  "sections": [
    sec("of-panels", "Event panels", 83,
      bullets(["Each competition names a Solo Series Lead Referee and a Technical Panel Leader one month ahead. (p. 83)",
               "Panel options: TC + 1 or 2 Technical Specialists + Data Operator + Referee (or Referee/Judge) + judges. One-specialist panels are for Pattern Dance only and not advised for Variation Dance. (p. 83)",
               "Rhythm and Free Dance: **mandatory** Technical Controller + two Technical Specialists. Combined events: a majority of Qualifying-or-higher Dance Competition Judges. (p. 83)",
               "Dance Test and Nonqualifying judges may only be a minority; all Dance Test to Qualifying judges need the Solo Dance Judges’ webinar. Closely related persons cannot all be judges. (p. 83)",
               "[new] A Nonqualifying-and-above Dance and/or Certified Solo Dance Technical Controller or Specialist may serve in either role, TC or TS, at all Solo Dance Qualifying Series and Final events. (p. 83, V2)",
               "Active coaches may not serve as Technical Controller; the Lead Referee must be a Sectional-or-higher Dance Referee. (p. 83)"], 83)),
    sec("of-judge", "Judges and Referee", 84,
      bullets(["Judges give a GOE for every element and the three component marks, and vote on choreographic, music and costume deductions — a deduction applies when the majority of the panel (judges + referee) votes for it. (p. 84)",
               "The Referee times Call to Start (30 s → −1.0, over 1 min → withdrawn), total skating time, BPM of every Pattern Dance and PDE, edge element duration and interruptions, and applies those deductions. (pp. 84–85)",
               "Two stopwatches: one for Call to Start and total time, one for BPM and interruptions. BPM finder apps are not allowed. (pp. 85–86)",
               "A skater who stops before the required sequences is not brought back; only the part skated is judged. (p. 86)"], 84),
      table(["Step", "How the Referee times BPM"], [
        ["1", "Find the number of measures per sequence and the allowed sequence-time window on the diagram."],
        ["2", "Start the watch on beat one of a measure; count measures; stop on beat one of the measure after the last one (e.g. 4 measures → stop on “5”)."],
        ["3", "Compare with the window (human error ≈ 0.03 s); time the first sequence so it can be re-checked. Very close timing benefits the athlete."]], 86, caption="BPM timing (pp. 86, 99)")),
    sec("of-tp", "Technical panel protocol", 87,
      bullets(["TS2 (or the TC) pre-calls each element from the PPC sheet; TS1 identifies each element as it starts and gives the level when it ends; reviews are called TS1 → TS2 → TC. (p. 87)",
               "“Drop a box” keeps a place for an element that may be added on review; after reviews the Data Operator reads everything back and the TC authorizes. (p. 87)",
               "Shadow Dance: TS1 watches Cross Tracking (and from Pre-Gold the required Turn/Steps), TS2 the distance; Key Points are entered in the order Cross Tracking, Distance, Turn/Steps — e.g. “F1 kpYN”, “USAT3 kpYYN”. (p. 88)"], 87),
      table(["Group", "Codes"], [
        ["Choreographic", "ChSt · ChSl · ChSp · ChTw"], ["Creative Dance Element", "CDE (Senior RD)"], ["Edge Elements", "CrEe · IBEe · SpEe · SeEe; combinations e.g. SpEe+CrEe"],
        ["Pattern Dances", "Per diagram (e.g. RPD3, TFx, 1WW/2WW, 1GW)"], ["Spin", "DSp"], ["Step Sequences", "CiSt · DiSt · MiSt · SeSt · OFT"], ["Twizzles", "SqTw · SoTw"]], 89, caption="IJS element codes 2027 (p. 89)")),
    sec("of-symbols", "Symbols on the protocol", 91,
      table(["Symbol", "Meaning", "Value"], [
        ["<", "PDE interrupted for one measure or less", "Level −1"], ["<<", "PDE interrupted for more than one measure", "Level −2"],
        [">", "Edge element longer than allowed (confirmed by Referee and panel)", "−1.0"], ["ExEl", "Extra element", "−1.0"],
        ["*", "Element not according to requirements", "No value, no deduction"], ["F / Fx", "Fall / multiple falls in an element", "−1.0 per fall"],
        ["e", "Choreographic element with an error", "GOE −1 grade, max +4"]], 91, caption="Pre-Juvenile – Novice and Preliminary – Silver pattern/Variation/Shadow events: half values, except illegal elements (−2.0)")),
    sec("of-goe", "GOE guides", 92,
      table(["GOE", "Pattern Dances (p. 92)", "Required elements incl. PDE and choreo (p. 93)"], [
        ["+5", "100% of steps held for the beats; no errors; more than 8 positive features", "In musical structure; no errors; all features attempted are positive (more than 8)"],
        ["+4", "100% held; no errors; 7–8 positive features, no negatives", "No errors; 7–8 positive features, no negatives"],
        ["+3", "90% or more held; slight loss of control / one touchdown at most; 5–6 positive", "Slight loss of control / one touchdown at most; 5–6 positive"],
        ["+2", "90% or more held; slight loss of control / one touchdown at most; 3–4 positive", "3–4 positive"],
        ["+1", "90% or more held; slight loss of control / one touchdown at most; 1–2 positive", "1–2 positive"],
        ["0", "75% or more held; one touchdown or loss of control; basic execution", "Mostly in musical structure; one touchdown; positives = negatives"],
        ["−1 … −5", "Below 75% held or out of musical structure; stumbles, falls or serious errors; increasing numbers of negative features", "Out of structure/character; stumbles, falls, serious errors; increasing numbers of negative features"]], 92,
        caption="Condensed — see the charts in the PDF for the full feature lists"),
      bullets(["Pattern Dance positives include: quality and sureness of edges (2–4), smooth and effortless (2), 100% timing (2), glide and flow (2), character and style (1–2), body lines (1), full use of the ice with the correct pattern (2), Shadow unison and spacing (1–2). (p. 92)",
               "Pattern Dance negatives include: poor execution (1–4), incorrect step/turn (1 each), not starting on the strong beat (2), lack of glide (1–3), wrong character (1–2), poor lines (1), [new] pattern incorrect incl. crossing the long axis when not permitted — Novice and below (1–2), Shadow spacing (1–2). (p. 92)",
               "Required elements: a not-permitted item inside an element (loop, retrogression, stop) costs 2 negatives each; a stop longer than permitted in Step Sequence, CDE or ChSt costs 2. (p. 93)"], 92)),
    sec("of-pcs", "Program components", 94,
      table(["Segment", "Components"], [
        ["Pattern Dances", "**Timing** (skating in time, on the strong beat, first step on beat one) · **Presentation** (rhythm and style of the dance, expression, spatial awareness) · **Skating Skills** (edges, steps, turns, glide, flow, power, ice coverage)"],
        ["Rhythm and Free Dance", "**Composition** (use of space, connections, musical phrasing, not like a singles program) · **Presentation** (engagement, variety and contrast, musical sensitivity) · **Skating Skills** (variety and clarity of edges and turns, balance, flow, power)"]], 94),
      bullets(["Serious errors cap the marks: one serious error → maximum 9.50, two or more → maximum 8.75 (when they only minimally affect the program). (pp. 94–95)",
               "More than two consecutive crossovers between elements lower Composition and Skating Skills. (pp. 5, 95)"], 94)),
    sec("of-ded", "Deductions — who is responsible", 96,
      table(["Deduction", "Value (Jr/Sr)", "Applied by"], [
        ["Program time violation", "−1.0 per 5 s", "Referee"], ["Tempo — Pattern Dance and PDE", "−1.0", "Referee"],
        ["Interruption 10–20 s / 20–30 s / 30–40 s", "−1.0 / −2.0 / −3.0", "Referee"], ["Interruption with 3 extra minutes to resume", "−3.0", "Referee"],
        ["Late start (30 s – 1 min)", "−1.0", "Referee"], ["Costume or decoration falls on the ice", "−1.0", "Referee"],
        ["Edge element over 8 s (combination 13 s)", "−1.0", "Referee"], ["Costume / prop violation", "−1.0", "Referee + judges (majority)"],
        ["Music requirements", "−2.0", "Referee + judges (majority)"], ["Choreography restrictions (stops, staying in place)", "−1.0", "Referee + judges (majority)"],
        ["Fall", "−1.0 per fall", "Technical panel"], ["Illegal element / movement / pose", "−2.0 per violation (all categories)", "Technical panel"],
        ["Extra element (ExEl)", "−1.0", "Technical panel"], ["Element not according to requirements (*)", "No value, no deduction", "Computer + TC"]], 96,
        caption="Half values for Pre-Juvenile – Novice and Preliminary – Silver pattern events, except illegal elements"),
      note("The deduction chart still lists “Illusions of more than one rotation” (ISU wording), while p. 41 and p. 5 ban all illusions in the U.S. (p. 97)", 97, kind="warn")),
  ]})
ALL_PAGES = GUIDE_PAGES + LEVEL_PAGES + REF_PAGES

# ================================================================== MUSIC TEMPO CALCULATOR
import re as _re
def _secs(s):
    if not s or s == "—": return None
    m, _, sec = s.rpartition(":"); return round((int(m) if m else 0) * 60 + float(sec), 2)
def _calc_data():
    out = []
    for x in DANCES:
        meas = _re.match(r"(\d+) of (\d+)", x["meas"] or "")
        if x["slug"] == "golden-waltz": beats = 105
        elif meas: beats = int(meas.group(1)) * int(meas.group(2))
        else: continue
        bm = _re.match(r"(?:at least )?(\d+)(?: ± (\d))?", x["bpm"])
        sk = x["skate"]; m1 = _re.match(r"(\d) sequences?", sk)
        seqs = int(m1.group(1)) if m1 else max(1, len(_re.findall(r"Seq\. \d", sk))) if "Seq." in sk else 1
        out.append({"id": x["slug"], "name": x["name"], "event": x["event"], "page": x["page"], "beats": beats,
                    "bpm": int(bm.group(1)), "tol": int(bm.group(2)) if bm.group(2) else None, "atLeast": x["bpm"].startswith("at least"),
                    "tmin": _secs(x["tmin"]), "tmax": _secs(x["tmax"]), "overall": _secs(x["overall"]), "seqs": seqs})
        d = out[-1]
        # Handbook V1: on some ±3 waltzes the Referee's time window matches ±2 BPM; Viennese Waltz diagram prints a different maximum
        d["win2"] = bool(d["tol"] == 3 and d["tmin"] and abs(beats * 60 / (d["bpm"] + 2) - d["tmin"]) < abs(beats * 60 / (d["bpm"] + 3) - d["tmin"]))
        m2 = _re.search(r"maximum sequence time of 0:(\d+\.\d)", x.get("note") or "")
        if m2: d["diagMax"] = float(m2.group(1))
    return out
CALC = _calc_data()

REF_PAGES.insert(3, {
  "slug": "music-calculator", "title": "Skater’s Choice music tempo calculator — Solo Dance Series 2027", "short": "Music calculator",
  "lead": "Check Skater’s Choice music before you upload it: enter the BPM, tap the beat or time one sequence like the Referee does — and see whether the tempo and sequence time fit the 2027 Series rules for your dance.",
  "pages": (8, 99),
  "sections": [
    sec("calc-tool", "Check your music", 8,
      note("**Solo Dance Series 2027 only.** This calculator uses the rules and pattern dance diagrams of the 2027 Solo Dance Series Handbook V2 (tempo ± 2 BPM, ± 3 for waltzes, p. 8), including the Shadow Dance, the Novice Paso Doble and the Junior/Senior PDE sections. For Ice Dance (couples) competitions and pattern dance tests use the [link:/skaters-choice-music-calculator|Skater’s Choice music tempo calculator for Ice Dance and tests].", 8),
      {"k": "calc", "data": CALC, "page": 8}),
    sec("calc-how", "How the check works", 86,
      bullets(["**Tempo:** the music must be within ±2 beats per minute of the required tempo (±3 for waltzes) and in the style of the dance. (p. 8)",
               "**Sequence time:** the Referee times one sequence from beat one to beat one of the next measure and compares it with the window on the diagram; very close timing benefits the athlete. (pp. 86, 99)",
               "**Skating time:** timed from the first movement to the final stop; the maximum is on each diagram. The calculator shows how much of it is left for the introduction and ending. (p. 8)",
               "For the Dutch, Willow, Starlight and Viennese Waltz the time windows correspond to ±2 BPM although the diagrams say ±3 — the calculator checks both and shows which one fails. (pp. 48, 59, 72, 75)",
               "All dances in one table: the [link:/usfs-solo-dance/pattern-dances#pd-timing|Skater’s Choice timing chart] (v2.0, October 30, 2026). (pp. 98–99)"], 86),
      note("A planning aid by Krigor Studio, not an official USFS tool. The Referee’s stopwatch timing at the event decides.", None)),
  ]})
ALL_PAGES = GUIDE_PAGES + LEVEL_PAGES + REF_PAGES

# ================================================================== VARIATION DANCES (23 Dec 2026)
from variations import PAGES as VARIATION_PAGES
_i = [pg["slug"] for pg in REF_PAGES].index("pattern-dances") + 1
REF_PAGES[_i:_i] = VARIATION_PAGES
# ================================================================== FIRST (SET) PATTERN DANCES OF APPENDIX B (23 Dec 2026)
from first_dances import PAGES as FIRST_PAGES
REF_PAGES[_i:_i] = FIRST_PAGES
# ================================================================== COMBINED (APPENDIX C) AND SHADOW (APPENDIX D) DANCES (23 Dec 2026)
from more_dances import PAGES as MORE_PAGES
REF_PAGES[_i + len(FIRST_PAGES):_i + len(FIRST_PAGES)] = MORE_PAGES
ALL_PAGES = GUIDE_PAGES + LEVEL_PAGES + REF_PAGES

# level pages → dance pages (23 Dec 2026)
LEVEL_DANCE = {"juv-pd": ("tango-fiesta", "Tango Fiesta"), "int-pd": ("foxtrot", "Foxtrot"), "nov-pd": ("paso-doble-novice", "Paso Doble (Novice)"),
               "jr-pde": ("westminster-waltz", "Westminster Waltz"), "sr-pde": ("golden-waltz", "Golden Waltz")}
for _pg in ALL_PAGES:
    for _s in _pg["sections"]:
        if _s["id"] in LEVEL_DANCE:
            _s["blocks"].append(note("Diagram, Key Points, level thresholds and timing on one page: [link:/usfs-solo-dance/%s|%s]." % LEVEL_DANCE[_s["id"]], None))
