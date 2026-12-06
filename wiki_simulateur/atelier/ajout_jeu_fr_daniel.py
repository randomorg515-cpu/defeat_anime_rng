"""Daniel (ajouté le 29/11) : ses lignes du jeu en français -> jeu_fr_3.json."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(ICI, "jeu_fr_3.json")
D = json.load(open(F, encoding="utf-8"))
FR = {
    "k1141": "Change le style actuel de Daniel, toujours dans cet ordre : Swordmaster > Gunslinger > Trickster > Royalguard (il commence en Swordmaster).",
    "k1142": "Swordmaster :",
    "k1143": "- Une seule cible, dégâts Physiques",
    "k1144": "- Rebellion : frappe 3 fois à 100 % de dégâts",
    "k1145": "- Toutes les trois attaques, il enchaîne avec Million Stabs : frappe 6 fois pour 30 % de dégâts au total et rend les ennemis Exposés de 10 % pendant 7,5 s",
    "k1146": "- +5 % de dégâts",
    "k1147": "Gunslinger :",
    "k1148": "- Une seule cible, dégâts Magiques",
    "k1149": "- Bonnie & Ivory : frappe 6 fois à 100 % de dégâts et applique 2 ticks de Saignement, à 5 % de dégâts chacun",
    "k1150": "- Toutes les trois attaques, il enchaîne avec Rain Storm : zone moyenne à 30 % de dégâts, rend les ennemis Brisés de 10 % pendant 7,5 s",
    "k1151": "- +15 % de vitesse d'attaque",
    "k1152": "Trickster :",
    "k1153": "- Divise par deux tout Étourdissement qu'il subit (sauf ceux des boss)",
    "k1154": "- Diviser un Étourdissement donne 5 Style Points",
    "k1155": "Royalguard :",
    "k1156": "- Contre-attaque toute attaque qu'il subit (sauf celles des boss) pour 250 % de dégâts (recharge 25 s)",
    "k1157": "- Une contre-attaque donne 5 Style Points",
    "k1158": "Daniel a un Style Rank au-dessus de la tête, fixé par ses Style Points (de D à SSS). Son rang le booste :",
    "k1159": "D (0-14 Style Points) : +0 % de dégâts",
    "k1160": "C (15-29) : +5 % de dégâts",
    "k1161": "B (30-44) : +10 % de dégâts",
    "k1162": "A (45-59) : +15 % de dégâts",
    "k1163": "S (60-74) : +20 % de dégâts",
    "k1164": "SS (75-89) : +25 % de dégâts",
    "k1165": "SSS (90-100) : +35 % de dégâts",
    "k1166": "- Un kill ou une assist avec une attaque de base donne 2 Style Points",
    "k1167": "- Un kill ou une assist avec une attaque de base différente donne 3 Style Points",
    "k1168": "- Un kill ou une assist qui répète la même attaque de base donne 50 % de Style Points en moins",
    "k1169": "- Les Style Points baissent après 5 s sans kill ni assist, de 1 par seconde",
    "k1170": "- Les kills et assists faits par des dégâts sur la durée (DOT) ne donnent pas de Style Points",
    "k1171": "Synergie | Jackpot! (il faut 3 Crossover posés)",
    "k1172": "Chaque fois que Daniel change de style, tous les persos alliés gagnent +1 % de dégâts pendant 10 s (max 10 %).",
}
L = {x["id"] for x in json.load(open(os.path.join(ICI, "kit_lignes.json"), encoding="utf-8"))}
assert all(k in L for k in FR)
D.update(FR)
json.dump(D, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(FR), "lignes ajoutées")
