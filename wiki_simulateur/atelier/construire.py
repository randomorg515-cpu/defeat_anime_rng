"""Fabrique le site complet dans defeat_anime_rng/site_simulateur/ (à glisser tel quel sur Netlify).

Sources (dans site/) : gabarit.html (en-tête, menu, pied), pages/<page>.html (le contenu de chaque page),
pages/<page>.js (le code de chaque page), commun/ (style + code partagé).
Données : persos.json + roles.json, jeu.json, trad.json (traductions), jeufr.json (textes du jeu en français).

Sortie :
  index.html                 choisit la langue et ouvre <langue>/index.html
  <langue>/<page>.html       une page par outil, texte fixe déjà traduit (fr, en, es, br, pt, de, ru)
  <langue>/textes.js         traductions des textes faits par le code
  fr/jeu_fr.js               textes du jeu traduits en français
  commun/style.css, commun/js/*.js, commun/pages/*.js
  donnees/persos.js, donnees/jeu.js
"""
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ICI, "site")
SORTIE = os.path.normpath(os.path.join(ICI, "..", "..", "site_simulateur"))  # defeat_anime_rng/site_simulateur

LANGUES = ["fr", "en", "es", "br", "pt", "de", "ru"]
ORDRE_TRAD = ["en", "es", "br", "pt", "de", "ru"]  # ordre des traductions dans trad.json
LOCALES = {"fr": "fr-FR", "en": "en-US", "es": "es-ES", "br": "pt-BR", "pt": "pt-PT", "de": "de-DE", "ru": "ru-RU"}

# fichier, source, nom dans le menu (français), titre de la page (français)
PAGES = [
    ("index.html", "index", "Simulateur", "Simulateur de build"),
    ("team.html", "team", "Team", "Créateur de team"),
    ("collection.html", "collection", "Mes persos", "Mes persos"),
    ("units.html", "units", "Persos", "Tous les persos"),
    ("tierlist.html", "tierlist", "Index", "Index du jeu"),
    ("gear.html", "gear", "Objets", "Objets"),
    ("mutations.html", "mutations", "Mutations", "Mutations"),
    ("traits.html", "traits", "Traits", "Traits"),
    ("tree.html", "tree", "Arbre", "Arbre de compétences et prestige"),
    ("prestige.html", "prestige", "Prestiges", "Tous les prestiges"),
]
# pages ajoutées seulement si leur source existe (gameplay, monde…)
for extra in (("gameplay.html", "gameplay", "Gameplay", "Gameplay"), ("world.html", "world", "Monde", "Zones, raids et tours"), ("boutiques.html", "boutiques", "Boutiques", "Boutiques et passes"), ("tiers.html", "tiers", "Tier list", "Tier list par mode"), ("valeurs.html", "valeurs", "Valeurs", "Value list des échanges"), ("news.html", "news", "Nouveautés", "Nouveautés")):
    if os.path.exists(os.path.join(SRC, "pages", extra[1] + ".html")):
        PAGES.append(extra)

# menus déroulants de l'en-tête : (nom du groupe, [(lien, nom), …]) ; un groupe avec un lien à la place de la liste = un lien seul.
# Les noms sont lus par textes_site.py (du début de la liste jusqu au commentaire de fin).
MENU = [
    ("Outils", [("index.html", "Simulateur"), ("team.html", "Créateur de team"), ("collection.html", "Mes persos"), ("valeurs.html", "Value list et trade")]),
    ("Persos", [("units.html", "Tous les persos"), ("tierlist.html", "Index et tier list"), ("tiers.html", "Tier list par mode"), ("traits.html", "Traits"), ("mutations.html", "Mutations")]),
    ("Objets", [("gear.html", "Objets et accessoires"), ("gear.html#caisses", "Caisses et capsules"), ("boutiques.html", "Boutiques et passes")]),
    ("Monde", [("world.html#zones", "Zones"), ("world.html#raids", "Raids"), ("world.html#world-raid", "World Raid"), ("world.html#element-tower", "Element Tower"),
               ("world.html#tour-infinie", "Tour infinie"), ("world.html#defis", "Bounty Board"), ("world.html#quetes", "Quêtes"), ("world.html#codes", "Codes")]),
    ("Progression", [("gameplay.html", "Règles du jeu"), ("tree.html", "Arbre de compétences"), ("prestige.html", "Prestiges")]),
    ("Nouveautés", "news.html"),
]  # fin du menu
CHEVRON = '<svg class="chevron" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>'


