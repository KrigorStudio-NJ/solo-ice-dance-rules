# -*- coding: utf-8 -*-
"""ISU Ice Dance Handbooks 2026/27 — transcribed from the official ISU PDFs.
Markup: **...** = bold, '\n' separates lines, '• ' starts a bullet.
Two documents: "jr" (Referees and Judges Handbook) and "tp" (Technical Panel Handbook)."""

DOCS = {
    "jr": {
        "title": "Handbook for Judges and Referees — Ice Dance 2026/27",
        "short": "Judges & Referees Handbook",
        "issued": "2026-08-03", "asof": "August 3, 2026", "pages": 31,
        "url": "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Corporate-Site/Sports-Rules/Figure-Skating-Rules/Handbooks-Ice-Dance/Handbook-for-Judges-and-Referees---2026-27-1785741165-3802.pdf",
    },
    "tp": {
        "title": "Handbook for Ice Dance Technical Panel 2026/27",
        "short": "Technical Panel Handbook",
        "issued": "2026-08-10", "asof": "August 10, 2026 (update)", "pages": 26,
        "url": "https://isu-d8g8b4b7ece7aphs.a03.azurefd.net/isudamcontainer/CMS/Corporate-Site/Sports-Rules/Figure-Skating-Rules/Handbooks-Ice-Dance/Handbook-Ice-Dance-Technical-Panel-2026-27-update-10-8-26-1786538287-0359.pdf",
    },
}
ISU_PAGE = "https://www.isu.org/en/isu-sports-rules/figure-skating-rule/handbooks-ice-dance"

def sec(id, title, level, page, *blocks):
    return {"k": "sec", "id": id, "title": title, "level": level, "page": page, "blocks": list(blocks)}
def p(text, page): return {"k": "p", "text": text, "page": page}
def items(rows, page): return {"k": "items", "rows": rows, "page": page}
def bullets(rows, page): return {"k": "bullets", "rows": rows, "page": page}
def kv(rows, page): return {"k": "kv", "rows": rows, "page": page}
def table(head, rows, page, caption=None, cards=True, labels=None):
    return {"k": "table", "head": head, "rows": rows, "page": page, "caption": caption, "cards": cards, "labels": labels}
def c(t, colspan=1, rowspan=1, th=False): return {"t": t, "colspan": colspan, "rowspan": rowspan, "th": th}
def fig(img, alt, page, caption): return {"k": "fig", "img": img, "alt": alt, "page": page, "caption": caption}

PAGES = []
CK = "✔"

# ============================================================ JUDGES & REFEREES
ETHICS = lambda d, p0, p1, p2: [
  sec("eth-gen", "General Principles", 2, p0,
    p("The ISU Code of Ethics establishes the ethical framework for everyone participating in ISU activities. Its primary objectives are to protect the integrity and credibility of skating, promote fair play, safeguard athletes, and ensure that all participants are treated with dignity and respect.", p0),
    p("All persons acting within the ISU are expected to:", p0),
    bullets(["demonstrate honesty, integrity, fairness and professionalism;",
             "promote confidence in the impartiality of ISU competitions;",
             "respect all participants and contribute to a safe sporting environment;",
             "avoid any behaviour that could damage the reputation of the ISU or the sport."], p0),
    p("The Code applies equally to all forms of communication, including social media. Officials must not publish comments about fellow Officials, Skaters, Coaches, ISU Members, assignments, judging decisions or competition results.", p0),
    p("Discrimination of any kind is strictly prohibited. Harassment and abuse—including physical, psychological, sexual and online abuse—are not tolerated. Every participant has a responsibility to help maintain a safe environment and to report suspected misconduct through the appropriate ISU reporting channels.", p0),
    p("The Code also prohibits fraud, corruption, bribery, misuse of ISU resources, inappropriate gifts or personal benefits, betting on skating events, competition manipulation, doping-related misconduct and retaliation against individuals who report ethical violations.", p0)),
  sec("eth-resp", "Responsibilities of ISU Officials", 2, p1 if d == "tp" else p0,
    p("Because Officials play a critical role in ensuring fair competition, they are expected to maintain the highest level of independence, impartiality and professionalism.", p1 if d == "tp" else p0),
    p("Officials shall:", p1 if d == "tp" else p0),
    bullets(["perform all duties objectively, fairly and without national or personal bias;",
             "avoid both actual and perceived conflicts of interest;",
             "disclose any potential conflict immediately to the ISU;",
             "refrain from influencing or attempting to influence competition outcomes;",
             "report any suspected unethical conduct, manipulation or irregular behaviour without delay;",
             "maintain confidentiality regarding disciplinary matters and sensitive information obtained through their ISU duties."], p1 if d == "tp" else p0)),
  sec("eth-coi", "Conflict of Interest", 2, p1,
    p("Officials must carefully assess whether any relationship or activity could reasonably create the appearance of bias.", p1),
    p("Examples include:", p1),
    bullets(["family or close personal relationships with competing Skaters or Coaches;",
             "coaching activities that conflict with officiating assignments;",
             "participation in national team functions when incompatible with ISU duties;",
             "attending team dinners or activities that may compromise impartiality;",
             "providing monitoring or technical feedback to competitors shortly before events where the Official is assigned."], p1),
    p("Officials are responsible not only for avoiding actual conflicts but also situations that may reasonably be perceived as conflicts by others.", p1)),
  sec("eth-ind", "Independence and Neutrality", 2, p1,
    p("ISU Officials must remain completely independent throughout the competition period.", p1),
    p("They must:", p1),
    bullets(["make decisions solely according to the ISU Rules and Regulations;",
             "never favour or disadvantage any Member, Coach or Skater;",
             "avoid external influence, pressure or personal interests;",
             "preserve the confidence of athletes, coaches and the public in the judging system."], p1)),
  sec("eth-sm", "Social Media", 2, p2,
    p("Officials are expected to exercise %scaution when using social media." % ("particular " if d == "tp" else ""), p2),
    p("They must not publicly comment on fellow Officials, Skaters or Coaches, ISU assignments, judging decisions, competition results or evaluations.", p2),
    p("Professional conduct online is subject to the same ethical standards as conduct during competitions.", p2)),
  sec("eth-key", "Key Message", 2, p2,
    p("Integrity is the foundation of the ISU officiating system. Every Judge, Referee, Technical Controller, Technical Specialist and other Official shares responsibility for protecting the credibility of skating by acting with honesty, impartiality, transparency and respect at all times. Ethical behaviour is not limited to decision-making during competitions—it also extends to communication, professional relationships, conflict management and personal conduct both on and off the ice.", p2)),
]

PAGES.append({
 "doc": "jr", "slug": "code-of-ethics", "num": "J1", "short": "ISU Code of Ethics",
 "title": "ISU Code of Ethics — Summary for ISU Officials",
 "lead": "Summary based on ISU Communication 2702: general principles, responsibilities of officials, conflict of interest, independence, social media.",
 "pages": (4, 5), "sections": ETHICS("jr", 4, 5, 5)})

