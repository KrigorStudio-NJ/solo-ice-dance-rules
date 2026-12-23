# -*- coding: utf-8 -*-
"""Combined (Appendix C) and Shadow (Appendix D) pattern dances of the 2027 Solo Dance Series: one page per dance.
Owner rule 23 Dec 2026: every dance on the site with a diagram and a description.
Facts: Handbook V2 (12/14/2026): p. 7 (Shadow eligibility, one event per skater), p. 8 (segments, music), p. 9 (Combined test rules),
p. 22 (Shadow Key Points), p. 63 and p. 69 (level charts, interruptions), pp. 64–68 and 70–77 (diagram pages, verbatim Key Points).
Diagrams: assets/diagrams/usfs/<file>.svg traced from the Handbook rasters (build/diagrams-svg/usfs, build_usfs.py)."""
from dances import D as DANCES
from variations import sec, p, bullets, kv, table, note, BASE

DX = {x["slug"]: x for x in DANCES}
F_EN = "correct turns, edges, foot placement and timing"
F_RU = "правильные повороты, рёбра, постановка ноги и тайминг"
CT_RU = "Cross Tracking (смена дорожек) между шагами %s"

# Combined test rows (p. 9) — EN / RU, as on the Combined events page
CT = {
  "Juvenile": ("Must have passed the Preliminary Pattern Dance or Bronze Free Dance test; must not have passed Silver Pattern Dance or higher, a Free Dance test above Bronze, or Pre-Gold Skating Skills or higher",
               "Сдан Preliminary Pattern Dance или Bronze Free Dance; не сданы Pattern Dance Silver и выше, Free Dance выше Bronze, Skating Skills Pre-Gold и выше"),
  "Intermediate": ("Must have passed the Bronze Pattern Dance or Pre-Silver Free Dance test; must not have passed Pre-Gold Pattern Dance or higher, a Free Dance test above Silver, or Gold Skating Skills",
                   "Сдан Bronze Pattern Dance или Pre-Silver Free Dance; не сданы Pattern Dance Pre-Gold и выше, Free Dance выше Silver, Skating Skills Gold"),
  "Novice": ("Must have passed at least one dance of the Silver Pattern Dance test, or the Silver Free Dance test; no upper limit",
             "Сдан хотя бы один танец теста Silver Pattern Dance или Silver Free Dance; верхнего ограничения нет"),
  "Junior": ("Must have passed at least two dances of the Pre-Gold Pattern Dance test, or the Pre-Gold Free Dance test; no upper limit",
             "Сданы хотя бы два танца теста Pre-Gold Pattern Dance или Pre-Gold Free Dance; верхнего ограничения нет"),
  "Senior": ("Must have passed the Gold Pattern Dance or Gold Free Dance test; no upper limit",
             "Сдан Gold Pattern Dance или Gold Free Dance; верхнего ограничения нет"),
}
# Shadow eligibility (p. 7)
SE = {"Preliminary": "Preliminary", "Pre-Bronze": "Pre-Bronze", "Bronze": "Bronze", "Pre-Silver": "Pre-Silver", "Silver": "Silver", "Pre-Gold": "Pre-Gold", "Gold": "Gold"}
def shadow_test(lvl):
    if lvl == "International": return ("Open, no test restrictions", "Открытый уровень, без ограничений по тестам")
    if lvl == "Preliminary": return ("One partner has passed no higher than the complete Preliminary Dance test", "Один из партнёров сдал не выше полного теста Preliminary Dance")
    return ("One partner has passed no higher than the complete %s Dance test" % lvl, "Один из партнёров сдал не выше полного теста %s Dance" % lvl)

# kind, slug, name, level, page, code, figures [(file, label EN, label RU)], what is skated (EN, RU),
# Key Point groups [(group EN, group RU, [(steps, features EN, features RU)])], extra bullets [(EN, RU, page)], link to level page
FEAT = {"e,ce,t": ("correct edges, correct change of edge, correct timing", "правильные рёбра, правильная смена ребра, правильный тайминг")}
M = []
def m(**k): M.append(k)

m(kind="c", slug="tango-fiesta", name="Tango Fiesta", lvl="Juvenile", pg=64, code="RPD2",
  figs=[("tango-fiesta", None, None)],
  skate=("2 sequences; all skaters skate the same steps (Tango 4/4)", "2 последовательности; все фигуристы катают одни и те же шаги (Tango 4/4)"),
  groups=[(None, None, [("Step 8, RFOI-sw", "correct edges, correct change of edge, correct timing", "правильные рёбра, правильная смена ребра, правильный тайминг")])],
  extra=[], seg=("Pattern Dance of Juvenile Combined; the Free Dance is the second segment", "Pattern Dance вида Juvenile Combined; второй сегмент — Free Dance"))
