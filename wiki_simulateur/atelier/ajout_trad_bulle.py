"""Traductions : bulle de la tier list (3 décembre 2026)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
IDS = ["t%d" % i for i in range(1681, 1696)]
T = {
 "en": ["Tap or hover over a unit to see why it is in that spot.", "Why this spot", "Controls", "Team boost",
  "Its attacks deal +{v}% extra damage (on-hit effects, area, bleeds…).", "Its ability deals {v}% of its damage.",
  "{v}% of its damage ticks on its own (DOT, summons).", "Against a single boss, its controls don't count.",
  "It holds enemies about {v}% of the time (stun, slow, push back).", "It boosts the team by about +{v}%.",
  "Nothing special: its score comes from its normal attacks.", "Best mutation here: {m}.", "Rank {r} · spot {n} of {t}",
  "score {v} / 1000", "Where its score comes from:"],
 "es": ["Toca o pasa el ratón sobre una unidad para ver por qué está en ese puesto.", "Por qué este puesto", "Controles", "Boost de equipo",
  "Sus ataques hacen +{v} % de daño extra (efectos al golpear, área, sangrados…).", "Su habilidad hace el {v} % de su daño.",
  "El {v} % de su daño se aplica solo (DOT, invocaciones).", "Contra un solo jefe, sus controles no cuentan.",
  "Retiene a los enemigos cerca del {v} % del tiempo (aturdir, ralentizar, hacer retroceder).", "Potencia al equipo en +{v} % aproximadamente.",
  "Nada especial: su nota viene de sus ataques normales.", "Mejor mutación aquí: {m}.", "Rango {r} · puesto {n} de {t}",
  "nota {v} / 1000", "De dónde viene su nota:"],
 "br": ["Toque ou passe o mouse em uma unidade para ver por que ela está nessa posição.", "Por que essa posição", "Controles", "Boost de time",
  "Os ataques dela causam +{v}% de dano extra (efeitos ao acertar, área, sangramentos…).", "A habilidade dela causa {v}% do dano.",
  "{v}% do dano dela acontece sozinho (DOT, invocações).", "Contra um único boss, os controles dela não contam.",
  "Ela segura os inimigos cerca de {v}% do tempo (atordoar, desacelerar, fazer recuar).", "Ela dá um boost de cerca de +{v}% no time.",
  "Nada de especial: a nota vem dos ataques normais.", "Melhor mutação aqui: {m}.", "Rank {r} · posição {n} de {t}",
  "nota {v} / 1000", "De onde vem a nota:"],
 "pt": ["Toca ou passa o rato numa unidade para veres porque está nessa posição.", "Porquê esta posição", "Controlos", "Boost de equipa",
  "Os seus ataques causam +{v}% de dano extra (efeitos ao acertar, área, sangramentos…).", "A sua habilidade causa {v}% do seu dano.",
  "{v}% do seu dano acontece sozinho (DOT, invocações).", "Contra um único boss, os seus controlos não contam.",
  "Segura os inimigos cerca de {v}% do tempo (atordoar, abrandar, fazer recuar).", "Dá um boost de cerca de +{v}% à equipa.",
  "Nada de especial: a nota vem dos ataques normais.", "Melhor mutação aqui: {m}.", "Rank {r} · posição {n} de {t}",
  "nota {v} / 1000", "De onde vem a nota:"],
 "de": ["Tippe auf eine Einheit oder fahre mit der Maus darüber, um zu sehen, warum sie auf diesem Platz ist.", "Warum dieser Platz", "Kontrollen", "Team-Boost",
  "Ihre Angriffe machen +{v} % zusätzlichen Schaden (Treffereffekte, Fläche, Blutungen…).", "Ihre Fähigkeit macht {v} % ihres Schadens.",
  "{v} % ihres Schadens laufen von selbst (DOT, Beschwörungen).", "Gegen einen einzelnen Boss zählen ihre Kontrollen nicht.",
  "Sie hält Gegner etwa {v} % der Zeit auf (betäuben, verlangsamen, zurückdrängen).", "Sie boostet das Team um etwa +{v} %.",
  "Nichts Besonderes: Die Wertung kommt von ihren normalen Angriffen.", "Beste Mutation hier: {m}.", "Rang {r} · Platz {n} von {t}",
  "Wertung {v} / 1000", "Woher die Wertung kommt:"],
 "ru": ["Нажми на юнита или наведи на него курсор, чтобы узнать, почему он на этом месте.", "Почему это место", "Контроль", "Буст команды",
  "Его атаки наносят +{v} % доп. урона (эффекты при ударе, область, кровотечения…).", "Способность даёт {v} % его урона.",
  "{v} % его урона идёт само (DOT, призывы).", "Против одного босса его контроль не учитывается.",
  "Он сдерживает врагов примерно {v} % времени (оглушение, замедление, отталкивание).", "Он бустит команду примерно на +{v} %.",
  "Ничего особенного: оценка идёт от его обычных атак.", "Лучшая мутация здесь: {m}.", "Ранг {r} · место {n} из {t}",
  "оценка {v} / 1000", "Откуда его оценка:"],
}
for langue, textes in T.items():
    assert len(textes) == len(IDS), langue
    f = os.path.join(ICI, "trad_%s.json" % langue)
    d = json.load(open(f, encoding="utf-8"))
    d.update(dict(zip(IDS, textes)))
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