PAGES.append({
 "doc": "jr", "slug": "goe-evaluation", "num": "J2", "short": "GOE Principles & Guide",
 "title": "GOE Evaluation Principles and Guide",
 "lead": "Chapters 1–2: purpose of GOE, the evaluation workflow, judging principles, Pattern Dance and Choreographic Elements, the “e” reduction.",
 "pages": (6, 7), "sections": [
  sec("goe-1", "Chapter 1 — GOE Evaluation Principles", 2, 6),
  sec("goe-1-1", "1. Purpose of GOE", 3, 6,
    p("Grade of Execution (GOE) measures the quality of execution of an element after the Technical Panel has identified the element and its Level. Judges evaluate the quality of execution using the ISU Set Criteria and then adjust the GOE according to positive and negative features.", 6)),
  sec("goe-1-2", "2. GOE Evaluation Workflow", 3, 6,
    bullets(["Identify the element shown on the judging screen.",
             "Start the evaluation from the applicable SET CRITERIA.",
             "Evaluate Musicality/Timing and Falls/Errors/Loss of Control.",
             "Compare positive and negative features.",
             "Establish the final GOE.",
             "+4 and +5 can only be awarded if no negative feature(s) are detected",
             "If an \"e\" symbol appears on a Choreographic Element, reduce the established GOE by one grade (maximum +4).",
             "“e” symbol means technical error and might not be considered as serious error."], 6)),
  sec("goe-1-3", "3. Fundamental Judging Principles", 3, 6,
    bullets(["Judge the entire element, not only one highlight.",
             "Reward quality, precision and effortless skating.",
             "Do not compensate technical errors with presentation quality.",
             "Positive features must outweigh negative features for positive GOE.",
             "GOE and Program Components are evaluated independently."], 6)),
  sec("goe-1-4", "4. Practical GOE Decision Guide", 3, 6,
    p("Begin from the Set Criteria. If the element contains no significant errors and demonstrates numerous positive features, increase the GOE accordingly. If negative features dominate, reduce the GOE. Falls, serious errors and loss of control always have a significant influence on the final GOE.", 6)),
  sec("goe-1-5", "5. Judges' Best Practice", 3, 6,
    bullets(["Be consistent throughout the event.", "Apply identical standards to every team.", "Use the complete GOE range.",
             "Evaluate quality—not reputation.", "Record the final GOE only after considering the complete element."], 6)),
  sec("goe-2", "Chapter 2 — GOE Evaluation Guide", 2, 7),
  sec("goe-2-1", "1. Pattern Dance / Pattern Dance Elements", 3, 7,
    p("Evaluation starts from the Set Criteria. Judges consider step accuracy, timing, required beats, falls/errors and then balance positive and negative features before assigning the final GOE.", 7),
    bullets(["Correct edges, turns and timing.", "100% required beats held by both partners is the ideal reference.",
             "Reward glide, flow, unison and musical character.", "Reduce GOE for incorrect turns, poor holds, spacing or musical errors."], 7)),
  sec("goe-2-2", "2. Rhythm Dance & Free Dance Required Elements", 3, 7,
    p("All required elements follow the same evaluation philosophy: start with the Set Criteria, then evaluate execution quality using positive and negative features.", 7)),
  sec("goe-2-3", "3. Choreographic Elements", 3, 7,
    bullets(["If an element receives the \"e\" symbol, reduce the established GOE by one grade.",
             "The GOE after applying the \"e\" reduction cannot be higher than +4.",
             "As a base, evaluate choreography, innovation, musical relationship and quality of execution."], 7)),
  sec("goe-2-4", "4. Practical GOE Advice", 3, 7,
    bullets(["Judge the complete element.", "Count positive and negative features objectively.", "Do not reward reputation.",
             "Use the full GOE scale when justified.", "Apply the same standard throughout the competition."], 7)),
  sec("goe-2-5", "Quick Reference", 3, 7,
    p("Always begin with the Set Criteria, then evaluate quality of execution, balance positive and negative features, apply mandatory reductions (including the “e” symbol when applicable), and finally assign the GOE that best reflects the total quality of the element.", 7)),
]})

def pc_block(sid, name, page, purpose, strong, weak, focus, focus_is_text, keys):
    b = []
    if purpose: b.append(sec(sid + "-purpose", "Purpose", 3, page, p(purpose, page)))
    b.append(sec(sid + "-strong", "Characteristics of Stronger Couples", 3, page, bullets(strong, page)))
    b.append(sec(sid + "-weak", "Characteristics of Weaker Couples", 3, page, bullets(weak, page)))
    b.append(sec(sid + "-focus", "Judge's Focus", 3, page, p(focus, page) if focus_is_text else bullets(focus, page)))
    b.append(sec(sid + "-keys", "Key Takeaways", 3, page, bullets(keys, page)))
    return [sec(sid, name, 2, page)] + b

PAGES.append({
 "doc": "jr", "slug": "program-components", "num": "J3", "short": "Program Components",
 "title": "Program Components — Practical Evaluation Guide",
 "lead": "Chapter 3: key principles, using previous marks, and what separates stronger and weaker couples in Composition, Presentation and Skating Skills.",
 "pages": (8, 11), "sections": [
  sec("pc", "Practical Guidelines for Evaluating Program Components", 2, 8),
  sec("pc-key", "Key Principles", 3, 8,
    bullets(["Build each Program Component mark from the quality actually demonstrated during the performance.",
             "Evaluate the complete program and consider both strengths and weaker sections.",
             "Account for gaps where quality criteria are only demonstrated occasionally.",
             "Differentiate couples according to what they actually performed rather than reputation or expectations.",
             "Base every mark on the published criteria and observable evidence."], 8)),
  sec("pc-prev", "Using Previous Marks on the same competition segment", 3, 8,
    p("Previous couple marks may be checked only as a consistency reference. They help establish appropriate differences between performances, but must never be used to predetermine ranking or placement.", 8)),
  sec("pc-adv", "Practical Advice for Judges", 3, 8,
    bullets(["Recognize each criteria while the program is performed.",
             "Understand every criteria before judging, unknown criteria cannot be evaluated consistently.",
             "Be fair to every athlete – an unjustified gift to one competitor disadvantages another.",
             "Do not hesitate to reward outstanding performances regardless of reputation.",
             "Likewise, do not hesitate to use lower scores when justified.",
             "Use the complete scoring range from 0.25 to 10.00 whenever appropriate."], 8)),
  sec("pc-msg", "Key Message", 3, 8,
    p("Consistent, objective and criteria-based judging provides clear feedback to athletes and ensures fair competition. Judges should compare performances only to identify the correct differences in quality, never to establish rankings.", 8)),
 ] + pc_block("pc-co", "Composition — Practical Evaluation Guide", 9, None,
    ["Easily demonstrate correct phrasing by starting and ending elements to match the phrasing of the music.",
     "Use a variety of holds with more closed positions and create interesting movement patterns on the ice.",
     "Demonstrate complex designs and equally share responsibility for creating a program that feels organic and complete from start to finish.",
     "Maximize reach and extensions while confidently using different levels and the full ice surface."],
    ["Execute elements and movements without a true relationship to the musical structure.",
     "Skate predominantly side by side with mostly open holds and simple transitions.",
     "Place elements repeatedly in the same areas of the ice surface.",
     "Skate one-dimensionally without maximizing extensions or use of space.",
     "Leave noticeable gaps that reduce the clarity and continuity of the composition."],
    ["Assess how choreography is structured in relation to the music.",
     "Evaluate use of space, movement patterns and variety of holds.",
     "Consider whether the program appears complete, balanced and organically connected."], False,
    ["Composition should support and enhance the musical structure.",
     "Programs should demonstrate variety, balance and effective use of the ice surface."])
 + pc_block("pc-pr", "Presentation — Practical Evaluation Guide", 10,
    "Presentation evaluates how effectively the couple communicates the character, style and emotional content of the music through their performance. Judges should evaluate the overall impression created throughout the entire program.",
    ["Equally embody the piece of music and radiate its character and style.",
     "Portray an organic feeling of surrendering to the music, as if the music itself is guiding their movement.",
     "Demonstrate a strong connection and intimacy between the partners.",
     "Establish meaningful eye contact with each other and, when appropriate, with the audience."],
    ["Show an unequal understanding of the music, character and style.",
     "Skate through the music rather than to the music.",
     "Execute choreography mechanically without fully understanding its purpose.",
     "Avoid direct eye contact and demonstrate limited connection with each other or with the audience."],
    "When evaluating Presentation, judges should concentrate on the quality of communication, the authenticity of the performance, the connection between the partners, and the ability of the couple to project the intended character consistently throughout the program.", True,
    ["Evaluate the overall quality of communication rather than isolated moments.",
     "Strong presentation combines musical understanding, emotional commitment and partnership.",
     "Connection between the skaters is a key indicator of quality.",
     "Presentation should remain consistent from the beginning to the end of the performance."])
 + pc_block("pc-ss", "Skating Skills — Practical Evaluation Guide", 11,
    "This chapter summarizes the practical evaluation principles for the Skating Skills Program Component, focusing on the characteristics that distinguish stronger and weaker performances.",
    ["Both partners demonstrate equal skating ability and quality.",
     "Easy balance, secure one-foot skating and confident multi-directional skating.",
     "Clear and precise skating with deep edges and effective knee action.",
     "Quiet, effortless flow and glide across the ice."],
    ["Unequal skating abilities between the partners.",
     "Predominantly two-foot skating and limited skating directions.",
     "Shallow or flat edges with reliance on simple crossovers.",
     "Skating appears laboured, loud and scratchy, lacking effortless glide."],
    ["Assess the overall quality and equality of skating skills throughout the program.",
     "Observe edge quality, balance, control, flow and glide.",
     "Evaluate efficiency of movement rather than difficulty alone.",
     "Consider whether both partners contribute equally to the skating quality."], False,
    ["Strong skating skills provide the technical foundation for all other program components.",
     "Effortless skating, deep edges and equal partner quality are indicators of higher marks.",
     "Visible effort, shallow edges and imbalance between partners should reduce the mark."])})

