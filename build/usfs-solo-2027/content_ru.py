# -*- coding: utf-8 -*-
"""Russian versions of the USFS 2027 Solo Dance pages — same structure as content.py, block for block.
build.py renders EN and RU with the same code and pairs them by position (ids, table cells); a structural
mismatch stops the build. Style: USFS/ISU terms stay in English (Pattern Dance, Free Dance, Key Point,
Level, Base, Series, Section, test and element names), the rest is Russian. Juvenile lives in i18n_ru.py."""
import re
from content import sec, p, bullets, kv, table, note, DOC
from content import CALC

PAGES = {}

# ------------------------------------------------------------------ shared pieces
def lvl_table(max_level, steps, page=21):
    b, s75, s90, tot = steps
    rows = [["Base", "Выполнено 50% Pattern Dance Element", str(b)],
            ["Level 1", "Выполнено 75%", str(s75)],
            ["Level 2", "Выполнено 75% **и** правильно исполнен 1 Key Point", "%d + 1 Key Point" % s75]]
    if max_level >= 3: rows.append(["Level 3", "Выполнено 90% **и** правильно исполнены 2 Key Points", "%d + 2 Key Points" % s90])
    if max_level >= 4: rows.append(["Level 4", "Выполнено 100% без срыва **и** правильно исполнены 3 Key Points", "%d + 3 Key Points" % tot])
    return table(["Уровень", "Требование", "Нужно шагов (из %d в последовательности)" % tot], rows, page, caption="Как определяется уровень (до Level %d)" % max_level)

PD_NOTES = lambda page: bullets([
    "[new] Срыв (interruption) может снизить уровень вплоть до Base, даже если пройдено 75% схемы: −1 Level за срыв не длиннее одного такта («<»), −2 Levels — длиннее такта («<<»). (pp. 5, 20)",
    "Последовательность, в которой выполнено меньше 50% шагов, не засчитывается. (p. 20)",
    "Касание льда рукой (руками) в любой момент pattern dance — запрещённый элемент. (p. 6)",
], page)

DED_ROWS = [["Падение", "−1.0 за падение"], ["Нарушение времени программы", "−1.0 за каждые 5 с недобора или перебора"], ["Темп Pattern Dance / PDE", "−1.0"],
            ["Затянутый Edge Element (короткий > 8 с, комбинация > 13 с)", "−1.0"], ["Опоздание со стартом (30 с – 1 мин)", "−1.0"],
            ["Часть костюма / украшение упало на лёд", "−1.0"], ["Нарушение по костюму / реквизиту (большинством панели)", "−1.0"],
            ["Требования к музыке (большинством панели)", "−2.0"], ["Ограничения хореографии, напр. остановки (большинством панели)", "−1.0"],
            ["Лишний элемент (ExEl)", "−1.0"], ["Остановка программы 10–20 с / 20–30 с / 30–40 с", "−1.0 / −2.0 / −3.0"],
            ["**Запрещённый элемент / движение / поза**", "−2.0"]]
HALF = ["−0.5 за падение", "−0.5 за каждые 5 с", "−0.5", "−0.5", "−0.5", "−0.5", "−0.5", "−1.0", "−0.5", "−0.5", "−0.5 / −1.0 / −1.5", "**−2.0** (не делится пополам)"]
def deductions(level_name, half=True):
    if not half:
        return table(["Вычет", level_name], DED_ROWS, 96, caption="Вычеты — полные значения (pp. 96–97)")
    return table(["Вычет", "Значение Junior/Senior", level_name], [r + [h] for r, h in zip(DED_ROWS, HALF)], 96,
                 caption="Значения %s = половина таблицы, кроме запрещённых элементов (pp. 91, 96)" % level_name)

HALF_NOTE = note("Колонка с половинными значениями — наш расчёт по правилу Handbook: вычеты для Pre-Juvenile–Novice составляют «половину обычных вычетов Junior/Senior», а запрещённые элементы остаются −2.0. (pp. 91, 96)", 96)
FD_MUSIC = "В музыке должен быть ритмичный бит (до 10 с без бита в начале или в конце и ещё 10 с внутри программы). Вокал разрешён; музыка должна подходить танцам на льду как спортивной дисциплине."
EDGE_SHORT = "Один Short Edge Element, удержание **3–8 секунд**. Типы: Spiral, Crouch, Spread Eagle, Ina Bauer."
SPIN = "Одно Dance Spin на месте, на одной ноге, со сменой ноги или без. Вращения прыжком и заход прыжком запрещены."
SQTW = "Два твизла подряд, [new] между ними до **двух** шагов (было — один). Каждый толчок, самокатный толчок, подскок или перенос веса на двух ногах считается шагом."
def fd_rows(dur, extra): return [["Длительность и музыка", dur + " " + FD_MUSIC]] + extra
NEW_ITEMS = lambda pg: [
    "Срыв в Pattern Dance может снизить уровень до Base. (p. 5)",
    "Музыка и тема программы должны соответствовать возрасту — для Novice и младше. (p. 4)"]

# ------------------------------------------------------------------ PRE-JUVENILE
PAGES["pre-juvenile"] = {
  "title": "Pre-Juvenile Free Dance (пилотный вид) — 2027 Solo Dance Series",
  "lead": "Пилотный вид 2027 года: один Free Dance 1:30 для фигуристов младше 13 лет. Без регистрации в Series, без финала и без национального рейтинга.",
  "sections": [
    sec("pj-glance", "Коротко", 10,
      kv([("Сегменты", "Только Free Dance, **1:30 ± 10 секунд**."),
          ("Статус", "Пилотная программа на соревнованиях Series в 2027. На National Solo Dance Final не проводится; регистрация в Series не нужна; национальный рейтинг не публикуется. (p. 4)"),
          ("Возраст", "На **1 января 2027** фигуристу не должно исполниться **13 лет**. (p. 9)"),
          ("Максимальный уровень", "Level 1"),
          ("Разминка", "3 минуты, до 8 фигуристов в группе. (p. 85)"),
          ("Вычеты", "Половина значений Junior/Senior — кроме запрещённых элементов, за них по-прежнему −2.0.")], 10)),
    sec("pj-elig", "Кто может участвовать", 9,
      table(["Должен быть сдан", "НЕ должен быть сдан"], [
        ["Требований по тестам нет", "• тест Pre-Silver Pattern Dance или выше\n• тест Free Dance выше Bronze\n• тест Skating Skills Silver или выше"]], 9,
        caption="Требования по тестам (тесты standard track; сольные или парные)"),
      bullets(["Статус Pre-Juvenile определяется **на 1 апреля 2027**. (p. 9)"], 9)),
    sec("pj-fd", "Требования к Free Dance", 10,
      table(["Элемент", "Требование"], fd_rows("1:30 ± 10 с.", [
        ["Элемент на ребре (Edge Element)", EDGE_SHORT], ["Вращение (Dance Spin)", SPIN],
        ["Choreographic Character Step Sequence (ChSt)", "По **короткой оси**, начинается с остановки или скольжения-торможения, от борта до борта.\nНельзя касаться льда ничем, кроме лезвий (или одного колена).\n[new] Разрешена одна retrogression или петля."],
        ["Sequential Twizzles (SqTw)", "Два твизла подряд, между ними до двух шагов."],
        ["Максимальный уровень", "Level 1"]]), 10)),
    sec("pj-ded", "Вычеты для Pre-Juvenile", 96, deductions("Pre-Juvenile"), HALF_NOTE),
  ]}

# ------------------------------------------------------------------ INTERMEDIATE
PAGES["intermediate"] = {
  "title": "Intermediate Combined Event — 2027 Solo Dance Series",
  "lead": "Pattern Dance (Foxtrot, A- и B-Steps) + Free Dance 1:50 с одним дополнительным хореографическим элементом. Допуск, Key Points, уровни до 3 и вычеты.",
  "sections": [
    sec("int-glance", "Коротко", 12,
      kv([("Сегменты", "Pattern Dance + Free Dance. Результаты двух сегментов суммируются."),
          ("Pattern Dance", "**Foxtrot**, 2 последовательности: последовательность 1 — A-Steps, последовательность 2 — B-Steps. Максимум **Level 3**."),
          ("Free Dance", "**1:50 ± 10 секунд**. Шесть обязательных элементов. Максимум **Level 3**."),
          ("Музыка", "Для Pattern Dance — по выбору фигуриста (100 BPM ± 2, в стиле фокстрота); для Free Dance — любая музыка с ритмичным битом."),
          ("Разминка", "Pattern Dance и Free Dance: 3 минуты, до 8 фигуристов в группе. (p. 85)"),
          ("Финал", "Лучшие 6 в каждой Section (по сумме баллов IJS) приглашаются на National Solo Dance Final — при условии минимум 2 соревнований Series в этом виде. (p. 4)"),
          ("Вычеты", "Половина значений Junior/Senior — кроме запрещённых элементов, за них по-прежнему −2.0.")], 12)),
    sec("int-elig", "Кто может участвовать", 9,
      table(["Должен быть сдан (любой из)", "НЕ должен быть сдан"], [
        ["Тест Bronze Pattern Dance\n— или —\nтест Pre-Silver Free Dance", "• тест Pre-Gold Pattern Dance или выше\n• тест Free Dance выше Silver\n• тест Skating Skills Gold"]], 9,
        caption="Требования по тестам (тесты standard track; сольные или парные)"),
      bullets(["Уровень тестов определяется **на 1 апреля 2027** или на день подачи регистрации в Series — по более ранней дате. (p. 9)",
               "Можно **выступить на один уровень выше**; если фигурист уже выступал на каком-то уровне в прошлых Series, уровень ниже закрыт. (p. 5)"], 9)),
    sec("int-pd", "Pattern Dance: Foxtrot", 65,
      kv([("Последовательности", "2 последовательности: последовательность 1 — **A-Steps**, последовательность 2 — **B-Steps** (рисунок по выбору)"),
          ("Темп", "100 ударов в минуту ± 2 · фокстрот 4/4 · 7 тактов по 4 доли в последовательности"),
          ("Время последовательности", "минимум 0:16.5 · максимум 0:17.1"),
          ("Максимальное время катания", "1:10"),
          ("Key Point 1", "Последовательность 1, A-Steps 5–6 (**CR-LFO3, RBO**) · последовательность 2, B-Steps 3–4b (**LFO, CR-RFO3, LBO**)"),
          ("Key Point 2", "Последовательности 1 и 2, шаги 13–14 (**LFI, RFI**)"),
          ("Признаки Key Point", "Правильные повороты, рёбра, постановка ноги и тайминг; дополнительный признак — правильные cross rolls"),
          ("Максимальный уровень", "Level 3")], 65),
      lvl_table(3, (7, 11, 13, 14)), PD_NOTES(20)),
    sec("int-fd", "Требования к Free Dance", 12,
      table(["Элемент", "Требование"], fd_rows("1:50 ± 10 с.", [
        ["Элемент на ребре (Edge Element)", EDGE_SHORT], ["Вращение (Dance Spin)", SPIN],
        ["Choreographic Character Step Sequence (ChSt)", "По **длинной оси**, начинается с остановки или скольжения-торможения, от борта до борта.\n[new] Теперь разрешена одна retrogression или петля.\n[new] Намеренное касание льда рукой (руками) — запрещённый элемент."],
        ["Sequential Twizzles (SqTw)", SQTW],
        ["Один дополнительный хореографический элемент", "На выбор: Choreographic Sliding Movement (ChSl), Spinning Movement (ChSp) или Twizzling Movement (ChTw)."],
        ["Максимальный уровень", "Level 3"]]), 12),
      note("Если ChSt нет среди первых двух исполненных хореографических элементов, второй получает символ * (не по требованиям); ChSt, исполненная позже, не идентифицируется. (p. 12)", 12, kind="rule")),
    sec("int-new", "Что изменилось для Intermediate в 2027", 12,
      bullets(["ChSt: разрешена одна retrogression или петля; прежний запрет на остановки, retrogressions и петли зачёркнут. (p. 12)",
               "SqTw: между твизлами до двух шагов вместо одного. (p. 12)",
               "Остановки в ChSt: лимит 5 секунд для всех уровней — исключение для Juvenile и Intermediate зачёркнуто. (p. 38)",
               "Запрещённые элементы: −2.0 во всех категориях. (pp. 41, 96)"] + NEW_ITEMS(12), 12)),
    sec("int-ded", "Вычеты для Intermediate", 96, deductions("Intermediate"), HALF_NOTE),
  ]}

