"""Données des pages Monde, Gameplay, Objets (matériaux) et Index (évolutions) -> monde.json (fusionné dans donnees/jeu.js).

Tout vient des bases de données du jeu (Update 14, 22/11/2026). Les textes anglais du jeu (descriptions d'objets,
de raids, de quêtes, bannières des zones) restent en anglais ; la version française les traduit ligne par ligne (jeufr.json).
Les noms du jeu (persos, objets, zones) sont ceux affichés dans le jeu.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from dossier_jeu import JEU  # le plus récent : jeu_v<n°>, sinon jeu (voir dossier_jeu.py)


def db(nom):
    return json.load(open(os.path.join(JEU, nom + ".json"), encoding="utf-8"))


UNITS = {k: v for k, v in db("UnitDatabase").items() if isinstance(v, dict) and "Damage" in v}
ITEMS = {k: v for k, v in db("ItemDatabase").items() if isinstance(v, dict)}
PERSOS = {p["id"]: p["n"] for p in json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))}


def unite(k):
    """nom affiché d'un perso (clé interne du jeu -> nom du site)"""
    return PERSOS.get(k) or (UNITS.get(k) or {}).get("DisplayName") or k


def objet(k):
    return (ITEMS.get(k) or {}).get("DisplayName") or k


def nombre(x):
    return int(x) if isinstance(x, float) and x == int(x) else x


# ---------------- zones ----------------
ZDB = db("ZoneDatabase")
GIM = db("ZoneGimmickDatabase")
DROPS = db("ZoneDropDatabase")
WC = db("WorldConfig")
OR = db("GoldConfig")
HL = db("OfflineConfig")
monde2 = set(WC.get("MATCHING_WORLD_1_ZONE", {}))
zones = []
for i, z in enumerate(ZDB):
    k = z["Name"]
    g = GIM.get(k) or {}
    req = (WC.get("Requirements") or {}).get(k) or {}
    zones.append({
        "id": k, "n": z.get("DisplayName") or k, "num": i + 1, "monde": 2 if k in monde2 else 1,
        "prix": nombre(z.get("Price", 0)),
        "req": {"kills": req.get("Kills"), "zone": next((y.get("DisplayName") or y["Name"] for y in ZDB if y["Name"] == req.get("KillsOnZone")), None), "prestige": req.get("MinPrestige")} if req else None,
        "banniere": g.get("BannerText", ""), "effet": g.get("DebuffText", ""),
        "effets": [{"t": e.get("Type"), "v": nombre(e.get("Value")), "tier": e.get("Tier")} for e in g.get("Effects", [])],
        "drops": [[objet(d["ItemName"]), nombre(round(d["Chance"] * 100, 4))] for d in DROPS.get(k, [])],
        "or": nombre((OR.get("ZONE_CASH_VALUE") or {}).get(k, 0)),
        "hl": nombre((HL.get("ZONE_OFFLINE_MULTIPLIER") or {}).get(k, 1)),
    })
classes_or = OR.get("TIER_CASH_MULTIPLIER", {})


# ---------------- raids ----------------
def recompense(r):
    t = r.get("Type") or r.get("Kind")
    nom = "" if t == "Money" else unite(r["Name"]) if t == "Unit" else objet(r["Name"])
    x = {"type": t, "n": nom}
    for a, b in (("Chance", "chance"), ("Min", "min"), ("Max", "max"), ("Amount", "nb"), ("MaxStars", "etoiles")):
        if r.get(a) is not None:
            x[b] = nombre(r[a])
    return x


raids = []
for k, r in db("RaidDatabase")["Raids"].items():
    ordre = r.get("DifficultyOrder") or list(r.get("Difficulties", {}))
    diffs = []
    for d in ordre:
        dd = r["Difficulties"].get(d) or {}
        diffs.append({"n": d, "desc": dd.get("Description", ""), "cle": objet(dd["KeyItem"]) if dd.get("KeyItem") else "", "rec": [recompense(x) for x in dd.get("Rewards", [])]})
    raids.append({"id": k, "n": r.get("DisplayName") or k, "joueurs": r.get("MaxPlayers"), "ferme": bool(r.get("Unavailable")),
                  "elem": r.get("ElementDamageTaken") or {}, "diffs": diffs})
