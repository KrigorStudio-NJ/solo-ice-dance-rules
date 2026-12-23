# -*- coding: utf-8 -*-
"""The ten set pattern dances of Appendix B (all dances of the 2027 Solo Pattern Dance events that are not Variation Dances):
one page per dance with the redrawn diagram, Key Points, level thresholds and timing.
Owner rule 23 Dec 2026: "Все танцы на сайте должны быть со схемами и описаниями."
Facts: Handbook V2 (12/14/2026) p. 6 (levels, tests, sequences), pp. 20–21 (levels), p. 45 (A-/B-Steps), p. 8 and p. 86 (music, timing),
pp. 47–61 (diagram pages: code, tempo, measures, times, Key Points verbatim, step counts).
Diagrams: assets/diagrams/usfs/<file>.svg, traced from the Handbook rasters (build/diagrams-svg/usfs, build_usfs.py)."""
from dances import D as DANCES
from variations import sec, p, bullets, kv, table, note, BASE, level_rows, level_rows_ru

DX = {x["slug"]: x for x in DANCES}
SAME = "All skaters skate the same steps shown on the diagram"
AB = "A-Steps are the steps marked “Woman’s” or “Follow” on the diagram; B-Steps are those marked “Man’s” or “Lead”."

# slug, name, level, order (1/2), partner page (slug, name), test (p. 6), what is skated (p. 6 + diagram), code (diagram page),
# figures [(file, label)], Key Point groups [(group label, [(steps, [features])])], page
F = [
  ("rhythm-blues", "Rhythm Blues", "Preliminary", 1, ("dutch-waltz", "Dutch Waltz"),
   "No test, or the complete Preliminary Dance tests; not the Bronze Skating Skills test",
   "3 sequences; all skaters skate the same steps", "RPD3",
   [("rhythm-blues", None)], [(None, [("Step 14, XB-RFI", ["correct cross behind"])])], 47),
  ("dutch-waltz", "Dutch Waltz", "Preliminary", 2, ("rhythm-blues", "Rhythm Blues"),
   "No test, or the complete Preliminary Dance tests; not the Bronze Skating Skills test",
   "3 sequences; all skaters skate the same steps", "RPD3",
   [("dutch-waltz", None)], [(None, [("Steps 6–8, RFO, LFI-Pr, RFO", ["correct timing"])])], 48),
  ("swing-dance", "Swing Dance", "Pre-Bronze", 1, ("cha-cha", "Cha Cha"),
   "Complete Preliminary or Pre-Bronze Dance tests; not the Pre-Silver Skating Skills test",
   "1 sequence of A-Steps, evaluated as 2 sections: Section 1 steps 16–30, Section 2 steps 1–15", "RPD1",
   [("swing-dance", None)], [("Section 1", [("Step 22, RBO-SwR", ["correct edges"])]), ("Section 2", [("Step 7, LFO-SwR", ["correct edges"])])], 49),
  ("cha-cha", "Cha Cha", "Pre-Bronze", 2, ("swing-dance", "Swing Dance"),
   "Complete Preliminary or Pre-Bronze Dance tests; not the Pre-Silver Skating Skills test",
   "3 sequences; all skaters skate the same steps", "RPD3",
   [("cha-cha", None)], [(None, [("Steps 8–10, RFO, LFI-Ch, RFI", ["correct timing"])])], 50),
  ("ten-fox", "Ten Fox", "Bronze", 1, ("hickory-hoedown-variation", "Hickory Hoedown Variation"),
   "Complete Pre-Bronze or Bronze Dance tests; not the Silver Skating Skills test",
   "3 sequences, A-Steps in all sequences", "TFx",
   [("ten-fox", None)], [(None, [("Step 8, RFO", ["correct edges"])])], 51),
  ("fourteenstep", "Fourteenstep", "Pre-Silver", 1, ("european-waltz-variation", "European Waltz Variation"),
   "Complete Bronze or Pre-Silver Dance tests",
   "4 sequences, A-Steps in all sequences", "USFO",
   [("fourteenstep", None)], [(None, [("Step 4, LBO SwR", ["correct edges"]), ("Steps 12–13, LFO opCSt, RBO", ["correct edges", "correct turn"])])], 53),
  ("rocker-foxtrot", "Rocker Foxtrot", "Silver", 1, ("tango-variation", "Tango Variation"),
   "Complete Pre-Silver or Silver Dance tests",
   "3 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps, Sequence 3 A-Steps", "RPD3",
   [("rocker-foxtrot", None)],
   [("Sequences 1 and 3 (A-Steps)", [("A-Step 5, LFO SwRk", ["correct edges", "correct turn"]), ("A-Steps 8–10, CR-RFO, LFI-Pr, RFO", ["correct edges", "correct cross roll"])]),
    ("Sequence 2 (B-Steps)", [("B-Steps 5a–5b, LFO, RFO", ["correct edges"]), ("B-Steps 8–10, CR-RFO, LFI-Pr, RFO", ["correct edges", "correct cross roll"])])], 55),
  ("paso-doble", "Paso Doble", "Pre-Gold", 1, ("blues-variation", "Blues Variation"),
   "Complete Silver or Pre-Gold Dance tests",
   "3 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps, Sequence 3 A-Steps", "RPD3",
   [("paso-doble-a", "A-Steps"), ("paso-doble-b", "B-Steps")],
   [("Sequences 1 and 3 (A-Steps)", [("Steps 3–6, RBO, LBI-Ch, RBO, LBI-Ch", ["correct edges"]), ("Step 11, XF-RBIO", ["correct edges"]),
                                      ("Steps 25–27, LFO, CR-RFO, CR-LFO", ["correct edges", "correct cross roll"])]),
    ("Sequence 2 (B-Steps)", [("Steps 3–6, LFO, RFI-Ch, LFO, RFI-Ch", ["correct edges"]), ("Steps 15–17, XB-LFO OpCSt, RBO, LBI", ["correct edges", "correct turn"]),
                              ("Steps 25–27, LFO, CR-RFO, CR-LFO", ["correct edges", "correct cross roll"])])], 57),
  ("viennese-waltz", "Viennese Waltz", "Gold", 1, ("quickstep-variation", "Quickstep Variation"),
   "Complete Pre-Gold or Gold Dance tests",
   "2 sequences: Sequence 1 B-Steps (#24 RFO3 – #25 LBO), Sequence 2 A-Steps", "RPD2",
   [("viennese-waltz-b", "B-Steps (Sequence 1)"), ("viennese-waltz-a", "A-Steps (Sequence 2)")],
   [("Sequence 1 (B-Steps)", [("Step 5, XB-LFIO", ["correct cross behind", "correct edges", "correct change of edge"]), ("Steps 9–10, LFI ClSSt, RBO", ["correct edges", "correct turn"]),
                              ("Steps 16–18, RBO, LBI-Pr, RBO", ["correct edges", "correct timing"])]),
    ("Sequence 2 (A-Steps)", [("Step 5, XF-RBIO", ["correct cross", "correct edges", "correct change of edge"]), ("Steps 10–11, LFO OpCSt, RBO", ["correct edges", "correct turn"]),
                              ("Steps 16–18, LFO, RFI-Pr, LFO", ["correct edges", "correct timing"])])], 59),
  ("silver-samba", "Silver Samba", "International", 1, ("midnight-blues-variation", "Midnight Blues Variation"),
   "Complete Gold or International Dance tests",
   "2 sequences, A-Steps in both sequences", "RPD2",
   [("silver-samba", None)],
   [(None, [("Step 9, LFO-Sw3", ["correct turn", "correct edges", "correct leg swing (with turn)"]), ("Step 29, XF-RBIO", ["correct edges", "correct change of edge", "correct timing"]),
            ("Steps 43–47, RFI, RF-Lff, LF-Rff, RF-Lff, LF-Rff, RF-Lff-Qlf", ["correct timing"])])], 61),
]
SLUGS = [f[0] for f in F]
PRE = {"rhythm-blues": "frb", "dutch-waltz": "fdw", "swing-dance": "fsw", "cha-cha": "fcc", "ten-fox": "ftf", "fourteenstep": "ffs",
       "rocker-foxtrot": "frf", "paso-doble": "fpd", "viennese-waltz": "fvw", "silver-samba": "fss"}