m(kind="c", slug="foxtrot", name="Foxtrot", lvl="Intermediate", pg=65, code="FT",
  figs=[("foxtrot", None, None)],
  skate=("2 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps (Foxtrot 4/4)", "2 последовательности: 1-я — A-Steps, 2-я — B-Steps (Foxtrot 4/4)"),
  groups=[(None, None, [("Sequence 1: A-Steps 5–6 (CR-LFO3, RBO) · Sequence 2: B-Steps 3–4b (LFO, CR-RFO3, LBO)", F_EN + "; additional feature: correct cross rolls", F_RU + "; дополнительно: правильные cross roll"),
                        ("Sequences 1 and 2: Steps 13–14 (LFI, RFI)", F_EN + "; additional feature: correct cross rolls", F_RU + "; дополнительно: правильные cross roll")])],
  extra=[], seg=("Pattern Dance of Intermediate Combined; the Free Dance is the second segment", "Pattern Dance вида Intermediate Combined; второй сегмент — Free Dance"))
m(kind="c", slug="paso-doble-novice", name="Paso Doble (Novice)", lvl="Novice", pg=66, code="PD",
  figs=[("paso-doble-novice-a", "A-Steps", "A-Steps"), ("paso-doble-novice-b", "B-Steps", "B-Steps")],
  skate=("2 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps, then 1 choreographic exit element (Paso Doble 4/4)",
         "2 последовательности: 1-я — A-Steps, 2-я — B-Steps, затем 1 хореографический элемент на выходе (Paso Doble 4/4)"),
  groups=[(None, None, [("Sequence 1: A-Steps 3–6 (RBO, LBI-Ch, RBO, LBI-Ch) · Sequence 2: B-Steps 3–6 (LFO, RFI-Ch, LFO, RFI-Ch)", F_EN, F_RU),
                        ("Sequence 1: A-Steps 12–17 (XB-LBI, RBO, XB-LBI, RBO, XF-LFI, RFI) · Sequence 2: B-Steps 12–18 (XF-RFI, LFO, RFI-Pr, XB-LFO OpCSt, RBO, LBI, RBO)", F_EN + "; the Open C Step in Sequence 2 is not part of the Key Point", F_RU + "; Open C Step во 2-й последовательности в Key Point не входит"),
                        ("Sequences 1 and 2: Steps 25–28 (LFO, CR-RFO, CR-LFO, CR-RFO-SwR)", F_EN, F_RU)])],
  extra=[("**Choreographic exit element**, one of: Choreographic Sliding Movement, Choreographic Spinning Movement or Choreographic Twizzling Movement. (p. 66)",
          "**Хореографический элемент на выходе** — один на выбор: Choreographic Sliding Movement, Choreographic Spinning Movement или Choreographic Twizzling Movement. (p. 66)"),
         ("The chosen choreographic exit element may not be repeated in the Free Dance. (p. 66)", "Выбранный элемент нельзя повторять в Free Dance. (p. 66)"),
         ("It must reflect the chosen character of the pattern dance, or the GOE will be no higher than −1. (p. 66)", "Он должен отражать выбранный характер танца, иначе GOE — не выше −1. (p. 66)")],
  seg=("Pattern Dance of Novice Combined; the Free Dance is the second segment", "Pattern Dance вида Novice Combined; второй сегмент — Free Dance"))
m(kind="c", slug="westminster-waltz", name="Westminster Waltz", lvl="Junior", pg=67, code="1WW and 2WW",
  figs=[("westminster-waltz", None, None)],
  skate=("1 sequence of A-Steps, evaluated as 2 sections: Section 1 steps 1–12, Section 2 steps 13–22; all skaters skate the same steps",
         "1 последовательность A-Steps, оценивается как 2 секции: секция 1 — шаги 1–12, секция 2 — шаги 13–22; все фигуристы катают одни и те же шаги"),
  groups=[("Section 1 (1WW)", "Секция 1 (1WW)", [("A-Step 3 (LFOI)", F_EN, F_RU), ("A-Steps 5–7 (LFI OpCSt, RBI, LBO)", F_EN, F_RU), ("A-Steps 9–10b (LFO, CR-RFO3, LBO)", F_EN, F_RU)]),
          ("Section 2 (2WW)", "Секция 2 (2WW)", [("A-Steps 13–14 (RFI-SwRk, LBO)", F_EN, F_RU), ("A-Steps 16–19 (CR-LBO, RBI-Pr, Wd-LBI, RBO)", F_EN, F_RU), ("A-Step 22 (RFOI-SwR)", F_EN, F_RU)])],
  extra=[("Music: any waltz music or style, at least 162 beats per minute with a consistent tempo, in 3/4 or 6/8 time. (p. 67)",
          "Музыка: любой вальс в любом стиле, не меньше 162 ударов в минуту при ровном темпе, размер 3/4 или 6/8. (p. 67)"),
         ("One full sequence should not take more than 0:28.89; at 162 BPM that is 6.75 measures of 6 beats in 15 seconds. (p. 67)",
          "Одна полная последовательность — не дольше 0:28.89; при 162 BPM это 6,75 такта по 6 долей за 15 секунд. (p. 67)")],
  seg=("Pattern Dance Element of the Junior Rhythm Dance (2:50 ± 10 s)", "Pattern Dance Element в Rhythm Dance уровня Junior (2:50 ± 10 с)"))
