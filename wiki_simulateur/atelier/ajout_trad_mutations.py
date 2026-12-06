"""Traductions : mutations calculées selon le mode de jeu (3 décembre 2026). Retire t137, t214, t220."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
IDS = ["t1645", "t1646", "t1647", "t1648", "t1649", "t1650", "t1651", "t1652", "t1653", "t1654", "t1655", "t1656", "t1657", "t1658",
       "t1659", "t1660", "t1661", "t1662", "t1663", "t1664", "t1665", "t1666", "t1667"]
T = {
 "en": [
  "Calculated for each unit with the site's engine: its hits, crits, ability, controls and team boosts. The best choice changes with the game mode. Each unit is in the row of its recommended mutation; its page also shows the alternatives. Click a name to test it.",
  "December 3, 2026", "Mutations redone:",
  "the best mutation of each unit is now calculated (hits, crits, ability, controls, team boosts), with one recommended and 2 alternatives. Pick your game mode (Infinite Tower, Zones, Raids, Guild Raid): the advice changes with it.",
  "Dropdown menus", "at the top of the site, and Meeku's boost now goes up to 10★ in the simulator.",
  "Zones (farm)", "Guild Raid and World Raid", "Recommended", "Alternative", "Alternative 2", "recommended", "alternative", "alternative 2",
  "He lands a lot of critical hits: Genius makes them ×1.25 stronger.",
  "Everything comes from his attacks: Seraph makes him attack 15% faster.",
  "His ability is a big part of his damage: Honored lets him use it more often.",
  "He is mostly there to control enemies with his ability: Honored lets him use it more often.",
  "He is mostly there to boost the team with his ability: Honored lets him use it more often.",
  "His controls come from his attacks: Seraph makes him attack faster.",
  "His team boost comes from his attacks: Seraph makes him attack faster.",
  "almost the same", "{v}% less"],
 "es": [
  "Calculado para cada unidad con el motor del sitio: sus golpes, sus críticos, su habilidad, sus controles y sus boosts de equipo. La mejor opción cambia según el modo de juego. Cada unidad está en la fila de su mutación recomendada; su ficha también muestra las alternativas. Haz clic en un nombre para probarla.",
  "3 de diciembre de 2026", "Mutaciones rehechas:",
  "ahora se calcula la mejor mutación de cada unidad (golpes, críticos, habilidad, controles, boosts de equipo), con una recomendada y 2 alternativas. Elige tu modo de juego (Infinite Tower, Zonas, Raids, Raid del gremio): el consejo cambia con él.",
  "Menús desplegables", "arriba del sitio, y el boost de Meeku ahora llega hasta 10★ en el simulador.",
  "Zonas (farmeo)", "Raid del gremio y World Raid", "Recomendada", "Alternativa", "Alternativa 2", "recomendada", "alternativa", "alternativa 2",
  "Hace muchos golpes críticos: Genius los hace ×1,25 más fuertes.",
  "Todo viene de sus ataques: Seraph le hace atacar un 15 % más rápido.",
  "Su habilidad es una gran parte de su daño: Honored le deja usarla más a menudo.",
  "Sirve sobre todo para controlar a los enemigos con su habilidad: Honored le deja usarla más a menudo.",
  "Sirve sobre todo para potenciar al equipo con su habilidad: Honored le deja usarla más a menudo.",
  "Sus controles vienen de sus ataques: Seraph le hace atacar más rápido.",
  "Su boost de equipo viene de sus ataques: Seraph le hace atacar más rápido.",
  "casi igual", "{v} % menos"],
 "br": [
  "Calculado para cada unidade com o motor do site: os golpes, os críticos, a habilidade, os controles e os boosts de time dela. A melhor escolha muda conforme o modo de jogo. Cada unidade está na linha da mutação recomendada; a ficha dela também mostra as alternativas. Clique em um nome para testar.",
  "3 de dezembro de 2026", "Mutações refeitas:",
  "agora a melhor mutação de cada unidade é calculada (golpes, críticos, habilidade, controles, boosts de time), com uma recomendada e 2 alternativas. Escolha seu modo de jogo (Infinite Tower, Zonas, Raids, Raid da guilda): o conselho muda junto.",
  "Menus suspensos", "no topo do site, e o boost da Meeku agora vai até 10★ no simulador.",
  "Zonas (farm)", "Raid da guilda e World Raid", "Recomendada", "Alternativa", "Alternativa 2", "recomendada", "alternativa", "alternativa 2",
  "Faz muitos golpes críticos: Genius deixa eles ×1,25 mais fortes.",
  "Tudo vem dos ataques: Seraph faz atacar 15% mais rápido.",
  "A habilidade é uma grande parte do dano: Honored deixa usar ela mais vezes.",
  "Serve principalmente para controlar os inimigos com a habilidade: Honored deixa usar ela mais vezes.",
  "Serve principalmente para dar boost no time com a habilidade: Honored deixa usar ela mais vezes.",
  "Os controles vêm dos ataques: Seraph faz atacar mais rápido.",
  "O boost de time vem dos ataques: Seraph faz atacar mais rápido.",
  "quase igual", "{v}% a menos"],
 "pt": [
  "Calculado para cada unidade com o motor do site: os seus golpes, críticos, habilidade, controlos e boosts de equipa. A melhor escolha muda conforme o modo de jogo. Cada unidade está na linha da sua mutação recomendada; a sua ficha também mostra as alternativas. Clica num nome para a testar.",
  "3 de dezembro de 2026", "Mutações refeitas:",
  "a melhor mutação de cada unidade é agora calculada (golpes, críticos, habilidade, controlos, boosts de equipa), com uma recomendada e 2 alternativas. Escolhe o teu modo de jogo (Infinite Tower, Zonas, Raids, Raid da guilda): o conselho muda com ele.",
  "Menus suspensos", "no topo do site, e o boost da Meeku vai agora até 10★ no simulador.",
  "Zonas (farm)", "Raid da guilda e World Raid", "Recomendada", "Alternativa", "Alternativa 2", "recomendada", "alternativa", "alternativa 2",
  "Faz muitos golpes críticos: Genius torna-os ×1,25 mais fortes.",
  "Tudo vem dos seus ataques: Seraph fá-lo atacar 15% mais depressa.",
  "A sua habilidade é uma grande parte do seu dano: Honored deixa-o usá-la mais vezes.",
  "Serve sobretudo para controlar os inimigos com a sua habilidade: Honored deixa-o usá-la mais vezes.",
  "Serve sobretudo para dar boost à equipa com a sua habilidade: Honored deixa-o usá-la mais vezes.",
  "Os seus controlos vêm dos seus ataques: Seraph fá-lo atacar mais depressa.",
  "O seu boost de equipa vem dos seus ataques: Seraph fá-lo atacar mais depressa.",
  "quase igual", "{v}% a menos"],
 "de": [
  "Für jede Einheit mit dem Rechner der Website berechnet: ihre Treffer, Krits, Fähigkeit, Kontrollen und Team-Boosts. Die beste Wahl hängt vom Spielmodus ab. Jede Einheit steht in der Zeile ihrer empfohlenen Mutation; ihre Seite zeigt auch die Alternativen. Klicke auf einen Namen, um sie zu testen.",
  "3. Dezember 2026", "Mutationen neu gemacht:",
  "die beste Mutation jeder Einheit wird jetzt berechnet (Treffer, Krits, Fähigkeit, Kontrollen, Team-Boosts), mit einer empfohlenen und 2 Alternativen. Wähle deinen Spielmodus (Infinite Tower, Zonen, Raids, Gilden-Raid): der Tipp ändert sich mit.",
  "Ausklappmenüs", "oben auf der Website, und Meekus Boost geht im Simulator jetzt bis 10★.",
  "Zonen (Farmen)", "Gilden-Raid und World Raid", "Empfohlen", "Alternative", "Alternative 2", "empfohlen", "Alternative", "Alternative 2",
  "Er landet viele kritische Treffer: Genius macht sie ×1,25 stärker.",
  "Alles kommt von seinen Angriffen: Seraph lässt ihn 15 % schneller angreifen.",
  "Seine Fähigkeit macht einen großen Teil seines Schadens aus: Mit Honored setzt er sie öfter ein.",
  "Er ist vor allem da, um Gegner mit seiner Fähigkeit zu kontrollieren: Mit Honored setzt er sie öfter ein.",
  "Er ist vor allem da, um das Team mit seiner Fähigkeit zu boosten: Mit Honored setzt er sie öfter ein.",
  "Seine Kontrollen kommen von seinen Angriffen: Seraph lässt ihn schneller angreifen.",
  "Sein Team-Boost kommt von seinen Angriffen: Seraph lässt ihn schneller angreifen.",
  "fast gleich", "{v} % weniger"],
 "ru": [
  "Рассчитано для каждого юнита движком сайта: удары, криты, способность, контроль и бусты команды. Лучший выбор зависит от режима игры. Каждый юнит стоит в строке своей рекомендуемой мутации; в его карточке есть и альтернативы. Нажми на имя, чтобы проверить его.",
  "3 декабря 2026 г.", "Мутации переделаны:",
  "теперь лучшая мутация каждого юнита рассчитывается (удары, криты, способность, контроль, бусты команды): одна рекомендуемая и 2 альтернативы. Выбери режим игры (Infinite Tower, Зоны, Рейды, Рейд гильдии) — совет меняется вместе с ним.",
  "Выпадающие меню", "вверху сайта, а бафф Meeku в симуляторе теперь до 10★.",
  "Зоны (фарм)", "Рейд гильдии и World Raid", "Рекомендуемая", "Альтернатива", "Альтернатива 2", "рекомендуемая", "альтернатива", "альтернатива 2",
  "Он часто наносит криты: Genius делает их в ×1,25 сильнее.",
  "Всё идёт от его атак: Seraph ускоряет атаки на 15 %.",
  "Способность даёт большую часть его урона: с Honored она чаще готова.",
  "Он нужен в основном для контроля врагов способностью: с Honored она чаще готова.",
  "Он нужен в основном, чтобы бустить команду способностью: с Honored она чаще готова.",
  "Его контроль идёт от атак: Seraph ускоряет атаки.",
  "Его буст команды идёт от атак: Seraph ускоряет атаки.",
  "почти одинаково", "на {v} % меньше"],
}
for langue, textes in T.items():
    assert len(textes) == len(IDS), langue
    f = os.path.join(ICI, "trad_%s.json" % langue)
    d = json.load(open(f, encoding="utf-8"))
    for k in ("t137", "t214", "t220"):
        d.pop(k, None)
    d.update(dict(zip(IDS, textes)))
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
