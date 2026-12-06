"""Construit les données du simulateur (persos + kits) à partir du Trello déjà récupéré."""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
TRELLO = os.path.join(os.path.dirname(ICI), "trello")

tous = json.load(open(os.path.join(TRELLO, "tous.json"), encoding="utf-8"))
wiki = json.load(open(os.path.join(TRELLO, "wiki_donnees.json"), encoding="utf-8"))
wiki_par_id = {u["trello"]: u for u in wiki}


def nombre(s):
    m = re.match(r"\s*([\d.,]+)\s*([kKmMbB]?)", s or "")
    if not m:
        return None
    v = float(m.group(1).replace(",", "."))
    return v * {"": 1, "k": 1e3, "m": 1e6, "b": 1e9}[m.group(2).lower()]


def pourcent(s):
    m = re.search(r"([\d.]+)", s or "")
    return float(m.group(1)) if m else 0.0


def nettoyer_kit(t):
    t = t.replace("‌", "").replace(" ", " ")
    t = re.sub(r"\[https?://trello\.com/c/\w+/\d+-([^\]]*)\]\([^)]*\)", lambda m: m.group(1).replace("-", " "), t)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)
    t = re.sub(r"\*\*|__|#+ ?", "", t)
    lignes = [l.strip() for l in t.split("\n")]
    # on enlève les 4 lignes de stats de la première forme (déjà affichées à part)
    sortie, vus = [], set()
    for l in lignes:
        cle = l.split(":")[0].strip().upper()
        if cle in ("DMG", "SPA", "CRIT", "CRIT DMG") and cle not in vus:
            vus.add(cle)
            continue
        sortie.append(l)
    texte = "\n".join(sortie)
    texte = re.sub(r"\n{3,}", "\n\n", texte).strip()
    return texte


EXCLU = {
    "Junwo (Monarch)": "daggers",
    "Choi": "cape",
    "Ereh": "key",
    "UwU": "wings",
    "Quiora": "mask",
    "Griffon": "egg",
}

persos = []
for u in tous:
    w = wiki_par_id.get(u["id"], {})
    st = u["stats"]
    dmg = nombre(st.get("DMG"))
    spa = nombre(st.get("SPA"))
    if not dmg or not spa:
        print("stats manquantes (gardé avec 0) :", u["alias"], st)
        dmg, spa = 0, 0
    persos.append({
        "n": u["alias"],
        "v": u["vrai"],
        "ra": w.get("rarete", ""),
        "so": w.get("source", u.get("source", "")),
        "di": w.get("dispo", "oui"),
        "ca": w.get("cat", "P" if "PHYSICAL" in u["categorie"] else "M"),
        "tg": w.get("tags", ""),
        "d": dmg,
        "s": spa,
        "cc": pourcent(st.get("CRIT")),
        "cd": pourcent(st.get("CRIT DMG")),
        "pl": "Per Level" in (st.get("DMG") or ""),
        "k": nettoyer_kit(u["texte"]),
        "w": w.get("why", ""),
        "no": w.get("note", ""),
        "ev": w.get("evo", []),
        "de": w.get("de", []),
        "sy": w.get("syn") or None,
        "mu": w.get("mut", ""),
        "se": w.get("set", ""),
        "ma": w.get("mains", ""),
        "su": w.get("subs", ""),
        "ex": EXCLU.get(u["alias"], ""),
        "t": u["id"],
    })

persos.sort(key=lambda p: p["n"].lower())
print(len(persos), "persos")
sortie = os.path.join(ICI, "persos.json")
json.dump(persos, open(sortie, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("écrit", sortie, os.path.getsize(sortie), "octets")
for nom in ("Asura", "Hunter (Cosmic)", "Lord", "Slayer (Berserk)", "Quiora"):
    p = next(x for x in persos if x["n"] == nom)
    print(nom, p["d"], p["s"], p["cc"], p["cd"], p["ca"], p["ra"], p["so"], p["ex"], "|", p["k"][:120].replace("\n", " / "))
