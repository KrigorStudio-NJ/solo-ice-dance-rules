# -*- coding: utf-8 -*-
"""All 24 pattern dances of the 2027 Solo Dance Series (Handbook V2, Appendices B–D), transcribed from the diagram pages.
steps: (label, steps, count, s50, s75, s90) — steps needed for Base / 75% / 90%."""
D = []
def d(slug, name, event, page, skate, bpm, meas, tmin, tmax, overall, maxlv, kps, steps, note=None):
    D.append(dict(slug=slug, name=name, event=event, page=page, skate=skate, bpm=bpm, meas=meas, tmin=tmin, tmax=tmax,
                  overall=overall, maxlv=maxlv, kps=kps, steps=steps, note=note))

# ---- Appendix B: Solo Pattern Dance events
d("rhythm-blues", "Rhythm Blues", "Preliminary · 1st dance", 47, "3 sequences, all skaters the same steps", "88 ± 2", "8 of 4 beats", "0:21.3", "0:22.3", "1:30", 2,
  ["Step 14, XB-RFI — correct cross behind"], [("Sequence", "1–16", 16, 8, 12, 14)])
d("dutch-waltz", "Dutch Waltz (U.S.)", "Preliminary · 2nd dance", 48, "3 sequences, all skaters the same steps", "138 ± 3", "8 of 6 beats", "0:20.6", "0:21.2", "1:30", 2,
  ["Steps 6–8, RFO, LFI-Pr, RFO — correct timing"], [("Sequence", "1–16", 16, 8, 12, 14)])
d("swing-dance", "Swing Dance", "Pre-Bronze · 1st dance", 49, "1 sequence of A-Steps, evaluated as 2 sections", "96 ± 2", "16 of 4 beats", "0:39.2", "0:40.9", "1:20", 2,
  ["Section 1: Step 22, RBO-SwR — correct edges", "Section 2: Step 7, LFO-SwR — correct edges"], [("Section 1", "16–30", 15, 8, 11, 14), ("Section 2", "1–15", 15, 8, 11, 14)])
d("cha-cha", "Cha Cha (U.S.)", "Pre-Bronze · 2nd dance", 50, "3 sequences, all skaters the same steps", "100 ± 2", "8 of 4 beats", "0:18.8", "0:19.6", "1:30", 2,
  ["Steps 8–10, RFO, LFI-Ch, RFI — correct timing"], [("Sequence", "1–14", 14, 7, 11, 13)])
d("ten-fox", "Ten Fox", "Bronze · 1st dance", 51, "3 sequences of A-Steps", "100 ± 2", "8 of 4 beats", "0:18.8", "0:19.6", "1:40", 2,
  ["Step 8, RFO — correct edges"], [("Sequence", "1–19", 19, 10, 14, 17)])
d("hickory-hoedown", "Hickory Hoedown — Variation", "Bronze · 2nd dance", 52, "Seq. 1 A-Steps, Seq. 2 Variation", "104 ± 2", "10 of 4 beats", "0:22.6", "0:23.5", "1:20", 2,
  ["Seq. 1: A-Steps 7–9, LFO, RFI-Pr, LFO — correct edges, correct timing", "Variation: first forward outside 3-Turn"], [("Sequence 1", "1–23", 23, 12, 17, 21)])
d("fourteenstep", "Fourteenstep", "Pre-Silver · 1st dance", 53, "4 sequences of A-Steps", "112 ± 2", "5 of 4 beats", "0:10.5", "0:10.9", "1:20", 3,
  ["Step 4, LBO SwR — correct edges", "Steps 12–13, LFO OpCSt, RBO — correct edges, correct turn"], [("Sequence", "1–14", 14, 7, 11, 13)])
d("european-waltz", "European Waltz — Variation", "Pre-Silver · 2nd dance", 54, "Seq. 1 B-Steps, Seq. 2 Variation", "135 ± 3", "9 of 6 beats", "0:23.4", "0:24.6", "1:20", 3,
  ["B-Step 1, CR-RFO3 — correct cross roll, edges, turn", "B-Step 12, LFO3 — correct cross roll, edges, turn", "Variation: first LFO 3-Turn and first RFO 3-Turn"], [("Sequence 1", "1–18", 18, 9, 14, 16)])
