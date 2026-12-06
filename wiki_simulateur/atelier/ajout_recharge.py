"""Traductions des textes de la recharge de capacité en secondes (simulateur, team, boosts)."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
L = {x["fr"]: x["id"] for x in json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))}
TR = {
    "Recharge {s}, active environ {v} du temps.": {
        "en": "Cooldown {s}, active about {v} of the time.", "es": "Enfriamiento {s}, activa más o menos el {v} del tiempo.",
        "br": "Recarga {s}, ativa cerca de {v} do tempo.", "pt": "Recarga {s}, ativa cerca de {v} do tempo.",
        "de": "Cooldown {s}, etwa {v} der Zeit aktiv.", "ru": "Перезарядка {s}, активна примерно {v} времени."},
    "Recharge {s}.": {"en": "Cooldown {s}.", "es": "Enfriamiento {s}.", "br": "Recarga {s}.", "pt": "Recarga {s}.", "de": "Cooldown {s}.", "ru": "Перезарядка {s}."},
    "(pas touchée par la réduction de recharge)": {
        "en": "(not affected by cooldown reduction)", "es": "(no le afecta la reducción de enfriamiento)",
        "br": "(não é afetada pela redução de recarga)", "pt": "(não é afetada pela redução de recarga)",
        "de": "(nicht von Cooldown-Reduktion betroffen)", "ru": "(сокращение перезарядки не действует)"},
}
for l in ("en", "es", "br", "pt", "de", "ru"):
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    for fr, t in TR.items():
        d[L[fr]] = t[l]
    d = {k: v for k, v in d.items() if k in L.values()}
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