ORD = {1: "1st", 2: "2nd"}

def _same_steps(skate): return "same steps" in skate
def _kp_rows(groups, feat=lambda f: f, grp=lambda g: g):
    rows, multi = [], any(g for g, _ in groups)
    for g, kps in groups:
        for i, (st, fs) in enumerate(kps):
            r = ["Key Point %d" % (i + 1), st, ", ".join(feat(f) for f in fs)]
            rows.append([grp(g)] + r if multi else r)
    return rows, multi

def page(f):
    slug, name, lvl, order, (pslug, pname), test, skate, code, figs, groups, pg = f
    x = DX[slug]; pre = PRE[slug]
    sw = slug == "swing-dance"
    glance = [
        ("Event", "%s Solo Pattern Dance — the %s dance of the level. Results of both dances are combined. (p. 6)" % (lvl, ORD[order])),
        ("Who can enter", "%s. (p. 6)" % test),
        ("What is skated", skate + ". (pp. 6, %d)" % pg),
        ("Tempo", x["bpm"] + " beats per minute (p. %d)" % pg),
        ("Measures per sequence", x["meas"] + " (p. %d)" % pg),
        ("Sequence time", "minimum %s · maximum %s (%s)" % (x["tmin"], x["tmax"], "pp. 59, 99" if slug == "viennese-waltz" else "p. %d" % pg)),
        ("Maximum skating time", x["overall"] + " — the maximum overall time on the diagram (pp. 8, %d)" % pg),
        ("Maximum level", "Level %d (pp. 6, 21)" % x["maxlv"]),
        ("Dance code", code + " (p. %d)" % pg),
    ]
    secs = [sec(pre + "-glance", "At a glance", pg, kv(glance, pg))]
    blocks = []
    for file, label in figs:
        what = "%s (%s)" % (name, label) if label else name
        blocks.append({"k": "figure", "src": "assets/diagrams/usfs/%s.svg" % file, "page": pg,
                       "alt": "%s pattern dance diagram from the 2027 USFS Solo Dance Series Handbook" % what,
                       "caption": "%s — pattern diagram from p. %d of the 2027 Solo Dance Series Handbook (V2), redrawn as SVG by Krigor Studio. The PDF always prevails. (p. %d)" % (what, pg, pg)})
    if _same_steps(skate):
        blocks.append(note("Solo Series Steps: %s; start where the diagram says “start or repeat”. (pp. 6, %d)" % (SAME, pg), None))
    else:
        blocks.append(note("Solo Series Steps for this event: %s. %s (pp. 6, 45, %d)" % (skate, AB, pg), None))
    secs.append(sec(pre + "-diagram", "Diagram", pg, *blocks))
    rows, multi = _kp_rows(groups)
    head = (["Part"] if multi else []) + ["Key Point", "Steps", "Features"]
    lv = level_rows(x, x["maxlv"])
    secs.append(sec(pre + "-kp", "Key Points and levels", pg,
        table(head, rows, pg, caption="Key Points of the %s, as on the diagram page" % name),
        table(["Part", "Steps", "No. of steps", "Base (50%)", "75%", "90%"], [[a, b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], pg,
              caption="Steps needed for each level threshold"),
        table(["Level", "Requirement", "Steps needed"], lv, 21,
              caption="How the level is called (up to Level %d)%s" % (x["maxlv"], " — for each section" if sw else "")),
        bullets(["A Key Point counts only when it is called **Yes**: all features met and every edge held for the required beats. (p. 20)",
                 "Interruption: −1 level for one measure or less (“<”), −2 levels for more (“<<”). (pp. 20, 46)"], 20)))
    secs.append(sec(pre + "-music", "Music and timing", 8,
        bullets(["Skater’s Choice music at %s beats per minute, in the style of the dance. (pp. 8, %d)" % (x["bpm"], pg),
                 "The Referee times one sequence from beat one to beat one of the next measure: %s – %s. (pp. 86, %s)" % (x["tmin"], x["tmax"], "59, 99" if slug == "viennese-waltz" else pg),
                 "Skating time is measured from the first movement to the final stop: at most %s. (pp. 8, %d)" % (x["overall"], pg)], 8),
        note("Check your track in the [link:%s/music-calculator#dance-%s|music tempo calculator] — %s is preselected." % (BASE, slug, name), None)))
    other = "2nd" if order == 1 else "1st"
    secs.append(sec(pre + "-more", "The other dance of the level", 6,
        note("The %s dance of %s is [link:%s/%s|%s]. All 29 dances with their timing: [link:%s/pattern-dances|pattern dance catalog]. Step codes (SwR, Pr, Ch, OpCSt …): [link:%s/glossary|glossary]."
             % (other, lvl, BASE, pslug, pname, BASE, BASE), None)))
    if x.get("note"): secs[1]["blocks"].append(note(x["note"] + " (p. %d)" % pg, pg, kind="warn"))
    return {"slug": slug, "title": "%s — %s %s dance, 2027 Solo Dance Series" % (name, lvl, ORD[order]), "short": name,
            "lead": "The %s %s dance of the 2027 USFS Solo Dance Series on one page: the %s diagram, what is skated, Key Points, the steps needed for each level and the music timing." % (lvl, ORD[order], name),
            "pages": (pg, pg), "sections": secs}

PAGES = [page(f) for f in F]

# ---------------------------------------------------------------- Russian (same block structure)
FEAT_RU = {"correct cross behind": "правильное скрещение сзади (cross behind)", "correct timing": "правильный тайминг", "correct edges": "правильные рёбра",
           "correct turn": "правильный поворот", "correct cross roll": "правильный cross roll", "correct change of edge": "правильная смена ребра",
           "correct cross": "правильное скрещение", "correct leg swing (with turn)": "правильный мах свободной ногой (с поворотом)"}
GRP_RU = {"Section 1": "Секция 1", "Section 2": "Секция 2", "Sequences 1 and 3 (A-Steps)": "Посл. 1 и 3 (A-Steps)", "Sequence 2 (B-Steps)": "Посл. 2 (B-Steps)",
          "Sequence 1 (B-Steps)": "Посл. 1 (B-Steps)", "Sequence 2 (A-Steps)": "Посл. 2 (A-Steps)", None: None}
TEST_RU = {
  "Preliminary": "Без теста или сдан полный тест Preliminary Dance; не сдан тест Skating Skills Bronze",
  "Pre-Bronze": "Сдан полный тест Preliminary или Pre-Bronze Dance; не сдан тест Skating Skills Pre-Silver",
  "Bronze": "Сдан полный тест Pre-Bronze или Bronze Dance; не сдан тест Skating Skills Silver",
  "Pre-Silver": "Сдан полный тест Bronze или Pre-Silver Dance", "Silver": "Сдан полный тест Pre-Silver или Silver Dance",
  "Pre-Gold": "Сдан полный тест Silver или Pre-Gold Dance", "Gold": "Сдан полный тест Pre-Gold или Gold Dance",
  "International": "Сдан полный тест Gold или International Dance"}
SKATE_RU = {
  "3 sequences; all skaters skate the same steps": "3 последовательности; все фигуристы катают одни и те же шаги",
  "1 sequence of A-Steps, evaluated as 2 sections: Section 1 steps 16–30, Section 2 steps 1–15": "1 последовательность A-Steps, оценивается как 2 секции: секция 1 — шаги 16–30, секция 2 — шаги 1–15",
  "3 sequences, A-Steps in all sequences": "3 последовательности, во всех — A-Steps", "4 sequences, A-Steps in all sequences": "4 последовательности, во всех — A-Steps",
  "3 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps, Sequence 3 A-Steps": "3 последовательности: 1-я — A-Steps, 2-я — B-Steps, 3-я — A-Steps",
  "2 sequences: Sequence 1 B-Steps (#24 RFO3 – #25 LBO), Sequence 2 A-Steps": "2 последовательности: 1-я — B-Steps (#24 RFO3 – #25 LBO), 2-я — A-Steps",
  "2 sequences, A-Steps in both sequences": "2 последовательности, в обеих — A-Steps"}
FIGL_RU = {"A-Steps": "A-Steps", "B-Steps": "B-Steps", "B-Steps (Sequence 1)": "B-Steps, последовательность 1", "A-Steps (Sequence 2)": "A-Steps, последовательность 2"}
ORD_RU = {1: "первый", 2: "второй"}
PART_RU = {"Sequence": "Последовательность", "Section 1": "Секция 1", "Section 2": "Секция 2"}
VW_NOTE_RU = "На схеме максимальное время последовательности — 0:35.7; в timing chart (p. 99) — 0:23.4, здесь используется оно."

def page_ru(f):
    slug, name, lvl, order, (pslug, pname), _t, skate, code, figs, groups, pg = f
    x = DX[slug]; pre = PRE[slug]; sw = slug == "swing-dance"
    glance = [
        ("Вид", "Solo Pattern Dance уровня %s — %s танец уровня. Результаты обоих танцев суммируются. (p. 6)" % (lvl, ORD_RU[order])),
        ("Кто может участвовать", "%s. (p. 6)" % TEST_RU[lvl]),
        ("Что катают", SKATE_RU[skate] + ". (pp. 6, %d)" % pg),
        ("Темп", x["bpm"] + " ударов в минуту (p. %d)" % pg),
        ("Тактов в последовательности", x["meas"].replace("of 4 beats", "по 4 доли").replace("of 6 beats", "по 6 долей") + " (p. %d)" % pg),
        ("Время последовательности", "минимум %s · максимум %s (%s)" % (x["tmin"], x["tmax"], "pp. 59, 99" if slug == "viennese-waltz" else "p. %d" % pg)),
        ("Максимальное время катания", x["overall"] + " — максимальное общее время на схеме (pp. 8, %d)" % pg),
        ("Максимальный уровень", "Level %d (pp. 6, 21)" % x["maxlv"]),
        ("Код танца", code + " (p. %d)" % pg),
    ]
    secs = [sec(pre + "-glance", "Коротко", pg, kv(glance, pg))]
    blocks = []
    for file, label in figs:
        what = "%s (%s)" % (name, FIGL_RU[label]) if label else name
        blocks.append({"k": "figure", "src": "assets/diagrams/usfs/%s.svg" % file, "page": pg,
                       "alt": "Схема pattern dance %s из 2027 USFS Solo Dance Series Handbook" % what,
                       "caption": "%s — схема с p. %d 2027 Solo Dance Series Handbook (V2), перерисована в SVG Krigor Studio. Приоритет всегда у PDF. (p. %d)" % (what, pg, pg)})
    if _same_steps(skate):
        blocks.append(note("Solo Series Steps: все фигуристы катают одни и те же шаги по схеме; старт — там, где на схеме «start or repeat». (pp. 6, %d)" % pg, None))
    else:
        blocks.append(note("Solo Series Steps для этого вида: %s. A-Steps — шаги, отмеченные на схеме как «Woman’s» или «Follow»; B-Steps — «Man’s» или «Lead». (pp. 6, 45, %d)" % (SKATE_RU[skate], pg), None))
    secs.append(sec(pre + "-diagram", "Схема", pg, *blocks))
    rows, multi = _kp_rows(groups, feat=lambda s: FEAT_RU[s], grp=lambda g: GRP_RU[g])
    rows = [[c.replace("Steps ", "Шаги ").replace("Step ", "Шаг ") if c.startswith(("Step", "A-Step", "B-Step")) else c for c in r] for r in rows]
    head = (["Часть"] if multi else []) + ["Key Point", "Шаги", "Что проверяют"]
    secs.append(sec(pre + "-kp", "Key Points и уровни", pg,
        table(head, rows, pg, caption="Key Points танца %s — как на странице схемы" % name),
        table(["Часть", "Шаги", "Всего шагов", "Base (50%)", "75%", "90%"], [[PART_RU[a], b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], pg,
              caption="Сколько шагов нужно для каждого порога"),
        table(["Уровень", "Требование", "Нужно шагов"], level_rows_ru(x, x["maxlv"]), 21,
              caption="Как определяется уровень (до Level %d)%s" % (x["maxlv"], " — для каждой секции" if sw else "")),
        bullets(["Key Point засчитывается, только если он отмечен **Yes**: все признаки выполнены и каждое ребро удержано нужное число долей. (p. 20)",
                 "Срыв (interruption): −1 уровень за срыв не длиннее такта («<»), −2 уровня — длиннее («<<»). (pp. 20, 46)"], 20)))
    secs.append(sec(pre + "-music", "Музыка и время", 8,
        bullets(["Музыка Skater’s Choice в темпе %s ударов в минуту и в стиле танца. (pp. 8, %d)" % (x["bpm"], pg),
                 "Рефери засекает одну последовательность от первой доли до первой доли следующего такта: %s – %s. (pp. 86, %s)" % (x["tmin"], x["tmax"], "59, 99" if slug == "viennese-waltz" else pg),
                 "Время катания — от первого движения до финальной остановки: не больше %s. (pp. 8, %d)" % (x["overall"], pg)], 8),
        note("Проверьте трек в [link:%s/music-calculator#dance-%s|калькуляторе темпа музыки] — %s уже выбран." % (BASE, slug, name), None)))
    other = "Второй" if order == 1 else "Первый"
    secs.append(sec(pre + "-more", "Другой танец уровня", 6,
        note("%s танец уровня %s — [link:%s/%s|%s]. Все 29 танцев с таймингом — в [link:%s/pattern-dances|каталоге pattern dances]. Коды шагов (SwR, Pr, Ch, OpCSt …) — в [link:%s/glossary|глоссарии]."
             % (other, lvl, BASE, pslug, pname, BASE, BASE), None)))
    if x.get("note"): secs[1]["blocks"].append(note(VW_NOTE_RU + " (p. %d)" % pg, pg, kind="warn"))
    return {"title": "%s — %s танец уровня %s, 2027 Solo Dance Series" % (name, ORD_RU[order], lvl),
            "lead": "%s танец уровня %s в 2027 USFS Solo Dance Series на одной странице: схема %s, что катают, Key Points, сколько шагов нужно для каждого уровня и тайминг музыки." % (ORD_RU[order].capitalize(), lvl, name),
            "sections": secs}

PAGES_RU = {f[0]: page_ru(f) for f in F}

# FAQ (3 questions per dance, same facts as the page)
def faq_en(f):
    slug, name, lvl, order, _, _, skate, _, _, groups, pg = f; x = DX[slug]
    kps = "; ".join(("%s: " % g if g else "") + ", ".join("%s (%s)" % (s, ", ".join(fs)) for s, fs in k) for g, k in groups)
    return [("What is skated in the %s at the 2027 Solo Dance Series?" % name,
             "%s. It is the %s dance of the %s Solo Pattern Dance event. (pp. 6, %d)" % (skate[0].upper() + skate[1:], ORD[order], lvl, pg)),
            ("What are the Key Points of the %s?" % name, "%s. Maximum level: Level %d. (pp. 6, %d)" % (kps, x["maxlv"], pg)),
            ("What tempo and timing does the %s have?" % name,
             "%s beats per minute; one sequence takes %s – %s; the maximum skating time is %s. (p. %d)" % (x["bpm"], x["tmin"], x["tmax"], x["overall"], pg))]
def faq_ru(f):
    slug, name, lvl, order, _, _, skate, _, _, groups, pg = f; x = DX[slug]
    kps = "; ".join(("%s: " % GRP_RU[g] if g else "") + ", ".join("%s (%s)" % (s.replace("Steps ", "шаги ").replace("Step ", "шаг "), ", ".join(FEAT_RU[a] for a in fs)) for s, fs in k) for g, k in groups)
    return [("Что катают в %s на 2027 Solo Dance Series?" % name,
             "%s. Это %s танец вида Solo Pattern Dance уровня %s. (pp. 6, %d)" % (SKATE_RU[skate], ORD_RU[order], lvl, pg)),
            ("Какие Key Points у %s?" % name, "%s. Максимальный уровень — Level %d. (pp. 6, %d)" % (kps[0].upper() + kps[1:], x["maxlv"], pg)),
            ("Какой темп и тайминг у %s?" % name,
             "%s ударов в минуту; одна последовательность — %s – %s; максимальное время катания — %s. (p. %d)" % (x["bpm"], x["tmin"], x["tmax"], x["overall"], pg))]
FAQ = {f[0]: faq_en(f) for f in F}
FAQ_RU = {f[0]: faq_ru(f) for f in F}
