# -*- coding: utf-8 -*-
"""FAQ for the USFS 2027 Solo Dance Series pages.
Every answer restates facts already verified on the page itself (content.py) and cites the Handbook page with (p. N).
Rendered as a visible "Frequently asked questions" section + schema.org FAQPage in the page JSON-LD (build.py).
Rules: answer the question in the first sentence; keep each answer short; no facts that are not on our pages."""

FAQ = {}

# ------------------------------------------------------------------ hub
FAQ["hub"] = [
  ("What is the U.S. Figure Skating Solo Dance Series?",
   "A national competition series for solo ice dancers run by U.S. Figure Skating. Skaters register for the Series, compete at Series competitions in their Section, and the top skaters of each Section are invited to the National Solo Dance Final. The 2027 rules are in the 2027 Solo Dance Series Handbook (V2, last updated December 14, 2026). (p. 3)"),
  ("When is registration for the 2027 Solo Dance Series?",
   "Series registration is open from January 4 to April 1, 2027, 11:59 p.m. Mountain Time. Late entries are accepted until May 1, 2027 with a $150 late fee on top of the registration fee. (p. 3)"),
  ("How do skaters qualify for the National Solo Dance Final?",
   "The top 6 skaters by total IJS score in each level of each Section are invited (top 3 teams in Shadow Dance). The skater’s two highest combined scores count, and the skater must have competed in that same event at two or more Series competitions. (pp. 3–4)"),
  ("Which level should a skater enter?",
   "Pattern Dance and Combined levels are set by tests passed — and tests not yet passed — as of April 1, 2027 or the day of Series registration, whichever is earlier. Pre-Juvenile is for skaters under 13 on January 1, 2027. A skater may skate up one level. (pp. 5, 9)"),
  ("What changed in the 2027 Solo Dance Series?",
   "The main changes: the Junior and Senior Rhythm Dance theme “Rhythm and Waltz” with the Westminster Waltz and Golden Waltz, the new Senior Creative Dance Element, levels for Shadow Dance, touching the ice with the hands as an illegal element (−2.0 in every category) and new pattern dances in all events. (p. 5)"),
  ("Are illusions allowed in U.S. solo dance?",
   "No. All illusions are illegal in the U.S. Series, although International Solo Ice Dance (ISU) now allows an illusion of a single rotation. (pp. 5, 41)"),
  ("Is this the official USFS rulebook?",
   "No. Krigor Studio publishes an unofficial structured summary of the 2027 Solo Dance Series Handbook with short quotes and a link to the PDF page for every item. The USFS Handbook always prevails, and Krigor Studio is not affiliated with U.S. Figure Skating."),
]

# ------------------------------------------------------------------ guide pages
FAQ["whats-new-2027"] = [
  ("How are the 2027 changes marked in the Handbook?",
   "New rules are underlined and removed rules are struck through; text changed after the first publication will be shown in red. On our pages new rules carry the “New 2027” label. (p. 3)"),
  ("What is the 2027 Rhythm Dance theme for Junior and Senior?",
   "“Rhythm and Waltz”: a waltz section in 3/4 or 6/8 plus at least one more rhythm and dance style. The Pattern Dance Element is the Westminster Waltz for Junior and the Golden Waltz for Senior. (p. 5)"),
  ("Is touching the ice with the hands still a choreographic violation?",
   "No. From 2027 touching the ice with the hands on purpose is an illegal element (−2.0), except in the Choreographic Sliding Movement, the Character Step Sequence (not for Juvenile and Intermediate) and the CDE. (pp. 5, 41)"),
  ("Does Shadow Dance have levels now?",
   "Yes. Shadow Dance is called from Base to Level 4, based on the percentage of steps, cross tracking, distance between partners and, from Pre-Gold up, a required turn skated correctly by both partners. (pp. 5, 22)"),
  ("Are there open questions in Handbook V2?",
   "Yes: the illusions wording in the deduction chart, the illegal element deduction on p. 19 (still 1.0 for Novice categories), the Viennese Waltz maximum sequence time (0:35.7 on the diagram, 0:23.4 in the timing chart) and the Midnight Blues step range (5-15 in the step line, 5–14 in the table). Check with the event Referee until USFS corrects them. (pp. 19, 41, 59, 62, 97, 99)"),
]

