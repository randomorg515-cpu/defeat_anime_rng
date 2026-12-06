"""Données de la page Boutiques et passes, de la Tour infinie (persos par étage), des caisses et de la wishlist
-> boutiques.json (fusionné dans donnees/jeu.js sous la clé « boutiques »).

Sources :
- bases de données du jeu (dossier jeu_v<n°>) : guilde, boutique des trophées, boutique de l'événement, game passes,
  passe de combat, passe Express, wishlist, Element Towers (jours), persos qu'on peut invoquer ;
- les écrans du jeu : Atomizer (essences, Star Shards, durée) et Blacksmith (conversion d'essences) ;
- le Trello officiel (lu le 2 décembre 2026) : marchand ambulant (le stock vient du serveur), persos et objets de la
  Tour infinie par étage, persos des Exclusive Crates ;
- prix des game passes en Robux : la page publique de chaque game pass sur Roblox (lue le 2 décembre 2026).
Les textes français sont dans le code de la page (pages/boutiques.js), ici il n'y a que des noms et des nombres.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from dossier_jeu import JEU  # noqa: E402

PERSOS = {p["id"]: p["n"] for p in json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))}
CACHES = {"Rudeus"}  # jamais sur le site


def db(nom):
    return json.load(open(os.path.join(JEU, nom + ".json"), encoding="utf-8"))


def unite(k):
    return PERSOS.get(k) or k


def recompense(r):
    """récompense d'un palier de passe : {"o": objet, "nb": n} ou {"u": perso, "m": [mutations]}"""
    if r.get("Unit"):
        return {"u": unite(r["Unit"]), "m": r.get("Mutations") or []}
    return {"o": r["Item"], "nb": r["Amount"]}


UNITS = {k: v for k, v in db("UnitDatabase").items() if isinstance(v, dict) and v.get("Rarity")}
sortie = {}

# ---- marchand ambulant (Trello) : un prix par rareté, il vend une partie de ces objets à chaque passage ----
sortie["marchand"] = {"toutes": 30, "reste": 5, "rangs": [
    {"rar": "Cosmic", "prix": 48e9, "objets": ["Badge", "Dumbbell", "Briefcase", "Cursed Iron", "Rebirth Eye", "Fox Core", "Severed Chain", "Bomb Pin", "Fruit", "Shadow", "Cosmic Essence"]},
    {"rar": "Divine", "prix": 400e6, "objets": ["Six Eyes", "Puzzle", "Divine Essence"]},
    {"rar": "Secret", "prix": 14.4e6, "objets": ["Coat", "Scroll", "Abyss Fang", "Grimoire", "Time Potion", "Secret Essence"]},
    {"rar": "Mythic", "prix": 240e3, "objets": ["Mythic Essence", "Trait Shard"]},
    {"rar": "Legendary", "prix": 20e3, "objets": ["Hollow Mask", "Dragon Ball", "Luck Potion", "Gold Potion", "Legendary Essence"]},
    {"rar": "Epic", "prix": 1.8e3, "objets": []},
]}

# ---- guilde ----
g = db("GuildConfig")
sortie["guilde"] = {
    "creer": g["CREATE_COST"], "prestige": g["REQUIRED_PRESTIGE_NAME"], "membres": g["MAX_MEMBERS"], "officiers": g["MAX_OFFICERS"],
    "niveau_max": g["MAX_LEVEL"], "points_min": g["GUILD_POINTS_PER_MINUTE"], "points_jour": g["GUILD_POINTS_DAILY_CAP"],
    "essais": g["RAID_ATTEMPTS_PER_DAY"],
    "rangs": [{"n": r["Name"], "points": r["Points"], "rar": r["Rarity"]} for r in g["RANKS"]],
    "entree": [{"n": e["Name"], "prestige": e["Prestige"]} for e in g["ENTRY_LEVELS"]],
    "raid": [{"degats": r["MinDamage"], "min": r["Min"], "max": r["Max"]} for r in g["RAID_RUN_REWARDS"]],
    "classement": [{"pct": r["MaxPercent"], "coins": sum(x["Amount"] for x in r["Rewards"] if x["Name"] == "Guild Coins")} for r in g["RAID_REWARD_TIERS"]],
    "boutique": [{"n": s["ItemName"], "prix": s["Price"], "nb": s.get("Amount", 1), "semaine": s.get("WeeklyLimit")} for s in g["SHOP"]],
}
# Update 16 : modificateurs du Raid de guilde, qui changent chaque semaine (GuildRaidModifiers)
if os.path.exists(os.path.join(JEU, "GuildRaidModifiers.json")):
    gm = db("GuildRaidModifiers")
    sortie["guilde"]["modifs"] = [{"n": m["Name"], "txt": m["Text"], "bon": bool(m.get("Good"))} for m in gm.get("MODIFIERS", [])]
    sortie["guilde"]["enrage_max"] = gm.get("ENRAGE_CAP_PERCENT")