m(kind="c", slug="golden-waltz", name="Golden Waltz", lvl="Senior", pg=68, code="1GW",
  figs=[("golden-waltz", None, None)],
  skate=("1 section of A-Steps: starts with A-Step 33 (LFO — cross roll not required), continues through the restart and ends with A-Step 20",
         "1 секция A-Steps: начинается с A-Step 33 (LFO — cross roll не обязателен), идёт через рестарт и заканчивается A-Step 20"),
  groups=[("Section 1 (A-Steps)", "Секция 1 (A-Steps)", [("A-Steps 34–35 (RFI Sw OpSSt, LBO)", F_EN, F_RU), ("A-Step 7 (CR-LBO-Tw1/LBO-Sw)", F_EN, F_RU),
                                                         ("A-Step 15 (XB-LFI-Br)", F_EN, F_RU), ("A-Step 20 (RFI3/RBO3)", F_EN, F_RU)])],
  extra=[("Music: any waltz music or style, at least 186 beats per minute with a consistent tempo, in 3/4 or 6/8 time. (p. 68)",
          "Музыка: любой вальс в любом стиле, не меньше 186 ударов в минуту при ровном темпе, размер 3/4 или 6/8. (p. 68)"),
         ("One full section should not take more than 0:33.87; at 186 BPM that is 7.75 measures of 6 beats in 15 seconds. (p. 68)",
          "Одна полная секция — не дольше 0:33.87; при 186 BPM это 7,75 такта по 6 долей за 15 секунд. (p. 68)")],
  seg=("Pattern Dance Element of the Senior Rhythm Dance (2:50 ± 10 s)", "Pattern Dance Element в Rhythm Dance уровня Senior (2:50 ± 10 с)"))

def sh(slug, name, lvl, pg, code, figs, skate, ct, req=None, extra=()):
    g = [("Cross Tracking between Steps " + ct, "", ""), ("Correct Distance — no more than two arm lengths apart for at least 50% of the sequence or section", "", "")]
    m(kind="s", slug=slug, name=name, lvl=lvl, pg=pg, code=code, figs=figs, skate=skate, ct=ct, req=req, groups=None, extra=list(extra), seg=None)
SAME = ("3 sequences; all skaters skate the same steps", "3 последовательности; все фигуристы катают одни и те же шаги")
sh("tango-canasta", "Tango Canasta", "Preliminary", 70, "RPD3", [("tango-canasta", None, None)], SAME, "10–14")
sh("tango-fiesta-shadow", "Tango Fiesta (Shadow)", "Pre-Bronze", 71, "F", [("tango-fiesta", None, None)], SAME, "10–16")
sh("willow-waltz", "Willow Waltz", "Bronze", 72, "RPD2", [("willow-waltz", None, None)],
   ("2 sequences: Sequence 1 B-Steps (#20 LFO3 – #21 RBO), Sequence 2 A-Steps", "2 последовательности: 1-я — B-Steps (#20 LFO3 – #21 RBO), 2-я — A-Steps"), "4–7")
sh("foxtrot-shadow", "Foxtrot (Shadow)", "Pre-Silver", 73, "RPD3", [("foxtrot-shadow", None, None)],
   ("3 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps, Sequence 3 A-Steps", "3 последовательности: 1-я — A-Steps, 2-я — B-Steps, 3-я — A-Steps"), "8–14")
sh("american-waltz", "American Waltz", "Silver", 74, "AW", [("american-waltz", None, None)],
   ("2 sequences: Sequence 1 A-Steps, Sequence 2 B-Steps", "2 последовательности: 1-я — A-Steps, 2-я — B-Steps"), "10–14")
