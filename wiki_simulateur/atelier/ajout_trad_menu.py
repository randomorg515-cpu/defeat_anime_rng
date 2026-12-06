"""Traductions des noms du menu déroulant (2 décembre 2026)."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ICI = os.path.dirname(os.path.abspath(__file__))
T = {
    "en": {"t1638": "Tools", "t1639": "Value list and trade", "t1640": "Index and tier list", "t1641": "Items and accessories", "t1642": "Progression", "t1643": "Game rules", "t1644": "Skill tree"},
    "es": {"t1638": "Herramientas", "t1639": "Value list y trade", "t1640": "Índice y tier list", "t1641": "Objetos y accesorios", "t1642": "Progresión", "t1643": "Reglas del juego", "t1644": "Árbol de mejoras"},
    "br": {"t1638": "Ferramentas", "t1639": "Value list e trade", "t1640": "Índice e tier list", "t1641": "Itens e acessórios", "t1642": "Progressão", "t1643": "Regras do jogo", "t1644": "Árvore de melhorias"},
    "pt": {"t1638": "Ferramentas", "t1639": "Value list e trade", "t1640": "Índice e tier list", "t1641": "Itens e acessórios", "t1642": "Progressão", "t1643": "Regras do jogo", "t1644": "Árvore de melhorias"},
    "de": {"t1638": "Tools", "t1639": "Value list und Trade", "t1640": "Index und Tierlist", "t1641": "Items und Accessoires", "t1642": "Fortschritt", "t1643": "Spielregeln", "t1644": "Skilltree"},
    "ru": {"t1638": "Инструменты", "t1639": "Value list и трейд", "t1640": "Индекс и тир-лист", "t1641": "Предметы и аксессуары", "t1642": "Прогресс", "t1643": "Правила игры", "t1644": "Дерево улучшений"},
}
for langue, textes in T.items():
    f = os.path.join(ICI, "trad_%s.json" % langue)
    d = json.load(open(f, encoding="utf-8"))
    d.update(textes)
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(langue, "ok", len(d))
