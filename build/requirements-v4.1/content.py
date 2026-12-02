# -*- coding: utf-8 -*-
"""Requirements v4.1 — transcribed from the official ISU PDF.
Markup: {+...+} = text printed in red (v4.1 update), **...** = bold,
cell/body strings: '\n' separates lines, '• ' starts a bullet, blank line = paragraph."""

DOC = {
    "title": "International Solo Ice Dance Competition Guidelines — General Rules and Requirements",
    "season": "2026/27", "version": "4.1", "asof": "August 5, 2026", "pages": 33,
    "url": "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Fansite/Figure-Skating/2026-2027/Events/Solo-Ice-Dance/Documents/Final-PDF-of-Requirements-for-2026-27-International-Solo-Ice-Dance-V4-1-1787309712-9296.pdf",
    "changes": [
        ("pg. 10, Clarification to Junior PDE", "junior-requirements", "req-jr-rd"),
        ("pg. 13, Clarifications to Senior CDE", "senior-requirements", "req-sr-rd"),
        ("pg. 14, Clarification to Senior PDE", "senior-requirements", "req-sr-rd"),
        ("pg. 17 & 18, Updates to GOE Charts", "goe-program-components", "req-goe"),
        ("pg. 22, Clarification to Illegal Element", "deductions-symbols", "req-ded"),
        ("pg. 23, Update to Symbol Chart", "deductions-symbols", "req-sym"),
        ("Appendix A, pg. 32 & 33, Clarification to PDEs", "pattern-dance-diagrams", "req-pd-jr"),
    ],
}

def sec(id, title, level, page, *blocks, cats=""):
    return {"k": "sec", "id": id, "title": title, "level": level, "page": page, "blocks": list(blocks), "cats": cats}
def p(text, page): return {"k": "p", "text": text, "page": page}
def items(rows, page): return {"k": "items", "rows": rows, "page": page}
def bullets(rows, page): return {"k": "bullets", "rows": rows, "page": page}
def kv(rows, page, caption=None): return {"k": "kv", "rows": rows, "page": page, "caption": caption}
def table(head, rows, page, caption=None, cards=True, labels=None):
    return {"k": "table", "head": head, "rows": rows, "page": page, "caption": caption, "cards": cards, "labels": labels}
def c(t, colspan=1, rowspan=1, th=False): return {"t": t, "colspan": colspan, "rowspan": rowspan, "th": th}
def fig(img, alt, page, caption): return {"k": "fig", "img": img, "alt": alt, "page": page, "caption": caption}

CHOREO_NOTE = "*See page 22 for list of Choreographic Restrictions. Touching the ice with hand(s) on purpose when not permitted will be considered an illegal element."
TWZ_STEP = "(When the skating foot leaves the ice, a step is complete. Each push, including a scooter push, and/or transfer of weight while on two feet between twizzles is considered as a step)"
FD_MUSIC_NOVICE = "The music must have a rhythmic beat. The music may be without a rhythmic beat for up to 10 seconds at the beginning or end of the program and another 10 seconds during the program. May be vocal and must be suitable for ice dance as a sport discipline."
SHORT_EDGE = "**One (1) Short Edge Element**, but no more. The edge element must be held in position for a minimum of three (3) seconds but cannot exceed eight (8) seconds."
NOVICE_SPIN = "**One (1) Dance Spin**, but no more. {spec}\n**Dance Spin** - A spin to be performed on the spot on one foot with or without change(s) of foot by the skater.\n*Flying Spins or Flying Entries are illegal elements."

PAGES = []

# ---------------------------------------------------------------- 1
PAGES.append({
 "slug": "competition-requirements", "num": "1", "short": "General Competition Requirements",
 "title": "General Competition Requirements",
 "lead": "Ages and categories, competition segments, draws, officials, deductions, costumes, result calculation and component factors.",
 "pages": (3, 5), "sections": [
  sec("req-1", "1 General Competition Requirements", 2, 3,
    p("The requirements handbook for International Solo Ice Dance Competitions will follow the requirements announced annually in ISU Communications for International Competitions for ISU disciplines, as per Rule 711. These shall be valid for one season only:", 3),
    bullets(["Pattern Dances for International Competitions (including Key Points and Key Point Features)",
             "Music requirements for Pattern Dances for International Competitions",
             "Required Elements for Rhythm Dance", "Required Elements for Free Dance",
             "Technical requirements for Solo Ice Dance"], 3)),
  sec("req-1-1", "1.1 Category and Age Requirements for Solo Ice Dance", 2, 3),
  sec("req-1-1-1", "1.1.1 Category Requirements", 3, 3,
    p("In International Solo Ice Dance Competitions male and female skaters compete together in the same category.", 3)),
  sec("req-1-1-2", "1.1.2 Age Requirements", 3, 3,
    p("**Novice**", 3),
    p("In International Solo Ice Dance Competitions, a Novice is a Skater who has met the following requirements before July 1 preceding the competition:", 3),
    items([("a)", "Basic Novice - has not reached the age of fourteen (14)"),
           ("b)", "Intermediate Novice - has not reached the age of sixteen (16)"),
           ("c)", "Advanced Novice - has reached the age of ten (10) and has not reached the age eighteen (18)")], 3),
    p("**Junior**", 3),
    p("In International Solo Ice Dance Competitions, a Junior is a Skater who has met the following requirements before July 1 preceding the competition:", 3),
    items([("a)", "has reached at least the age of thirteen (13);"), ("b)", "has not reached the age of twenty-one (21).")], 3),
    p("**Senior**", 3),
    p("In International Solo Ice Dance Competitions Senior only Skaters may compete who have reached at least the age of seventeen before July 1 preceding the competition.", 3),
    p("**Note: ISU Member Representation**\nAll skaters must follow the same rules and procedures for citizenship and clearance as for other disciplines.", 3)),
  sec("req-1-2", "1.2 Segments of International Solo Ice Dance Competitions", 2, 3,
    p("International Solo Ice Dance Competitions shall consist of:", 3),
    table(None, [["Basic Novice", "2 Pattern Dances and 1 Free Dance"],
                 ["Intermediate Novice", "2 Pattern Dances and 1 Free Dance"],
                 ["Advanced Novice", "2 Pattern Dances and 1 Free Dance"],
                 ["Junior", "1 Rhythm Dance and 1 Free Dance"],
                 ["Senior", "1 Rhythm Dance and 1 Free Dance"]], 3, cards=False, labels="rowhead"),
    p("The Rhythm Dance or Pattern Dances must be skated before the Free Dance", 3)),
  sec("req-1-3", "1.3 Draws", 2, 3,
    items([("a)", "A random, manual or electronic, draw will be held by the OC or Referee prior to the start of the event for all Pattern Dance and Rhythm Dance segments."),
           ("b)", "The Free Dance will be skated in reverse order of the Rhythm Dance or Pattern Dance Results for all categories.")], 3)),
  sec("req-1-4", "1.4 Officials", 2, 4,
    items([("a)", "In each event there must be at least one (1) Judge and one (1) member of the Technical with an international qualification in Ice Dance. National officials may be aged from 21 years to 75 years. For a National Referee or National Technical Panel official, participation at an online/in-person pre-event mini seminar is required each season."),
           ("b)", "For Solo Ice Dance International Competitions, the same ISU Rules regarding judging, refereeing and the work of the Technical Panel apply as in Ice Dance Junior and Senior International Competitions."),
           ("c)", "Invited officials from other countries may be responsible for their transportation/flights only."),
           ("d)", "Judging panels must have a minimum of 5 judges.")], 4)),
  sec("req-1-5", "1.5 Deductions", 2, 4,
    p("For International Solo Ice Dance Competitions Senior and Junior, the same deductions apply as for International Ice Dance Competitions. For all Novice categories in International Solo Ice Dance Competitions all deductions are half the normal deductions for Junior and Senior. The Referee must give specific instructions to the calculation system operator and must check the correct input of deduction values in each instance.", 4)),
  sec("req-1-6", "1.6 Costume Requirements", 2, 4,
    bullets(["Must be modest, dignified, not give the effect of excessive nudity and appropriate for athletic competition – not garish or theatrical in design. Clothing, however, may reflect the character of the chosen music.",
             "Skaters may wear trousers of any length.", "Accessories and props are not permitted."], 4)),
  sec("req-1-7", "1.7 Result Calculation", 2, 4,
    p("The official ISU Calculation Software FSM and ISU Scoring Software FSScore is supporting the result calculation for International Solo Ice Dance Competitions and shall be used for the result calculation. The organizing ISU Member of International Solo Ice Dance Competitions however, is responsible for the correct competition relevant settings of the software and competition calculation database to ensure accuracy of the results and shall provide experienced, competent operators who shall be responsible for the entry of data into the computer and the generating of official results. Input errors may be changed prior to the medals ceremony and mathematical errors may be corrected within 24 hours after the awards ceremony.", 4)),
  sec("req-1-8", "1.8 Meetings", 2, 4,
    p("Prior to an International Solo Ice Dance competition, the following meetings for acting officials must be conducted:", 4),
    bullets(["Initial Judges Meeting conducted by the Referee and/or a member of the International Solo Ice Dance Working Group.",
             "Initial Technical Panel Meeting conducted by the Technical Controller and/or a member of the International Solo Ice Dance Working Group."], 4)),
  sec("req-1-9", "1.9 Scale of Values and Components Factors", 2, 4,
    p("A specific Scale of Values (SOV) for Solo Ice Dance will be published for each season.", 4),
    table(["Level", "Segment", "Components", "Factor"], [
        [c("Solo Ice Dance Basic Novice", rowspan=2), "Pattern Dances", "Timing\nPresentation\nSkating Skills", "0.70"],
        ["Free Dance", "Composition\nPresentation\nSkating Skills", "1.00"],
        [c("Solo Ice Dance Intermediate Novice", rowspan=2), "Pattern Dances", "Timing\nPresentation\nSkating Skills", "0.70"],
        ["Free Dance", "Composition\nPresentation\nSkating Skills", "1.00"],
        [c("Solo Ice Dance Advanced Novice", rowspan=2), "Pattern Dances", "Timing\nPresentation\nSkating Skills", "0.93"],
        ["Free Dance", "Composition\nPresentation\nSkating Skills", "1.33"],
        [c("Solo Ice Dance Junior", rowspan=2), "Rhythm Dance", "Composition\nPresentation\nSkating Skills", "1.33"],
        ["Free Dance", "Composition\nPresentation\nSkating Skills", "2.00"],
        [c("Solo Ice Dance Senior", rowspan=2), "Rhythm Dance", "Composition\nPresentation\nSkating Skills", "1.33"],
        ["Free Dance", "Composition\nPresentation\nSkating Skills", "2.00"]], 4, cards=False),
    p("Note: For Events with two Pattern Dances the total score for each PD will be multiplied by a factor of 0.5 in Basic Novice, 0.75 in Intermediate Novice and 1.0 in Advanced Novice.", 5)),
]})