FAQ["general-information"] = [
  ("Do I have to register for the Series to compete?",
   "Only registered skaters have their scores counted toward the National Solo Dance Final. Registration runs January 4 – April 1, 2027; late entries until May 1, 2027 with a $150 late fee. (p. 3)"),
  ("Which Section does a skater compete in?",
   "The Section is set by the skater’s Home Club and stays fixed for the whole Series. For Shadow Dance it is the Section of the skater who registers the team. (p. 3)"),
  ("How many Series competitions are needed to qualify for the Final?",
   "At least two in the same event — a Pattern Dance event at one competition and a Combined event at another does not count. The two highest combined IJS scores are used. (p. 3)"),
  ("How long does a skater have to accept a Final invitation?",
   "48 hours to register in EMS; after that the next skater in the Section is invited and has 24 hours. (p. 4)"),
  ("Can skaters wear earbuds during warm-up?",
   "No. Earbuds and headphones are not allowed on any Series practice session or warm-up, and a skater may be disqualified (Rule 1322). (p. 4)"),
  ("How long is the warm-up?",
   "Three minutes for Pattern Dance, Shadow Dance and Free Dance up to Novice; four minutes for Junior and Senior Rhythm and Free Dance. Group sizes range from 10 skaters to 6 skaters (5 teams in Shadow Dance). (p. 85)"),
]

FAQ["pattern-dance-events"] = [
  ("How many dances are skated in a Solo Pattern Dance event?",
   "Two pattern dances per level, and the results are combined. From Bronze up, the second dance is a Variation Dance. (p. 6)"),
  ("What tempo must Skater’s Choice music have?",
   "Within ±2 beats per minute of the required tempo (±3 for waltzes) and in the style of the dance; otherwise a music deduction may apply. (p. 8)"),
  ("What is a Variation Dance?",
   "One sequence of the dance with the Solo Series Steps, followed immediately by the skater’s own pattern-dance-like step sequence with required turns that act as Key Points. Retrogressions, spins, stops and ½-revolution jumps are not permitted in the variation. (p. 23)"),
  ("How is the level of a pattern dance called?",
   "Base needs 50% of the steps, Level 1 75%, Level 2 75% and one Key Point, Level 3 90% and two Key Points, Level 4 100% without interruption and three Key Points. Only a Key Point called “Yes” counts. (pp. 20–21)"),
  ("What happens after an interruption in a pattern dance?",
   "New for 2027: the level goes down one level for an interruption of one measure or less and two levels for more, and it can drop to Base even when 75% of the pattern was completed. (pp. 20, 46)"),
]

FAQ["shadow-dance"] = [
  ("Who can skate Shadow Dance?",
   "A team of two skaters of any gender. From 2027 a skater may compete in only one Shadow Dance event. (p. 7)"),
  ("What are the Shadow Dance Key Points?",
   "Cross Tracking (partners change sides on the end pattern), Distance (no more than two arm lengths apart for at least 50% of the sequence) and, from Pre-Gold up, the required turn or steps skated correctly by both partners. (p. 22)"),
  ("How are steps counted for a Shadow team?",
   "On the partner who completes fewer steps — a step counts only if both partners skate it. A sequence with less than 50% of the steps is ignored. (p. 22)"),
  ("How many Shadow teams go to the Final?",
   "The top 3 teams by total IJS score in each level of each Section. (pp. 3–4)"),
]

FAQ["combined-events"] = [
  ("What does each Combined event skate?",
   "Juvenile: Tango Fiesta + Free Dance 1:30. Intermediate: Foxtrot + Free Dance 1:50. Novice: Paso Doble with a choreographic exit + Free Dance 2:20. Junior and Senior: Rhythm Dance 2:50 + Free Dance 3:00 / 3:30. Pre-Juvenile skates only a 1:30 Free Dance. All times ± 10 seconds. (p. 8)"),
  ("When is a skater’s test level checked?",
   "As of April 1, 2027, or on the day the skater submits the Series registration, whichever is earlier. Pre-Juvenile is assessed as of April 1, 2027. (p. 9)"),
  ("Do partnered tests count for Combined eligibility?",
   "Yes. Tests may be solo or partnered; all are standard-track tests. (p. 9)"),
  ("Can a skater compete one level higher?",
   "Yes, skating up one level is allowed in all events, but no skater may enter where they have passed the Skating Skills test three levels above the event level. (p. 5)"),
]