def menu_html(fichier):
    """l'en-tête : un bouton par groupe, sa liste de liens en dessous ; la page ouverte est marquée"""
    h = []
    for i, (groupe, liens) in enumerate(MENU):
        if isinstance(liens, str):
            h.append('      <a class="menu-seul" href="%s"%s>%s</a>' % (liens, ' aria-current="page"' if liens == fichier else "", groupe))
            continue
        ici = any(l.split("#")[0] == fichier for l, _ in liens)
        items = "".join('<a href="%s"%s>%s</a>' % (l, ' aria-current="page"' if l == fichier else "", n) for l, n in liens)
        h.append('      <div class="menu-groupe%s"><button type="button" class="menu-btn" aria-expanded="false" aria-controls="menu-%d">%s%s</button>'
                 '<div class="menu-liste" id="menu-%d">%s</div></div>' % (" ici" if ici else "", i, groupe, CHEVRON, i, items))
    return "\n".join(h)


JS_COMMUN = ["1_langue.js", "2_regles.js", "3_calcul.js", "4_interface.js", "5_fiche.js", "6_boosts.js", "7_partage.js", "8_team.js", "8_recherche.js"]
SITE_WEB = "https://defeatanimerngwiki.netlify.app"  # adresse publique (aperçu des liens sur Discord)
LOCALES_OG = {"fr": "fr_FR", "en": "en_US", "es": "es_ES", "br": "pt_BR", "pt": "pt_PT", "de": "de_DE", "ru": "ru_RU"}


def lire(*c):
    return open(os.path.join(*c), encoding="utf-8").read()


def blanc(x):
    return re.sub(r"\s+", " ", str(x)).strip()


# ---------------- données ----------------
persos = json.load(open(os.path.join(ICI, "persos.json"), encoding="utf-8"))
roles = json.load(open(os.path.join(ICI, "roles.json"), encoding="utf-8"))
for p in persos:
    p.update(roles.get(p["n"], {}))
# mutation conseillée selon le mode de jeu (calculée par mutations_conseil.js) : p["mc"] = {mode: {o: "GSH", e: [écarts %], r: raison}}
f_mc = os.path.join(ICI, "mutations_conseil.json")
tier_k = None  # échelle de la note de contrôle par mode, pour le créateur de team (JEU.tierK)
if os.path.exists(f_mc):
    mc = json.load(open(f_mc, encoding="utf-8"))
    tier_k = mc.get("_modes")
    for p in persos:
        if p["n"] in mc:
            p["mc"] = mc[p["n"]]
# ce que dit le texte de chaque perso, résumé (en français) pour la bulle de la tier list
f_eff = os.path.join(ICI, "effets_persos.json")
if os.path.exists(f_eff):
    nt = {e["n"]: e.get("notes", "") for e in json.load(open(f_eff, encoding="utf-8"))}
    for p in persos:
        if nt.get(p["n"]):
            p["nt"] = re.sub(r"\s*\(corrigé : [^)]*\)", "", nt[p["n"]]).strip()
# images des persos (couvertures des cartes du Trello officiel, faites par images_trello.py) : p["im"] = nom du fichier
DOSSIER_IMAGES = os.path.join(SRC, "commun", "persos")
f_images = os.path.join(ICI, "images.json")
images = json.load(open(f_images, encoding="utf-8")) if os.path.exists(f_images) else {}
for p in persos:
    if p["n"] in images and os.path.exists(os.path.join(DOSSIER_IMAGES, images[p["n"]] + ".webp")):
        p["im"] = images[p["n"]]