# ---------------------------------------------------------------- 2
LV_BN = table(["Basic Level", "Level 1", "Level 2"],
              [["50% of Pattern Dance is completed.", "75% of Pattern Dance is completed.", "90% of Pattern Dance is completed."]], 7)
LV_IN = table(["Basic Level", "Level 1", "Level 2", "Level 3"],
              [["50% of Pattern Dance is completed.", "75% of Pattern Dance is completed AND\n1 Key Point is correctly executed.",
                "75% of Pattern Dance is completed AND\n2 Key Point are correctly executed.", "90% of Pattern Dance is completed AND\n2 Key Points are correctly executed."]], 8)
LV_AN = table(["Basic Level", "Level 1", "Level 2", "Level 3", "Level 4"],
              [["50% of the Pattern Dance Element is completed",
                "75% of the Pattern Dance Element is completed\nAND\n1 Key Point is correctly executed",
                "75% of the Pattern Dance Element is completed\nAND\n2 Key Points are correctly executed",
                "90% of the Pattern Dance Element is completed\nAND\n3 Key Points are correctly executed",
                "100% of the Pattern Dance Element is completed without interruption\nAND\n3 Key Points are correctly executed"]], 9)
TWZ_NOVICE = "**One (1) Set of Sequential Twizzles.** Two twizzles skated one {x} the other with up to two (2) steps in between twizzles. " + TWZ_STEP

PAGES.append({
 "slug": "novice-requirements", "num": "2", "short": "Solo Ice Dance Novice",
 "title": "Solo Ice Dance Novice — Basic, Intermediate, Advanced",
 "lead": "Pattern Dances for 2026/27, music and warm-up rules, level characteristics and Free Dance requirements for all three Novice categories.",
 "pages": (5, 9), "sections": [
  sec("req-2", "2 Solo Ice Dance Novice", 2, 5),
  sec("req-2-1", "2.1 Pattern Dances", 2, 5,
    p("Pattern Dances will be announced annually by the Ice Dance Technical Committee.", 5)),
  sec("req-2-1-1", "2.1.1 Basic Novice", 3, 5,
    p("Two (2) Pattern Dances are to be skated from the following:\nSeason 2026/27", 5),
    items([("1.", "Willow Waltz – 2 Sequences (Tune #6 of the European Waltz ISU Music will be used for warm up)"),
           ("2.", "Tango Fiesta – 2 Sequences (Tune #6 of the Tango ISU Music will be used for warm up)")], 5), cats="bn"),
  sec("req-2-1-2", "2.1.2 Intermediate Novice", 3, 5,
    p("Two (2) Pattern Dances are to be skated from the following:\nSeason 2026/27", 5),
    items([("1.", "Foxtrot – 2 Sequences (Tune #6 of the Foxtrot ISU Music will be used for warm up)"),
           ("2.", "American Waltz – 2 Sequences (Tune #6 of the American Waltz ISU Music will be used for warm up)")], 5), cats="in"),
  sec("req-2-1-3", "2.1.3 Advanced Novice", 3, 5,
    p("The following Two (2) Pattern Dances are to be skated:\nSeason 2026/27", 5),
    items([("1.", "Paso Doble – 2 Sequences and one Choreographic Exit Element from the following:\n• Choreographic Sliding Movement\n• Choreographic Twizzling Movement\n• Choreographic Spinning Movement\nNote: The chosen Choreographic Exit Element is to be performed after the last step of the Paso Doble and may not be repeated in the Free Dance.\n(Tune #6 of the Paso Doble ISU Music will be used for warm up)"),
           ("2.", "Blues – 2 Sequences (Tune #6 of the Blues ISU Music will be used for warm up)")], 5),
    p("*All Pattern Dances must be performed with the first sequence executed in front of the judges’ stand. If not, the Referee will stop the skater and instruct the skater to restart on the correct side without deduction. The first step of the dance must be on beat 1 of a measure.", 5), cats="an"),
  sec("req-2-1-4", "2.1.4 Music Requirements for Pattern Dances", 3, 6,
    p("For season 2026/27, skaters shall provide their own music for all Pattern Dances. The music may be ISU Ice Dance music (tunes 1-5). After the completion of the last step of the Pattern Dance, the skater must reach the final pose within 20 seconds. If this time limit is exceeded, a “Pattern Dances Program time” deduction of 0.5 up to every 5 seconds in excess of permitted time after the last prescribed step in the Pattern Dance to the ending movement/pose shall apply. The music must be chosen in accordance with the Rhythm of the Pattern Dance and may be vocal. The Tempo throughout the required Sequences must be constant and in accordance with the required Tempo of the Pattern Dance plus or minus 2 beats per minute (for dances with 4/4 timing) and plus or minus 3 beats per minute for waltz rhythms.", 6)),
  sec("req-2-1-5", "2.1.5 Pattern Dances Diagrams", 3, 6,
    p("For Solo Ice Dance Pattern Dance Diagrams, Steps, Key Points and other Pattern Dance requirements, please refer to Appendix A.", 6)),
  sec("req-2-1-6", "2.1.6 Pattern Dance Warm-Up Time", 3, 6,
    p("Solo Ice Dance warm-up time for Pattern Dances will be 30 seconds without music and 2 minutes 30 seconds using ISU tune #6 (using Tango for Tango Fiesta).", 6)),
  sec("req-2-1-7", "2.1.7 Rhythm Dance and Free Dance Warm-Up Time", 3, 6,
    p("Solo Ice Dance warm up time for Junior and Senior Rhythm Dance will be 4 minutes. Solo Ice Dance warm up times for Basic Novice and Intermediate Novice will be 3 minutes. Advance Novice Free Dance will all be 4 minutes. Junior and Senior Free Dance will be 5 minutes.", 6)),
  sec("req-2-1-8", "2.1.8 Warm-Up Group Sizes", 3, 6,
    p("Solo Ice Dance will have a limit of:", 6),
    p("Basic Novice Pattern Dance; 8 skaters per warm up - Free Dance; 8 Skaters per warm up.\nIntermediate Novice Pattern Dance; 8 skaters per warm up - Free Dance; 6 Skaters per warm up.\nAdvance Novice Pattern Dance; 6 skaters per warm up - Free Dance; 6 Skaters per warm up.\nJunior and Senior Rhythm and Free Dance – 6 skaters per warm up.", 6),
    p("*Note: 1 skater may be added to one group only when there are time constraints with the schedule only at the referee’s discretion.", 6),
    table(["", "Pattern Dance: # skaters per warm-up", "Pattern Dance: Warm-up Time*", "Rhythm Dance: # skaters per warm-up", "Rhythm Dance: Warm-up Time", "Free Dance: # skaters per warm-up", "Free Dance: Warm-up Time"],
          [["Basic Novice", "8", "3:00", "", "", "8", "3:00"],
           ["Intermediate Novice", "8", "3:00", "", "", "6", "3:00"],
           ["Advanced Novice", "6", "3:00", "", "", "6", "4:00"],
           ["Junior", "", "", "6", "4:00", "6", "5:00"],
           ["Senior", "", "", "6", "4:00", "6", "5:00"]], 6, labels="rowhead"),
    p("* Solo Ice Dance warm-up time for Pattern Dances will be 30 seconds without music and 2 minutes 30 seconds using ISU tune #6.", 6)),
  sec("req-2-1-9", "2.1.9 Practice Ice", 3, 6,
    p("If official practice is not offered, skaters may practice at any time, except once a segment has started.", 6)),
  # ---- Basic Novice
  sec("req-bn", "2.2 Solo Ice Dance Basic Novice Requirements", 2, 7, cats="bn"),
  sec("req-bn-pd", "2.2.1 Characteristics of Levels for Basic Novice Pattern Dances", 3, 7,
    p("2026/27 Season: Willow Waltz and Tango Fiesta\nAll dances are without Key Points and evaluated up to level 2\nThe Judges evaluate the Pattern Dance with GOE", 7), LV_BN, cats="bn"),
  sec("req-bn-fd", "2.2.2 Free Dance Requirements for Solo Ice Dance Basic Novice", 3, 7,
    kv([("Duration", "1:30 +/- 10 seconds"), ("Music", FD_MUSIC_NOVICE), ("Edge Element", SHORT_EDGE),
        ("Spin", NOVICE_SPIN.replace("{spec}", "– Specifications for Season 2026/27")),
        ("Choreographic Character Step Sequence", "**One (1) Choreographic Character Step Sequence** performed on the short axis and started with a stop or skidding movement.\nNot permitted: Touching the ice with any other part of the body than the blades (or one (1) knee). Dance spins and Edge Elements will be considered an extra element if the requirements for Basic Level are met.\n*For season 2026/27, one (1) retrogressions or loop is permitted."),
        ("Sequential Twizzle Series", TWZ_NOVICE.replace("{x}", "right after")),
        ("Maximum Level", "Up to Level 1 will be considered for Level.")], 7),
    p(CHOREO_NOTE, 7), cats="bn"),
  # ---- Intermediate Novice
  sec("req-in", "2.3 Solo Ice Dance Intermediate Novice Requirements", 2, 8, cats="in"),
  sec("req-in-pd", "2.3.1 Characteristics of Levels for Intermediate Novice Pattern Dances", 3, 8,
    p("2026/27 Season: Foxtrot and American Waltz\nThere will be 2 Key Points described and up to Level 3 will be evaluated", 8), LV_IN, cats="in"),
  sec("req-in-fd", "2.3.2 Free Dance Requirements for Solo Ice Dance Intermediate Novice", 3, 8,
    kv([("Duration", "1:50 +/- 10 seconds"), ("Music", FD_MUSIC_NOVICE), ("Edge Element", SHORT_EDGE),
        ("Spin", NOVICE_SPIN.replace("{spec}", "Specifications for Season 2026/27")),
        ("Choreographic Character Step Sequence", "**One (1) Choreographic Character Step Sequence** performed on the long axis and started with a stop or skidding movement.\nNot permitted: Touching the ice with any other part of the body than the blades (or one (1) knee). Dance spins and Edge Elements will be considered an extra element if the requirements for Basic Level are met.\n*For season 2026/27, one (1) retrogression or loop is permitted."),
        ("Sequential Twizzle Series", TWZ_NOVICE.replace("{x}", "after")),
        ("Choreographic Element", "**One (1) additional chosen from the following**\n• Choreographic Sliding Movement\n• Choreographic Spinning Movement\n• Choreographic Twizzling Movement"),
        ("Maximum Level", "Up to Level 2 will be considered for Level."),
        ("Additional Information", "For Intermediate Novice (FD) if a Choreographic Character Step Sequence is not performed within the first two Choreographic Elements, the second performed Choreographic Element is identified as not according to the well-balanced program requirements receives (*) symbol. The Choreographic Character Step Sequence performed as a subsequent Choreographic Element shall not be identified.")], 8),
    p(CHOREO_NOTE, 8), cats="in"),
  # ---- Advanced Novice
  sec("req-an", "2.4 Solo Ice Dance Advanced Novice Requirements", 2, 9, cats="an"),
  sec("req-an-pd", "2.4.1 Characteristics of Levels for Advanced Novice Pattern Dances", 3, 9,
    p("2026/27 Season: Blues and Paso Doble + Choreographic Exit Element of choice (must be performed after the last step of the Paso Doble and not to be repeated in Free Dance)\nThere will be 3 Key Points described and up to Level 4 will be evaluated", 9), LV_AN,
    p("*See Appendix A, page 30", 9), cats="an"),
  sec("req-an-fd", "2.4.2 Free Dance Requirements for Solo Ice Dance Advanced Novice", 3, 9,
    kv([("Duration", "2:20 +/- 10 seconds"),
        ("Music", FD_MUSIC_NOVICE + " Must have at least one obvious change of tempo/rhythm and expression; this change may be gradual or immediate."),
        ("Edge Element", SHORT_EDGE),
        ("Spin", NOVICE_SPIN.replace("{spec}", "- Specifications for Season 2026/27")),
        ("Step Sequence", "**One (1) Style B**\nMidline, Diagonal, Circular\nNote: The pattern of the Step Sequence (Style B) must maintain the integrity or basic shape of the chosen pattern and must be a different pattern type than the Choreographic Character Step Sequence if chosen.\nNot permitted: stops, loops, and retrogressions."),
        ("Sequential Twizzle Series", TWZ_NOVICE.replace("{x}", "after")),
        ("Choreographic Elements", "**Two (2) chosen from the following:**\n• Choreographic Character Step Sequence (started with a stop or skidding movement) *For season 2026/27, one (1) retrogressions or loop is permitted.\n• Choreographic Sliding Movement\n• Choreographic Spinning Movement\n• Choreographic Twizzling Movement\nNote: May not repeat Choreographic Element Chosen as exit to Paso Doble. (A repeated Choreographic Element will receive the * symbol and receive no value but no additional deduction will be given.)"),
        ("Maximum Level", "Up to Level 3 will be considered for Level.")], 9),
    p(CHOREO_NOTE, 9), cats="an"),
]})

