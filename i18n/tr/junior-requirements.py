import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import U, UL
from _reqcommon import RD_MUSIC, SHORT_EDGE, STEP_DEF, C_RULE, FD_MUSIC, SPIN, STEP_FD
H1 = "Solo Ice Dance Junior — Rhythm Dance и Free Dance"
LEAD = "Требования к Rhythm Dance Junior («Rhythm and Waltz», PDE Westminster Waltz) и Free Dance на 2026/27."
HEADINGS = {
 "req-3": "3 Solo Ice Dance Junior",
 "req-jr-rd": "3.1 Требования к Rhythm Dance",
 "req-jr-fd": "3.2 Требования к Free Dance",
}
ITEMS = {
 "req-jr-fd-p1": "<p>*Список хореографических ограничений — на странице 22. Намеренное касание льда рукой (руками), когда это не разрешено, считается запрещённым элементом.</p>",
}
CELLS = [
 "Продолжительность", "<p>2:50 +/- 10 секунд</p>", "Требования к музыке", RD_MUSIC,
 "Edge Element", SHORT_EDGE,
 "Step Sequence",
 "<p><strong>Одна (1) Step Sequence (Style B)</strong></p>" + UL("Под любой танцевальный ритм/стиль.", "Рисунок — ТОЛЬКО Midline или Diagonal.") + "<p>Не разрешено:</p>" + UL("Петли", "Retrogressions") + "<p>Примечание: во время Step Sequence разрешена одна (1) остановка до 5 секунд.</p>",
 "Sequential Twizzle Series",
 "<p><strong>Один (1) Set of Sequential Twizzles.</strong> Два твизла один за другим, между ними до одного (1) шага. " + STEP_DEF + "</p>" + UL("Можно выполнять в любом месте программы, кроме обязательной дорожки шагов.", "Требования к level — как в сезоне 2025/26.") + "<p>" + C_RULE + "</p>",
 "Pattern Dance Element",
 "<p><strong>Один (1) круг Westminster Waltz, оценивается двумя (2) секциями:</strong></p>" + UL("1WW (секция 1), шаги #1–12, сразу за ней 2WW (секция 2), шаги 13–22.", "Начиная с шага #1 секции 1WW, танец катается по левую сторону от судей.") + "<p>Под любую вальсовую музыку/стиль с постоянным темпом: минимум 54 трёхдольных такта в минуту; 162 доли в минуту, размер ¾ или 6/8.</p><p>Продолжительность: любое целое число музыкальных фраз. Первый шаг танца — на первую долю музыкальной фразы.</p><p>*Key Points и схемы — в Pattern Dance Appendix A. " + U("Рисунок — по выбору.") + "</p>",
 "Дополнительная информация",
 "<p><strong>Рисунок:</strong> в этом сезоне ограничений по рисунку нет.</p><p><strong>Остановки:</strong></p>" + UL("После старта отсчёта фигурист не должен оставаться на месте дольше 5 секунд в начале и/или в конце программы.", "Во время программы (кроме начала и/или конца) разрешена 1 полная остановка не дольше 5 секунд. Эту одну (1) разрешённую остановку можно сделать во время Step Sequence.") + "<p><strong>Касание льда руками:</strong></p>" + UL("Касаться льда руками не разрешено — это запрещённый элемент, technical panel применяет соответствующий вычет.") + "<p><strong>Примечания:</strong></p>" + UL("Любое вращательное движение на месте не считается остановкой.", "Стоять на коленях или скользить на двух коленях нельзя — судейская бригада и technical panel считают это падением."),
 "<p>3:00 +/- 10 секунд</p>", "Музыка", FD_MUSIC % "до",
 "Edge Elements",
 "<p><strong>Два варианта:</strong></p><p>1) Один (1) Combination Edge Element</p><p>ИЛИ</p><p>2) Два (2) Short Edge Elements разных типов. (Тип Spiral можно повторить один раз — с разными позициями)</p><p>Combination Edge Elements — не дольше 13 секунд в сумме.</p><p>Short Edge Elements — не дольше 8 секунд.</p>",
 "Вращение (Spin)", SPIN % "Вращения прыжком и входы прыжком (Flying Spins / Flying Entries)",
 STEP_FD % ", если она выбрана как Choreographic Element",
 "One Foot Turn Sequence",
 "<p><strong>Одна (1) One Foot Turn Sequence в любом месте программы.</strong> Должна включать difficult turns: Rocker, Bracket, Counter, Twizzle (Single Twizzle идёт на Levels 1 и 2, Double Twizzle — на Levels 1–4). *Twizzle не последним поворотом считается положительным признаком для GOE.</p>",
 "Solo Twizzle Series",
 "<p><strong>Одна (1) Solo Twizzle Series.</strong> Между 1-м и 2-м твизлом нужно не менее двух шагов, но не более четырёх. " + STEP_DEF + "</p><p>" + C_RULE + "</p>",
 "Choreographic Elements",
 "<p><strong>Два (2) разных Choreographic Elements на выбор из следующих:</strong></p>" + UL("Choreographic Character Step Sequence (начинается с остановки или скользящего торможения) *В сезоне 2026/27 разрешена одна (1) retrogression или петля.", "Choreographic Sliding Movement", "Choreographic Spinning Movement", "Choreographic Twizzling Movement (только после обязательных Twizzles)"),
]
PLAIN = {
 "req-jr-fd-p1": "Специально касаться льда руками, где это не разрешено, — это запрещённый элемент.",
}
PLAIN_SECTIONS = {
 "req-jr-rd": "Ритм-танец Junior: 2:50 ±10 с, тема «Rhythm and Waltz» — вальс плюс хотя бы ещё один ритм. Элементы: короткий элемент на ребре, дорожка Style B (только midline или diagonal), серия из двух твизлов и паттерн-элемент Westminster Waltz.",
 "req-jr-fd": "Произвольный Junior: 3:00 ±10 с, в музыке нужна смена темпа. Элементы: элементы на ребре (комбинация или два коротких), вращение, дорожка Style B, серия поворотов на одной ноге, соло-твизлы и два хореографических элемента.",
}