sh("starlight-waltz", "Starlight Waltz", "Pre-Gold", 75, "USSW", [("starlight-waltz-a", "A-Steps", "A-Steps"), ("starlight-waltz-b", "B-Steps", "B-Steps")],
   ("2 sequences, each evaluated as 2 sections: Sequence 1 A-Steps, Sequence 2 B-Steps", "2 последовательности, каждая оценивается как 2 секции: 1-я — A-Steps, 2-я — B-Steps"),
   "13–17 in Section 1 and Steps 29–32 in Section 2",
   req=[("Sequence 1, Section 1 (A-Steps)", "Посл. 1, секция 1 (A-Steps)", "Step 9 RBOI*"), ("Sequence 1, Section 2 (A-Steps)", "Посл. 1, секция 2 (A-Steps)", "Steps 21–23 LFI OpCSt RBI, LBO-SwR"),
        ("Sequence 2, Section 1 (B-Steps)", "Посл. 2, секция 1 (B-Steps)", "Step 9 LFOI*"), ("Sequence 2, Section 2 (B-Steps)", "Посл. 2, секция 2 (B-Steps)", "Steps 21–23 RFO LFI-Ch, RFO-SwR")],
   extra=[("*The free leg must not pass the skating leg in the first 3 beats before the change of edge. (p. 75)", "*Свободная нога не должна проходить мимо опорной в первые 3 доли до смены ребра. (p. 75)")])
sh("argentine-tango", "Argentine Tango", "Gold", 76, "USAT", [("argentine-tango-a", "A-Steps", "A-Steps"), ("argentine-tango-b", "B-Steps", "B-Steps")],
   ("2 sequences, each evaluated as 2 sections (7 measures per section): Sequence 1 A-Steps, Sequence 2 B-Steps", "2 последовательности, каждая оценивается как 2 секции (по 7 тактов): 1-я — A-Steps, 2-я — B-Steps"),
   "1–7 in Section 1 and Steps 17–22 in Section 2",
   req=[("Sequence 1, Section 1 (A-Steps)", "Посл. 1, секция 1 (A-Steps)", "Step 13 CR-RFO3"), ("Sequence 1, Section 2 (A-Steps)", "Посл. 1, секция 2 (A-Steps)", "Step 23 LFO Sw-“Tw”"),
        ("Sequence 2, Section 1 (B-Steps)", "Посл. 2, секция 1 (B-Steps)", "Step 13 CR-LBO"), ("Sequence 2, Section 2 (B-Steps)", "Посл. 2, секция 2 (B-Steps)", "Step 23 LFO Sw-OpSSt")])
sh("tea-time-foxtrot", "Tea-Time Foxtrot", "International", 77, "RPD1", [("tea-time-foxtrot", None, None)],
   ("1 sequence of A-Steps, evaluated as 2 sections", "1 последовательность A-Steps, оценивается как 2 секции"),
   "12–23 in Section 1 and Steps 43–50 in Section 2",
   req=[("Section 1", "Секция 1", "Step 11 RFI Tw2 (two full rotations)"), ("Section 2", "Секция 2", "Steps 40–41 RFI-Pr3-ClCSt, LFO")])

PRE = {"tango-fiesta": "ctf", "foxtrot": "cft", "paso-doble-novice": "cpd", "westminster-waltz": "cww", "golden-waltz": "cgw", "tango-canasta": "stc",
       "tango-fiesta-shadow": "stf", "willow-waltz": "sww", "foxtrot-shadow": "sft", "american-waltz": "saw", "starlight-waltz": "ssw", "argentine-tango": "sat", "tea-time-foxtrot": "stt"}
SLUGS = [d["slug"] for d in M]
PART_RU = {"Sequence": "Последовательность", "Section 1": "Секция 1", "Section 2": "Секция 2", "Seq. 1 B": "Посл. 1 B", "Seq. 2 A": "Посл. 2 A"}
PART_EN = {"Seq. 1 B": "Sequence 1 (B-Steps)", "Seq. 2 A": "Sequence 2 (A-Steps)"}

def _need(x, col, ru=False):
    parts = x["steps"]
    vals = [(a, n) for a, *nums in parts for n in [dict(zip(("tot", "s50", "s75", "s90"), [nums[1], nums[2], nums[3], nums[4]]))[col]]]
    if len(set(v for _, v in vals)) == 1: return str(vals[0][1])
    lab = (lambda a: PART_RU.get(a, a)) if ru else (lambda a: PART_EN.get(a, a))
    return " · ".join("%s: %d" % (lab(a), v) for a, v in vals)