# ------------------------------------------------------------------ level pages
FAQ["pre-juvenile"] = [
  ("Who can skate Pre-Juvenile Free Dance?",
   "Skaters who had not reached 13 years of age on January 1, 2027. There is no test requirement, but a skater must not have passed the Pre-Silver Pattern Dance test, a Free Dance test above Bronze or the Silver Skating Skills test. (p. 9)"),
  ("Does Pre-Juvenile lead to the National Solo Dance Final?",
   "No. Pre-Juvenile Free Dance is a 2027 pilot at Series events: Series registration is not required, it is not offered at the Final and no national ranking is published. (p. 4)"),
  ("What elements are in the Pre-Juvenile Free Dance?",
   "A 1:30 ± 10 s program with one Short Edge Element (3–8 s), one Dance Spin, a Character Step Sequence on the short axis and Sequential Twizzles with up to two steps between them. Maximum Level 1. (p. 10)"),
  ("What are the Pre-Juvenile deductions?",
   "Half of the Junior/Senior values, except illegal elements, which stay at −2.0. (pp. 91, 96)"),
]

FAQ["juvenile"] = [
  ("What does a Juvenile solo dancer skate in 2027?",
   "The Tango Fiesta pattern dance (2 sequences, up to Level 2) and a 1:30 ± 10 s Free Dance with five required elements, up to Level 2. (p. 11)"),
  ("Which tests are needed for Juvenile?",
   "The Preliminary Pattern Dance test or the Bronze Free Dance test, and not the Silver Pattern Dance test or higher, a Free Dance test above Bronze or the Pre-Gold Skating Skills test or higher. (p. 9)"),
  ("What is the Tango Fiesta Key Point?",
   "Step 8, RFOI-sw: correct edges, correct change of edge and correct timing. It is needed for Level 2. (p. 64)"),
  ("What tempo is the Juvenile Tango Fiesta?",
   "108 beats per minute ± 2; one sequence must take 0:17.5 – 0:18.1 and the maximum skating time is 1:10. (p. 64)"),
  ("Are retrogressions allowed in the Juvenile Character Step Sequence?",
   "Yes, new for 2027: one retrogression or loop is permitted. Touching the ice with the hands on purpose is an illegal element. (p. 11)"),
]

FAQ["intermediate"] = [
  ("What does an Intermediate solo dancer skate in 2027?",
   "The Foxtrot (Sequence 1 A-Steps, Sequence 2 B-Steps, up to Level 3) and a 1:50 ± 10 s Free Dance with six required elements, up to Level 3. (p. 12)"),
  ("Which tests are needed for Intermediate?",
   "The Bronze Pattern Dance test or the Pre-Silver Free Dance test, and not the Pre-Gold Pattern Dance test or higher, a Free Dance test above Silver or the Gold Skating Skills test. (p. 9)"),
  ("What tempo is the Intermediate Foxtrot?",
   "100 beats per minute ± 2 in foxtrot style; one sequence takes 0:16.5 – 0:17.1 and the maximum skating time is 1:10. (p. 65)"),
  ("Which extra choreographic element does the Intermediate Free Dance need?",
   "One of the Choreographic Sliding Movement, Spinning Movement or Twizzling Movement, in addition to the Character Step Sequence on the long axis. (p. 12)"),
]

FAQ["novice"] = [
  ("What does a Novice solo dancer skate in 2027?",
   "The Paso Doble (A-Steps, then B-Steps) followed by a Choreographic Exit Element, up to Level 4, and a 2:20 ± 10 s Free Dance, up to Level 4. (p. 13)"),
  ("Which tests are needed for Novice?",
   "At least one dance of the Silver Pattern Dance test or the Silver Free Dance test; there are no upper test restrictions. (p. 9)"),
  ("What is the Paso Doble choreographic exit?",
   "One of a Choreographic Sliding, Spinning or Twizzling Movement that reflects the Paso Doble character (otherwise its GOE is capped at −1). It may not be repeated in the Free Dance. (p. 66)"),
  ("What step sequence is in the Novice Free Dance?",
   "One Style B Step Sequence — Midline, Diagonal or Circular — with a pattern different from the Character Step Sequence; no stops, loops or retrogressions. (p. 13)"),
]

FAQ["junior"] = [
  ("What is the 2027 Junior Rhythm Dance?",
   "A 2:50 ± 10 s Rhythm Dance on the theme “Rhythm and Waltz” with the Westminster Waltz Pattern Dance Element (1WW + 2WW), a Short Edge Element, a Midline or Diagonal Step Sequence and Sequential Twizzles. (p. 14)"),
  ("What tempo is the Junior Westminster Waltz?",
   "Any waltz music with a constant tempo of at least 162 beats per minute (54 measures per minute), in 3/4 or 6/8. (p. 14)"),
  ("Which tests are needed for Junior?",
   "At least two dances of the Pre-Gold Pattern Dance test or the Pre-Gold Free Dance test. (p. 9)"),
  ("How long is the Junior Free Dance?",
   "3:00 ± 10 seconds, skated in reverse order of the Rhythm Dance results. (pp. 3, 15)"),
]

