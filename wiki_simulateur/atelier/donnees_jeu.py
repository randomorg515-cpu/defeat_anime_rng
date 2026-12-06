"""Données du jeu pour les pages Arbre, Prestiges, Index et Team : écrit jeu.json (lu par assembler.py).

Sources : UpgradeConfig, XPConfig et RankConfig (règles du jeu), la disposition de l'arbre (écran des améliorations),
UnitDatabase (familles et synergies), le Trello (séries des synergies).
"""
import json
import math
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from dossier_jeu import JEU  # le plus récent : jeu_v<n°>, sinon jeu (voir dossier_jeu.py)
UP = json.load(open(os.path.join(JEU, "UpgradeConfig.json"), encoding="utf-8"))
DB = json.load(open(os.path.join(JEU, "UnitDatabase.json"), encoding="utf-8"))
PERSOS = json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))
TRELLO_CARTES = os.path.join(os.path.dirname(ICI), "trello_live", "cartes.json")
TRELLO_LISTES = os.path.join(os.path.dirname(ICI), "trello_live", "listes.json")

# ---------------------------------------------------------------- arbre de compétences
# (stat, nom dans le jeu, groupe, ce que ça fait en français) — ordre et groupes comme dans le jeu
ARBRE = [
    ("AutoRollLv", "Auto Roll", "Arbre", "Débloque le tirage automatique (le point de départ de l'arbre)"),
    ("RollSpeedLv", "Roll Speed", "Arbre", "Vitesse des tirages de persos"),
    ("LuckLv", "Roll Luck", "Arbre", "Chance des tirages (multiplicateur)"),
    ("SuperLuckLv", "Super Luck", "Arbre", "Chance des tirages (gros multiplicateur)"),
    ("FriendLuckLv", "Friend Luck", "Arbre", "Bonus de chance quand un ami est sur ton serveur"),
    ("FriendGoldLv", "Friend Gold", "Arbre", "Bonus d'or quand un ami est sur ton serveur"),
    ("RollSlots", "Unit Rolls", "Arbre", "Nombre de persos tirés en même temps"),
    ("GoldMutationLv", "Gold", "Arbre", "Chance de mutation Gold"),
    ("DiamondMutationLv", "Diamond", "Arbre", "Chance de mutation Diamond"),
    ("PsychicMutationLv", "Psychic", "Arbre", "Chance « Psychic » (le jeu écrit seulement « chance »)"),
    ("EnemiesLv", "Enemies", "Arbre", "Nombre maximum d'ennemis sur la carte"),
    ("EnemySpawnRateLv", "Spawn Rate", "Arbre", "Temps entre 2 apparitions d'ennemis"),
    ("BossChanceLv", "Boss Chance", "Arbre", "Chance qu'un ennemi soit un boss"),
    ("EliteChanceLv", "Elite Chance", "Arbre", "Chance qu'un ennemi soit une élite"),
    ("UnitDamageLv", "Unit Damage", "Arbre", "Dégâts de tous tes persos"),
    ("UnitCritChanceLv", "Unit Crit", "Arbre", "Chance de crit de tous tes persos (le menu affiche +3 % par niveau, le DPS affiché compte +1 % par niveau)"),
    ("PlacementSlotLv", "Unit Slot", "Arbre", "Nombre de persos que tu peux poser (mode normal)"),
    ("BlacksmithLv", "Blacksmith", "Arbre", "Débloque le forgeron"),
    ("SwingSpeedLv", "Swing Speed", "Arbre", "Vitesse des coups de ton épée (ton avatar)"),
    ("SwingDamageLv", "Swing Damage", "Arbre", "Dégâts de ton épée (ton avatar)"),
    ("SwingCritChanceLv", "Swing Crit", "Arbre", "Chance de crit de ton épée"),
    ("SwingCritDamageLv", "Crit Dmg", "Arbre", "Dégâts crit de ton épée"),
    ("LootLv", "Loot", "Arbre", "Ouvre les améliorations Loot"),
    ("PlayerLv", "Player", "Arbre", "Ouvre les améliorations Player"),
    ("TimersLv", "Timers", "Arbre", "Ouvre l'arbre de prestige"),
    ("LootGoldLv", "Gold Bonus", "Loot", "Bonus d'or gagné"),
    ("LootXpLv", "XP Bonus", "Loot", "Bonus d'XP gagné"),
    ("OfflineCapLv", "Offline Loot", "Loot", "Durée maximum des gains hors ligne"),
    ("OfflineGoldLv", "Offline Gold", "Loot", "Bonus d'or hors ligne"),
    ("OfflineXpLv", "Offline XP", "Loot", "Bonus d'XP hors ligne"),
    ("PlayerSpeedLv", "Speed", "Player", "Vitesse de marche de ton avatar"),
    ("DashCooldownLv", "Dash CD", "Player", "Temps de recharge du dash"),
    ("DashDistanceLv", "Dash Dist", "Player", "Distance du dash"),
    ("AtomizeTimeLv", "Atomize Time", "Prestige", "Temps de l'Atomizer plus court"),
    ("PrestigeGoldLv", "Gold Bonus", "Prestige", "Bonus d'or"),
    ("EvolveTimeLv", "Evolve Time", "Prestige", "Temps des évolutions plus court"),
    ("PrestigeXpLv", "XP Bonus", "Prestige", "Bonus d'XP"),
    ("UnitCapacityLv", "Unit Storage", "Prestige", "Place en plus dans ton inventaire de persos"),
    ("World2KillReqLv", "Zone Unlock", "Prestige", "Moins de kills pour débloquer les zones du monde 2"),
    ("PrestigeGoldInfLv", "Gold Bonus ∞", "Prestige", "+1 % d'or par niveau, sans fin (après Gold Bonus niveau 10)"),
    ("PrestigeXpInfLv", "XP Bonus ∞", "Prestige", "+1 % d'XP par niveau, sans fin (après XP Bonus niveau 10)"),
]


