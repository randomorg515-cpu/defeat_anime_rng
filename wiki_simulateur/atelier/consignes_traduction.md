# Translation brief — Defeat Anime RNG fan wiki

## What this is
A public, free, unofficial **fan website** for the Roblox game **Defeat Anime RNG**: a build simulator
(DPS calculator), a team builder, and a small wiki (units, items, mutations, traits, upgrade tree, prestiges).
The site is written in French. Every French text of the page is listed in `textes_fr.json`
(same folder as this file) as `{id, fr, ou}`:
- `fr` = the French text to translate,
- `ou` = where it appears (context only, do not translate it). "page : h3" = a heading, "page : label" = a form
  label, "script : rendreTeam" = text built by the team builder, "perso X : à quoi il sert" = a short tip about
  unit X, "amélioration X" = an upgrade of the skill tree, etc.

## What to produce
One JSON object `{ "t001": "translation", "t002": "...", ... }` with **every id** of `textes_fr.json`,
saved as UTF-8 in `trad_<lang>.json` in the same folder (use Python `json.dump(..., ensure_ascii=False, indent=1)`
to avoid quoting mistakes). Then run `python -I verifier_trad.py <lang>` from that folder and fix every ERREUR
until it prints `OK`. Look at the ALERTE lines too (text left in French by mistake).

## Hard rules
1. Keep every placeholder exactly: `{nom}`, `{v}`, `{x}`, `{n}`, `{liste}`, `{mode}`, `{a}`, `{b}`, `{c}`, `{cc}`,
   `{u}`, `{rang}`, `{total}`, `{tag}`, `{s}`, `{ou}`. You may move them inside the sentence.
   `{rang}` is already an ordinal (1st, 2nd / 1º…). `{v}` and `{x}` are numbers or already formatted values
   (`{x}` is often a multiplier like ×1.5, `{cc}` a percentage like 35%).
2. Keep HTML tags exactly (`<b>`, `</b>`, `<br>`).
3. Keep a fragment a fragment: if the French starts in lowercase or ends without a period, do the same
   (they are pieces glued into other text). Keep leading symbols like `+`, `−`, `·`, `—`, `×`, `÷`, `★`, `¥`, `∞`, `→`.
4. Keep all game names in English, exactly as written: unit names (Asura, Ken, Mab, Griffon (Light), Crusher,
   Junwo (Monarch), Qiora…), trait names (Instinct, Psychic, Berserker, Limitless, Hollow, Awakened, Midas, Blitz,
   Marksman, Assassin, Precise, Superior, Swift), mutation names (Seraph, Genius, Honored, Angelic, Blossom, Astral,
   Diamond, Gold), weathers (Evangelion, Sakura, Celestial, Dreamscape), rarities (Common … Cosmic, Limited,
   Exclusive), set / item / currency names (Union, Emperor, Berserker Helmet, Egg, Completed Egg, Relic, Trait Shards,
   Guild Coins, Secret Essence, RC Cells Shop…), upgrade names (Unit Damage, Unit Crit Chance, Unit Slot, Timers,
   Loot, Player, Roll Speed, Gold Bonus…), synergy families and tags (Team 7, Egoist, Quincy Blood, Ghoul…),
   raids and places (11th Ward, Night City World, Crimson Gate, Egypt), ranks (Bronze … Grandmaster, Challenger),
   "Auto Stop", "Full Borg", "Build max" button meaning (see glossary), "DPS", "SPA", "DOT", "PV" → HP.
5. Numbers: adapt to the language.
   - English: decimal point (1.5, 12.5%, ×1.25, ¥2.38K), no space before % (15%), thousands with a comma (70,000).
   - Spanish: decimal comma (1,5 · ×1,25 · ¥2,38K), a space before % (15 %), thousands with a space or a dot (70 000).
   - Portuguese (Brazil): decimal comma (1,5 · ×1,25), no space before % (15%), thousands with a dot (70.000).
   - Dates: English "November 20, 2026", Spanish "20 de noviembre de 2026", Portuguese "20 de novembro de 2026".
6. French « quotes »: English “…”, Spanish «…», Portuguese “…”. A French space before `:` disappears.
7. Tone: very simple, short, friendly, like a gamer guide for young players. French "tu" → English "you",
   Spanish "tú", Portuguese "você". No new information, no jokes, nothing removed. Stay neutral: it is a fan site.

