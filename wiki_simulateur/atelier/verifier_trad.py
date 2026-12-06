"""Vérifie une traduction : python -I verifier_trad.py en|es|pt"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
lang = sys.argv[1]
L = json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))
chemin = os.path.join(ICI, "trad_%s.json" % lang)
try:
    D = json.load(open(chemin, encoding="utf-8"))
except Exception as e:
    print("ERREUR : le fichier n'est pas un JSON valide :", e)
    sys.exit(1)
assert isinstance(D, dict), "il faut un objet JSON {id: traduction}"

TROU = re.compile(r"\{\w+\}")
PLURIELS = {"({n} perso coché)", "({n} persos cochés)", "{n} perso", "{n} persos", "{n} perso affiché", "{n} persos affichés", "{n} amélioration", "{n} améliorations",
            "{n} jour", "{n} jours", "{n} joueur max", "{n} joueurs max", "{n} objet affiché", "{n} objets affichés", "{n} copie", "{n} copies", "{n} doublon", "{n} doublons",
            "{n} par semaine", "{n} perso possible", "{n} persos possibles",
            "{n} exemplaire", "{n} exemplaires", "{n} perso du lien n'est pas sur le site : il est ignoré.", "{n} persos du lien ne sont pas sur le site : ils sont ignorés."}
BALISE = re.compile(r"</?\w+[^>]*>")
erreurs, alertes = [], []
for x in L:
    i, fr = x["id"], x["fr"]
    t = D.get(i)
    if not isinstance(t, str) or not t.strip():
        erreurs.append(i + " : manquant ou vide")
        continue
    formes = t.split("|") if (lang == "ru" and fr in PLURIELS) else [t]
    if lang == "ru" and fr in PLURIELS and len(formes) != 3:
        erreurs.append(i + " : en russe, ce texte de pluriel doit avoir 3 formes séparées par |")
    if "|" in t and not (lang == "ru" and fr in PLURIELS):
        erreurs.append(i + " : le caractère | est réservé aux pluriels russes")
    for f in formes:
        if sorted(TROU.findall(fr)) != sorted(TROU.findall(f)):
            erreurs.append(i + " : les {trous} ne sont pas les mêmes : " + str(TROU.findall(fr)) + " -> " + str(TROU.findall(f)))
    if sorted(BALISE.findall(fr)) != sorted(BALISE.findall(t)):
        erreurs.append(i + " : les balises HTML ne sont pas les mêmes")
    if t.strip() == fr.strip() and re.search(r"[éèàùâêîôûç]|\b(le|la|les|des|du|une|est|pas|avec|pour|sur|dans)\b", fr, re.I):
        alertes.append(i + " : identique au français : " + fr[:80])
en_trop = sorted(set(D) - set(x["id"] for x in L))
if en_trop:
    erreurs.append("ids inconnus : " + ", ".join(en_trop[:20]))
print(len(L), "textes attendus,", sum(1 for x in L if isinstance(D.get(x["id"]), str)), "traduits")
for a in alertes[:40]:
    print("ALERTE", a)
for e in erreurs[:60]:
    print("ERREUR", e)
print("OK" if not erreurs else "%d erreurs" % len(erreurs))
sys.exit(1 if erreurs else 0)
