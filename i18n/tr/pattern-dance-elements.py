import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _common import U, P
H1 = "2. Pattern Dance Elements"
HEADINGS = {
 "pde-additional-principles-calling": "ДОПОЛНИТЕЛЬНЫЕ ПРИНЦИПЫ ОПРЕДЕЛЕНИЯ (ADDITIONAL PRINCIPLES OF CALLING)",
 "pde-characteristics-levels-pattern-dance-elements": "Characteristics of Levels для Pattern Dance Elements",
 "pde-basic-novice-will-be-evaluated": "Basic Novice оценивается до Level 2:",
 "pde-intermediate-novice-will-be-evaluated": "Intermediate Novice оценивается до Level 3:",
 "pde-advance-novice-junior-rhythm-will": "Advanced Novice и Junior Rhythm оцениваются до Level 4:",
 "pde-senior-rhythm-dance-will-be": "Senior Rhythm Dance оценивается до Level 4:",
 "pde-additional-definitions-specifications-notes": "ДОПОЛНИТЕЛЬНЫЕ ОПРЕДЕЛЕНИЯ, СПЕЦИФИКАЦИИ И ПРИМЕЧАНИЯ",
 "pde-key-points": "Key Points:",
}
ITEMS = {
 "pde-additional-principles-calling-p1": "<p>Применяется к Pattern Dance Elements:</p>",
 "pde-additional-principles-calling-li1": "Если Fall или Interruption происходит на входе в Pattern Dance Element или во время него и элемент сразу возобновлён, элемент определяется и получает Level в соответствии с требованиями, выполненными до и после Fall или Interruption, или игнорируется, если требования Basic Level не выполнены.",
 "pde-additional-principles-calling-li2": "Если фигурист начинает не с той стороны катка, Referee должен немедленно дать свисток и попросить начать заново с правильной стороны. TC может предупредить Referee по гарнитуре, если тот не заметил. Если свисток не дан, Technical Panel определяет каждый рисунок без штрафа для фигуриста. (Это не относится к Pattern Dance Element в RD: если он начат не с той стороны, элемент игнорируется.)",
 "pde-additional-principles-calling-li3": "Technical Panel определяет Key Points и правильность их исполнения тем же способом, что и Required Elements и Levels (т. е. большинством). Правильное или неправильное исполнение Key Points отражается в протоколе Judges Details per Skater так:",
 "pde-additional-principles-calling-li4": "«Yes» — «все Key Point Features выполнены и все рёбра/шаги удерживаются требуемое число долей», или",
 "pde-additional-principles-calling-li5": "«Timing» — «все Key Point Features выполнены, но одно или несколько рёбер/шагов не удерживаются требуемое число долей», или",
 "pde-additional-principles-calling-li6": "«No» — «одна или несколько Key Point Features не выполнены, независимо от того, удерживаются ли рёбра/шаги нужное число долей», либо Key Point не определён из-за падения или прерывания, или",
 "pde-additional-principles-calling-li7": "«X» — попытки выполнить Key Point не было.",
 "pde-additional-principles-calling-li8": "Если Pattern Dance Element прерван на один (1) такт или меньше (4 или 6 долей в зависимости от PDE), Key Points определяются как обычно, а Level снижается на 1. В протоколе Judges Details это отмечается знаком «<» — прерывание на один такт или меньше. " + U("(Применяется только к Pattern Dances с Key Points)"),
 "pde-additional-principles-calling-li9": "Если Pattern Dance Element прерван больше чем на один (1) такт (4 или 6 долей в зависимости от PDE), но 75% шагов выполнено, Key Points определяются как обычно, а Level снижается на 2. В протоколе Judges Details это отмечается знаком «<<» — прерывание больше чем на один такт. " + U("(Применяется только к Pattern Dances с Key Points)"),
 "pde-additional-principles-calling-li10": "Для Pattern Dance Elements прерывание происходит, когда непрерывность элемента нарушена и пропущен один или несколько предписанных шагов, например из-за падения, спотыкания, потери равновесия или касания льда. Прерывание — результат явной ошибки, из-за которой нарушается последовательность предписанных шагов. Неверный шаг, шаг, удержанный неверное число долей, плохо исполненный шаг или неправильное действие свободной ногой сами по себе прерыванием не являются, если последовательность продолжается без пропуска предписанных шагов. Такие ошибки отражаются в GOE и, если они происходят внутри Key Point, учитываются Technical Panel при оценке этого Key Point.",
 "pde-additional-principles-calling-li11": "Процент шагов для Pattern Dances оценивается по общему числу выполненных шагов.",
 "pde-additional-principles-calling-li12": "Последовательность Pattern Dance, в которой не выполнено 50% шагов (требование Basic Level), игнорируется и не занимает клетку (box).",
 "pde-key-points-li1": "Key Point выполнен правильно, когда выполнены все относящиеся к нему Key Points и все его рёбра/шаги удерживаются требуемое число долей.",
 "pde-key-points-li2": "Key Points и Key Point Features — технические требования, действующие один сезон и публикуемые в начале каждого сезона.",
 "pde-key-points-li3": "Technical Panel может пересмотреть Key Point на видео, но не в замедленной съёмке.",
 "pde-key-points-li4": "Смена ребра в последнюю ½ долю шага разрешена для подготовки толчка/перехода к следующему шагу (если не предписано иное).",
}
YES = lambda n: U("<strong>%s</strong>" % n)
CELLS = [
 P("Все танцы без Key Points и оцениваются до " + U("level 2"), "Судьи оценивают Pattern Dance через GOE"),
 P("<strong>Basic Level</strong>"), P("<strong>Level 1</strong>"), P("<strong>Level 2</strong>"),
 P("<strong>50% Pattern Dance</strong> выполнено."),
 P("<strong>75% Pattern Dance</strong> выполнено."),
 P(U("<strong>90% Pattern Dance</strong>") + U(" выполнено.")),
 P("Описаны " + U("2") + " Key Points, оценивается до " + U("Level 3")),
 P("<strong>Level 3</strong>"),
 P("<strong>50% Pattern Dance</strong> выполнено."),
 P("<strong>75% Pattern Dance</strong> выполнено И", U("<strong>1 Key Point</strong>") + U(" выполнен правильно.")),
 P("<strong>75% Pattern Dance</strong> выполнено И", U("<strong>2 Key Points</strong>") + U(" выполнены правильно.")),
 P(U("<strong>90% Pattern Dance</strong>") + U(" выполнено И"), U("<strong>2 Key Points</strong>") + U(" выполнены правильно.")),
 P("Описаны " + U("3") + " Key Points, оценивается до " + U("Level 4")),
 P("<strong>Level 4</strong>"),
 P("50% Pattern Dance Element выполнено"),
 P("75% Pattern Dance Element выполнено", "И", U("<strong>1 Key Point выполнен правильно</strong>")),
 P("75% Pattern Dance Element выполнено", "И", U("<strong>2 Key Points выполнены правильно</strong>")),
 P("90% Pattern Dance Element выполнено", "И", U("<strong>3 Key Points выполнены правильно</strong>")),
 P(U("100% Pattern Dance Element выполнено"), U("без прерывания"), U("И"), U("<strong>3 Key Points выполнены правильно</strong>")),
 P(U("Описаны 4 Key Points, оценивается до Level 4")),
 P(U("50% Pattern Dance Element выполнено")),
 P(U("75% Pattern Dance Element выполнено"), U("<strong>1 Key Point выполнен правильно</strong>")),
 P(U("75% Pattern Dance Element выполнено"), U("И"), U("<strong>2 Key Points выполнены правильно</strong>")),
 P(U("90% Pattern Dance Element выполнено"), U("И"), U("<strong>3 Key Points выполнены правильно</strong>")),
 P(U("100% Pattern Dance Element выполнено"), U("без прерывания"), U("И"), U("<strong>4 Key Points выполнены правильно</strong>")),
]
PLAIN = {
 "pde-additional-principles-calling-li1": "Упали или сбились и сразу продолжили — уровень дадут по всему, что выполнено до и после сбоя.",
 "pde-additional-principles-calling-li2": "Начали паттерн не с той стороны — судья остановит и попросит начать заново. В ритм-танце паттерн-элемент, начатый не с той стороны, не засчитывается вообще.",
 "pde-additional-principles-calling-li3": "В протоколе у каждого ключевого момента (Key Point) стоит отметка: Yes — всё верно; Timing — всё верно, но не выдержали счёт; No — не выполнено; X — даже не пытались.",
 "pde-additional-principles-calling-li8": "Сбились на один такт или меньше — минус один уровень (в протоколе знак «<»).",
 "pde-additional-principles-calling-li9": "Сбились больше чем на такт, но сделали 75% шагов — минус два уровня (знак «<<»).",
 "pde-additional-principles-calling-li10": "Прерывание — это когда из-за падения или потери равновесия пропущены шаги. Неверный или «смазанный» шаг без пропуска шагов — не прерывание, он отразится в оценке GOE.",
 "pde-additional-principles-calling-li12": "Сделали меньше половины шагов паттерна — его не засчитают совсем.",
 "pde-key-points-li1": "Ключевой момент засчитан, только если выполнено всё, что в нём требуется, и выдержан счёт на каждом ребре.",
 "pde-key-points-li3": "Ключевые моменты могут пересмотреть на видео, но без замедленного повтора.",
 "pde-key-points-li4": "В последние полдоли шага можно сменить ребро, чтобы подготовить толчок к следующему шагу.",
}
PLAIN_SECTIONS = {
 "pde-characteristics-levels-pattern-dance-elements": "Уровень паттерн-танца зависит от того, сколько шагов вы выполнили (50%, 75%, 90%, 100%) и сколько ключевых моментов (Key Points) сделали правильно. Basic Novice — без ключевых моментов, максимум уровень 2.",
}
