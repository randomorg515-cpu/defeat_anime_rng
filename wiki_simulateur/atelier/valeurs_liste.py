"""Value list de la communauté (Google Sheets « DAR Value List ») -> valeurs.json (fusionné dans donnees/jeu.js).

Dans la feuille, chaque perso est une « carte » : une image (avec son nom dessiné dedans) et 8 lignes
mutation | valeur (Genius, Seraph, Honored, Blossom, Angelic, Astral, Gold & Diamond, No Mut).
Les noms ne sont QUE dans les images : ils ont été lus à la main le 01/12/2026, carte par carte, dans l'ordre
de lecture (ligne par ligne, de gauche à droite). Ce script relie chaque nom à la case « Genius » de sa carte
et garde une copie des valeurs du jour.

Sur le site, la page Valeurs relit la feuille en direct (export CSV, autorisé par Google pour notre site) et prend
les valeurs à ces cases. Si une carte a bougé (la case n'est plus « Genius »), le site garde la copie de ce jour
pour cette carte et le dit. Si la feuille ajoute des cartes, relancer ce script après avoir ajouté leurs noms ici.

python -I valeurs_liste.py
"""
import csv
import io
import json
import os
import sys
import urllib.request
from datetime import date

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
FEUILLE = "1a5-TPXoDALTXmfIwc4sHwrBtCgbrYfx_N75Htc0Vgl4"
MUTATIONS = ["Genius", "Seraph", "Honored", "Blossom", "Angelic", "Astral", "Gold & Diamond", "No Mut"]
# onglet (gid) -> noms des cartes, dans l'ordre de lecture (lus dans les images le 01/12/2026)
ONGLETS = [
    ("1443982821", "Cosmic", [
        "Elf Mage", "Blaze", "Bald (Serious)", "Buffy (Joy)", "Maturo (Fox)", "Crusher",
        "Junwo (Monarch)", "Wind", "Hunter (Cosmic)", "Joe (Act 4)", "Ipachi", "Streetkid (Ts)",
        "Crimson", "Tonjira (Sun)", "Bomb (Hybrid)", "Rio", "Tasuke (Susan)", "Stack",
        "Ant", "Mirumu", "Ari", "Totako (The World)", "Griffon (Light)", "Ibiko (Chains)",
        "Captain", "Run", "Ken (Centipede)", "Gab", "Griffon (Dark)", "Aiben",
        "Explosion", "Ken (Investigator)", "Slayer (Berserk)", "Fire Captain", "Mab (100%)"]),
    ("1321257510", "Limited", [
        "Blood Captain", "Sound", "Control", "White Reaper", "Dominator", "Nomad",
        "Dracula", "Powder", "Hero", "Radama", "Light", "Rio (Heaven)"]),
    ("2051272926", "Exclusive", [
        "Artist", "Asura", "Badi", "Atomic", "Demon", "Gigamash", "President", "Gummy",
        "Gometa", "Jaw", "Lord", "Jaji", "Subuna", "Petal", "Vampire", "Tote"]),
    ("1466908413", "Évolutions", ["Bald", "Junwo", "Griffon", "Slayer", "Ken", "Streetkid"]),
]


def lire_onglet(gid):
    url = "https://docs.google.com/spreadsheets/d/%s/export?format=csv&gid=%s" % (FEUILLE, gid)
    with urllib.request.urlopen(url, timeout=30) as r:
        texte = r.read().decode("utf-8")
    lignes = list(csv.reader(io.StringIO(texte)))
    large = max(len(x) for x in lignes)
    return [x + [""] * (large - len(x)) for x in lignes]


def colonne(j):
    s = ""
    j += 1
    while j:
        j, r = divmod(j - 1, 26)
        s = chr(65 + r) + s
    return s


P = {p["n"] for p in json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))}
sortie = {"feuille": FEUILLE, "lu": date.today().isoformat(), "mutations": MUTATIONS, "onglets": []}
for gid, nom, noms in ONGLETS:
    g = lire_onglet(gid)
    cartes = [(i, j) for i in range(len(g)) for j in range(len(g[0])) if g[i][j].strip() == "Genius"]
    assert len(cartes) == len(noms), "%s : %d cartes dans la feuille, %d noms ici : ajouter les nouveaux noms" % (nom, len(cartes), len(noms))
    liste = []
    for (i, j), n in zip(cartes, noms):
        assert n in P, "%s n'est pas un perso du site" % n
        for k, m in enumerate(MUTATIONS):
            assert g[i + k][j].strip() == m, "%s : la ligne %d de la carte n'est pas %s" % (n, k + 1, m)
        valeurs = [g[i + k][j + 1].strip().replace("\n", " ") for k in range(8)]
        # une note à droite de la carte (« LIMIT BREAK », « Authors Note… »)
        notes = []
        for k in range(8):
            if j + 2 < len(g[0]):
                t = g[i + k][j + 2].strip().replace("\n", " ")
                if t and t not in notes and t not in MUTATIONS:
                    notes.append(t)
        liste.append({"n": n, "l": i, "c": j, "ref": colonne(j) + str(i + 1), "v": valeurs, "note": " · ".join(notes)})
    sortie["onglets"].append({"gid": gid, "nom": nom, "cartes": liste})
    print(nom, ":", len(liste), "cartes")
json.dump({"valeurs": sortie}, open(os.path.join(ICI, "valeurs.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("valeurs.json écrit,", sum(len(o["cartes"]) for o in sortie["onglets"]), "cartes")
