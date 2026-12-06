"""Le dossier des données du jeu à utiliser : le plus récent.

Les fichiers de données du jeu (UnitDatabase.json…) ne sont pas dans Git. Chaque mise à jour du jeu est rangée
dans <dossier>/jeu_v<n°>/ ; l'ancien dossier <dossier>/jeu/ (mise à jour 14) sert s'il n'y en a pas de plus récent.
<dossier> est lu dans la variable d'environnement DAR_DOSSIER_JEU, sinon dans le fichier dossier_jeu.txt
(à côté de ce script, une seule ligne : le chemin ; ce fichier reste sur ton PC, il n'est pas envoyé sur GitHub).
"""
import os
import re

ICI = os.path.dirname(os.path.abspath(__file__))


def _dossier():
    chemin = os.environ.get("DAR_DOSSIER_JEU", "").strip()
    fichier = os.path.join(ICI, "dossier_jeu.txt")
    if not chemin and os.path.isfile(fichier):
        chemin = open(fichier, encoding="utf-8").read().strip()
    if not chemin or not os.path.isdir(chemin):
        raise SystemExit("Données du jeu introuvables : mets le chemin de leur dossier dans dossier_jeu.txt "
                         "(à côté de dossier_jeu.py) ou dans la variable DAR_DOSSIER_JEU. "
                         "Sans elles, on peut quand même modifier les pages et lancer construire.py.")
    return chemin


DOSSIER = _dossier()


def dossier_jeu():
    meilleur, n_max = os.path.join(DOSSIER, "jeu"), -1
    for nom in os.listdir(DOSSIER):
        m = re.fullmatch(r"jeu_v(\d+)", nom)
        chemin = os.path.join(DOSSIER, nom)
        if m and int(m.group(1)) > n_max and os.path.isfile(os.path.join(chemin, "UnitDatabase.json")):
            meilleur, n_max = chemin, int(m.group(1))
    return meilleur


JEU = dossier_jeu()