jeu = json.load(open(os.path.join(ICI, "jeu.json"), encoding="utf-8"))
if tier_k:
    jeu["tierK"] = tier_k
# images des objets, accessoires, épées, zones et raids (faites par images_objets.py) : JEU.imgObj = {nom: fichier}
DOSSIER_OBJETS = os.path.join(SRC, "commun", "objets")
f_img_obj = os.path.join(ICI, "images_objets.json")
img_obj = json.load(open(f_img_obj, encoding="utf-8")) if os.path.exists(f_img_obj) else {}
jeu["imgObj"] = {n: f for n, f in img_obj.items() if os.path.exists(os.path.join(DOSSIER_OBJETS, f + ".webp"))}
f_monde = os.path.join(ICI, "monde.json")
if os.path.exists(f_monde):
    jeu.update(json.load(open(f_monde, encoding="utf-8")))
# value list de la communauté : cartes reliées aux persos + copie des valeurs (fait par valeurs_liste.py)
# boutiques, passes, Atomizer, Tour infinie par étage, caisses, wishlist (faits par donnees_boutiques.py)
f_boutiques = os.path.join(ICI, "boutiques.json")
if os.path.exists(f_boutiques):
    jeu["boutiques"] = json.load(open(f_boutiques, encoding="utf-8"))
f_valeurs = os.path.join(ICI, "valeurs.json")
if os.path.exists(f_valeurs):
    jeu.update(json.load(open(f_valeurs, encoding="utf-8")))
TRAD = json.load(open(os.path.join(ICI, "trad.json"), encoding="utf-8"))
JEUFR = json.load(open(os.path.join(ICI, "jeufr.json"), encoding="utf-8"))


def traduire(texte, langue):
    """même règle que T() dans la page : texte français (espaces ramenés à un) -> traduction"""
    if langue == "fr":
        return texte
    t = TRAD.get(blanc(texte))
    return t[ORDRE_TRAD.index(langue)] if t else texte


# ---------------- texte fixe des pages : traduit une fois pour toutes ----------------
BALISE = re.compile(r"(<[^>]+>)")
ATTRS = re.compile(r'\b(placeholder|aria-label|title|content)="([^"]*)"')
manquants = {}


def traduire_html(h, langue, ou):
    morceaux = BALISE.split(h)
    dans = None  # script / style : pas traduit
    for i, m in enumerate(morceaux):
        if i % 2 == 1:  # une balise
            nom = re.match(r"</?\s*([a-zA-Z0-9]+)", m)
            nom = nom.group(1).lower() if nom else ""
            if nom in ("script", "style"):
                dans = None if m.startswith("</") else nom
            if langue != "fr" and not m.startswith("</"):
                def attr(x):
                    k, v = x.group(1), x.group(2)
                    if k == "content" and 'name="description"' not in m and 'property="og:description"' not in m:
                        return x.group(0)
                    brut = html.unescape(v)
                    if not re.search(r"[A-Za-zÀ-ÿ]", brut):
                        return x.group(0)
                    t = traduire(brut, langue)
                    if t == brut and blanc(brut) not in TRAD and brut != "@@TITRE@@":  # @@TITRE@@ : marque interne
                        manquants.setdefault(blanc(brut), ou)
                    return '%s="%s"' % (k, html.escape(t, quote=True))
                morceaux[i] = ATTRS.sub(attr, m)
            continue
        if dans or langue == "fr":
            continue
        if not re.search(r"[A-Za-zÀ-ÿ]", m):
            # nombres seuls (« 10 % », « ×1,75 ») : écrits comme dans la langue de la page
            if langue in ("en", "br", "pt"):
                m = re.sub(r"(\d) %", r"\1%", m)
            if langue == "en":
                m = re.sub(r"(\d),(\d)", r"\1.\2", m)
            morceaux[i] = m
            continue
        brut = html.unescape(m)
        g = re.match(r"^(\s*)([\s\S]*?)(\s*)$", brut)
        t = traduire(g.group(2), langue)
        if t == g.group(2) and blanc(g.group(2)) not in TRAD:
            manquants.setdefault(blanc(g.group(2)), ou)
        avant = g.group(1)
        if t[:1] in ":;,.!?)" and t != g.group(2):
            avant = ""  # « <b>mot</b> : suite » -> « word: next » (pas d'espace français avant la ponctuation)
        morceaux[i] = avant + html.escape(t, quote=False) + g.group(3)
    return "".join(morceaux)


