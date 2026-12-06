# Brief — translate the game's English ability texts into French

## What this is
A public, unofficial French **fan website** for the Roblox game **Defeat Anime RNG** (build simulator + wiki).
Its French version still shows the game's own English texts for unit abilities, passives and synergies.
We want them in **French**. Each line is in `kit_lignes.json` (same folder) as `{id, en, ou, partie}`:
`en` = one English line, `ou` = which unit it belongs to (context only), `partie` = 1 or 2 (which half you do).
Lines come in order: the lines of one unit follow each other, so read neighbours for context.

## What to produce
`jeu_fr_<partie>.json` in that folder: `{ "k0001": "ligne française", ... }` with every id of your `partie`
(only those ids). One French line per English line (no line breaks). Write it with Python
`json.dump(d, f, ensure_ascii=False, indent=1)`. Then run `python -I jeu_fr_outils.py verifier <partie>` and fix
every ERREUR until it prints OK; read the ALERTE lines (lines left in English).

## Rules
1. Same meaning, nothing added, nothing removed. Simple French for young players. Units are « il ».
2. **Keep every number** (the checker compares them). French format: `50 %` (space before %), decimals with a
   comma (`1,5`, `×1,5`), seconds `10 s`. `x2` → `×2`.
3. **Keep in English** (exact spelling): unit names (Ant, Junwo (Monarch), Crusher, Bald (Serious)…), the names of
   abilities, passives, synergies, bonds, forms, transformations, marks, resources and stacks that are written as
   capitalized names (Ant Pierce, Shadow Army, My Liege, Dark Radiance, Resurreccion Energy, Doble Charge, Hype,
   Cosmic Knowledge, Sandevistan, Limit Break…), trait / mutation / set / item names, family tags
   (Monarch Servant, Quincy Blood, Team 7, Egoist…), and "DPS", "DOT", "SPA".
4. Translate common game words:
   - DMG / damage → dégâts ; ATK Speed / attack speed → vitesse d'attaque ; Crit Chance → chance de crit ;
     Crit DMG / Crit Damage → dégâts crit ; Critical Hit / crit → coup critique / crit ; Dodge Chance → chance d'esquive
   - HP → PV ; Boss-Class enemy → ennemi de classe Boss ; Takedown → kill ; enemy / enemies → ennemi(s) ;
     ally / allies → allié(s) ; unit(s) → perso(s) ; placed → posé(s) ; the base → la base ; lane → couloir
   - ability → capacité ; passive → passif ; basic attack → attaque de base ; cooldown → recharge ;
     Follow-Up → coup en plus ; summon → invocation / invoquer ; stack(s) → cumul(s) ; cap → max ; tick(s) → tick(s) ;
     pierce → transpercer ; studs → studs ; target / targeting → cible / ciblage ; AOE → zone
   - Status effects: Burn → Brûlure, Bleed → Saignement, Stun → Étourdissement, Slow → Ralentissement,
     Fear → Peur, Freeze → Gel, Poison → Poison, Knockback → Recul (keep a capital letter when the English has one).
5. Line shapes:
   - `Synergy | Name (Requires 3 X units placed)` → `Synergie | Name (il faut 3 persos X posés)` — always start with
     `Synergie |` and keep the name in English.
   - `Bond | Name (Requires Y placed)` → `Lien | Name (il faut Y posé)` — always start with `Lien |`.
   - A line that is a name followed by `:` (e.g. `Ant Pierce:`) → keep the name, French colon: `Ant Pierce :`.
   - Bullets `- …` keep the `- ` at the start. Lines in parentheses stay in parentheses.
6. Do not open web pages; everything is in the files. Do not edit or create other files in that folder (another
   translator works on the other half at the same time).
