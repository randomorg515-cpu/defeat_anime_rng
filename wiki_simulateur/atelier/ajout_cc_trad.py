"""Traductions des textes du créateur de team (tier list meta, contrôles). À lancer après textes_fr.py."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))
ID = {x["fr"]: x["id"] for x in L}
ids = set(ID.values())
ORDRE = ("en", "es", "br", "pt", "de", "ru")

T = {
    "Team conseillée": ["Recommended team", "Equipo recomendado", "Time recomendado", "Equipa recomendada", "Empfohlenes Team", "Рекомендуемая команда"],
    "Le plus de dégâts": ["Most damage", "Máximo daño", "Mais dano", "Mais dano", "Meister Schaden", "Максимум урона"],
    "Tier list meta (Update 13)": ["Meta tier list (Update 13)", "Tier list meta (Update 13)", "Tier list meta (Update 13)", "Tier list meta (Update 13)", "Meta-Tierlist (Update 13)", "Мета тир-лист (Update 13)"],
    "La tier list de la communauté publiée sur le Trello officiel. Un perso peut être dans plusieurs lignes. Clique sur un perso pour voir sa fiche.": [
        "The community tier list posted on the official Trello. A unit can be in several rows. Click a unit to see its page.",
        "La tier list de la comunidad publicada en el Trello oficial. Una unidad puede estar en varias filas. Haz clic en una unidad para ver su ficha.",
        "A tier list da comunidade publicada no Trello oficial. Uma unidade pode estar em várias linhas. Clique em uma unidade para ver a ficha dela.",
        "A tier list da comunidade publicada no Trello oficial. Uma unidade pode estar em várias linhas. Clica numa unidade para ver a ficha dela.",
        "Die Tierlist der Community aus dem offiziellen Trello. Eine Einheit kann in mehreren Reihen stehen. Klicke auf eine Einheit, um ihre Seite zu sehen.",
        "Тир-лист сообщества из официального Trello. Юнит может быть в нескольких рядах. Нажми на юнита, чтобы открыть его карточку."],
    "Meta DPS": ["Meta DPS", "DPS meta", "DPS meta", "DPS meta", "Meta-DPS", "Мета DPS"],
    "Sous-meta DPS": ["Sub-Meta DPS", "DPS sub-meta", "DPS sub-meta", "DPS sub-meta", "Sub-Meta-DPS", "Суб-мета DPS"],
    "Meta Tour infinie": ["Meta Infinite Tower DPS", "DPS meta Infinite Tower", "DPS meta Infinite Tower", "DPS meta Infinite Tower", "Meta-DPS Infinite Tower", "Мета DPS Infinite Tower"],
    "Meta Raids": ["Meta Raids", "Raids meta", "Raids meta", "Raids meta", "Meta-Raids", "Мета рейды"],
    "Meta Support": ["Meta Support", "Soporte meta", "Suporte meta", "Suporte meta", "Meta-Support", "Мета саппорт"],
    "Meta CC": ["Meta CC", "CC meta", "CC meta", "CC meta", "Meta-CC", "Мета контроль"],
    "Stun": ["Stun", "Aturdimiento", "Atordoamento", "Atordoamento", "Betäubung", "Стан"],
    "Slow": ["Slow", "Ralentización", "Lentidão", "Lentidão", "Verlangsamung", "Замедление"],
    "Recul": ["Pushback", "Retroceso", "Recuo", "Recuo", "Zurückdrängen", "Отталкивание"],
    "Copie": ["Copy", "Copia", "Cópia", "Cópia", "Kopie", "Копия"],
    "toute la carte": ["whole map", "todo el mapa", "mapa inteiro", "mapa inteiro", "ganze Karte", "вся карта"],
    "zone": ["area", "área", "área", "área", "Bereich", "область"],
    "1 cible": ["1 target", "1 objetivo", "1 alvo", "1 alvo", "1 Ziel", "1 цель"],
    "capacité": ["ability", "habilidad", "habilidade", "habilidade", "Fähigkeit", "способность"],
    "attaques": ["attacks", "ataques", "ataques", "ataques", "Angriffe", "атаки"],
    "synergie": ["synergy", "sinergia", "sinergia", "sinergia", "Synergie", "синергия"],
    "Contrôle de la team (CC)": ["Team control (CC)", "Control del equipo (CC)", "Controle do time (CC)", "Controlo da equipa (CC)", "Kontrolle des Teams (CC)", "Контроль команды (CC)"],
    "force {v}": ["strength {v}", "fuerza {v}", "força {v}", "força {v}", "Stärke {v}", "сила {v}"],
    "En Tour infinie, le contrôle compte plus que les dégâts : il faut stun, ralentir et faire reculer les ennemis.": [
        "In the Infinite Tower, control matters more than damage: you need to stun, slow and push back the enemies.",
        "En la Infinite Tower, el control importa más que el daño: hay que aturdir, ralentizar y hacer retroceder a los enemigos.",
        "Na Infinite Tower, o controle importa mais que o dano: você precisa atordoar, deixar lentos e fazer os inimigos recuarem.",
        "Na Infinite Tower, o controlo conta mais do que o dano: tens de atordoar, abrandar e fazer recuar os inimigos.",
        "Im Infinite Tower zählt Kontrolle mehr als Schaden: Du musst die Gegner betäuben, verlangsamen und zurückdrängen.",
        "В Infinite Tower контроль важнее урона: нужно станить, замедлять и отталкивать врагов."],
    "aucun": ["none", "ninguno", "nenhum", "nenhum", "keiner", "нет"],
    "{a} copie la capacité de {b}.": ["{a} copies {b}'s ability.", "{a} copia la habilidad de {b}.", "{a} copia a habilidade de {b}.", "{a} copia a habilidade de {b}.", "{a} kopiert die Fähigkeit von {b}.", "{a} копирует способность {b}."],
    "Hunter (Cosmic) n'a pas de capacité de contrôle à copier : mets à sa droite un perso avec une capacité de contrôle.": [
        "Hunter (Cosmic) has no control ability to copy: place a unit with a control ability to his right.",
        "Hunter (Cosmic) no tiene ninguna habilidad de control que copiar: pon a su derecha una unidad con una habilidad de control.",
        "Hunter (Cosmic) não tem habilidade de controle para copiar: coloque à direita dele uma unidade com habilidade de controle.",
        "Hunter (Cosmic) não tem nenhuma habilidade de controlo para copiar: coloca à direita dele uma unidade com uma habilidade de controlo.",
        "Hunter (Cosmic) hat keine Kontroll-Fähigkeit zum Kopieren: Stell rechts neben ihn eine Einheit mit einer Kontroll-Fähigkeit.",
        "Hunter (Cosmic) нечего копировать: поставь справа от него юнита со способностью контроля."],
    "Il manque : {type}. Essaie {liste}.": ["Missing: {type}. Try {liste}.", "Falta: {type}. Prueba {liste}.", "Está faltando: {type}. Tente {liste}.", "Falta: {type}. Experimenta {liste}.", "Es fehlt: {type}. Probier {liste}.", "Не хватает: {type}. Попробуй {liste}."],
    "Team conseillée en Tour infinie : d'abord du contrôle (recul, stun et slow sur toute la carte), Hunter (Cosmic) qui copie la capacité du perso à sa droite, puis les persos de la tier list meta qui font monter le plus le DPS de la team.": [
        "Recommended team in the Infinite Tower: first control (pushback, stun and slow on the whole map), Hunter (Cosmic) copying the ability of the unit to his right, then the meta tier list units that raise the team DPS the most.",
        "Equipo recomendado en la Infinite Tower: primero control (retroceso, aturdimiento y ralentización en todo el mapa), Hunter (Cosmic) que copia la habilidad de la unidad a su derecha, y luego las unidades de la tier list meta que más suben el DPS del equipo.",
        "Time recomendado na Infinite Tower: primeiro controle (recuo, atordoamento e lentidão no mapa inteiro), Hunter (Cosmic) copiando a habilidade da unidade à direita dele, depois as unidades da tier list meta que mais aumentam o DPS do time.",
        "Equipa recomendada na Infinite Tower: primeiro controlo (recuo, atordoamento e lentidão no mapa inteiro), Hunter (Cosmic) a copiar a habilidade da unidade à direita dele, e depois as unidades da tier list meta que mais aumentam o DPS da equipa.",
        "Empfohlenes Team im Infinite Tower: zuerst Kontrolle (Zurückdrängen, Betäubung und Verlangsamung auf der ganzen Karte), Hunter (Cosmic), der die Fähigkeit der Einheit rechts neben ihm kopiert, dann die Einheiten der Meta-Tierlist, die den Team-DPS am meisten erhöhen.",
        "Рекомендуемая команда в Infinite Tower: сначала контроль (отталкивание, стан и замедление на всей карте), Hunter (Cosmic), который копирует способность юнита справа, затем юниты из мета тир-листа, которые сильнее всего поднимают DPS команды."],
    "Team conseillée en raid : les persos de la tier list « Meta Raids » et les supports qui font monter le plus le DPS de la team.": [
        "Recommended team in raids: the units from the “Meta Raids” tier list and the supports that raise the team DPS the most.",
        "Equipo recomendado en raid: las unidades de la tier list «Raids meta» y los soportes que más suben el DPS del equipo.",
        "Time recomendado em raid: as unidades da tier list “Raids meta” e os suportes que mais aumentam o DPS do time.",
        "Equipa recomendada em raid: as unidades da tier list «Raids meta» e os suportes que mais aumentam o DPS da equipa.",
        "Empfohlenes Team im Raid: die Einheiten der Tierlist „Meta-Raids“ und die Supports, die den Team-DPS am meisten erhöhen.",
        "Рекомендуемая команда в рейде: юниты из тир-листа «Мета рейды» и саппорты, которые сильнее всего поднимают DPS команды."],
    "Team conseillée en mode normal : les persos « Meta DPS » et les supports qui font monter le plus le DPS de la team.": [
        "Recommended team in normal mode: the “Meta DPS” units and the supports that raise the team DPS the most.",
        "Equipo recomendado en modo normal: las unidades «DPS meta» y los soportes que más suben el DPS del equipo.",
        "Time recomendado no modo normal: as unidades “DPS meta” e os suportes que mais aumentam o DPS do time.",
        "Equipa recomendada no modo normal: as unidades «DPS meta» e os suportes que mais aumentam o DPS da equipa.",
        "Empfohlenes Team im normalen Modus: die „Meta-DPS“-Einheiten und die Supports, die den Team-DPS am meisten erhöhen.",
        "Рекомендуемая команда в обычном режиме: юниты «Мета DPS» и саппорты, которые сильнее всего поднимают DPS команды."],
    "★ : meta avec son accessoire spécial.": ["★: meta with its special accessory.", "★: meta con su accesorio especial.", "★: meta com o acessório especial dela.", "★: meta com o seu acessório especial.", "★: Meta mit seinem speziellen Accessoire.", "★: мета с особым аксессуаром."],
}
manque = [fr for fr in T if fr not in ID]
assert not manque, manque
for k, l in enumerate(ORDRE):
    p = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(p, encoding="utf-8"))
    for fr, v in T.items():
        d[ID[fr]] = v[k]
    d = {i: t for i, t in d.items() if i in ids}
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", len(T), "textes x", len(ORDRE), "langues")