PAGES.append({
 "doc": "jr", "slug": "deductions-symbols", "num": "J4", "short": "Deductions & Symbols",
 "title": "Deductions, Responsibilities and Protocol Symbols",
 "lead": "Chapters 4–5: who applies which deduction (Referee, Judges, Technical Panel), the responsibility matrix, and what each protocol symbol means for the GOE.",
 "pages": (12, 14), "sections": [
  sec("ded", "Chapter 4 — Deductions & Responsibilities", 2, 12),
  sec("ded-1", "1. Referee Responsibilities", 3, 12,
    bullets(["Program time violations.", "Tempo violations in Rhythm Dance.", "Late starts and interruptions.",
             "Lift duration deductions.", "Verification and application of referee deductions."], 12)),
  sec("ded-2", "2. Majority Deductions (Referee + Judges)", 3, 12,
    bullets(["Music requirement violations.", "Costume / Prop violations.", "Violations of choreographic restrictions."], 12)),
  sec("ded-3", "3. Technical Panel Responsibilities", 3, 12,
    bullets(["Identify Elements and their level", "Identify Falls.", "Call Illegal Elements / Movements / Poses.",
             "Identify Extra Elements (ExEl).", "Authorize symbols and technical calls."], 12)),
  sec("ded-4", "4. Responsibility Matrix", 3, 12,
    table(["Situation", "Referee", "Judges", "Technical Panel"], [
        ["Program time", CK, "", ""], ["Tempo Specification", CK, "", ""], ["Interruption", CK, "", ""],
        ["Up to three (3) minutes interruption", CK, "", ""], ["Late Start", CK, "", ""],
        ["Part of the costume / decoration fall on the ice", CK, "", ""],
        ["GOE", CK, CK, ""], ["Components", CK, CK, ""], ["Illegal Element", "", "", CK], ["Fall deduction", "", "", CK],
        ["Music violation", CK, CK, ""], ["Costume / prop", CK, CK, ""], ["Choreo restriction", CK, CK, ""], ["Lift duration", CK, "", ""]],
      12, cards=False, labels="rowhead")),
  sec("ded-5", "5. Practical Competition Guidance", 3, 13,
    bullets(["Know which official is responsible before applying a deduction.", "Do not duplicate deductions.",
             "Separate GOE decisions from mandatory deductions.", "Apply identical standards to every team."], 13)),
  sec("ded-q", "Quick Reference", 3, 13,
    p("When in doubt, first determine WHO is responsible (Referee, Judges, Technical Panel), then apply the deduction or evaluation according to the responsibility matrix.", 13)),
  sec("sym", "Chapter 5 — Symbols & Protocol", 2, 14),
  sec("sym-1", "Official Symbols", 3, 14,
    table(["Symbol", "Meaning", "Judge / Official Action"], [
        ["<", "Level reduced by 1", "Recognize interrupted Pattern Dance Element"],
        ["<<", "Level reduced by 2", "Long interruption in Pattern Dance Element"],
        [">", "Extended Lift", "Referee applies deduction"],
        ["ExEl", "Extra Element", "Technical Panel identifies; deduction applied"],
        ["*", "No value", "Technical Panel applies\nElement not according to the requirements"],
        ["F", "Fall", "Technical Panel identifies; deduction applied"],
        ["Fx", "Multiple Falls", "Each fall deducted"],
        ["S", "Level reduction for hold/contact error", "Technical Panel applies"],
        ["e", "Error in Choreographic Element", "Judge reduces established GOE by one grade (max +4)"]], 14, labels="rowhead")),
  sec("sym-2", "Practical Interpretation", 3, 14,
    bullets(["**e:** Do NOT change the quality assessment. Establish the GOE, then reduce it by one grade.",
             "**ExEl:** Extra elements receive the prescribed deduction in addition to technical identification.",
             "**F / Fx:** Falls influence both deductions and GOE evaluation.",
             "**Asterisk (*):** The element receives no value but no deduction.",
             "**S:** Always verify if hold/contact requirements were fulfilled."], 14)),
  sec("sym-3", "Officials' Reminder", 3, 14,
    p("The protocol symbols are not only technical annotations; they directly influence GOE evaluation. Judges should immediately recognize every symbol appearing on their screen and understand its effect on the final score.", 14)),
]})

PAGES.append({
 "doc": "jr", "slug": "competition-quick-reference", "num": "J5", "short": "Competition Quick Reference",
 "title": "Competition Quick Reference for Judges",
 "lead": "Chapter 6: the silent stand protocol, dos and don’ts, mandatory meetings, common mistakes to avoid and the GOE quick reference.",
 "pages": (15, 16), "sections": [
  sec("cqr-1", "Silent Stand Protocol", 2, 15,
    bullets(["Digital isolation – all electronic devices must be switched off", "Mark independently", "Do not discuss with another judge",
             "Do not indicate errors by action or sound", "Do not look at marks inputted by neighboring Judges",
             "Do not use previously prepared marks or notes from past scores"], 15)),
  sec("cqr-2", "Dos and Don’ts – the Judges’ objective filter", 2, 15,
    bullets(["Judges must disregard public applause", "Do not show bias on any grounds", "Always be completely impartial",
             "Protect the integrity of the Event\n– Through knowledge of current ISU Rules, Handbooks, Communications and Q&As\n– Adherence to the ISU Code of Ethics\n– Maintaining satisfactory eyesight, hearing and general physical condition",
             "Strict prohibitions\n– Serving as a TV commentator or communicating with Media\n– Acting as a Team Leader\n– Discussing marks with anyone except the authorized personnel\n– Making negative public comments regarding the Event"], 15)),
  sec("cqr-3", "Mandatory Meetings", 2, 15,
    bullets(["Initial Judges Meeting (IJM)", "Pre Segment Meeting (Pre Event Meeting – PEM)", "Round Table Discussion (RTD)"], 15)),
  sec("cqr-4", "Judging", 2, 15,
    bullets(["Possessing thorough up-to-date knowledge of all ISU technical rules and regulations",
             "Apply the evaluation tools – GOE and Program Components – comprehensively",
             "Demonstrate flawless ethical conduct, total neutrality and absolute independent evaluations"], 15)),
  sec("cqr-5", "Common Mistakes to Avoid", 2, 16,
    table(["Mistake", "Best Practice"], [
        ["Judging one highlight only", "Assess the complete element."], ["Mixing GOE with Components", "Evaluate independently."],
        ["Ignoring protocol symbols", "React immediately to symbols."], ["Overusing middle GOEs", "Use the full GOE scale."],
        ["Different standards", "Maintain consistency."]], 16, labels="rowhead")),
  sec("cqr-6", "Quick Reference re GOE evaluation", 2, 16,
    p("Remember: Start from the Set Criteria → Evaluate quality → Balance positive and negative features → Apply mandatory deductions/symbol adjustments → Award the final GOE.", 16)),
]})