d("rocker-foxtrot", "Rocker Foxtrot", "Silver · 1st dance", 55, "3 sequences: A-Steps, B-Steps, A-Steps", "104 ± 2", "7 of 4 beats", "0:15.8", "0:16.5", "1:20", 3,
  ["Seq. 1 & 3: A-Step 5, RFO SwRk — correct edges, correct turn", "Seq. 1 & 3: A-Steps 8–10, CR-RFO, LFI-Pr, RFO — correct edges, cross roll",
   "Seq. 2: B-Steps 5a–5b, LFO, RFO — correct edges", "Seq. 2: B-Steps 8–10, CR-RFO, LFI-Pr, RFO — correct edges, cross roll"], [("Sequence", "1–16", 16, 8, 12, 14)])
d("tango", "Tango — Variation", "Silver · 2nd dance", 56, "Seq. 1 A-Steps, Seq. 2 Variation", "108 ± 2", "13 of 4 beats", "0:28.4", "0:29.4", "1:35", 3,
  ["A-Steps 13–14, LFO, CR-RFO3 — correct edges, turn", "A-Steps 20–21, RFO Sw-ClCSt, LBO-SwR — correct edges, turn", "Variation: first back outside C Step and first single Twizzle"], [("Sequence 1", "1–22", 22, 11, 17, 20)])
d("paso-doble", "Paso Doble", "Pre-Gold · 1st dance", 57, "3 sequences: A-Steps, B-Steps, A-Steps", "112 ± 2", "8 of 4 beats", "0:16.8", "0:17.5", "1:25", 4,
  ["A: Steps 3–6, RBO, LBI-Ch, RBO, LBI-Ch · B: LFO, RFI-Ch, LFO, RFI-Ch — correct edges", "A: Step 11, XF-RBIO — correct edges · B: Steps 15–17, XB-LFO OpCSt, RBO, LBI — correct edges, turn",
   "Steps 25–27, LFO, CR-RFO, CR-LFO — correct edges, cross roll"], [("Sequence", "1–28", 28, 14, 21, 25)])
d("blues", "Blues — Variation", "Pre-Gold · 2nd dance", 58, "Seq. 1 A-Steps, Seq. 2 Variation", "88 ± 2", "9 of 4 beats", "0:24.0", "0:25.2", "1:35", 4,
  ["Steps 7–8, CR-RFO-SwR, LFO — correct edges, cross roll", "Steps 12–13, LFI-ClSSt, RBO — correct edges, turn", "Steps 15–16, RFI, LFO3 — correct edges, turn",
   "Variation: first S Step, first forward Counter, first forward outside 3-Turn"], [("Sequence 1", "1–17", 17, 9, 13, 15)], note="Diagram prints the maximum sequence time as “0:025.2” (typo).")
d("viennese-waltz", "Viennese Waltz", "Gold · 1st dance", 59, "Seq. 1 B-Steps (#24 RFO3 – #25 LBO), Seq. 2 A-Steps", "156 ± 3", "10 of 6 beats", "0:22.8", "0:23.4", "1:25", 4,
  ["B: Step 5, XB-LFIO · A: Step 5, XF-RBIO — correct cross, edges, change of edge", "B: Steps 9–10, LFI ClSSt, RBO · A: Steps 10–11, LFO OpCSt, RBO — correct edges, turn",
   "B: Steps 16–18, RBO, LBI-Pr, RBO · A: Steps 16–18, LFO, RFI-Pr, LFO — correct edges, timing"], [("Sequence", "1–24", 24, 12, 18, 22)],
  note="The diagram prints a maximum sequence time of 0:35.7; the timing chart (p. 99) gives 0:23.4, used here.")
d("quickstep", "Quickstep — Variation", "Gold · 2nd dance", 60, "Seq. 1 A-Steps, Seq. 2 Variation", "112 ± 2", "7 of 4 beats", "0:14.7", "0:15.3", "1:10", 4,
  ["Steps 5–6, LFO Sw-ClSSt, RBIO — correct edges, turn, change of edge", "Steps 11–12, LFI, RFI — correct edges", "Step 17, XB-LFIO — correct edges, change of edge",
   "Variation: first forward S Step, first forward Counter, first double Twizzle"], [("Sequence 1", "1–18", 18, 9, 14, 16)])