RS = db("RaidShopDatabase")
boutique = [{"n": unite(x["Name"]) if x.get("Kind") == "Unit" else (x.get("DisplayName") or objet(x["Name"])), "type": x.get("Kind"),
             "prix": x.get("Price"), "devise": x.get("Currency") or "RC Cells", "stock": x.get("Stock"), "infini": bool(x.get("Infinite")),
             "etoiles": x.get("MaxStars")} for x in RS.get("Items", [])]
WR = db("WorldRaidConfig")
world_raid = {"boss": unite(WR.get("BOSS_NAME", "")), "toutes": WR.get("INTERVAL_SECONDS"), "duree": WR.get("TIME_LIMIT_SECONDS"),
              "entree": WR.get("JOIN_WINDOW_SECONDS"), "prestige": WR.get("MIN_PRESTIGE_NAME"), "esquive": WR.get("DODGE_PERCENT"),
              "resiste": WR.get("RESIST_DAMAGE_PERCENT"), "faiblesse": WR.get("WEAKNESS_DAMAGE_PERCENT"), "pv": WR.get("FIXED_HP"),
              "pv_joueur": WR.get("HP_PER_PLAYER"), "coup_max": WR.get("MAX_HIT_FRACTION"), "roquettes": [WR.get("ROCKET_INTERVAL_SECONDS"), WR.get("ROCKET_TARGETS"), WR.get("ROCKET_STUN_SECONDS")],
              "drops": [recompense(x) for x in WR.get("DROPS", [])]}
# Update 16 : d'autres boss (BOSSES), qui alternent avec Crusher (SCHEDULE_ROTATION)
NOMS_BOSS_WR = {"Crusher": world_raid["boss"]}
world_raid["autres"] = []
for cle, b in (WR.get("BOSSES") or {}).items():
    NOMS_BOSS_WR[cle] = b.get("BOSS_NAME") or cle
    world_raid["autres"].append({
        "boss": b.get("BOSS_NAME") or cle, "duree": b.get("TIME_LIMIT_SECONDS"), "pv": b.get("FIXED_HP"), "esquive": b.get("DODGE_PERCENT"),
        "attaque": {"toutes": b.get("ATTACK_INTERVAL_SECONDS"), "stun": b.get("SLAM_STUN_SECONDS"), "part": b.get("SLAM_STUN_FRACTION"), "silence": b.get("SLAM_SILENCE_SECONDS")},
        "garanti": [{"type": "Money", "nb": g.get("Amount")} if g.get("Kind") == "Gold" else {"type": "Item", "n": objet(g.get("Item") or g.get("Name")), "min": g.get("Min"), "max": g.get("Max")}
                    for g in b.get("GUARANTEED", [])],
        "drops": [dict(recompense(x), **({"avec": unite(x["With"])} if x.get("With") else {})) for x in b.get("DROPS", [])],
    })
world_raid["rotation"] = [NOMS_BOSS_WR.get(k, k) for k in (WR.get("SCHEDULE_ROTATION") or [])]

# ---------------- tours ----------------
ET = db("ElementTowerConfig")
tour_element = {k: ET.get(c) for k, c in (("max_persos", "MAX_UNITS"), ("etages", "FLOORS_PER_LOOP"), ("boss_tous", "BIG_BOSS_EVERY"), ("special_tous", "SPECIAL_FLOOR_EVERY"),
                                         ("pv_depart", "START_HEALTH"), ("boucle_pv", "LOOP_HEALTH_MULTIPLIER"), ("boss_pv", "BOSS_HEALTH_MULTIPLIER"), ("gros_boss_pv", "BIG_BOSS_HEALTH_MULTIPLIER"),
                                         ("survie", "SURVIVE_SECONDS"), ("survie_courte", "SHORT_SURVIVE_SECONDS"), ("survie_courte_jusqua", "SHORT_SURVIVE_UNTIL_FLOOR"),
                                         ("survie_speciale", "SPECIAL_SURVIVE_SECONDS"), ("boss_secondes", "BOSS_SECONDS"), ("apparition", "SPAWN_INTERVAL_SECONDS"))}
tour_element["pv"] = [[a["Floor"], a["Health"]] for a in ET.get("HEALTH_ANCHORS", [])]
tour_element["recompense"] = [[objet(r["Item"]), r["Amount"]] for r in ET.get("REWARDS_PER_CLEAR", [])]
tour_element["caisses"] = sorted([[int(k), v] for k, v in list((ET.get("SPECIAL_CRATES") or {}).items()) + list((ET.get("BONUS_CRATES") or {}).items())])
TB = db("TowerBracketRewardsConfig")
saison = {"jours": TB.get("SEASON_DAYS"), "persos": [unite(x["Unit"]) for x in TB.get("CustomSeasons", [])] + [unite(x["Unit"]) for x in TB.get("SeasonUnits", [])]}
# seulement les persos qui sont sur le site (Daniel et Rude, persos des saisons de la tour, n'y sont pas : choix de l'équipe)
saison["persos"] = [n for n in saison["persos"] if n in PERSOS.values()]

