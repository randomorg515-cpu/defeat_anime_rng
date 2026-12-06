"""Traductions : page Tier list par mode (3 décembre 2026)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
IDS = ["t1668", "t1669", "t1670", "t1671", "t1672", "t1673", "t1674", "t1675", "t1676", "t1677", "t1678"]
T = {
 "en": ["Tier list", "Tier list by mode", "Tier list by mode:",
  "a tier list calculated by the site for the Infinite Tower, Zones, Raids and Guild Raid, with unit images and an element filter.",
  "See the tier list",
  "A tier list calculated by the site for each game mode, without copying the players' tier lists. Each unit is rated with its max build (10★, best trait, best accessories) and its best mutation for that mode: its damage (on a boss or in waves), its controls and its team boosts. Click a unit to see its page.",
  "With an element chosen, the ranks are made only among the units of that element (handy for the Element Towers). Temporary forms (Marked) are not ranked: they come from their normal form. This is a calculation: placement, synergies and the way you play can change things.",
  "Infinite Tower: endless waves. Controls (stun, freeze, push back) count a lot, then area damage.",
  "Zones: waves of enemies. Area damage counts the most, controls a little.",
  "Raids: waves then a boss. Half single-target damage, half area damage.",
  "Guild Raid and World Raid: a single boss. Only single-target damage and team boosts count."],
 "es": ["Tier list", "Tier list por modo", "Tier list por modo:",
  "una tier list calculada por el sitio para la Infinite Tower, las Zonas, los Raids y el Raid del gremio, con las imágenes de las unidades y un filtro por elemento.",
  "Ver la tier list",
  "Una tier list calculada por el sitio para cada modo de juego, sin copiar las tier lists de los jugadores. Cada unidad se puntúa con su build máximo (10★, mejor trait, mejores accesorios) y su mejor mutación para ese modo: su daño (contra un jefe o en oleadas), sus controles y sus boosts de equipo. Haz clic en una unidad para ver su ficha.",
  "Con un elemento elegido, los rangos se hacen solo entre las unidades de ese elemento (útil para las Element Towers). Las formas temporales (Marked) no se clasifican: vienen de su forma normal. Es un cálculo: la colocación, las sinergias y tu forma de jugar pueden cambiar las cosas.",
  "Infinite Tower: oleadas sin fin. Los controles (aturdir, congelar, hacer retroceder) cuentan mucho, y luego el daño en área.",
  "Zonas: oleadas de enemigos. El daño en área es lo que más cuenta, los controles un poco.",
  "Raids: oleadas y luego un jefe. Mitad daño a un objetivo, mitad daño en área.",
  "Raid del gremio y World Raid: un solo jefe. Solo cuentan el daño a un objetivo y los boosts de equipo."],
 "br": ["Tier list", "Tier list por modo", "Tier list por modo:",
  "uma tier list calculada pelo site para a Infinite Tower, as Zonas, os Raids e o Raid da guilda, com as imagens das unidades e um filtro por elemento.",
  "Ver a tier list",
  "Uma tier list calculada pelo site para cada modo de jogo, sem copiar as tier lists dos jogadores. Cada unidade recebe uma nota com o build máximo (10★, melhor trait, melhores acessórios) e a melhor mutação para esse modo: o dano (contra um boss ou em ondas), os controles e os boosts de time. Clique em uma unidade para ver a ficha.",
  "Com um elemento escolhido, os ranks são feitos só entre as unidades desse elemento (útil para as Element Towers). As formas temporárias (Marked) não são ranqueadas: elas vêm da forma normal. É um cálculo: o posicionamento, as sinergias e o seu jeito de jogar podem mudar as coisas.",
  "Infinite Tower: ondas sem fim. Os controles (atordoar, congelar, fazer recuar) contam muito, depois o dano em área.",
  "Zonas: ondas de inimigos. O dano em área conta mais, os controles um pouco.",
  "Raids: ondas e depois um boss. Metade dano em um alvo, metade dano em área.",
  "Raid da guilda e World Raid: um único boss. Só contam o dano em um alvo e os boosts de time."],
 "pt": ["Tier list", "Tier list por modo", "Tier list por modo:",
  "uma tier list calculada pelo site para a Infinite Tower, as Zonas, os Raids e o Raid da guilda, com as imagens das unidades e um filtro por elemento.",
  "Ver a tier list",
  "Uma tier list calculada pelo site para cada modo de jogo, sem copiar as tier lists dos jogadores. Cada unidade recebe uma nota com o seu build máximo (10★, melhor trait, melhores acessórios) e a sua melhor mutação para esse modo: o seu dano (contra um boss ou em vagas), os seus controlos e os seus boosts de equipa. Clica numa unidade para veres a ficha.",
  "Com um elemento escolhido, os ranks são feitos só entre as unidades desse elemento (útil para as Element Towers). As formas temporárias (Marked) não são classificadas: vêm da sua forma normal. É um cálculo: a colocação, as sinergias e a tua forma de jogar podem mudar as coisas.",
  "Infinite Tower: vagas sem fim. Os controlos (atordoar, congelar, fazer recuar) contam muito, depois o dano em área.",
  "Zonas: vagas de inimigos. O dano em área conta mais, os controlos um pouco.",
  "Raids: vagas e depois um boss. Metade dano num alvo, metade dano em área.",
  "Raid da guilda e World Raid: um único boss. Só contam o dano num alvo e os boosts de equipa."],
 "de": ["Tierlist", "Tierlist nach Modus", "Tierlist nach Modus:",
  "eine von der Website berechnete Tierlist für den Infinite Tower, die Zonen, die Raids und den Gilden-Raid, mit Bildern der Einheiten und einem Element-Filter.",
  "Tierlist ansehen",
  "Eine von der Website berechnete Tierlist für jeden Spielmodus, ohne die Tierlists der Spieler zu übernehmen. Jede Einheit wird mit ihrem Max-Build (10★, bester Trait, beste Accessoires) und ihrer besten Mutation für diesen Modus bewertet: ihr Schaden (gegen einen Boss oder in Wellen), ihre Kontrollen und ihre Team-Boosts. Klicke auf eine Einheit, um ihre Seite zu sehen.",
  "Mit einem gewählten Element werden die Ränge nur unter den Einheiten dieses Elements gebildet (praktisch für die Element Towers). Temporäre Formen (Marked) werden nicht eingestuft: Sie entstehen aus ihrer normalen Form. Das ist eine Berechnung: Platzierung, Synergien und deine Spielweise können etwas ändern.",
  "Infinite Tower: endlose Wellen. Kontrollen (betäuben, einfrieren, zurückdrängen) zählen viel, danach Flächenschaden.",
  "Zonen: Gegnerwellen. Flächenschaden zählt am meisten, Kontrollen ein wenig.",
  "Raids: Wellen, dann ein Boss. Halb Einzelziel-Schaden, halb Flächenschaden.",
  "Gilden-Raid und World Raid: ein einziger Boss. Nur Einzelziel-Schaden und Team-Boosts zählen."],
 "ru": ["Тир-лист", "Тир-лист по режимам", "Тир-лист по режимам:",
  "тир-лист, рассчитанный сайтом для Infinite Tower, зон, рейдов и рейда гильдии, с картинками юнитов и фильтром по стихии.",
  "Открыть тир-лист",
  "Тир-лист, рассчитанный сайтом для каждого режима игры, без копирования тир-листов игроков. Каждый юнит оценивается с максимальным билдом (10★, лучший трейт, лучшие аксессуары) и лучшей мутацией для этого режима: урон (по боссу или в волнах), контроль и бусты команды. Нажми на юнита, чтобы открыть его карточку.",
  "Если выбрана стихия, ранги считаются только среди юнитов этой стихии (удобно для Element Towers). Временные формы (Marked) не оцениваются: они появляются из обычной формы. Это расчёт: расстановка, синергии и твой стиль игры могут всё изменить.",
  "Infinite Tower: бесконечные волны. Контроль (оглушение, заморозка, отталкивание) очень важен, затем урон по области.",
  "Зоны: волны врагов. Важнее всего урон по области, контроль — немного.",
  "Рейды: волны, затем босс. Половина — урон по одной цели, половина — урон по области.",
  "Рейд гильдии и World Raid: один босс. Считаются только урон по одной цели и бусты команды."],
}
for langue, textes in T.items():
    assert len(textes) == len(IDS), langue
    f = os.path.join(ICI, "trad_%s.json" % langue)
    d = json.load(open(f, encoding="utf-8"))
    d.update(dict(zip(IDS, textes)))
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