## Glossary (French → English · Spanish · Portuguese)
- perso(s) → unit(s) · unidad(es) · unidade(s) — the game calls them "Units". "{n} perso" = singular, "{n} persos" = plural.
- étoiles / ★ → stars · estrellas · estrelas
- mutation → mutation · mutación · mutação ; trait → trait · trait · trait (players use the English word)
- accessoire(s) → accessory/accessories · accesorio(s) · acessório(s) ; pièce du haut / du bas → top piece / bottom piece
  · pieza de arriba / de abajo · peça de cima / de baixo ; set → set ; case « Relic » → “Relic” slot · casilla «Relic» · espaço “Relic”
- Dégâts → Damage · Daño · Dano ; Chance crit → Crit Chance · Prob. de crítico · Chance de crítico ;
  Dégâts crit → Crit Damage · Daño crítico · Dano crítico ; Cooldown → Cooldown ;
  Cooldown capacité → Ability Cooldown · Enfriamiento de habilidad · Recarga da habilidade ; Dégâts DOT → DOT Damage · Daño DOT · Dano DOT
- coup critique / crit → critical hit / crit · golpe crítico / crítico · acerto crítico / crítico
- temps entre 2 attaques → time between attacks · tiempo entre ataques · tempo entre ataques ; vitesse d'attaque → attack speed · velocidad de ataque · velocidade de ataque
- capacité (active) → (active) ability · habilidad (activa) · habilidade (ativa) ; recharge de la capacité → ability cooldown ; passif → passive · pasiva · passiva
- DPS affiché → displayed DPS · DPS mostrado · DPS exibido (the DPS number the game shows above the unit)
- DPS nu → base DPS · DPS base · DPS base (unit at 0★ with nothing equipped) ; DPS max → max DPS
- Build max (button / idea: best possible build) → Max build · Build máximo · Build máximo
- tirage(s) → roll(s) · tirada(s) · giro(s) ; invocation → summon · invocación · invocação ; pitié → pity · pity · pity
- météo → weather · clima · clima ; Tour infinie → Infinite Tower (keep English in all languages) ; raid → raid ; boutique → shop · tienda · loja
- arbre de compétences / arbre → skill tree / tree · árbol de mejoras / árbol · árvore de melhorias / árvore ;
  arbre de prestige → prestige tree · árbol de prestigio · árvore de prestígio ;
  améliorations (menu Upgrades) → upgrades (Upgrades menu) · mejoras (menú Upgrades) · melhorias (menu Upgrades)
- or (¥) → gold (¥) · oro (¥) · ouro (¥) ; chance (luck) → luck · suerte · sorte ; points de prestige → prestige points · puntos de prestigio · pontos de prestígio
- team / créateur de team → team / team builder · equipo / creador de equipos · time / criador de times
- voisins → neighbors (units placed right next to it) · vecinos · vizinhos ; famille de synergie → synergy family · familia de sinergia · família de sinergia
- poser un perso (dans la base) → place a unit · colocar · colocar ; place vide → empty slot · hueco vacío · espaço vazio
- PV → HP ; boss → boss ; kill → kill
- Trello officiel → official Trello
- Tab names (use the same words everywhere, e.g. "Change it in the Tree tab"):
  Simulateur → Simulator · Simulador · Simulador ; Team → Team · Equipo · Time ; Persos → Units · Unidades · Unidades ;
  Index → Index · Índice · Índice ; Objets → Items · Objetos · Itens ; Mutations → Mutations · Mutaciones · Mutações ;
  Traits → Traits · Traits · Traits ; Arbre → Tree · Árbol · Árvore ; Prestiges → Prestiges · Prestigios · Prestígios
- Mode créatif → Creative mode · Modo creativo · Modo criativo
- En combat, au mieux → In combat, at best · En combate, en el mejor caso · Em combate, no melhor caso
- Simulateur Defeat Anime RNG (site title) → Defeat Anime RNG Simulator · Simulador de Defeat Anime RNG · Simulador de Defeat Anime RNG
- Langue : (screen-reader label before the language code) → Language: · Idioma: · Idioma:
