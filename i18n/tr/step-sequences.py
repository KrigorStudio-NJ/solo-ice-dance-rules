U = lambda t: '<span class="ks-rules-u">%s</span>' % t
P = lambda *ps: "".join('<div class="ks-rules-p"><p>%s</p></div>' % x for x in ps)
H1 = "6. Step Sequences (дорожки шагов)"
HEADINGS = {
 "st-additional-principles-calling": "ДОПОЛНИТЕЛЬНЫЕ ПРИНЦИПЫ ОПРЕДЕЛЕНИЯ (ADDITIONAL PRINCIPLES OF CALLING)",
 "st-step-sequences": "Применяется к Step Sequences:",
 "st-characteristics-levels-style-b-step": "Characteristics of Levels для элемента Style B Step Sequence:",
}
ITEMS = {
 "st-step-sequences-1": "Первая выполненная Step Sequence обязательной группы определяется как обязательная Step Sequence этой группы и получает Level или игнорируется, если требования Basic Level не выполнены. Последующие Step Sequences этой группы и Step Sequences группы, не соответствующей Required Elements для Rhythm Dance или Free Dance, не определяются. Если выполнен неверный элемент — «не по требованиям» (например, Circular Step Sequence вместо требуемой MiSt/DiSt), элемент называется, занимает клетку (box) и получает НУЛЕВУЮ стоимость, но вычет НЕ применяется. Например, CiSt*",
 "st-step-sequences-2": "Если в Step Sequence (включая ChSt) там, где это не разрешено, выполнено вращение (вращения) (FD) и/или Edge Element(s) (RD и FD), отвечающие требованию Basic Level, такие вращения или Edge Elements определяются как Extra Element(s) ExEl и получают вычет, например ChSt1+ExEl.",
 "st-step-sequences-3": "Если Fall или Interruption происходит на входе в Step Sequence или во время неё и элемент сразу возобновлён, элемент определяется и получает Level в соответствии с требованиями, выполненными до и после Fall или Interruption, или игнорируется, если требования Basic Level не выполнены.",
 "st-step-sequences-4": "Процент шагов для Step Sequence оценивается по всему рисунку, выполненному в предписанной форме: прямая, круг, серпантин, диагональ и т. д.",
 "st-step-sequences-5": "Difficult turns внутри retrogression (движения назад по рисунку) учитываются для Level, только если retrogression разрешена.",
 "st-characteristics-levels-style-b-step-p1": "<p>Примечания:</p>",
 "st-characteristics-levels-style-b-step-p2": "<p>Для Level учитывается только первая попытка каждого difficult turn. Список difficult turns: Rocker, Counter, Bracket, Single Twizzle — для Level 1 и 2, Double Twizzle — для Levels 1–4, Forward Outside Mohawk или Choctaw.</p>",
}
CELLS = [
 P("<strong>Требования</strong>"),
 P("<strong>Basic Level</strong>"), P("<strong>Level 1</strong>"), P("<strong>Level 2</strong>"), P("<strong>Level 3</strong>"), P("<strong>Level 4</strong>"),
 P("<strong>Interruptions</strong>", "<strong>Difficult Turn(s), выполненные правильно</strong>", "<strong>Multidirectional (в разных направлениях)</strong>", "<strong>Steps/Turns</strong>"),
 P("Не более 50% рисунка в сумме"),
 P("Не более 50% рисунка в сумме", "не менее <strong>1</strong> типа Difficult", "Turn"),
 P("Не более 25% рисунка в сумме", "не менее <strong>3</strong> типов Difficult Turns"),
 P("Не более 10% рисунка в сумме", "не менее <strong>4</strong> типов Difficult Turns", "<strong>Turns Multidirectional</strong>"),
 P("Без interruptions", "не менее <strong>5</strong> типов Difficult Turns", "<strong>Turns</strong>", "<strong>Multidirectional</strong>", "<strong>Все Steps/Turns чистые на 100%</strong>"),
]
PLAIN = {
 "st-step-sequences-1": "Засчитывается только первая дорожка каждого нужного вида. Сделали не тот вид дорожки (например, круговую вместо требуемой) — её назовут, но она ничего не стоит. Вычета при этом нет.",
 "st-step-sequences-2": "Вращение или элемент на ребре внутри дорожки, где это запрещено, станет лишним элементом с вычетом.",
 "st-step-sequences-3": "Упали или сбились в дорожке и сразу продолжили — уровень дадут по всему, что выполнено до и после сбоя.",
 "st-step-sequences-4": "Процент шагов считают по всему рисунку дорожки — прямой, круговой, серпантину или диагонали.",
 "st-step-sequences-5": "Сложные повороты при движении назад по рисунку идут в зачёт, только если такое движение в этой дорожке разрешено.",
 "st-characteristics-levels-style-b-step-p2": "Каждый сложный поворот засчитывается только с первой попытки. Одинарный твизл идёт только на уровни 1–2, двойной — на все уровни.",
}
PLAIN_SECTIONS = {
 "st-characteristics-levels-style-b-step": "Чем выше уровень, тем меньше допустимых сбоев по рисунку (от 50% до нуля) и тем больше разных типов сложных поворотов (от 1 до 5). Для уровня 4 все шаги должны быть идеально чистыми.",
}
