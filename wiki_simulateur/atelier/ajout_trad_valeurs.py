"""Page « Valeurs » (value list de la communauté, Google Sheets en direct) : traductions de ses textes."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
TR = {
    "en": {
        "t1465": "Values", "t1466": "Trading value list", "t1467": "December 1, 2026", "t1468": "Value list:",
        "t1469": "the community's trading value list (DAR Value List), live on a new page. When its authors update it, the site shows the new version right away.",
        "t1470": "Open the value list", "t1471": "Value list",
        "t1472": "The trading value list, made and kept up to date by the DAR Value List team (game community). It shows here live from their Google Sheets: when they change it, you see the new version right away.",
        "t1473": "Value list tabs",
        "t1474": "Prices are in crates (crate value), for a maxed unit (5★, red trait and accessories). Demand matters too. \"ATOMIZE\": better to atomize it. \"Too New\": too recent to have a price. It is not 100% accurate: everything is explained in the FAQ tab.",
        "t1475": "DAR Value List", "t1476": "Open the value list in Google Sheets", "t1477": "· You need internet to see it.",
        "t1478": "Info", "t1479": "History",
    },
    "es": {
        "t1465": "Valores", "t1466": "Lista de valores de intercambio", "t1467": "1 de diciembre de 2026", "t1468": "Value list:",
        "t1469": "la lista de valores de intercambio de la comunidad (DAR Value List), en directo en una página nueva. Cuando sus autores la actualizan, el sitio muestra enseguida la nueva versión.",
        "t1470": "Abrir la value list", "t1471": "Value list",
        "t1472": "La lista de valores de intercambio, hecha y actualizada por el equipo de la DAR Value List (comunidad del juego). Se muestra aquí en directo desde su Google Sheets: cuando la cambian, ves enseguida la nueva versión.",
        "t1473": "Pestañas de la value list",
        "t1474": "Los precios están en cajas (crate value), para una unidad al máximo (5★, trait rojo y accesorios). La demanda también cuenta. «ATOMIZE»: mejor atomizarla. «Too New»: demasiado reciente para tener precio. No es exacta al 100 %: todo se explica en la pestaña FAQ.",
        "t1475": "DAR Value List", "t1476": "Abrir la value list en Google Sheets", "t1477": "· Hace falta internet para verla.",
        "t1478": "Info", "t1479": "Historial",
    },
    "br": {
        "t1465": "Valores", "t1466": "Lista de valores de troca", "t1467": "1º de dezembro de 2026", "t1468": "Value list:",
        "t1469": "a lista de valores de troca da comunidade (DAR Value List), ao vivo numa página nova. Quando os autores atualizam, o site mostra na hora a nova versão.",
        "t1470": "Abrir a value list", "t1471": "Value list",
        "t1472": "A lista de valores de troca, feita e atualizada pela equipe da DAR Value List (comunidade do jogo). Ela aparece aqui ao vivo a partir do Google Sheets deles: quando eles mudam, você vê na hora a nova versão.",
        "t1473": "Abas da value list",
        "t1474": "Os preços são em caixas (crate value), para uma unidade no máximo (5★, trait vermelho e acessórios). A demanda também conta. \"ATOMIZE\": melhor atomizar. \"Too New\": recente demais para ter preço. Não é 100% exata: tudo é explicado na aba FAQ.",
        "t1475": "DAR Value List", "t1476": "Abrir a value list no Google Sheets", "t1477": "· Precisa de internet para ver.",
        "t1478": "Info", "t1479": "Histórico",
    },
    "pt": {
        "t1465": "Valores", "t1466": "Lista de valores de troca", "t1467": "1 de dezembro de 2026", "t1468": "Value list:",
        "t1469": "a lista de valores de troca da comunidade (DAR Value List), em direto numa página nova. Quando os autores a atualizam, o site mostra logo a nova versão.",
        "t1470": "Abrir a value list", "t1471": "Value list",
        "t1472": "A lista de valores de troca, feita e atualizada pela equipa da DAR Value List (comunidade do jogo). Aparece aqui em direto a partir do Google Sheets deles: quando a mudam, vês logo a nova versão.",
        "t1473": "Separadores da value list",
        "t1474": "Os preços estão em caixas (crate value), para uma unidade no máximo (5★, trait vermelho e acessórios). A procura também conta. «ATOMIZE»: mais vale atomizá-la. «Too New»: demasiado recente para ter preço. Não é 100% exata: tudo é explicado no separador FAQ.",
        "t1475": "DAR Value List", "t1476": "Abrir a value list no Google Sheets", "t1477": "· É preciso internet para a ver.",
        "t1478": "Info", "t1479": "Histórico",
    },
    "de": {
        "t1465": "Werte", "t1466": "Tausch-Wertliste", "t1467": "1. Dezember 2026", "t1468": "Value list:",
        "t1469": "die Tausch-Wertliste der Community (DAR Value List), live auf einer neuen Seite. Wenn ihre Autoren sie aktualisieren, zeigt die Website sofort die neue Version.",
        "t1470": "Value list öffnen", "t1471": "Value list",
        "t1472": "Die Tausch-Wertliste, erstellt und aktuell gehalten vom Team der DAR Value List (Spiel-Community). Sie erscheint hier live aus ihrem Google Sheets: Wenn sie sie ändern, siehst du sofort die neue Version.",
        "t1473": "Tabs der Value list",
        "t1474": "Die Preise sind in Kisten (crate value), für eine maximierte Einheit (5★, roter Trait und Accessoires). Die Nachfrage zählt auch. „ATOMIZE“: besser atomisieren. „Too New“: zu neu für einen Preis. Nicht 100 % genau: alles wird im Tab FAQ erklärt.",
        "t1475": "DAR Value List", "t1476": "Value list in Google Sheets öffnen", "t1477": "· Du brauchst Internet, um sie zu sehen.",
        "t1478": "Infos", "t1479": "Verlauf",
    },
    "ru": {
        "t1465": "Ценности", "t1466": "Список ценностей для обмена", "t1467": "1 декабря 2026 г.", "t1468": "Value list:",
        "t1469": "список ценностей для обмена от сообщества (DAR Value List), в прямом эфире на новой странице. Когда авторы его обновляют, сайт сразу показывает новую версию.",
        "t1470": "Открыть value list", "t1471": "Value list",
        "t1472": "Список ценностей для обмена, который составляет и обновляет команда DAR Value List (сообщество игры). Он показывается здесь напрямую из их Google Sheets: когда они его меняют, ты сразу видишь новую версию.",
        "t1473": "Вкладки value list",
        "t1474": "Цены указаны в ящиках (crate value), для юнита на максимуме (5★, красный трейт и аксессуары). Спрос тоже важен. «ATOMIZE»: лучше атомизировать. «Too New»: слишком новый, цены ещё нет. Это не точно на 100 %: всё объяснено во вкладке FAQ.",
        "t1475": "DAR Value List", "t1476": "Открыть value list в Google Sheets", "t1477": "· Чтобы увидеть, нужен интернет.",
        "t1478": "Инфо", "t1479": "История",
    },
}
for l, t in TR.items():
    f = os.path.join(ICI, "trad_%s.json" % l)
    d = json.load(open(f, encoding="utf-8"))
    d.update(t)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
