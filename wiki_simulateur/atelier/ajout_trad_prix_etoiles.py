"""Update 15 : traductions de la bulle « Prix des étoiles » du simulateur (et de sa ligne dans Nouveautés)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
TR = {
    "en": {
        "t1450": "ⓘ Star prices: duplicates and Star Shards",
        "t1451": "Star prices:",
        "t1452": "in the simulator, under the stars, a bubble shows what each tier costs (Star Shards, Essence and duplicates for Limit Break) and the total, based on the unit's rarity and mutation.",
        "t1453": "Open the simulator",
        "t1454": "{n} duplicate",
        "t1455": "{n} duplicates",
        "t1456": "For {perso} ({rar}, mutation {mut}): each star costs Star Shards, or Essence for Limited, Exclusive and Champion units up to 5★. Past 5★, each star also needs a Limit Break: 1 duplicate of the unit. The price is multiplied by the mutation's ({x}).",
        "t1457": "Tier",
        "t1458": "Price of this tier",
        "t1459": "Total from 0★",
        "t1460": "Total from your {n}★",
        "t1461": "Prices given by the game's server (Star-Up screen).",
    },
    "es": {
        "t1450": "ⓘ Precio de las estrellas: duplicados y Star Shards",
        "t1451": "Precio de las estrellas:",
        "t1452": "en el simulador, debajo de las estrellas, una burbuja muestra lo que cuesta cada nivel (Star Shards, Essence y duplicados para el Limit Break) y el total, según la rareza y la mutación de la unidad.",
        "t1453": "Abrir el simulador",
        "t1454": "{n} duplicado",
        "t1455": "{n} duplicados",
        "t1456": "Para {perso} ({rar}, mutación {mut}): cada estrella cuesta Star Shards, o Essence para las Limited, Exclusive y Champion hasta 5★. Más allá de 5★, cada estrella también pide un Limit Break: 1 duplicado de la unidad. El precio se multiplica por el de la mutación ({x}).",
        "t1457": "Nivel",
        "t1458": "Precio de este nivel",
        "t1459": "Total desde 0★",
        "t1460": "Total desde tus {n}★",
        "t1461": "Precios dados por el servidor del juego (pantalla Star-Up).",
    },
    "br": {
        "t1450": "ⓘ Preço das estrelas: duplicatas e Star Shards",
        "t1451": "Preço das estrelas:",
        "t1452": "no simulador, embaixo das estrelas, uma bolha mostra quanto custa cada nível (Star Shards, Essence e duplicatas para o Limit Break) e o total, conforme a raridade e a mutação da unidade.",
        "t1453": "Abrir o simulador",
        "t1454": "{n} duplicata",
        "t1455": "{n} duplicatas",
        "t1456": "Para {perso} ({rar}, mutação {mut}): cada estrela custa Star Shards, ou Essence para as Limited, Exclusive e Champion até 5★. Depois de 5★, cada estrela também pede um Limit Break: 1 duplicata da unidade. O preço é multiplicado pelo da mutação ({x}).",
        "t1457": "Nível",
        "t1458": "Preço deste nível",
        "t1459": "Total desde 0★",
        "t1460": "Total desde as suas {n}★",
        "t1461": "Preços dados pelo servidor do jogo (tela Star-Up).",
    },
    "pt": {
        "t1450": "ⓘ Preço das estrelas: duplicados e Star Shards",
        "t1451": "Preço das estrelas:",
        "t1452": "no simulador, por baixo das estrelas, uma bolha mostra quanto custa cada nível (Star Shards, Essence e duplicados para o Limit Break) e o total, conforme a raridade e a mutação da unidade.",
        "t1453": "Abrir o simulador",
        "t1454": "{n} duplicado",
        "t1455": "{n} duplicados",
        "t1456": "Para {perso} ({rar}, mutação {mut}): cada estrela custa Star Shards, ou Essence para as Limited, Exclusive e Champion até 5★. Para além de 5★, cada estrela também pede um Limit Break: 1 duplicado da unidade. O preço é multiplicado pelo da mutação ({x}).",
        "t1457": "Nível",
        "t1458": "Preço deste nível",
        "t1459": "Total desde 0★",
        "t1460": "Total desde as tuas {n}★",
        "t1461": "Preços dados pelo servidor do jogo (ecrã Star-Up).",
    },
    "de": {
        "t1450": "ⓘ Sternpreise: Duplikate und Star Shards",
        "t1451": "Sternpreise:",
        "t1452": "Im Simulator zeigt eine Blase unter den Sternen, was jede Stufe kostet (Star Shards, Essence und Duplikate für den Limit Break), und die Summe, je nach Seltenheit und Mutation der Einheit.",
        "t1453": "Simulator öffnen",
        "t1454": "{n} Duplikat",
        "t1455": "{n} Duplikate",
        "t1456": "Für {perso} ({rar}, Mutation {mut}): Jeder Stern kostet Star Shards, oder Essence für Limited-, Exclusive- und Champion-Einheiten bis 5★. Über 5★ braucht jeder Stern zusätzlich einen Limit Break: 1 Duplikat der Einheit. Der Preis wird mit dem der Mutation multipliziert ({x}).",
        "t1457": "Stufe",
        "t1458": "Preis dieser Stufe",
        "t1459": "Summe ab 0★",
        "t1460": "Summe ab deinen {n}★",
        "t1461": "Preise vom Spielserver (Star-Up-Fenster).",
    },
    "ru": {
        "t1450": "ⓘ Цена звёзд: дубликаты и Star Shards",
        "t1451": "Цена звёзд:",
        "t1452": "в симуляторе под звёздами всплывающая подсказка показывает цену каждого уровня (Star Shards, Essence и дубликаты для Limit Break) и итог, в зависимости от редкости и мутации юнита.",
        "t1453": "Открыть симулятор",
        "t1454": "{n} дубликат",
        "t1455": "{n} дубликат|{n} дубликата|{n} дубликатов",
        "t1456": "Для {perso} ({rar}, мутация {mut}): каждая звезда стоит Star Shards, а для Limited, Exclusive и Champion до 5★ — Essence. Выше 5★ каждой звезде нужен ещё Limit Break: 1 дубликат юнита. Цена умножается на множитель мутации ({x}).",
        "t1457": "Уровень",
        "t1458": "Цена этого уровня",
        "t1459": "Итого с 0★",
        "t1460": "Итого с твоих {n}★",
        "t1461": "Цены от сервера игры (окно Star-Up).",
    },
}
for l, t in TR.items():
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    d.update(t)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
