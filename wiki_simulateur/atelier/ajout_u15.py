"""Update 15 (Crossover) : ajoute les 5 nouveaux persos dans persos_trello.json (entrée de stats_officielles.py).

Les stats (d, s, rareté, type, élément, kit) sont remplacées ensuite par celles du jeu (stats_officielles.py).
Ici : nom affiché, vrai nom, comment l'avoir, synergie, conseil (w / no) et build conseillé (mu / se / ma / su),
écrits d'après le texte des capacités du jeu (UnitDatabase du 29/11/2026, mise à jour 15).
Comment les avoir : ExpressDatabase / ExpressPassConfig (événement Crossover Express, fin le 20/12/2026 20:00 UTC)
et BattlepassConfig (saison 2, niveau 50).
Pas ajoutés (persos des saisons de la Tour infinie, choix de l'équipe) : Rude (Rudeus, sans capacité) et Daniel.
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


EXPRESS = "Événement Crossover Express (jusqu'au 20 décembre 2026) : palier {} du passe Express premium (avec Seraph, Honored ou Genius), ou 0,5 % de chance dans une Crossover Capsule."

NOUVEAUX = [
    perso("4A", "2B", "Cosmic", "event", "P", "Crossover", ("Flowers For Machines", "Crossover"),
          "Sa capacité choisit ce que son Pod fait tout seul : Laser (1 ennemi, 150 %, toutes les 10 s), Wave (toute la carte, 20 % par coup, toutes les 14 s), Slow (zone moyenne, −35 % de vitesse pendant 6 s, toutes les 17 s) ou P Shield (bloque un stun). Toutes les 3 attaques, la recharge du Pod baisse de 3 s.",
          no=EXPRESS.format(1) + " À 3★, chaque action du Pod a 50 % de chance de lancer une attaque à 40 %. Avec 3 persos Crossover, Self Destruct frappe toute la carte à 500 %, mais l'étourdit 5 s, étourdit ses 2 voisins 2 s et lui retire 35 % de dégâts pendant 120 s.",
          mu="G", se="union"),
    perso("Uhato", "Hu Tao", "Limited", "event", "P", "Crossover", ("Funeral Parlor", "Crossover"),
          "Quand un ennemi arrive à mi-chemin de la base, ses attaques brûlent (5 fois 10 %) et posent du Pyro : +1 % de dégâts de brûlure par charge, et à 5 charges elles explosent : ses brûlures font +50 % pendant 10 s. Sa capacité lance un esprit en grande zone (125 %) qui pose aussi du Pyro.",
          no="Passe de combat (saison 2), niveau 50 : gratuit, et avec Seraph, Honored ou Genius sur le passe premium. À 3★, quand aucun ennemi n'est à mi-chemin de la base, il gagne +10 % de chance crit et +15 % de dégâts crit.",
          mu="G", se="union", su="CC DOT"),
    perso("Love", "Mina", "Cosmic", "event", "M", "Crossover", ("Viscount of New York", "Crossover"),
          "Chaque coup remplit Love Bites sur l'ennemi (18,4 % par attaque, 27,6 % sur un crit) : à 100 %, il explose pour +2500 % de dégâts. Sa capacité fait pleuvoir 70 chauves-souris (25 % chacune, +2 à chaque explosion) qui remplissent aussi Love Bites. Son 2e bouton, Sanguine Retreat, esquive une attaque, divise la recharge de sa capacité par 2 et donne +25 % de vitesse d'attaque pendant 8 s.",
          no=EXPRESS.format(14) + " Love Bites n'est pas compté dans le DPS du site : chaque explosion vaut 25 attaques. Avec 3 persos Crossover, elle fait Rake toutes les 10 s quand des ennemis sont près de la base (500 % en cône, +30 % de Love Bites).",
          mu="G", se="emperor"),
    perso("Phantom", "Joker (Persona 5)", "Cosmic", "event", "M", "Crossover", ("With The Stars And Us", "Crossover"),
          "Il invoque Nightveil pour toujours (50 % de ses dégâts, sans crit) qui ralentit, gèle ou affaiblit les ennemis. Toutes les 30 s, il tire une des 12 Arcanes au hasard : +15 % de dégâts, des stuns, des brûlures… ou The World (+50 % de dégâts et le temps s'arrête 3 s). Sa capacité fait viser à toute la team l'ennemi qui a le plus de PV : +5 % de dégâts pour tous jusqu'à sa mort, puis +5 % de dégâts crit (max +15 %).",
          no=EXPRESS.format(40) + " C'est le dernier palier. Avec 3 persos Crossover, ses 2 voisins gagnent +5 % de vitesse d'attaque et +5 % de chance crit.",
          mu="G", se="emperor"),
    perso("Vincent", "Vergil", "Cosmic", "event", "M", "Crossover", ("Bury The Light", "Crossover"),
          "Pas de capacité. Chaque attaque a 50 % de chance de lancer Judgement Cut (50 %, petite zone), qui peut se relancer lui-même (1 % de chance en moins à chaque fois) : en moyenne, environ 1 Judgement Cut par attaque.",
          no=EXPRESS.format(27) + " À 3★, toutes les 5 relances, Judgement Cut End gèle tous les ennemis 3 s (même pendant le CC Lockout) et les frappe à 350 %. Avec 3 persos Crossover, chaque Judgement Cut gèle l'ennemi 2 s.",
          mu="G", se="emperor"),
    # ajouté le 29/11 : perso de la saison 3 de la Tour infinie, sorti avec son kit en Update 15
    perso("Daniel", "Dante", "Champion", "tour", "P", "Crossover", ("Jackpot!", "Crossover"),
          "Sa capacité (recharge 5 s) change de style, dans l'ordre : Swordmaster (+5 % de dégâts, Exposé tous les 3 coups), Gunslinger (+15 % de vitesse d'attaque, saignements, Brisé en zone tous les 3 coups), Trickster (les stuns qu'il subit durent 2 fois moins) et Royalguard (contre-attaque à 250 %). Ses kills et assists lui donnent des Style Points : de D à SSS, jusqu'à +35 % de dégâts.",
          no="Récompense de la saison 3 de la Tour infinie (top 1 à 25 du classement, avec une mutation pour le top 10). La boutique des trophées vend aussi d'anciens persos de saison (1000 trophées) : regarde s'il y est. Il est Physique, mais Gunslinger et Royalguard font des dégâts Magiques. Avec 3 persos Crossover, chaque changement de style donne +1 % de dégâts à toute la team pendant 10 s (max +10 %).",
          mu="G", se="union"),
]

deja = {p["n"] for p in P}
ajoutes = [p for p in NOUVEAUX if p["n"] not in deja]
P.extend(ajoutes)
json.dump(P, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ajoutes), "persos ajoutés,", len(P), "au total")
