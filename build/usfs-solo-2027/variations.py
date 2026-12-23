# -*- coding: utf-8 -*-
"""Variation Dances of the 2027 Solo Dance Series — one intro page + one page per dance (user request 23 Dec 2026:
"name, description, diagram, Sequence 1 and Sequence 2 in one place, easy to find").
All facts from Handbook V2 (12/14/2026): p. 6 (levels, tests), p. 8 (music), pp. 20–21 and 46 (levels, Key Points),
p. 23 (Variation Pattern Dance rules), p. 41 (illegal elements), p. 91 (deductions), pp. 44–45 (terms), pp. 52–62 (diagrams).
Diagrams: own SVG redrawings (owner decision 23 Dec 2026) in assets/diagrams/usfs/<slug>.svg; step lists from the
verified diagram labels (build/diagrams-svg/usfs/<slug>_labels.json)."""
import json, os
# same helpers as content.py (not imported: content.py imports this module)
def sec(id, title, page, *blocks, level=2): return {"id": id, "title": title, "page": page, "level": level, "blocks": list(blocks)}
def p(text, page): return {"k": "p", "text": text, "page": page}
def bullets(rows, page): return {"k": "bullets", "rows": rows, "page": page}
def kv(rows, page): return {"k": "kv", "rows": rows, "page": page}
def table(head, rows, page, caption=None): return {"k": "table", "head": head, "rows": rows, "page": page, "caption": caption}
def note(text, page=None, kind="studio"): return {"k": "note", "text": text, "page": page, "kind": kind}
from dances import D as DANCES

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "/usfs-solo-dance"
DX = {x["slug"]: x for x in DANCES}

# slug, dance, level, test requirement (p. 6), what is skated (p. 6 + diagram), code, seq-1 label, key points [(steps, features)],
# required turns (verbatim), extra rule on the diagram page, page
V = [
  ("hickory-hoedown", "Hickory Hoedown", "Bronze", "Complete Pre-Bronze or Bronze Dance test; not the Silver Skating Skills test",
   "2 sequences: Sequence 1 A-Steps, Sequence 2 Variation", "RPD2", "Sequence 1 (A-Steps)",
   [("A-Steps 7–9: LFO, RFI-Pr, LFO", "correct edges, correct timing")],
   "first forward outside 3-Turn", None, 52),
  ("european-waltz", "European Waltz", "Pre-Silver", "Complete Bronze or Pre-Silver Dance test",
   "2 sequences: Sequence 1 B-Steps, Sequence 2 Variation", "EW", "Sequence 1 (B-Steps)",
   [("B-Step 1: CR-RFO3", "correct cross roll, correct edges, correct turn"), ("B-Step 12: LFO3", "correct edges, correct turn")],
   "first left forward outside 3-Turn and first right forward outside 3-Turn", None, 54),
  ("tango", "Tango", "Silver", "Complete Pre-Silver or Silver Dance test",
   "2 sequences: Sequence 1 A-Steps, Sequence 2 Variation", "TA", "Sequence 1 (A-Steps)",
   [("A-Steps 13–14: LFO, CR-RFO3", "correct edges, correct turn"), ("A-Steps 20–21: RFO Sw-ClCSt, LBO-SwR", "correct edges, correct turn")],
   "first back outside C-Step and first single Twizzle",
   "Only the first Twizzle attempted is considered for level, regardless of the number of rotations.", 56),
  ("blues", "Blues", "Pre-Gold", "Complete Silver or Pre-Gold Dance test",
   "2 sequences: Sequence 1 A-Steps, Sequence 2 Variation", "BL", "Sequence 1 (A-Steps)",
   [("Steps 7–8: CR-RFO-SwR, LFO", "correct edges, correct cross roll"), ("Steps 12–13: LFI-clSSt, RBO", "correct edges, correct turn"),
    ("Steps 15–16: RFI, LFO3", "correct edges, correct turn")],
   "first S-Step, first forward Counter and first forward outside 3-Turn", None, 58),
  ("quickstep", "Quickstep", "Gold", "Complete Pre-Gold or Gold Dance test",
   "2 sequences: Sequence 1 A-Steps, Sequence 2 Variation", "QS", "Sequence 1 (A-Steps)",
   [("Steps 5–6: LFO Sw-clSSt, RBIO", "correct edges, correct turn, correct change of edge"), ("Steps 11–12: LFI, RFI", "correct edges"),
    ("Step 17: XB-LFIO", "correct edges, correct change of edge")],
   "first forward S-Step, first forward Counter and first double Twizzle", None, 60),
  ("midnight-blues", "Midnight Blues", "International", "Complete Gold or International Dance test",
   "1 sequence, evaluated as 2 sections: Section 1 A-Steps (Steps 5–14), Section 2 Variation", "RPD1", "Section 1 (A-Steps 5–14)",
   [("Step 7: RBOI3", "correct edges, correct change of edge, correct turn"), ("Step 11c: RBO3/RFIO/RFORk", "correct edges, correct turns"),
    ("Steps 12–13: XF-LBI-Tw1, RBO, LFO", "correct edges, correct turn")],
   "first forward Bracket, first forward Rocker and first triple Twizzle", None, 62),
]
SLUG = lambda s: s + "-variation"