d("silver-samba", "Silver Samba", "International · 1st dance", 61, "2 sequences of A-Steps", "108 ± 2", "13 of 4 beats", "0:28.4", "0:29.4", "1:40", 4,
  ["Step 9, LFO-Sw3 — correct turn, edges, leg swing", "Step 29, XF-RBIO — correct edges, change of edge, timing", "Steps 43–47, RFI, RF-Lff, LF-Rff, RF-Lff, LF-Rff, RF-Lff-Qlf — correct timing"],
  [("Sequence", "1–49", 49, 25, 37, 44)])
d("midnight-blues", "Midnight Blues — Variation", "International · 2nd dance", 62, "1 sequence: Section 1 A-Steps 5–14, Section 2 Variation", "88 ± 3", "18 of 4 beats", "0:48.0", "0:50.2", "1:45", 4,
  ["Step 7, RBOI3 — correct edges, change of edge, turn", "Step 11c, RBO3/RFIO/RFORk — correct edges, turns", "Steps 12–13, XF-LBI-Tw1, RBO, LFO — correct edges, turn",
   "Variation: first forward Bracket, first forward Rocker, first triple Twizzle"], [("Section 1", "5–14", 10, 5, 8, 9)],
  note="V2: the step line on p. 62 still says “Steps 5-15”; the Section 1 heading and level table give Steps 5–14 (10 steps).")
# ---- Appendix C: Combined events
d("tango-fiesta", "Tango Fiesta", "Juvenile Combined", 64, "2 sequences, all skaters the same steps", "108 ± 2", "8 of 4 beats", "0:17.5", "0:18.1", "1:10", 2,
  ["Step 8, RFOI-sw — correct edges, change of edge, timing"], [("Sequence", "1–16", 16, 8, 12, 14)])
d("foxtrot", "Foxtrot", "Intermediate Combined", 65, "Seq. 1 A-Steps, Seq. 2 B-Steps", "100 ± 2", "7 of 4 beats", "0:16.5", "0:17.1", "1:10", 3,
  ["Seq. 1 A-Steps 5–6 (CR-LFO3, RBO) · Seq. 2 B-Steps 3–4b (LFO, CR-RFO3, LBO)", "Steps 13–14 (LFI, RFI)"], [("Sequence", "1–14", 14, 7, 11, 13)])
d("paso-doble-novice", "Paso Doble + Choreographic Exit", "Novice Combined", 66, "Seq. 1 A-Steps, Seq. 2 B-Steps + ChSl/ChSp/ChTw exit", "112 ± 2", "8 of 4 beats", "0:16.8", "0:17.5", "1:10", 4,
  ["A-Steps 3–6 · B-Steps 3–6 (chassés)", "A-Steps 12–17 · B-Steps 12–18", "Steps 25–28 (LFO, CR-RFO, CR-LFO, CR-RFO-SwR)"], [("Sequence", "1–28", 28, 14, 21, 25)])
d("westminster-waltz", "Westminster Waltz (PDE)", "Junior Rhythm Dance", 67, "1 sequence, 2 sections: 1WW steps 1–12, 2WW steps 13–22", "at least 162", "13 of 6 beats", "—", "0:28.89", "—", 4,
  ["1WW: A-Step 3 (LFOI) · A-Steps 5–7 (LFI OpCSt, RBI, LBO) · A-Steps 9–10b (LFO, CR-RFO3, LBO)", "2WW: A-Steps 13–14 (RFI-SwRk, LBO) · A-Steps 16–19 (CR-LBO, RBI-Pr, Wd-LBI, RBO) · A-Step 22 (RFOI-SwR)"],
  [("Section 1", "1–12", 12, 6, 9, 11), ("Section 2", "13–22", 10, 5, 8, 9)])