# Update 16 : la quête de Simo (où creuser, pièces du Mecha, barres) : SimonQuestConfig
quete_simo = {}
if os.path.exists(os.path.join(JEU, "SimonQuestConfig.json")):
    SQ = db("SimonQuestConfig")
    quete_simo = {
        "sites": [{"lieu": x.get("Place"), "type": x.get("Kind"), "zone": x.get("Zone"), "en": x.get("Where")} for x in SQ.get("SITES", [])],
        "par_partie": SQ.get("SITES_PER_RUN"), "pieces": SQ.get("PARTS", []), "barres": [[b, (SQ.get("GOALS") or {}).get(b)] for b in SQ.get("BARS", [])],
        "creuser": SQ.get("DIG_RADIUS"), "brille": SQ.get("GLOW_RANGE"), "touche": str(SQ.get("DIG_KEY", "")).split(".")[-1].strip(">"),
    }
# ---------------- défis, quêtes, cadeaux, codes ----------------
CH = db("ChallengeDatabase")
# Update 16 : les défis sont remplacés par le Bounty Board (BountyDatabase)
BO = db("BountyDatabase") if os.path.exists(os.path.join(JEU, "BountyDatabase.json")) else {}
bounty = {}
if BO:
    bounty = {
        "par_jour": BO.get("BOUNTIES_PER_DAY"), "bonus_tout": BO.get("ALL_DONE_BONUS"), "monnaie": objet(BO.get("COIN_ITEM", "")),
        "raretes": [{"n": r["Name"], "poids": r["Weight"], "taches": r["Tasks"], "pieces": r["Coins"]} for r in BO.get("RARITIES", [])],
        "taches": [{"id": k, "txt": BO["TASKS"][k].get("Text"), "cibles": BO["TASKS"][k].get("Targets"), "ou": BO["TASKS"][k].get("Where") or BO["TASKS"][k].get("Go")}
                   for k in BO.get("TASK_ORDER", []) if k in (BO.get("TASKS") or {})],
        "boutique": [{"n": objet(x["Name"]), "nb": x.get("Amount", 1), "prix": x["Cost"], "limite": None if x.get("Limit") == "inf" else x.get("Limit")} for x in BO.get("SHOP", [])],
    }


def rec_defi(r):
    if r.get("Type") == "RandomTierMaterial":
        return {"type": "Tier", "n": r.get("Tier"), "nb": r.get("Amount")}
    return {"type": r.get("Type"), "n": objet(r.get("Name", "")), "nb": r.get("Amount")}


defis = []
for k in CH.get("TierOrder", []):
    d = CH[k]
    defis.append({"id": k, "n": d.get("DisplayName"), "duree": d.get("Duration"), "reset": d.get("ResetInterval"), "pause": d.get("CompletionCooldownSeconds"),
                  "zones": [d.get("MinZonePosition"), d.get("MaxZonePosition")], "malus": d.get("DebuffCount"), "groupe": d.get("DebuffPool"),
                  "rec": [rec_defi(r) for r in d.get("Rewards", [])]})
malus = {g: [{"n": x["DisplayName"], "txt": x.get("Tooltip", "")} for x in l] for g, l in (CH.get("DebuffLibrary") or {}).items()}
materiaux_tiers = CH.get("MaterialTiers", {})
Q = db("QuestDatabase")
quetes = [{"tier": q.get("QuestTier"), "txt": q.get("Text"), "cible": q.get("Target"), "rec": q.get("Reward")} for q in Q["ById"].values()]
quetes.sort(key=lambda q: ({"Daily": 0, "Weekly": 1}.get(q["tier"], 2), q["cible"] or 0))
DR = db("DailyRewardsDatabase")
quotidien = [{"jour": x["Day"], "type": x["Kind"], "n": unite(x["UnitName"]) if x.get("UnitName") else objet(x.get("ItemName", "")), "nb": nombre(x.get("Amount"))} for x in DR]
codes = []
for k, c in db("CodesConfig").items():
    if not isinstance(c, dict) or c.get("Expired"):
        continue
    r = []
    for it, n in (c.get("ItemRewards") or {}).items():
        r.append({"type": "Item", "n": objet(it), "nb": n})
    if c.get("LuckBoostSeconds"):
        r.append({"type": "Luck", "s": c["LuckBoostSeconds"]})
    if c.get("GoldBoostSeconds"):
        r.append({"type": "Gold", "s": c["GoldBoostSeconds"]})
    if c.get("UnitReward"):
        r.append({"type": "Unit", "n": unite(c["UnitReward"]["Name"]), "mut": c["UnitReward"].get("Mutation")})
    codes.append({"code": k, "rec": r})
