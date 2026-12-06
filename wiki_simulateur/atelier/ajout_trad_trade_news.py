"""Ligne « Comparateur de trade » de la page Nouveautés (t1510–t1512)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
TR = {
    "en": ["Trade comparer:", "put the units on both sides, with their mutation, like in the game's trade menu. The site adds up their value in the value list (in crates) and tells you if you win or lose.", "Open the comparer"],
    "es": ["Comparador de trade:", "pon las unidades en los dos lados, con su mutación, como en el menú de trade del juego. El sitio suma su valor en la value list (en cajas) y te dice si ganas o pierdes.", "Abrir el comparador"],
    "br": ["Comparador de trade:", "coloque as unidades dos dois lados, com a mutação delas, como no menu de trade do jogo. O site soma o valor delas na value list (em caixas) e diz se você ganha ou perde.", "Abrir o comparador"],
    "pt": ["Comparador de trade:", "põe as unidades dos dois lados, com a mutação delas, como no menu de trade do jogo. O site soma o valor delas na value list (em caixas) e diz-te se ganhas ou perdes.", "Abrir o comparador"],
    "de": ["Trade-Vergleich:", "Setze die Einheiten auf beide Seiten, mit ihrer Mutation, wie im Trade-Menü des Spiels. Die Website addiert ihren Wert aus der Value list (in Kisten) und sagt dir, ob du gewinnst oder verlierst.", "Vergleich öffnen"],
    "ru": ["Сравнение трейда:", "поставь юнитов с обеих сторон, с их мутацией, как в меню трейда в игре. Сайт сложит их ценность из value list (в ящиках) и скажет, выигрываешь ты или проигрываешь.", "Открыть сравнение"],
}
for l, t in TR.items():
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    d.update(dict(zip(["t1510", "t1511", "t1512"], t)))
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