# ---------------------------------------------------------------- 3
RD_MUSIC = ("The theme and music selected for the Rhythm Dances for the season 2026/27 is “Rhythm and Waltz”.\n\n"
  "Any style of waltz is permitted, from traditional forms to modern interpretations. At least one (1) additional rhythm and dance style must be included to support the chosen concept or theme.\n\n"
  "Waltz section must be in 3/4 or 6/8 time. Additional rhythm(s) may be of any other rhythm, {tempo} and dance style.\n\nNotes:\n"
  "• **The Rhythm Dance should NOT be skated in the style of a Free Dance.**\n"
  "• {remix} music, including cover versions, is permitted. Music created by AI is also permitted.\n"
  "• The skater should express the feeling, essence, and style of the selected rhythms through their movements.\n"
  "• Vocal music is permitted, and the music may be without a rhythmic beat for up to 5 seconds at the beginning of the program.\n"
  "• To comply with the ethical values of sports, any music chosen for Ice Dance competitions must not include aggressive and/or offending lyrics.")
FD_MUSIC_JS = ("Vocal music is permitted and must have a rhythmic beat. The music may be without a rhythmic beat for up to 10 seconds at the beginning {x} end of the program and {y} 10 seconds during the program.\n\n"
  "Music must have at least one change of tempo/rhythm and expression. These may be gradual or immediate. All music must create an interesting, colorful, entertaining dance program with different dance moods or a building effect.")
C_FEATURE = "The “C” feature(s) attempted in the RD cannot be repeated in the FD for Level and will be ignored by the Technical Panel. This applies even if the features were not given credit for level in the RD."

