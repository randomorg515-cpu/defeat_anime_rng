"""Update 16 (Spiral Rising) : ajoute les 6 nouveaux persos dans persos_trello.json (entrée de stats_officielles.py).

Les stats (d, s, rareté, type, élément, kit) sont remplacées ensuite par celles du jeu (stats_officielles.py).
Ici : nom affiché, vrai nom, comment l'avoir, évolutions, conseil (w / no) et build conseillé (se),
écrits d'après le texte des capacités du jeu (UnitDatabase de la mise à jour 16, 06/12/2026),
SimonQuestConfig (quête de Simo), WorldRaidConfig (World Raid Anti-Spiral) et EventShopDatabase (événement Mecha).
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ICI, "persos_trello.json")
P = json.load(open(F, encoding="utf-8"))


def perso(n, v, ra, so, ca, w, no="", se="", ma="CDR DMG", su="CC CC", ev=None, de=None, di="oui"):
    return {
        "n": n, "v": v, "ra": ra, "so": so, "di": di, "ca": ca, "tg": "", "d": 0.0, "s": 0.0, "cc": 10.0, "cd": 25.0,
        "pl": False, "k": "", "w": w, "no": no, "ev": ev or [], "de": de or [], "sy": None,
        "mu": "", "se": se, "ma": ma, "su": su, "ex": "", "t": "",
    }


EVENT = "Événement Mecha (jusqu'au 20 décembre 2026) : boutique de l'événement, {} Mecha Coins (gagnés avec les quêtes de l'événement)."
QUETE = ("Quête de Simo : parle au gamin de la Plaza, puis creuse avec la Hand Drill (touche F) aux 4 endroits que le jeu te donne "
         "pour trouver les 4 pièces du Mecha, et lie-les à un Simo.")

NOUVEAUX = [
    perso("Simo", "Simon (Gurren Lagann)", "Divine", "raid", "M",
          "Il ne combat pas : il reste sur sa place tant qu'il n'a pas de Mecha. Il sert à faire la quête qui le transforme en Simo (Mecha), puis en Simo (Spiral).",
          no="30 % de chance au World Raid Anti-Spiral (il alterne avec Crusher toutes les 2 h). La Hand Drill (arme) tombe aussi à 30 %, seulement avec lui. " + QUETE,
          ev=["Simo (Mecha)"], se="emperor"),
    perso("Simo (Mecha)", "Simon (Gurren Lagann)", "Divine", "quete", "M",
          "Il pilote son Mecha avec Z (Slam), X (Drill Punch) et C (Headbutt). Quand un boss est sur la carte, +15 % de dégâts aux boss. Toutes les 3 attaques, la suivante fait +10 %. Sa capacité (recharge 80 s) fonce en ligne et transperce tous les ennemis à 200 %.",
          no=QUETE + " Ensuite, fais combattre le Mecha pour remplir ses 4 barres (Core, Face, Arms, Legs) ; une fois chargé, fais-lui taper l'Anti-Spiral pour qu'il devienne Simo (Spiral).",
          ev=["Simo (Spiral)"], de=["Simo"], se="emperor"),
    perso("Simo (Spiral)", "Simon (Gurren Lagann)", "Cosmic", "quete", "M",
          "Il pilote son Mecha avec Z (Double Boomerang, 2 coups), X (Blazing Chariot : coup de pied en ligne qui brûle 3 × 20 %) et C (Space Time Spinning Punch : soulève sa cible 3 s). Toutes les 3 attaques, la suivante fait +20 % de dégâts, +25 % aux boss et saigne (5 × 15 %). Chaque boss tué par le Mecha monte Super Drill Core : jusqu'à +50 % de dégâts aux boss (10 boss). Sa capacité Giga Drill Break (recharge 115 s) : 1000 % sur 1 ennemi qu'elle étourdit 2 s, 300 % aux autres, ×2 sur les boss.",
          no="Évolution de Simo (Mecha) : charge les 4 barres du Mecha, puis fais-lui taper l'Anti-Spiral au World Raid. Lien avec Mia : tant que Mia est posée, son Mecha a +20 % de dégâts, +10 % de vitesse d'attaque et +25 % de dégâts aux boss.",
          de=["Simo (Mecha)"], se="emperor"),
    perso("Mia", "Nia (Gurren Lagann)", "Cosmic", "tour", "M",
          "Elle n'attaque pas : elle donne Spiral Power à 3 invocations alliées au hasard (+15 % de dégâts, de vitesse d'attaque et de vitesse de marche). Sa capacité (recharge 105 s) donne Super Spiral Power à toutes les invocations pendant 10 s : +35 % de dégâts, de vitesse d'attaque et de vitesse de marche.",
          no="Tour infinie : elle tombe entre les vagues 300 et 349. Lien avec Simo (Spiral) : son Mecha a toujours +20 % de dégâts, +10 % de vitesse d'attaque et +25 % de dégâts aux boss. À poser avec des persos qui invoquent (Asumi, Darling, Junwo (Monarch)…).",
          se="joseph", ma="CDR CDR", su="ACD ACD"),
    perso("Asumi", "Asuka (Evangelion)", "Cosmic", "event", "P",
          "Elle n'attaque pas : toutes les 60 s, elle invoque Ignis-02 pendant 45 s. Ignis-02 copie ses dégâts, sa vitesse et ses dégâts crit, frappe 2 fois par attaque (petite zone) et commence à 0 % de chance crit : chaque attaque sur le même ennemi donne +1 cumul d'Aggression, et tous les 10 cumuls +10 % de chance crit (jusqu'à +100 %). Sa capacité Beast Mode (recharge 180 s) : +50 % de chance crit et +100 % de dégâts crit pendant 20 s.",
          no=EVENT.format("7 500") + " À 3★, toutes les 5 attaques, Ignis-02 poignarde avec le Progressive Knife : 3 ticks de Laceration à 30 % (ils peuvent critter). Contre un boss, l'Aggression monte au maximum : elle crit tout le temps.",
          se="union", ma="CDR CD", su="CC CC"),
    perso("Darling", "Zero Two (Darling in the Franxx)", "Limited", "event", "M",
          "Elle n'attaque pas : elle invoque Rosaline pour toujours. Rosaline copie ses dégâts, sa vitesse et ses crits, et charge avec sa lance en ligne (elle transperce). Chaque follow-up d'un allié lui donne +5 % de dégâts (max +30 %), puis son attaque suivante fait 250 % et les cumuls repartent. Plus il y a d'invocations sur la carte, plus elle fait de dégâts (+5 à +25 %) mais attaque moins vite (−5 à −25 %).",
          no=EVENT.format("10 000") + " À 3★, chaque seconde sans tuer ni aider à tuer lui donne +1 % de vitesse d'attaque (max +15 %) : contre un boss, elle est toujours au max.",
          se="emperor"),
]

deja = {p["n"] for p in P}
ajoutes = [p for p in NOUVEAUX if p["n"] not in deja]
P.extend(ajoutes)
json.dump(P, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(ajoutes), "persos ajoutés,", len(P), "au total")