def level_rows(x, ru=False):
    t = (lambda en, r: r) if ru else (lambda en, r: en)
    kp = lambda n: "%s + %d Key Point%s" % ("%s", n, "" if n == 1 or ru else "s")
    if x["slug"] == "golden-waltz":   # own chart (p. 68)
        spec = [("Base", t("50% of the element completed", "Выполнено 50% элемента"), "s50", 0), ("Level 1", t("75% completed **and** 1 Key Point", "75% **и** 1 Key Point"), "s75", 1),
                ("Level 2", t("75% completed **and** 2 Key Points", "75% **и** 2 Key Points"), "s75", 2), ("Level 3", t("90% completed **and** 3 Key Points", "90% **и** 3 Key Points"), "s90", 3),
                ("Level 4", t("100% without interruption **and** 4 Key Points", "100% без срыва **и** 4 Key Points"), "tot", 4)]
    else:
        spec = [("Base", t("50% of the steps completed", "Выполнено 50% шагов"), "s50", 0), ("Level 1", t("75% completed", "Выполнено 75%"), "s75", 0),
                ("Level 2", t("75% completed **and** 1 Key Point", "75% **и** 1 Key Point"), "s75", 1), ("Level 3", t("90% completed **and** 2 Key Points", "90% **и** 2 Key Points"), "s90", 2),
                ("Level 4", t("100% without interruption **and** 3 Key Points", "100% без срыва **и** 3 Key Points"), "tot", 3)]
    rows = []
    for lv, req, col, n in spec[:x["maxlv"] + 1]:
        need = _need(x, col, ru)
        kpw = ("%d Key Point" % n) + ("" if n == 1 else "s")
        rows.append([lv, req, need + (("" if not n else (" — " + ("плюс " if ru else "plus ") + kpw) if " · " in need else " + " + kpw))])
    return rows

import re as _re
def _ru_steps(st):
    st = st.replace("Sequences 1 and 2", "Посл. 1 и 2").replace("Sequence ", "Посл. ")
    st = _re.sub(r"(?<![-\w])Steps\b", "шаги", st); return _re.sub(r"(?<![-\w])Step\b", "шаг", st)