# ---------------- écriture ----------------
def ecrire(chemin, texte):
    f = os.path.join(SORTIE, chemin)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8", newline="\n").write(texte)


def js_donnees(nom, valeur):
    return "window.%s = %s;\n" % (nom, json.dumps(valeur, ensure_ascii=False, separators=(",", ":")))


# on repart d'un dossier propre (seulement ce que ce script fabrique)
if os.path.isdir(SORTIE):
    for x in os.listdir(SORTIE):
        c = os.path.join(SORTIE, x)
        shutil.rmtree(c) if os.path.isdir(c) else os.remove(c)

ecrire("donnees/persos.js", "/* les persos : stats du jeu, capacités, conseils, rôles */\n" + js_donnees("DONNEES_PERSOS", persos))
ecrire("donnees/jeu.js", "/* données du jeu : arbre, prestiges, familles, zones, raids, objets… */\n" + js_donnees("DONNEES_JEU", jeu))
ecrire("commun/style.css", lire(SRC, "commun", "style.css"))
# images : aperçu des liens (Discord, réseaux) et icônes de l'appli (écran d'accueil du téléphone)
for img in sorted(os.listdir(os.path.join(SRC, "commun"))):
    if img.endswith(".png"):
        os.makedirs(os.path.join(SORTIE, "commun"), exist_ok=True)
        shutil.copyfile(os.path.join(SRC, "commun", img), os.path.join(SORTIE, "commun", img))
# images des persos (seulement celles qui servent)
for p in persos:
    if p.get("im"):
        os.makedirs(os.path.join(SORTIE, "commun", "persos"), exist_ok=True)
        shutil.copyfile(os.path.join(DOSSIER_IMAGES, p["im"] + ".webp"), os.path.join(SORTIE, "commun", "persos", p["im"] + ".webp"))
for f in sorted(set(jeu["imgObj"].values())):
    os.makedirs(os.path.join(SORTIE, "commun", "objets"), exist_ok=True)
    shutil.copyfile(os.path.join(DOSSIER_OBJETS, f + ".webp"), os.path.join(SORTIE, "commun", "objets", f + ".webp"))