FAQ["senior"] = [
  ("What is the Creative Dance Element (CDE)?",
   "A new Senior Rhythm Dance element: it starts with a brief stop or skid and goes barrier to barrier on either axis; levels come from a dance stop of up to 5 s, a moving sliding movement of at least 2 s and presentation to all four sides. (pp. 16, 37)"),
  ("What tempo is the Senior Golden Waltz?",
   "Any waltz music with a constant tempo of at least 186 beats per minute, 3/4 or 6/8. It is skated from A-Step 33 through the restart to A-Step 20, starting on the judges’ right side. (p. 16)"),
  ("How many Twizzles are in the Senior Free Dance Solo Twizzle Series?",
   "Three, with at least four rotations each: 2–4 steps between the first and second, up to one step between the second and third. (p. 17)"),
  ("How many choreographic elements does the Senior Free Dance need?",
   "Two (2) different Choreographic Elements. Handbook V2 corrected the earlier “Three (2)”. (p. 17)"),
  ("Which tests are needed for Senior?",
   "The Gold Pattern Dance test or the Gold Free Dance test. (p. 9)"),
]

# ------------------------------------------------------------------ reference pages
FAQ["technical-rules"] = [
  ("Does the technical panel call the Planned Program Content?",
   "No. The panel calls what is actually skated, whatever the PPC sheet says. (p. 19)"),
  ("What is the Charlotte position rule for 2027?",
   "The angle between the torso and the skating leg must be 45 degrees or less (it used to be “less than 45”). (pp. 5, 24)"),
  ("How long must a Short Edge Element be held?",
   "Between 3 and 8 seconds; held less than 3 seconds it is not identified, and over 8 seconds costs −1.0 (13 seconds for a Combination Edge Element). (pp. 27–29, 96)"),
  ("What is the “e” symbol on a choreographic element?",
   "A confirmed choreographic element with an error, such as starting more than 2 m from a barrier or a stop that is too long: the GOE is reduced by one grade and capped at +4. (p. 40)"),
  ("Which elements are illegal in solo ice dance?",
   "Jumps of more than ½ revolution, two or more consecutive ½-rotation jumps, lying or sitting on the ice where not permitted, flying entries to Dance Spins, touching the ice with the hands on purpose (except ChSl, ChSt, CDE) and all illusions. Each costs −2.0. (p. 41)"),
]

FAQ["officials"] = [
  ("Who applies which deduction?",
   "The Referee applies time, tempo, interruption, late start, costume-on-ice and edge-element duration deductions; costume, music and choreography deductions need a panel majority; falls, illegal elements and extra elements come from the technical panel. (p. 96)"),
  ("How does the Referee check the tempo of Skater’s Choice music?",
   "With a stopwatch: start on beat one of a measure, count the measures of one sequence, stop on beat one of the next measure and compare with the window on the diagram. BPM apps are not allowed, and very close timing benefits the athlete. (pp. 85–86, 99)"),
  ("What are the program components in solo dance?",
   "Pattern Dances: Timing, Presentation and Skating Skills. Rhythm and Free Dance: Composition, Presentation and Skating Skills. (p. 94)"),
  ("Are deductions halved for younger levels?",
   "Yes, for Pre-Juvenile to Novice and for Preliminary–Silver pattern, Variation and Shadow events — except illegal elements, which are −2.0 in every category. (pp. 91, 96)"),
]

FAQ["pattern-dances"] = [
  ("What is the difference between sequence time and maximum skating time?",
   "Sequence time is the window the Referee checks when timing one sequence of your music; maximum skating time runs from the first movement to the final stop, and going over costs a program-time deduction. (pp. 8, 86)"),
  ("How many pattern dances are in the 2027 Series?",
   "29 diagrams: the Solo Pattern Dance events (Appendix B), the Combined events (Appendix C) and Shadow Dance (Appendix D). (pp. 46–77)"),
  ("Where are the official diagrams?",
   "In the USFS Handbook PDF — each dance on this page links to its diagram page. The Skater’s Choice timing chart is on pp. 98–99. (pp. 46, 98)"),
]