PAGES.append({
 "slug": "junior-requirements", "num": "3", "short": "Solo Ice Dance Junior",
 "title": "Solo Ice Dance Junior — Rhythm Dance & Free Dance",
 "lead": "Junior Rhythm Dance (“Rhythm and Waltz”, Westminster Waltz PDE) and Free Dance requirements for 2026/27.",
 "pages": (10, 12), "sections": [
  sec("req-3", "3 Solo Ice Dance Junior", 2, 10),
  sec("req-jr-rd", "3.1 Rhythm Dance Requirements", 2, 10,
    kv([("Duration", "2:50 +/- 10 seconds"),
        ("Music Requirements", RD_MUSIC.replace("{tempo}", "tempo").replace("{remix}", "Remixed and / or remastered")),
        ("Edge Element", SHORT_EDGE),
        ("Step Sequence", "**One (1) Step Sequence, (Style B)**\n• Skated to any dance rhythm/style.\n• Chosen pattern may ONLY be Midline or Diagonal.\nNot permitted:\n• Loop(s)\n• Retrogression(s)\nNote: The one (1) permitted stop of up to 5 seconds is permitted during the Step Sequence."),
        ("Sequential Twizzle Series", "**One (1) Set of Sequential Twizzles.** Two twizzles skated one after the other with up to one (1) step between twizzles. " + TWZ_STEP + "\n• May be skated anywhere in the program except in the required step sequence.\n• Same requirements for level as season 2025/26.\n" + C_FEATURE),
        ("Pattern Dance Element", "**One (1) Sequence of the Westminster Waltz evaluated as two (2) sections:**\n• 1WW (Section 1) steps #1-12 immediately followed by 2WW (Section 2) steps 13-22.\n• Starting with Step #1 of 1WW, the dance must be skated at the Judges left side.\nSkated/performed to any Waltz dance music/dance style(s) with a constant tempo; minimum of 54 three-beast measures per minute; 162 beats per minutes skated in ¾ or 6/8 time.\nDuration: Any exact number of musical phrases. The first step of the dance must be skated on beat one of a musical phrase.\n*See Pattern Dance Appendix A for Key Points and diagrams. {+The pattern is optional.+}"),
        ("Additional Information", "**Pattern:** For this season, there is no pattern restriction.\n**Stops:**\n• After the clock starts, the skater must not remain in one place for more than 5 seconds at the beginning and/or end of the program.\n• During the program (excluding the beginning and /or end of the program); 1 full stop of no more than 5 seconds is permitted. The one (1) allowed stop may be performed during the Step Sequence.\n**Touching the ice with hands:**\n• Touching the ice with the hands is not permitted and considered an illegal element and the appropriate deduction will be taken by the technical panel.\n**Notes:**\n• Any stationary spinning movement is not considered as a stop.\n• Kneeling or sliding on two knees is not allowed and will be considered a fall by the judging panel and technical panel.")], 10)),
  sec("req-jr-fd", "3.2 Free Dance Requirements", 2, 12,
    kv([("Duration", "3:00 +/- 10 seconds"),
        ("Music", FD_MUSIC_JS.replace("{x}", "or at the").replace("{y}", "up to")),
        ("Edge Elements", "**Two options:**\n1) One (1) Combination Edge Element\nOR\n2) Two (2) different Types of Short Edge Elements. (Spiral Type may be repeated once with different positions in each)\nCombination Edge Elements may not exceed 13 seconds in total.\nShort Edge Elements may not exceed 8 seconds."),
        ("Spin", "**One (1) Dance Spin but no more.**\nMinimum of three revolutions on one foot, with or without change(s) of foot by the skater.\n*Flying Spins or Flying Entries are illegal elements."),
        ("Step Sequence", "**One (1) Step Sequence, Style B, from the following list:** serpentine, circular, midline or diagonal.\nThe pattern of the Step Sequence (Style B) must maintain the integrity or basic shape of the chosen pattern and must be a different pattern type than the Choreographic Character Step Sequence if chosen as a Choreographic Element.\nNot permitted: Stop(s), Loop(s) and Retrogression(s)."),
        ("One Foot Turn Sequence", "**One (1), One Foot Turn Sequence to be skated anywhere in the program.** It must include the following difficult turns: Rocker, Bracket, Counter, Twizzle (Single Twizzle counts for Levels 1 and 2 and Double Twizzle counts for Levels 1 - 4) *Not performing the Twizzle as the last turn will be considered a positive feature for the GOE."),
        ("Solo Twizzle Series", "**One (1) Solo Twizzle Series.** At least two steps between 1st and 2nd twizzle are required but no more than four steps are permitted. " + TWZ_STEP + "\n" + C_FEATURE),
        ("Choreographic Elements", "**Two (2) Different Choreographic Elements to be selected from the following:**\n• Choreographic Character Step Sequence (started with a stop or skidding movement) *For season 2026/27, one (1) retrogression or loop is permitted.\n• Choreographic Sliding Movement\n• Choreographic Spinning Movement\n• Choreographic Twizzling Movement (can only be performed after required Twizzles)")], 12),
    p(CHOREO_NOTE, 12)),
]})

# ---------------------------------------------------------------- 4
PAGES.append({
 "slug": "senior-requirements", "num": "4", "short": "Solo Ice Dance Senior",
 "title": "Solo Ice Dance Senior — Rhythm Dance & Free Dance",
 "lead": "Senior Rhythm Dance (“Rhythm and Waltz”, Creative Dance Element, Golden Waltz PDE) and Free Dance requirements for 2026/27.",
 "pages": (13, 16), "sections": [
  sec("req-4", "4 Solo Ice Dance Senior Requirements", 2, 13),
  sec("req-sr-rd", "4.1 Rhythm Dance Requirements", 2, 13,
    kv([("Duration", "2:50 +/- 10 seconds"),
        ("Music Requirements", RD_MUSIC.replace("{tempo}", "temp").replace("{remix}", "Remixed/ and or remastered")),
        ("Edge Element (CrEe, SpEe, SeEe, InEe)", SHORT_EDGE),
        ("Step Sequence (CiSt)", "**One (1) Step Sequence, Style B.**\n• Skated to any dance rhythm/style.\n• Chosen pattern may ONLY be Circular (clockwise direction).\nNot permitted:\n• Loop(s)\n• Retrogression(s)\n• Stop(s)"),
        ("Sequential Twizzle Series (SqTw)", "**One (1) Set of Sequential Twizzles.** Two twizzles skated one after the other with up to one (1) step in between twizzles. " + TWZ_STEP + "\n" + C_FEATURE),
        ("Creative Dance Element (CDE)", "**One (1) Choreographic Dance Element** – Skated to any dance rhythm/dance style.\n**{+Required Features+}**\n\n**Required Pattern:** {+The element must begin with a brief stop or skidding movement in order for the element to be identified by the Technical Panel.+} Skater performs steps/movements from the first barrier to the opposite barrier. The requirement for barrier to barrier is fulfilled when the skater is not more than 2 meters from each barrier. {+A brief stop to signify the start of the element will not be considered as the required stop for the CDE. Either short or long axis is permitted.+}\n\n"
         "**Required Stop** – Only one (1) Dance Stop for no more than 5 seconds performed anywhere within the CDE {+however it must be after the required brief stop or skidding movement at the start of the element.+} Any stop performed during ({+after a brief stop or skidding movement)+} or at the end of the CDE, will be considered as the dance stop. Any stationary spinning movement will not be considered as a stop. {+If the stop is longer than 5 seconds the Technical Panel will not consider as a feature for the level and the judges will consider this in their GOE mark.+}\n\n"
         "**Required Movement:** One (1) Choreographic Sliding Movement of at least two seconds. This movement {+must be moving+}.\n\n"
         "**Required Presentation:**\nIt is required that the element must demonstrate presentation to all four sides of the rink. Execution directed exclusively toward the judges does not fulfill this requirement.\n\n"
         "**Permitted:** Loops and Retrogressions are permitted.\n\n**Notes:**\nTouching the ice: Touching the ice with any part of the body is permitted only during the required Choreographic Sliding Movement. Any additional touching of the ice is subject to the appropriate fall or illegal element deduction taken by the technical panel."),
        ("Pattern Dance Element", "**A section of the Golden Waltz Pattern Dance. Starting with Step 33, including the restart, and concluding with step 20.**\nRhythm: skated/performed to any Waltz dance music/dance style(s) with constant tempo: minimum 62 three-beat measures per minute; 186 beats per minute, skated in ¾ time or 6/8 time.\nDuration: The first step of the dance must be skated on beat one.\nPattern: Started from A-Step 33 (LFO) on the Judge’s side right side, past the short axis.\nNote: See Appendix A for diagram and key points. {+The pattern is optional.+}"),
        ("Additional Information", "**Pattern:** For this season, there is no pattern restriction.\n**Stops:**\n• After the clock starts, the skater must not remain in one place for more than 5 seconds at the beginning and/or end of the program.\n• During the program (excluding the one (1) 5 seconds stop at the beginning and /or end of the program); {+1 brief stop+} and 1 full stop of up to 5 seconds {+are+} permitted only during the CDE.\n**Touching the ice with hands:**\n• Touching the ice with hand(s) on purpose when not permitted will be considered an illegal element. The exception this season is in the Rhythm Dance CDE element.\n• Note: Kneeling or sliding on two knees is not allowed and will be considered a fall by the judging panel and technical panel except where permitted in the CDE.")], 13)),
  sec("req-sr-fd", "4.2 Free Dance Requirements", 2, 15,
    kv([("Duration", "3:30 +/- 10 seconds"),
        ("Music", FD_MUSIC_JS.replace("{x}", "or").replace("{y}", "another")),
        ("Edge Elements (CrEe, SpEe, SeEe, InEe)", "**Two options:**\n1) One (1) Combination Edge Element plus one (1) Short Edge Element of a different Type than performed in the combination.\nOr\n2) Three (3) different Types of Short Edge Elements. (Spiral Type maybe be repeated once with different positions in each, unless otherwise permitted.)\nCombination Edge Element may not exceed 13 seconds in total.\nShort Edge Elements may not exceed 8 seconds."),
        ("Dance Spin (DSp)", "**One (1) Dance Spin but no more.**\nMinimum of three revolutions on one foot with or without change(s) of foot by the skater.\n*Flying Spin or Flying Entries are illegal elements."),
        ("Step Sequence (MiSt, CiSt, DiSt, SeSt)", "**One (1) Step Sequence, Style B, from the following list:** serpentine, circular, midline or diagonal.\nThe pattern of the Step Sequence (Style B) must maintain the integrity or basic shape of the chosen pattern and must be a different pattern type than the Choreographic Character Step Sequence as a Choreographic Element.\nNot permitted: Stop(s), Loop(s) and Retrogression(s)."),
        ("One Foot Turn Sequence (OFT)", "**One (1), One Foot Turn Sequence to be skated anywhere in the program.** It must include the following difficult turns: Rocker, Bracket, Counter, Twizzle. Single Twizzle counts for levels 1 and 2 and Double Twizzle counts for levels 1 – 4. A Twizzle performed as the last turn will not be considered for level."),
        ("Solo Twizzle Series (SoTw)", "**One (1) Solo Twizzle Series.**\n• At least three (3) twizzles (minimum of four (4) rotations per each twizzle with a minimum of two (2) steps and up to four (4) steps between the 1st and 2nd twizzles. Up to 1 step between the second and third twizzles.\n• When the skating foot leaves the ice, a step is complete. Each push, including a scooter push, and/or transfer of weight while on two feet between twizzles is considered as a step.\n• " + C_FEATURE + " (The C feature “Additional Twizzle” option, performed after the required set of Twizzles, is unchanged at three (3) rotations)\nNotes: During the set of Solo Twizzle, which is comprised of three (3) twizzles, a different skating foot is required on any of the three twizzles to be considered for Levels 3 and 4. In addition, a different entry edge and different direction of rotation for two of the twizzles are required for Levels 2, 3 and 4."),
        ("Choreographic Elements (ChSt, ChSl, ChSp, ChTw)", "**Two (2) Different Choreographic Elements to be selected from the following:**\n• Choreographic Character Step Sequence (started with a stop or skidding movement)\n• Choreographic Sliding Movement\n• Choreographic Spinning Movement\n• Choreographic Twizzling Movement (can only be performed after required Twizzles)\nNote: For season 2026/27, one (1) retrogression or loop is permitted.")], 15),
    p(CHOREO_NOTE, 16)),
]})

