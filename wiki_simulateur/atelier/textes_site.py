"""Rassemble tous les textes français du site (dossier site/) -> textes_fr.json (liste de {id, fr, ou}).

Remplace textes_fr.py (qui lisait l'ancienne page unique modele.html). Les ids déjà donnés sont gardés :
les traductions trad_<langue>.json s'en servent. Les nouveaux textes prennent les ids suivants.
Sources : texte fixe du gabarit et des pages (et attributs placeholder / aria-label / title), noms et titres des pages,
T("…") et N("…") de tous les fichiers JS, tableaux de données (2_regles.js, lus avec node), persos.json, jeu.json.
"""
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ICI, "site")
textes = {}  # fr -> contexte


def blanc(x):
    return re.sub(r"\s+", " ", str(x)).strip()


def ajoute(x, ou):
    x = blanc(x)
    if not x or not re.search(r"[A-Za-zÀ-ÿ]", x) or re.fullmatch(r"\{\{\w+\}\}", x):
        return  # {{PAGE}}, {{NAV}}… : trous du gabarit
    textes.setdefault(x, ou)


def lire(*c):
    return open(os.path.join(*c), encoding="utf-8").read()


# 1. HTML fixe : gabarit (à partir de <body>) + chaque page
gab = lire(SITE, "gabarit.html")
m = re.search(r'name="description" content="([^"]+)"', gab)
if m:
    ajoute(m.group(1), "page : description pour les moteurs de recherche")
ajoute("Simulateur Defeat Anime RNG", "titre du site")
cons = lire(ICI, "construire.py")
for nom, titre in re.findall(r'\("[\w.-]+\.html", "\w+", "([^"]+)", "([^"]+)"\)', cons):
    ajoute(nom, "menu : nom de la page")
    ajoute(titre, "titre de la page (onglet du navigateur)")
bloc_menu = cons[cons.index("MENU = ["): cons.index("fin du menu")]
for x in re.findall(r'"([^"]+)"', bloc_menu):
    if ".html" not in x:
        ajoute(x, "menu : groupe ou lien")
corps = gab[gab.index("<body>"):]
for f in sorted(os.listdir(os.path.join(SITE, "pages"))):
    if f.endswith(".html"):
        corps += "\n" + lire(SITE, "pages", f)


class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("placeholder", "aria-label", "title") and v:
                ajoute(v, "page : attribut " + k)
        if tag not in ("br", "input", "img", "meta", "link", "path", "circle"):
            self.pile.append(tag)

    def handle_endtag(self, tag):
        if tag in self.pile:
            while self.pile and self.pile.pop() != tag:
                pass

    def handle_data(self, data):
        if "script" in self.pile or "style" in self.pile:
            return
        ajoute(data, "page : " + (self.pile[-1] if self.pile else "texte"))


Lecteur().feed(corps)

# 2. T("…") / N("…") de tous les fichiers JS
js = ""
for d in (os.path.join(SITE, "commun", "js"), os.path.join(SITE, "pages")):
    for f in sorted(os.listdir(d)):
        if f.endswith(".js"):
            js += "\n/* " + f + " */\n" + lire(d, f)
for m in re.finditer(r'\b[TN]\(\s*"((?:[^"\\]|\\.)*)"', js):
    brut = m.group(1)
    assert "\\" not in brut, brut
    fn = re.findall(r"function (\w+)", js[: m.start()])
    ajoute(brut, "script : " + (fn[-1] if fn else "?"))

