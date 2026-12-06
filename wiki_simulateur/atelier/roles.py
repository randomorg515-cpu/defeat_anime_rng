"""Rôles des persos -> roles.json (fusionné dans les données des persos par assembler.py).

tl : catégories de la tier list « Tier List - UPDATE 13 » du Trello officiel (image de la communauté).
ctl : contrôles lus dans les capacités du jeu : [type, zone, source]
     type : stun (étourdit / gèle / arrête le temps / soulève / piège), slow (ralentit), recul (fait reculer), copie
     zone : carte (tous les ennemis), zone, cible (un ennemi)
     source : cap (capacité), att (attaques / passif), syn (synergie), 3e (passif 3★)
cs : force du contrôle, de 1 à 10 (durée, nombre d'ennemis touchés, recharge), donnée à la main d'après le texte du jeu.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))

TIER = {
    "dps": ["Crusher", "Lord", "Mab (100%)", "Rio", "Ken (Centipede)", "Asura", "Hunter (Cosmic)", "Light", "Dominator", "Junwo (Monarch)"],
    "subdps": ["Griffon (Dark)", "Powder", "Dracula", "Slayer (Berserk)", "Crimson", "Streetkid (Ts)", "Badi", "Tasuke (Susan)", "Ant", "Subuna"],
    "tour": ["Crusher", "Lord", "Light", "Mab (100%)", "Rio", "Asura", "Junwo (Monarch)", "Hunter (Cosmic)", "Slayer (Berserk)", "Crimson"],
    "raid": ["Ken (Centipede)", "Crusher", "Lord", "Hunter (Cosmic)", "Mab (100%)", "Badi", "Joe (Act 4)", "Bald (Serious)", "Ant", "Powder"],
    "support": ["Rio (Heaven)", "Tote", "Meeku", "Crimson", "Mirumu", "Ikabi (Ego)", "Griffon (Light)", "Johi", "Ereh", "Hunter (Cosmic)"],
    "cc": ["Control", "Totako (The World)", "Ipachi", "UwU", "Levitate", "Gowo (Awakened)", "Griffon (Light)", "Nomad", "Crimson", "Hunter (Cosmic)"],
}
# la tier list marque ces persos « EXCLUSIVE ACCESSORY » : ils sont meta avec leur accessoire spécial
AVEC_ACCESSOIRE = ["Junwo (Monarch)", "UwU", "Ereh"]

CC = {
    "Rio (Heaven)": (10, [["stun", "carte", "cap"], ["slow", "carte", "cap"], ["recul", "carte", "cap"]]),
    "Griffon (Light)": (10, [["stun", "carte", "cap"], ["recul", "carte", "att"]]),
    "Control": (9, [["stun", "carte", "cap"]]),
    "Ipachi": (8, [["recul", "carte", "cap"], ["stun", "cible", "syn"]]),
    "Aiben": (7, [["recul", "carte", "cap"]]),
    "Gowo (Awakened)": (7, [["stun", "carte", "cap"]]),
    "Totako (The World)": (7, [["stun", "carte", "cap"]]),
    "Levitate": (7, [["stun", "carte", "cap"]]),
    "White Reaper": (6, [["stun", "carte", "cap"]]),
    "Subuna": (6, [["stun", "carte", "cap"]]),
    "Maturo (Fox)": (6, [["stun", "zone", "cap"], ["slow", "cible", "syn"]]),
    "UwU": (6, [["slow", "zone", "att"]]),
    "Crimson": (5, [["slow", "cible", "att"]]),
    "Nomad": (5, [["stun", "cible", "att"]]),
    "Mirumu": (5, [["slow", "carte", "cap"]]),
    "Hunter (Cosmic)": (5, [["copie", "", "cap"]]),
    "Shark": (4, [["slow", "zone", "cap"]]),
    "Cyborg (Tanktop)": (4, [["stun", "carte", "cap"]]),
    "Demon": (4, [["stun", "zone", "cap"]]),
    "Bald (Serious)": (4, [["recul", "zone", "cap"], ["stun", "cible", "3e"]]),
    "Gowo": (4, [["stun", "cible", "att"]]),
    "Moon": (3, [["copie", "zone", "cap"]]),
    "Mozzarella": (3, [["recul", "cible", "att"]]),
    "Dino": (3, [["stun", "cible", "att"]]),
    "Joe (Act 4)": (3, [["stun", "cible", "cap"], ["slow", "cible", "att"]]),
    "Griffon (Dark)": (3, [["slow", "zone", "3e"]]),
    "Rio": (2, [["stun", "cible", "att"]]),
    "Euno": (2, [["slow", "cible", "att"]]),
    "Prodigy": (2, [["slow", "cible", "att"]]),
    "President": (1, [["stun", "cible", "att"]]),
    "Petal": (1, [["stun", "cible", "att"]]),
    "Tiger (Beast)": (1, [["slow", "cible", "att"]]),
    # Update 14 (Demon Slayer)
    "Tonjira (Marked)": (7, [["stun", "carte", "cap"]]),
    "Sound": (5, [["stun", "zone", "cap"]]),
    "Snake": (4, [["stun", "cible", "cap"]]),
    "Insect": (3, [["slow", "cible", "att"]]),
    "Blaze": (3, [["slow", "zone", "cap"]]),
    "Wind (Marked)": (2, [["stun", "cible", "att"]]),
    "Lord": (1, [["slow", "zone", "att"]]),
    "Dracula": (1, [["slow", "cible", "att"]]),
    "Jazz": (1, [["slow", "cible", "att"]]),
    "Bera": (1, [["slow", "cible", "att"]]),
    "Star": (1, [["stun", "cible", "syn"]]),
    "Grey": (1, [["stun", "cible", "syn"]]),
    "Tiger": (1, [["slow", "cible", "syn"]]),
    # Update 15 (Crossover)
    "Vincent": (5, [["stun", "carte", "3e"], ["stun", "cible", "syn"]]),  # Judgement Cut End : gel 3 s de tous (ignore le CC Lockout)
    "Phantom": (3, [["slow", "cible", "att"], ["stun", "cible", "att"]]),  # Nightveil : Sukunda (85 % ralentit, 15 % gèle 2 s)
    "4A": (3, [["slow", "zone", "cap"]]),  # Pod réglé sur Slow : −35 % pendant 6 s, toutes les 17 s
    # Update 16 (Spiral Rising)
    "Simo (Spiral)": (3, [["stun", "cible", "cap"], ["stun", "cible", "att"]]),  # Giga Drill Break : étourdit 2 s ; touche C : soulève 3 s
}

# inv : invocations alliées (pour le set Crimson : +10 % pendant 10 s à chaque invocation, max +30 %)
#   [quand, recharge, autres]  quand : "att" = à chaque attaque, "cap" = avec sa capacité (recharge en s), "" = aucune régulière
#   autres = 1 s'il invoque aussi de façon irrégulière (soldats levés sur les kills, invocations « régulières » sans durée connue)
INVOC = {
    "Paper": ["att", 0, 0],
    "President": ["att", 0, 0],
    "Junwo (Monarch)": ["cap", 60, 1],
    "Maturo (Sage)": ["cap", 75, 0],
    "Lord": ["cap", 90, 0],
    "Gummy": ["cap", 60, 0],
    "Shaman": ["cap", 180, 0],
    "Junwo": ["", 0, 1],
    "Maturo": ["", 0, 1],
    "Griffon (Dark)": ["", 0, 1],
    "Rio": ["", 0, 1],
    "Ereh": ["", 0, 1],
    "Potential": ["", 0, 1],
    "Tezu": ["", 0, 1],
    "Asumi": ["cap", 60, 0],  # Ignis-02 toutes les 60 s (pendant 45 s)
}

P = json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))
noms = {p["n"] for p in P}
roles = {}
for cat, liste in TIER.items():
    for n in liste:
        assert n in noms, ("tier list", n)
        roles.setdefault(n, {}).setdefault("tl", []).append(cat)
for n in AVEC_ACCESSOIRE:
    assert n in noms, n
    roles.setdefault(n, {})["acc"] = 1
for n, (score, effets) in CC.items():
    assert n in noms, ("cc", n)
    roles.setdefault(n, {}).update({"cs": score, "ctl": effets})
for n, v in INVOC.items():
    assert n in noms, ("invocation", n)
    roles.setdefault(n, {})["inv"] = v
json.dump(roles, open(os.path.join(ICI, "roles.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(roles), "persos avec un rôle ;", sum(1 for r in roles.values() if "tl" in r), "dans la tier list ;", sum(1 for r in roles.values() if "ctl" in r), "avec du contrôle")