def serious(page, crossovers=False):
    t = table(["Category", "Mark range", "Definition", "Errors"], [
      ["Platinum", "10", "Outstanding", "No errors"],
      [c("Diamond", rowspan=2), "9.75", c("Excellent", rowspan=2), "No serious errors"],
      ["9.00 – 9.50*", "Only 1 serious error"],
      [c("Gold", rowspan=2), "8.00 – 8.75{AST2}", "Very good", "2 or more serious errors"],
      ["7.00 – 7.75", "Good", c("**For all Components:**\n*When there is only one error and this error minimally impacts the program, the maximum score of 9.50 is possible as noted above.\nNote: For the above to apply, the program as a whole is still deemed to be “Excellent”.\n{AST2}When there are 2 or more errors and these errors only minimally impact the program, the maximum score of 8.75 is possible.", rowspan=8)],
      [c("Green", rowspan=2), "6.00 – 6.75", "Above average"],
      ["5.00 – 5.75", "Average"],
      [c("Orange", rowspan=2), "4.00 – 4.75", "Below Average"],
      ["3.00 – 3.75", "Weak"],
      [c("Red", rowspan=3), "2.00 – 2.75", "Poor"],
      ["1.00 – 1.75", "Very poor"],
      ["0.25 – 0.75", "Extremely poor"]], page, cards=False, caption='Serious Error(s)')
    out = [p("Serious errors are falls and/or mistakes which result in a break in the delivery of the program. This break can be minimal or more pronounced and noticeable. These errors must be reflected in the mark awarded for each program component. The consequence depends on the severity and impact they have on the fluidity and continuity of the program. The following guideline should be used.", page), t]
    if crossovers: out.append(p('Excessive Crossovers should be penalized in both Composition and Skating Skills.', page))
    return out

# ---------------------------------------------------------------- 5-6
GOE_HEAD = ["", "-5", "-4", "-3", "-2", "-1", "0", "+1", "+2", "+3", "+4", "+5"]
PAGES.append({
 "slug": "goe-program-components", "num": "5–6", "short": "GOE & Program Components",
 "title": "Grades of Execution & Program Components",
 "lead": "GOE marking guides for Pattern Dances and required elements, positive and negative features, and Program Components with the serious-error mark ranges.",
 "pages": (17, 20), "sections": [
  sec("req-goe", "5 Marking Guide for Grades of Execution of Required Elements Solo Ice Dance", 2, 17),
  sec("req-goe-pd", "5.1 Grades of Execution of Pattern Dance Elements & Pattern Dances 2026/27 – Solo Ice Dance", 3, 17,
    table(GOE_HEAD, [
      [c("Steps held for the required number or beats", th=True), c("Less than 75% of Steps held for required # of beats\nOut of Musical Structure", colspan=5), "75% or more Steps held for required # of beats", c("90% or more Steps held for required # of beats", colspan=2), c("100% of Steps/Edges held for required #of beats", colspan=3)],
      [c("Falls / Errors / Loss of Control", th=True), "Two (2) Falls AND/OR many Serious errors", c("One (1) Fall or Serious errors", colspan=2), "Two (2) Stumbles or Serious errors", "Stumble / touchdown or up to 25% element missed", "One (1) Touchdown / Loss of Control", c("Slight Loss of Control/ One (1) Touchdown (no break within the Element)", colspan=3), c("None", colspan=2)],
      [c("Features", th=True, rowspan=2), c("More negative features/errors than positive features", colspan=5), c("Basic execution\n-\nGenerally correct", rowspan=2), c("1 – 2 positive features", rowspan=2), c("3 – 4 positive features", rowspan=2), c("5 – 6 positive features", rowspan=2), c("7 – 8 positive features (no negative features/errors)", rowspan=2), c("More than 8 positive features (no negative features/errors)", rowspan=2)],
      ["More than 8 negative features", "7 – 8 negative features", "5 – 6 negative features", "3 – 4 negative features", "1 – 2 negative features"]], 17, cards=False, caption="Grade grid"),
    table(["Negative features (executed throughout element)", "", "Positive features (executed throughout element)", ""], [
      ["1- Poor execution and/or Element labored and/or Loss of Control with or without additional support", "1-4", "1- Good quality – correctness, cleanness, depth and sureness of Edges/Steps/Turns", "2-4"],
      ["2- Incorrect Steps/Turns (per each)", "1", "2- Smooth and Effortless", "2"],
      ["3- Poor body lines and carriage", "1", "3- Glide and flow maintained (movement across the ice)", "2"],
      ["4- Lack of glide and flow (movement across the ice)", "1-3", "4- Nuances/accents reflect character and style of the chosen rhythm", "1-2"],
      ["5- Does not reflect the character and style of the chosen", "1-2", "5- Body lines and carriage stylish according to the chosen Rhythm", "1"],
      ["6- Not started on the prescribed beat (for each Section / Sequence)", "2", "6- Timing accurate 100%", "2"],
      ["7- Pattern incorrect, including crossing the long axis when not permitted.\n{+(for season 26-27 for Novice levels only)+}", "1-2", "7- Maximum utilization of the ice surface with the correct Pattern", "2"]], 17, cards=False, caption="Negative and positive features")),
  sec("req-goe-el", "5.2 Grades of Execution Required Elements (incl. PDE and Choreographic Elements) 2026/27 – Solo Ice Dance", 3, 18,
    table(GOE_HEAD, [
      [c("Musicality", th=True), c("Out of musical structure/rhythm pattern and/or not reflecting character/style, nuances, theme (including PDE and Choreo Elements)", colspan=5), "Mostly with musical structure", c("In musical structure/rhythm pattern and reflecting character", colspan=5)],
      [c("Falls/ Errors/ Loss of Control", th=True), "{+Two+} or more Fall(s) AND many Serious errors", c("One (1) Fall or Serious errors", colspan=2), "Two (2) Stumbles or Serious errors", "One (1) Stumble/ Touch Downs", "One (1) Touch Down/ Loss of Control", c("Slight Loss of Control/ One (1) Touchdown (no break within the Element)", colspan=3), c("NONE", colspan=2)],
      [c("Choreo Elements", th=True), c("Choreo Element that receive the “e” symbol – Reduce the GOE by one (1) grade (no Higher than +4)", colspan=11)],
      [c("Features", th=True, rowspan=2), c("NEGATIVE – More negative features than positive features", colspan=5), c("Positives = Negatives", rowspan=2), c("POSITIVE – More positive features than negative features", colspan=3), c("7 – 8 (no negative features)", rowspan=2), c("More than 8 (All features attempted are positive)", rowspan=2)],
      ["More than 8", "7 - 8", "5 - 6", "3 - 4", "1 - 2", "1 - 2", "3 - 4", "5 - 6"]], 18, cards=False, caption="Grade grid"),
    table(["Negative features (executed throughout element)", "", "Positive features (executed throughout element)", ""], [
      ["1. Poor execution and/or Element labored and/or Loss of Control with or without additional support", "1 - 4", "1. Smooth and/or Effortless", "2"],
      ["2. Element does not reflect choreography of the chosen Music/Rhythm/Character/Theme\n{+(Including Choreographic Exit to Paso Doble in Advance Novice)+}", "1 - 3", "2. Element enhances the choreography and/or character of the chosen music/rhythm/character/theme. Element reflects the nuances in the music", "1 - 3"],
      ["3. Poor Entry / Poor Exit (per each)", "1", "3. Entry/Exit is seamless and/or unexpected and/or creative (per each)", "1"],
      ["4. Poses or moves awkward or not aesthetically pleasing", "1 - 2", "4. Body lines and poses/moves aesthetically pleasing", "1 - 2"],
      ["5. Lacking or reducing speed of rotation and/or speed across the ice", "1 - 2", "5. Element is innovative and / OR creative", "1 - 3"],
      ["6. Not on spot DSp (during revolutions or when changing feet*)", "1 - 2", "6. Speed of rotations maintained or accelerated\n(DSp, STw, Choreo Elements)", "1 - 2"],
      ["7. Pattern/Placement incorrect RD: All elements.\nFD: Step Seq, ChSt", "1", "7. Speed across the ice maintained or accelerated during the Element", "1 - 2"],
      ["8. Inclusion of Not Permitted item with element{AST2}\n(Step Seq, CDE, ChRS, ChSt DSp)", "2 per each", "8. Cleanness and sureness of steps and turns\n(STw, Step Seq, OFT)", "2"],
      ["9. Stop longer than permitted in Element\n(Step Seq, CDE, ChRS, ChSt)", "2", "9. Exit of Twizzles performed with smooth running edge.\nOne Twizzle: 1 Two Twizzles: 2", "1 or 2"],
      ["", "", "10. {+Twizzle performed well+} but not as the last turn of a One Foot Turn sequence in the Junior Free Dance.", "1"]], 18, cards=False, caption="Negative and positive features")),
  sec("req-pc", "6 Program Components", 2, 19),
  sec("req-pc-pd", "6.1 Program Components for Pattern Dances", 3, 19,
    table(["Timing", "Presentation", "Skating Skills"], [
      ["**The ability of the Skater to skate in time with the music.**", "**Though the involvement of the Skater, the demonstration of the correct rhythm or style as required by the description of the dance or by the specific style of the dance.**", "**The ability of the Skater to precisely execute dance steps and movements in accordance with the description of the dance with power, balance, depth of edges, easy transition from one foot or lobe to the other, glide and flow.**"],
      ["Musical Sensitivity", "Expressiveness & projection", "Overall skating quality"],
      ["Skating in time with the music", "Spatial awareness", "Clarity of edges, steps, turns movements and body control"],
      ["Skating on the strong beat. Starting 1st Step on Beat 1.", "", "Balance and glide, flow, power, speed and ice coverage"]], 19), *serious(19)),
  sec("req-pc-rdfd", "6.2 Program Components for Rhythm Dance and Free Dance", 3, 20,
    table(["Composition", "Presentation", "Skating Skills"], [
      ["**The intentional, developed and/or original arrangement of the repertoire of all types of movements into a meaningful whole according to the principles of proportion, unity, space, pattern and musical structure.**", "**The demonstration of engagement, commitment and involvement based on an understanding of the music and composition.**", "**The ability of the Skater to execute the skating repertoire of steps, turns and skating movements with blade and body control.**"],
      ["Multidimensional movements and use of space", "Expressiveness & projection", "Variety of edges, steps, turns, movements and directions"],
      ["Connection between and within the elements", "Variety and contrast of energy and of movements", "Clarity of edges, steps, turns movements and body control"],
      ["Choreography reflecting musical phrase and form and not similar to a singles free skating program.", "Musical sensitivity and timing\nSpatial awareness", "Balance and glide"],
      ["Pattern and ice coverage", "", "Flow"],
      ["Unity", "", "Power and speed"]], 20), *serious(20, True)),
]})

