# Wiki et simulateur Defeat Anime RNG

Le site : **https://defeatanimerngwiki.netlify.app** (7 langues : fr, en, es, br, pt, de, ru).

## Ce qu'il y a dans ce dépôt

| Dossier | Ce que c'est |
|---|---|
| `site_simulateur/` | Le site prêt à être en ligne. Netlify le publie tel quel. **Ne le modifie pas à la main** : il est refait à chaque construction. |
| `wiki_simulateur/atelier/` | Les sources du site et les outils. Le plan détaillé est dans `wiki_simulateur/atelier/LISEZMOI.md`. |
| `wiki_simulateur/atelier/site/` | Ce qu'on modifie le plus souvent : les pages (`pages/<page>.html` et `.js`), le style et le code partagé (`commun/`). |
| `wiki_simulateur/atelier/trad_<langue>.json` | Les traductions. |

⚠️ **Ce dépôt est public** : n'y mets jamais de mot de passe, de clé, d'adresse e-mail ni d'information perso.

---

## 1. Mise en place (une seule fois)

### Le propriétaire du site, en premier

Il ne clone pas : son dossier `defeat_anime_rng` est déjà le dépôt.

1. Il installe les outils et règle l'anonymat (parties 2 et 3 plus bas).
2. **Mettre le dépôt sur GitHub** : dans GitHub Desktop, *File → Add local repository…* → le dossier `defeat_anime_rng`.
   Puis *Publish repository* : donne un nom, *Organization* : **None**, **décoche « Keep this code private »**
   (le plan gratuit de Netlify ne publie les changements d'un ami que depuis un dépôt public), puis *Publish repository*.
3. **Envoyer aussi la branche `en-ligne`** : *Current branch* → `en-ligne` → *Publish branch*. Si GitHub Desktop
   propose *Create Pull Request* ou *Preview Pull Request*, ignore : on n'utilise pas les pull requests.
   Puis reviens sur `main`.
4. **Inviter l'ami** : sur github.com, dans le dépôt, *Settings* → rubrique *Access* → *Collaborators* → *Add people*
   → son nom d'utilisateur GitHub (GitHub peut redemander ton mot de passe ou ton code).
5. **Relier Netlify au dépôt** (le projet garde son adresse et son historique) : sur app.netlify.com, page *Projects*,
   ouvre le projet (Netlify dit maintenant « Project » au lieu de « Site »), puis
   *Project configuration → Developer settings → Continuous deployment → Repository → Link repository* → *GitHub*.
   (Si tu ne vois pas *Developer settings*, cherche *Build & deploy*, l'ancien nom.)
   - GitHub demande d'installer l'application Netlify : choisis **Only select repositories** → ce dépôt.
   - Branche à publier : **`en-ligne`** ; *Base directory* : vide ; *Build command* : **vide** ;
     *Publish directory* : **`site_simulateur`**.
   - Ensuite, même page, *Branches and deploy contexts* → *Configure* : vérifie *Production branch* = **`en-ligne`**,
     mets *Branch deploys* = **None**, désactive les *Deploy Previews*, puis *Save*.
     (Ça ne coûte pas de crédits, mais sinon `main` pourrait être mise en ligne à une autre adresse publique.)
   - La première liaison met en ligne la version de `en-ligne` (une mise en ligne, 15 crédits).
   - Vérifie aussi, page *Usage & billing*, que ton plan est le « Free » à crédits. Si ton compte Netlify date d'avant
     le 4 septembre 2025 et que tu n'as jamais changé de plan, c'est un ancien plan (*Legacy*) avec d'autres règles.
6. Ensuite, on ne glisse plus le dossier dans Netlify : on publie avec la branche `en-ligne` (partie 6).

### L'ami, ensuite

1. Il installe les outils et règle l'anonymat (parties 2 et 3).
2. Il accepte l'invitation (e-mail de GitHub, ou https://github.com/notifications).
3. Dans GitHub Desktop : *File → Clone repository…* → onglet *GitHub.com* → choisis ce dépôt → *Local path* :
   un dossier sur son PC → *Clone*.

## 2. Les outils à installer

1. **GitHub Desktop** : https://desktop.github.com
2. **Python 3** : installe le « Python install manager » depuis le Microsoft Store ou https://www.python.org/downloads/
   (si tu prends l'ancien installateur `.exe`, coche « Add python.exe to PATH »).
   Pour vérifier : ouvre un terminal et tape `python --version`, un numéro doit s'afficher.
   Si le Microsoft Store s'ouvre ou si `python` est introuvable, essaie `py --version` : si ça marche, écris `py`
   à la place de `python` dans ce guide (mais `node verifier_pages.mjs` a besoin de `python`).
3. **Node.js**, version LTS (https://nodejs.org) : **obligatoire**. `construire.py` s'en sert pour vérifier le code,
   et les tests automatiques aussi, avec Microsoft Edge (déjà sur Windows).
4. Un éditeur de texte, par exemple **VS Code** : https://code.visualstudio.com

**Ouvrir un terminal dans un dossier** : ouvre le dossier dans l'Explorateur Windows, clique dans la barre d'adresse,
tape `cmd` puis Entrée. Une fenêtre noire s'ouvre directement dans ce dossier.

## 3. Rester anonyme (avant ton premier enregistrement)

Ton nom et ton e-mail sont visibles par tout le monde dans l'historique du dépôt. Alors :
- sur github.com : photo de profil → *Settings* → *Emails* → coche **« Keep my email addresses private »**
  et **« Block command line pushes that expose my email »** ;
- puis dans GitHub Desktop : *File → Options → Accounts* pour te connecter, puis *File → Options → Git* :
  dans *Email*, choisis l'adresse qui finit par `@users.noreply.github.com`, et dans *Name* mets ton **pseudo**
  (pas ton vrai nom).

---

## 4. Travailler sur le site (à chaque fois)

1. **Récupère d'abord les changements de l'autre** : dans GitHub Desktop, *Fetch origin* ; si le bouton devient
   *Pull origin*, clique dessus.
2. Vérifie que tu es sur la branche **`main`** (en haut : *Current branch*).
3. Modifie les sources dans `wiki_simulateur/atelier/` (surtout `site/` et les `trad_<langue>.json`).
   **Si tu as changé des textes ou des traductions**, lance d'abord, dans l'atelier :
   ```
   python -I textes_site.py
   python -I verifier_trad.py en
   python -I fusion_trad.py
   ```
   (`textes_site.py` : seulement si tu as changé des textes en français. `verifier_trad.py` : une fois par langue
   modifiée, en, es, br, pt, de ou ru.) Sans `fusion_trad.py`, tes traductions n'arrivent pas sur le site.
   `fusion_trad.py` refuse de tourner s'il manque un texte dans une des 6 langues : complète d'abord.
   Détails dans `LISEZMOI.md`.
4. **Reconstruis le site** : ouvre un terminal dans `wiki_simulateur/atelier/` et lance
   ```
   python -I construire.py
   ```
5. **Teste sur ton PC** : ouvre un terminal dans `site_simulateur/` et lance
   ```
   python -I -m http.server 8765 --bind 127.0.0.1
   ```
   puis va sur http://127.0.0.1:8765/fr/ (Ctrl+C dans le terminal pour arrêter).
   Pour tester toutes les pages dans toutes les langues d'un coup : `node verifier_pages.mjs` dans l'atelier
   (il faut Node 22 ou plus, Edge et la commande `python`).
6. **Enregistre** : dans GitHub Desktop, regarde la liste des fichiers à gauche (décoche ce qui n'a rien à faire là :
   le dépôt est public). Écris un petit résumé dans *Summary* en bas à gauche, clique le bouton bleu
   *Commit … to main* (par exemple « Commit 3 files to main »), puis *Push origin*.
   Enregistre toujours les sources **et** le dossier `site_simulateur/` reconstruit.

Travailler sur `main` ne coûte rien et ne change pas le site en ligne.

## 5. Pour ne pas se marcher dessus

- Dites-vous sur quoi chacun travaille (quelle page, quelle langue).
- Récupérez les changements de l'autre avant de commencer, envoyez les vôtres souvent.
- Si GitHub Desktop affiche **« Resolve conflicts before Merge »** (vous avez changé le même fichier) :
  1. Pour chaque fichier de `site_simulateur/` : clique la flèche à côté du fichier →
     *Use the modified file from …* (n'importe lequel : ce dossier sera refait).
  2. Pour chaque fichier des sources : *Open in Visual Studio Code*, garde le bon texte, efface les lignes
     `<<<<<<<`, `=======` et `>>>>>>>`, puis enregistre le fichier.
  3. Clique *Continue merge*.
  4. Relance `python -I construire.py`, puis enregistre (*Commit … to main*, *Push origin*).
  En cas de doute, *Abort merge* annule tout : demande de l'aide à l'autre.
- Si GitHub Desktop affiche **« New Commits on Remote »** quand tu fais *Push* : clique *Fetch*,
  puis *Pull origin*, puis *Push origin*.

## 6. Mettre le site en ligne

Netlify publie **seulement la branche `en-ligne`**. Pour publier ce qui est sur `main` :

1. Sur `main` : relance `python -I construire.py`, puis enregistre tout (*Commit … to main*, puis *Push origin*).
2. *Current branch* → choisis **`en-ligne`**. S'il te demande quoi faire de tes changements,
   choisis « Leave my changes on main ».
3. *Fetch origin* ; si le bouton devient *Pull origin*, clique dessus (l'autre a peut-être déjà publié).
4. Menu *Branch → Merge into current branch…* → choisis **`main`** → bouton *Create a merge commit*.
5. *Push origin*. Netlify met le site à jour tout seul en une ou deux minutes (tu peux suivre dans Netlify,
   onglet *Deploys*).
6. Reviens sur la branche **`main`** pour continuer à travailler.

⚠️ **Limite du plan gratuit de Netlify** : 300 crédits par mois. Chaque mise en ligne réussie en coûte 15
(une mise en ligne ratée ne coûte rien). Mais **les visites du site coûtent aussi des crédits**.
Donc **20 mises en ligne par mois au maximum, et moins si le site a beaucoup de visiteurs**.
Chaque *Push* sur `en-ligne` = une mise en ligne, même si seul ce guide a changé.
Si les crédits sont épuisés, Netlify met **tous les projets du compte en pause** (les visiteurs voient
« Site not available ») jusqu'au début du cycle suivant, et on ne peut pas racheter de crédits.
Les crédits restants sont dans Netlify, page *Usage & billing*.
Alors : regroupez vos changements, et prévenez l'autre avant de publier.

Si une mauvaise version part en ligne : dans Netlify, onglet *Deploys*, ouvre une mise en ligne précédente et
clique *Publish deploy*. Revenir à une ancienne version ne coûte pas de crédit.

## 7. Les données officielles du jeu

Quelques scripts relisent les données officielles du jeu après une mise à jour (`stats_officielles.py`,
`donnees_jeu.py`, `donnees_monde.py`, `donnees_boutiques.py`). Ces données ne sont **pas dans Git** : leur dossier
se met dans `wiki_simulateur/atelier/dossier_jeu.txt`, qui reste sur le PC. C'est la personne qui a ce dossier qui
relance ces scripts. Sans lui, on peut quand même tout modifier, traduire et reconstruire le site : les résultats
(`persos.json`, `jeu.json`, `monde.json`…) sont dans le dépôt.