# 3. tableaux de données (2_regles.js, de ETOILES à RARETES) : on les fait lire par node
regles = lire(SITE, "commun", "js", "2_regles.js")
donnees = regles[regles.index("var ETOILES"): regles.index("var RARETES")]
prog = "function N(x){return x;}\n" + donnees + "\nconsole.log(JSON.stringify({MUTATIONS:MUTATIONS,TRAITS:TRAITS,MAINS:MAINS,SUBS:SUBS,SETS:SETS,SPECIAUX:SPECIAUX,EPEES:EPEES,SOURCES:SOURCES}));"
tmp = os.path.join(ICI, "_donnees_tmp.js")
open(tmp, "w", encoding="utf-8", newline="\n").write(prog)
D = json.loads(subprocess.run(["node", tmp], capture_output=True, text=True, encoding="utf-8", check=True).stdout)
os.remove(tmp)
for m in D["MUTATIONS"]:
    if m["id"] == "none":
        ajoute(m["nom"], "mutation : aucune")
    for k in ("txt", "pour", "ou"):
        ajoute(m.get(k, ""), "mutation " + m["nom"] + " : " + k)
for t in D["TRAITS"]:
    if t["id"] == "none":
        ajoute(t["nom"], "trait : aucun")
    ajoute(t.get("autre", ""), "trait " + t["nom"] + " : effet en plus")
for g in ("MAINS", "SUBS"):
    for x in D[g]:
        ajoute(x["nom"], "stat d'accessoire (nom court)")
        ajoute(x.get("effet", ""), "stat d'accessoire " + x.get("en", "") + " : ce que ça fait")
for x in D["SETS"]:
    for k, c in (("fr", "bonus du set"), ("ou", "où l'avoir"), ("compte", "compté dans le DPS affiché ?")):
        ajoute(x[k], "set " + x["nom"] + " : " + c)
for k, l in D["SPECIAUX"].items():
    for x in l:
        ajoute(x["effet"], "accessoire spécial " + x["nom"] + " : effet")
        ajoute(x["ou"], "accessoire spécial " + x["nom"] + " : où l'avoir")
for e in D["EPEES"]:
    ajoute(e[1], "épée : rareté")
    ajoute(e[2], "épée " + e[0] + " : dégâts")
    ajoute(e[3], "épée " + e[0] + " : où l'avoir")
for v in D["SOURCES"].values():
    ajoute(v, "perso : comment on l'obtient")

# 4. persos
P = json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))
for p in P:
    ajoute(p.get("w", ""), "perso " + p["n"] + " : à quoi il sert")
    ajoute(p.get("no", ""), "perso " + p["n"] + " : conseil")
    c = (p.get("sy") or {}).get("condition", "")
    if c and not re.match(r"^\d+ persos .+ différents$", c):
        ajoute(c, "perso " + p["n"] + " : condition de synergie")

# 5. arbre
J = json.load(open(os.path.join(ICI, "jeu.json"), encoding="utf-8"))
for x in J["arbre"]:
    ajoute(x.get("effet", ""), "amélioration " + x["nom"] + " : ce que ça fait")
    ajoute(x.get("detail", ""), "amélioration " + x["nom"] + " : détail")
    ajoute(x.get("requis", ""), "amélioration " + x["nom"] + " : ce qu'il faut avant")

# on garde les ids déjà donnés ; les nouveaux textes prennent la suite
f_liste = os.path.join(ICI, "textes_fr.json")
avant = json.load(open(f_liste, encoding="utf-8")) if os.path.exists(f_liste) else []
anciens = {x["fr"]: x["id"] for x in avant}
suivant = max([int(i[1:]) for i in anciens.values()] + [0]) + 1
liste, nouveaux = [], []
for k, v in textes.items():
    if k not in anciens:
        anciens[k] = "t%03d" % suivant
        suivant += 1
        nouveaux.append(anciens[k])
    liste.append({"id": anciens[k], "fr": k, "ou": v})
liste.sort(key=lambda x: int(x["id"][1:]))
json.dump(liste, open(f_liste, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
# les nouveaux textes, à traduire (a_traduire.json)
L = {x["id"]: x for x in liste}
json.dump([L[i] for i in nouveaux], open(os.path.join(ICI, "a_traduire.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(len(liste), "textes,", sum(len(x["fr"].split()) for x in liste), "mots ·", len(nouveaux), "nouveaux (", sum(len(L[i]["fr"].split()) for i in nouveaux), "mots) dans a_traduire.json")
print("plus utilisés :", len([x for x in avant if x["fr"] not in textes]))