PAGES.append({
 "doc": "jr", "slug": "event-referee", "num": "J6", "short": "Event Referee",
 "title": "Responsibilities of the Event Referee and Referee Checklist",
 "lead": "Chapter 7 and Annex 2: pre-competition duties, management of officials, decision-making authority, warm-up periods and the referee checklist before, during and after the event.",
 "pages": (17, 31), "sections": [
  sec("ref", "Chapter 7 — Responsibilities of the Event Referee", 2, 17),
  sec("ref-1", "Pre-Competition Responsibilities", 3, 17,
    bullets(["Bring your whistle and stop watches with you",
             "Verify eligibility requirements and ISU clearance certificates – in competitions where ISU Event Coordinator is not present",
             "Check the correctness of the calculation setup when applicable – in competitions where ISU Event coordinator is not present",
             "Approve medical appliances containing metal or hard plastic together with the medical advisor.",
             "Conduct draws when necessary for the starting order and, in Ice Dance, the Pattern Dance(s).",
             "Conduct the Initial Judges Meeting and pre-segment Judges Meetings."], 17)),
  sec("ref-2", "Management of the Officials", 3, 17,
    bullets(["Manage the Judges' panel and ensure compliance with judging protocols.", "Act as the spokesperson of the Officials when required.",
             "Moderate the Round Table Discussion according to ISU guidelines."], 17)),
  sec("ref-3", "Competition Responsibilities", 3, 17,
    bullets(["Monitor compliance with warm-up procedures and starting times.", "Manage delayed starts, restarts and music interruptions.",
             "Determine whether ice conditions are suitable for competition.",
             "Time programs, interruptions, Dance Lifts and Pattern Dance/Rhythm Dance tempos, late starts.", "Judge the complete event."], 17)),
  sec("ref-4", "Decision-Making Authority", 3, 17,
    bullets(["Rule on protests.", "Apply Referee deductions within the Regulations.",
             "Together with the Judges' panel decide majority deductions relating to costume/props, choreography and music restrictions.",
             "Suspend competition when necessary and restore order.", "Exclude competitors or remove Judges when justified.",
             "Forbid coaches from entering the ice during competition.",
             "Decide matters concerning breaches of ISU Code of Ethics, Constitution or any ISU Regulations."], 17)),
  sec("ref-5", "Post-Competition Responsibilities", 3, 17,
    bullets(["Prepare the official Referee Report according to ISU guidelines."], 17)),
  sec("ref-6", "Remember!", 3, 18,
    p("**Have your Whistle and Stop Watches available!**", 18),
    p("Warm-up periods based on the Sport Rule:", 18),
    bullets(["Pattern Dance(s) – 3 minutes. The first 30 seconds without music followed by 2 minutes and 30 seconds of the sixth (last) tune of the ISU Ice Dance music – maximum six Couples",
             "Novice Free Dance 3 minutes, – maximum five Couples.",
             "Rhythm Dance, Free Dance (Junior/Senior) – 5 minutes, - maximum five Couples;"], 18)),
  sec("ref-7", "Key Takeaways", 3, 18,
    bullets(["The Referee is responsible for the fair, safe and orderly conduct of the competition.",
             "The Referee combines administrative, technical and judging responsibilities.",
             "Some deductions may be applied solely by the Referee, while others require a majority decision with the Judges' panel.",
             "Professional leadership and consistent application of the ISU Rules are essential."], 18)),
  sec("ref-8", "Useful links", 3, 18,
    p("The handbook refers to the ISU Figure Skating Rules page, tab “Forms, Reports & Seminars” (isu.org/figure-skatingrules/?tab=Forms, Reports & Seminars), and to the ISU Medical page (isu.org/isu-medical/).", 18)),
  sec("chk", "Annex 2 — Checklist for Referees", 2, 30),
  sec("chk-1", "Before the event, at home", 3, 30,
    table(["Task", "Comments"], [
        ["Prepare IJM", ""], ["Review recent ISU Communications", "ISU.org"],
        ["Bring ISU Competition and Event Regulations, Sport Rules, ISU Communications, Q&A, Handbook etc.", ""],
        ["Bring whistle and stopwatch", ""], ["Review time and place for IJM", ""]], 30, labels="rowhead")),
  sec("chk-2", "On site, before the event", 3, 30,
    table(["Task", "Comments"], [
        ["Verify entry list, passport and clearance certificates for “Confirmation of the OC”", "International events only"],
        ["Verify Calculation Setup Verification for Referee", "International events only - www.isuresults.com/setupverification.pdf"],
        ["Confirm practice and competition schedule", ""], ["Conduct the draw", "Announce if the schedule is updated"],
        ["Confirm Judges’ panel in accordance with the current ISU Code of Ethics", ""],
        ["Conduct the IJM", "Take attendance of judges\nConduct the judges’ draw"],
        ["Meet Medical Staff for communication purposes", ""], ["Contact the Music Technician and Announcer", ""],
        ["Instruct the Timekeeper", ""], ["Confirm communication between Referee and TC", ""],
        ["Conduct Pre-event meetings", ""], ["Decide on the condition of the ice", ""]], 30, labels="rowhead")),
  sec("chk-3", "On site, after the event", 3, 30,
    table(["Task", "Comments"], [
        ["Complete “Withdrawal Notification form” if required", "For the Referee Report"], ["Sign Final Results", ""],
        ["Prepare and facilitate the RTD", "According to guidelines; take attendance of judges"]], 30, labels="rowhead")),
  sec("chk-4", "After the event, at home", 3, 31,
    table(["Task", "Comments"], [["Complete Referee Report", "Submit latest 14 days after event"]], 31, labels="rowhead")),
]})

PD_CHART = table(["Category", "Pattern Dance", "# of sequences", "Music", "Pattern", "Components / Factors", "Warm up Music"], [
    [c("**Basic Novice**\nNo Key Points, Called to max Level 2", rowspan=3, th=True), "Pattern Dance 1: **Willow Waltz**", "2 Sequences",
     "Rhythm: Waltz 3/4, Tempo 45 measures of 3 beats (135 beats per minute) plus or minus 3 beats per minute", "Set Pattern",
     c("Timing\nPresentation\nSkating Skills\nFactor: 0.7", rowspan=3), "the 6th (last) tune of the European Waltz ISU Ice Dance music"],
    ["Pattern Dance 2: **Hickory Hoedown**", "2 Sequences",
     "Rhythm: Country Western (Hoedown) 4/4, Tempo 26 measures of 4 beats, (104 per minute) plus or minus 2 beats per minute", "Set Pattern",
     "Hickory Hoedown Music – available on the ISU website under “Music Rhythms Additions”"],
    ["Pattern Dance 3: **Tango Fiesta**", "2 Sequences",
     "Rhythm: Tango 4/4, Tempo 27 measures of 4 beats, (108 beats per minute) plus or minus 2 beats per minute", "Set Pattern",
     "the 6th (last) tune of the Tango ISU Ice Dance music"],
    [c("**Intermediate Novice**\nKey points called to max Level 3", rowspan=3, th=True), "Pattern Dance 1: **Fourteenstep**", "4 Sequences",
     "Rhythm: March 6/8 or 2/4, Tempo 56 or 28 measures of 4 beats (112 beats per minute) plus or minus 2 beats per minute", "Set Pattern",
     c("Timing\nPresentation\nSkating Skills\nFactor: 0.7", rowspan=3), "the 6th (last) tune of the Fourteenstep ISU Ice Dance music"],
    ["Pattern Dance 2: **Foxtrot**", "2 Sequences",
     "Rhythm: Foxtrot 4/4, Tempo 25 measures of 4 beats, (100 beats per minute) plus or minus 2 beats per minute", "Optional Pattern",
     "the 6th (last) tune of the Foxtrot ISU Ice Dance music"],
    ["Pattern Dance 3: **American Waltz**", "2 Sequences",
     "Rhythm: Waltz 3/4, Tempo 66 measures of 3 beats, (198 beats per minute) plus or minus 3 beats per minute", "Set Pattern",
     "the 6th (last) tune of the American Waltz ISU Ice Dance music"],
    [c("**Advanced Novice**\nKey points called to max Level 4", rowspan=2, th=True), "Pattern Dance 1: **Paso Doble Plus**", "2 Sequences",
     "Rhythm: Paso Doble 2/4, Tempo 56 measure of 2 beats, (112 beats per minute) plus or minus 2 beats per minute", "Optional Pattern",
     c("Timing\nPresentation\nSkating Skills\nFactor: 0.93", rowspan=2), "the 6th (last) tune of the Paso Doble ISU Ice Dance music"],
    ["Pattern Dance 2: **Blues**", "2 Sequences",
     "Rhythm: Blues 4/4, Tempo 22 measure of 4 beats. (88 beats per minute) plus or minus 2 beats per minute", "Optional Pattern",
     "the 6th (last) tune of the Blues ISU Ice Dance music"]], 19, caption="Novice Pattern Dances 2026/27", cards=False)

PD_STEPS = table(["Category", "Dance", "Tempo", "Duration in secs per sequence", "Required section or sequences", "No of steps per section or sequence", "10%", "25%", "50%", "75%", "90%"], [
    [c("Basic Novice", rowspan=3, th=True), "Willow Waltz", "132 – 138 bpm", "23.4-24.6", "2 Sequences (1 round)", "22", "2", "6", "11", "17", "20"],
    ["Hickory Hoedown", "102-106 bpm", "21.3–22.3", "2 Sequences (1 round)", "16", "2", "4", "8", "12", "14"],
    ["Tango Fiesta", "106-110 bpm", "15.8-16.5", "2 Sequences (1 round)", "14", "1", "4", "7", "11", "13"],
    [c("Intermediate Novice", rowspan=3, th=True), "Fourteenstep", "110-114 bpm", "10.5-10.9", "4 Sequences (2 rounds)", "14", "1", "4", "7", "11", "13"],
    ["Foxtrot", "98-102 bpm", "16.5 – 17.1", "2 Sequences (1 round)", "14", "1", "4", "7", "11", "13"],
    ["American Waltz", "195-201 bpm", "28.8- 29.4", "2 Sequences (1 round)", "16", "2", "4", "8", "12", "14"],
    [c("Advanced Novice", rowspan=2, th=True), "Paso Doble Plus", "110-114 bpm", "16..8-17.5", "2 Sequences (1 round)", "28", "3", "7", "14", "21", "25"],
    ["Blues", "86 - 90 bpm", "24.0 – 25.2", "2 Sequences (1 round)", "18", "2", "5", "9", "14", "16"]], 19,
    caption="Duration and number of steps (10% – 90%) per sequence", cards=False)

def jfig(slug, name, cat, page):
    return sec("pd-" + slug, "%s – %s" % (cat, name), 3, page,
               fig("jr-" + slug, "%s pattern diagram (%s), ISU Ice Dance Handbook for Judges and Referees 2026/27" % (name, cat), page, "%s – %s" % (cat, name)))

PAGES.append({
 "doc": "jr", "slug": "novice-pattern-dances", "num": "J7", "short": "Novice Pattern Dance Chart & Diagrams",
 "title": "Novice Pattern Dance Chart, Q&A and Diagrams",
 "lead": "Chapter 8, Chapter 9 and Annex 1: the 2026/27 Novice Pattern Dances with music, tempo, factors and warm-up music, step counts by percentage, and all eight pattern diagrams.",
 "pages": (19, 29), "sections": [
  sec("pd-chart", "Chapter 8 — Pattern Dance Chart", 2, 19,
    p("**All Novice categories:** All Pattern Dances will be skated in the order listed and must be performed with the first sequence executed in front of the judges’ stand. If not, the Referee will stop the couple and instruct them to restart on the correct side without deduction. The First Step of the dance must be on beat 1 of a measure. Couples shall provide their own music for all Pattern Dances. Tunes 1-5 of the ISU Ice Dance music may also be chosen.\nEach team’s music for the official practice will be played for both Pattern Dances (Each couple skate the first Pattern Dance to their own music and then each couple skates the second dance to their own music).\nWarm-up 3 minutes, max 6 couples. The first 30 seconds are without music, followed by 2 minutes and 30 seconds of the 6th tune of the ISU Ice Dance music to be played", 19),
    PD_CHART, PD_STEPS,
    # Krigor Studio note, not ISU text: a value printed with a typo that cannot be corrected with certainty
    {"k": "ednote", "page": 19, "text": "**Krigor Studio note:** the Paso Doble Plus duration is printed in the ISU Handbook as “16..8-17.5” (p. 19). We reproduce it exactly as printed and do not guess the intended value — check the official PDF and the ISU Q&A."}),
  sec("pd-qa", "Chapter 9 — Q&A for the Season 2026/2027", 2, 20,
    p("The Q&A document provides official clarifications and answers to frequently asked questions regarding the application of ISU Communications No. 2794, 2795, 2797 and 2798. It serves as a practical reference for the Ice Dance Community (skaters, Coaches, Officials) to ensure consistent interpretation of technical specifications, GOE evaluation, deductions, and responsibilities.", 20),
    p("**Practical information for Judges and Referees**", 20),
    bullets(["The Q&A document is published separately on the ISU website", "The Q&A document is updated continuously",
             "The Judges and Referees have to check the Q&A document before each competition to be well prepared"], 20)),
  sec("pd-annex", "Annex 1 — Pattern Dance Diagrams", 2, 21,
    p("**Basic Novice:** Willow Waltz, Hickory Hoedown, Tango Fiesta\n**Intermediate Novice:** Fourteenstep, Foxtrot, American Waltz\n**Advanced Novice:** Paso Doble, Blues", 21)),
  jfig("willow-waltz", "Willow Waltz", "Basic Novice", 22), jfig("hickory-hoedown", "Hickory Hoedown", "Basic Novice", 23),
  jfig("tango-fiesta", "Tango Fiesta", "Basic Novice", 24), jfig("fourteenstep", "Fourteenstep", "Intermediate Novice", 25),
  jfig("foxtrot", "Foxtrot", "Intermediate Novice", 26), jfig("american-waltz", "American Waltz", "Intermediate Novice", 27),
  jfig("paso-doble", "Paso Doble", "Advanced Novice", 28), jfig("blues", "Blues", "Advanced Novice", 29),
]})

# ============================================================ TECHNICAL PANEL
PAGES.append({
 "doc": "tp", "slug": "technical-panel-code-of-ethics", "num": "T1", "short": "Code of Ethics (Technical Panel)",
 "title": "ISU Code of Ethics 2025 — Summary for Technical Panel Officials",
 "lead": "The Code of Ethics summary as printed in the Technical Panel Handbook, with the list of related ISU Communications for 2026/27.",
 "pages": (2, 6), "sections": [
  sec("tpe-docs", "Related Documents", 2, 2,
    bullets(["ISU Sports Rules – Single & Pair Skating and Ice Dance 2026",
             "ISU Communication 2794 – Requirements for Novice Dance 2026",
             "ISU Communication 2795 – Requirements for Technical Specifications Season 2026/27",
             "ISU Communication 2797 – Requirements for Technical Rules 2026–2027",
             "ISU Communication 2798 - Marking Guide and GOE",
             "ISU Communication 2804 Scale of Values",
             "ISU Communication 2702 ISU Code of Ethics 2025"], 2)),
 ] + [dict(s, id="tp" + s["id"]) for s in ETHICS("tp", 4, 5, 6)]})