# ---------------------------------------------------------------- 7-8
REF_JUDGES = "The deduction is applied according to the opinion of the majority of the Panel which includes all the Judges and Referee. No deduction in case of a 50:50 split vote. The Judges and Referee will press a button on their screen to apply the above-mentioned deductions."
PAGES.append({
 "slug": "deductions-symbols", "num": "7–8", "short": "Deductions & Symbols",
 "title": "Deductions & Symbols on the Judges Details",
 "lead": "Who applies each deduction and how much, falls and illegal elements, extra elements, and what <, <<, >, ExEl, *, F, Fx and e mean on the protocol.",
 "pages": (21, 23), "sections": [
  sec("req-ded", "7 Deduction Chart – Who is Responsible", 2, 21,
    p("All deductions for Novice Categories are half the normal deductions for Junior/Senior.", 21),
    table(["Description", "Penalty", "Who is responsible"], [
      ["Program time violation", "-1.0 for every 5 sec. lacking or in excess", "Referee"],
      ["Tempo specifications – Rhythm Dance\nMusic Time – Novice PD Time limit", "-1.0\n-0.5", "Referee"],
      ["Interruption in performing the program in excess of 10 seconds\n• more than 10 sec. and up to 20 sec.\n• more than 20 sec. and up to 30 sec.\n• more than 30 sec. and up to 40 sec.\nAn interruption is defined as the time elapsed between the moment a Skater stops performing the program, until the moment he resumes performing the program.", "-1.0\n-2.0\n-3.0", "Referee"],
      [c("If the adverse condition can be remedied without delay the Competitor does not need to report to the Referee and the music continues to play. If the skater resumes skating within 40 seconds, the Referee will apply a deduction.", colspan=3)],
      ["Interruption of the program with allowance of up to three (3) minutes to resume from the point of interruption\nAs the values of those deductions are not the standard ones, the Referee must give specific instructions to the system operator and check the correct input in each instance.", "-5.0", "Referee"],
      [c("If the Competitor does not resume skating within forty seconds, the Referee shall instruct the music to be stopped and allow the Competitor 3 additional minutes. If the Competitor resumes skating within this additional period, the Referee shall apply a deduction 5.0. This deduction also covers an interruption of up to 40 seconds immediately preceding the allowance of 3 additional minutes.", colspan=3)],
      ["Late start – for start between 30 seconds and 1 minute late.", "-1.0", "Referee"],
      ["Part of the costume / decoration falls on the ice", "-1.0 per program", "Referee"],
      ["Dance Edge Element exceeding permitted duration:\n• Short Edge Element: 8 sec.\n• Combination Edge Element: 13 sec.", "-1.0", "Referee"],
      [c("The referee will begin to time when the skater meets the definition of one of the types of Edge Elements until the position no longer meets the definition.", colspan=3)],
      ["Costume / Prop violations", "-1.0 per program", "Referee + Judges"],
      [c(REF_JUDGES, colspan=3)],
      ["Music Requirements\n• Pattern Dance (Rule 2.1.4)\n• Rhythm Dance\n• Free Dance", "-2.0 per program", "Referee + Judges"],
      [c(REF_JUDGES, colspan=3)],
      ["Violation of Choreography restrictions\n• Rhythm Dance: stop(s).\n• After the clock starts, remaining in place for more than ten (10) seconds for Free Dance and five (5) seconds in the Rhythm Dance.\n• Free Dance: stop(s) over 5 seconds, unless otherwise specified.", "-1.0 per program", "Referee + Judges"],
      [c(REF_JUDGES, colspan=3)],
      ["**Fall**\nKneeling or sliding on two knees or sitting on the ice is not allowed and it will be considered by the Technical Panel as a Fall unless otherwise specified.\nA Fall is defined as a loss of control by the Skater with the result that the majority of his/her body weight is on the ice supported by any other part of the body other than the blades (hand(s), knee(s), buttock(s), or any part of the arm(s).", "-1.0 per occurrence", "Technical Panel"],
      [c("Technical Specialist identifies. Technical Controller authorizes or corrects and deducts.", colspan=3)],
      ["**Illegal Elements / Movements / Poses**\nThe following movements and/or poses are illegal in Rhythm Dance, Free Dance and in the Pattern Dances including the introductory and concluding steps (unless otherwise stated)\na) Jumps of more than half (1/2) revolution (including Back Flips)\nb) 2 or more consecutive ½ rotation jumps\nc) Lying or sitting on the ice (except where permitted)\ne) {+½ Revolution+} Jumps with more than 90 degrees at the thighs\nf) Flying entries for Dance Spins\ng) Illusions of more than one rotation\nh) Touching the ice when not permitted", "-2.0 per violation", "Technical Panel"],
      [c("Technical Specialist identifies. Technical Controller authorizes or corrects and deducts. If there is an illegal movement during the execution of any Element; the deduction for an illegal movement will apply and the element the element will receive a Level per the requirements performed or ignored if the minimum requirement for Basic Level is not fulfilled.", colspan=3)],
      ["**Extra Elements (ExEl)**\nIf an Extra Element is performed inside any Element in the RD or FD when not permitted, “+ExEl” will be added to the element. The element receives a deduction.\nFor example:\nIf a Spin(s) occurs within a Step Sequence (including ChSt) when not permitted, such Spin(s) will be identified as Extra Element(s) ExEl and receives a deduction: ChSt1+ExEl", "1.0 per Element", "Technical Panel identified the element in accordance with the calling specifications.\nTechnical Controller advises the Data Operator to add to the respective element “ExEl” and input the respective deduction."],
      ["Element not according to program requirements receives (*) symbol. If there is an incorrect element performed as not according to the requirements (E.g., CiSt instead of a required MiSt/DiSt) the element will receive No Value but will not receive a deduction.", "Element gets NO value but will NOT receive a deduction", "The computer verification identifies elements not according to requirements and applies the asterisk (*).\nThe Technical Controller verifies and authorizes the call."]], 21, cards=False)),
  sec("req-sym", "8 Explanation of Symbols on the Judges Details per Skater", 2, 23,
    table(["Symbol", "Action", "Explanation"], [
      ["<", "Reduce by 1 Level: interruption of 1 measure or less in PDE.", "If the PDE is interrupted one (1) measure or less (4 or 6 beats based on the PDE), the Key Points are called as identified and the Level will be reduced by 1. It is reported on the Judges Details chart as: “<” to indicate an interruption of one (1) measure or less. {+(Only for dances with Key Points)+}"],
      ["<<", "Reduce by 2 Levels: interruption of more than 1 measure in PDE.", "If the PDE is interrupted more than one (1) measure or less (4 or 6 beats based on the PDE), the Key Points are called as identified and the Level will be reduced by 2. It is reported on the Judges Details chart as: “<<” to indicate an interruption of more than one (1) measure. {+(Only for dances with Key Points)+}"],
      [">", "-1.0 point deduction for Extended Dance Edge Element", "If the duration of the Dance Edge Element is longer than the permitted time, the Referee applies the deduction of 1 point – the duration of the Edge Element is confirmed by the Referee electronically."],
      ["ExEl", "-1.0 point deduction for “Extra Element”", "If an Extra Element is performed in addition to the allowed number of elements from an element group in Rhythm Dance or Free Dance to such element “ExEl” will be added and the element receives a deduction.\nFor example:\nIf a Spin(s) occurs within a Step Sequence (including ChSt) when not permitted, such Spin(s) will be identified as Extra Element(s) ExEl and receive a deduction: ChSt1+ExEl"],
      ["*", "Element gets No Value but will NOT receive a deduction.", "Element not according to the well-balanced program requirements (*)\nIf an incorrect element is performed not according to the requirements (e.g., CiSt instead of MiSt/DiSt) or the repetition rule for Dance Edge Elements is violated the element will receive No Value but will not receive a deduction."],
      ["F", "Fall in Element\n-1.0 per Fall", "If there is a Fall within an Element, this is identified by the Technical Specialist as a “Fall in Element” and the Data Operator pushes the respective button “Fall in Element” and a deduction of -1.0 will apply per each Fall"],
      ["Fx", "Multiple Falls in Element", "If there are multiple Falls (Fx) within an Element, this is identified by the Technical Specialist as a Fall in Element and Data Operator pushes the respective button “Fall in Element”."],
      ["e", "Choreo Element is identified and contains an error.", "If Choreographic Element is identified and has any errors as outlined in the chart in the Technical Handbook for Levels, it receives the “e” symbol, and the element will receive a reduction in the GOE by the judging panel."]], 23)),
]})

