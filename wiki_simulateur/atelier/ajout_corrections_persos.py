"""Traductions des 4 conseils de persos corrigés (Asura, Badi, Blood Captain, Ant) : ajoute les nouveaux ids dans
trad_<langue>.json et enlève les ids qui n'existent plus. À lancer après textes_fr.py."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(ICI, "textes_fr.json"), encoding="utf-8"))
ID = {x["fr"]: x["id"] for x in L}
ids = set(ID.values())

FR = {
    "asura": "Toutes les 3 attaques, il frappe avec une Annihilation Strike (crit garanti), mais seulement l'ennemi qu'il a marqué comme cible avec sa capacité.",
    "badi": "Ses attaques brûlent seulement l'endroit où il frappe l'ennemi. Sa seule attaque de zone, c'est sa capacité : elle brûle tout le terrain pendant 5 s.",
    "unohana": "Sa capacité Minazuki (recharge 300 s) active son Bankai pendant 60 s : ses attaques font saigner (25 % du coup sur 3 s) et tous ses dégâts soignent toutes les invocations de 50 %, mais elle attaque 20 % moins vite. Garde le Bankai actif le plus possible.",
    "ant": "Tout passe par les crits : chaque crit a 25 % de chance de faire peur, et avec Junwo (Monarch) posé, chaque crit lui donne +0,015 % de dégâts (jusqu'à +83,3 %).",
}
TR = {
    "en": {
        "asura": "Every 3 attacks, he strikes with an Annihilation Strike (guaranteed crit), but only on the enemy he marked as his target with his ability.",
        "badi": "His attacks only burn the spot where he hits the enemy. His only area attack is his ability: it burns the whole field for 5 s.",
        "unohana": "Her ability Minazuki (300 s cooldown) activates her Bankai for 60 s: her attacks cause Bleed (25% of the hit over 3 s) and all her damage heals every summon for 50%, but she attacks 20% slower. Keep the Bankai active as much as possible.",
        "ant": "It's all about crits: each crit has a 25% chance to cause Fear, and with Junwo (Monarch) placed, each crit gives him +0.015% damage (up to +83.3%).",
    },
    "es": {
        "asura": "Cada 3 ataques golpea con un Annihilation Strike (crítico garantizado), pero solo al enemigo que marcó como objetivo con su habilidad.",
        "badi": "Sus ataques solo queman el punto donde golpea al enemigo. Su único ataque en área es su habilidad: quema todo el terreno durante 5 s.",
        "unohana": "Su habilidad Minazuki (enfriamiento 300 s) activa su Bankai durante 60 s: sus ataques causan sangrado (25 % del golpe en 3 s) y todo su daño cura a todas las invocaciones un 50 %, pero ataca un 20 % más lento. Mantén el Bankai activo el mayor tiempo posible.",
        "ant": "Todo gira en torno a los críticos: cada crítico tiene un 25 % de probabilidad de causar miedo, y con Junwo (Monarch) colocado, cada crítico le da +0,015 % de daño (hasta +83,3 %).",
    },
    "br": {
        "asura": "A cada 3 ataques, ele acerta um Annihilation Strike (crítico garantido), mas só no inimigo que marcou como alvo com a habilidade dele.",
        "badi": "Os ataques dele só queimam o ponto onde ele acerta o inimigo. O único ataque em área dele é a habilidade: ela queima o campo inteiro por 5 s.",
        "unohana": "A habilidade Minazuki (recarga de 300 s) ativa o Bankai dela por 60 s: os ataques causam sangramento (25% do golpe em 3 s) e todo o dano dela cura todas as invocações em 50%, mas ela ataca 20% mais devagar. Mantenha o Bankai ativo o máximo possível.",
        "ant": "Tudo gira em torno dos críticos: cada crítico tem 25% de chance de causar medo e, com Junwo (Monarch) colocado, cada crítico dá a ele +0,015% de dano (até +83,3%).",
    },
    "pt": {
        "asura": "A cada 3 ataques, acerta um Annihilation Strike (crítico garantido), mas só no inimigo que marcou como alvo com a sua habilidade.",
        "badi": "Os ataques dele só queimam o sítio onde acerta o inimigo. O único ataque em área é a habilidade: queima o terreno todo durante 5 s.",
        "unohana": "A habilidade Minazuki (recarga de 300 s) ativa o seu Bankai durante 60 s: os ataques causam sangramento (25% do golpe em 3 s) e todo o dano dela cura todas as invocações em 50%, mas ataca 20% mais devagar. Mantém o Bankai ativo o máximo de tempo possível.",
        "ant": "Tudo gira à volta dos críticos: cada crítico tem 25% de probabilidade de causar medo e, com Junwo (Monarch) colocado, cada crítico dá-lhe +0,015% de dano (até +83,3%).",
    },
    "de": {
        "asura": "Alle 3 Angriffe trifft er mit einem Annihilation Strike (garantierter Krit), aber nur den Gegner, den er mit seiner Fähigkeit als Ziel markiert hat.",
        "badi": "Seine Angriffe verbrennen nur die Stelle, an der er den Gegner trifft. Sein einziger Flächenangriff ist seine Fähigkeit: Sie verbrennt 5 s lang das ganze Feld.",
        "unohana": "Ihre Fähigkeit Minazuki (300 s Cooldown) aktiviert 60 s lang ihr Bankai: Ihre Angriffe verursachen Blutung (25 % des Treffers über 3 s) und ihr ganzer Schaden heilt alle Beschwörungen um 50 %, aber sie greift 20 % langsamer an. Halte das Bankai so lange wie möglich aktiv.",
        "ant": "Alles dreht sich um Krits: Jeder Krit hat 25 % Chance, Furcht auszulösen, und mit platziertem Junwo (Monarch) gibt ihm jeder Krit +0,015 % Schaden (bis zu +83,3 %).",
    },
    "ru": {
        "asura": "Каждые 3 атаки он наносит Annihilation Strike (гарантированный крит), но только по врагу, которого отметил целью своей способностью.",
        "badi": "Его атаки поджигают только то место, куда он попал по врагу. Его единственная атака по области — способность: она сжигает всё поле на 5 с.",
        "unohana": "Её способность Minazuki (кулдаун 300 с) включает Bankai на 60 с: её атаки вызывают кровотечение (25 % удара за 3 с), а весь её урон лечит все призывы на 50 %, но она атакует на 20 % медленнее. Держи Bankai активным как можно дольше.",
        "ant": "Всё завязано на критах: каждый крит с шансом 25 % вызывает страх, а если поставлен Junwo (Monarch), каждый крит даёт ему +0,015 % урона (до +83,3 %).",
    },
}
for l, t in TR.items():
    p = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(p, encoding="utf-8"))
    for k, fr in FR.items():
        d[ID[fr]] = t[k]
    d = {k: v for k, v in d.items() if k in ids}
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(l, "ok")