PAGES.append({
 "doc": "tp", "slug": "calling-procedures", "num": "T2", "short": "Calling Procedures",
 "title": "Technical Panel Calling Procedures and Duties",
 "lead": "Late elements, falls, who calls what (TS1, TS2, TC), the pre-event meeting, practice, sound check, start of program, the review process, the post-event meeting and how to call an element not according to the requirements.",
 "pages": (7, 12), "sections": [
  sec("tp-gen", "General", 2, 7,
    p("Any element in Rhythm Dance and Free Dance started after the required time (plus the ten (10) seconds allowed) must not be identified by the Technical Panel and will have no value.", 7),
    p("Procedure for calling falls: If a fall occurs during an element, the call should be “Fall by 1 or 2 in Element” as in “CuLi Fall by 1 or 2 in Element.” If a fall occurs outside an element, the call will be “Fall by 1 or Fall by 2”. If the fall is called outside the element, the replay operator must ensure that it is not included in the video clip for that element. Falls in elements and in any part of the program must be reviewed at normal speed.", 7),
    p("A Fall is defined as loss of control by a Skater with the result that the majority of his/her own body weight is on the ice supported by any other part of the body other than the blades e.g. hand(s), knee(s), back, buttock(s) or any part of the arm.", 7),
    p("Before the TC authorizes the elements, both TS1 and TS2 should say “Agree” if the list read by the Data Operator is correct. The TC may then authorize the elements.", 7)),
  sec("tp-call", "Calling procedure", 2, 8,
    bullets(["TS 1 calls levels Dance Spins, Lifts, Choreo Elements,",
             "TS 1 calls Woman - Twizzles, OFT, all Steps, PDE Key points (juniors, seniors)",
             "TS 2 calls Man - Twizzles, OFT, all Steps, PDE Key points (juniors, seniors)",
             "During performance TC and TS2 say only “REVIEW”, write levels, reviews, and falls.",
             "FALLS for elements with separate levels are called by TS 1 or TS 2",
             "Both TS’s must write all steps and if possible reasons for yes or no (PDE, Steps, OFT,)"], 8)),
  sec("tp-rec", "Calling Procedure Recommendations – Ice Dance", 2, 9,
    p("The following calling procedure recommendations are provided to assist the Technical Panel Work. They are designed as recommendations and guidelines.", 9)),
  sec("tp-rec-1", "1. Initial Technical Panel Meeting (Pre Event Meeting)", 3, 9,
    p("Technical Controllers, Technical Specialists and Data & Replay Operators of International Competitions, ISU Events, the OWG and YOG must attend a closed meeting moderated by the Technical Controller in the presence of the TPA, if any, held before the competition starts.", 9),
    p("It is the duty of the TC to prepare the meeting", 9),
    bullets(["TC should communicate with the TS’s prior to this meeting", "Reminder of the Code of Ethics, conflicts of interests etc.",
             "Review new rules for the season", "Divide the tasks on the team – who is responsible for what, as per suggestions listed",
             "Discuss event procedures and calling process for the event (offers TS1 to distribute the calling tasks to TS2 and TC), refer to Start of Program process",
             "Refer to the Review Process for suggestions listed (e.g. what to look for, clarify video replay speed with the DRO)",
             "Plan your practice schedule", "Schedule a time for the Technical Panel Discussion (post event meeting)"], 9)),
  sec("tp-rec-2", "2. Official Practice (if available)", 3, 9,
    bullets(["To ensure consistency, all panel members should be present for the entirety of the practice session and not selected skaters of a particular session or part of a session",
             "Panel members attending practice sessions should go as a team and not alone",
             "The panel is encouraged to identify the features attempted by the skater during the practice",
             "During this time, the panel should discuss all grey zone elements to ensure consistency during the event",
             "Headsets are recommended during practice for all panel members to properly hear the discussions",
             "Notes taken during practice sessions may be referenced and transferred to the competition paperwork to support panel decision making. However, element calls must not be pre-determined or finalized during practice. All final calls shall be based solely on the elements as during the competition",
             "The ISU event team should be notified of any changes to the planned program content sheet prior to the commencement of the competition"], 9)),
  sec("tp-rec-3", "3. 10 min prior to the start of the event", 3, 10,
    bullets(["TC does a sound check with each panel member before the start of the event"], 10),
    table(["Role", "Task / Call"], [["TC", "“TS1 or Name of TS1?” TC to check every panel member"], ["TS1, TS2, DRO, VRO", "“Yes or Confirmed”"]], 10, labels="rowhead"),
    bullets(["No unnecessary conversations throughout the event, including during warm up period"], 10)),
  sec("tp-rec-4", "4. Start of Program", 3, 10,
    bullets(["If available, pre calls are done by TS2 starting from the 1st movement of the couple"], 10),
    table(["Role", "Task / Call"], [["TS2", "“First Element – Curve Lift”"]], 10, labels="rowhead"),
    bullets(["Ensure clear calls are made by TS1 as performed by the couple.",
             "Calls should be made as the couple starts the element rather than at the completion of the element to provide enough time for judges to be able to register their GOE in the appropriate corresponding box",
             "If any element requires a review, TS1, TS2 and TC may call “REVIEW”\nNote: only the word review is to be used and no additional reason for the review is to be verbalised during this process.",
             "It is recommended that TS1 is given sufficient time to call a review on themself prior to TS2 or TC calling for a review",
             "TC should check the DRO screen periodically throughout the program to ensure the correct input of the calls is made by the panel. If an error is identified, TC should call a review on such element",
             "If the pre call has not been made yet and the couple has commenced the element, there is no need to make the pre call to avoid speaking over TS1"], 10)),
  sec("tp-rec-5", "5. Review Process", 3, 10,
    table(["Role", "Task / Call"], [
        ["DRO", "“We have (number of elements) elements, (number of review) for review. First review element (number of element to review)”\nNote: DRO only says this at the start of the review process"],
        ["TC", "“Element number, Name and role of TS or TC who called the review?”"],
        ["TS1, TS2, TC", "“The person that called the review states the reason”"],
        ["TC", "TC to instruct the DRO how to conduct the replay and speed"],
        ["TS1, TS2", "The person who called the review should state their opinion, MARK and Count necessary features aloud during the review process to ensure all panel members can confirm if they agree or disagree with the call"],
        ["TS1", "Example CuLi: “Transitional entry, spread eagle, difficult pose, transitional exit - Level 4”"],
        ["TS2", "Agree/ Disagree/ different call"],
        ["TC", "Summarise opinion and state theirs if they disagree"],
        ["TC", "“Element 3: Change CuLi level 4”\nNote: If there is no change to the element, the TC can say “Element or Call Stays” if the element input is correct on the data screen as well. If not, the correct element needs to be verbalized by the TC for input."],
        ["DRO", "“Element changed” or “element stays” (to confirm a change or that no change has been done)"],
        ["TC", "“Element 6 Name/role of TS/TC who called the review?”\nRepeat process as above until all reviews are completed"]], 10, labels="rowhead", caption="Review of each element"),
    table(["Role", "Task / Call"], [
        ["TC", "When all elements have been reviewed, the TC will instruct the DRO to read back “The list” of elements performed and all falls and deductions\nAny TP member who sees an input error should say “STOP” to ensure the error can be corrected prior to continuing with the rest of the read back"],
        ["DRO", "DRO to read all elements of “The list” as well as all deductions and total number of falls"],
        ["TS1, TS2", "Upon conclusion of the read back, TS1 and TS2 are to ensure all input and calls are accurately reflected and to say “AGREE” if all calls have been inputted correctly."],
        ["TC", "Instruct the DRO to authorize elements: “Elements Authorized”"],
        ["DRO", "Confirms when authorization button has been sent: “Elements are Authorized”"]], 11, labels="rowhead", caption="End of Review Process"),
    bullets(["TC should ensure that the reason for the review is identified by the panel prior to commencing the video on the replay screen",
             "TC is to lead the review process ensuring both TS1 and TS2 provide their opinion of each reviewed element",
             "If both TS1 and TS2 have different opinions, the TC will provide their opinion and majority rule applies.",
             "If the TC disagrees with a consensus by both TS1 and TS2, the TC should voice their opinion; however, not attempt to change the view of any panel member",
             "TC is to summarize the final call of the element back to the DRO to ensure accurate input",
             "DRO is to inform the panel that the change has been made",
             "Unless it is a numerical/calculation error, NO changes can be made once the score has been announced",
             "The Technical Panel decides if the interruption occurred at the entrance to or during the element. The Technical Controller shall inform the Referee accordingly."], 11)),
  sec("tp-rec-6", "6. Technical Panel Discussion (Post Event Meeting)", 3, 12,
    p("Technical Controllers, Technical Specialists and, when possible, Data & Replay Operators of International Competitions, ISU Events, the OWG and YOG, must attend a closed meeting moderated by the TPA, if any, otherwise the Technical Controller, held as soon as possible after conclusion of each discipline but not later than the following day of the discipline in question.", 12),
    p("It is the duty of the TC to prepare the meeting", 12),
    bullets(["Evaluation of teamwork", "Evaluation of service", "Difficult decisions", "Review grey zone calls using videos from event",
             "Possible improvements to the calling specifications, the equipment, the printouts and the flow of information both internally and externally",
             "Give each other positive and constructive feedback", "TC must send in the report within 14 days after the event",
             "TC speaks on behalf of the TP (excluding protests)"], 12)),
  sec("tp-clar", "Clarifications — How to call an element not according to the requirements", 2, 12,
    kv([("Short lift executed in RD performed in FD; Repeated pattern between Step Sequence and Choreographic Step Sequence",
         "The Technical Panel call element as performed and put review on it. If TP recognize repeated Lift type between two programs (except part of the Combo Lift) that shall be classified as an element “not according to requirements” will receive the abbreviation * symbol (e.g. CuLi* or Li* when type is not recognizable). It indicates that the element receives No Value, it occupies a box and it will count as a Dance Lift(s). The * sign should be put manually by the Data Operator when the panel decides to add the *.")], 12)),
]})