FAQ["music-calculator"] = [
  ("How do I find the BPM of my music?",
   "Tap the beat in the calculator for at least 8 beats while the music plays, or time one sequence from beat one to beat one of the next measure and enter the seconds."),
  ("What tempo tolerance is allowed?",
   "±2 beats per minute of the required tempo, ±3 for waltzes; the Junior and Senior waltz Pattern Dance Elements need a constant tempo of at least 162 / 186 BPM. (pp. 8, 14, 16)"),
  ("Is the calculator an official USFS tool?",
   "No. It is a planning aid by Krigor Studio; the Referee’s stopwatch timing at the event decides. (p. 86)"),
]

FAQ["isu-vs-usfs"] = [
  ("What is the main difference between ISU and USFS solo dance?",
   "ISU sets categories by age; the U.S. Series sets levels by tests passed and not passed. The U.S. Novice skates one pattern dance, while ISU novice categories skate two. (pp. 5, 9)"),
  ("Are illusions treated the same?",
   "No. ISU allows an illusion of a single rotation; in the U.S. Series all illusions are illegal. (p. 5)"),
  ("Is the illegal-element deduction the same?",
   "Not for younger skaters: USFS uses −2.0 in every category, while ISU uses −1.0 for the Novice categories. (pp. 41, 96)"),
]

FAQ["glossary"] = [
  ("What is a C Step and an S Step?",
   "USFS diagrams use C Step for a Mohawk (same kind of edge, from one foot to the other) and S Step for a Choctaw (changes the edge). (pp. 43–44)"),
  ("What does ExEl mean on a protocol?",
   "Extra Element: an element beyond the allowed number, or a spin or edge element inside a step sequence. It gets no value and a deduction. (p. 91)"),
  ("What is the difference between * and e on a protocol?",
   "* means the element did not meet the requirements: no value, no deduction. e marks a confirmed choreographic element with an error: GOE reduced by one grade, capped at +4. (p. 91)"),
]

# ---------------------------------------------------------------- Variation Dances (23 Dec 2026)
FAQ["variation-dances"] = [
  ("What is a Variation Dance in the USFS Solo Dance Series?",
   "The second Solo Pattern Dance of every level from Bronze up. The skater skates one sequence (or section) of the dance with the Solo Series Steps, then their own pattern-dance-like step sequence with required turns, ending where step 1 of the dance would be. (pp. 6, 23)"),
  ("Which dances are Variation Dances in 2027?",
   "Hickory Hoedown (Bronze), European Waltz (Pre-Silver), Tango (Silver), Blues (Pre-Gold), Quickstep (Gold) and Midnight Blues (International). (p. 6)"),
  ("What is not allowed in the variation?",
   "Retrogressions, spins, stops, jumps of ½ revolution and any movement that meets a basic-level Edge Element. The pattern must not loop over itself and crosses the long axis only at the ends. (p. 23)"),
  ("How does the variation get a level?",
   "Its required turns act as Key Points, and it must cover at least 50% of the distance from the last step of the dance back to step 1 to reach Basic Level. Turns outside the prescribed pattern do not count. (p. 23)"),
]
def _vfaq(name, lvl, s1, turns, seq2, pg, bpm, tmin, tmax, overall):
    return [
      ("What do you skate in the %s Variation Dance?" % name,
       "%s of the %s with the Solo Series Steps, then the variation (%s): your own pattern-dance-like step sequence with the required turns, ending where step 1 of the dance would be. It is the second dance of the %s level. (pp. 6, 23, %d)" % (s1, name, seq2, lvl, pg)),
      ("What are the required turns in the %s variation?" % name,
       "%s. They are the Key Points of the variation. (p. %d)" % (turns[0].upper() + turns[1:], pg)),
      ("What tempo and timing does the %s Variation Dance have?" % name,
       "%s beats per minute; one sequence takes %s – %s; the maximum skating time is %s. (p. %d)" % (bpm, tmin, tmax, overall, pg)),
    ]
from variations import V as _V
from dances import D as _D
_DX = {x["slug"]: x for x in _D}
for _s, _n, _l, _t, _sk, _c, _s1, _k, _turns, _e, _pg in _V:
    _x = _DX[_s]
    FAQ[_s + "-variation"] = _vfaq(_n, _l, _s1.split(" (")[0] + " (" + _s1.split("(")[1], _turns, "Section 2" if _s == "midnight-blues" else "Sequence 2", _pg, _x["bpm"], _x["tmin"], _x["tmax"], _x["overall"])

# ---------------------------------------------------------------- First (set) pattern dances of Appendix B (23 Dec 2026)
from first_dances import FAQ as _FF
FAQ.update(_FF)
from more_dances import FAQ as _MF
FAQ.update(_MF)
