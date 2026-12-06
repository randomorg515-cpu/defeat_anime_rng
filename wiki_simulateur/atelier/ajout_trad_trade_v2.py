"""Comparateur de trade v2 : mutation au clic sur le perso, plus d'ATOMIZE, objet Crate (t1513–t1516).
Enlève aussi des traductions les ids plus utilisés (ancien texte d'intro, « Caisses en plus »…)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
TR = {
    "en": ["Fill both sides like in the game's trade menu (9 slots each): the site adds up their value in the value list, in crates, and tells you who gives more. Click a unit to choose its mutation.",
           "Add units or Crates on both sides to compare.", "Amount", "Add"],
    "es": ["Rellena los dos lados como en el menú de trade del juego (9 casillas cada uno): el sitio suma su valor en la value list, en cajas, y te dice quién da más. Haz clic en una unidad para elegir su mutación.",
           "Añade unidades o Crates en los dos lados para comparar.", "Cantidad", "Añadir"],
    "br": ["Preencha os dois lados como no menu de trade do jogo (9 espaços cada): o site soma o valor deles na value list, em caixas, e diz quem dá mais. Clique numa unidade para escolher a mutação.",
           "Adicione unidades ou Crates dos dois lados para comparar.", "Quantidade", "Adicionar"],
    "pt": ["Preenche os dois lados como no menu de trade do jogo (9 espaços cada): o site soma o valor deles na value list, em caixas, e diz-te quem dá mais. Clica numa unidade para escolher a mutação.",
           "Adiciona unidades ou Crates dos dois lados para comparar.", "Quantidade", "Adicionar"],
    "de": ["Fülle beide Seiten wie im Trade-Menü des Spiels aus (je 9 Felder): Die Website addiert ihren Wert aus der Value list, in Kisten, und sagt dir, wer mehr gibt. Klicke auf eine Einheit, um ihre Mutation zu wählen.",
           "Füge auf beiden Seiten Einheiten oder Crates hinzu, um zu vergleichen.", "Menge", "Hinzufügen"],
    "ru": ["Заполни обе стороны, как в меню трейда в игре (по 9 ячеек): сайт сложит их ценность из value list в ящиках и скажет, кто отдаёт больше. Нажми на юнита, чтобы выбрать мутацию.",
           "Добавь юнитов или Crate с обеих сторон, чтобы сравнить.", "Количество", "Добавить"],
}
ids = {x["id"] for x in json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))}
for l, t in TR.items():
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    d.update(dict(zip(["t1513", "t1514", "t1515", "t1516"], t)))
    d = {k: v for k, v in d.items() if k in ids}
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
