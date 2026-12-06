"""Update 15, micro-patch 1 (29/11) : nouveau tableau des étoiles (5★ = ×3,3 de nouveau) dans la page Nouveautés.
Le texte des étoiles garde son id (t1438) ; la ligne du micro-patch est nouvelle (ids donnés par textes_site.py).
Lancer APRÈS textes_site.py.
"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
ETOILES = {
    "en": "their damage bonuses change a little: 1★ ×1.46 · 2★ ×1.92 · 3★ ×2.38 · 4★ ×2.84 · 5★ ×3.3 (as before), then +0.14 per rainbow star, up to ×4 at 10★. Every DPS on the site is recalculated.",
    "es": "sus bonus de daño cambian un poco: 1★ ×1,46 · 2★ ×1,92 · 3★ ×2,38 · 4★ ×2,84 · 5★ ×3,3 (como antes), luego +0,14 por estrella arcoíris, hasta ×4 en 10★. Todos los DPS del sitio están recalculados.",
    "br": "os bônus de dano delas mudam um pouco: 1★ ×1,46 · 2★ ×1,92 · 3★ ×2,38 · 4★ ×2,84 · 5★ ×3,3 (como antes), depois +0,14 por estrela arco-íris, até ×4 em 10★. Todos os DPS do site foram recalculados.",
    "pt": "os bónus de dano mudam um pouco: 1★ ×1,46 · 2★ ×1,92 · 3★ ×2,38 · 4★ ×2,84 · 5★ ×3,3 (como antes), depois +0,14 por estrela arco-íris, até ×4 com 10★. Todos os DPS do site foram recalculados.",
    "de": "ihre Schadensboni ändern sich ein wenig: 1★ ×1,46 · 2★ ×1,92 · 3★ ×2,38 · 4★ ×2,84 · 5★ ×3,3 (wie vorher), dann +0,14 pro Regenbogenstern, bis ×4 bei 10★. Alle DPS auf der Website sind neu berechnet.",
    "ru": "их бонусы урона немного меняются: 1★ ×1,46 · 2★ ×1,92 · 3★ ×2,38 · 4★ ×2,84 · 5★ ×3,3 (как раньше), затем +0,14 за каждую радужную звезду, до ×4 на 10★. Все DPS на сайте пересчитаны.",
}
MICRO_B = {"en": "Micro-patch 1:", "es": "Micro-parche 1:", "br": "Micro-patch 1:", "pt": "Micro-patch 1:", "de": "Mikro-Patch 1:", "ru": "Микропатч 1:"}
MICRO = {
    "en": "5★ gives ×3.3 again (the game gave ×3 by mistake), Guts can be Limit Broken, and the Trade Hub no longer shows up empty.",
    "es": "5★ vuelve a dar ×3,3 (el juego daba ×3 por error), Guts puede hacer su Limit Break y el Trade Hub ya no aparece vacío.",
    "br": "5★ volta a dar ×3,3 (o jogo dava ×3 por engano), o Guts pode fazer o Limit Break dele, e o Trade Hub não aparece mais vazio.",
    "pt": "5★ volta a dar ×3,3 (o jogo dava ×3 por engano), o Guts pode fazer o seu Limit Break, e o Trade Hub já não aparece vazio.",
    "de": "5★ gibt wieder ×3,3 (das Spiel gab aus Versehen ×3), Guts kann seinen Limit Break machen, und der Trade Hub ist nicht mehr leer.",
    "ru": "5★ снова даёт ×3,3 (игра по ошибке давала ×3), Guts может пройти Limit Break, а Trade Hub больше не бывает пустым.",
}
T = json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))
ids = {x["fr"]: x["id"] for x in T}
i_b = ids["Micro-patch 1 :"]
i_li = [v for k, v in ids.items() if k.startswith("5★ redonne bien ×3,3")][0]
i_et = [v for k, v in ids.items() if k.startswith("leurs bonus de dégâts changent un peu")][0]
for l in ETOILES:
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    d[i_et] = ETOILES[l]
    d[i_b] = MICRO_B[l]
    d[i_li] = MICRO[l]
    d = {k: v for k, v in d.items() if k in ids.values()}
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", i_et, i_b, i_li)
