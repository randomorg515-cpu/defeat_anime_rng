# Brief part 2 — German, Russian, European Portuguese

Read `consignes_traduction.md` first: everything there applies (hard rules, what to produce, verifier).
This file adds what is specific to the 3 new languages. Where the first brief lists "English · Spanish · Portuguese",
those columns are only examples; use the glossary below for your language.
Helpful reference: `trad_en.json` (English) and `trad_br.json` (Brazilian Portuguese) are finished translations of the
same ids. Translate from the French (`textes_fr.json`), and use them only to check meaning.

## Number, date and quote formats
- German (`de`): decimal comma (1,5 · ×1,25 · ¥2,38K), a space before % (15 %), thousands with a dot (70.000),
  date "20. November 2026", quotes „…“. `{rang}` is written like "1." (so "auf Platz <b>{rang}</b>").
- Russian (`ru`): decimal comma (1,5 · ×1,25), a space before % (15 %), thousands with a space (70 000),
  date "20 ноября 2026 г.", quotes «…». `{rang}` is written like "1-е" (fits "<b>{rang}</b> место").
- European Portuguese (`pt`): decimal comma (1,5 · ×1,25), no space before % (15%), thousands with a space (70 000),
  date "20 de novembro de 2026", quotes «…». `{rang}` is written like "1.º".

## Tone
German: "du". Russian: "ты". European Portuguese (Portugal, not Brazil): "tu" with Portugal forms
(escolhe, coloca, tens), Portugal vocabulary (equipa, ecrã, utilizar, guardar), no Brazilian gerund style
("está a fazer", not "está fazendo").

## Russian plurals (only for these ids)
The texts `{n} perso` / `{n} persos`, `{n} perso affiché` / `{n} persos affichés`,
`{n} amélioration` / `{n} améliorations` are counters. In Russian, write **the same 3 forms in both texts of a pair**,
separated by `|`, in this order: form for 1 | form for 2-4 | form for 5+. Example: `{n} юнит|{n} юнита|{n} юнитов`.
`|` is not allowed anywhere else. For other texts with a number inside (e.g. `{a} / {b} persos`, `5 persos`,
`{n} points`), choose a wording that stays correct for any number (e.g. "юнитов: {a} / {b}", "Юниты: 5").

## Glossary (French → German · Russian · European Portuguese)
- perso(s) → Einheit(en) · юнит(ы) · unidade(s)
- étoiles / ★ → Sterne · звёзды · estrelas
- mutation → Mutation · мутация · mutação ; trait → Trait · трейт · trait
- accessoire(s) → Accessoire(s) · аксессуар(ы) · acessório(s) ; pièce du haut / du bas → oberes / unteres Teil ·
  верхняя / нижняя часть · peça de cima / de baixo ; set → Set · сет · set ; case « Relic » → „Relic“-Slot · слот «Relic» · espaço «Relic»
- Dégâts → Schaden · урон · dano ; Chance crit → Krit-Chance · шанс крита · probabilidade de crítico ;
  Dégâts crit → Krit-Schaden · крит. урон · dano crítico ; Cooldown → Cooldown · кулдаун · cooldown ;
  Cooldown capacité → Fähigkeits-Cooldown · кулдаун способности · recarga da habilidade ; Dégâts DOT → DOT-Schaden · урон DOT · dano DOT
- temps entre 2 attaques → Zeit zwischen Angriffen · время между атаками · tempo entre ataques ;
  vitesse d'attaque → Angriffstempo · скорость атаки · velocidade de ataque
- capacité (active) → (aktive) Fähigkeit · (активная) способность · habilidade (ativa) ; passif → Passiv · пассивка · passiva
- DPS affiché → angezeigter DPS · отображаемый DPS · DPS apresentado ; DPS nu → Basis-DPS · базовый DPS · DPS base ; DPS max → Max-DPS · макс. DPS · DPS máximo
- Build max → Max-Build · макс. билд · build máximo ; build → Build · билд · build
- tirage(s) → Roll(s) · ролл(ы) · roll(s) ; invocation → Beschwörung · призыв · invocação ; pitié → Pity · гарант · pity
- météo → Wetter · погода · clima ; Tour infinie → Infinite Tower ; boutique → Shop · магазин · loja
- arbre de compétences / arbre → Skilltree / Baum · дерево улучшений / дерево · árvore de melhorias / árvore ;
  arbre de prestige → Prestige-Baum · дерево престижа · árvore de prestígio ; améliorations (menu Upgrades) → Upgrades (Menü Upgrades) · улучшения (меню Upgrades) · melhorias (menu Upgrades)
- or (¥) → Gold (¥) · золото (¥) · ouro (¥) ; chance (luck) → Glück · удача · sorte ; points de prestige → Prestige-Punkte · очки престижа · pontos de prestígio
- team / créateur de team → Team / Team-Builder · команда / конструктор команды · equipa / criador de equipas
- voisins → Nachbarn · соседи · vizinhos ; famille de synergie → Synergie-Familie · семья синергии · família de sinergia
- poser un perso → eine Einheit platzieren · поставить юнита · colocar uma unidade ; place vide → leerer Platz · пустое место · espaço vazio
- PV → HP · HP · HP ; boss → Boss · босс · boss ; Trello officiel → offizielles Trello · официальный Trello · Trello oficial
- Tab names (same words everywhere): Simulateur → Simulator · Симулятор · Simulador ; Team → Team · Команда · Equipa ;
  Persos → Einheiten · Юниты · Unidades ; Index → Index · Индекс · Índice ; Objets → Items · Предметы · Itens ;
  Mutations → Mutationen · Мутации · Mutações ; Traits → Traits · Трейты · Traits ; Arbre → Baum · Дерево · Árvore ;
  Prestiges → Prestiges · Престижи · Prestígios
- Mode créatif → Kreativmodus · творческий режим · modo criativo ; En combat, au mieux → Im Kampf, bestenfalls · В бою, в лучшем случае · Em combate, no melhor caso
- Simulateur Defeat Anime RNG → Defeat Anime RNG Simulator · Симулятор Defeat Anime RNG · Simulador de Defeat Anime RNG
- Langue : → Sprache: · Язык: · Idioma:
