"""Télécharge l'image de couverture de la carte Trello de chaque perso (le Trello officiel du jeu est public).

Sortie : site/commun/persos/<nom-simple>.webp + images.json ({nom du perso: nom-simple}).
Un perso sans carte Trello (ou sans image) reste sans image : la liste s'affiche à la fin.
Une image déjà là n'est pas retéléchargée (option --refaire pour tout reprendre).
Les images d'autres sources (captures envoyées à la main) : les poser dans site/commun/persos/ avec le même
nom simple (voir nom_simple), puis relancer ce script : il les ajoute à images.json.

python -I images_trello.py [--refaire]
"""
import json
import os
import re
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
DOSSIER = os.path.join(ICI, "site", "commun", "persos")
REFAIRE = "--refaire" in sys.argv
ENTETES = {"User-Agent": "Mozilla/5.0 (fan wiki image fetch)"}
# persos sans champ « t » dans persos.json, mais qui ont une carte sur le tableau (trouvées par leur nom, 2 décembre 2026).
# Seulement pour l'image : on ne touche pas à « t » (il sert aussi à « (tier list) » dans la fiche).
CARTES_EN_PLUS = {
    # Update 16
    "Darling": "9JfbuDp7", "Asumi": "yapP7u2P", "Simo (Spiral)": "ndMH5blE", "Simo": "Ru9xBUko", "Mia": "Ciqo5OmQ",
    "4A": "yO0OzpQh", "Blaze": "MvkkeSzz", "Boar": "L476cHss", "Daniel": "tj7fLmdN", "Insect": "KEF4YElL",
    "Love": "2R7V5kvt", "Phantom": "uQbZgZuc", "Snake": "cs5YUfaU", "Sound": "XhxCaWSP", "Thunder": "2s0JrwRH",
    "Tonjira": "GrAkAX4w", "Tonjira (Sun)": "dxbKHqn4", "Tonjira (Water)": "GlxiBZ4l", "Uhato": "kRPPoxqc",
    "Vincent": "kMVULg6t", "Wind": "sM8hH6Nd",
}


def nom_simple(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")


def lire_url(url):
    req = urllib.request.Request(url, headers=ENTETES)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


os.makedirs(DOSSIER, exist_ok=True)
persos = json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))
images, manquants, a_verifier = {}, [], []
deja = set()
for p in persos:
    n, simple = p["n"], nom_simple(p["n"])
    assert simple not in deja, "deux persos avec le même nom simple : " + simple
    deja.add(simple)
    fichier = os.path.join(DOSSIER, simple + ".webp")
    if os.path.exists(fichier) and not REFAIRE:
        images[n] = simple
        continue
    id_carte = p.get("t") or CARTES_EN_PLUS.get(n)
    if not id_carte:
        manquants.append((n, "pas de carte Trello"))
        continue
    try:
        carte = json.loads(lire_url("https://trello.com/c/%s.json" % id_carte))
    except Exception as e:  # carte supprimée, réseau…
        manquants.append((n, "carte illisible (%s)" % e))
        continue
    tailles = ((carte.get("cover") or {}).get("scaled") or [])
    if not tailles:
        manquants.append((n, "carte sans image"))
        continue
    grande = max(tailles, key=lambda s: (s.get("width") or 0) * (s.get("height") or 0))
    if n.lower() not in (carte.get("name") or "").lower():
        a_verifier.append((n, carte.get("name")))
    data = lire_url(grande["url"])
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        manquants.append((n, "image pas en WebP"))
        continue
    open(fichier, "wb").write(data)
    images[n] = simple
    print("ok", n, "%dx%d" % (grande.get("width") or 0, grande.get("height") or 0), len(data) // 1024, "Ko")
    time.sleep(0.25)

# formes temporaires sans carte : l'image de leur forme normale (choix du 2 décembre 2026).
# Une vraie image posée à la main (ex. snake-marked.webp) passe avant.
IMAGE_DE_BASE = {"Simo (Mecha)": "Simo", "Snake (Marked)": "Snake", "Wind (Marked)": "Wind", "Tonjira (Marked)": "Tonjira (Sun)"}
for forme, base in IMAGE_DE_BASE.items():
    if forme not in images and base in images:
        images[forme] = images[base]
        manquants = [m for m in manquants if m[0] != forme]
        print("image de base", forme, "<-", base)

json.dump(images, open(os.path.join(ICI, "images.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
print("\n%d persos avec image, %d sans." % (len(images), len(manquants)))
for n, pourquoi in manquants:
    print("  SANS IMAGE :", n, "->", pourquoi, "(fichier attendu : %s.webp)" % nom_simple(n))
for n, nom_carte in a_verifier:
    print("  NOM DE CARTE DIFFÉRENT :", n, "<-", nom_carte)
