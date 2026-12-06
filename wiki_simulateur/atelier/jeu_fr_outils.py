"""Textes du jeu (anglais) à traduire en français, ligne par ligne : capacités, passifs, synergies.

python -I jeu_fr_outils.py extraire          -> kit_lignes.json  [{id, en, ou, partie}]  (garde les ids déjà donnés)
python -I jeu_fr_outils.py verifier 1|2      -> vérifie jeu_fr_1.json / jeu_fr_2.json
python -I jeu_fr_outils.py fusion            -> jeufr.json { "ligne anglaise": "ligne française" } (lu par assembler.py)
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
F_LIGNES = os.path.join(ICI, "kit_lignes.json")
NOMBRE = re.compile(r"\d+(?:[.,]\d+)?")


def lignes_du_jeu():
    P = json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))
    J = json.load(open(os.path.join(ICI, "jeu.json"), encoding="utf-8"))
    vues = {}

    def ajoute(texte, ou):
        for l in str(texte or "").split("\n"):
            t = l.strip()
            if not t or t.startswith("[") or not re.search(r"[A-Za-z]{2}", t):
                continue
            vues.setdefault(t, ou)

    for p in P:
        ajoute(p.get("k"), "unit " + p["n"])
        for s in p.get("syn") or []:
            ajoute(s.get("txt"), "unit " + p["n"] + " (synergy)")
    for f in J["familles"]:
        for e in f["effets"]:
            ajoute(e.get("txt"), "unit " + e.get("perso", "") + " (synergy)")
    # Update 14 : textes du jeu des pages Monde, Gameplay et Objets (monde.json, fait par donnees_monde.py)
    f_monde = os.path.join(ICI, "monde.json")
    if os.path.exists(f_monde):
        M = json.load(open(f_monde, encoding="utf-8"))
        for z in M["zones"]:
            ajoute(z.get("effet"), "zone " + z["n"] + " (rule, short)")
            ajoute(z.get("banniere"), "zone " + z["n"] + " (rule, banner)")
        for r in M["raids"]:
            for d in r["diffs"]:
                ajoute(d.get("desc"), "raid " + r["n"] + " (" + d["n"] + ")")
        for g, l in M["malus"].items():
            for x in l:
                ajoute(x.get("txt"), "challenge debuff " + x["n"])
        for q in M["quetes"]:
            ajoute(q.get("txt"), "quest")
        for m in M["gameplay"]["meteo"]:
            ajoute(m.get("about"), "weather " + m["n"])
        for o in M["objets"]:
            ajoute(o.get("desc"), "item " + o["n"])
    return vues


def extraire():
    vues = lignes_du_jeu()
    avant = json.load(open(F_LIGNES, encoding="utf-8")) if os.path.exists(F_LIGNES) else []
    anciens = {x["en"]: x["id"] for x in avant}
    partie = {x["id"]: x.get("partie") for x in avant}
    suivant = max([int(i[1:]) for i in anciens.values()] + [0]) + 1
    liste = []
    for t, ou in vues.items():
        if t not in anciens:
            anciens[t] = "k%04d" % suivant
            suivant += 1
        liste.append({"id": anciens[t], "en": t, "ou": ou})
    liste.sort(key=lambda x: int(x["id"][1:]))
    # les lignes déjà traduites gardent leur partie (1 ou 2) ; les nouvelles vont dans la partie 3 (Update 14)
    for x in liste:
        x["partie"] = partie.get(x["id"]) or 3
    json.dump(liste, open(F_LIGNES, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    for k in (1, 2, 3):
        part = [x for x in liste if x["partie"] == k]
        if not part:
            continue
        print("partie", k, ":", len(part), "lignes,", sum(len(x["en"].split()) for x in part), "mots,", part[0]["id"], "à", part[-1]["id"])


def nombres(t):
    t = re.sub(r"(?<=\d)[ \u00a0\u202f.,](?=\d{3}(?!\d))", "", t)  # séparateurs de milliers : 70,000 = 70 000
    return sorted(n.replace(",", ".") for n in NOMBRE.findall(t))


def verifier(k):
    L = [x for x in json.load(open(F_LIGNES, encoding="utf-8")) if x["partie"] == k]
    chemin = os.path.join(ICI, "jeu_fr_%d.json" % k)
    try:
        D = json.load(open(chemin, encoding="utf-8"))
    except Exception as e:
        print("ERREUR : JSON pas valide :", e)
        return 1
    erreurs, alertes = [], []
    for x in L:
        t = D.get(x["id"])
        if not isinstance(t, str) or not t.strip():
            erreurs.append(x["id"] + " : manquant ou vide")
            continue
        if "\n" in t:
            erreurs.append(x["id"] + " : une ligne doit rester sur une seule ligne")
        if nombres(x["en"]) != nombres(t):
            erreurs.append(x["id"] + " : les nombres ne sont pas les mêmes : " + str(nombres(x["en"])) + " -> " + str(nombres(t)))
        if t.strip() == x["en"].strip() and re.search(r"\b(the|and|with|of|to|is|for|when|enemy|enemies|damage)\b", x["en"], re.I):
            alertes.append(x["id"] + " : encore en anglais : " + x["en"][:80])
    en_trop = sorted(set(D) - set(x["id"] for x in L))
    if en_trop:
        alertes.append("ids plus utilisés (ignorés) : " + ", ".join(en_trop[:20]))
    print(len(L), "lignes attendues,", sum(1 for x in L if isinstance(D.get(x["id"]), str)), "traduites")
    for a in alertes[:40]:
        print("ALERTE", a)
    for e in erreurs[:60]:
        print("ERREUR", e)
    print("OK" if not erreurs else "%d erreurs" % len(erreurs))
    return 1 if erreurs else 0


def fusion():
    L = json.load(open(F_LIGNES, encoding="utf-8"))
    D = {}
    for k in (1, 2, 3):
        f = os.path.join(ICI, "jeu_fr_%d.json" % k)
        if os.path.exists(f):
            D.update(json.load(open(f, encoding="utf-8")))
    sortie = {}
    for x in L:
        t = D.get(x["id"])
        assert isinstance(t, str) and t.strip(), x["id"]
        if t.strip() != x["en"]:
            sortie[x["en"]] = t.strip()
    json.dump(sortie, open(os.path.join(ICI, "jeufr.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(len(sortie), "lignes traduites,", os.path.getsize(os.path.join(ICI, "jeufr.json")), "octets")


if __name__ == "__main__":
    a = sys.argv[1]
    if a == "extraire":
        extraire()
    elif a == "verifier":
        sys.exit(verifier(int(sys.argv[2])))
    elif a == "fusion":
        fusion()