# ------------------------------------------------------------------ NOVICE
PAGES["novice"] = {
  "title": "Novice Combined Event — 2027 Solo Dance Series",
  "lead": "Pattern Dance (Paso Doble + хореографический выход) + Free Dance 2:20 с дорожкой Style B и двумя хореографическими элементами. До Level 4.",
  "sections": [
    sec("nov-glance", "Коротко", 13,
      kv([("Сегменты", "Pattern Dance + Free Dance. Результаты двух сегментов суммируются."),
          ("Pattern Dance", "**Paso Doble**, 2 последовательности (A-Steps, затем B-Steps) **+ Choreographic Exit Element**. Максимум **Level 4**."),
          ("Free Dance", "**2:20 ± 10 секунд**, минимум одна заметная смена темпа/ритма и выражения. Максимум **Level 4**."),
          ("Разминка", "Pattern Dance: 3 минуты, до 8 в группе. Free Dance: 3 минуты, до 6 в группе. (p. 85)"),
          ("Финал", "Лучшие 6 в каждой Section приглашаются на National Solo Dance Final — при условии минимум 2 соревнований Series в этом виде. (p. 4)"),
          ("Вычеты", "Половина значений Junior/Senior — кроме запрещённых элементов, за них по-прежнему −2.0. Лишний элемент −0.5.")], 13)),
    sec("nov-elig", "Кто может участвовать", 9,
      table(["Должен быть сдан (любой из)", "НЕ должен быть сдан"], [
        ["Минимум один танец теста Silver Pattern Dance\n— или —\nтест Silver Free Dance", "Ограничений нет"]], 9,
        caption="Требования по тестам (тесты standard track; сольные или парные)"),
      bullets(["Уровень тестов определяется **на 1 апреля 2027** или на день подачи регистрации в Series — по более ранней дате. (p. 9)"], 9)),
    sec("nov-pd", "Pattern Dance: Paso Doble + хореографический выход", 66,
      kv([("Последовательности", "2 последовательности: последовательность 1 — **A-Steps**, последовательность 2 — **B-Steps**, затем Choreographic Exit Element"),
          ("Темп", "112 ударов в минуту ± 2 · пасодобль 4/4 · 8 тактов по 4 доли в последовательности"),
          ("Время последовательности", "минимум 0:16.8 · максимум 0:17.5"),
          ("Максимальное время катания", "1:10"),
          ("Key Point 1", "Посл. 1, A-Steps 3–6 (**RBO, LBI-Ch, RBO, LBI-Ch**) · посл. 2, B-Steps 3–6 (**LFO, RFI-Ch, LFO, RFI-Ch**)"),
          ("Key Point 2", "Посл. 1, A-Steps 12–17 (**XB-LBI, RBO, XB-LBI, RBO, XF-LFI, RFI**) · посл. 2, B-Steps 12–18 (**XF-RFI, LFO, RFI-Pr, XB-LFO OpCSt, RBO, LBI, RBO**)"),
          ("Key Point 3", "Последовательности 1 и 2, шаги 25–28 (**LFO, CR-RFO, CR-LFO, CR-RFO-SwR**). Open C Step во 2-й последовательности не входит в Key Point."),
          ("Признаки Key Point", "Правильные повороты, рёбра, постановка ноги и тайминг"),
          ("Choreographic Exit Element", "Один из: Choreographic Sliding Movement (ChSl), Spinning Movement (ChSp) или Twizzling Movement (ChTw). Должен передавать характер пасодобля, иначе GOE не выше −1; повторять его в Free Dance нельзя."),
          ("Максимальный уровень", "Level 4")], 66),
      lvl_table(4, (14, 21, 25, 28)), PD_NOTES(20)),
    sec("nov-fd", "Требования к Free Dance", 13,
      table(["Элемент", "Требование"], fd_rows("2:20 ± 10 с. Минимум одна заметная смена темпа/ритма и выражения (плавная или резкая).", [
        ["Элемент на ребре (Edge Element)", EDGE_SHORT], ["Вращение (Dance Spin)", SPIN],
        ["Дорожка шагов (Style B)", "Одна: Midline, Diagonal или Circular. Должна сохранять основную форму рисунка и отличаться от рисунка ChSt, если выбрана ChSt. Нельзя: остановки, петли, retrogressions."],
        ["Sequential Twizzles (SqTw)", SQTW],
        ["Два хореографических элемента", "Два разных на выбор: Choreographic Character Step Sequence (старт с остановки/торможения; [new] разрешена одна retrogression или петля), Sliding Movement, Spinning Movement, Twizzling Movement. Элемент, исполненный как выход из Paso Doble, повторять нельзя — повтор получает * и не оценивается."],
        ["Максимальный уровень", "Level 4"]]), 13),
      note("В ChSt контролируемое касание льда любой частью тела разрешено для Novice, Junior и Senior. (p. 38)", 38, kind="rule")),
    sec("nov-new", "Что изменилось для Novice в 2027", 13,
      bullets(["SqTw: между твизлами до двух шагов вместо одного. (p. 13)",
               "ChSt (как хореографический элемент): разрешена одна retrogression или петля. (p. 13)",
               "Запрещённые элементы: −2.0 во всех категориях, включая Novice. (pp. 41, 96)"] + NEW_ITEMS(13), 13)),
    sec("nov-ded", "Вычеты для Novice", 96, deductions("Novice"), HALF_NOTE),
  ]}

# ------------------------------------------------------------------ JUNIOR
FD_TAIL = " Минимум одна смена темпа/ритма и выражения."
PAGES["junior"] = {
  "title": "Junior Combined Event — 2027 Solo Dance Series",
  "lead": "Rhythm Dance «Rhythm and Waltz» с Pattern Dance Element Westminster Waltz + Free Dance 3:00. Обязательные элементы, Key Points и вычеты.",
  "sections": [
    sec("jr-glance", "Коротко", 14,
      kv([("Сегменты", "Rhythm Dance + Free Dance. Результаты двух сегментов суммируются."),
          ("Rhythm Dance", "**2:50 ± 10 секунд**. Тема «Rhythm and Waltz». PDE: **Westminster Waltz** (1WW + 2WW)."),
          ("Free Dance", "**3:00 ± 10 секунд**. Порядок выхода — обратный результатам Rhythm Dance. (p. 3)"),
          ("Разминка", "4 минуты, до 6 фигуристов в группе. (p. 85)"),
          ("Большие соревнования", "Больше 18 фигуристов: вид делится на секции до 18 человек, судьи те же, финального раунда нет. (p. 3)"),
          ("Финал", "Лучшие 6 в каждой Section приглашаются на National Solo Dance Final — при условии минимум 2 соревнований Series в этом виде. (p. 4)"),
          ("Вычеты", "Полные значения (см. ниже).")], 14)),
    sec("jr-elig", "Кто может участвовать", 9,
      table(["Должен быть сдан (любой из)", "НЕ должен быть сдан"], [
        ["Минимум два танца теста Pre-Gold Pattern Dance\n— или —\nтест Pre-Gold Free Dance", "Ограничений нет"]], 9, caption="Требования по тестам")),
    sec("jr-rd", "Требования к Rhythm Dance", 14,
      table(["Элемент", "Требование"], [
        ["Длительность и музыка", "2:50 ± 10 с. [new] Тема **«Rhythm and Waltz»**: вальс любого стиля на 3/4 или 6/8 плюс минимум ещё один ритм и танцевальный стиль, поддерживающий идею. Ремиксы, каверы и музыка, созданная ИИ, разрешены; в начале до 5 с без бита; без агрессивных или оскорбительных слов. Нельзя катать в стиле Free Dance."],
        ["Элемент на ребре (Edge Element)", "Один Short Edge Element, удержание 3–8 секунд."],
        ["Дорожка шагов (Style B)", "Любой танцевальный ритм. Рисунок: **только Midline или Diagonal**. Без петель и retrogressions. Единственная разрешённая остановка (до 5 с) может быть в дорожке."],
        ["Sequential Twizzles (SqTw)", "Два твизла, между ними до **одного** шага. Признаки группы «C», заявленные здесь, нельзя повторять в Free Dance для уровня."],
        ["Pattern Dance Element", "[new] Одна последовательность **Westminster Waltz**, оценивается как две секции: 1WW (шаги 1–12) и сразу за ней 2WW (шаги 13–22). Шаг 1 — слева от судей и на первую долю музыкальной фразы. Любой вальс с постоянным темпом **не менее 162 BPM** (54 такта в минуту), 3/4 или 6/8. Рисунок по выбору."],
        ["Остановки", "Не больше 5 с на одном месте в начале и/или в конце. Внутри программы — одна полная остановка до 5 с. Вращательное движение на месте остановкой не считается."],
        ["Касание льда", "Касание льда руками — запрещённый элемент. Стояние или скольжение на двух коленях считается падением."],
      ], 14)),
    sec("jr-pde", "Westminster Waltz — Key Points", 67,
      table(["Секция", "Key Point", "Шаги"], [
        ["1WW", "Key Point 1", "A-Step 3 (LFOI)"], ["1WW", "Key Point 2", "A-Steps 5–7 (LFI OpCSt, RBI, LBO)"], ["1WW", "Key Point 3", "A-Steps 9–10b (LFO, CR-RFO3, LBO)"],
        ["2WW", "Key Point 1", "A-Steps 13–14 (RFI-SwRk, LBO)"], ["2WW", "Key Point 2", "A-Steps 16–19 (CR-LBO, RBI-Pr, Wd-LBI, RBO)"], ["2WW", "Key Point 3", "A-Step 22 (RFOI-SwR)"],
      ], 67, caption="Признаки: правильные повороты, рёбра, постановка ноги и тайминг · одна полная последовательность — не дольше 0:28.89"),
      lvl_table(4, (6, 9, 11, 12), page=21),
      note("Число шагов указано для секции 1 (12 шагов). В секции 2 — 10 шагов: 5 / 8 / 9 / 10. (p. 67)", 67, kind="rule"),
      note("USFS также опубликовала [link:%s|TI-схемы для PDE Junior и Senior] (справочно, от 1 ноября 2026, выложены 2 декабря). По Westminster Waltz они совпадают с Handbook: те же Key Points и то же число шагов. Добавлен контроль темпа: при 162 BPM за 15 секунд проходит 6,75 такта по 6 долей. В Handbook V2 эти «Junior and Senior PDE Timing Diagrams» добавлены последними страницами." % "TIURL", 100)),
    sec("jr-fd", "Требования к Free Dance", 15,
      table(["Элемент", "Требование"], [
        ["Длительность и музыка", "3:00 ± 10 с. " + FD_MUSIC + FD_TAIL],
        ["Элементы на ребре (Edge Elements)", "Либо **один Combination Edge Element** (всего не больше 13 с), **либо два разных типа Short Edge Elements** (не больше 8 с каждый; тип Spiral можно повторить один раз в другой позиции)."],
        ["Вращение (Dance Spin)", "Одно Dance Spin, минимум три оборота на одной ноге, со сменой ноги или без. Вращения прыжком и заход прыжком запрещены."],
        ["Дорожка шагов (Style B)", "Serpentine, Circular, Midline или Diagonal — рисунок, отличный от ChSt. Без остановок, петель и retrogressions."],
        ["One Foot Turns Sequence (OFT)", "Rocker, Bracket, Counter и Twizzle (одинарный твизл засчитывается для Levels 1–2, двойной — для 1–4). Если серия не заканчивается твизлом — это положительный признак GOE."],
        ["Solo Twizzle Series (SoTw)", "Два твизла, между ними **от 2 до 4 шагов**. Признаки группы «C», уже заявленные в Rhythm Dance, для уровня не учитываются."],
        ["Два хореографических элемента", "Два разных: Character Step Sequence ([new] разрешена одна retrogression или петля), Sliding, Spinning, Twizzling Movement (только после обязательных твизлов)."],
      ], 15)),
    sec("jr-ded", "Вычеты для Junior", 96, deductions("Junior / Senior", half=False)),
  ]}