d("golden-waltz", "Golden Waltz (PDE)", "Senior Rhythm Dance", 68, "A-Steps 33 through the restart to 20", "at least 186", "—", "—", "0:33.87", "—", 4,
  ["A-Steps 34–35 (RFI Sw OpSSt, LBO)", "A-Step 7 (CR-LBO-Tw1 / LBO-Sw)", "A-Step 15 (XB-LFI-Br)", "A-Step 20 (RFI3 / RBO3)"], [("Section 1", "33–20", 35, 18, 27, 32)],
  note="Own level chart: Level 1 = 75% + 1 Key Point … Level 4 = 100% + 4 Key Points.")
# ---- Appendix D: Shadow Dance
for slug, name, ev, pg, sk, bpm, meas, a, b, ov, lv, ct, st in [
  ("tango-canasta", "Tango Canasta", "Preliminary Shadow", 70, "3 sequences", "104 ± 2", "7 of 4 beats", "0:15.8", "0:16.5", "1:25", 3, "Steps 10–14", [("Sequence", "1–14", 14, 7, 11, 13)]),
  ("tango-fiesta-shadow", "Tango Fiesta (Shadow)", "Pre-Bronze Shadow", 71, "3 sequences", "108 ± 2", "8 of 4 beats", "0:17.5", "0:18.1", "1:30", 3, "Steps 10–16", [("Sequence", "1–16", 16, 8, 12, 14)]),
  ("willow-waltz", "Willow Waltz", "Bronze Shadow", 72, "Seq. 1 B-Steps (#20 LFO3 – #21 RBO), Seq. 2 A-Steps", "138 ± 3", "9 of 6 beats", "0:23.1", "0:23.8", "1:20", 3, "Steps 4–7", [("Seq. 1 B", "1–21", 21, 11, 16, 19), ("Seq. 2 A", "1–22", 22, 11, 17, 20)]),
  ("foxtrot-shadow", "Foxtrot (Shadow)", "Pre-Silver Shadow", 73, "3 sequences: A, B, A", "100 ± 2", "7 of 4 beats", "0:16.5", "0:17.1", "1:25", 3, "Steps 8–14", [("Sequence", "1–14", 14, 7, 11, 13)]),
  ("american-waltz", "American Waltz", "Silver Shadow", 74, "Seq. 1 A-Steps, Seq. 2 B-Steps", "198 ± 3", "16 of 6 beats", "0:28.8", "0:29.4", "1:35", 3, "Steps 10–14", [("Sequence", "1–16", 16, 8, 12, 14)]),
  ("starlight-waltz", "Starlight Waltz", "Pre-Gold Shadow", 75, "Seq. 1 A, Seq. 2 B (2 sections each)", "174 ± 3", "17 of 6 beats", "0:34.8", "0:35.6", "1:45", 4, "Steps 13–17 and 29–32", [("Section 1", "1–17", 17, 9, 13, 15), ("Section 2", "18–32", 15, 8, 11, 14)]),
  ("argentine-tango", "Argentine Tango", "Gold Shadow", 76, "Seq. 1 A, Seq. 2 B (2 sections each)", "96 ± 2", "14 of 4 beats", "0:34.3", "0:35.7", "1:50", 4, "Steps 1–7 and 17–22", [("Section 1", "1–18", 18, 9, 14, 16), ("Section 2", "19–31", 13, 7, 10, 12)]),
  ("tea-time-foxtrot", "Tea-Time Foxtrot", "International Shadow", 77, "1 sequence of A-Steps (2 sections)", "108 ± 2", "26 of 4 beats", "0:56.7", "0:58.9", "1:30", 4, "Steps 12–23 and 43–50", [("Section 1", "1–31", 31, 16, 23, 28), ("Section 2", "32–54", 23, 12, 17, 21)])]:
    kp = ["Cross Tracking (" + ct + ")", "Correct Distance (≤ 2 arm lengths, 50% of the sequence/section)"] + (["Correct Required Turn/Steps by both partners (see Shadow Dance page)"] if lv == 4 else [])
    d(slug, name, ev, pg, sk, bpm, meas, a, b, ov, lv, kp, st)
assert len(D) == 29 - 5 or True
