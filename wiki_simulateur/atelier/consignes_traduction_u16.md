# Translation brief — Update 16 additions (only the NEW texts)

## What changed
The game got its Update 16 ("Spiral Rising"). The fan site (see `consignes_traduction.md`) now has:
- 6 new units: Darling, Asumi, Mia, Simo, Simo (Mecha), Simo (Spiral), each with two tips
  ("perso X : à quoi il sert" = what the unit does, "perso X : conseil" = how to get it + advice);
- a new "Update 16" block on the **News** page and a dated line in "New on the site";
- the **World** page: the new World Raid boss Anti-Spiral (it alternates with Crusher), and the **Bounty Board**
  (it replaces the old challenges: daily bounties, Bounty Coins, a Bounty shop);
- the **Shops** page: the weekly **Guild Raid modifiers** (bonus / malus);
- the **team builder**: since Update 16 the same unit can be placed up to 3 times if every copy has a DIFFERENT
  mutation (Meeku and Tote: only once);
- the **simulator**: options for the new units (Aggression, Beast Mode, Synchronization, Klaxosaur Bloodlust,
  Spiral Soulmates bond), and Mia as a booster of summons;
- a new gear set (Driller's) and two new weapons (Mecha Spear, Hand Drill); a new unit source "Quête" (quest).

All the other texts are already translated. You translate **only the ids listed in `a_traduire.json`**
(92 texts, `{id, fr, ou}`; `ou` is context only).

## What to do
1. Read `consignes_traduction.md` (hard rules, number formats, tone, glossary). For `de`, `ru`, `pt` also read
   `consignes_traduction_2.md`. Everything there applies. Look at how similar texts are already translated in your
   `trad_<lang>.json` (for example the Update 15 block of the News page: ids t1396–t1420, the tips of Love,
   Phantom, Vincent: search "Crossover" in your file) and keep the same words.
2. Open your language file `trad_<lang>.json` (`{id: translation}`), **keep every existing translation**, and add
   the translations of all 92 ids of `a_traduire.json`. Save with Python
   `json.dump(d, open(f, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)`.
3. Run `python -I verifier_trad.py <lang>` in this folder and fix every ERREUR until it prints `OK`.
   Read the ALERTE lines (text left in French by mistake).
4. Do not edit or create any other file: other translators work on the other languages at the same time.
   Do not open web pages.

## New glossary (keep in English, exactly: game names)
Spiral Rising, Mecha, Mecha Event, Mecha Coins, Mecha Tickets, Mecha Spear, Hand Drill, Anti-Spiral, World Raid,
Night City, Driller's (set), Driller's Jacket, Driller's Pants, Bounty Board, Bounty Coin(s), Bounty Shop,
Ignis-02, Rosaline, Aggression, Beast Mode, Synchronization, Klaxosaur Bloodlust, Magma Energy, Spiral Power,
Super Spiral Power, Tengen Toppa Spiral Power, Spiral Soulmates, Super Drill Core, Giga Drill Break, Mecha Impact,
Double Boomerang, Blazing Chariot, Space Time Spinning Punch, Slam, Drill Punch, Headbutt, Progressive Knife,
Laceration, Plaza, Mailbox, Star-Up, Limit Break, Guild Raid modifier names (Magic Resistance, Physical Resistance,
Burn Amplified, Bleed Amplified, Summon Amplified, Ability Frenzy, Attack Frenzy, Shielded, Enrage Timer),
unit names (Darling, Asumi, Mia, Simo, Simo (Mecha), Simo (Spiral), Crusher, Meeku, Tote…).
- « quête de Simo » = Simo's quest (translate "quête"); « la Hand Drill » keep the item name.
- « prime » (a bounty on the Bounty Board) → en "bounty", es "recompensa"/"misión de recompensa", br/pt "recompensa",
  de "Kopfgeld", ru "награда" (or "задание с наградой") — be consistent.
- « invocation » = summon (already in the glossary of your file: keep the same word).
- « exemplaire » (one copy of a unit you own) → use the same word already used in your file for t1715–t1719.