# ------------------------------------------------------------------ SENIOR
PAGES["senior"] = {
  "title": "Senior Combined Event — 2027 Solo Dance Series",
  "lead": "Rhythm Dance «Rhythm and Waltz» с Golden Waltz и новым Creative Dance Element + Free Dance 3:30 с тремя соло-твизлами.",
  "sections": [
    sec("sr-glance", "Коротко", 16,
      kv([("Сегменты", "Rhythm Dance + Free Dance. Результаты двух сегментов суммируются."),
          ("Rhythm Dance", "**2:50 ± 10 секунд**. Тема «Rhythm and Waltz». PDE: **Golden Waltz** (A-Steps 33 → 20). Новое: **Creative Dance Element (CDE)**."),
          ("Free Dance", "**3:30 ± 10 секунд**. Порядок выхода — обратный результатам Rhythm Dance. (p. 3)"),
          ("Разминка", "4 минуты, до 6 фигуристов в группе. (p. 85)"),
          ("Финал", "Лучшие 6 в каждой Section приглашаются на National Solo Dance Final — при условии минимум 2 соревнований Series в этом виде. (p. 4)"),
          ("Вычеты", "Полные значения (см. ниже).")], 16)),
    sec("sr-elig", "Кто может участвовать", 9,
      table(["Должен быть сдан (любой из)", "НЕ должен быть сдан"], [["Тест Gold Pattern Dance\n— или —\nтест Gold Free Dance", "Ограничений нет"]], 9, caption="Требования по тестам")),
    sec("sr-rd", "Требования к Rhythm Dance", 16,
      table(["Элемент", "Требование"], [
        ["Длительность и музыка", "2:50 ± 10 с. [new] Тема **«Rhythm and Waltz»**: вальсовая часть на 3/4 или 6/8 плюс минимум ещё один ритм и танцевальный стиль. Ремиксы, каверы и музыка ИИ разрешены; в начале до 5 с без бита; без агрессивных или оскорбительных слов."],
        ["Элемент на ребре (Edge Element)", "Один Short Edge Element, удержание 3–8 секунд."],
        ["Дорожка шагов (Style B)", "[new] Рисунок: **Circular, только по часовой стрелке**. Без петель, retrogressions и остановок."],
        ["Sequential Twizzles (SqTw)", "Два твизла, между ними до **одного** шага. Признаки группы «C», заявленные здесь, нельзя повторять в Free Dance для уровня."],
        ["Creative Dance Element (CDE)", "[new] Любой танцевальный ритм/стиль. Начинается с короткой остановки или торможения, затем от борта до борта (в пределах 2 м от каждого борта) по любой оси. Для уровней нужны: танцевальная остановка до 5 с, скольжение (Choreographic Sliding Movement) в движении не меньше 2 с и подача на все четыре стороны катка. Петли и retrogressions разрешены. Касаться льда можно только во время скольжения."],
        ["Pattern Dance Element", "[new] **Golden Waltz**, с A-Step 33 (LFO, cross roll не обязателен) через рестарт до A-Step 20; старт справа от судей **за короткой осью**, на первую долю. Любой вальс с постоянным темпом **не менее 186 BPM**, 3/4 или 6/8. Рисунок по выбору."],
        ["Остановки", "Не больше 5 с на одном месте в начале и/или в конце. Внутри программы — одна короткая и одна полная остановка до 5 с, **только в CDE**."],
        ["Касание льда", "Намеренное касание льда рукой (руками) запрещено, кроме CDE. Стояние или скольжение на двух коленях считается падением, кроме разрешённого в CDE."],
      ], 16)),
    sec("sr-pde", "Golden Waltz — Key Points и уровни", 68,
      table(["Key Point", "Шаги"], [
        ["Key Point 1", "A-Steps 34–35 (RFI Sw OpSSt, LBO)"], ["Key Point 2", "A-Step 7 (CR-LBO-Tw1 / LBO-Sw)"],
        ["Key Point 3", "A-Step 15 (XB-LFI-Br)"], ["Key Point 4", "A-Step 20 (RFI3 / RBO3)"]], 68,
        caption="Признаки: правильные повороты, рёбра, постановка ноги и тайминг · одна секция — не дольше 0:33.87"),
      table(["Уровень", "Требование", "Нужно шагов (из 35)"], [
        ["Base", "Выполнено 50%", "18"], ["Level 1", "Выполнено 75% **и** 1 Key Point", "27 + 1 Key Point"],
        ["Level 2", "Выполнено 75% **и** 2 Key Points", "27 + 2 Key Points"], ["Level 3", "Выполнено 90% **и** 3 Key Points", "32 + 3 Key Points"],
        ["Level 4", "100% без срыва **и** 4 Key Points", "35 + 4 Key Points"]], 21, caption="[new] Отдельная таблица уровней для Golden Waltz (4 Key Points)"),
      note("[new] В Handbook V2 для 75% в Golden Waltz исправлено на **27** шагов (в V1 было 26). Теперь это совпадает с [link:TIURL|TI-схемой USFS для PDE Golden Waltz]. (p. 68)", 68, kind="rule"),
      note("Контроль темпа по той же TI-схеме: при 186 BPM за 15 секунд проходит 7,75 такта по 6 долей, а шесть тактов по 6 долей занимают не больше 0:11.61. Всё остальное (Key Points, 105 долей, 0:33.87 на секцию, старт справа от судей) совпадает с Handbook.", None)),
    sec("sr-cde", "Creative Dance Element — уровни", 37,
      table(["Уровень", "Требование"], [
        ["Base", "Короткая остановка или торможение, затем шаги и движения вдоль выбранной оси минимум до середины."],
        ["Level 1", "Требование 1: от борта до борта (в пределах 2 м от каждого борта)."],
        ["Level 2", "Level 1 + ещё одно требование (остановка · скольжение · подача на четыре стороны)."],
        ["Level 3", "Level 1 + ещё два требования."],
        ["Level 4", "Level 1 + все три требования."]], 37)),
    sec("sr-fd", "Требования к Free Dance", 17,
      table(["Элемент", "Требование"], [
        ["Длительность и музыка", "3:30 ± 10 с. " + FD_MUSIC + FD_TAIL],
        ["Элементы на ребре (Edge Elements)", "Либо **один Combination Edge Element + один Short Edge Element другого типа**, либо **три разных типа Short Edge Elements** (Spiral можно повторить один раз в другой позиции). Комбинация — не больше 13 с; короткий — не больше 8 с."],
        ["Вращение (Dance Spin)", "Одно Dance Spin, минимум три оборота на одной ноге. Вращения прыжком и заход прыжком запрещены."],
        ["Дорожка шагов (Style B)", "Serpentine, Circular, Midline или Diagonal — рисунок, отличный от ChSt. Без остановок, петель и retrogressions."],
        ["One Foot Turns Sequence (OFT)", "Rocker, Bracket, Counter, Twizzle (одинарный твизл: Levels 1–2, двойной: 1–4). [new] Твизл последним поворотом для уровня не учитывается."],
        ["Solo Twizzle Series (SoTw)", "[new] **Три твизла**, минимум **по четыре оборота**; между 1-м и 2-м — 2–4 шага, между 2-м и 3-м — до 1 шага. Для Levels 3–4 один из твизлов — на другой ноге; для Levels 2–4 — разные рёбра входа и два направления вращения."],
        ["Хореографические элементы", "Разные элементы из: Character Step Sequence ([new] разрешена одна retrogression или петля), Sliding, Spinning, Twizzling Movement (только после обязательных твизлов)."],
      ], 17),),
    sec("sr-ded", "Вычеты для Senior", 96, deductions("Junior / Senior", half=False)),
  ]}

# ================================================================== GUIDE PAGES
PAGES["whats-new-2027"] = {
  "title": "Что нового в 2027 — 2027 Solo Dance Series",
  "lead": "Все изменения правил 2027 Solo Dance Series одним списком: Rhythm и Free Dance, Shadow Dance, Pattern Dance и все виды.",
  "sections": [
    sec("new-how", "Как отмечены изменения", 3,
      p("В Handbook новые правила **подчёркнуты**, а отменённые **зачёркнуты**. Текст, изменённый в V2 (7 декабря 2026), напечатан красным. На наших страницах новые правила отмечены меткой [new] и страницей PDF. (p. 3)", 3)),
    sec("new-rdfd", "Rhythm Dance и Free Dance", 5,
      bullets([
        "Тема Rhythm Dance для Junior и Senior: **«Rhythm and Waltz»** — вальсовая часть на 3/4 или 6/8 плюс минимум ещё один ритм и танцевальный стиль. (p. 5)",
        "Pattern Dance Elements: **Westminster Waltz** у Junior, **Golden Waltz** у Senior. Дорожка типа Pattern Dance отменена. (p. 5)",
        "У Golden Waltz своя таблица уровней с **4 Key Points**, до Level 4. (pp. 5, 21)",
        "Дорожка в Rhythm Dance у Senior: **Circular, только по часовой стрелке**, без остановок. (p. 5)",
        "Новое у Senior: **Creative Dance Element (CDE)** с хореографическим скольжением. (pp. 5, 37)",
        "Соло-твизлы в Free Dance у Senior: **три твизла, минимум по четыре оборота**. (pp. 5, 17)",
        "Позиция Charlotte во вращениях: **45 градусов или меньше** между корпусом и опорной ногой (было «меньше 45»). (pp. 5, 24)",
        "Choreographic Character Step Sequence: теперь разрешена **одна retrogression или петля**. (pp. 5, 38)",
        "Новый символ **«e»**: хореографический элемент с ошибкой получает GOE на одну ступень ниже, максимум +4. (pp. 5, 40)",
      ], 5)),
    sec("new-shadow", "Shadow Dance", 5,
      bullets(["В Shadow Dance появились **уровни от Base до Level 4**: по проценту шагов, правильному cross tracking, расстоянию между партнёрами (не больше двух длин руки) и, начиная с Pre-Gold, по Key Point, правильно исполненному обоими партнёрами. (pp. 5, 22)"], 5)),
    sec("new-all", "Все виды", 5,
      bullets([
        "Pattern Dance: после срыва уровень теперь может опуститься до Base, даже если пройдено 75% схемы. (pp. 5, 46)",
        "Касание льда теперь **запрещённый элемент** (−2.0), а не хореографическое нарушение — кроме ChSl, ChSt (не для Juvenile и Intermediate) и CDE. (pp. 5, 41)",
        "Запрещённые элементы — −2.0 во всех категориях; сниженный −1.0 для Juvenile–Novice зачёркнут. (pp. 41, 96)",
        "Запрет США на любые иллюзии сохраняется. В International Solo Ice Dance (ISU) теперь разрешена иллюзия в один оборот. (p. 5)",
        "Все pattern dances на 2027 — новые. (pp. 6–7, 46–77)",
        "Pre-Gold Pattern Dance: **три Key Points**, оценка до Level 4. (pp. 5, 57)",
        "Sequential Twizzles (Pre-Juvenile–Novice): между твизлами до **двух** шагов. (pp. 10–13)",
        "Музыка и тема программы должны соответствовать возрасту — для Novice и младше. (p. 4)",
        "Наушники и вкладыши запрещены на любых тренировках и разминках Series — возможна дисквалификация. (p. 4)",
        "Фигурист может выступать только в одном виде Shadow Dance. (p. 7)",
        "Pre-Juvenile Free Dance проводится как пилотный вид на соревнованиях Series. (p. 4)",
        "Series Officials’ Manual теперь входит в Handbook (Appendix F). (p. 5)",
      ], 5)),
    sec("new-v2", "Исправления в Handbook V2 (7 декабря 2026)", 4,
      bullets([
        "Отказ от приглашения в финал: как можно скорее сообщите в Skating Programs, чтобы пригласить следующего по списку. (p. 4)",
        "Senior Free Dance: **два (2)** разных хореографических элемента (в V1 было напечатано «Three (2)»). (p. 17)",
        "Уровни твизлов: первая таблица теперь относится к видам **Pre-Juvenile – Junior**; у Senior Rhythm Dance и Senior Free Dance свои таблицы. (p. 34)",
        "Midnight Blues: секция 1 — **Steps 5–14, 10 шагов**; нужно шагов для 10% / 25% / 50% / 75% / 90%: 1 / 3 / 5 / 8 / 9. (p. 62)",
        "Golden Waltz PDE: 75% — это **27** шагов (в V1 было 26). (p. 68)",
        "Техническая панель: Technical Controller или Specialist с нужной квалификацией может работать в любой роли — TC или TS — на всех соревнованиях Series и в финале. (p. 83)",
        "Новые последние страницы: Junior and Senior PDE Timing Diagrams. (p. 100)",
      ], 4),
      note("В V2 сохранена нумерация страниц V1 (pp. 1–99), исправления напечатаны красным. Сводка Krigor Studio — приоритет у Handbook.", None)),
    sec("new-open", "Открытые вопросы Handbook V2", 19,
      bullets([
        "Вычет за запрещённый элемент: на p. 19 по-прежнему написано «2.0 for Junior and Senior, and 1.0 for Novice categories», а на p. 41 значение 1.0 зачёркнуто, и в таблице вычетов −2.0 за каждое нарушение. (pp. 19, 41, 97)",
        "Иллюзии: на p. 41 и p. 5 запрещены полностью, но в таблице вычетов указаны «Illusions of more than one rotation» (формулировка ISU). (pp. 41, 97)",
        "Схема Viennese Waltz: максимальное время последовательности 0:35.7; в timing chart — 0:23.4. (pp. 59, 99)",
        "Midnight Blues: в строке шагов секция 1 — «Steps 5-15», а в заголовке секции 1 и таблице уровней — Steps 5–14 (10 шагов). (p. 62)",
      ], 19),
      note("Наши заметки по проверке Handbook V2 (7 декабря 2026). В V2 исправлено «Three (2)» на «Two (2)» хореографических элемента в Senior Free Dance. Пока USFS не выпустит исправленную версию, уточняйте у рефери соревнования.", None)),
  ]}

PAGES["general-information"] = {
  "title": "Общая информация и National Solo Dance Final — 2027 Solo Dance Series",
  "lead": "Регистрация, отбор на National Solo Dance Final, костюмы, музыка, поведение, группы разминки и основы проведения соревнований.",
  "sections": [
    sec("gen-scope", "Для кого Handbook", 3,
      bullets(["Соревнования Series и вне Series (Nonqualifying, «NQ») используют одни и те же pattern dances и технические правила. NQ-соревнование может добавить свои условия в объявлении. (p. 3)",
               "Официальных разборов и обратной связи на соревнованиях Series нет. Тренер может спросить рефери о вычетах или времени/темпе, а технического контролёра — об уровнях или технических вычетах, только по своему спортсмену. (p. 3)"], 3)),
    sec("gen-reg", "Регистрация", 3,
      kv([("Регистрация в Series", "**4 января – 1 апреля 2027**, 23:59 по горному времени (MT)"),
          ("Поздняя регистрация", "до **1 мая 2027**, 23:59 MT, с **доплатой $150** сверх регистрационного взноса"),
          ("Зачем регистрироваться", "Только у зарегистрированных фигуристов баллы идут в зачёт отбора на National Solo Dance Final"),
          ("Section", "Определяется домашним клубом фигуриста и не меняется весь Series. Для Shadow Dance — Section того, кто регистрирует пару"),
          ("Смена уровня", "Тесты в течение сезона сдавать можно, но после регистрации уровень в Series менять нельзя (виды Pattern Dance)")], 3)),
    sec("gen-final", "Отбор на National Solo Dance Final", 3,
      table(["Вид", "Приглашаются из каждой Section"], [
        ["Solo Pattern Dance и Combined", "Лучшие **6** по сумме баллов IJS на каждом уровне"],
        ["Shadow Pattern Dance", "Лучшие **3** пары по сумме баллов IJS на каждом уровне"]], 4),
      bullets([
        "Для отбора берутся **два лучших суммарных результата IJS** с назначенных соревнований Series. (p. 3)",
        "Фигурист должен выступить **в одном и том же виде** минимум на 2 соревнованиях Series — Pattern Dance на одном и Combined на другом не считается. (p. 3)",
        "После приглашения у фигуриста **48 часов** на регистрацию в EMS; иначе приглашают следующего в Section, у него 24 часа. (p. 4)",
        "Если в Section не осталось запасных, место может занять фигурист из другой Section (по более высокому баллу). Если отобралось меньше 6 фигуристов (3 пар), может применяться правило добора. (p. 4)",
        "Отобравшиеся фигуристы должны выступить в финале. (p. 4)",
        "[new] Если фигурист или пара не принимает приглашение в финал, нужно как можно скорее сообщить в Skating Programs, чтобы пригласить следующих по списку. (p. 4, V2)",
      ], 3)),
    sec("gen-rules", "Костюмы, поведение и музыка", 4,
      bullets([
        "Костюмы: правила Ice Dance из 2026–27 U.S. Figure Skating Rulebook (Rule 8020). (p. 4)",
        "Поведение и вызов на старт IJS: Rule 1321 Rulebook. (p. 4)",
        "[new] Никаких наушников и вкладышей на тренировках и разминках Series — фигуриста могут дисквалифицировать (Rule 1322). (p. 4)",
        "[new] Музыка и тема программы должны соответствовать возрасту — для Novice и младше. (p. 4)",
        "Pattern Dances начинаются слева от судей, если правила танца или рефери не требуют иного. (p. 4)",
        "Rhythm и Free Dance: больше двух перебежек подряд снижают оценки за Composition и Skating Skills. (p. 5)",
        "Пение под фонограмму (lip synching) запрещено и считается хореографическим нарушением. (p. 5)",
        "Planned Program Content (PPC): без PPC у технической панели фигурист не выходит на лёд. (p. 5)",
      ], 4)),
    sec("gen-elig", "Уровни, тесты и выступление уровнем выше", 5,
      bullets([
        "Виды Pattern Dance: уровень определяется сдачей **всех** тестов Pattern Dance этого уровня. (p. 5)",
        "Нельзя заявиться на вид, если сдан тест Skating Skills **на три уровня выше** уровня вида. (p. 5)",
        "Можно **выступить на один уровень выше** — во всех видах. (p. 5)",
        "Если фигурист уже выступал на каком-то уровне в прошлых Series, зарегистрироваться на уровень ниже нельзя. (p. 5)",
      ], 5)),
    sec("gen-warmup", "Группы разминки", 85,
      table(["Вид", "Разминка", "Фигуристов в группе"], [
        ["Pattern Dance: Preliminary – Bronze, Juvenile Combined", "3 мин", "10"],
        ["Pattern Dance: Pre-Silver – International, Intermediate и Novice Combined", "3 мин", "8"],
        ["Shadow Dance", "3 мин", "5 пар"],
        ["Free Dance: Pre-Juvenile – Intermediate", "3 мин", "8"],
        ["Free Dance: Novice", "3 мин", "6"],
        ["Rhythm Dance и Free Dance Junior и Senior", "4 мин", "6"]], 85,
        caption="По решению рефери в одну группу можно добавить ещё одного фигуриста")),
    sec("gen-comp", "Как проходят соревнования", 3,
      bullets([
        "IJS Mini на всех соревнованиях Series (IJS Micro — при условиях); бумажная система — только в экстренных случаях; ijsLive обязателен. (p. 3)",
        "Free Dance у Junior и Senior идёт в порядке, обратном результатам Rhythm Dance, — и в финале тоже. (p. 3)",
        "Junior и Senior Combined при числе участников больше 18 делятся на секции до 18; все секции судят одни и те же судьи; финальных раундов нет. (p. 3)",
      ], 3)),
  ]}