codes.sort(key=lambda c: c["code"])

# ---------------- objets (matériaux…) : d'où ils viennent, à quoi ils servent ----------------
EVO = db("EvolutionDatabase")
CRAFT = db("CraftingDatabase").get("Recipes", [])
devises_raid = {c["Name"] for c in RS.get("Currencies", [])}


def categorie(k, v):
    if "Pass" in k:
        return "Passes"
    if v.get("CrateId") or v.get("CapsuleRarity") or "Crate" in k or "Capsule" in k:
        return "Crates"
    if "Coins" in k or "Tickets" in k or k in devises_raid:
        return "Currencies"
    if "Key" in k:
        return "Keys"
    if any(k in (e.get("RequiredItems") or {}) for e in EVO.values() if isinstance(e, dict)):
        return "Evolution"
    if "Essence" in k:
        return "Essences"
    if "Shard" in k:
        return "Shards"
    if "Potion" in k:
        return "Potions"
    return "Other"


objets = []
for k, v in ITEMS.items():
    if not isinstance(v, dict) or "Description" not in v and "Rarity" not in v:
        continue
    src = []
    for z in zones:
        for d in z["drops"]:
            if d[0] == objet(k):
                src.append({"t": "zone", "n": z["n"], "c": d[1]})
    for r in raids:
        for d in r["diffs"]:
            for x in d["rec"]:
                if x["type"] == "Item" and x["n"] == objet(k):
                    src.append({"t": "raid", "n": r["n"], "d": d["n"], "c": x.get("chance"), "min": x.get("min"), "max": x.get("max")})
    for x in world_raid["drops"]:
        if x["n"] == objet(k):
            src.append({"t": "worldraid", "n": "Night City", "c": x.get("chance")})
    for x in boutique:
        if x["n"] == objet(k) and x["type"] == "Item":
            src.append({"t": "boutique", "n": x["devise"], "prix": x["prix"]})
    for tier, l in materiaux_tiers.items():
        if k in l:
            src.append({"t": "defi", "n": tier})
    usages = []
    for rc in CRAFT:
        for m in rc.get("Materials", []):
            if m["Item"] == k:
                usages.append({"t": "craft", "n": rc.get("Accessory") or rc.get("Name"), "nb": m["Amount"]})
    for de, e in EVO.items():
        if isinstance(e, dict) and k in (e.get("RequiredItems") or {}):
            usages.append({"t": "evo", "de": unite(de), "en": unite(e.get("EvolvesInto")), "nb": e["RequiredItems"][k]})
    objets.append({"id": k, "n": objet(k), "rar": v.get("Rarity", ""), "desc": v.get("Description", ""), "cat": categorie(k, v), "src": src, "usages": usages})
objets.sort(key=lambda o: o["n"].lower())
craft = [{"n": r.get("Accessory") or r.get("Name"), "mat": [[objet(m["Item"]), m["Amount"]] for m in r.get("Materials", [])]} for r in CRAFT]

evolutions = []
for de, e in EVO.items():
    if not isinstance(e, dict) or not e.get("EvolvesInto"):
        continue
    evolutions.append({"de": unite(de), "en": unite(e["EvolvesInto"]), "autres": [unite(x) for x in e.get("Alternatives") or [] if x != e["EvolvesInto"]],
                       "objets": [[objet(k), n] for k, n in (e.get("RequiredItems") or {}).items()], "copies": e.get("RequiredCopies"), "duree": e.get("Duration")})
evolutions.sort(key=lambda e: e["de"].lower())

# ---------------- gameplay ----------------
SE = db("StatusEffectDatabase")
effets = []
for k, v in SE.items():
    if isinstance(v, dict) and v.get("DisplayName"):
        effets.append({"id": k, "n": v["DisplayName"], "type": v.get("Kind", ""), "vitesse": v.get("SpeedMultiplier"), "prio": v.get("Priority")})