# ---- boutique des trophées ----
t = db("TrophyShopDatabase")
tb = db("TowerBracketRewardsConfig")
pool = []
for k in [s["Unit"] for s in tb.get("SeasonUnits", [])] + [tb.get("DEFAULT_UNIT")] + [c["Unit"] for c in tb.get("CustomSeasons", [])] + t["ExtraOldUnits"]:
    if k and k not in CACHES and k in UNITS and unite(k) not in pool:
        pool.append(unite(k))
sortie["trophees"] = {
    "objets": [{"n": x["Name"], "prix": x["Price"], "stock": x["Stock"]} for x in t["FixedItems"]],
    "nouveau": t["NEW_UNIT_PRICE"], "ancien": t["OLD_UNIT_PRICE"], "anciens_nb": t["OLD_UNIT_COUNT"],
    "jours": t["RESTOCK_SECONDS"] // 86400, "pool": sorted(pool),
}

# ---- boutique de l'événement ----
ev = db("EventShopDatabase")
evc = db("EventConfig")
articles = []
for cle, a in ev.items():
    if a.get("Type") == "Unit":
        articles.append({"u": unite(a["UnitName"]), "prix": a["Price"]})
    elif a.get("Type") == "Item":
        articles.append({"o": a["ItemName"], "nb": a.get("Amount", 1), "prix": a["Price"]})
    elif a.get("Type") == "Items":
        articles.append({"lot": [{"o": x["ItemName"], "nb": x["Amount"]} for x in a["Items"]], "prix": a["Price"]})
articles.sort(key=lambda a: -a["prix"])
sortie["evenement"] = {"monnaie": evc["CoinName"], "tickets": evc["TicketName"], "articles": articles}

# ---- Atomizer (écran Atomizer du jeu) ----
SECONDES = {"Common": 450, "Uncommon": 900, "Rare": 1800, "Epic": 2700, "Legendary": 4050, "Mythic": 5400, "Secret": 8100, "Divine": 13500, "Cosmic": 21600, "Limited": 43200, "Champion": 43200, "Exclusive": 43200}
ESSENCES = {"Common": 100, "Uncommon": 50, "Rare": 45, "Epic": 30, "Legendary": 25, "Mythic": 15, "Secret": 8, "Divine": 4, "Cosmic": 2, "Limited": 5, "Champion": 5, "Exclusive": 5}
SHARDS = {"Mythic": 1, "Secret": 2, "Divine": 4, "Cosmic": 6}
sortie["atomizer"] = [{"rar": r, "essence": ("Limited" if r == "Champion" else r) + " Essence", "nb": ESSENCES[r], "shards": SHARDS.get(r, 0), "secondes": SECONDES[r]} for r in SECONDES]

# ---- Blacksmith : 10 essences d'une rareté -> 1 de la rareté au-dessus (écran Blacksmith du jeu) ----
sortie["forge"] = {"par": 10, "raretes": ["Common", "Uncommon", "Rare", "Epic", "Legendary", "Mythic", "Secret", "Divine", "Cosmic"]}

# ---- game passes (prix publics sur Roblox, 2 décembre 2026 ; Auto Roll n'est plus en vente) ----
PRIX = {1940130285: 149, 1940148286: 249, 1940022291: 499, 1940562301: 149, 1941624292: 449, 1942098292: 299,
        1941954284: 499, 1948918163: 399, 1947704558: 699, 1949168854: None, 1995140474: 399}
passes, vus = [], set()
for x in db("GamepassConfig"):
    if x["Id"] in vus:
        continue
    vus.add(x["Id"])
    passes.append({"n": x["DisplayName"], "kind": x["Kind"], "x": x.get("Multiplier") or x.get("BonusPercent"), "robux": PRIX.get(x["Id"]),
                   "or": x.get("GoldBonusPercent"), "xp": x.get("XpBonusPercent"), "cadeau": bool(x.get("GiftProductId"))})
sortie["passes"] = passes

