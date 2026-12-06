# Le site du simulateur : où est quoi

## Le site prêt à mettre en ligne : `defeat_anime_rng/site_simulateur/`
Netlify publie ce dossier depuis la branche `en-ligne` du dépôt GitHub (voir `README.md` à la racine du dépôt). Il est
fabriqué par `construire.py` : ne le modifie pas à la main (il est refait à chaque fois), modifie plutôt les fichiers de
`site/` ci-dessous.

```
site_simulateur/
  index.html            choisit la langue du visiteur et ouvre son dossier
  fr/ en/ es/ br/ pt/ de/ ru/   un dossier par langue, avec une page par outil :
      index.html        Simulateur (calculateur de build)
      team.html         Créateur de team
      units.html        Tous les persos
      tierlist.html     Index : tier list, raretés, évolutions, familles de synergies
      gear.html         Objets : stats, sets, accessoires spéciaux, épées, matériaux, craft
      mutations.html  traits.html  tree.html (arbre)  prestige.html
      gameplay.html     Règles du jeu (crits, recharge, éléments, effets, CC lockout, météo…)
      world.html        Zones, raids, World Raid, Element Tower, défis, quêtes, codes
      collection.html   Mes persos (+ « Quoi améliorer en premier ? ») · news.html : Nouveautés
      textes.js         traductions des textes faits par le code (fr : jeu_fr.js = textes du jeu en français)
  commun/style.css      le style de tout le site
  commun/js/            le code partagé par toutes les pages
  commun/pages/         le code de chaque page (même nom que la page)
  donnees/persos.js     les persos ; donnees/jeu.js : arbre, prestiges, zones, raids, objets…
  manifest.webmanifest  + commun/icone-*.png : le site s'installe sur l'écran d'accueil d'un téléphone
  sw.js                 le site s'ouvre sans internet (réseau d'abord, sinon le cache) ; sa version change à chaque construction
```

## Les sources : `atelier/site/`
- `gabarit.html` : ce qui est pareil sur toutes les pages (en-tête, menu, pied de page).
- `pages/<page>.html` : le contenu d'une page ; `pages/<page>.js` : son code.
- `commun/style.css`, `commun/js/1_langue.js` … `9_demarrage.js` : style et code partagés.
  1 langue (T(), pluriels) · 2 règles du jeu (mutations, traits, sets, épées…) · 3 calcul du DPS · 4 affichage ·
  5 fiche d'un perso · 6 boosts en combat · 7 liens de partage · 8_team (calcul des teams, team conseillée, jauge de
  contrôle : sert au créateur de team et à « Mes persos ») · 8_recherche (recherche en haut de chaque page) ·
  9 démarrage (menu des langues, appli installable, puis `rendreCettePage()` de la page).
- `sw.js` : modèle du service worker (construire.py remplit la version et la liste des fichiers).
- `icone_source.html` : le dessin des icônes (photographié avec Edge sans fenêtre, comme l'image d'aperçu).

## Refaire le site (dans `atelier/`, avec `python -I`)
1. Données du jeu : `stats_officielles.py` (persos), `roles.py`, `donnees_jeu.py` (arbre, prestiges),
   `donnees_monde.py` (zones, raids, objets, gameplay).
2. Textes : `textes_site.py` (liste tous les textes français, les nouveaux vont dans `a_traduire.json`),
   traduire dans `trad_<langue>.json` (consignes : `consignes_traduction*.md`), vérifier avec `verifier_trad.py <langue>`,
   puis `fusion_trad.py`. Textes du jeu en français : `jeu_fr_outils.py extraire | verifier 3 | fusion`.
3. `construire.py` : fabrique `site_simulateur/` (et vérifie chaque fichier JS).
4. Tester : `python -I -m http.server 8765` dans `site_simulateur`, puis http://localhost:8765/fr/…
   Certains navigateurs intégrés refusent les service workers : pour le mode sans internet, lancer
   `node tester_hors_ligne.mjs` (Edge sans fenêtre : ouvre le site, coupe le serveur, rouvre les pages).

Ajouter une page : `site/pages/<nom>.html` + `site/pages/<nom>.js` (avec une fonction `rendreCettePage()`), puis
l'ajouter à la liste `PAGES` de `construire.py`.