# ---------------------------------------------------------------- 9
def pct(rows, page): return table(["Sequence / Section", "Steps", "# of Steps", "10%", "25%", "50%", "75%", "90%"], rows, page, caption="Steps per percentage of the pattern")
PAGES.append({
 "slug": "pattern-dance-diagrams", "num": "9", "short": "Appendix A — Pattern Dances",
 "title": "Appendix A — Pattern Dance Diagrams, Key Points & Timing",
 "lead": "Diagrams, tempo, pattern times, Key Points and percentage tables for every 2026/27 Pattern Dance and Pattern Dance Element.",
 "pages": (24, 33), "sections": [
  sec("req-pd-intro", "9 Appendix A - Pattern Dance Diagrams", 2, 24,
    p("Includes Solo Ice Dance Steps, Key Points, Sequence Requirements, and Timing\nSolo Ice Dance Pattern Dance Diagrams using Solo Ice Dance Steps", 24),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 24),
    p("**Definitions:**", 24),
    p("**Correct Edge:** Correct Edge means that the Edge is clean for the whole duration of the Step. In order to be considered correct, the edge must also be held for the correct number of beats as prescribed in the rules for each pattern dance. A change of edge within the last ½ beat of the step is permitted to prepare the push/transition to the next step (unless otherwise prescribed).", 24),
    p("**Correct Turn:** Correct Turn means that the Turn has a correct foot placement, clean edge in and out of the Turn and is not jumped or scraped. For Twizzles, they must have the required number of rotations travelling on one foot and must not be performed as checked Three Turns or Pirouettes. In order to be considered correct, the turn must also be held for the correct number of beats as prescribed in the rules for each pattern dance.", 24),
    p("**Correct Placement:** The foot must be placed on the ice as described in the definition of the turn.", 24),
    p("**Solo Ice Dance Steps:** The required steps for Solo Ice Dance will be the same for all competitors. Depending on the dance, A-Steps (previously the Woman’s steps), B-Steps (previously Man’s steps) or a combination of both may be used. Refer to the Pattern Dance Diagrams for the Solo Ice Dance Steps to be skated for each dance.", 24),
    p("Note: All illegal elements apply to pattern dance introductions and exits, this includes touching the ice with hand(s).", 24),
    p("Note: Total time allowed for each pattern dance, unless otherwise stated (for the Paso Doble) is the skater must reach their ending pose within 20 seconds of the last step of the dance.", 24)),
  sec("req-pd-levels", "New for the 2026/2027 Season", 3, 25,
    p("**Basic Novice will be evaluated up to Level 2:**\nAll dances are without Key Points and evaluated up to level 2\nThe Judges evaluate the Pattern Dance with GOE", 25),
    table(["Basic Level", "Level 1", "Level 2"], [["50% of Pattern Dance is completed.", "75% of Pattern Dance is completed.", "90% of Pattern Dance is completed."]], 25),
    p("**Intermediate Novice will be evaluated up to Level 3:**\nThere will be 2 Key Points described and up to Level 3 will be evaluated", 25),
    table(["Basic Level", "Level 1", "Level 2", "Level 3"], [["50% of Pattern Dance is completed.", "75% of Pattern Dance is completed AND\n1 Key Point is correctly executed.", "75% of Pattern Dance is completed AND\n2 Key Point are correctly executed.", "90% of Pattern Dance is completed AND\n2 Key Points are correctly executed."]], 25),
    p("**Advance Novice and Junior Rhythm will be evaluated up to Level 4:**\nThere will be 3 Key Points described and up to Level 4 will be evaluated", 25),
    table(["Basic Level", "Level 1", "Level 2", "Level 3", "Level 4"], LV_AN["rows"], 25),
    p("**Senior Rhythm Dance will be evaluated up to Level 4:**\nThere will be 4 Key Points described and up to Level 4 will be evaluated", 25),
    table(["Basic Level", "Level 1", "Level 2", "Level 3", "Level 4"], [["50% of the Pattern Dance Element is completed",
       "75% of the Pattern Dance Element is completed\n1 Key Point is correctly executed",
       "75% of the Pattern Dance Element is completed\nAND\n2 Key Points are correctly executed",
       "90% of the Pattern Dance Element is completed\nAND\n3 Key Points are correctly executed",
       "100% of the Pattern Dance Element is completed without interruption\nAND\n4 Key Points are correctly executed"]], 25)),
  sec("req-pd-bn", "9.1 Diagrams Solo Ice Dance Basic Novice Pattern Dance", 2, 26, cats="bn"),
  sec("req-pd-ww", "9.1.1 Willow Waltz – 2026/27 (Set Pattern Dance)", 3, 26,
    fig("p26", "Willow Waltz pattern diagram, Solo Dance – B + A Steps", 26, "Willow Waltz — Solo Ice Dance Steps: Sequence 1, B-Steps and Sequence 2, A-Steps"),
    p("**Solo Ice Dance Steps: Sequence 1, B-Steps and Sequence 2, A-Steps**\n2 Sequences required for Solo Dance Competitions – Waltz ¾\n135 beats per minute plus or minus 3 beats per minute\nNumber of Measures per Pattern: 18 measures of 3 beats\nMinimum Pattern Time: 0:23.4 Maximum Pattern Time: 0:24.6\nApproximate duration for entire Dance for event planning, (not skating time): 1:20", 26),
    p("Basic Level: 50% of pattern completed\nLevel 1: 75% of pattern completed\nLevel 2: 90% of pattern completed", 26),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 26),
    pct([["Sequence 1", "B Steps 1-21", "21", "2", "6", "11", "16", "19"], ["Sequence 2", "A Steps 1-22", "22", "2", "6", "11", "17", "20"]], 26), cats="bn"),
  sec("req-pd-tf", "9.1.2 Tango Fiesta – 2026/27 (Set Pattern Dance)", 3, 27,
    fig("p27", "Tango Fiesta pattern diagram", 27, "Tango Fiesta — All Competitors Skate Same Steps"),
    p("**Set Pattern Dance – Solo Ice Dance Steps: All Competitors Skate Same Steps**\n2 sequences required for Solo Ice Dance Competitions - Tango 4/4\nNumber of Measures per Pattern: 8 measures of 4 beats\n108 beats per minute plus or minus 2 beats per minute\nMinimum Pattern Time: 17.5 seconds - Maximum Pattern Time: 18.1 seconds\nApproximate Duration for entire dance for event planning, (not skating time): 1:15", 27),
    p("Basic Level: 50% of pattern completed\nLevel 1: 75% of pattern completed\nLevel 2: 90% of pattern completed", 27),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 27),
    pct([["Sequence 1", "B Steps 1-16", "16", "2", "4", "8", "12", "14"]], 27), cats="bn"),
  sec("req-pd-in", "9.2 Diagrams Solo Ice Dance Intermediate Novice Pattern Dance", 2, 28, cats="in"),
  sec("req-pd-fox", "9.2.1 Foxtrot – 2026/27 (Set Pattern Dance)", 3, 28,
    fig("p28", "Foxtrot pattern diagram", 28, "Foxtrot — Sequence 1, A-Steps and Sequence 2, B-Steps"),
    p("**Solo Ice Dance Steps: Sequence 1, A-Steps and Sequence 2, B-Steps**\n2 sequences required for Solo Ice Dance Competition - Foxrot 4/4\n100 beats per minute plus or minus 2 beats per minute\nNumber of Measures per Pattern: 7 measures of 4 beats\nMinimum Pattern Time: 0:16.5 seconds Maximum Pattern Time: 0:17.1 Seconds\nApproximate Duration for entire dance for event planning, (not skating time): 1:30", 28),
    p("**Key Point 1:** Sequence 1, A-Steps 5-6 (CR-LFO3, RBO)\nSequence 2, B-Steps 3-4b (LFO, CR-RFO3, LBO)\n**Key Point 2:** Sequence 1 & 2, Steps 13-14 (LFI, RFI)", 28),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing. (Additional Feature: Correct Cross Rolls)**", 28),
    pct([["Sequence 1", "Steps 1-14", "14", "1", "4", "7", "11", "13"]], 28), cats="in"),
  sec("req-pd-aw", "9.2.2 American Waltz – 2026/27 (Set Pattern Dance)", 3, 29,
    fig("p29", "American Waltz pattern diagram", 29, "American Waltz — Sequence 1, A-Steps and Sequence 2, B-Steps"),
    p("**Solo Ice Dance Steps: Sequence 1, A-Steps and Sequence 2, B-Steps**\n2 sequences required for Solo Ice Dance Competition - Waltz 3/4\n198 beats per minute plus or minus 3 beats per minute\nNumber of Measures per Pattern: 16 measures of 6 beats\nMinimum Pattern Time: 28.8 seconds Maximum Pattern Time: 29.4 Seconds\nApproximate Duration for entire dance for event planning, (not skating time): 1:35", 29),
    p("Note: For A steps, a new step 15b, RFI SlCh has been added and step 16 is now a LFO SwR", 29),
    p("**Key Point 1:** Sequence 1, A-Steps 7-9 (LBO-SwR, RFO-Sw3, LBO-SwR)\nSequence 2, B-Steps 1-3 (RFO-Sw3, LBO-SwR, RFO-SwR)\n**Key Point 2:** Sequence 1, A-Steps 12-14 (RBO-SwR, LBO-Sw3, RBO-SwR)\nSequence 2, B-Steps 12-14 (LFO-SwR, RFO-SwR, LFO-Sw3)", 29),
    p("**Key Point Features: Must include correct turns, edges, foot placement and correct timing (Additional feature: Correct Swing Three Turn timing)**", 29),
    pct([["1 Section", "Steps 1-16", "16", "2", "4", "8", "12", "14"]], 29), cats="in"),
  sec("req-pd-an", "9.3 Diagrams Solo Ice Dance Advanced Novice Pattern Dance", 2, 30, cats="an"),
  sec("req-pd-paso", "9.3.1 Paso Doble (Set Pattern Dance)", 3, 30,
    fig("p30", "Paso Doble pattern diagram", 30, "Paso Doble — Sequence 1, A-Steps, Sequence 2, B-Steps + Choreo Element"),
    p("**Solo Series Steps: Sequence 1, A-Steps, Seq. 2, B-Steps + Choreo Element**\n2 Sequences and 1 Choreo Element required for Solo Dance Competitions – Paso Doble 4/4\n112 BPM +/- 2 beats per minute Number of Measures per Sequence: 8 of 4 beats\nMinimum Sequence Time: 0:16.8 Maximum Sequence Time: 0:17.5\nMaximum time for Paso plus Choreographic Exit is 1:10\nApproximate duration for entire Dance for event planning: 1:10", 30),
    p("**Key Point 1:** Sequence 1, A-Steps 3-6 (RBO, LBI-Ch RBO, LBI-Ch)\nSequence 2, B-Steps 3-6 (LFO, RFI-Ch LFO, RFICh)\n**Key Point 2:** Sequence 1, A-Steps 12-17 (XB-LBI, RBO, XB-LBI, RBO, XF-LFI, RFI)\nSequence 2, B-Steps 12-18 (XF-RFI, LFO, RFI-Pr, XB-LFO OpMo, RBO, LBI, RBO)\n**Key Point 3:** Sequence 1 & 2, Steps 25-28 (LFO, CR-RFO, CR-LFO, CR-RFO-SwR)\n*Open Mohawk in Sequence 2 is NOT part of the Key Point", 30),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 30),
    p("**Choreographic Exit Element to be chosen from:**\nChoreographic Sliding Movement\nChoreographic Spinning Movement\nChoreographic Twizzling Movement", 30),
    p("Notes:\n• The chosen Choreographic Exit Element may not be repeated in the Free Dance\n• The Choreographic /element must reflect the chosen character of the Pattern Dance or the GOE will be no higher than -1.", 30),
    pct([["1 Section", "1-28", "28", "3", "7", "14", "21", "25"]], 30), cats="an"),
  sec("req-pd-blues", "9.3.2 Blues (Set Pattern Dance)", 3, 31,
    fig("p31", "Blues pattern diagram", 31, "Blues — Sequence 1, A-Steps and Sequence 2, B-Steps"),
    p("**Solo Ice Dance Steps: Sequence 1, A-Steps and Sequence 2, B-Steps**\n2 Sequences are required for Solo Dance Competitions – 4/4 timing\n88 beats per minute plus or minus 2 beats per minute\nNumber of Measures per Pattern: 9 measures of 4 beats\nMinimum Pattern Time: 0:24 Maximum Pattern Time: 0:25.2\nApproximate duration for entire Dance for event planning, (not skating time): 1:40", 31),
    p("**Key Point 1:** Sequence 1, A-Steps 3-5 (LBO, CR-RBO, XF-LBI, RBO)\nSequence 2, B-Steps 3-5 (RFO, CR-LFO3, RBO)\n**Key Point 2:** Sequence 1 & 2, Steps 7-8 (CR-RFO-SwR, LFO)\n**Key Point 3:** Sequence 1 & 2, Steps 12-13 (LFI-ClCho, RBO)", 31),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 31),
    pct([["1 Section", "1-17", "17", "2", "5", "9", "14", "16"]], 31), cats="an"),
  sec("req-pd-jr", "9.4 Junior Rhythm Dance – Westminster Waltz - {+Pattern Optional+}", 2, 32,
    fig("p32", "Westminster Waltz pattern diagram, A-Steps", 32, "Westminster Waltz — Sequence 1, A-Steps for both Section 1 and Section 2"),
    p("**Solo Ice Dance Steps: Sequence 1, A-Steps for both Section 1 and Section 2**\nWestminster Waltz Code – 1WW\n(1) sequences required for Variation Solo Dance Series Competition\nAt least 162 BPM beats per minute, music/dance style(s) with consistent tempo skated in ¾ time or 6/8 time.\nNumber of Measures per Sequence: 13 of 6 beats\nOne full Sequence should not take more than 0:28.89 seconds to complete.\nA Minimum of 162 beats per measure, when counted in measures of 6 beats would = 6.75 measures in 15 seconds", 32),
    p("**Section 1**\n**Key Point 1:** A-Step 3 (LFOI)\n**Key Point 2:** A-Steps 5-7 (LFI OpMo, RBI, LBO)\n**Key Point 3:** A-Steps 9-10b (LFO, CR-RFO3, LBO)", 32),
    p("**Section 2**\n**Key Point 1:** A-Steps 13-14 (RFI-SwRk, LBO)\n**Key Point 2:** A-Steps 16-19 (CR-LBO, RBI-Pr, Wd-LBI, RBO)\n**Key Point 3:** A Step 22 (RFOI-SwR)", 32),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 32),
    pct([["Section 1", "1-12", "12", "1", "3", "6", "9", "11"], ["Section 2", "13-22", "10", "1", "3", "5", "8", "9"]], 32), cats="jr"),
  sec("req-pd-sr", "9.5 Senior Rhythm Dance – Golden Waltz A-Steps - {+Pattern Optional+}", 2, 33,
    fig("p33", "Golden Waltz pattern diagram, A-Steps 33-20", 33, "Golden Waltz — starts with A-Step 33 (LFO) through the restart and ends with step 20"),
    p("**Solo Ice Dance Steps: (starts with A-Step 33 (LFO) through the restart and ends with step 20)**\nGolden Waltz Code – 1GW\n(1) sequence of A-Steps 33-20 is required for Variation Solo Dance Series Competition\nSkated/performed to any Waltz dance music/dance style(s) with consistent tempo: 186 beats per minute, skated in ¾ time of 6/8 time.\nOne full Sequence should not take more than 0:33.87 seconds to complete.\nA Minimum of 186 beats per measure, when counted in measures of 6 beats would = 7.75 measures in 15 seconds", 33),
    p("**Sequence 1 (A-Steps):**\n**Key Point 1:** A-Steps 34-35 (RFI Sw OpCho, LBO)\n**Key Point 2:** A-Step 7 (CR-LBO-Tw1/LBO-Sw)\n**Key Point 3:** A-Step 15 (XB-LFI-Br)\n**Key Point 4:** A-Step 20 (RFI3/RBO3)", 33),
    p("**Key Point Features: Must include correct turns, edges, foot placement and timing.**", 33),
    pct([["1 Sequence", "33-20", "35", "4", "9", "18", "27", "32"]], 33), cats="sr"),
]})