# ---- passe de combat ----
b = db("BattlepassConfig")
sortie["passe_combat"] = {"niveaux": b["MAX_LEVEL"], "jours": b["SEASON_DAYS"], "xp_min": b["EXP_PER_MINUTE"], "base": b["LEVEL_BASE_COST"], "pas": b["LEVEL_COST_STEP"],
                          "paliers": [{"g": recompense(r["Free"]), "p": recompense(r["Premium"])} for r in b["REWARDS"]]}

# ---- passe Express (événement Crossover) ----
e = db("ExpressPassConfig")
sortie["passe_express"] = {"nom": e["DISPLAY_NAME"], "niveaux": e["MAX_LEVEL"], "xp_palier": 300, "fin": "2026-12-20",
                           "paliers": [{"g": recompense(r["Free"]), "p": recompense(r["Premium"])} for r in e["REWARDS"]],
                           "capsule": [{"poids": 82, "o": "Trait Shard", "nb": 5}, {"poids": 15, "o": "Star Shard", "nb": 1}, {"poids": 2.5, "o": "Limited Essence", "nb": 3},
                                       {"poids": 0.5, "u": [unite(k) for k in ("2B", "Mina", "Vergil", "Phantom")]}]}

# ---- Tour infinie : persos et objets par étage (Trello) ----
sortie["tour_infinie"] = {
    "persos": [{"u": "Ant", "de": 250, "a": 300}, {"u": "Gab", "de": 200, "a": 250}, {"u": "Stack", "de": 150, "a": 200},
               {"u": "Ari", "de": 100, "a": 150}, {"u": "Raijin", "de": 50, "a": 100}, {"u": "Kazuma", "de": 0, "a": 50}],
    "objets": [{"o": "Cosmic Essence", "c": 0.07, "de": 50, "monte": True}, {"o": "Divine Essence", "c": 0.03, "monte": True},
               {"o": "Secret Essence", "c": 2.67, "monte": True}, {"o": "Egg", "c": 0.07, "de": 150}, {"o": "Abyss Fang", "c": 6.67, "de": 50},
               {"o": "Time Potion", "c": 1.33, "de": 50}, {"o": "Star Shard", "c": 1.67, "monte10": True, "max": 7}, {"o": "Trait Shard", "c": 10},
               {"o": "Luck Potion", "c": 3.33}, {"o": "Gold Potion", "c": 3.33}, {"o": "XP Potion", "c": 3.33}],
}
for x in sortie["tour_infinie"]["persos"]:
    assert x["u"] in PERSOS.values(), x

# ---- Element Towers : ouvertes selon le jour (0 = dimanche) ----
sortie["element_jours"] = db("ElementTowerConfig")["OPEN_BY_WEEKDAY"]

# ---- persos qu'on peut invoquer (Secret, Divine, Cosmic, pas « Unobtainable ») : wishlist et caisses ----
invocables = {}
for k, v in UNITS.items():
    if v["Rarity"] in ("Secret", "Divine", "Cosmic") and not v.get("Unobtainable") and k not in CACHES:
        invocables.setdefault(v["Rarity"], []).append(unite(k))
for r in invocables:
    invocables[r].sort()
w = db("RollWishlistConfig")
sortie["wishlist"] = {"places": w["SLOTS"], "raretes": w["RARITIES"], "chance": w["CHANCE_PERCENT"], "vide_ok": w["ALLOW_EMPTY_RARITY"]}
sortie["invocables"] = invocables

# ---- caisses : persos qu'on peut avoir (Trello pour les Exclusive Crates) ----
sortie["caisses"] = [
    {"n": "Exclusive Crate 1", "persos": ["Badi", "Gometa", "Tote", "Gigamash", "Jaji"], "echange": True, "fini": True},
    {"n": "Exclusive Crate 2", "persos": ["Lord", "Asura", "President", "Petal", "Artist"], "echange": True},
    {"n": "Cosmic Crate", "rar": "Cosmic", "echange": False},
    {"n": "Divine Crate", "rar": "Divine", "echange": False},
    {"n": "Secret Crate", "rar": "Secret", "echange": False},
    {"n": "Crossover Capsule", "capsule": True},
]
for c in sortie["caisses"]:
    for n in c.get("persos", []):
        assert n in PERSOS.values(), n

json.dump(sortie, open(os.path.join(ICI, "boutiques.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("boutiques.json :", os.path.getsize(os.path.join(ICI, "boutiques.json")) // 1024, "Ko ·", ", ".join(sortie.keys()))
print("trophées, persos qui tournent :", sortie["trophees"]["pool"])
print("événement :", sortie["evenement"])
print("invocables :", {r: len(l) for r, l in invocables.items()})
