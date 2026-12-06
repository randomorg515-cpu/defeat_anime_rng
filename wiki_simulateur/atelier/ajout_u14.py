"""Update 14 (event Demon Slayer) : ajoute les 13 nouveaux persos dans persos_trello.json (entrée de stats_officielles.py).

Les stats (d, s, rareté, type, élément, kit) sont remplacées ensuite par celles du jeu (stats_officielles.py).
Ici : nom affiché, vrai nom, comment l'avoir, synergie, conseil (w / no) et build conseillé (mu / se / ma / su),
écrits d'après le texte des capacités du jeu (UnitDatabase du 22/11/2026).
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ICI, "persos_trello.json")
P = json.load(open(F, encoding="utf-8"))


def perso(n, v, ra, so, ca, tg, syn, w, no="", mu="", se="", ma="CDR DMG", su="CC CC", ev=None, de=None, di="oui"):
    return {
        "n": n, "v": v, "ra": ra, "so": so, "di": di, "ca": ca, "tg": tg, "d": 0.0, "s": 0.0, "cc": 10.0, "cd": 25.0,
        "pl": False, "k": "", "w": w, "no": no, "ev": ev or [], "de": de or [],
        "sy": {"nom": syn[0], "condition": "3 persos %s différents" % syn[1]} if syn else None,
        "mu": mu, "se": se, "ma": ma, "su": su, "ex": "", "t": "",
    }


NOUVEAUX = [
    perso("Boar", "Inosuke", "Mythic", "roll", "P", "Kamaboko", ("Rookie Slayers", "Kamaboko"),
          "Ses attaques font saigner seulement avec sa synergie : avec 3 persos Kamaboko posés, chaque attaque met 3 saignements à 5 %.",
          no="Avec 3 persos Kamaboko posés, le set Ken (+15 % de dégâts quand il fait saigner) est meilleur qu'Union.",
          mu="G", se="union"),
    perso("Snake", "Obanai", "Divine", "roll", "M", "Hashira", ("The Pillars", "Hashira"),
          "Sa capacité gèle un ennemi 5 s : tous les dégâts reçus pendant le gel tombent d'un coup à la fin. Après 100 kills ou assists, il devient Snake (Marked) pendant 75 s.",
          no="À 3★, son serpent lui donne +10 % de chance crit contre l'ennemi qu'il frappe : mise sur les crits.",
          mu="G", se="emperor"),
    perso("Snake (Marked)", "Obanai", "Divine", "forme", "M", "Hashira", ("The Pillars", "Hashira"),
          "Forme temporaire de Snake : 75 s avec +20 % de dégâts, +20 % de chance crit et +20 % de dégâts crit. Sa capacité fait ignorer les résistances, les debuffs et les boucliers pendant 50 s.",
          no="Tu ne peux pas l'avoir tout seul : Snake se transforme après 100 kills ou assists. Il garde l'équipement de Snake.",
          mu="G", se="emperor"),
    perso("Blaze", "Rengoku", "Cosmic", "roll", "M", "Hashira", ("The Pillars", "Hashira"),
          "Sa capacité Ninth Form fait jusqu'à 2000 % de dégâts et pose 100 brûlures Blaze qui peuvent critiquer. Mais après, il reste étourdi pour toujours (999 s) : garde-la pour un gros boss.",
          no="Coupe Auto Ability sur lui. Avec 3 Hashira posés, sa capacité donne +10 % de dégâts à toute la team pendant 60 s.",
          mu="G", se="emperor"),
    perso("Wind", "Sanemi", "Cosmic", "roll", "P", "Hunter Mark", ("Mysterious Marking", "Hunter Mark"),
          "Sa capacité pose une grande tempête qui reste sur place : 150 % de dégâts et des lacérations qui peuvent critiquer. À 3★, chaque coup lui donne +1 % de dégâts contre les gros ennemis. Après 100 kills ou assists, il devient Wind (Marked) pendant 75 s.",
          no="Le set Ken ne marche pas avec la lacération (le jeu le dit) : garde Union.",
          mu="G", se="union"),
    perso("Wind (Marked)", "Sanemi", "Cosmic", "forme", "P", "Hunter Mark", ("Mysterious Marking", "Hunter Mark"),
          "Forme temporaire de Wind : 75 s avec +20 % de dégâts, +20 % de chance crit et +20 % de dégâts crit. Les ennemis qui l'attaquent sont étourdis 2 s. Avec 3 persos Hunter Mark posés, ses attaques font aussi des lacérations.",
          no="Tu ne peux pas l'avoir tout seul : Wind se transforme après 100 kills ou assists. Il garde l'équipement de Wind.",
          mu="G", se="union"),
    perso("Insect", "Shinobu", "Divine", "roll", "M", "Slayer", ("Demon Corps", "Slayer"),
          "Chaque coup pose un poison Wisteria (jusqu'à 11) : l'ennemi prend +3 % de ses dégâts par poison et ralentit. À 11, le poison explose : 300 % de dégâts, 15 % de ralentissement et Deteriorate. Avec 3 Slayer posés, le bonus de dégâts marche pour tous les Slayer.",
          no="Aussi dans la boutique de l'événement Slayer : 6000 Slayer Coins.",
          mu="G", se="emperor"),
    perso("Tonjira", "Tanjiro", "Epic", "roll", "M", "Kamaboko", None,
          "Pas de capacité : il sert à évoluer. 2 copies + 10 Slayer Mask (butin de Wisteria) donnent Tonjira (Water) en 1 h.",
          se="emperor", ev=["Tonjira (Water)"]),
    perso("Tonjira (Water)", "Tanjiro", "Secret", "craft", "M", "Kamaboko", ("Rookie Slayers", "Kamaboko"),
          "Pas de capacité. Pose-le dans la Tour infinie : 2500 kills et assists des vagues 150 à 300 le font évoluer en Tonjira (Sun) (Cosmic), là où il est.",
          no="Évolution de Tonjira : 2 copies + 10 Slayer Mask, 1 h.",
          se="emperor", ev=["Tonjira (Sun)"], de=["Tonjira"]),
    perso("Tonjira (Sun)", "Tanjiro", "Cosmic", "craft", "M", "Slayer", ("Demon Corps", "Slayer"),
          "Sa capacité Hinokami Kagura dure 45 s (60 s avec 3 Slayer posés) : ses attaques brûlent 4 fois à 40 % et il attaque 10 % plus vite. À 3★, ses brûlures achèvent les ennemis sous 2 % de PV. Après 100 kills ou assists, il devient Tonjira (Marked) pendant 75 s.",
          no="Évolue depuis Tonjira (Water) dans la Tour infinie (vagues 150 à 300). Honored garde Hinokami Kagura plus souvent.",
          mu="H", se="emperor", su="ACD CC", de=["Tonjira (Water)"]),
    perso("Tonjira (Marked)", "Tanjiro", "Cosmic", "forme", "M", "Slayer", ("Demon Corps", "Slayer"),
          "Forme temporaire de Tonjira (Sun) : 75 s avec +20 % de dégâts, +20 % de chance crit et +20 % de dégâts crit. Sa capacité frappe tous les ennemis à 200 % et les étourdit tous jusqu'au dernier coup. S'il est attaqué, il esquive et contre-attaque.",
          no="Tu ne peux pas l'avoir tout seul : Tonjira (Sun) se transforme après 100 kills ou assists. Il garde l'équipement de Tonjira (Sun).",
          mu="G", se="emperor"),
    perso("Sound", "Uzui", "Limited", "event", "P", "Hashira", ("The Pillars", "Hashira"),
          "Sa capacité enchaîne 10 ennemis ou plus et étourdit chacun 2 s ; chaque coup fait +10 % de plus que le précédent. Toutes les 30 s, 5 notes de musique apparaissent : touche-les toutes pour gagner 1 Score (max 10), qui donne une cible en plus, +1 % de vitesse d'attaque et une attaque en chaîne.",
          no="Boutique de l'événement Slayer : 10 000 Slayer Coins.",
          mu="G", se="union"),
    perso("Thunder", "Zenitsu", "Secret", "roll", "M", "Kamaboko", ("Rookie Slayers", "Kamaboko"),
          "Il n'attaque pas tout seul : quand un ennemi arrive à 100 studs de la base, il dort 7 s (3 s avec 3 Kamaboko posés), puis frappe à 1000 % l'ennemi le plus fort déjà blessé. Sa capacité fait frapper sa prochaine attaque sur les 6 ennemis les plus proches de la base.",
          no="Son DPS affiché ne veut pas dire grand-chose : il tape seulement quand les ennemis approchent de la base. Aussi dans la boutique de l'événement Slayer : 3000 Slayer Coins.",
          mu="G", se="emperor"),
]

deja = {p["n"] for p in P}
ajoutes = [p for p in NOUVEAUX if p["n"] not in deja]
P.extend(ajoutes)
json.dump(P, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ajoutes), "persos ajoutés,", len(P), "au total")
