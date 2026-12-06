"""Update 15 : les lignes du jeu des 5 nouveaux persos et des nouveaux objets, en français -> jeu_fr_3.json.
(même vocabulaire que les lignes d'avant : Fixation, Zone sur toute la carte, Brisé, Exposé, Vulnérable, Brûlure…)
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ICI, "jeu_fr_3.json")
D = json.load(open(F, encoding="utf-8"))

FR = {
    # 4A
    "k1032": "Change l'attaque que ton Pod fait tout seul (Laser > Wave > Slow > P Shield).",
    "k1033": "Laser :",
    "k1034": "- Une seule cible",
    "k1035": "- Recharge 10 s",
    "k1036": "Wave :",
    "k1037": "- Zone sur toute la carte",
    "k1038": "- 20 % de dégâts par coup",
    "k1039": "- Recharge 14 s",
    "k1040": "Slow :",
    "k1041": "- Dure 6 s",
    "k1042": "- Ralentit de 35 %",
    "k1043": "- Recharge 17 s",
    "k1044": "P Shield :",
    "k1045": "- Active un Bouclier à usage unique qui bloque un Étourdissement",
    "k1046": "- Dure 5 s, puis disparaît",
    "k1047": "- Recharge 11 s",
    "k1048": "La baisse de recharge ne change pas la recharge de chaque Pod (elle change toujours celle de cette capacité).",
    "k1049": "Toutes les trois attaques ou attaques en plus de 4A, la recharge du réglage actuel de Pod Program baisse de 3 s.",
    "k1050": "Chaque fois que Pod Program fait une action, 4A a 50 % de chance de faire une attaque de base en plus qui inflige 40 % de dégâts.",
    "k1051": "Synergie | Flowers For Machines (il faut 3 Crossover posés)",
    "k1052": "Débloque un nouveau bouton de capacité : Self Destruct.",
    "k1053": "Self Destruct :",
    "k1054": "- Canalise pendant 5 s",
    "k1055": "- Lâche une énorme explosion sur toute la carte qui inflige 500 % de dégâts",
    "k1056": "- S'étourdit lui-même pendant 5 s, et Étourdit les deux alliés à côté de toi pendant 2 s",
    "k1057": "- −35 % de dégâts pendant 120 s",
    "k1058": "Recharge 400 s.",
    # Love
    "k1059": "Love s'élève dans les airs et fait pleuvoir un nuage de chauves-souris de son parapluie sur le terrain.",
    "k1060": "Chaque fois que Love Bites se déclenche, ajoute +2 chauves-souris à Nox Nostra pour toujours.",
    "k1061": "Nox Nostra :",
    "k1062": "- Commence avec 70 chauves-souris",
    "k1063": "- Zone moyenne (s'il y a plusieurs ennemis dans la zone, les chauves-souris se répartissent)",
    "k1064": "- Chaque chauve-souris qui touche un ennemi fait 25 % des dégâts de Love",
    "k1065": "- Chaque chauve-souris remplit 4 % de Love Bites",
    "k1066": "Tous les dégâts que Love fait à un ennemi remplissent Love Bites sur lui. Quand Love Bites est rempli à 100 %, il explose pour +2500 % de dégâts.",
    "k1067": "Love Bites :",
    "k1068": "- Les attaques de base remplissent 18,4 % par tir",
    "k1069": "- Les coups critiques remplissent 27,6 % par tir (pas en plus de l'attaque de base)",
    "k1070": "- Nox Nostra remplit 4 % par chauve-souris, quelle que soit la distance",
    "k1071": "- Rake remplit 30 % à chaque fois, quelle que soit la distance",
    "k1072": "Après une explosion, Love Bites recommence à se remplir au bout de 6 s.",
    "k1073": "Love devient Invulnérable pendant 0,8 s. Si une attaque doit la toucher pendant ce temps, elle l'esquive, la recharge de la capacité est divisée par deux, et elle gagne +25 % de vitesse d'attaque pendant 8 s.",
    "k1074": "Recharge 55 s. Deuxième capacité : elle a son propre bouton sous sa carte.",
    "k1075": "Synergie | Viscount of New York (il faut 3 Crossover posés)",
    "k1076": "Quand des ennemis sont à moins de 50 studs de la base, toutes les 10 s Love utilise Rake : elle tranche devant elle avec son parapluie dans une grande zone en cône, inflige 500 % de dégâts et remplit 30 % de Love Bites.",
    # Phantom
    "k1077": "Force tous les membres de la team à faire une Fixation sur l'ennemi qui a le plus de PV. Tous les alliés gagnent +5 % de dégâts jusqu'à ce que la cible soit vaincue.",
    "k1078": "Si la cible est vaincue, tous les alliés gagnent +5 % de dégâts crit (jusqu'à 15 % par partie).",
    "k1079": "Phantom invoque Nightveil à côté de lui pour toujours. Nightveil a sa propre fiche et ses propres capacités, et il est Étourdi chaque fois que Phantom l'est.",
    "k1080": "Nightveil :",
    "k1081": "- Stats fixes : copie 50 % de la recharge et des dégâts actuels de Phantom",
    "k1082": "- Ne peut pas faire de crit",
    "k1083": "- Impossible à cibler",
    "k1084": "Chaque attaque de base de Nightveil est l'une de celles-ci :",
    "k1085": "Eiha :",
    "k1086": "- 50 % des dégâts de Phantom (Magiques)",
    "k1087": "- 10 % de chance de rendre l'ennemi Exposé de 5 % pendant 5 s",
    "k1088": "Dream Needle :",
    "k1089": "- 50 % des dégâts de Phantom (Physiques)",
    "k1090": "- 10 % de chance de rendre l'ennemi Brisé de 5 % pendant 5 s",
    "k1091": "Sukunda :",
    "k1092": "- 85 % de chance de Ralentir de 25 % pendant 10 s",
    "k1093": "- 15 % de chance de Geler pendant 2 s",
    "k1094": "Toutes les 30 s, Phantom tire une des 12 Arcanes (jamais la même deux fois de suite). Seule l'Arcane actuelle est active.",
    "k1095": "0 - The Fool : les attaques de base remplissent 0,1 % d'Espoir. Chaque 1 % d'Espoir donne +0,5 % de dégâts pour toujours, jusqu'à 100 % d'Espoir (+50 % de dégâts). L'Espoir se garde d'un serveur à l'autre.",
    "k1096": "I - The Magician : les attaques de base ont 20 % de chance de lancer une attaque de base en plus à 25 % de dégâts.",
    "k1097": "II - The Priestess : les attaques de base rendent les ennemis Vulnérables de 12 % pendant 15 s.",
    "k1098": "III - The Empress : les attaques de base ont 12 % de chance de lancer une petite zone à 100 % de dégâts.",
    "k1099": "IV - The Emperor : +15 % de dégâts.",
    "k1100": "VI - The Lovers : deux ennemis normaux au hasard sont liés par l'âme (Soul-Linked) : les dégâts et les effets de l'un sont copiés sur l'autre.",
    "k1101": "VII - The Chariot : les attaques de base transpercent un ennemi (20 % de dégâts en moins sur l'ennemi transpercé).",
    "k1102": "VIII - Strength : toutes les trois attaques de base, il inflige 200 % de dégâts et Étourdit pendant 2 s.",
    "k1103": "IX - The Hermit : toutes les deux attaques de base, il Ralentit de 25 % pendant 15 s.",
    "k1104": "XI - Justice : +25 % de dégâts contre les ennemis au-dessus de 50 % de PV. Contre les ennemis sous 50 % de PV, +50 % de dégâts crit à la place.",
    "k1105": "XX - Judgement : les attaques de base appliquent Brûlure (3 ticks x 10 % de dégâts) et Saignement (3 ticks x 10 % de dégâts).",
    "k1106": "XXI - The World : +50 % de dégâts, +25 % de vitesse d'attaque, +25 % de chance crit, +25 % de dégâts crit. Arrête le temps pendant 3 s, une fois, quand elle est tirée. Les attaques de base Ralentissent de 10 % pendant 15 s, et appliquent Brûlure (2 ticks x 15 % de dégâts) et Saignement (2 ticks x 15 % de dégâts).",
    "k1107": "Synergie | With The Stars And Us (il faut 3 Crossover posés)",
    "k1108": "Les deux alliés à côté de Phantom gagnent +5 % de vitesse d'attaque et +5 % de chance crit.",
    # Uhato
    "k1109": "Uhato ordonne à un Blazing Spirit d'attaquer.",
    "k1110": "Blazing Spirit :",
    "k1111": "- 125 % de dégâts",
    "k1112": "- Applique 1 cumul de Pyro",
    "k1113": "Pyro : chaque cumul augmente de 1 % les dégâts de Brûlure d'Uhato sur cet ennemi. Au maximum (5 cumuls), à la prochaine attaque qui applique Brûlure, tous les cumuls de Pyro explosent et donnent à Uhato +50 % de dégâts de Brûlure pendant 10 s.",
    "k1114": "Quand un ennemi est à moins de 50 % de la distance de la base, Uhato active Paramita Papilio.",
    "k1115": "Paramita Papilio :",
    "k1116": "- Les attaques de base d'Uhato appliquent 5 ticks de Brûlure, à 10 % de dégâts chacun",
    "k1117": "- Les attaques de base d'Uhato appliquent 1 cumul de Pyro (max 5)",
    "k1118": "Pyro :",
    "k1119": "- Chaque cumul augmente les dégâts de Brûlure d'Uhato de 1 %",
    "k1120": "- Au maximum (5 cumuls), à la prochaine attaque qui applique Brûlure, tous les cumuls de Pyro explosent et donnent à Uhato +50 % de dégâts de Brûlure pendant 10 s",
    "k1121": "Quand Guide to Afterlife n'est pas actif, gagne +10 % de chance crit et +15 % de dégâts crit.",
    "k1122": "Synergie | Funeral Parlor (il faut 3 Crossover posés)",
    "k1123": "Quand Uhato achève un ennemi qui a des cumuls de Pyro, ces cumuls passent à l'ennemi le plus proche qui n'en a pas.",
    # Vincent
    "k1124": "Les attaques de base de Vincent ont 50 % de chance de lancer Judgement Cut en plus. Chaque Judgement Cut peut en lancer un autre, avec 1 % de chance en moins à chaque nouvelle relance.",
    "k1125": "Judgement Cut :",
    "k1126": "- Peut se relancer",
    "k1127": "Pour chaque Judgement Cut lancé après le premier, gagne 1 Concentration. À 5 Concentration, le prochain Judgement Cut en plus de Vincent utilise tous les cumuls et devient Judgement Cut End.",
    "k1128": "Judgement Cut End :",
    "k1129": "- Gèle tous les ennemis pendant 3 s (ignore le CC Lockout)",
    "k1130": "- Frappe tous les ennemis pour 350 % de dégâts",
    "k1131": "- Les dégâts tombent sur tous les ennemis à la fin du gel",
    "k1132": "Synergie | Bury The Light (il faut 3 Crossover posés)",
    "k1133": "Chaque fois que Vincent lance Judgement Cut, il Gèle l'ennemi pendant 2 s. Chaque Judgement Cut en plus remet ce Gel à zéro.",
    # objets
    "k1134": "Clé de portail : à utiliser pour ouvrir un portail vers une Crimson Gate de rang A (dure 5 minutes).",
    "k1135": "Clé de portail : à utiliser pour ouvrir un portail vers une Crimson Gate de rang B (dure 5 minutes).",
    "k1136": "Clé de portail : à utiliser pour ouvrir un portail vers une Crimson Gate de rang C (dure 5 minutes).",
    "k1137": "Clé de portail : à utiliser pour ouvrir un portail vers une Crimson Gate de rang S (dure 5 minutes).",
    "k1138": "Vient du Crossover Express. À utiliser pour l'ouvrir. Chances par capsule : 82 % x5 Trait Shard, 15 % x1 Star Shard, 2,5 % x3 Limited Essence, 0,5 % un perso de l'événement au hasard. Pas échangeable.",
    "k1139": "À utiliser pour débloquer le passe premium de l'Express Pass en cours. Échangeable : offre-le à un ami !",
    "k1140": "Se gagne avec les récompenses de saison de la Tour infinie (ton rang final dans ta ligue). À dépenser dans la boutique des trophées de la Tour infinie.",
}

L = {x["id"]: x["en"] for x in json.load(open(os.path.join(ICI, "kit_lignes.json"), encoding="utf-8"))}
inconnus = [k for k in FR if k not in L]
assert not inconnus, inconnus
D.update(FR)
json.dump(D, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(FR), "lignes ajoutées ;", len(D), "dans jeu_fr_3.json")