# appli installable : manifeste (nom, icônes, couleurs)
ecrire("manifest.webmanifest", json.dumps({
    "name": "Defeat Anime RNG · Simulator & wiki",
    "short_name": "DA RNG Wiki",
    "description": "Build simulator, team builder and wiki for Defeat Anime RNG (fan site, unofficial).",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "background_color": "#0e1020",
    "theme_color": "#b45309",
    "icons": [
        {"src": "commun/icone-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "commun/icone-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "commun/icone-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, ensure_ascii=False, indent=1) + "\n")
for f in JS_COMMUN + ["9_demarrage.js"]:
    ecrire("commun/js/" + f, lire(SRC, "commun", "js", f))
for _, src, _, _ in PAGES:
    ecrire("commun/pages/" + src + ".js", lire(SRC, "pages", src + ".js"))
ecrire("fr/jeu_fr.js", "/* textes du jeu (anglais) traduits en français, ligne par ligne */\n" + js_donnees("JEU_FR", JEUFR))
for l in LANGUES[1:]:
    i = ORDRE_TRAD.index(l)
    d = {fr: v[i] for fr, v in TRAD.items() if v[i] != fr}
    ecrire(l + "/textes.js", "/* traductions des textes faits par le code (texte français -> traduction) */\n" + js_donnees("TRAD", d))

dans_menu = {l.split("#")[0] for _, liens in MENU for l, _ in ([(liens, "")] if isinstance(liens, str) else liens)}
assert dans_menu == {f for f, _, _, _ in PAGES}, ("pages pas dans le menu", {f for f, _, _, _ in PAGES} ^ dans_menu)
gabarit = lire(SRC, "gabarit.html")
for l in LANGUES:
    for fichier, src, menu, titre in PAGES:
        nav = menu_html(fichier)
        autres = "\n".join('<link rel="alternate" hreflang="%s" href="../%s/%s">' % (LOCALES[x], x, fichier) for x in LANGUES)
        scripts = ['<script src="../donnees/persos.js"></script>', '<script src="../donnees/jeu.js"></script>']
        scripts.append('<script src="jeu_fr.js"></script>' if l == "fr" else '<script src="textes.js"></script>')
        scripts += ['<script src="../commun/js/%s"></script>' % f for f in JS_COMMUN]
        scripts.append('<script src="../commun/pages/%s.js"></script>' % src)
        scripts.append('<script src="../commun/js/9_demarrage.js"></script>')
        page = gabarit.replace("{{PAGE}}", lire(SRC, "pages", src + ".html").rstrip("\n"))
        page = page.replace("{{NAV}}", nav).replace("{{AUTRES_LANGUES}}", autres).replace("{{SCRIPTS}}", "\n".join(scripts))
        page = page.replace("{{LOCALE}}", LOCALES[l]).replace("{{LANGUE}}", l).replace("{{FICHIER}}", fichier)
        page = page.replace("{{LOCALE_OG}}", LOCALES_OG[l]).replace("{{SITE}}", SITE_WEB)
        page = page.replace("{{TITRE}}", html.escape(traduire(titre, l) + " · " + traduire("Simulateur Defeat Anime RNG", l)))
        titre_fait = html.escape(traduire(titre, l) + " · " + traduire("Simulateur Defeat Anime RNG", l))
        page = traduire_html(page.replace(titre_fait, "@@TITRE@@"), l, src).replace("@@TITRE@@", titre_fait)  # titre déjà traduit
        ecrire(l + "/" + fichier, page)

# page d'accueil : ouvre la langue du navigateur (ou celle choisie avant) ; les anciens liens #team… marchent encore
ANCIENS = {"simulateur": "index.html", "team": "team.html", "persos": "units.html", "index": "tierlist.html", "objets": "gear.html",
           "mutations": "mutations.html", "traits": "traits.html", "arbre": "tree.html", "prestiges": "prestige.html"}
liens = "\n".join('    <li><a href="%s/index.html" lang="%s">%s</a></li>' % (l, LOCALES[l], n) for l, n in (
    ("fr", "Français"), ("en", "English"), ("es", "Español"), ("br", "Português (Brasil)"), ("pt", "Português (Portugal)"), ("de", "Deutsch"), ("ru", "Русский")))
accueil = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Defeat Anime RNG · Simulator & wiki</title>
<meta name="description" content="Build simulator, team builder and wiki for Defeat Anime RNG (fan site, unofficial).">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Defeat Anime RNG">
<meta property="og:title" content="Defeat Anime RNG · Simulator &amp; wiki">
<meta property="og:description" content="Build simulator, team builder and wiki for Defeat Anime RNG (fan site, unofficial).">
<meta property="og:url" content="%s/">
<meta property="og:image" content="%s/commun/apercu.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#b45309">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="commun/icone-192.png">
<link rel="apple-touch-icon" href="commun/icone-180.png">
<style>
:root { --bg: #f6f7fb; --texte: #1b1e2b; --lien: #5b4bd6; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bg: #0f1220; --texte: #e8eaf4; --lien: #a99bff; } }
:root[data-theme="dark"] { --bg: #0f1220; --texte: #e8eaf4; --lien: #a99bff; }
body { margin: 0; padding: 40px 16px; background: var(--bg); color: var(--texte); font: 16px/1.5 system-ui, sans-serif; }
a { color: var(--lien); } ul { padding-left: 20px; }
</style>
<script>
(function () {
  var L = ["fr", "en", "es", "br", "pt", "de", "ru"];
  var ANCIENS = %s;
  function v(l) { l = String(l || "").slice(0, 2).toLowerCase(); return L.indexOf(l) >= 0 ? l : ""; }
  var l = v((location.search.match(/[?&]lang=([a-zA-Z]{2})/) || [])[1]);
  if (!l) { try { l = v(localStorage.getItem("dar-langue")); } catch (e) { /* stockage bloqué */ } }
  if (!l) {
    var n = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    for (var i = 0; i < n.length && !l; i++) { var t = String(n[i] || "").toLowerCase(); l = /^pt-br/.test(t) ? "br" : /^pt/.test(t) ? "pt" : v(t); }
  }
  var h = (location.hash || "").replace("#", "");
  location.replace((l || "en") + "/" + (ANCIENS[h] || "index.html"));
})();
</script>
</head>
<body>
  <h1>Defeat Anime RNG</h1>
  <ul>
%s
  </ul>
  <p>Fan site, unofficial.</p>
</body>
</html>
""" % (SITE_WEB, SITE_WEB, json.dumps(ANCIENS), liens)
ecrire("index.html", accueil)

# site sans internet : sw.js garde dès l'installation le code, le style, les données et les icônes.
# Sa version change dès qu'un fichier du site change : l'ancien cache est alors jeté.
empreinte = hashlib.sha1()
base_sw = ["./", "index.html", "manifest.webmanifest"]
for racine, _, fichiers in sorted(os.walk(SORTIE)):
    for f in sorted(fichiers):
        chemin = os.path.join(racine, f)
        rel = os.path.relpath(chemin, SORTIE).replace(os.sep, "/")
        empreinte.update(rel.encode("utf-8"))
        empreinte.update(open(chemin, "rb").read())
        # les images des persos (~3,6 Mo) ne sont pas gardées d'avance : seulement quand une page les affiche
        if rel.startswith(("commun/", "donnees/")) and rel != "commun/apercu.png" and not rel.startswith(("commun/persos/", "commun/objets/")):
            base_sw.append(rel)
sw = lire(SRC, "sw.js").replace("{{VERSION}}", empreinte.hexdigest()[:12]).replace("{{FICHIERS}}", json.dumps(base_sw))
ecrire("sw.js", sw)

# vérifications : chaque fichier JS se lit (avec Node.js), pas de texte oublié dans les traductions
if shutil.which("node") is None:
    print("Node.js n'est pas installé : vérification des fichiers JS sautée (le site est quand même écrit).")
else:
    for racine, _, fichiers in os.walk(SORTIE):
        for f in fichiers:
            if f.endswith(".js"):
                r = subprocess.run(["node", "--check", os.path.join(racine, f)], capture_output=True, text=True)
                if r.returncode:
                    print("ERREUR JS", f, r.stderr[:500])
n = sum(len(fs) for _, _, fs in os.walk(SORTIE))
taille = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(SORTIE) for f in fs)
print("site écrit :", SORTIE, "·", n, "fichiers ·", taille // 1024, "Ko")
if manquants:
    print(len(manquants), "texte(s) fixe(s) pas traduit(s), par exemple :")
    for k, v in list(manquants.items())[:15]:
        print("  [%s] %s" % (v, k[:100]))
