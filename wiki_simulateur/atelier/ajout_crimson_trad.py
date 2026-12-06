"""Traductions des textes ajoutés pour les sets à condition (Crimson, Sorcerer, Ken) et l'astuce de Junwo (Monarch)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))

TR = {
    "t759": {
        "en": "Does nothing on this unit: it never meets the set's condition.",
        "es": "No hace nada en esta unidad: nunca cumple la condición del set.",
        "br": "Não faz nada nesta unidade: ela nunca cumpre a condição do set.",
        "pt": "Não faz nada nesta unidade: nunca cumpre a condição do set.",
        "de": "Bringt bei dieser Einheit nichts: Sie erfüllt nie die Bedingung des Sets.",
        "ru": "Ничего не даёт этому юниту: он никогда не выполняет условие сета.",
    },
    "t760": {
        "en": "Crimson set: +{v} on average (one summon every {s})",
        "es": "set Crimson: +{v} de media (una invocación cada {s})",
        "br": "set Crimson: +{v} em média (uma invocação a cada {s})",
        "pt": "set Crimson: +{v} em média (uma invocação a cada {s})",
        "de": "Set Crimson: im Schnitt +{v} (eine Beschwörung alle {s})",
        "ru": "сет Crimson: в среднем +{v} (один призыв каждые {s})",
    },
    "t761": {
        "en": "Sorcerer set: +{v} on average (+20% for 10 s, once every {s})",
        "es": "set Sorcerer: +{v} de media (+20 % durante 10 s, una vez cada {s})",
        "br": "set Sorcerer: +{v} em média (+20% por 10 s, uma vez a cada {s})",
        "pt": "set Sorcerer: +{v} em média (+20% durante 10 s, uma vez a cada {s})",
        "de": "Set Sorcerer: im Schnitt +{v} (+20 % für 10 s, einmal alle {s})",
        "ru": "сет Sorcerer: в среднем +{v} (+20 % на 10 с, раз в {s})",
    },
    "t762": {
        "en": "The Crimson set does nothing on this unit: it never summons an ally.",
        "es": "El set Crimson no hace nada en esta unidad: nunca invoca a un aliado.",
        "br": "O set Crimson não faz nada nesta unidade: ela nunca invoca um aliado.",
        "pt": "O set Crimson não faz nada nesta unidade: nunca invoca um aliado.",
        "de": "Das Set Crimson bringt bei dieser Einheit nichts: Sie beschwört nie einen Verbündeten.",
        "ru": "Сет Crimson ничего не даёт этому юниту: он никогда не призывает союзников.",
    },
    "t763": {
        "en": "The Sorcerer set does nothing on this unit: its active ability has no crowd control.",
        "es": "El set Sorcerer no hace nada en esta unidad: su habilidad activa no aplica ningún control.",
        "br": "O set Sorcerer não faz nada nesta unidade: a habilidade ativa dela não aplica controle.",
        "pt": "O set Sorcerer não faz nada nesta unidade: a sua habilidade ativa não aplica controlo.",
        "de": "Das Set Sorcerer bringt bei dieser Einheit nichts: Ihre aktive Fähigkeit hat keine Kontrolle.",
        "ru": "Сет Sorcerer ничего не даёт этому юниту: его активная способность не даёт контроля.",
    },
    "t764": {
        "en": "The Ken set does nothing on this unit: it never applies Bleed.",
        "es": "El set Ken no hace nada en esta unidad: nunca aplica sangrado.",
        "br": "O set Ken não faz nada nesta unidade: ela nunca aplica sangramento.",
        "pt": "O set Ken não faz nada nesta unidade: nunca aplica sangramento.",
        "de": "Das Set Ken bringt bei dieser Einheit nichts: Sie verursacht nie Blutung.",
        "ru": "Сет Ken ничего не даёт этому юниту: он никогда не вызывает кровотечение.",
    },
    "t765": {
        "en": "Its other summons (soldiers raised from kills, summons during the fight) can push the Crimson set up to +30%: not counted, because how many there are depends on the fight.",
        "es": "Sus otras invocaciones (soldados alzados con las bajas, invocaciones durante el combate) pueden subir el set Crimson hasta +30 %: no se cuentan, porque su número depende del combate.",
        "br": "As outras invocações dela (soldados erguidos nos abates, invocações durante o combate) podem levar o set Crimson até +30%: não contadas, porque a quantidade depende do combate.",
        "pt": "As suas outras invocações (soldados erguidos nas eliminações, invocações durante o combate) podem levar o set Crimson até +30%: não contadas, porque a quantidade depende do combate.",
        "de": "Ihre anderen Beschwörungen (aus Kills erhobene Soldaten, Beschwörungen im Kampfverlauf) können das Set Crimson bis auf +30 % bringen: nicht eingerechnet, weil ihre Anzahl vom Kampf abhängt.",
        "ru": "Его другие призывы (солдаты, поднятые из убитых врагов, призывы по ходу боя) могут поднять сет Crimson до +30 %: не учитываются, потому что их число зависит от боя.",
    },
    "t766": {
        "en": "Its ability summons Ant and Crimson, who hunt down enemies.",
        "es": "Su habilidad invoca a Ant y Crimson, que persiguen a los enemigos.",
        "br": "A habilidade invoca Ant e Crimson, que caçam os inimigos.",
        "pt": "A sua habilidade invoca Ant e Crimson, que caçam os inimigos.",
        "de": "Die Fähigkeit beschwört Ant und Crimson, die Gegner jagen.",
        "ru": "Его способность призывает Ant и Crimson, которые охотятся на врагов.",
    },
}

ids = {x["id"] for x in (lambda d: d.values() if isinstance(d, dict) else d)(json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8")))}
for L in ("en", "es", "br", "pt", "de", "ru"):
    f = os.path.join(ICI, "trad_" + L + ".json")
    t = json.load(open(f, encoding="utf-8"))
    for k, v in TR.items():
        t[k] = v[L]
    t = {k: v for k, v in t.items() if k in ids}  # enlève les anciens textes (ex. ancienne astuce de Junwo)
    json.dump(t, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(L, len(t))