KP_HEAD_WW = ["Westminster Waltz", "kp1 (woman)", "kp2 (man)", "kp3 (woman)", "kp4 (man)"]
PAGES.append({
 "doc": "tp", "slug": "junior-senior-overview", "num": "T3", "short": "Junior & Senior Overview",
 "title": "Rhythm Dance, Pattern Dance Elements and Free Dance — Junior & Senior",
 "lead": "Required elements of the Rhythm Dance and Free Dance 2026/27, the Westminster Waltz and Golden Waltz Pattern Dance Elements with Key Points and who calls them, and the step percentages.",
 "pages": (13, 17), "sections": [
  sec("rd", "Rhythm Dance Overview — Required Elements", 2, 13,
    table(["Junior", "Senior"], [
        ["Westminster Waltz (WW1Sq1 & WW1Sq2)", "Golden Waltz (1GW)"], ["Short Lift", "Short Lift"],
        ["Style B Step Sequence (Midline or Diagonal)", "Style B Step Sequence (Circular Clockwise Direction)"],
        ["Sequential Twizzles", "Sequential Twizzles"], ["—", "Creative Dance Element (CDE)"]], 13, cards=False, labels="none")),
  sec("pde-ww", "Junior Pattern Dance – Westminster Waltz", 2, 14,
    fig("tp-westminster-waltz", "Westminster Waltz pattern diagram for Woman and Man with Key Points 1–4 marked", 14, "Junior Pattern Dance – Westminster Waltz, Key Points 1–4"),
    table(KP_HEAD_WW, [
        ["Pattern Dance element (1WW)\nSteps #1-12", "Woman steps 5,6,7\n(LFI OpMo, RBI, LBO)", "Man steps 5,6,7\n(LFI OpMo, RBI, LBO)", "Woman steps 9, 10a, 10b\n(LFO, CR-RFO3, LBO)", "Man steps 9,10\n(LFO, CR-RFO, SwR)"],
        ["Pattern Dance element (2WW)\nSteps #13-22", "Woman steps 13-14\n(RFI-SwRk, LBO)", "Man steps 13,14\n(LFO-SwCtr, RBI)", "Woman steps 19, 20, 21a, 21b\n(RBO, Cr-LBO, RFO3, LBO)", "Man steps 19, 20, 21\n(LFO, CR-RFO3, LBO)"]], 14, labels="rowhead"),
    table(["Junior", "TS1 (Woman Steps)", "TS2 (Man Steps)"], [["WW1Sq1", "Key Point 1 & 3", "Key Point 2 & 4"], ["WW1Sq2", "Key Point 1 & 3", "Key Point 2 & 4"]], 14, labels="rowhead", caption="Who calls the Key Points")),
  sec("pde-gw", "Senior Pattern Dance – Golden Waltz", 2, 15,
    fig("tp-golden-waltz", "Golden Waltz pattern diagram, steps 33–20, for Woman and Man with Key Points marked", 15, "Senior Pattern Dance – Golden Waltz, Key Points 1–4"),
    table(["Golden Waltz", "kp1 (woman)", "kp2 (man)", "kp3 (woman)", "kp4 (man)"], [
        ["Pattern Dance element (1GW)\nSteps #33-20", "Woman steps 34,35\n(RFI Sw OpCho, LBO)", "Man steps 34,35\n(RFI Sw OpCho, LBO)", "Woman step 15\n(XB-LFI-Br)", "Man steps 15a, 15b, 15c\n(XB-LFI OpMo, RBI, LBO)"]], 15, labels="rowhead"),
    table(["Senior", "TS1 (Woman Steps)", "TS2 (Man Steps)"], [["1GW", "Key Point 1 & 3", "Key Point 2 & 4"]], 15, labels="rowhead", caption="Who calls the Key Points")),
  sec("pde-info", "Pattern Dance Information", 2, 16,
    p("Includes the percentage of steps for Pattern Dance Elements:", 16),
    table(["Dance", "Tempo", "Measures per seconds", "Required section or sequences", "No of steps per section or sequence", "10%", "25%", "50%", "75%", "90%"], [
        [c("Westminster", rowspan=2, th=True), c("Min 162 bpm", rowspan=2), c("When counted in measures of 6 beats – 6.75 MEASURES IN 15 SECONDS", rowspan=2), "1 Sequence, Section 1 STEPS 1 - 12", "12", "1", "3", "6", "9", "11"],
        ["1 Sequence, Section 2 STEPS 13-22", "10", "1", "3", "5", "8", "9"],
        [c("Golden Waltz", th=True), "Min 186 bpm", "When counted in measures of 6 beats – 7.75 MEASURES IN 15 SECONDS", "1 Section STEPS 33 - 20", "35", "4", "9", "18", "27", "32"]], 16, cards=False)),
  sec("fd", "Free Dance Overview — Required Elements", 2, 17,
    table(["Junior", "Senior"], [
        ["2 Short Lifts or 1 Combo Lift", "3 Short Lifts or 1 Short + 1 Combo Lift"], ["Dance Spin", "Dance Spin"],
        ["Style B Step Sequence in Hold", "Style B Step Sequence in Hold"],
        ["One Foot Turns Sequence (not touching)", "One Foot Turns Sequence (In hold/touch/contact)"],
        ["Synchronized Twizzles (2 twizzles)", "Synchronized Twizzles (3 twizzles)"], ["2 different Choreo Elements", "2 different Choreo Elements"]], 17, cards=False, labels="none")),
]})

LV_BN = table(["Basic Level", "Level 1", "Level 2"], [["**50% of Pattern Dance** is completed by both partners", "**75% or more of Pattern Dance** is completed by both partners", "**90% or more of Pattern Dance** is completed by both partners"]], 18, caption="Characteristics of Levels for Basic Novice Pattern Dances")
LV_IN = table(["Basic Level", "Level 1", "Level 2", "Level 3"], [["50% of Pattern Dance is completed by both partners", "75% of Pattern Dance is completed by both partners\n1 Key Point is correctly executed", "75% of Pattern Dance is completed by both partners\n2 Key Points are correctly executed", "90% of Pattern Dance is completed by both partners\n2 Key Points are correctly executed"]], 21, caption="Characteristics of Levels for Intermediate Novice Pattern Dances")
LV_AN = table(["Basic Level", "Level 1", "Level 2", "Level 3", "Level 4"], [["50% of Pattern Dance is completed by both partners", "75% of Pattern Dance is completed by both partners\n1 Key Point is correctly executed", "75% of Pattern Dance is completed by both partners\n2 Key Points are correctly executed", "90% of Pattern Dance is completed by both partners\n3 Key Points are correctly executed", "100% of Pattern Dance is completed by both partners\n3 Key Points are correctly executed"]], 24, caption="Characteristics of Levels for Advanced Novice Pattern Dances")
def at(t, page): return dict(t, page=page)

def tfig(slug, name, page, alt=None):
    return fig("tp-" + slug, alt or "%s pattern diagram, ISU Ice Dance Technical Panel Handbook 2026/27" % name, page, name)