def nombre(v, dec):
    if v is None:
        return ""
    if dec <= 0:
        s = str(int(round(v))) if abs(v - round(v)) < 1e-9 else ("%g" % v)
    else:
        s = ("%." + str(dec) + "f") % v
        s = s.rstrip("0").rstrip(".") if "." in s else s
    return s.replace(".", ",")


def prix_txt(p):
    if p >= 1e12:
        return nombre(p / 1e12, 2) + "T"
    if p >= 1e9:
        return nombre(p / 1e9, 2) + "B"
    if p >= 1e6:
        return nombre(p / 1e6, 2) + "M"
    if p >= 1e3:
        return nombre(p / 1e3, 2) + "K"
    return nombre(p, 0)


def valeur(c, niv):
    """valeur affichée au niveau niv (0 = avant d'acheter)"""
    if c.get("ValueFormat") == "Slot":
        return "Slot " + str(max(niv, 2))
    dec = c.get("Decimals", 0)
    pre, suf = c.get("Prefix", ""), c.get("Suffix", "")
    vals = c.get("Values")
    v = None
    if niv == 0:
        v = c.get("Level0Value")
        if isinstance(vals, dict) and "0" in vals:
            v = vals["0"]
    elif isinstance(vals, dict):
        v = vals.get(str(niv))
    elif isinstance(vals, list) and niv - 1 < len(vals):
        v = vals[niv - 1]
    elif "BaseMultiplier" in c:
        v = c["BaseMultiplier"] + c.get("MultiplierPerLevel", 0) * (niv - 1)
    if v is None:
        return "Niveau " + str(niv) if niv else "—"
    return pre + nombre(v, dec) + suf


def prix(c, niv):
    p = c.get("Prices")
    if isinstance(p, list):
        return p[niv - 1] if niv - 1 < len(p) else None
    if isinstance(p, dict):
        return p.get(str(niv), 0 if niv < min(int(k) for k in p) else None)
    if "BasePrice" in c and "MaxLevel" in c:
        return c["BasePrice"] * c.get("GrowthRate", 1) ** (niv - 1 + c.get("ExponentOffset", 0))
    return None


arbre = []
for stat, nom, groupe, effet in ARBRE:
    c = UP.get(stat)
    if not isinstance(c, dict):
        print("absent de UpgradeConfig :", stat)
        continue
    points = c.get("Currency") == "PrestigePoints"
    noeud = {"id": stat, "nom": nom, "groupe": groupe, "effet": effet, "monnaie": "points" if points else "or"}
    if "MaxLevel" not in c:  # améliorations infinies du prestige
        noeud["infini"] = True
        noeud["detail"] = "Chaque niveau : +%s %%. Prix : %s point au début, puis il monte à chaque niveau." % (nombre(c.get("PercentPerLevel", 1), 0), nombre(c.get("BasePrice", 1), 0))
        noeud["requis"] = "%s niveau %d" % (dict((a, b) for a, b, _, _ in ARBRE).get(c.get("RequiresStat"), c.get("RequiresStat")), c.get("RequiresLevel", 0))
        arbre.append(noeud)
        continue
    mx = c["MaxLevel"]
    niveaux = []
    for n in range(1, mx + 1):
        pr = prix(c, n)
        niveaux.append({"n": n, "v": valeur(c, n), "p": (("Gratuit" if pr == 0 else (nombre(pr, 0) + " pt" + ("s" if pr > 1 else ""))) if points else ("Gratuit" if pr == 0 else "¥" + prix_txt(pr))) if pr is not None else "—"})
    noeud["max"] = mx
    noeud["depart"] = valeur(c, 0)
    noeud["niveaux"] = niveaux
    if "BasePrice" in c and "Prices" not in c:
        noeud["detail"] = "Prix : ¥%s au niveau 1, puis ×%s à chaque niveau." % (prix_txt(c["BasePrice"]), nombre(c.get("GrowthRate", 1), 1))
    total = sum(x for x in (prix(c, n) for n in range(1, mx + 1)) if isinstance(x, (int, float)))
    noeud["total"] = (nombre(total, 0) + " points") if points else ("¥" + prix_txt(total))
    arbre.append(noeud)

