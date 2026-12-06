"""Remplace les stats du Trello par celles de la base de données du jeu (UnitDatabase).

Entrée : persos_trello.json (fait par construire_donnees.py) + jeu/UnitDatabase.json.
Sortie : persos.json, lu par assembler.py.
- d / s / rareté / type / élément : chiffres du jeu
- nom affiché : celui du jeu (l'ancien nom du Trello reste cherchable : champ « al »)
- capacités : texte du jeu (capacité, passifs, passifs 3★, synergies)
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from dossier_jeu import JEU  # le plus récent : jeu_v<n°>, sinon jeu (voir dossier_jeu.py)

P = json.load(open(os.path.join(ICI, "persos_trello.json"), encoding="utf-8"))
db = json.load(open(os.path.join(JEU, "UnitDatabase.json"), encoding="utf-8"))
db = {k: u for k, u in db.items() if isinstance(u, dict) and "Damage" in u}


def norm(s):
    return "".join(c for c in (s or "").lower() if c.isalnum())


par_affiche = {}
for k, u in db.items():
    par_affiche.setdefault(norm(u.get("DisplayName") or k), k)

# noms du Trello qui ne sont plus ceux du jeu -> clé interne du jeu
RENOMMES = {
    "Gon": "Gon",
    "Healer": "Lee Joohee",
    "Mob": "Mob",
    "Quiora": "Ulqiorra",
    "Sange": "Sanji",
    "Sonic": "Sonic",
    "Subuna (Heian)": "Sukuna (Heian)",
}


def texte(s):
    return (s or "").replace("\r", "").strip()


def kit(u):
    blocs = []
    a = u.get("Ability")
    if isinstance(a, dict) and a.get("AbilityName"):
        cd = a.get("Cooldown")
        titre = "[CAPACITÉ] " + a["AbilityName"] + (f" (recharge {cd:g} s)" if isinstance(cd, (int, float)) else "")
        blocs.append(titre + "\n" + texte(a.get("AbilityDescription")))
    passifs = u.get("Passives") if isinstance(u.get("Passives"), list) else []
    if not passifs and isinstance(u.get("Passive"), dict):
        passifs = [u["Passive"]]
    for p in passifs:
        if not isinstance(p, dict) or not p.get("PassiveName"):
            continue
        nom = p["PassiveName"]
        if p.get("Synergy") or nom.startswith("Synergy") or nom.startswith("Bond"):
            tag = nom if "|" in nom else "Synergy | " + nom
            cond = p.get("RequirementText")
            blocs.append(tag + (f" ({cond})" if cond else "") + "\n" + texte(p.get("PassiveDescription")))
        elif p.get("RequiredStars"):
            blocs.append(f"[PASSIF {int(p['RequiredStars'])}★] {nom}\n" + texte(p.get("PassiveDescription")))
        else:
            blocs.append(f"[PASSIF] {nom}\n" + texte(p.get("PassiveDescription")))
    return "\n\n".join(b for b in blocs if b.strip())


ANCIEN_VERS_NOUVEAU = {}
sortie, absents = [], []
for p in P:
    k = RENOMMES.get(p["n"]) or par_affiche.get(norm(p["n"]))
    u = db.get(k) if k else None
    if not u:
        absents.append(p["n"])
        sortie.append(p)
        continue
    q = dict(p)
    nouveau = u.get("DisplayName") or p["n"]
    if nouveau != p["n"]:
        ANCIEN_VERS_NOUVEAU[p["n"]] = nouveau
        q["al"] = p["n"]
    q["n"] = nouveau
    q["d"] = float(u["Damage"])
    q["s"] = float(u["AttackSpeed"])
    q["ra"] = u.get("Rarity") or p.get("ra", "")
    typ = u.get("DamageType")
    q["ca"] = "P" if typ == "Physical" else "M" if typ == "Magical" else p["ca"]
    q["el"] = u.get("Element") or ""
    if q["cc"] == 0 and q["cd"] == 0:  # le Trello n'avait rien : base du jeu
        q["cc"], q["cd"] = 10.0, 25.0
    k_jeu = kit(u)
    if k_jeu:
        q["k"] = k_jeu
    q["of"] = 1
    q["id"] = k
    q["tags"] = [t for t in (u.get("Tags") or []) if isinstance(t, str)]
    syn = []
    for ps in (u.get("Passives") if isinstance(u.get("Passives"), list) else []):
        if isinstance(ps, dict) and ps.get("Synergy") and ps.get("RequiredTag"):
            syn.append({"nom": ps.get("PassiveName", ""), "tag": ps["RequiredTag"], "nb": ps.get("RequiredCount", 3), "txt": texte(ps.get("PassiveDescription"))})
    q["syn"] = syn
    sortie.append(q)

# les autres persos renvoient aux anciens noms : on les met à jour
for q in sortie:
    q["ev"] = [ANCIEN_VERS_NOUVEAU.get(x, x) for x in q.get("ev") or []]
    q["de"] = [ANCIEN_VERS_NOUVEAU.get(x, x) for x in q.get("de") or []]
    if q.get("sy") and q["sy"].get("lien"):
        q["sy"]["lien"] = ANCIEN_VERS_NOUVEAU.get(q["sy"]["lien"], q["sy"]["lien"])

sortie.sort(key=lambda x: x["n"].lower())
noms = [x["n"] for x in sortie]
assert len(noms) == len(set(noms)), "deux persos ont le même nom"
json.dump(sortie, open(os.path.join(ICI, "persos.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
json.dump(ANCIEN_VERS_NOUVEAU, open(os.path.join(ICI, "anciens_noms.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(len(sortie), "persos,", sum(1 for x in sortie if x.get("of")), "avec les chiffres du jeu")
print("pas trouvés dans le jeu :", absents)
print("renommés :", ANCIEN_VERS_NOUVEAU)
for nom in ("Asura", "Hunter (Cosmic)", "Qiora", "Johi", "Slayer (Berserk)"):
    x = next(y for y in sortie if y["n"] == nom)
    print(nom, x["d"], x["s"], x["cc"], x["cd"], x["ca"], x["ra"], x.get("el"), "|", x["k"][:160].replace("\n", " / "))