from content import PD_LEVELS, VARIATION_TURNS, SHADOW
PD_LEVELS_RU = [
  ("Preliminary", "Без теста или полный тест Preliminary Dance; не сдан Skating Skills Bronze", "Rhythm Blues (3 посл.)", "Dutch Waltz (3 посл.)", "2"),
  ("Pre-Bronze", "Полный тест Preliminary или Pre-Bronze Dance; не сдан Skating Skills Pre-Silver", "Swing Dance (1 посл., A-Steps, 2 секции)", "Cha Cha (3 посл.)", "2"),
  ("Bronze", "Полный тест Pre-Bronze или Bronze Dance; не сдан Skating Skills Silver", "Ten Fox (3 посл., A-Steps)", "Hickory Hoedown — Variation (посл. 1 A-Steps, посл. 2 Variation)", "2"),
  ("Pre-Silver", "Полный тест Bronze или Pre-Silver Dance", "Fourteenstep (4 посл., A-Steps)", "European Waltz — Variation (посл. 1 B-Steps, посл. 2 Variation)", "3"),
  ("Silver", "Полный тест Pre-Silver или Silver Dance", "Rocker Foxtrot (3 посл.: A, B, A)", "Tango — Variation (посл. 1 A-Steps, посл. 2 Variation)", "3"),
  ("Pre-Gold", "Полный тест Silver или Pre-Gold Dance", "Paso Doble (3 посл.: A, B, A)", "Blues — Variation (посл. 1 A-Steps, посл. 2 Variation)", "4"),
  ("Gold", "Полный тест Pre-Gold или Gold Dance", "Viennese Waltz (2 посл.: B-Steps #24–#25, затем A-Steps)", "Quickstep — Variation (посл. 1 A-Steps, посл. 2 Variation)", "4"),
  ("International", "Полный тест Gold или International Dance", "Silver Samba (2 посл., A-Steps)", "Midnight Blues — Variation (1 посл.: секция 1 A-Steps 5–14, секция 2 Variation)", "4"),
]
VT_RU = {
  "first forward outside 3-Turn": "первый 3-Turn вперёд-наружу",
  "first left forward outside 3-Turn and first right forward outside 3-Turn": "первый 3-Turn LFO и первый 3-Turn RFO",
  "first back outside C Step and first single Twizzle (only the first Twizzle attempted counts)": "первый C Step назад-наружу и первый одинарный Twizzle (считается только первый заявленный Twizzle)",
  "first S Step, first forward Counter and first forward outside 3-Turn": "первый S Step, первый Counter вперёд и первый 3-Turn вперёд-наружу",
  "first forward S Step, first forward Counter and first double Twizzle": "первый S Step вперёд, первый Counter вперёд и первый двойной Twizzle",
  "first forward Bracket, first forward Rocker and first triple Twizzle": "первый Bracket вперёд, первый Rocker вперёд и первый тройной Twizzle",
}
PAGES["pattern-dance-events"] = {
  "title": "Виды Solo Pattern Dance — 2027 Solo Dance Series",
  "lead": "Восемь уровней от Preliminary до International: требования по тестам, два танца каждого уровня, правила Variation Dance, Key Points и определение уровня.",
  "sections": [
    sec("pde-levels", "Уровни и танцы", 6,
      table(["Уровень", "Требование по тестам", "1-й танец", "2-й танец", "Макс. уровень"], [list(r) for r in PD_LEVELS_RU], 6,
            caption="Два pattern dance на каждом уровне; результаты суммируются"),
      bullets(["Все фигуристы катают одинаковые **Solo Series Dance Steps** по схемам. (p. 6)",
               "Начиная с Bronze, второй танец — **Variation Dance**. (p. 6)",
               "Музыка по выбору фигуриста (см. ниже); у каждого танца есть Key Points, которые идут в уровень. (p. 6)",
               "Касание льда рукой (руками) в любой момент — запрещённый элемент. (p. 6)"], 6)),
    sec("pde-music", "Музыка по выбору фигуриста (Skater’s Choice)", 8,
      bullets(["Загрузите отдельный трек на каждый вид и держите у бортика запасной CD, подписанный именем фигуриста и названием танца. (p. 8)",
               "Оригинальная музыка или подборки из USFS Members Only; вокальная или инструментальная. (p. 8)",
               "Темп в пределах **± 2 BPM** от требуемого (**± 3** для вальсов) и в стиле танца — иначе возможен вычет за музыку. (p. 8)",
               "Время катания идёт от первого движения до полной остановки; максимум указан на каждой схеме. (p. 8)"], 8),
      note("Проверьте трек в [link:/usfs-solo-dance/music-calculator|калькуляторе темпа музыки] — по BPM, отстукиванию или замеру одной последовательности, как у рефери.", None)),
    sec("pde-variation", "Variation Dances", 23,
      bullets([
        "Сначала фигурист катает одну последовательность (или секцию) танца шагами Solo Series Steps, начиная со стороны судей. (p. 23)",
        "Сразу за ней — творческая дорожка в духе pattern dance, в пределах максимального времени на схеме. Повторённая вариация должна точно совпадать с первой. (p. 23)",
        "Рисунок идёт в направлении танца и пересекает длинную ось только на торцах; он не должен закручиваться сам на себя. (p. 23)",
        "Вариация заканчивается там, где был бы шаг 1 танца, короткой концовкой примерно на 4 такта. (p. 23)",
        "В вариации нельзя: retrogressions, вращения, остановки, прыжки в ½ оборота и всё, что тянет на базовый уровень Edge Element. (p. 23)",
        "Для Basic Level вариации нужно пройти минимум 50% расстояния от последнего шага танца обратно до шага 1. (p. 23)",
        "В вариации **обязательные повороты** работают как Key Points; повороты вне заданного рисунка не засчитываются. (p. 23)",
      ], 23),
      table(["Variation Dance", "Обязательные повороты (Key Points)"], [[a, VT_RU[b]] for a, b in VARIATION_TURNS], 52)),
    sec("pde-levelchart", "Как определяется уровень", 21,
      table(["Уровень", "Требование"], [
        ["Base", "Выполнено 50% шагов"], ["Level 1", "Выполнено 75%"], ["Level 2", "75% **и** 1 правильно исполненный Key Point"],
        ["Level 3", "90% **и** 2 Key Points"], ["Level 4", "100% без срыва **и** 3 Key Points"]], 21,
        caption="Preliminary – Bronze до Level 2 · Pre-Silver, Silver до Level 3 · Pre-Gold – International до Level 4"),
      bullets([
        "Key Point отмечается как **Yes** (все признаки, правильные доли), **Timing** (признаки выполнены, доли неверны), **No** или **X** (не исполнялся). Засчитывается только «Yes». (p. 20)",
        "[new] Срыв: −1 Level за срыв не длиннее одного такта («<»), −2 Levels — длиннее («<<»); уровень может опуститься до Base. (pp. 20, 46)",
        "Неправильный шаг, неправильное число долей или неверная свободная нога — не срыв: это отражается в GOE и в соответствующем Key Point. (p. 20)",
        "Старт не с той стороны: рефери свистит, и фигурист начинает заново с правильной стороны, без штрафа. (p. 20)",
      ], 20)),
  ]}

SHADOW_RU = {"One partner has passed no higher than the complete Preliminary Dance test": "Один из партнёров сдал не выше полного теста Preliminary Dance",
             "Open, no restrictions": "Открытый, без ограничений"}
def shadow_elig(t):
    if t in SHADOW_RU: return SHADOW_RU[t]
    m = re.match(r"One partner no higher than the complete (.+) Dance test", t)
    return "Один из партнёров — не выше полного теста %s Dance" % m.group(1)
def seqs_ru(t):
    for a, b in [("3 seq.: A, B, A", "3 посл.: A, B, A"), ("3 seq.", "3 посл."), ("Seq. 1 B-Steps (#20–#21), Seq. 2 A-Steps", "посл. 1 B-Steps (#20–#21), посл. 2 A-Steps"),
                 ("Seq. 1 A-Steps, Seq. 2 B-Steps", "посл. 1 A-Steps, посл. 2 B-Steps"), ("Seq. 1 A, Seq. 2 B (2 sections each)", "посл. 1 A, посл. 2 B (по 2 секции)"),
                 ("1 seq. A-Steps (2 sections)", "1 посл. A-Steps (2 секции)")]:
        if t == a: return b
    raise KeyError(t)
def steps_ru(t): return re.sub(r"\bSteps\b", "шаги", t).replace(" and ", " и ")
PAGES["shadow-dance"] = {
  "title": "Shadow Dance — 2027 Solo Dance Series",
  "lead": "Два фигуриста рядом, по одному pattern dance на уровень. Новое в 2027: уровни с Key Points за cross tracking, дистанцию и обязательные повороты.",
  "sections": [
    sec("sh-basics", "Вид соревнований", 7,
      bullets(["Пара — **два фигуриста любого пола**; используются Solo Series Steps. (p. 7)",
               "[new] Фигурист может выступать **только в одном** виде Shadow Dance. (p. 7)",
               "Один pattern dance на уровень; музыку по выбору приносят сами фигуристы. (p. 7)",
               "Лучшие **3 пары** в каждой Section приглашаются в финал; Section пары — по фигуристу, который её регистрирует. (pp. 3–4)",
               "Разминка: 3 минуты, 5 пар в группе. (p. 85)"], 7)),
    sec("sh-levels", "Уровни и танцы", 7,
      table(["Уровень", "Допуск", "Танец", "Последовательности", "BPM", "Cross Tracking", "Макс. уровень"],
            [[r[0], shadow_elig(r[1]), r[2], seqs_ru(r[3]), r[4], steps_ru(r[5]), r[6]] for r in SHADOW], 7)),
    sec("sh-kp", "Key Points", 22,
      kv([("Key Point 1 — Cross Tracking", "Партнёры едут вдоль катка рядом, намеренно не касаясь друг друга, и на торцевом рисунке пересекают след друг друга, чтобы в следующей последовательности оказаться на противоположных сторонах. Один раз за последовательность или секцию. «Друг за другом» вдоль бортов не считается (на торце для смены сторон допустимо)."),
          ("Key Point 2 — дистанция", "Не дальше **двух длин руки** друг от друга, считая между ближними плечами (кончики пальцев могут касаться), минимум 50% последовательности или секции."),
          ("Key Point 3 — Required Turn/Steps", "Только с Pre-Gold и выше: обязательный поворот или шаги правильно исполнены **обоими партнёрами**; «No» или «Timing» у любого из партнёров означает, что Key Point не выполнен.")], 22),
      table(["Уровень", "Требование"], [
        ["Base", "Выполнено 50% шагов"], ["Level 1", "Выполнено 75%"], ["Level 2", "75% **и** 1 Key Point"],
        ["Level 3", "90% **и** 2 Key Points"], ["Level 4", "100% без срыва **и** 3 Key Points"]], 22,
        caption="[new] Уровни Shadow Dance"),
      bullets(["Процент шагов считается по партнёру, выполнившему **меньше** шагов; шаг засчитывается, только если его исполнили оба. (p. 22)",
               "Последовательность, в которой выполнено меньше 50% шагов, не засчитывается. (p. 22)"], 22)),
    sec("sh-req", "Required Turn/Steps начиная с Pre-Gold", 75,
      table(["Танец", "Секция", "Required Turn/Steps"], [
        ["Starlight Waltz (Pre-Gold)", "Посл. 1, секция 1 (A)", "Шаг 9 RBOI — свободная нога не должна проходить опорную в первые 3 доли до смены ребра"],
        ["Starlight Waltz", "Посл. 1, секция 2 (A)", "Шаги 21–23 LFI OpCSt RBI, LBO-SwR"],
        ["Starlight Waltz", "Посл. 2, секция 1 (B)", "Шаг 9 LFOI (то же правило свободной ноги)"],
        ["Starlight Waltz", "Посл. 2, секция 2 (B)", "Шаги 21–23 RFO LFI-Ch, RFO-SwR"],
        ["Argentine Tango (Gold)", "Посл. 1, секция 1 (A)", "Шаг 13 CR-RFO3"], ["Argentine Tango", "Посл. 1, секция 2 (A)", "Шаг 23 LFO Sw-“Tw”"],
        ["Argentine Tango", "Посл. 2, секция 1 (B)", "Шаг 13 CR-LBO"], ["Argentine Tango", "Посл. 2, секция 2 (B)", "Шаг 23 LFO Sw-OpSSt"],
        ["Tea-Time Foxtrot (International)", "Секция 1", "Шаг 11 RFI Tw2 (два полных оборота)"], ["Tea-Time Foxtrot", "Секция 2", "Шаги 40–41 RFI-Pr3-ClCSt, LFO"],
      ], 75, caption="Признаки: правильные повороты, рёбра, постановка ноги и тайминг")),
  ]}