GENRE = {"AmaterasuBurn": "Dot", "InfiniteSpin": "Dot", "Laceration": "Dot", "Blaze": "Dot", "PetalCascade": "Dot", "WalkingBackwards": "Movement",
         "Reverb": "Amplifier", "Vulnerable": "Amplifier", "Exposed": "Amplifier", "ClayExposed": "Amplifier", "NomadExposed": "Amplifier",
         "Broken": "Amplifier", "CritVulnerable": "Amplifier", "Fear": "Amplifier", "Despair": "Amplifier", "DarkRadiance": "Amplifier"}
for e in effets:
    e["type"] = GENRE.get(e["id"], e["type"])
effets = [e for e in effets if e["id"] != "GoldenSpin"]
effets.sort(key=lambda e: (e["type"], e["n"]))
cc = {
    "tempsArret": [unite(x) for x in ("Dio", "Dio (Heaven)", "Diego", "Jotaro (The World)") if x in UNITS],
    "dur2": sorted({unite(x) for x in ("Aizen", "Ainz", "Arima", "Garou (Monster)", "Byakuya", "D", "Diablo", "Diego", "Dio", "Dio (Heaven)", "Genos (Tanktop)", "Gojo",
                                       "Gojo (Awakened)", "Gray", "Gyro", "Itachi", "Johnny (Act 4)", "Kisame", "Makima", "Naruto (Fox)", "Saitama (Serious)", "Star",
                                       "Tatsumaki", "Valentine", "Uzui", "Obanai", "Tanjiro (Marked)", "Sanemi (Marked)") if x in UNITS}),
    "recul": sorted({unite(x) for x in ("Aizen", "Itachi", "Gyro", "Dio (Heaven)", "Saitama (Serious)") if x in UNITS}),
    "s1": 15, "s2": 6, "s_recul": 20,
}
MU = db("MutationDatabase")
WB = db("WeatherBuffConfig").get("Buffs", {})
meteo = []
for n, ch, about in (("Sakura", 40, "Petals drift across the map and the trees turn pink."), ("Evangelion", 40, "The leaves turn gold and rust under a sun-halo sky."),
                     ("Celestial", 20, "The stars align - a starlit sky and blue-violet trees."),
                     ("Dreamscape", None, "Every weather at once: all their boosts together, and a chance for any weather mutation.")):
    muts = [{"c": nombre(m.get("Chance")), "n": m.get("Names") or [m.get("Name")]} for m in (MU.get("WEATHER_MUTATIONS") or {}).get(n, [])]
    meteo.append({"n": n, "chance": ch, "about": about, "boosts": WB.get(n, {}), "muts": muts})
LB = db("LuckBoostConfig")
PC = db("PityConfig")
EL = db("ElementDatabase")
gameplay = {
    "chance": {"tous": LB.get("Threshold"), "x": LB.get("Multiplier")},
    "pitie": PC.get("Thresholds"),
    "elements": {"bonus": EL.get("EFFECTIVE_DAMAGE_BONUS_PERCENT"), "bat": EL.get("BEATS"), "ordre": EL.get("ORDER")},
    "hors_ligne": {"min": HL.get("MIN_OFFLINE_SECONDS"), "h0": HL["CAP_HOURS_BY_LEVEL"].get("0"), "hmax": HL["CAP_HOURS_BY_LEVEL"].get("11"), "zones": [[z["n"], z["hl"]] for z in zones if z["hl"] > 1]},
    "classes_or": classes_or,
    "effets": effets, "cc": cc, "meteo": meteo,
}

sortie = {"zones": zones, "raids": raids, "boutique_raids": boutique, "world_raid": world_raid, "tour_element": tour_element, "saison_tour": saison,
          "defis": defis, "malus": malus, "bounty": bounty, "quete_simo": quete_simo, "quetes": quetes, "quotidien": quotidien, "codes": codes, "objets": objets, "craft": craft,
          "evolutions": evolutions, "gameplay": gameplay}
json.dump(sortie, open(os.path.join(ICI, "monde.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(zones), "zones ·", len(raids), "raids ·", len(objets), "objets ·", len(evolutions), "évolutions ·", len(effets), "effets ·", len(codes), "codes actifs ·",
      os.path.getsize(os.path.join(ICI, "monde.json")) // 1024, "Ko")
print("catégories :", sorted({o["cat"] for o in objets}))