PAGES.append({
 "doc": "tp", "slug": "novice-overview", "num": "T4", "short": "Novice Overview",
 "title": "Novice Dance Overview — Pattern Dances, Key Points and Free Dance",
 "lead": "Basic, Intermediate and Advanced Novice 2026/27: pattern diagrams, characteristics of Levels, Key Points with additional features, and the Free Dance required elements.",
 "pages": (18, 26), "sections": [
  sec("nv-bn", "Basic Novice Pattern Dances", 2, 18, p("No Key Points; called to maximum Level 2.", 18)),
  sec("nv-ww", "Willow Waltz", 3, 18, p("#7. Willow Waltz — Set Pattern Dance", 18), tfig("willow-waltz", "Willow Waltz", 18), LV_BN),
  sec("nv-hh", "Hickory Hoedown", 3, 19, p("Hickory Hoedown — Set Pattern Dance", 19), tfig("hickory-hoedown", "Hickory Hoedown", 19), at(LV_BN, 19)),
  sec("nv-tf", "Tango Fiesta", 3, 20, p("#26. Tango Fiesta — Set Pattern Dance. Both partners skate the same steps. Music - Tango 4/4", 20), tfig("tango-fiesta", "Tango Fiesta", 20), at(LV_BN, 20)),
  sec("nv-in", "Intermediate Novice Pattern Dances", 2, 21, p("Key Points called to maximum Level 3.", 21)),
  sec("nv-14", "Fourteen Step", 3, 21, tfig("fourteenstep", "Fourteen Step", 21), LV_IN,
    table(["Sequences", "Key Point 1", "Key Point 2"], [
        ["**FO1Sq and FO3Sq**", "Woman Steps 1-4 (RBO, LBI-Pr, RBO, LBO-SwR)\nAdditional Key Point Features: 1. Progressive: Not performed as a chasse", "Man Steps 8-10 (RFI OpMo, LBI, RBO)"],
        ["**FO2Sq and FO4Sq**", "Man Steps 1-4 (LFO, RFI-Pr, LFO, RFO-SwR)\nAdditional Key Point Features: 1. Progressive: Not performed as a chasse", "Woman Steps 12-14 (LFO OpMo, RBO, LBI)"]], 21, labels="rowhead", caption="Fourteen Step — Key Points")),
  sec("nv-ft", "Foxtrot", 3, 22, tfig("foxtrot", "Foxtrot", 22), at(LV_IN, 22),
    table(["Sequence", "Key Point 1", "Key Point 2"], [
        ["**FT1Sq**", "Man Steps 3-4b (LFO, CR-RFO3, LBO)\nAdditional Key Point Features: 1. Correct Cross Roll", "Woman Steps 13-14 (LFI, RFI)"],
        ["**FT2Sq**", "Woman Steps 5-6 (CR-LFO3, RBO)\nAdditional Key Point Features: 1. Correct Cross Roll", "Man Steps 13-14 (LFI, RFI)"]], 22, labels="rowhead", caption="Foxtrot — Key Points")),
  sec("nv-aw", "American Waltz", 3, 23, tfig("american-waltz", "American Waltz", 23), at(LV_IN, 23),
    table(["Sequences", "Key Point 1", "Key Point 2"], [
        ["**AW1Sq, AW2Sq**", "Man Steps 1-3 (RFO-Sw3, LBO-SwR, RFO-SwR)\nAdditional Key Point Features: 1. Correct Swing Three Turn", "Woman Steps 7-9 (LBO-SwR, RBO-Sw3, LBO-SwR)\nAdditional Key Point Features: 1. Correct Swing Three Turn"]], 23, labels="rowhead", caption="American Waltz — Key Points")),
  sec("nv-an", "Advanced Novice Pattern Dances", 2, 24, p("Key Points called to maximum Level 4.", 24)),
  sec("nv-pd", "Paso Doble + Choreographic Element", 3, 24, tfig("paso-doble", "Paso Doble (Man and Lady)", 24), LV_AN,
    table(["Sequence", "Key Point 1", "Key Point 2", "Key Point 3"], [
        ["**PD1Sq**", "**Woman and Man** Steps 1-7\n(RBO, LBI-Pr, RBO, LBI-Ch RBO, LBI-Ch, RBO)", "**Woman** Steps 17-23\n(RFI, LFO, XB-RFI, LFO, RFI-Ch, LFO, RFI-Ch, LFO)", "**Man** Steps 17-23\n(LBI, RBO, XF-LBI, RBO, LFO, RFI-Ch, LFO)"],
        ["**PD2Sq**", "**Woman** Steps 12-17\n(XB-LBI, RBO, XB-LBI, RBO, XF-LFI, RFI)", "**Man** Steps 12-18\n(XF-RFI, LFO, RFI-Pr, XB-LFO OpMo, RBO, LBI, RBO)", "**Woman and Man** Steps 25-28\n**Woman Steps:** (LFO, CR-RFO, CR-LFO, CR-RFO-SwR)\nNote: Open Mohawk is **NOT** considered for the Key Point\n**Man Steps:** (LFO, CR-RFO, CR-LFO, CR-RFO-SwR)"],
        [c("**Choreographic Element**", th=True), c("**One (1) Choreographic Element** chosen from the following and performed either before or after the (2) Paso Doble Sequences. May not be performed in between the Paso Doble Sequences.\nThe Choreographic Element must reflect the chosen character of the Pattern Dance.\n• Choreographic Lift\n• Choreographic Sliding Movement\n• Choreographic Spinning Movement\n• Choreographic Twizzling Movement", colspan=3)]], 24, labels="rowhead", cards=False, caption="Paso Doble + Choreographic Element — Key Points")),
  sec("nv-bl", "Blues", 3, 25, tfig("blues", "Blues", 25), at(LV_AN, 25),
    table(["Sequence", "Key Point 1", "Key Point 2", "Key Point 3"], [
        ["**BL1Sq**", "**Man** Steps 3-5\n(RFO, CR-LFO3, RBO)", "**Woman** Steps 12-13\n(LFI-ClCho, RBO)", "**Man** Steps 12-13\n(LFI-ClCho, RBO)"],
        ["**BL2Sq**", "**Woman and Man** Steps 7-11\n(CR-RFO-SW, LFO, RFI-Pr, LFO, RFI-Pr", "**Woman** Steps 14-17\n(CR-LBO, RFI, LFO3, RBO)", "**Man** Steps 14-17\n(CR-LBO, RFI, LFO, RF-Ch, LFO)"]], 25, labels="rowhead", caption="Blues — Key Points")),
  sec("nv-fd", "Free Dance Required Elements: Basic, Intermediate, Advanced Novice, Season 2026/27", 2, 26,
    table(["Category", "Basic Novice", "Intermediate Novice", "Advanced Novice"], [
        ["Levels", "Called to maximum Level 1", "Called to maximum Level 2", "Called to maximum Level 3"],
        ["Lifts", "—", "**Maximum 1 Short Lift**\nMaximum 7 seconds\nChoice of Straight line, Curve, Stationary or Rotational lift", "**Maximum 1 Short Lift**\nMaximum 7 seconds\nChoice of Straight line, Curve, Stationary or Rotational lift"],
        ["Dance Spins", "1", "1", "1"],
        [c("", th=True), c("• Dance Spin - Specifications\n• Dance Spin - A spin skated by the Couple together in any hold. To be performed on the spot around a common axis on one foot with or without change(s) of foot by one or both partners", colspan=3)],
        ["Step Sequences", "—", "—", "1 Style B\nCircular or Serpentine, Midline or Diagonal Performed in Prescribed Holds"],
        ["Sequential Twizzles", "1", "1", "1"],
        [c("", th=True), c("• At least two Twizzles for each partner and must NOT be in contact between Twizzles\n• Up to **2** steps between Twizzles (Each push and/or transfer of weight while on two feet between Twizzles is considered as a step)", colspan=3)],
        ["Choreographic Elements", c("**Two (2) Choreographic Elements:**\n• **One (1)** of which must be a **Choreographic Character Step Sequence**\nAnd\n• **One (1) additional chosen from:**\nChoreographic Lift\nChoreographic Sliding Movement\nChoreographic Spinning Movement\nChoreographic Twizzling Movement", colspan=2),
         "**Two (2) Different Choreographic Elements** chosen from:\nChoreographic Character Step Sequence\nChoreographic Lift\nChoreographic Sliding Movement\nChoreographic Spinning Movement\nChoreographic Twizzling Movement\n**The type of Choreographic Element attempted in the Pattern Dance “Paso Doble + Choreographic Element” cannot be repeated in the Free Dance.** A repeated Choreographic Element will receive the * symbol as Element not according to the well-balanced program requirements (*), the element will receive NO value but will NOT receive a deduction."]],
      26, labels="rowhead", cards=False),
    p("**Note: Specifications to Step Sequence Style B, Free Dance:**\n**Not permitted:** Stops, Loops, Retrogression, Hand-in-hand hold with fully-extended arm, Separations of more than 2 arm lengths and/or exceeding 5 seconds\n**The pattern of the Step Sequence (Style B) must maintain the integrity or basic shape of the chosen pattern.**", 26),
    p("**Note:** For Basic Novice and Intermediate Novice (FD) if a Choreographic Character Step Sequence is not performed within the first two Choreographic Elements, the second performed Choreographic Element is identified as not according to the well-balanced program requirements receives a (*) symbol. The Choreographic Character Step Sequence performed as a subsequent Choreographic Element shall not be identified.", 26)),
]})

# Editorial corrections: (slug, pdf page, original, corrected) — already applied in the text above
CORR = [
  ("deductions-symbols", 12, "Identify Elements and its level", "Identify Elements and their level"),
  ("competition-quick-reference", 15, "Discussing marks with anyone except the authorized personal", "Discussing marks with anyone except the authorized personnel"),
  ("competition-quick-reference", 15, "Demostrate flawless ethical conduct", "Demonstrate flawless ethical conduct"),
  ("event-referee", 18, "Deductions may applied solely by the Referee", "Some deductions may be applied solely by the Referee"),
  ("event-referee", 30, "www.isuresults.com/setupverifi cation.pdf", "www.isuresults.com/setupverification.pdf"),
  ("calling-procedures", 10, "Trasitional entry", "Transitional entry"),
  ("calling-procedures", 10, "“Element 3:: Change CuLi leve 4”", "“Element 3: Change CuLi level 4”"),
  ("novice-overview", 21, "2 Key Point are correctly executed (Intermediate Novice Levels 2 and 3)", "2 Key Points are correctly executed"),
  ("novice-overview", 22, "CR-RF03 (digit zero)", "CR-RFO3"),
  ("novice-overview", 24, "Steps 1-6-7 (“6” struck through in the PDF)", "Steps 1-7"),
  ("novice-overview", 24, "struck-through text “or the GOE will be no higher than -1. Reduced in according”", "omitted (deleted by the ISU in this update)"),
]
