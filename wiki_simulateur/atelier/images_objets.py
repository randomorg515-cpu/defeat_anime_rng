"""Images des objets, accessoires, épées, zones et raids : couvertures des cartes du Trello officiel (public).

On lit la liste des cartes du tableau, on garde celles dont le nom correspond à un nom du site, et on télécharge
leur couverture dans site/commun/objets/<nom-simple>.webp. La liste va dans images_objets.json ({nom du site: nom-simple}).
À la fin : les noms du site sans image (pour les chercher à la main).

python -I images_objets.py [--refaire]
"""
import json
import os
import re
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(ICI, "site", "commun", "objets")
REFAIRE = "--refaire" in sys.argv
ENTETES = {"User-Agent": "Mozilla/5.0 (fan wiki image fetch)"}
TABLEAU = "6a99faf336e0e1b47865a347"
# listes du tableau qui ont des objets, accessoires, épées, zones ou raids
LISTES = ["Materials & Items", "Accessories", "Weapons", "Zones", "Raids and Misc Raids", "Gamepasses & Consumables"]
# nom du site -> nom de la carte (quand ils ne sont pas pareils)
ALIAS = {
    "VIP Pass": "VIP", "Auto Roll Pass": "Autoroll",
}


def nom_simple(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def cle(n):
    return re.sub(r"[^a-z0-9+]+", "", n.lower())


def nom_carte(n):
    n = n.split("|")[0]
    n = re.sub(r"\s*-\s*Zone\s*\d+\s*$", "", n)
    n = re.sub(r"\s*\[[^\]]*\]\s*$", "", n)
    return n.strip()


def lire_url(url):
    req = urllib.request.Request(url, headers=ENTETES)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def lire_json(url):
    return json.loads(lire_url(url))


# ---- les noms du site ----
jeu = json.load(open(os.path.join(ICI, "jeu.json"), encoding="utf-8"))
jeu.update(json.load(open(os.path.join(ICI, "monde.json"), encoding="utf-8")))
regles = open(os.path.join(ICI, "site", "commun", "js", "2_regles.js"), encoding="utf-8").read()
noms = {}  # nom -> groupe
for o in jeu.get("objets", []):
    noms[o["n"]] = "objet"
for r in jeu.get("craft", []):
    noms.setdefault(r["n"], "accessoire")
for h, b in re.findall(r'haut: "([^"]+)", bas: "([^"]+)"', regles):
    noms.setdefault(h, "accessoire"); noms.setdefault(b, "accessoire")
bloc_sp = regles[regles.index("SPECIAUX"):]
for n in re.findall(r'nom: "([^"]+)"', bloc_sp[:6000]):
    noms.setdefault(n, "accessoire")
bloc_ep = regles[regles.index("var EPEES"):]
bloc_ep = bloc_ep[:bloc_ep.index("];")]
for n in re.findall(r'^\s*\["([^"]+)"', bloc_ep, re.M):
    noms.setdefault(n, "épée")
for z in jeu.get("zones", []):
    noms[z["n"]] = "zone"
for r in jeu.get("raids", []):
    noms[r["n"]] = "raid"

# ---- les cartes du tableau ----
listes = {l["id"]: l["name"] for l in lire_json("https://trello.com/1/boards/%s/lists?fields=name" % TABLEAU)}
cartes = lire_json("https://trello.com/1/boards/%s/cards?fields=name,shortLink,idList,closed&filter=open" % TABLEAU)
par_cle = {}
for c in cartes:
    if listes.get(c["idList"]) not in LISTES:
        continue
    k = cle(nom_carte(c["name"]))
    par_cle.setdefault(k, c)


def trouver(n):
    essais = [ALIAS.get(n, n), n, re.sub(r"\s+Pass$", "", n), n + " Raid"]
    for e in essais:
        if cle(e) in par_cle:
            return par_cle[cle(e)]
    return None


os.makedirs(DOSSIER, exist_ok=True)
images, sans = {}, []
for n, groupe in sorted(noms.items(), key=lambda x: (x[1], x[0])):
    simple = nom_simple(n)
    fichier = os.path.join(DOSSIER, simple + ".webp")
    if os.path.exists(fichier) and not REFAIRE:
        images[n] = simple
        continue
    c = trouver(n)
    if not c:
        sans.append((groupe, n))
        continue
    carte = lire_json("https://trello.com/c/%s.json" % c["shortLink"])
    tailles = ((carte.get("cover") or {}).get("scaled") or [])
    if not tailles:
        sans.append((groupe, n + " (carte sans image)"))
        continue
    # la plus grande qui ne dépasse pas ~450 px de large (sinon la plus petite)
    petites = [s for s in tailles if (s.get("width") or 0) <= 450]
    s = max(petites, key=lambda s: s.get("width") or 0) if petites else min(tailles, key=lambda s: s.get("width") or 0)
    data = lire_url(s["url"])
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        sans.append((groupe, n + " (pas en WebP)"))
        continue
    open(fichier, "wb").write(data)
    images[n] = simple
    print("ok", groupe, n, "<-", c["name"].strip()[:40], "%sx%s" % (s.get("width"), s.get("height")), len(data) // 1024, "Ko")
    time.sleep(0.25)

json.dump(images, open(os.path.join(ICI, "images_objets.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
print("\n%d noms avec image, %d sans." % (len(images), len(sans)))
for g, n in sans:
    print("  SANS IMAGE :", g, "·", n)
