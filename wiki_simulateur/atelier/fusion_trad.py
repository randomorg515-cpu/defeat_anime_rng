"""trad_<langue>.json -> trad.json { "texte français": [en, es, br, pt, de, ru] }, lu par assembler.py (même ordre que IDX_LANGUE dans la page)."""
ORDRE = ("en", "es", "br", "pt", "de", "ru")
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))
T = {l: json.load(open(os.path.join(ICI, "trad_%s.json" % l), encoding="utf-8")) for l in ORDRE}
sortie, manque = {}, []
for x in L:
    v = [T[l].get(x["id"]) for l in ORDRE]
    if not all(isinstance(t, str) and t.strip() for t in v):
        manque.append(x["id"])
        continue
    v = [re.sub(r"\s+", " ", t).strip() for t in v]
    if x["fr"] in ("FR",) or all(t == x["fr"] for t in v):
        continue  # même texte partout (noms du jeu) : rien à stocker
    sortie[x["fr"]] = v
assert not manque, manque
json.dump(sortie, open(os.path.join(ICI, "trad.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(sortie), "textes traduits,", os.path.getsize(os.path.join(ICI, "trad.json")), "octets")
