"""Les 7 morceaux de la page Gameplay refaits (mot élidé mis dans le gras) + petites corrections après relecture."""
import json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
L = {x["fr"]: x["id"] for x in json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))}
TR = {
    ". Tout le reste": {"en": ". Everything else", "es": ". Todo lo demás", "br": ". Todo o resto", "pt": ". Todo o resto", "de": ". Alles andere", "ru": ". Всё остальное"},
    "s'ajoute": {"en": "adds up", "es": "se suma", "br": "se soma", "pt": "soma-se", "de": "wird addiert", "ru": "складывается"},
    "des accessoires et les buffs des autres persos": {"en": "main stat of accessories and buffs from other units", "es": "de los accesorios y los buffs de las otras unidades", "br": "dos acessórios e os buffs das outras unidades", "pt": "dos acessórios e os buffs das outras unidades", "de": "der Accessoires und die Buffs anderer Einheiten", "ru": "аксессуаров и баффы других юнитов"},
    "s'ajoutent": {"en": "add up", "es": "se suman", "br": "se somam", "pt": "somam-se", "de": "werden addiert", "ru": "складываются"},
    "Tout ce qui raccourcit la recharge d'une capacité": {"en": "Everything that shortens an ability's cooldown", "es": "Todo lo que acorta el enfriamiento de una habilidad", "br": "Tudo o que encurta a recarga de uma habilidade", "pt": "Tudo o que encurta a recarga de uma habilidade", "de": "Alles, was den Cooldown einer Fähigkeit verkürzt,", "ru": "Всё, что сокращает кулдаун способности,"},
    ": l'ennemi prend plus de dégâts. Il ne peut en avoir": {"en": ": the enemy takes more damage. It can have", "es": ": el enemigo recibe más daño. Puede tener", "br": ": o inimigo recebe mais dano. Ele pode ter", "pt": ": o inimigo recebe mais dano. Só pode ter", "de": "– der Gegner nimmt mehr Schaden. Er kann", "ru": ": враг получает больше урона. На нём может быть"},
    "qu'un seul": {"en": "only one", "es": "uno solo", "br": "só um", "pt": "um", "de": "nur einen gleichzeitig haben", "ru": "только один"},
}
# après « s'ajoute » en gras, la suite commence par « : » (l'anglais, l'espagnol et les portugais l'avaient enlevé)
DEUX_POINTS = [": l'amélioration Crit Chance (jusqu'à +5 %), le trait, la mutation, la stat secondaire", ": l'Ability Haste du trait et la stat secondaire"]
for l in ("en", "es", "br", "pt", "de", "ru"):
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    for fr, t in TR.items():
        d[L[fr]] = t[l]
    if l in ("en", "es", "br", "pt"):
        for fr in DEUX_POINTS:
            i = L[fr]
            if not d[i].lstrip().startswith(":"):
                d[i] = ": " + d[i].strip()
    if l == "ru":
        d[L["Passes"]] = "Пассы"
    d = {k: v for k, v in d.items() if k in L.values()}
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(l, len(d))