# ---------------------------------------------------------------- prestiges et rangs
TIERS = ["Bronze", "Silver", "Gold", "Platinum", "Diamond", "Master", "Grandmaster"]
FR_TIERS = {"Bronze": "Bronze", "Silver": "Argent", "Gold": "Or", "Platinum": "Platine", "Diamond": "Diamant", "Master": "Maître", "Grandmaster": "Grand maître", "Challenger": "Challenger"}


def rang(p):
    if p <= 0:
        return "Unranked"
    if p > len(TIERS) * 4:
        return "Challenger"
    return TIERS[math.ceil(p / 4) - 1] + " " + str((p - 1) % 4 + 1)


def niveau_requis(p):  # niveau pour passer du prestige p au prestige p+1 (XPConfig.RequiredLevelForPrestige)
    return 10 + p * 5 if p < 5 else 10 + 5 * 5 + (p - 5) * 3


def points_pour(p):  # XPConfig.PrestigePointsFor
    return 0 if p <= 0 else min(math.ceil(p / 4), 8)


prestiges, total = [], 0
for p in range(1, 33):
    total += points_pour(p)
    r = rang(p)
    prestiges.append({"p": p, "rang": r, "tier": r.split(" ")[0], "niveau": niveau_requis(p - 1), "or": 10 * p, "chance": 10 * p, "points": points_pour(p), "total": total})

# ---------------------------------------------------------------- familles et synergies
par_id = {p.get("id"): p for p in PERSOS if p.get("id")}
series = {}
if os.path.exists(TRELLO_CARTES):
    cartes = json.load(open(TRELLO_CARTES, encoding="utf-8"))
    listes = {l["id"]: l["name"] for l in json.load(open(TRELLO_LISTES, encoding="utf-8"))}
    par_lien = {p["t"]: p for p in PERSOS}
    import re
    for c in cartes:
        if listes.get(c["idList"]) != "Synergies":
            continue
        nom_serie = c["name"].replace(" Synergies", "").replace(" Synergy", "").strip()
        for lien in re.findall(r"trello\.com/c/(\w+)/", c.get("desc", "")):
            p = par_lien.get(lien)
            if p:
                for t in p.get("tags") or []:
                    series.setdefault(t, {}).setdefault(nom_serie, 0)
                    series[t][nom_serie] += 1
familles = {}
for p in PERSOS:
    for t in p.get("tags") or []:
        f = familles.setdefault(t, {"tag": t, "membres": [], "effets": []})
        f["membres"].append(p["n"])
for p in PERSOS:
    for s in p.get("syn") or []:
        f = familles.setdefault(s["tag"], {"tag": s["tag"], "membres": [], "effets": []})
        f["effets"].append({"perso": p["n"], "nom": s["nom"], "nb": s["nb"], "txt": s["txt"]})
for t, f in familles.items():
    choix = series.get(t)
    f["serie"] = max(choix, key=choix.get) if choix else ""
    f["membres"].sort()
liste_familles = sorted(familles.values(), key=lambda f: (f["serie"] or "zz", f["tag"]))

sortie = {"arbre": arbre, "prestiges": prestiges, "familles": liste_familles, "tiersFr": FR_TIERS}
json.dump(sortie, open(os.path.join(ICI, "jeu.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(arbre), "améliorations ·", len(prestiges), "prestiges ·", len(liste_familles), "familles")
for f in liste_familles:
    print("  ", f["serie"] or "?", "|", f["tag"], "|", len(f["membres"]), "persos |", len(f["effets"]), "synergies")
for n in arbre[:3] + [x for x in arbre if x["id"] in ("UnitDamageLv", "PlacementSlotLv", "BossChanceLv", "PrestigeGoldInfLv", "FriendLuckLv")]:
    print(n)
print(prestiges[16:19], prestiges[27:30])
