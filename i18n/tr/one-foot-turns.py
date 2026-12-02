U = lambda t: '<span class="ks-rules-u">%s</span>' % t
P = lambda *ps: "".join('<div class="ks-rules-p"><p>%s</p></div>' % x for x in ps)
H1 = "7. One Foot Turns Sequence (серия поворотов на одной ноге)"
HEADINGS = {
 "oft-additional-principles-calling": "ДОПОЛНИТЕЛЬНЫЕ ПРИНЦИПЫ ОПРЕДЕЛЕНИЯ (ADDITIONAL PRINCIPLES OF CALLING)",
 "oft-additional-definitions-specifications-definitions-notes": "Дополнительные определения, уточнения к определениям и примечания",
 "oft-notes": "Примечания:",
 "oft-characteristics-levels-one-foot-turns": "Characteristics of Levels для элемента One Foot Turns Sequence",
}
ITEMS = {
 "oft-additional-principles-calling-1": "One Foot Turns Sequence состоит из Difficult Turns, выполненных на одной ноге.",
 "oft-additional-principles-calling-2": "Элемент One Foot Turn определяется, если были попытки всех четырёх поворотов или фигурист пропустил один (1) или два (2) поворота из-за ошибки.",
 "oft-additional-principles-calling-3": "Два difficult turns, использованные как часть хореографии или как вход в другой элемент либо выход из него, не определяются как One Foot Turn.",
 "oft-additional-principles-calling-4": "Можно включать дополнительные повороты на одной ноге и power-pulls.",
 "oft-additional-principles-calling-5": "Если во время One Foot Turns Sequence происходит потеря контроля с дополнительной опорой и элемент продолжается без прерывания, его Level снижается на один за каждую ошибку.",
 "oft-additional-principles-calling-6": "Если во время One Foot Turn Sequence происходит Fall или Interruption и элемент сразу возобновлён, элемент определяется и получает Level в соответствии с требованиями, выполненными до Fall или Interruption, или игнорируется, если требования Basic Level не выполнены.",
 "oft-additional-principles-calling-7": "Подскоки/прыжки с приземлением на ту же ногу во время One Foot Turns Sequence разрешены.",
 "oft-additional-definitions-specifications-definitions-notes-p1": "<p>Типы Difficult turns в One Foot Turns Sequence: Bracket, Rocker, Counter, Twizzle (Twizzle с одним вращением — «Single Twizzle» — засчитывается только для Level 1 и 2; «Double Twizzle» — для Levels 1–4), выполненные на чётких и узнаваемых рёбрах в соответствии с определениями поворотов.</p>",
 "oft-notes-p1": "<p>Ошибка в любой части поворота означает, что поворот не учитывается для Level. Это относится и к ошибке в любой части Single Twizzle или «Double Twizzle»: весь Twizzle не учитывается для Level. Например, если фигурист включает «Double Twizzle» как Difficult Turn и ошибается в любой его части, он не засчитывается даже как «Single Twizzle».</p>",
 "oft-characteristics-levels-one-foot-turns-li1": "Для Level учитывается только первая попытка Difficult Turn.",
 "oft-characteristics-levels-one-foot-turns-li2": "Для Level 3 и 4 Twizzle должен быть не менее чем в два вращения — «Double Twizzle»",
 "oft-characteristics-levels-one-foot-turns-li3": "Для Senior любой Twizzle, выполненный последним из четырёх (4) поворотов, не учитывается для Level.",
}
CELLS = [
 P("<strong>Basic Level</strong>"), P("<strong>Level 1</strong>"), P("<strong>Level 2</strong>"), P("<strong>Level 3</strong>"), P("<strong>Level 4</strong>"),
 P("Выполнено не менее <strong>2 типов</strong> One Foot Turn", U("(") + "Должны быть попытки всех 4 поворотов, если 1 или 2 не пропущены из-за ошибки)"),
 P("<strong>1 тип</strong> One Foot Turns выполнен правильно"),
 P("<strong>2 разных типа</strong> One Foot Turns выполнены правильно"),
 P("<strong>3 разных типа</strong> One Foot Turns выполнены правильно"),
 P("<strong>ВСЕ 4 разных</strong> типа One Foot Turns выполнены правильно", "И", "<br/>Все повороты чистые на 100%"),
]
PLAIN = {
 "oft-additional-principles-calling-2": "Элемент засчитают, если вы пытались сделать все четыре поворота или сорвали один-два из-за ошибки.",
 "oft-additional-principles-calling-3": "Два сложных поворота в связке или на входе/выходе из другого элемента — это ещё не серия поворотов на одной ноге.",
 "oft-additional-principles-calling-5": "Коснулись льда, но продолжили серию — минус один уровень за каждую такую ошибку.",
 "oft-additional-principles-calling-6": "Упали или сбились и сразу продолжили — уровень дадут только за то, что выполнено до сбоя.",
 "oft-additional-principles-calling-7": "Подскок или прыжок с приземлением на ту же ногу в серии разрешён.",
 "oft-notes-p1": "Любая ошибка в повороте — и он на уровень не идёт. Неудачный двойной твизл не засчитают даже как одинарный.",
 "oft-characteristics-levels-one-foot-turns-li2": "Для уровней 3 и 4 твизл в серии должен быть двойным.",
 "oft-characteristics-levels-one-foot-turns-li3": "Senior: твизл четвёртым, последним поворотом на уровень не идёт — ставьте его раньше.",
}
PLAIN_SECTIONS = {
 "oft-characteristics-levels-one-foot-turns": "Уровень зависит от числа <b>разных</b> правильно сделанных поворотов: 1 тип — уровень 1, 2 — уровень 2, 3 — уровень 3, все 4 и идеально чисто — уровень 4.",
}