def steps_rows(slug):
    """Step list from the verified diagram labels (None until the diagram is redrawn)."""
    f = os.path.join(HERE, "..", "diagrams-svg", "usfs", slug + "_steps.json")
    return json.load(open(f)) if os.path.exists(f) else None

def level_rows(x, maxlv):
    _, _, tot, s50, s75, s90 = x["steps"][0]
    rows = [["Base", "50% of the steps completed", str(s50)], ["Level 1", "75% completed", str(s75)],
            ["Level 2", "75% completed **and** 1 Key Point correctly executed", "%d + 1 Key Point" % s75]]
    if maxlv >= 3: rows.append(["Level 3", "90% completed **and** 2 Key Points", "%d + 2 Key Points" % s90])
    if maxlv >= 4: rows.append(["Level 4", "100% without interruption **and** 3 Key Points", "%d + 3 Key Points" % tot])
    return rows

def dance_page(v):
    slug, name, lvl, test, skate, code, s1, kps, turns, extra, pg = v
    x = DX[slug]; pre = "v" + "".join(w[0] for w in slug.split("-")) + "-"   # e.g. vbl-, vmb-
    pre = {"hickory-hoedown": "vhh", "european-waltz": "vew", "tango": "vta", "blues": "vbl", "quickstep": "vqs", "midnight-blues": "vmb"}[slug]
    seq2 = "Section 2" if slug == "midnight-blues" else "Sequence 2"
    unit = "section" if slug == "midnight-blues" else "sequence"
    glance = [
        ("Event", "%s Solo Pattern Dance — the 2nd dance (Variation Dance) of the level. Results of both dances are combined. (p. 6)" % lvl),
        ("Who can enter", "%s. (p. 6)" % test),
        ("What is skated", skate + ". (pp. 6, %d)" % pg),
        ("Tempo", x["bpm"] + " beats per minute (p. %d)" % pg),
        ("Measures per sequence", x["meas"] + " (p. %d)" % pg),
        ("Sequence time", "minimum %s · maximum %s (p. %d)" % (x["tmin"], x["tmax"], pg)),
        ("Maximum skating time", x["overall"] + " — the maximum overall time on the diagram (pp. 8, %d)" % pg),
        ("Maximum level", "Level %d (pp. 6, 21)" % x["maxlv"]),
        ("Dance code", code + " (p. %d)" % pg),
    ]
    secs = [sec(pre + "-glance", "At a glance", pg, kv(glance, pg))]
    fig = {"k": "figure", "src": "assets/diagrams/usfs/%s.svg" % slug, "page": pg,
           "alt": "%s pattern dance diagram from the 2027 USFS Solo Dance Series Handbook" % name,
           "caption": "%s — pattern diagram from p. %d of the 2027 Solo Dance Series Handbook (V2), redrawn as SVG by Krigor Studio. The PDF always prevails. (p. %d)" % (name, pg, pg)}
    blocks = [fig, note("Solo Series Steps for this event: %s, then the variation; the required part starts on the judges’ side of the rink. A-Steps are the steps marked “Woman’s” or “Follow” on the diagram; B-Steps are those marked “Man’s” or “Lead”. (pp. 23, 45, %d)" % (s1, pg), None)]
    st = steps_rows(slug)
    if st: blocks.append(table(["Step", "Edge / step", "Beats"], st, pg, caption="%s, as on the diagram" % s1))
    secs.append(sec(pre + "-diagram", "Diagram and steps", pg, *blocks))
    kp_rows = [["Key Point %d" % (i + 1), a, b] for i, (a, b) in enumerate(kps)]
    secs.append(sec(pre + "-seq1", s1 + ": Key Points", pg,
        table(["Key Point", "Steps", "Features"], kp_rows, pg, caption="%s of the %s" % (s1, name)),
        table(["Part", "Steps", "No. of steps", "Base (50%)", "75%", "90%"], [[a, b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], pg,
              caption="Steps needed for each level threshold"),
        table(["Level", "Requirement", "Steps needed"], level_rows(x, x["maxlv"]), 21, caption="How the level of %s is called (up to Level %d)" % (s1.split(" (")[0], x["maxlv"]))))
    v2 = ["**Required turns (Key Points of the variation):** %s. (p. %d)" % (turns, pg)]
    if extra: v2.append(extra + " (p. %d)" % pg)
    v2 += [
        "Right after %s, skate your own **pattern-dance-like step sequence**; the first step of the variation immediately follows the last step of the required %s. (p. 23)" % (s1.split(" (")[0], unit),
        "The pattern travels in the direction of the dance and crosses the long axis only at the ends of the rink; it must not loop over itself. (p. 23)",
        "End where step 1 of the %s would be, with a short ending of about 4 measures. (p. 23)" % name,
        "Skate the variation for **at least 50% of the distance** from the last step of the dance back to step 1 — otherwise it does not reach Basic Level. (p. 23)",
        "Only turns inside the prescribed pattern of the variation count; level requirements follow the pattern dance level requirements. (p. 23)",
        "Not permitted: retrogressions, spins, stops, jumps of ½ revolution and any movement that meets a basic-level Edge Element. (p. 23)",
    ]
    secs.append(sec(pre + "-seq2", seq2 + ": the Variation", 23, bullets(v2, 23),
        note("All six Variation Dances and the full Variation rules: [link:%s/variation-dances|Variation Dances 2027]. Turn names (S-Step, C-Step, Counter, Rocker, Bracket, Twizzle): [link:%s/glossary|glossary]." % (BASE, BASE), None)))
    secs.append(sec(pre + "-music", "Music and timing", 8,
        bullets(["Skater’s Choice music at %s beats per minute, in the style of the dance. (pp. 8, %d)" % (x["bpm"], pg),
                 "The Referee times one %s from beat one to beat one of the next measure: %s – %s. (pp. 86, %d)" % (unit, x["tmin"], x["tmax"], pg),
                 "Skating time is measured from the first movement to the final stop: at most %s. (pp. 8, %d)" % (x["overall"], pg)], 8),
        note("Check your track in the [link:%s/music-calculator#dance-%s|music tempo calculator] — %s is preselected." % (BASE, slug, name), None)))
    if x.get("note"): secs[2]["blocks"].append(note(x["note"] + " (p. %d)" % pg, pg, kind="warn"))
    return {"slug": SLUG(slug), "title": "%s Variation Dance — %s" % (name, lvl), "short": "%s Variation" % name,
            "lead": "%s second dance of the 2027 USFS Solo Dance Series on one page: the %s diagram, %s with its Key Points, and the rules and required turns of the %s variation." % (lvl, name, s1, seq2),
            "pages": (pg, pg), "sections": secs}

INTRO = {
  "slug": "variation-dances", "title": "Variation Dances 2027 — rules and the six dances", "short": "Variation Dances",
  "lead": "From Bronze up, the second Solo Pattern Dance of each level is a Variation Dance: one sequence of the dance, then the skater’s own variation with required turns. The rules and all six dances — Hickory Hoedown, European Waltz, Tango, Blues, Quickstep and Midnight Blues.",
  "pages": (23, 23),
  "sections": [
    sec("var-what", "What a Variation Dance is", 6,
      bullets(["Each Solo Pattern Dance level has two dances; from Bronze up the second one is a **Variation Dance**, at qualifying competitions and at the Series Final. (p. 6)",
               "The skater first skates one sequence (or section) of the dance with the Solo Series Steps, starting on the judges’ side, then skates their own variation. (p. 23)",
               "Music is Skater’s Choice at the tempo of the dance; a maximum skating time is listed for each Variation Dance. (p. 8)"], 6)),
    sec("var-dances", "The six Variation Dances", 6,
      table(["Level", "Dance", "Before the variation", "Required turns in the variation", "Max level"],
            [[lvl, "[link:%s/%s|%s Variation]" % (BASE, SLUG(s), n), s1, t, str(DX[s]["maxlv"])] for s, n, lvl, _, _, _, s1, _, t, _, _ in V], 6,
            caption="Tap a dance for its diagram, Key Points and timing")),
    sec("var-rules", "The Variation rules", 23,
      bullets([
        "One sequence (or a section of a sequence) of the pattern dance first, starting on the judges’ side, with the Solo Series Steps of Appendix B. (p. 23)",
        "Then (unless otherwise prescribed) a **pattern-dance-like step sequence** within the total time on the diagram; any number of measures is allowed. Its first step immediately follows the required sequence. (p. 23)",
        "If the variation must be repeated, it must exactly match the first one. (p. 23)",
        "The pattern travels in the same direction as the dance and crosses the long axis only at the ends of the rink. In the Handbook’s words, “It should look very much like a pattern dance.” Looping the pattern so it crosses itself is not permitted. (p. 23)",
        "The dance ends where step 1 of the pattern dance would be, so the officials know it is over; the ending after the variation is short (around 4 measures) and follows the pattern dance rules on illegal elements. (p. 23)",
        "Music: Skater’s Choice, within the beats-per-minute rules of the dance. (p. 23)",
        "Not permitted (penalized by the judges): retrogressions, spins, stops, jumps of ½ revolution and any movement that meets a basic-level Edge Element. (p. 23)",
        "In the variation, **required turns are the Key Points** for level. (p. 23)",
        "Basic Level for the variation needs at least **50% of the distance** from the last step of the dance back to step 1. (p. 23)",
        "Turns outside the prescribed pattern of the variation are not considered for level; level requirements follow the pattern dance level requirements. (p. 23)",
      ], 23)),
    sec("var-levels", "How levels are called", 21,
      table(["Level", "Requirement"], [
        ["Base", "50% of the steps completed"], ["Level 1", "75% completed"], ["Level 2", "75% **and** 1 Key Point correctly executed"],
        ["Level 3", "90% **and** 2 Key Points"], ["Level 4", "100% without interruption **and** 3 Key Points"]], 21,
        caption="Bronze up to Level 2 · Pre-Silver, Silver up to Level 3 · Pre-Gold – International up to Level 4"),
      bullets(["A Key Point counts only when it is called **Yes**: all features met and every edge held for the required beats. (p. 20)",
               "Interruption: −1 level for one measure or less (“<”), −2 levels for more (“<<”). (pp. 20, 46)",
               "Illegal in the opening or exit choreography of a pattern or variation dance: any edge element or spin that would meet a basic level. (p. 41)",
               "Bronze–Silver Variation events: half deductions, except illegal elements (−2.0). (p. 91)"], 20)),
  ]}

PAGES = [INTRO] + [dance_page(v) for v in V]

# ---------------------------------------------------------------- Russian (same structure, block for block; tools/i18n_usfs.py pairs them)
RU_V = {  # slug: (test, what is skated, seq-1 label, [features], required turns, extra)
  "hickory-hoedown": ("Сдан полный тест Pre-Bronze или Bronze Dance; не сдан тест Skating Skills Silver",
     "2 последовательности: Sequence 1 — A-Steps, Sequence 2 — Variation", "Sequence 1 (A-Steps)",
     ["правильные рёбра, правильный тайминг"], "первая тройка вперёд-наружу (forward outside 3-Turn)", None),
  "european-waltz": ("Сдан полный тест Bronze или Pre-Silver Dance",
     "2 последовательности: Sequence 1 — B-Steps, Sequence 2 — Variation", "Sequence 1 (B-Steps)",
     ["правильный cross roll, правильные рёбра, правильный поворот", "правильные рёбра, правильный поворот"],
     "первая тройка вперёд-наружу с левой ноги (LFO 3-Turn) и первая тройка вперёд-наружу с правой ноги (RFO 3-Turn)", None),
  "tango": ("Сдан полный тест Pre-Silver или Silver Dance",
     "2 последовательности: Sequence 1 — A-Steps, Sequence 2 — Variation", "Sequence 1 (A-Steps)",
     ["правильные рёбра, правильный поворот", "правильные рёбра, правильный поворот"],
     "первый C-Step назад-наружу (back outside C-Step) и первый одинарный твизл (single Twizzle)",
     "Для уровня учитывается только первый попытанный твизл — независимо от числа оборотов."),
  "blues": ("Сдан полный тест Silver или Pre-Gold Dance",
     "2 последовательности: Sequence 1 — A-Steps, Sequence 2 — Variation", "Sequence 1 (A-Steps)",
     ["правильные рёбра, правильный cross roll", "правильные рёбра, правильный поворот", "правильные рёбра, правильный поворот"],
     "первый S-Step, первый выкрюк вперёд (forward Counter) и первая тройка вперёд-наружу (forward outside 3-Turn)", None),
  "quickstep": ("Сдан полный тест Pre-Gold или Gold Dance",
     "2 последовательности: Sequence 1 — A-Steps, Sequence 2 — Variation", "Sequence 1 (A-Steps)",
     ["правильные рёбра, правильный поворот, правильная смена ребра", "правильные рёбра", "правильные рёбра, правильная смена ребра"],
     "первый S-Step вперёд, первый выкрюк вперёд (forward Counter) и первый двойной твизл (double Twizzle)", None),
  "midnight-blues": ("Сдан полный тест Gold или International Dance",
     "1 последовательность, оценивается как 2 секции: Section 1 — A-Steps (шаги 5–14), Section 2 — Variation", "Section 1 (A-Steps 5–14)",
     ["правильные рёбра, правильная смена ребра, правильный поворот", "правильные рёбра, правильные повороты", "правильные рёбра, правильный поворот"],
     "первая скобка вперёд (forward Bracket), первый крюк вперёд (forward Rocker) и первый тройной твизл (triple Twizzle)", None),
}
LV_RU = {"Bronze": "Bronze", "Pre-Silver": "Pre-Silver", "Silver": "Silver", "Pre-Gold": "Pre-Gold", "Gold": "Gold", "International": "International"}

NOTE_RU = {  # dances.py notes shown on the variation pages
  "blues": "На схеме максимальное время последовательности напечатано как «0:025.2» (опечатка).",
  "midnight-blues": "V2: в строке шагов на p. 62 по-прежнему «Steps 5-15»; заголовок Section 1 и таблица уровней дают шаги 5–14 (10 шагов).",
}
def level_rows_ru(x, maxlv):
    _, _, tot, s50, s75, s90 = x["steps"][0]
    rows = [["Base", "Выполнено 50% шагов", str(s50)], ["Level 1", "Выполнено 75%", str(s75)],
            ["Level 2", "Выполнено 75% **и** правильно исполнен 1 Key Point", "%d + 1 Key Point" % s75]]
    if maxlv >= 3: rows.append(["Level 3", "Выполнено 90% **и** 2 Key Points", "%d + 2 Key Points" % s90])
    if maxlv >= 4: rows.append(["Level 4", "100% без срыва **и** 3 Key Points", "%d + 3 Key Points" % tot])
    return rows

def dance_page_ru(v):
    slug, name, lvl, _test, _skate, code, s1en, kps, _turns, _extra, pg = v
    test, skate, s1, feats, turns, extra = RU_V[slug]
    x = DX[slug]
    pre = {"hickory-hoedown": "vhh", "european-waltz": "vew", "tango": "vta", "blues": "vbl", "quickstep": "vqs", "midnight-blues": "vmb"}[slug]
    mb = slug == "midnight-blues"
    seq2 = "Section 2" if mb else "Sequence 2"; unit = "секцию" if mb else "последовательность"
    steps_lbl = s1en.split("(")[1].rstrip(")")
    glance = [
        ("Вид", "Solo Pattern Dance уровня %s — второй танец уровня (Variation Dance). Результаты обоих танцев суммируются. (p. 6)" % lvl),
        ("Кто может участвовать", "%s. (p. 6)" % test),
        ("Что катают", skate + ". (pp. 6, %d)" % pg),
        ("Темп", x["bpm"] + " ударов в минуту (p. %d)" % pg),
        ("Тактов в последовательности", x["meas"].replace("of 4 beats", "по 4 доли").replace("of 6 beats", "по 6 долей") + " (p. %d)" % pg),
        ("Время последовательности", "минимум %s · максимум %s (p. %d)" % (x["tmin"], x["tmax"], pg)),
        ("Максимальное время катания", x["overall"] + " — максимальное общее время на схеме (pp. 8, %d)" % pg),
        ("Максимальный уровень", "Level %d (pp. 6, 21)" % x["maxlv"]),
        ("Код танца", code + " (p. %d)" % pg),
    ]
    secs = [sec(pre + "-glance", "Коротко", pg, kv(glance, pg))]
    fig = {"k": "figure", "src": "assets/diagrams/usfs/%s.svg" % slug, "page": pg,
           "alt": "Схема pattern dance %s из 2027 USFS Solo Dance Series Handbook" % name,
           "caption": "%s — схема с p. %d 2027 Solo Dance Series Handbook (V2), перерисована в SVG Krigor Studio. Приоритет всегда у PDF. (p. %d)" % (name, pg, pg)}
    blocks = [fig, note("Solo Series Steps для этого вида: %s, затем вариация; обязательная часть начинается со стороны судей. A-Steps — шаги, отмеченные на схеме как «Woman’s» или «Follow»; B-Steps — «Man’s» или «Lead». (pp. 23, 45, %d)" % (s1, pg), None)]
    st = steps_rows(slug)
    if st: blocks.append(table(["Шаг", "Ребро / шаг", "Доли"], st, pg, caption="%s — как на схеме" % s1))
    secs.append(sec(pre + "-diagram", "Схема и шаги", pg, *blocks))
    kp_rows = [["Key Point %d" % (i + 1), a, feats[i]] for i, (a, b) in enumerate(kps)]
    secs.append(sec(pre + "-seq1", s1 + ": Key Points", pg,
        table(["Key Point", "Шаги", "Что проверяют"], kp_rows, pg, caption="%s — %s" % (s1, name)),
        table(["Часть", "Шаги", "Всего шагов", "Base (50%)", "75%", "90%"], [[a.replace("Sequence", "Sequence").replace("Section", "Section"), b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], pg,
              caption="Сколько шагов нужно для каждого порога"),
        table(["Уровень", "Требование", "Нужно шагов"], level_rows_ru(x, x["maxlv"]), 21, caption="Как определяется уровень %s (до Level %d)" % (s1.split(" (")[0], x["maxlv"]))))
    v2 = ["**Обязательные повороты (Key Points вариации):** %s. (p. %d)" % (turns, pg)]
    if extra: v2.append(extra + " (p. %d)" % pg)
    v2 += [
        "Сразу после %s катается ваша собственная **дорожка в стиле pattern dance**; первый шаг вариации идёт сразу за последним шагом обязательной части. (p. 23)" % s1.split(" (")[0],
        "Рисунок идёт в направлении танца и пересекает длинную ось только в торцах катка; петлять так, чтобы рисунок пересекал сам себя, нельзя. (p. 23)",
        "Закончить нужно там, где был бы шаг 1 танца %s, короткой концовкой примерно в 4 такта. (p. 23)" % name,
        "Вариация должна пройти **не меньше 50% дистанции** от последнего шага танца до шага 1 — иначе она не получает даже Basic Level. (p. 23)",
        "Для уровня считаются только повороты внутри предписанного рисунка вариации; требования к уровням — как у pattern dance. (p. 23)",
        "Нельзя: retrogressions, вращения, остановки, прыжки в ½ оборота и любое движение, которое тянет на Edge Element уровня Basic. (p. 23)",
    ]
    secs.append(sec(pre + "-seq2", seq2 + ": вариация", 23, bullets(v2, 23),
        note("Все шесть Variation Dances и полные правила вариации: [link:%s/variation-dances|Variation Dances 2027]. Названия поворотов (S-Step, C-Step, Counter, Rocker, Bracket, Twizzle) — в [link:%s/glossary|глоссарии]." % (BASE, BASE), None)))
    secs.append(sec(pre + "-music", "Музыка и время", 8,
        bullets(["Музыка Skater’s Choice в темпе %s ударов в минуту и в стиле танца. (pp. 8, %d)" % (x["bpm"], pg),
                 "Рефери засекает одну %s от первой доли до первой доли следующего такта: %s – %s. (pp. 86, %d)" % (unit, x["tmin"], x["tmax"], pg),
                 "Время катания — от первого движения до финальной остановки: не больше %s. (pp. 8, %d)" % (x["overall"], pg)], 8),
        note("Проверьте трек в [link:%s/music-calculator#dance-%s|калькуляторе темпа музыки] — %s уже выбран." % (BASE, slug, name), None)))
    if x.get("note"): secs[2]["blocks"].append(note(NOTE_RU[slug] + " (p. %d)" % pg, pg, kind="warn"))
    return {"title": "%s Variation Dance — %s — 2027 Solo Dance Series" % (name, lvl),
            "lead": "Второй танец уровня %s в 2027 USFS Solo Dance Series на одной странице: схема %s, %s с Key Points, правила и обязательные повороты вариации (%s)." % (lvl, name, s1, seq2),
            "sections": secs}

TURNS_RU = {s: RU_V[s][4] for s in RU_V}
INTRO_RU = {
  "title": "Variation Dances 2027 — правила и шесть танцев",
  "lead": "Начиная с Bronze второй Solo Pattern Dance каждого уровня — Variation Dance: одна последовательность танца, затем собственная вариация фигуриста с обязательными поворотами. Правила и все шесть танцев: Hickory Hoedown, European Waltz, Tango, Blues, Quickstep и Midnight Blues.",
  "sections": [
    sec("var-what", "Что такое Variation Dance", 6,
      bullets(["На каждом уровне Solo Pattern Dance два танца; начиная с Bronze второй — **Variation Dance**, и на квалификационных соревнованиях, и на финале Series. (p. 6)",
               "Сначала фигурист катает одну последовательность (или секцию) танца шагами Solo Series Steps, начиная со стороны судей, затем — свою вариацию. (p. 23)",
               "Музыка — Skater’s Choice в темпе танца; для каждого Variation Dance указано максимальное время катания. (p. 8)"], 6)),
    sec("var-dances", "Шесть Variation Dances", 6,
      table(["Уровень", "Танец", "До вариации", "Обязательные повороты в вариации", "Макс. уровень"],
            [[lvl, "[link:%s/%s|%s Variation]" % (BASE, SLUG(s), n), RU_V[s][2], TURNS_RU[s], str(DX[s]["maxlv"])] for s, n, lvl, _, _, _, s1, _, t, _, _ in V], 6,
            caption="Нажмите на танец — схема, Key Points и тайминг")),
    sec("var-rules", "Правила вариации", 23,
      bullets([
        "Сначала одна последовательность (или секция) pattern dance, со стороны судей, шагами Solo Series Steps из Appendix B. (p. 23)",
        "Затем (если не предписано иное) **дорожка в стиле pattern dance** в пределах общего времени на схеме; число тактов любое. Её первый шаг идёт сразу за обязательной последовательностью. (p. 23)",
        "Если вариацию нужно повторить, она должна в точности совпадать с первой. (p. 23)",
        "Рисунок идёт в том же направлении, что и танец, и пересекает длинную ось только в торцах катка. Словами Handbook: «It should look very much like a pattern dance» — вариация должна быть очень похожа на pattern dance. Петлять так, чтобы рисунок пересекал сам себя, нельзя. (p. 23)",
        "Танец заканчивается там, где был бы шаг 1 pattern dance, — так судьи понимают, что он окончен; концовка после вариации короткая (около 4 тактов) и подчиняется правилам pattern dance о запрещённых элементах. (p. 23)",
        "Музыка — Skater’s Choice, в пределах правил темпа (BPM) танца. (p. 23)",
        "Нельзя (штрафуют судьи): retrogressions, вращения, остановки, прыжки в ½ оборота и любое движение, которое тянет на Edge Element уровня Basic. (p. 23)",
        "В вариации **обязательные повороты — это Key Points** для уровня. (p. 23)",
        "Для Basic Level вариация должна пройти **не меньше 50% дистанции** от последнего шага танца до шага 1. (p. 23)",
        "Повороты вне предписанного рисунка вариации для уровня не считаются; требования к уровням — как у pattern dance. (p. 23)",
      ], 23)),
    sec("var-levels", "Как определяется уровень", 21,
      table(["Уровень", "Требование"], [
        ["Base", "Выполнено 50% шагов"], ["Level 1", "Выполнено 75%"], ["Level 2", "75% **и** правильно исполнен 1 Key Point"],
        ["Level 3", "90% **и** 2 Key Points"], ["Level 4", "100% без срыва **и** 3 Key Points"]], 21,
        caption="Bronze — до Level 2 · Pre-Silver, Silver — до Level 3 · Pre-Gold – International — до Level 4"),
      bullets(["Key Point засчитывается, только если он отмечен **Yes**: все признаки выполнены и каждое ребро удержано нужное число долей. (p. 20)",
               "Срыв (interruption): −1 уровень за срыв не длиннее такта («<»), −2 уровня — длиннее («<<»). (pp. 20, 46)",
               "Во вступлении и концовке pattern dance или вариации запрещены: любой Edge Element или вращение, которые тянут на уровень Basic. (p. 41)",
               "Variation-виды Bronze–Silver: вычеты вдвое меньше, кроме запрещённых элементов (−2.0). (p. 91)"], 20)),
  ]}
PAGES_RU = {"variation-dances": INTRO_RU}
PAGES_RU.update({SLUG(v[0]): dance_page_ru(v) for v in V})