def page(d, ru=False):
    t = (lambda en, r: r) if ru else (lambda en, r: en)
    x = DX[d["slug"]]; pg = d["pg"]; pre = PRE[d["slug"]]; lvl = d["lvl"]; name = d["name"]
    comb = d["kind"] == "c"; pde = d["slug"] in ("westminster-waltz", "golden-waltz")
    if comb:
        ev = (t("Pattern Dance Element of the %s Combined Rhythm Dance" % lvl, "Pattern Dance Element в Rhythm Dance вида %s Combined" % lvl) if pde
              else t("Pattern Dance of the %s Combined event (first segment)" % lvl, "Pattern Dance вида %s Combined (первый сегмент)" % lvl))
        who = CT[lvl][1 if ru else 0] + ". (p. 9)"
    else:
        ev = t("%s Shadow Dance — two skaters side by side; a skater may enter only one Shadow Dance event" % lvl, "Shadow Dance уровня %s — два фигуриста рядом; участвовать можно только в одном виде Shadow Dance" % lvl)
        who = shadow_test(lvl)[1 if ru else 0] + ". (p. 7)"
    bpm = x["bpm"]
    tempo = (t("at least %s beats per minute, consistent tempo, 3/4 or 6/8 time" % bpm.split()[-1], "не меньше %s ударов в минуту, ровный темп, 3/4 или 6/8" % bpm.split()[-1]) if pde
             else t("%s beats per minute" % bpm, "%s ударов в минуту" % bpm))
    meas = lambda s: s.replace("of 4 beats", "по 4 доли").replace("of 6 beats", "по 6 долей") if ru else s
    glance = [(t("Event", "Вид"), ev + (" (pp. 7, %d)" % pg if not comb else " (pp. 8, %d)" % pg)),
              (t("Who can enter", "Кто может участвовать"), who),
              (t("What is skated", "Что катают"), d["skate"][1 if ru else 0] + ". (p. %d)" % pg),
              (t("Tempo", "Темп"), tempo + " (p. %d)" % pg)]
    if x["meas"] != "—": glance.append((t("Measures per sequence", "Тактов в последовательности"), meas(x["meas"]) + " (p. %d)" % pg))
    if x["tmin"] != "—": glance.append((t("Sequence time", "Время последовательности"), t("minimum %s · maximum %s", "минимум %s · максимум %s") % (x["tmin"], x["tmax"]) + " (p. %d)" % pg))
    else: glance.append((t("Time limit", "Ограничение времени"), t("one full %s in no more than %s" % ("section" if d["slug"] == "golden-waltz" else "sequence", x["tmax"]),
                                                                    "одна полная %s — не дольше %s" % ("секция" if d["slug"] == "golden-waltz" else "последовательность", x["tmax"])) + " (p. %d)" % pg))
    if x["overall"] != "—": glance.append((t("Maximum skating time", "Максимальное время катания"), x["overall"] + t(" — the maximum overall time on the diagram", " — максимальное общее время на схеме") + " (pp. 8, %d)" % pg))
    else: glance.append((t("Segment", "Сегмент"), d["seg"][1 if ru else 0] + " (p. 8)"))
    glance += [(t("Maximum level", "Максимальный уровень"), "Level %d (p. %d)" % (x["maxlv"], pg)), (t("Dance code", "Код танца"), d["code"] + " (p. %d)" % pg)]
    secs = [sec(pre + "-glance", t("At a glance", "Коротко"), pg, kv(glance, pg))]
    blocks = []
    for file, le, lr in d["figs"]:
        lab = lr if ru else le
        what = "%s (%s)" % (name, lab) if lab else name
        blocks.append({"k": "figure", "src": "assets/diagrams/usfs/%s.svg" % file, "page": pg,
                       "alt": t("%s pattern dance diagram from the 2027 USFS Solo Dance Series Handbook" % what, "Схема pattern dance %s из 2027 USFS Solo Dance Series Handbook" % what),
                       "caption": t("%s — pattern diagram from p. %d of the 2027 Solo Dance Series Handbook (V2), redrawn as SVG by Krigor Studio. The PDF always prevails. (p. %d)" % (what, pg, pg),
                                    "%s — схема с p. %d 2027 Solo Dance Series Handbook (V2), перерисована в SVG Krigor Studio. Приоритет всегда у PDF. (p. %d)" % (what, pg, pg))})
    if "A-Steps" in d["skate"][0] or "B-Steps" in d["skate"][0]:
        blocks.append(note(t("A-Steps are the steps marked “Woman’s” or “Follow” on the diagram; B-Steps are those marked “Man’s” or “Lead”. (p. 45)",
                             "A-Steps — шаги, отмеченные на схеме как «Woman’s» или «Follow»; B-Steps — «Man’s» или «Lead». (p. 45)"), None))
    if d["slug"] == "tango-fiesta-shadow":
        blocks.append(note(t("The Shadow Tango Fiesta uses the same diagram as the Juvenile Combined [link:%s/tango-fiesta|Tango Fiesta]. (pp. 64, 71)" % BASE,
                             "Shadow Tango Fiesta катается по той же схеме, что и [link:%s/tango-fiesta|Tango Fiesta] у Juvenile Combined. (pp. 64, 71)" % BASE), None))
    secs.append(sec(pre + "-diagram", t("Diagram", "Схема"), pg, *blocks))
    # Key Points
    if comb:
        multi = any(g for g, _, _ in d["groups"])
        rows = []
        for ge, gr, kps in d["groups"]:
            for i, (st, fe, fr) in enumerate(kps):
                r = ["Key Point %d" % (i + 1), st if not ru else _ru_steps(st), fr if ru else fe]
                rows.append(([gr if ru else ge] if multi else []) + r)
        head = ([t("Part", "Часть")] if multi else []) + ["Key Point", t("Steps", "Шаги"), t("Features", "Что проверяют")]
        kp_blocks = [table(head, rows, pg, caption=t("Key Points of the %s, as on the diagram page" % name, "Key Points танца %s — как на странице схемы" % name))]
    else:
        rows = [["Key Point 1", t("Cross Tracking between Steps " + d["ct"], CT_RU % d["ct"].replace("in Section 1 and Steps", "в секции 1 и шагами").replace("in Section 2", "в секции 2")),
                 t("the partners cross each other’s track on the end pattern, once per sequence or section (p. 22)", "партнёры меняются дорожками на торце — один раз за последовательность или секцию (p. 22)")],
                ["Key Point 2", t("Correct Distance", "Правильная дистанция"),
                 t("no more than two arm lengths apart, between the nearer shoulders, for at least 50% of the sequence or section (p. 22)", "не дальше двух длин руки (между ближними плечами) не меньше 50% последовательности или секции (p. 22)")]]
        if d["req"]:
            rows.append(["Key Point 3", t("Correct Required Turn/Steps — by both partners", "Правильные Required Turn/Steps — у обоих партнёров"),
                         t("correct turns, edges, foot placement and timing; a “No” or “Timing” for either partner means the Key Point is not met (pp. 22, %d)" % pg,
                           "правильные повороты, рёбра, постановка ноги и тайминг; «No» или «Timing» у любого из партнёров — Key Point не засчитан (pp. 22, %d)" % pg)])
        kp_blocks = [table(["Key Point", t("What", "Что"), t("Features", "Что проверяют")], rows, pg, caption=t("Key Points of the %s (Shadow Dance)" % name, "Key Points танца %s (Shadow Dance)" % name))]
        if d["req"]:
            kp_blocks.append(table([t("Part", "Часть"), t("Required Turn/Steps", "Required Turn/Steps")],
                                   [[pr if ru else pe, st.replace("Steps", "Шаги").replace("Step", "Шаг").replace("two full rotations", "два полных оборота") if ru else st] for pe, pr, st in d["req"]], pg,
                                   caption=t("Required Turn/Steps (Key Point 3)", "Required Turn/Steps (Key Point 3)")))
    kp_blocks.append(table([t("Part", "Часть"), t("Steps", "Шаги"), t("No. of steps", "Всего шагов"), "Base (50%)", "75%", "90%"],
                           [[(PART_RU if ru else PART_EN).get(a, a), b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], pg,
                           caption=t("Steps needed for each level threshold", "Сколько шагов нужно для каждого порога")))
    lvl_pg = 68 if d["slug"] == "golden-waltz" else (63 if comb else 69)
    kp_blocks.append(table([t("Level", "Уровень"), t("Requirement", "Требование"), t("Steps needed", "Нужно шагов")], level_rows(x, ru), lvl_pg,
                           caption=t("How the level is called (up to Level %d)" % x["maxlv"], "Как определяется уровень (до Level %d)" % x["maxlv"]) +
                                   (t(" — the Golden Waltz has its own chart", " — у Golden Waltz своя таблица") if d["slug"] == "golden-waltz" else "")))
    lb = [t("A Key Point counts only when it is called **Yes**. (p. 20)", "Key Point засчитывается, только если он отмечен **Yes**. (p. 20)"),
          t("Interruption: −1 level for one measure or less (“<”), −2 levels for more (“<<”); an interruption cannot drop the level below Level 1 if 75%% of the dance has been completed. (p. %d)" % (63 if comb else 69),
            "Срыв: −1 уровень за срыв не длиннее такта («<»), −2 уровня — длиннее («<<»); если выполнено 75%% танца, срыв не опускает уровень ниже Level 1. (p. %d)" % (63 if comb else 69))]
    if not comb:
        lb.append(t("Shadow Dance: the percentage of steps is counted on the partner who completes fewer steps, and a step counts only if both partners skate it. (p. 22)",
                    "Shadow Dance: процент шагов считается по партнёру, выполнившему меньше шагов; шаг засчитывается, только если его сделали оба. (p. 22)"))
    kp_blocks.append(bullets(lb, 20))
    secs.append(sec(pre + "-kp", t("Key Points and levels", "Key Points и уровни"), pg, *kp_blocks))
    mus = []
    if not pde:
        mus = [t("Skater’s Choice music at %s beats per minute, in the style of the dance. (pp. 8, %d)" % (bpm, pg), "Музыка Skater’s Choice в темпе %s ударов в минуту и в стиле танца. (pp. 8, %d)" % (bpm, pg)),
               t("The Referee times one sequence from beat one to beat one of the next measure: %s – %s. (pp. 86, %d)" % (x["tmin"], x["tmax"], pg),
                 "Рефери засекает одну последовательность от первой доли до первой доли следующего такта: %s – %s. (pp. 86, %d)" % (x["tmin"], x["tmax"], pg)),
               t("Skating time is measured from the first movement to the final stop: at most %s. (pp. 8, %d)" % (x["overall"], pg),
                 "Время катания — от первого движения до финальной остановки: не больше %s. (pp. 8, %d)" % (x["overall"], pg))]
    mus += [e[1 if ru else 0] for e in d["extra"] if "Music" in e[0] or "full" in e[0]]
    other = [e[1 if ru else 0] for e in d["extra"] if not ("Music" in e[0] or "full" in e[0])]
    if other: secs[2]["blocks"].insert(-1, bullets(other, pg))
    link = ("[link:%s/%s|%s]" % (BASE, lvl.lower(), t("%s level page" % lvl, "страница уровня %s" % lvl)) if comb
            else "[link:%s/shadow-dance|%s]" % (BASE, t("Shadow Dance rules", "правила Shadow Dance")))
    secs.append(sec(pre + "-music", t("Music and timing", "Музыка и время"), 8, bullets(mus, 8),
        note(t("Check your track in the [link:%s/music-calculator#dance-%s|music tempo calculator] — %s is preselected. More: %s, [link:%s/pattern-dances|pattern dance catalog]."
               % (BASE, d["slug"], name, link, BASE),
               "Проверьте трек в [link:%s/music-calculator#dance-%s|калькуляторе темпа музыки] — %s уже выбран. Ещё: %s, [link:%s/pattern-dances|каталог pattern dances]."
               % (BASE, d["slug"], name, link, BASE)), None)))
    kindw = t("Combined" if comb else "Shadow Dance", "Combined" if comb else "Shadow Dance")
    title = (t("%s — %s %s, 2027 Solo Dance Series" % (name, lvl, "Combined " + ("Rhythm Dance PDE" if pde else "pattern dance") if comb else "Shadow Dance"),
               "%s — %s %s, 2027 Solo Dance Series" % (name, lvl, "Combined " + ("PDE в Rhythm Dance" if pde else "pattern dance") if comb else "Shadow Dance")))
    lead = t("The %s %s of the 2027 USFS Solo Dance Series on one page: the %s diagram, what is skated, Key Points, the steps needed for each level and the timing." % (lvl, "Combined " + ("Rhythm Dance pattern element" if pde else "pattern dance") if comb else "Shadow Dance", name),
             "%s уровня %s в 2027 USFS Solo Dance Series на одной странице: схема %s, что катают, Key Points, сколько шагов нужно для каждого уровня и тайминг." % (("Pattern Dance Element в Rhythm Dance" if pde else "Pattern dance") + " Combined" if comb else "Shadow Dance", lvl, name))
    out = {"title": title, "lead": lead, "sections": secs}
    if not ru: out.update({"slug": d["slug"], "short": name, "pages": (pg, pg)})
    return out

PAGES = [page(d) for d in M]
PAGES_RU = {d["slug"]: page(d, ru=True) for d in M}

def _faq(d, ru):
    x = DX[d["slug"]]; t = (lambda en, r: r) if ru else (lambda en, r: en); n = d["name"]; pg = d["pg"]
    if d["kind"] == "c":
        kps = "; ".join(("%s: " % (g[1] if ru else g[0]) if g[0] else "") + ", ".join(s for s, _, _ in g[2]) for g in d["groups"])
        kpa = t("%s. Features: %s. Maximum level: Level %d. (p. %d)" % (kps, F_EN, x["maxlv"], pg), "%s. Что проверяют: %s. Максимальный уровень — Level %d. (p. %d)" % (kps, F_RU, x["maxlv"], pg))
    else:
        kpa = t("Key Point 1: Cross Tracking between Steps %s. Key Point 2: Correct Distance (no more than two arm lengths for at least 50%%)." % d["ct"],
                "Key Point 1: Cross Tracking между шагами %s. Key Point 2: правильная дистанция (не больше двух длин руки не меньше 50%%)." % d["ct"].replace("in Section 1 and Steps", "в секции 1 и шагами").replace("in Section 2", "в секции 2"))
        if d["req"]: kpa += t(" Key Point 3: the Required Turn/Steps by both partners.", " Key Point 3: Required Turn/Steps у обоих партнёров.")
        kpa += t(" Maximum level: Level %d. (pp. 22, %d)" % (x["maxlv"], pg), " Максимальный уровень — Level %d. (pp. 22, %d)" % (x["maxlv"], pg))
    timing = (t("%s beats per minute; one sequence takes %s – %s; the maximum skating time is %s. (p. %d)" % (x["bpm"], x["tmin"], x["tmax"], x["overall"], pg),
                "%s ударов в минуту; одна последовательность — %s – %s; максимальное время катания — %s. (p. %d)" % (x["bpm"], x["tmin"], x["tmax"], x["overall"], pg)) if x["tmin"] != "—"
              else [e[1 if ru else 0] for e in d["extra"] if "Music" in e[0]][0] + " " + [e[1 if ru else 0] for e in d["extra"] if "full" in e[0]][0])
    return [(t("What is skated in the %s at the 2027 Solo Dance Series?" % n, "Что катают в %s на 2027 Solo Dance Series?" % n), d["skate"][1 if ru else 0] + ". (p. %d)" % pg),
            (t("What are the Key Points of the %s?" % n, "Какие Key Points у %s?" % n), kpa),
            (t("What tempo and timing does the %s have?" % n, "Какой темп и тайминг у %s?" % n), timing)]
FAQ = {d["slug"]: _faq(d, False) for d in M}
FAQ_RU = {d["slug"]: _faq(d, True) for d in M}
