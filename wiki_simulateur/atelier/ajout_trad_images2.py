"""Traductions : images sur toutes les pages (2 décembre 2026). Retire t1517, t1519, t1520 (anciens textes)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
T = {
    "en": {
        "t1522": "Sources: official game numbers (units, abilities, traits, mutations, items, zones, raids, chances, pity, upgrades, DPS calculation), official Trello (where to find units, images), community players (tier list, tips).",
        "t1523": "Images:",
        "t1524": "every unit now has its image: on its page, in the unit list, the Simulator, the Team builder, My units, the Index and the Trade comparer. Items, accessories, swords, zones and raids have their image too. They come from the game's official Trello.",
    },
    "es": {
        "t1522": "Fuentes: cifras oficiales del juego (unidades, habilidades, traits, mutaciones, objetos, zonas, raids, probabilidades, pity, mejoras, cálculo del DPS), Trello oficial (dónde encontrar las unidades, imágenes), jugadores de la comunidad (tier list, consejos).",
        "t1523": "Imágenes:",
        "t1524": "cada unidad tiene ahora su imagen: en su ficha, en la lista de unidades, el Simulador, el Creador de equipos, Mis unidades, el Índice y el Comparador de trade. Los objetos, accesorios, espadas, zonas y raids también tienen su imagen. Vienen del Trello oficial del juego.",
    },
    "br": {
        "t1522": "Fontes: números oficiais do jogo (unidades, habilidades, traits, mutações, itens, zonas, raids, chances, pity, melhorias, cálculo do DPS), Trello oficial (onde encontrar as unidades, imagens), jogadores da comunidade (tier list, dicas).",
        "t1523": "Imagens:",
        "t1524": "agora cada unidade tem sua imagem: na ficha da unidade, na lista de unidades, no Simulador, no Criador de times, em Minhas unidades, no Índice e no Comparador de trade. Itens, acessórios, espadas, zonas e raids também têm imagem. Elas vêm do Trello oficial do jogo.",
    },
    "pt": {
        "t1522": "Fontes: números oficiais do jogo (unidades, habilidades, traits, mutações, itens, zonas, raids, probabilidades, pity, melhorias, cálculo do DPS), Trello oficial (onde encontrar as unidades, imagens), jogadores da comunidade (tier list, conselhos).",
        "t1523": "Imagens:",
        "t1524": "cada unidade tem agora a sua imagem: na sua ficha, na lista de unidades, no Simulador, no Criador de equipas, em As minhas unidades, no Índice e no Comparador de trade. Itens, acessórios, espadas, zonas e raids também têm imagem. Vêm do Trello oficial do jogo.",
    },
    "de": {
        "t1522": "Quellen: offizielle Zahlen des Spiels (Einheiten, Fähigkeiten, Traits, Mutationen, Items, Zonen, Raids, Chancen, Pity, Upgrades, DPS-Berechnung), offizielles Trello (wo man die Einheiten findet, Bilder), Spieler der Community (Tier-List, Tipps).",
        "t1523": "Bilder:",
        "t1524": "Jede Einheit hat jetzt ihr Bild: auf ihrer Seite, in der Einheitenliste, im Simulator, im Team-Builder, in Meine Einheiten, im Index und im Trade-Vergleich. Items, Accessoires, Schwerter, Zonen und Raids haben auch ihr Bild. Die Bilder stammen aus dem offiziellen Trello des Spiels.",
    },
    "ru": {
        "t1522": "Источники: официальные цифры игры (юниты, способности, трейты, мутации, предметы, зоны, рейды, шансы, гарант, улучшения, расчёт DPS), официальный Trello (где найти юнитов, картинки), игроки сообщества (тир-лист, советы).",
        "t1523": "Картинки:",
        "t1524": "теперь у каждого юнита есть картинка — в его карточке, в списке юнитов, в Симуляторе, Конструкторе команды, «Мои юниты», Индексе и Сравнении трейда. У предметов, аксессуаров, мечей, зон и рейдов тоже есть картинки. Они взяты из официального Trello игры.",
    },
}
for langue, textes in T.items():
    f = os.path.join(ICI, "trad_%s.json" % langue)
    d = json.load(open(f, encoding="utf-8"))
    for k in ("t1517", "t1519", "t1520"):
        d.pop(k, None)
    d.update(textes)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(langue, "ok", len(d))
