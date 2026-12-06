"""Traductions des textes ajoutés avec les images des persos (2 décembre 2026) ; retire t772 (ancien pied de page)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
T = {
    "en": {
        "t1517": "Sources: official game numbers (units, abilities, traits, mutations, items, zones, raids, chances, pity, upgrades, DPS calculation), official Trello (where to find units, unit images), community players (tier list, tips).",
        "t1518": "December 2, 2026",
        "t1519": "Unit images:",
        "t1520": "every unit now has its image, on its page and in the unit list. They come from the game's official Trello.",
        "t1521": "See all units",
    },
    "es": {
        "t1517": "Fuentes: cifras oficiales del juego (unidades, habilidades, traits, mutaciones, objetos, zonas, raids, probabilidades, pity, mejoras, cálculo del DPS), Trello oficial (dónde encontrar las unidades, imágenes de las unidades), jugadores de la comunidad (tier list, consejos).",
        "t1518": "2 de diciembre de 2026",
        "t1519": "Imágenes de las unidades:",
        "t1520": "cada unidad tiene ahora su imagen, en su ficha y en la lista de unidades. Vienen del Trello oficial del juego.",
        "t1521": "Ver todas las unidades",
    },
    "br": {
        "t1517": "Fontes: números oficiais do jogo (unidades, habilidades, traits, mutações, itens, zonas, raids, chances, pity, melhorias, cálculo do DPS), Trello oficial (onde encontrar as unidades, imagens das unidades), jogadores da comunidade (tier list, dicas).",
        "t1518": "2 de dezembro de 2026",
        "t1519": "Imagens das unidades:",
        "t1520": "agora cada unidade tem sua imagem, na ficha da unidade e na lista de unidades. Elas vêm do Trello oficial do jogo.",
        "t1521": "Ver todas as unidades",
    },
    "pt": {
        "t1517": "Fontes: números oficiais do jogo (unidades, habilidades, traits, mutações, itens, zonas, raids, probabilidades, pity, melhorias, cálculo do DPS), Trello oficial (onde encontrar as unidades, imagens das unidades), jogadores da comunidade (tier list, conselhos).",
        "t1518": "2 de dezembro de 2026",
        "t1519": "Imagens das unidades:",
        "t1520": "cada unidade tem agora a sua imagem, na sua ficha e na lista de unidades. Vêm do Trello oficial do jogo.",
        "t1521": "Ver todas as unidades",
    },
    "de": {
        "t1517": "Quellen: offizielle Zahlen des Spiels (Einheiten, Fähigkeiten, Traits, Mutationen, Items, Zonen, Raids, Chancen, Pity, Upgrades, DPS-Berechnung), offizielles Trello (wo man die Einheiten findet, Bilder der Einheiten), Spieler der Community (Tier-List, Tipps).",
        "t1518": "2. Dezember 2026",
        "t1519": "Bilder der Einheiten:",
        "t1520": "Jede Einheit hat jetzt ihr Bild, auf ihrer Seite und in der Einheitenliste. Die Bilder stammen aus dem offiziellen Trello des Spiels.",
        "t1521": "Alle Einheiten ansehen",
    },
    "ru": {
        "t1517": "Источники: официальные цифры игры (юниты, способности, трейты, мутации, предметы, зоны, рейды, шансы, гарант, улучшения, расчёт DPS), официальный Trello (где найти юнитов, картинки юнитов), игроки сообщества (тир-лист, советы).",
        "t1518": "2 декабря 2026 г.",
        "t1519": "Картинки юнитов:",
        "t1520": "теперь у каждого юнита есть картинка — в его карточке и в списке юнитов. Они взяты из официального Trello игры.",
        "t1521": "Посмотреть всех юнитов",
    },
}
for langue, textes in T.items():
    f = os.path.join(ICI, "trad_%s.json" % langue)
    d = json.load(open(f, encoding="utf-8"))
    d.pop("t772", None)
    d.update(textes)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(langue, "ok", len(d))
