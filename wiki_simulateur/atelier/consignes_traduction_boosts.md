# Translation brief — "Combat boosts" additions (only the NEW texts)

## What changed
The simulator now has a **Boosts en combat** (combat boosts) panel: sliders for a unit's bars and stacks (Hunger,
Spin Up, Bloodlust…), checkboxes for its active ability or form (Sword of Light, Slayer Mark…), and a list of the units
that boost their allies (Tote, Meeku, Johi…) with a checkbox each. The team builder got the same settings under each
placed unit, and a "units that boost the others" list with an "Add to the team" button.

Translate **only the ids listed in `a_traduire.json`** (143 texts). Everything else is already translated.

## What to do
1. Follow `consignes_traduction.md` (hard rules, number formats, tone, glossary). For `de`, `ru`, `pt` also
   `consignes_traduction_2.md`, and for every language the glossary of `consignes_traduction_u14.md`.
2. In `trad_<lang>.json`: keep every existing translation, add all ids of `a_traduire.json`, delete the ids that are
   not in `textes_fr.json` any more (3 old texts). Save with `json.dump(d, f, ensure_ascii=False, indent=1)`.
3. Run `python -I verifier_trad.py <lang>` until it prints `OK`. Touch no other file; no web pages.

## Context and glossary
- Boosts en combat → Combat boosts · Mejoras en combate · Boosts em combate · Boosts em combate · Kampf-Boosts · Бонусы в бою
- barre → bar ; cumuls (after a number on a slider: "3 / 6 cumuls") → stacks ; palier(s) → tier(s)
- Capacité (label in front of an ability name, "Capacité · Sword of Light") → Ability ; capacité active → active ability
- voisin(s) → neighbor(s) (unit placed right next to it) ; « à {n} cases » → "within {n} tiles" ; posé(s) → placed
- lien (+ English bond name: "Lien Ant's Loyalty (Ant posé)") → Bond (keep the bond name in English)
- amplificateur → amplifier ; dégâts subis → damage taken
- Keep in English: unit names, ability / passive / form / bar names (Hunger, Spin Up, Get Excited!, Bloodlust, Hype,
  Score, Wisteria, Rotation, Scan, Resurreccion, Cyberpsycho, Immunoblocker, Sandevistan, Slayer Mark, Kaburamaru,
  Rinnegan, Sage Mode, Limit Break, Destroyer Mode, Predator Eye, Herbal Tea, Booster, Love Train, Ninth Form,
  Time Experience, Star Platinum's…, Anger / Rejection / Animosity / Ecstasy, Mana Emission…), status names
  (Fear, Vulnerable, Broken, Exposed, Bleed), synergy names and tags (Shadow Army, Dungeon Experts, The Pillars,
  Demon Corps, Ball Race, Team 7, Quincy Blood, Leveling, Hashira, Slayer, Egoist, Hunter Mark, Edgerunner,
  Sternritter, Adventurer's Party, Super Warriors), "Elite", "Boss".
- Short fragments shown right after a number (the code writes "+15 %" then the fragment): `de dégâts` → "damage",
  `de vitesse d'attaque` → "attack speed", `de chance de crit` → "crit chance", `de dégâts crit` → "crit damage",
  `de temps entre 2 attaques` → "time between attacks", `de dégâts subis par l'ennemi` → "damage taken by the enemy",
  `amplificateur` → "amplifier". Write them so "+15% damage" reads naturally in your language (German "Schaden",
  Russian "урона"/"скорости атаки"…, no article).
- `{nom}` is a unit name, `{v}` / `{c}` numbers, `{n}` a number, `{tag}` a family tag. Keep them all.