PAGES["combined-events"] = {
  "title": "Combined events и допуск по тестам — 2027 Solo Dance Series",
  "lead": "Какие сегменты катает каждый уровень Combined и какие тесты фигурист должен — и не должен — сдать для Series 2027.",
  "sections": [
    sec("cmb-seg", "Сегменты", 8,
      table(["Уровень", "Первый сегмент", "Free Dance"], [
        ["Pre-Juvenile (пилот)", "—", "1:30"], ["Juvenile", "Pattern Dance: Tango Fiesta", "1:30"], ["Intermediate", "Pattern Dance: Foxtrot", "1:50"],
        ["Novice", "Pattern Dance: Paso Doble + хореографический выход", "2:20"], ["Junior", "Rhythm Dance 2:50 (PDE Westminster Waltz)", "3:00"],
        ["Senior", "Rhythm Dance 2:50 (PDE Golden Waltz, CDE)", "3:30"]], 8, caption="Все длительности ± 10 секунд")),
    sec("cmb-tests", "Требования по тестам", 9,
      table(["Вид", "Должен быть сдан (любой из)", "НЕ должен быть сдан: Pattern Dance", "… Free Dance", "… Skating Skills"], [
        ["Pre-Juvenile", "Требований по тестам нет", "Pre-Silver или выше", "Выше Bronze", "Silver или выше"],
        ["Juvenile", "Preliminary PD или Bronze FD", "Silver или выше", "Выше Bronze", "Pre-Gold или выше"],
        ["Intermediate", "Bronze PD или Pre-Silver FD", "Pre-Gold или выше", "Выше Silver", "Gold"],
        ["Novice", "1+ танец Silver PD или Silver FD", "Ограничений нет", "Ограничений нет", "Ограничений нет"],
        ["Junior", "2+ танца Pre-Gold PD или Pre-Gold FD", "Ограничений нет", "Ограничений нет", "Ограничений нет"],
        ["Senior", "Gold PD или Gold FD", "Ограничений нет", "Ограничений нет", "Ограничений нет"]], 9),
      bullets(["Тесты могут быть сольными или парными; все — тесты standard track. (p. 9)",
               "Определяется **на 1 апреля 2027** или на день подачи регистрации в Series — по более ранней дате. Pre-Juvenile — на 1 апреля 2027. (p. 9)",
               "Только Pre-Juvenile: младше 13 лет на 1 января 2027. (p. 9)",
               "Rule 8361: стандартный сольный тест по произвольному танцу можно сдавать только после обязательных тестов этого уровня. (p. 9)",
               "Нельзя заявиться туда, где сдан тест Skating Skills на три уровня выше уровня вида; выступить на один уровень выше можно. (p. 5)"], 9)),
    sec("cmb-music", "Музыка для Pattern Dance в Combined", 8,
      bullets(["По выбору фигуриста; темп в пределах ± 2 BPM (± 3 для вальсов) и в стиле танца. (p. 8)",
               "Один загруженный трек на вид плюс подписанный запасной CD у бортика. (p. 8)"], 8)),
  ]}

# ================================================================== TECHNICAL RULES
LV = lambda rows, page, cap=None: table(["Уровень", "Требования"], rows, page, caption=cap)
PAGES["technical-rules"] = {
  "title": "Технические правила и уровни — 2027 Solo Dance Series",
  "lead": "Как техническая панель определяет каждый обязательный элемент в Series 2027: основные принципы, Dance Spins, Edge Elements, твизлы, дорожки, One Foot Turns, CDE, хореографические элементы, запрещённые элементы и падения.",
  "sections": [
    sec("tr-basic", "Основные принципы", 19,
      bullets([
        "Панель засчитывает **то, что исполнено**, независимо от листа Planned Program Content. (p. 19)",
        "Элемент получает уровень, только если выполнены требования Basic Level; движения, которые им не отвечают, не идентифицируются. (p. 19)",
        "Потеря контроля с дополнительной опорой (касание свободной ногой или рукой) после начала элемента: −1 Level за каждую ошибку в Dance Spin, Edge Elements, Twizzles, One Foot Turns и CDE. Больше одного касания или неконтролируемый шаг с переносом веса — срыв (interruption). (p. 19)",
        "Элемент, начатый в пределах времени программы (+10 с), засчитывается до конца; начатый позже — не идентифицируется. (p. 19)",
        "Dance Spin (FD) или Edge Element внутри дорожки, где это не разрешено: дорожка сохраняет уровень, плюс ExEl и −1.0 (−0.5 для Novice и младше), напр. MiSt4+ExEl. Вращение внутри дорожки в Rhythm Dance просто игнорируется. (p. 19)",
        "Запрещённый элемент во время элемента: элемент всё равно засчитывается (или игнорируется, если ниже Basic Level), **и** применяется вычет за запрещённый элемент. (p. 19)",
        "Признаки входа, середины и выхода засчитываются, только если исполнены слитно с элементом, без паузы. (p. 19)",
        "Шаг завершён, когда опорная нога отрывается ото льда; каждый толчок или перенос веса на двух ногах (включая самокатный толчок) — шаг. (p. 19)",
        "Сложный поворот внутри retrogression (ребро входа и выхода) для уровня не учитывается. (p. 19)",
      ], 19)),
    sec("tr-spin", "Dance Spins", 24,
      p("Dance Spin исполняется **на месте** на одной ноге, со сменой ноги или без; нужно минимум три непрерывных оборота на одной ноге. (pp. 24–25)", 24),
      bullets([
        "Засчитывается только первое Dance Spin; ещё одно вращение от трёх оборотов — ExEl (−1.0, −0.5 для Novice и младше). (p. 24)",
        "Если вращение перемещается по льду, оно становится движением вроде твизла (хореография); заход прыжком запрещён. (p. 24)",
        "Касание или толчок без смены ноги: −1 Level; касание дольше ½ оборота — срыв. (p. 24)",
        "Dance Spins в Rhythm Dance игнорируются. Для Difficult Variation нужно 3 непрерывных оборота. (p. 24)",
        "Смена ноги — только с одной ноги на другую; лишние шаги образуют отдельное вращение. (p. 25)",
      ], 24),
      table(["Базовая позиция", "Сложные варианты (примеры)"], [
        ["Стоя (Upright)", "Biellmann · полный layback или наклон в сторону · шпагат со свободным ботинком выше головы · «бублик»/кольцо · [new] Charlotte (корпус к опорной ноге **45° или меньше**)"],
        ["Сидя (Sit)", "Бедро опорной ноги минимум параллельно льду, свободная нога вперёд, назад, в сторону или скрещена сзади"],
        ["Ласточка (Camel)", "Плечи развёрнуты вверх ≥45° от вертикали · «бублик» · пятка подтянута выше головы · почти полный шпагат · свободная нога выше горизонтали (одна позиция на 3 оборота)"],
        ["Вход / выход", "Неожиданный вход (иллюзия не считается «неожиданной» и в США запрещена) · сложные творческие шаги сразу до или после"],
        ["Направление", "Смена направления вращения, минимум три оборота в каждую сторону"]], 24, caption="Позиции и признаки (pp. 24–25)"),
      LV([["Base", "Минимум 3 оборота на одной ноге"],
          ["Level 1", "1 Difficult Variation **или** смена направления"],
          ["Level 2", "2 Difficult Variations из 2 базовых позиций **или** 1 Difficult Variation + смена направления"],
          ["Level 3", "3 Difficult Variations из 3 базовых позиций **или** 2 из 2 позиций + смена направления"],
          ["Level 4", "4 Difficult Variations из 3 позиций **или** 3 из 3 позиций + смена направления (с Difficult Variation) **или** 3 из 3 позиций + сложный вход или выход"]], 26, "Характеристики уровней — Dance Spin")),
    sec("tr-edge", "Edge Elements", 27,
      table(["Тип", "Что это"], [
        ["Spiral (SpEe)", "Одно лезвие на льду, свободная нога (колено и стопа) выше бедра — арабеск, шпагат, Biellmann, Kerrigan, «веер» 135°, attitude…"],
        ["Crouch (CrEe)", "Обе ноги согнуты, бёдра минимум параллельны льду, или одна согнута, а другая вытянута; «пистолетик» (Shoot the Duck); внутренний «кораблик» в полном приседе"],
        ["Spread Eagle (SeEe)", "Рёбра вперёд и назад на одной дуге — коротким элементом на ребре считается только **наружный** «кораблик»"],
        ["Ina Bauer (IBEe)", "Рёбра вперёд и назад на разных параллельных следах"]], 27),
      bullets([
        "**Short Edge Element:** одно непрерывное ребро в позиции 3–8 с. **Комбинация:** два коротких элемента на двух дугах (S-образно), каждый минимум 3 с, всего не больше 13 с, между ними до 2 шагов. (p. 27)",
        "Удержание меньше 3 с — не идентифицируется. Больше 2 шагов между частями — засчитываются как два коротких элемента. (pp. 28–29)",
        "Повтор типа — * (без стоимости), кроме второй части комбинации; тип Spiral — не больше двух раз, в разных позициях. (p. 28)",
        "Касание рукой: −1 Level за каждое (только у затронутой части комбинации). Любое отклонение от установленного ребра: −1 Level. Целиком на плоскости лезвия — только Basic Level. (pp. 28, 31)",
        "Сложная позиция засчитывается только в первый раз (кроме случая, когда она сохраняется через смену ребра в комбинации). (p. 28)",
      ], 27),
      table(["Признак", "Примеры"], [
        ["Сложная позиция", "Spiral: полный шпагат, «бублик», Biellmann, Kerrigan (= шпагат, удерживаемый сзади), «веер» 135° · Crouch: Hydroblade · любой наружный Spread Eagle · любой наружный Ina Bauer (удержание 3 с)"],
        ["Вход", "Сложные творческие шаги сразу перед элементом · сложный/переходный вход (напр. из твизла или прыжка) · неожиданный вход"],
        ["Выход", "Сложные творческие шаги сразу после · сразу в твизл или сложный поворот · в другую позицию или короткий другой тип элемента на ребре"],
        ["Руки / корпус", "Заметное непрерывное движение рук 3 с · спираль с плечами, развёрнутыми вверх ≥45° · прогиб спины с наклоном головы в Ina Bauer или «веере» 135°"],
        ["Только для комбинации", "Сложный поворот (Rocker, Counter, Twizzle, Bracket) как соединительный шаг · чистая смена ребра между частями"]], 29, caption="Признаки (pp. 29–30)"),
      LV([["Base", "Любой тип, удержанный минимум 3 секунды"], ["Level 1", "+ 1 признак (вход, выход или руки)"],
          ["Level 2", "+ 2 признака **или** 1 сложная позиция"], ["Level 3", "+ 3 признака **или** сложная позиция + 1 признак"],
          ["Level 4", "Сложная позиция + 2 признака"]], 31, "Характеристики уровней — Edge Elements"),
      note("Позиции спирали с описаниями — в Appendix E Handbook (pp. 79–81); фотографии оттуда здесь не воспроизводятся.", 79, kind="rule")),
    sec("tr-twz", "Твизлы", 32,
      bullets([
        "Обязательной считается первая серия твизлов; вторая серия после неё — Choreographic Twizzling Movement. (p. 32)",
        "Один неконтролируемый шаг = −1 Level; больше — срыв. Вход с места или полная остановка между твизлами: −1 Level. (p. 32)",
        "Твизл, превратившийся в пируэт или «тройки» с остановкой: −1 Level за каждый такой твизл. Слишком много или слишком мало шагов между твизлами: −1 Level. (p. 32)",
        "[new] Соло-твизлы Senior: для Levels 3 и 4 один из трёх твизлов должен быть на другой ноге. (p. 32)",
        "Признак засчитывается один раз, при правильном исполнении, если он установлен в первой половине оборота и удерживается нужное для уровня число оборотов. (p. 33)",
        "Признаки группы «C», заявленные в Rhythm Dance, нельзя повторно использовать в Free Dance для уровня. (p. 33)",
      ], 32),
      table(["Группа", "Признаки"], [
        ["A — руки", "Локти на уровне плеч или выше · непрерывное движение рук · руки сцеплены сзади на отлёте от тела · руки сцеплены впереди прямыми"],
        ["B — ноги", "Coupé (бедро раскрыто ≥45°) · захват лезвия или ботинка · свободная стопа скрещена сзади у льда · свободная нога отведена >45° · позиция сидя · волна вверх-вниз опорным коленом"],
        ["C — корпус, вход, выход", "Дополнительный твизл (≥3 оборота, другое ребро входа, до 1 шага перед ним) · вход прыжком (Jr/Sr) · два твизла на одной ноге со сменой направления (Jr/Sr) · творческий/сложный/неожиданный вход · корпус вне вертикальной оси"]], 32, caption="Группы признаков (pp. 32–33)"),
      table(["Уровень", "Pre-Juvenile – Junior", "Senior RD", "Senior FD (3 твизла)"], [
        ["Base", "по 1 обороту", "по 1 обороту", "по 1 обороту"],
        ["Level 1", "2 оборота + 1 признак", "2 оборота + 1 признак", "2 оборота + 1 признак"],
        ["Level 2", "2 оборота + 2 признака (2 группы); разные рёбра входа и направления", "3 оборота + 2 признака; разные рёбра и направления", "2 оборота + 2 признака; разные рёбра входа, 2 направления"],
        ["Level 3", "3 оборота + 3 признака (3 группы)", "4 оборота + 3 признака", "3 оборота + 3 признака + другая опорная нога"],
        ["Level 4", "4 оборота + 4 признака (3 группы)", "5 оборотов + 4 признака", "4 оборота + 4 признака + другая опорная нога"]], 34, caption="Характеристики уровней — Twizzles (p. 34)")),
    sec("tr-step", "Дорожки шагов (Style B)", 35,
      bullets([
        "Засчитывается первая дорожка требуемой группы; неверный рисунок (напр. Circular вместо требуемого Midline/Diagonal) — * без стоимости и без вычета. (p. 35)",
        "Проценты считаются от общего рисунка (прямая, круг, серпантин…). (p. 35)",
        "Сложные повороты: Rocker, Counter, Bracket, Twizzle (Levels 1–2), двойной Twizzle (Levels 1–4), C Step или S Step вперёд-наружу. Засчитывается только первая попытка каждого. (p. 35)",
      ], 35),
      LV([["Base", "Срывы не больше чем на 50% рисунка"], ["Level 1", "Срывы ≤ 50%; минимум 1 тип сложных поворотов"],
          ["Level 2", "≤ 25%; минимум 3 типа; шаги/повороты в разных направлениях"], ["Level 3", "≤ 10%; минимум 4 типа; в разных направлениях"],
          ["Level 4", "Без срывов; минимум 5 типов; в разных направлениях; все шаги и повороты на 100% чисто"]], 35, "Характеристики уровней — дорожка Style B")),
    sec("tr-oft", "One Foot Turns Sequence (OFT)", 36,
      bullets(["Rocker, Bracket, Counter и Twizzle на одной ноге; засчитывается, если исполнены все четыре или один-два пропущены из-за ошибки. Дополнительные повороты на одной ноге и power pulls разрешены. (p. 36)",
               "Ошибка в любом месте поворота — поворот не засчитывается; неудачный двойной твизл не засчитывается даже как одинарный. Для Levels 3–4 нужен двойной твизл; у Senior твизл последним поворотом не учитывается. (p. 36)"], 36),
      LV([["Base", "Исполнено минимум 2 типа"], ["Level 1", "1 тип правильно"], ["Level 2", "2 разных типа правильно"], ["Level 3", "3 разных типа правильно"],
          ["Level 4", "Все 4 типа правильно и на 100% чисто"]], 36, "Характеристики уровней — OFT")),
    sec("tr-cde", "Creative Dance Element (Senior RD)", 37,
      p("Начинается с короткой остановки или торможения; от борта до борта по любой оси; уровни дают танцевальная остановка до 5 с, скольжение в движении не меньше 2 с и подача на все четыре стороны. Edge Element внутри CDE — ExEl. Подробно — на [link:/usfs-solo-dance/senior#sr-cde|странице Senior]. (p. 37)", 37)),
    sec("tr-choreo", "Хореографические элементы", 38,
      table(["Элемент", "Засчитывается, когда…", "Главные правила"], [
        ["Spinning Movement (ChSp)", "Минимум 3 непрерывных оборота, на месте или с перемещением", "На двух ногах, со сменой ног или на одной ноге и одном колене — не на двух коленях; не должно отвечать требованиям Dance Spin; пауза в первых 3 оборотах его прерывает"],
        ["Twizzling Movement (ChTw)", "Две части минимум по 2 оборота с перемещением", "Только после обязательных твизлов; по определению до 3 шагов между частями, больше 5 шагов — срыв, элемент игнорируется"],
        ["Character Step Sequence (ChSt)", "Шаги вдоль короткой или длинной оси, от борта до борта", "Начинается с остановки или торможения в пределах 2 м от борта; рисунок отличается от дорожки Style B; [new] разрешена одна retrogression или петля; контролируемое касание льда — только для Novice, Junior, Senior; остановки до 5 с"],
        ["Sliding Movement (ChSl)", "Контролируемое скольжение минимум 2 с", "Любой частью тела; окончание на двух коленях, сидя или лёжа засчитывается с вычетом за падение/запрещённый элемент; простой выпад — не скольжение"]], 40),
      bullets(["Идентифицируются только первые разные хореографические элементы в требуемом количестве. Хореографическое движение как вход/выход другого элемента считается только признаком этого элемента. (p. 39)",
               "[new] **Символ «e»:** засчитанный элемент с ошибкой (напр. дальше 2 м от борта, запрещённая retrogression, слишком долгая остановка) теряет одну ступень GOE, максимум +4. (p. 40)"], 39)),
    sec("tr-illegal", "Запрещённые элементы и падения", 41,
      bullets([
        "**Падение:** потеря контроля, при которой большая часть веса тела приходится на лёд не через лезвия. Стояние на двух коленях — падение, если это не разрешённое скольжение и не допустимо в ChSt/CDE. (p. 41)",
        "Запрещено во всех Solo Ice Dance: прыжки больше ½ оборота (включая сальто назад) · два и более прыжка в ½ оборота подряд · лёжа или сидя на льду там, где не разрешено · прыжки в ½ оборота или прыжки-шпагаты с углом ≥90° между бёдрами · заход в Dance Spin прыжком · [new] намеренное касание льда рукой (руками) (кроме ChSl, ChSt, CDE) · **иллюзии**. (p. 41)",
        "В Pattern, Variation и Shadow Dances в начале или на выходе также запрещён любой Edge Element или вращение, отвечающие базовому уровню. (p. 41)",
        "Вычет: **−2.0 за каждое нарушение во всех категориях**. (pp. 41, 96)",
      ], 41)),
  ]}

# ================================================================== OFFICIALS
PAGES["officials"] = {
  "title": "Судьи, GOE и вычеты — 2027 Solo Dance Series",
  "lead": "Series Officials’ Manual и таблицы: состав панелей, обязанности судей и рефери, протокол технической панели, коды элементов, символы, шкалы GOE, компоненты и кто применяет каждый вычет.",
  "sections": [
    sec("of-panels", "Панели соревнований", 83,
      bullets(["На каждое соревнование за месяц назначаются Solo Series Lead Referee и Technical Panel Leader. (p. 83)",
               "Варианты панели: TC + 1 или 2 Technical Specialists + Data Operator + Referee (или Referee/Judge) + судьи. Панель с одним специалистом — только для Pattern Dance и не рекомендуется для Variation Dance. (p. 83)",
               "Rhythm и Free Dance: **обязательно** Technical Controller + два Technical Specialists. Combined: большинство — судьи Dance Competition уровня Qualifying и выше. (p. 83)",
               "Судьи Dance Test и Nonqualifying могут быть только в меньшинстве; все судьи от Dance Test до Qualifying должны пройти вебинар Solo Dance Judges. Близкие родственники не могут все быть судьями. (p. 83)",
               "[new] Technical Controller или Specialist уровня Nonqualifying и выше (Dance и/или Certified Solo Dance) может работать в любой роли — TC или TS — на всех соревнованиях Solo Dance Qualifying Series и в финале. (p. 83, V2)",
               "Действующий тренер не может быть Technical Controller; Lead Referee — рефери по танцам уровня Sectional и выше. (p. 83)"], 83)),
    sec("of-judge", "Судьи и рефери", 84,
      bullets(["Судьи ставят GOE за каждый элемент и три компонента и голосуют по вычетам за хореографию, музыку и костюм — вычет применяется, если за него большинство панели (судьи + рефери). (p. 84)",
               "Рефери засекает вызов на старт (30 с → −1.0, больше 1 мин → снятие), общее время катания, BPM каждого Pattern Dance и PDE, длительность Edge Element и остановки программы и применяет эти вычеты. (pp. 84–85)",
               "Два секундомера: один — для вызова на старт и общего времени, второй — для BPM и остановок. Приложения для подсчёта BPM запрещены. (pp. 85–86)",
               "Фигуриста, остановившегося до окончания требуемых последовательностей, не возвращают; оценивается только исполненная часть. (p. 86)"], 84),
      table(["Шаг", "Как рефери засекает BPM"], [
        ["1", "Найти на схеме число тактов в последовательности и допустимое окно времени последовательности."],
        ["2", "Запустить секундомер на первую долю такта; считать такты; остановить на первую долю такта после последнего (напр. 4 такта → остановить на «5»)."],
        ["3", "Сравнить с окном (погрешность человека ≈ 0,03 с); засекать первую последовательность, чтобы можно было перепроверить. При очень близком времени решение в пользу спортсмена."]], 86, caption="Замер BPM (pp. 86, 99)")),
    sec("of-tp", "Протокол технической панели", 87,
      bullets(["TS2 (или TC) заранее объявляет каждый элемент по листу PPC; TS1 называет элемент в момент начала и уровень — по окончании; пересмотры объявляются в порядке TS1 → TS2 → TC. (p. 87)",
               "«Drop a box» оставляет место для элемента, который может добавиться при пересмотре; после пересмотров Data Operator зачитывает всё, и TC утверждает. (p. 87)",
               "Shadow Dance: TS1 следит за Cross Tracking (и с Pre-Gold — за Required Turn/Steps), TS2 — за дистанцией; Key Points вводятся в порядке Cross Tracking, дистанция, Turn/Steps — напр. «F1 kpYN», «USAT3 kpYYN». (p. 88)"], 87),
      table(["Группа", "Коды"], [
        ["Хореографические", "ChSt · ChSl · ChSp · ChTw"], ["Creative Dance Element", "CDE (Senior RD)"], ["Edge Elements", "CrEe · IBEe · SpEe · SeEe; комбинации, напр. SpEe+CrEe"],
        ["Pattern Dances", "По схеме (напр. RPD3, TFx, 1WW/2WW, 1GW)"], ["Вращение", "DSp"], ["Дорожки", "CiSt · DiSt · MiSt · SeSt · OFT"], ["Твизлы", "SqTw · SoTw"]], 89, caption="Коды элементов IJS 2027 (p. 89)")),
    sec("of-symbols", "Символы в протоколе", 91,
      table(["Символ", "Значение", "Стоимость"], [
        ["<", "Срыв PDE не длиннее одного такта", "Level −1"], ["<<", "Срыв PDE длиннее одного такта", "Level −2"],
        [">", "Edge Element дольше допустимого (подтверждают рефери и панель)", "−1.0"], ["ExEl", "Лишний элемент", "−1.0"],
        ["*", "Элемент не по требованиям", "Без стоимости, без вычета"], ["F / Fx", "Падение / несколько падений в элементе", "−1.0 за падение"],
        ["e", "Хореографический элемент с ошибкой", "GOE −1 ступень, максимум +4"]], 91, caption="Pre-Juvenile – Novice и Preliminary – Silver в pattern/Variation/Shadow: половинные значения, кроме запрещённых элементов (−2.0)")),
    sec("of-goe", "Шкалы GOE", 92,
      table(["GOE", "Pattern Dances (p. 92)", "Обязательные элементы, вкл. PDE и хореографию (p. 93)"], [
        ["+5", "100% шагов на нужные доли; без ошибок; больше 8 положительных признаков", "В музыкальной структуре; без ошибок; все заявленные признаки положительные (больше 8)"],
        ["+4", "100% на доли; без ошибок; 7–8 положительных признаков, без отрицательных", "Без ошибок; 7–8 положительных признаков, без отрицательных"],
        ["+3", "90% и больше на доли; небольшая потеря контроля / не больше одного касания; 5–6 положительных", "Небольшая потеря контроля / не больше одного касания; 5–6 положительных"],
        ["+2", "90% и больше на доли; небольшая потеря контроля / не больше одного касания; 3–4 положительных", "3–4 положительных"],
        ["+1", "90% и больше на доли; небольшая потеря контроля / не больше одного касания; 1–2 положительных", "1–2 положительных"],
        ["0", "75% и больше на доли; одно касание или потеря контроля; базовое исполнение", "В основном в музыкальной структуре; одно касание; положительных = отрицательных"],
        ["−1 … −5", "Меньше 75% на доли или вне музыкальной структуры; спотыкания, падения или серьёзные ошибки; всё больше отрицательных признаков", "Вне структуры/характера; спотыкания, падения, серьёзные ошибки; всё больше отрицательных признаков"]], 92,
        caption="Сокращённо — полные списки признаков в таблицах PDF"),
      bullets(["Положительные признаки Pattern Dance: качество и уверенность рёбер (2–4), плавно и без усилий (2), 100% тайминг (2), скольжение и ход (2), характер и стиль (1–2), линии (1), использование всего льда при правильном рисунке (2), синхронность и интервал в Shadow (1–2). (p. 92)",
               "Отрицательные признаки Pattern Dance: плохое исполнение (1–4), неверный шаг/поворот (по 1), старт не на сильную долю (2), нет скольжения (1–3), не тот характер (1–2), плохие линии (1), [new] неверный рисунок, вкл. пересечение длинной оси, где нельзя, — Novice и младше (1–2), интервал в Shadow (1–2). (p. 92)",
               "Обязательные элементы: запрещённое внутри элемента (петля, retrogression, остановка) — по 2 отрицательных признака; остановка дольше разрешённого в дорожке, CDE или ChSt — 2. (p. 93)"], 92)),
    sec("of-pcs", "Компоненты программы", 94,
      table(["Сегмент", "Компоненты"], [
        ["Pattern Dances", "**Timing** (катание в такт, на сильную долю, первый шаг — на первую долю) · **Presentation** (ритм и стиль танца, выразительность, чувство пространства) · **Skating Skills** (рёбра, шаги, повороты, скольжение, ход, мощность, охват льда)"],
        ["Rhythm и Free Dance", "**Composition** (использование пространства, связки, музыкальные фразы, не как программа одиночника) · **Presentation** (вовлечённость, разнообразие и контраст, музыкальность) · **Skating Skills** (разнообразие и чистота рёбер и поворотов, баланс, ход, мощность)"]], 94),
      bullets(["Серьёзные ошибки ограничивают оценки: одна серьёзная ошибка → максимум 9.50, две и больше → максимум 8.75 (если они лишь немного влияют на программу). (pp. 94–95)",
               "Больше двух перебежек подряд между элементами снижают Composition и Skating Skills. (pp. 5, 95)"], 94)),
    sec("of-ded", "Вычеты — кто отвечает", 96,
      table(["Вычет", "Значение (Jr/Sr)", "Кто применяет"], [
        ["Нарушение времени программы", "−1.0 за 5 с", "Рефери"], ["Темп — Pattern Dance и PDE", "−1.0", "Рефери"],
        ["Остановка программы 10–20 с / 20–30 с / 30–40 с", "−1.0 / −2.0 / −3.0", "Рефери"], ["Остановка с 3 дополнительными минутами на продолжение", "−3.0", "Рефери"],
        ["Опоздание со стартом (30 с – 1 мин)", "−1.0", "Рефери"], ["Часть костюма или украшение упало на лёд", "−1.0", "Рефери"],
        ["Edge Element дольше 8 с (комбинация 13 с)", "−1.0", "Рефери"], ["Нарушение по костюму / реквизиту", "−1.0", "Рефери + судьи (большинство)"],
        ["Требования к музыке", "−2.0", "Рефери + судьи (большинство)"], ["Ограничения хореографии (остановки, стояние на месте)", "−1.0", "Рефери + судьи (большинство)"],
        ["Падение", "−1.0 за падение", "Техническая панель"], ["Запрещённый элемент / движение / поза", "−2.0 за нарушение (все категории)", "Техническая панель"],
        ["Лишний элемент (ExEl)", "−1.0", "Техническая панель"], ["Элемент не по требованиям (*)", "Без стоимости, без вычета", "Компьютер + TC"]], 96,
        caption="Половинные значения для Pre-Juvenile – Novice и Preliminary – Silver pattern, кроме запрещённых элементов"),
      note("В таблице вычетов всё ещё указано «Illusions of more than one rotation» (формулировка ISU), хотя p. 41 и p. 5 запрещают в США любые иллюзии. (p. 97)", 97, kind="warn")),
  ]}

# ================================================================== PATTERN DANCE CATALOG (rule-based for the 29 diagrams)
from dances import D as DANCES
from content import _tc
def ev_ru(t): return t.replace("1st dance", "1-й танец").replace("2nd dance", "2-й танец")
SKATE = {
  "1 sequence of A-Steps (2 sections)": "1 последовательность A-Steps (2 секции)",
  "1 sequence of A-Steps, evaluated as 2 sections": "1 последовательность A-Steps, оценивается как 2 секции",
  "1 sequence, 2 sections: 1WW steps 1–12, 2WW steps 13–22": "1 последовательность, 2 секции: 1WW — шаги 1–12, 2WW — шаги 13–22",
  "1 sequence: Section 1 A-Steps 5–14, Section 2 Variation": "1 последовательность: секция 1 — A-Steps 5–14, секция 2 — Variation",
  "2 sequences of A-Steps": "2 последовательности A-Steps",
  "2 sequences, all skaters the same steps": "2 последовательности, у всех одинаковые шаги",
  "3 sequences": "3 последовательности",
  "3 sequences of A-Steps": "3 последовательности A-Steps",
  "3 sequences, all skaters the same steps": "3 последовательности, у всех одинаковые шаги",
  "3 sequences: A, B, A": "3 последовательности: A, B, A",
  "3 sequences: A-Steps, B-Steps, A-Steps": "3 последовательности: A-Steps, B-Steps, A-Steps",
  "4 sequences of A-Steps": "4 последовательности A-Steps",
  "A-Steps 33 through the restart to 20": "A-Steps с 33 через рестарт до 20",
  "Seq. 1 A, Seq. 2 B (2 sections each)": "посл. 1 A, посл. 2 B (по 2 секции)",
  "Seq. 1 A-Steps, Seq. 2 B-Steps": "посл. 1 A-Steps, посл. 2 B-Steps",
  "Seq. 1 A-Steps, Seq. 2 B-Steps + ChSl/ChSp/ChTw exit": "посл. 1 A-Steps, посл. 2 B-Steps + выход ChSl/ChSp/ChTw",
  "Seq. 1 A-Steps, Seq. 2 Variation": "посл. 1 A-Steps, посл. 2 Variation",
  "Seq. 1 B-Steps (#20 LFO3 – #21 RBO), Seq. 2 A-Steps": "посл. 1 B-Steps (#20 LFO3 – #21 RBO), посл. 2 A-Steps",
  "Seq. 1 B-Steps (#24 RFO3 – #25 LBO), Seq. 2 A-Steps": "посл. 1 B-Steps (#24 RFO3 – #25 LBO), посл. 2 A-Steps",
  "Seq. 1 B-Steps, Seq. 2 Variation": "посл. 1 B-Steps, посл. 2 Variation"}
def bpm_ru(t):
    return ("не менее %s уд./мин" % t[9:]) if t.startswith("at least ") else "%s уд./мин" % t
def meas_ru(t):
    m = re.match(r"(\d+) of (\d+) beats$", t)
    return "%s тактов по %s %s" % (m.group(1), m.group(2), "доли" if m.group(2) in ("2", "3", "4") else "долей") if m else t
KP_REPL = [
  ("Variation: first S Step, first forward Counter, first forward outside 3-Turn", "Variation: первый S Step, первый Counter вперёд, первый 3-Turn вперёд-наружу"),
  ("Variation: first forward S Step, first forward Counter, first double Twizzle", "Variation: первый S Step вперёд, первый Counter вперёд, первый двойной Twizzle"),
  ("Variation: first forward Bracket, first forward Rocker, first triple Twizzle", "Variation: первый Bracket вперёд, первый Rocker вперёд, первый тройной Twizzle"),
  ("Variation: first back outside C Step and first single Twizzle", "Variation: первый C Step назад-наружу и первый одинарный Twizzle"),
  ("Variation: first LFO 3-Turn and first RFO 3-Turn", "Variation: первый 3-Turn LFO и первый 3-Turn RFO"),
  ("Variation: first forward outside 3-Turn", "Variation: первый 3-Turn вперёд-наружу"),
  ("Correct Distance (≤ 2 arm lengths, 50% of the sequence/section)", "Правильная дистанция (≤ 2 длины руки, 50% последовательности/секции)"),
  ("Correct Required Turn/Steps by both partners (see Shadow Dance page)", "Required Turn/Steps правильно у обоих партнёров (см. страницу Shadow Dance)"),
  ("correct cross behind", "правильное скрещивание сзади"), ("correct cross roll", "правильный cross roll"),
  ("correct cross", "правильное скрещивание"), ("correct edges", "правильные рёбра"), ("correct timing", "правильный тайминг"),
  ("correct turns", "правильные повороты"), ("correct turn", "правильный поворот"), ("change of edge", "смена ребра"), ("leg swing", "мах ноги"),
  ("cross roll", "cross roll"), ("(chassés)", "(шассе)"), (", edges", ", рёбра"), (", turns", ", повороты"), (", turn", ", поворот"), (", timing", ", тайминг"),
  (" and ", " и ")]
def kp_ru(t):
    for a, b in KP_REPL: t = t.replace(a, b)
    t = re.sub(r"(?<![-\w/])(?<!C )(?<!S )Steps\b", "шаги", t); t = re.sub(r"(?<![-\w/])(?<!C )(?<!S )Step\b", "шаг", t)
    t = re.sub(r"^шаги", "Шаги", t); t = re.sub(r"^шаг", "Шаг", t)
    return t.replace("Seq. ", "посл. ").replace("Section ", "секция ")
PART = {"Sequence": "Последовательность", "Sequence 1": "Последовательность 1", "Section 1": "Секция 1", "Section 2": "Секция 2", "Seq. 1 B": "Посл. 1 B", "Seq. 2 A": "Посл. 2 A"}
DNOTE = {"Diagram prints the maximum sequence time as “0:025.2” (typo).": "На схеме максимальное время последовательности напечатано как «0:025.2» (опечатка).",
         "The diagram prints a maximum sequence time of 0:35.7; the timing chart (p. 99) gives 0:23.4, used here.": "На схеме максимальное время последовательности — 0:35.7; в timing chart (p. 99) — 0:23.4, здесь используется оно.",
         "Own level chart: Level 1 = 75% + 1 Key Point … Level 4 = 100% + 4 Key Points.": "Своя таблица уровней: Level 1 = 75% + 1 Key Point … Level 4 = 100% + 4 Key Points.",
         "V2: the step line on p. 62 still says “Steps 5-15”; the Section 1 heading and level table give Steps 5–14 (10 steps).": "V2: в строке шагов на p. 62 по-прежнему «Steps 5-15», а в заголовке секции 1 и таблице уровней — Steps 5–14 (10 шагов)."}
def _dance_sec(x):
    rows = [("Вид", ev_ru(x["event"])), ("Что катают", SKATE[x["skate"]]), ("Темп", bpm_ru(x["bpm"])), ("Тактов в последовательности", meas_ru(x["meas"])),
            ("Время последовательности", "минимум %s · максимум %s" % (x["tmin"], x["tmax"]) if x["tmin"] != "—" else "максимум %s" % x["tmax"]),
            ("Максимальное время катания", x["overall"]), ("Максимальный уровень", "Level %d" % x["maxlv"])]
    rows.append(("Key Points" if not x["kps"][0].startswith("Cross") else "Key Points (Shadow)", "\n".join("• " + kp_ru(k) for k in x["kps"])))
    blocks = [kv(rows, x["page"]),
              table(["Часть", "Шаги", "Число шагов", "Base (50%)", "75%", "90%"], [[PART[a], b, str(n), str(s5), str(s7), str(s9)] for a, b, n, s5, s7, s9 in x["steps"]], x["page"],
                    caption="Сколько шагов нужно для каждого порога уровня")]
    if x.get("note"): blocks.append(note(DNOTE[x["note"]] + " (p. %d)" % x["page"], x["page"], kind="warn"))
    return sec("pd-" + x["slug"], x["name"], x["page"], *blocks, level=3)

PAGES["pattern-dances"] = {
  "title": "Каталог pattern dances и timing chart — 2027 Solo Dance Series",
  "lead": "Все 29 схем pattern dances Series 2027 в одном месте: темп, время последовательностей, максимальное время катания, Key Points и сколько шагов нужно для каждого уровня, — плюс timing chart для Skater’s Choice.",
  "sections": [
    sec("pd-how", "Как читать эту страницу", 46,
      bullets(["Каждый танец катается шагами **Solo Series Dance Steps** по своей схеме; сами схемы — в PDF USFS (ссылка у каждого танца). (p. 44)",
               "**Время последовательности** — окно, которое проверяет рефери, засекая вашу музыку: секундомер запускается на первую долю и останавливается на первую долю такта после последнего такта последовательности. (p. 86)",
               "**Максимальное время катания** идёт от первого движения до финальной остановки; превышение — вычет за время программы. (p. 8)",
               "Число шагов — собственные цифры Handbook для 50%, 75% и 90% шагов; для Level 4 нужно 100% без срыва. (pp. 46, 63, 69)"], 46)),
    sec("pd-calc", "Проверьте музыку", 8, note("Введите BPM трека или отстучите бит в [link:/usfs-solo-dance/music-calculator|калькуляторе темпа музыки] — он покажет, укладывается ли музыка в темп и окно времени последовательности вашего танца.", None)),
    sec("pd-b", "Виды Solo Pattern Dance (Appendix B)", 46, p("Preliminary – International: первый и второй (Variation) танец каждого уровня.", 46)),
    *[_dance_sec(x) for x in DANCES if 47 <= x["page"] <= 62],
    sec("pd-c", "Combined (Appendix C)", 63, p("Pattern Dance у Juvenile, Intermediate и Novice и Pattern Dance Elements в Rhythm Dance у Junior и Senior.", 63)),
    *[_dance_sec(x) for x in DANCES if 64 <= x["page"] <= 68],
    sec("pd-d", "Shadow Dance (Appendix D)", 69, p("Один танец на уровень Shadow. Key Points: cross tracking, дистанция и — с Pre-Gold — Required Turn/Steps.", 69)),
    *[_dance_sec(x) for x in DANCES if x["page"] >= 70],
    sec("pd-timing", "Timing chart для Skater’s Choice (v2.0, 30 октября 2026)", 98,
      table(["Танец", "Последовательности", "BPM", "Такты × доли", "Мин. последовательность", "Макс. последовательность", "Макс. всего"],
            [[r["dance"], r["sequences"], r["bpm"], "%s × %s" % (r["measures_per_sequence"], r["beats_per_measure"]), ":" + r["min_seq"], ":" + r["max_seq"], r["max_overall"]] for r in _tc], 98,
            caption="Все танцы таблицы, включая те, что не катаются в Series 2027"),
      note("Для парных квалификационных танцев Juvenile–Novice таблица отсылает к отметкам времени рефери на внутренних схемах Key Points. При очень близком времени решение в пользу спортсмена. (pp. 98–99)", 99, kind="rule"),
      note("Сверка: все времена последовательностей на схемах совпадают с этой таблицей, кроме максимума Viennese Waltz (на схеме 0:35.7, в таблице 0:23.4). У Dutch, Willow, Starlight и Viennese Waltz окна времени соответствуют ±2 BPM, хотя на схемах указано ±3.", None)),
  ]}

# ================================================================== MUSIC CALCULATOR
PAGES["music-calculator"] = {
  "title": "Калькулятор темпа музыки Skater’s Choice — 2027 Solo Dance Series",
  "lead": "Проверьте музыку Skater’s Choice до загрузки: введите BPM, отстучите бит или засеките одну последовательность, как рефери, — и посмотрите, укладываются ли темп и время последовательности в правила Series 2027 для вашего танца.",
  "sections": [
    sec("calc-tool", "Проверьте музыку", 8,
      note("**Только для Solo Dance Series 2027.** Калькулятор считает по правилам и схемам pattern dance из 2027 Solo Dance Series Handbook V2 (темп ± 2 BPM, ± 3 для вальсов, стр. 8), включая Shadow Dance, Paso Doble для Novice и секции PDE у Junior/Senior. Для соревнований Ice Dance (пары) и тестов по pattern dance — [link:/skaters-choice-music-calculator|калькулятор темпа Skater’s Choice для Ice Dance и тестов].", 8),
      {"k": "calc", "data": CALC, "page": 8}),
    sec("calc-how", "Как работает проверка", 86,
      bullets(["**Темп:** музыка должна быть в пределах ±2 ударов в минуту от требуемого темпа (±3 для вальсов) и в стиле танца. (p. 8)",
               "**Время последовательности:** рефери засекает одну последовательность от первой доли до первой доли следующего такта и сравнивает с окном на схеме; при очень близком времени решение в пользу спортсмена. (pp. 86, 99)",
               "**Время катания:** от первого движения до финальной остановки; максимум — на каждой схеме. Калькулятор показывает, сколько из него остаётся на вступление и концовку. (p. 8)",
               "У Dutch, Willow, Starlight и Viennese Waltz окна времени соответствуют ±2 BPM, хотя на схемах указано ±3, — калькулятор проверяет оба варианта и показывает, какой не проходит. (pp. 48, 59, 72, 75)",
               "Все танцы в одной таблице: [link:/usfs-solo-dance/pattern-dances#pd-timing|timing chart для Skater’s Choice] (v2.0, 30 октября 2026). (pp. 98–99)"], 86),
      note("Вспомогательный инструмент Krigor Studio, не официальный инструмент USFS. Решает замер рефери на соревновании.", None)),
  ]}

# ================================================================== ISU vs USFS
PAGES["isu-vs-usfs"] = {
  "title": "ISU и USFS Solo Ice Dance — различия (2027)",
  "lead": "U.S. Series и International Solo Ice Dance совпадают в большинстве технических правил, но не во всех. Где они расходятся в 2026/27 и 2027 — категории, pattern dances, иллюзии, вычеты и другое.",
  "sections": [
    sec("cmp-why", "Почему это важно", 5,
      p("Большая часть Handbook USFS повторяет тексты ISU по Solo Ice Dance — часто дословно — и использует те же коды элементов. Фигурист, выступающий в обеих системах, всё равно может потерять баллы на различиях ниже. Сам Handbook USFS предупреждает об одном из них — об иллюзиях. (p. 5)", 5)),
    sec("cmp-table", "Сравнение", 5,
      table(["Тема", "ISU International Solo Ice Dance 2026/27", "USFS Solo Dance Series 2027"], [
        ["Сезон", "2026/27 (сезон ISU)", "Series «2027»: регистрация 4 янв – 1 апр 2027, в конце — National Solo Dance Final"],
        ["Как определяется категория", "По **возрасту** (до 1 июля): Basic Novice до 14 · Intermediate Novice до 16 · Advanced Novice 10–17 · Junior 13–20 · Senior 17+", "По **сданным** (и не сданным) **тестам**: Pre-Juvenile (до 13, пилот) · Juvenile · Intermediate · Novice · Junior · Senior"],
        ["Сегменты на уровне Novice", "**Два** Pattern Dances + Free Dance", "**Один** Pattern Dance + Free Dance"],
        ["Pattern dances", "Basic Novice: Willow Waltz, Tango Fiesta · Intermediate Novice: Foxtrot, American Waltz · Advanced Novice: Paso Doble + хореографический выход, Blues", "Juvenile: Tango Fiesta · Intermediate: Foxtrot · Novice: Paso Doble + хореографический выход"],
        ["Длительность Free Dance", "1:30 / 1:50 / 2:20 / 3:00 / 3:30", "Так же: 1:30 (Pre-Juvenile, Juvenile) / 1:50 / 2:20 / 3:00 / 3:30"],
        ["Максимальный уровень Free Dance (уровни Novice)", "Basic Novice L1 · Intermediate Novice L2 · Advanced Novice L3", "Pre-Juvenile L1 · Juvenile L2 · Intermediate L3 · Novice L4"],
        ["Rhythm Dance Junior / Senior", "«Rhythm and Waltz»; Westminster Waltz (Junior), Golden Waltz + CDE (Senior)", "Та же тема, те же Pattern Dance Elements и CDE"],
        ["Хореографические элементы в Senior Free Dance", "**Два** разных", "Так же: **два** разных (исправлено в V2) (p. 17)"],
        ["Иллюзии", "Запрещены, только если **больше одного оборота** — иллюзия в один оборот разрешена", "**Все иллюзии запрещены** (запрет США сохраняется)"],
        ["Вычет за запрещённый элемент", "−2.0 Junior/Senior, **−1.0** категории Novice", "**−2.0 во всех категориях** (−1.0 зачёркнут на p. 41; на p. 19 всё ещё упомянут 1.0 для Novice)"],
        ["Остальные вычеты", "Половина для категорий Novice", "Половина для Pre-Juvenile – Novice и для Preliminary – Silver pattern, Variation и Shadow"],
        ["Названия поворотов", "Mohawk, Choctaw", "На схемах — C Step (= Mohawk), S Step (= Choctaw)"],
        ["Только в США", "—", "Виды Solo Pattern Dance Preliminary – International, Variation Dances, Shadow Dance (пары фигуристов), пилотный Pre-Juvenile Free Dance"],
      ], 5, caption="Колонка ISU: ISU General Rules and Requirements v4.1 и Technical Rules v5.0 в том виде, как они опубликованы на наших страницах ISU")),
    sec("cmp-same", "Что совпадает", 18,
      bullets(["Характеристики уровней Dance Spins, Edge Elements, твизлов, дорожек, One Foot Turns, CDE и хореографических элементов следуют текстам ISU. (pp. 18–41)",
               "Одна retrogression или петля в Choreographic Character Step Sequence, символ «e» у хореографических элементов, Charlotte «45 градусов или меньше». (p. 5)",
               "Sequential Twizzles на уровнях Novice: между твизлами до двух шагов. (pp. 11–13)"], 18)),
    sec("cmp-links", "Полные правила", 5,
      bullets(["ISU: [link:/solo-ice-dance-rules|Solo Ice Dance Rules 2026/27] — по категориям: [link:/solo-ice-dance-rules/basic-novice|Basic Novice], [link:/solo-ice-dance-rules/intermediate-novice|Intermediate Novice], [link:/solo-ice-dance-rules/advanced-novice|Advanced Novice], [link:/solo-ice-dance-rules/junior|Junior], [link:/solo-ice-dance-rules/senior|Senior].",
               "USFS: [link:/usfs-solo-dance/juvenile|Juvenile], [link:/usfs-solo-dance/intermediate|Intermediate], [link:/usfs-solo-dance/novice|Novice], [link:/usfs-solo-dance/junior|Junior], [link:/usfs-solo-dance/senior|Senior]."], 5),
      note("Сравнение подготовлено Krigor Studio по обоим официальным документам. Для своих соревнований действует текст своей федерации.", None)),
  ]}

# ================================================================== GLOSSARY
GLOSS_RU = [
  ("A-Steps / B-Steps", "«Женские» (ведомые) и «мужские» (ведущие) шаги pattern dance. Солисты катают шаги, указанные для каждого танца."),
  ("Solo Series Dance Steps", "Набор шагов, которые все участники катают в танце в Series, — как на схеме."),
  ("Sequence / Section", "Последовательность — полный рисунок танца; в некоторых танцах последовательность оценивается двумя секциями."),
  ("Key Point", "Группа шагов, где проверяются правильные рёбра, повороты, постановка ноги и тайминг; отмечается Yes, Timing, No или X. Для уровня засчитывается только «Yes»."),
  ("Interruption", "Срыв: заданные шаги пропущены из-за падения, спотыкания, потери равновесия или касания. Неверный шаг или неверный тайминг сами по себе срывом не считаются."),
  ("C Step (Mohawk)", "Поворот с одной ноги на другую, вперёд-назад или назад-вперёд, на ребре того же типа (наружное на наружное или внутреннее на внутреннее). Open и Closed C Steps различаются тем, куда ставится свободная нога."),
  ("S Step (Choctaw)", "Поворот с одной ноги на другую со сменой ребра (наружное на внутреннее или внутреннее на наружное). Бывают Open, Closed и Swing S Steps."),
  ("Cross Roll (CR)", "Свободная нога проходит мимо опорной и ставится на лёд на новую наружную дугу — получается «перекатывающее» движение."),
  ("Cross Stroke (XS)", "Шаг, начатый со скрещенными ногами, так что толчок идёт с наружного ребра освобождающейся ноги."),
  ("Crossed step in front / behind (XF / XB)", "Свободная нога ставится на лёд плотно скрещенной впереди / сзади опорной ноги (скрещивание ниже колен)."),
  ("Swing Roll / Swing Rocker / Swing Counter", "Шаги или повороты, в которых свободная нога делает мах мимо опорной до или после."),
  ("Slip Step", "Шаг по прямой на обоих лезвиях плашмя, свободная нога скользит вперёд до полного вытягивания."),
  ("Twizzle", "Поворот на одной ноге с перемещением и одним или несколькими быстрыми непрерывными оборотами. Одинарный = 1–1,5, двойной = 2–2,5, тройной = 3–3,5 оборота."),
  ("Cross Tracking (Shadow)", "Партнёры едут рядом вдоль катка и на торцевом рисунке пересекают след друг друга, меняясь сторонами для следующей последовательности."),
  ("Variation Dance", "Одна последовательность pattern dance, за которой следует собственная дорожка фигуриста в духе pattern dance с обязательными поворотами."),
  ("PDE", "Pattern Dance Element — часть pattern dance внутри Rhythm Dance Junior/Senior (1WW, 2WW, 1GW)."),
  ("CDE", "Creative Dance Element — новый элемент Rhythm Dance Senior с остановкой, скольжением и подачей на все четыре стороны."),
  ("ChSt · ChSl · ChSp · ChTw", "Хореографические Character Step Sequence · Sliding Movement · Spinning Movement · Twizzling Movement."),
  ("SpEe · CrEe · SeEe · IBEe", "Edge Elements типа Spiral · Crouch · Spread Eagle · Ina Bauer."),
  ("DSp", "Dance Spin (вращение)."),
  ("MiSt · DiSt · CiSt · SeSt", "Дорожки: Midline · Diagonal · Circular · Serpentine."),
  ("OFT", "One Foot Turns Sequence: Rocker, Bracket, Counter и Twizzle на одной ноге."),
  ("SqTw · SoTw", "Sequential Twizzles (два твизла, мало шагов между ними) · Solo Twizzle Series (Free Dance Junior/Senior)."),
  ("ExEl", "Extra Element — элемент сверх разрешённого числа или вращение/элемент на ребре внутри дорожки: без стоимости и с вычетом."),
  ("* (asterisk)", "Элемент не по требованиям: без стоимости, но без вычета."),
  ("e", "Засчитанный хореографический элемент с ошибкой: GOE на одну ступень ниже, максимум +4."),
  ("< / <<", "Срыв Pattern Dance Element не длиннее одного такта / длиннее одного такта: уровень −1 / −2."),
  ("F / Fx", "Падение в элементе / несколько падений в элементе."),
  ("PPC", "Planned Program Content — лист с планом программы, без него фигурист не выходит на лёд."),
  ("NQ", "Nonqualifying — соревнование вне Series; те же pattern dances и технические правила, если объявление не добавляет условий."),
  ("NSDF", "National Solo Dance Final — завершение Series; приглашения получают лучшие фигуристы каждой Section."),
  ("IJS · ijsLive", "International Judging System; ijsLive публикует результаты в реальном времени и обязателен на соревнованиях Series."),
]
from content import GLOSS
assert [a for a, _, _ in GLOSS] == [a for a, _ in GLOSS_RU]
PAGES["glossary"] = {
  "title": "Глоссарий и коды элементов — 2027 Solo Dance Series",
  "lead": "Термины и коды Handbook 2027 Solo Dance Series простыми словами — от C Step и Key Point до ExEl и символа «e».",
  "sections": [
    sec("gl-terms", "Термины и коды", 43,
      table(["Термин / код", "Значение", "Страница Handbook"], [[a, b, "(p. %d)" % pg] for (a, b), (_, _, pg) in zip(GLOSS_RU, GLOSS)], 43)),
  ]}

# ------------------------------------------------------------------ TI diagram URL (Junior/Senior notes)
TI = "https://dxbhsrqyrr690.cloudfront.net/sidearm.nextgen.sites/usafs.sidearmsports.com/documents/2026/12/2/2026_-_2027_Solo_Ice_Dance_-_Jr._and_Sr._PDE_TI_Diagrams.pdf"
def _fix(o):
    if isinstance(o, str): return o.replace("TIURL", TI)
    if isinstance(o, list): return [_fix(x) for x in o]
    if isinstance(o, tuple): return tuple(_fix(x) for x in o)
    if isinstance(o, dict): return {k: (_fix(v) if k != "data" else v) for k, v in o.items()}
    return o
PAGES = _fix(PAGES)
