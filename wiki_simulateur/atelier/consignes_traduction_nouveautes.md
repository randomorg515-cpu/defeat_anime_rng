# Translation brief — new features (only the NEW texts)

## What changed
The fan site (see `consignes_traduction.md`) got 4 new features:
- a **"Mes persos"** page ("My units"): the visitor ticks the units they own, with their stars, mutation and trait.
  The team builder and the Index page can then use only those units ("Seulement mes persos" = "Only my units").
  A button on each unit sheet says "Je l'ai" ("I have it").
- a **control meter** ("Jauge de contrôle") in the team builder: the % of time one enemy is stopped or walks back,
  with the game's CC Lockout rules. "L'ennemi reste sur la carte" = how long that enemy stays on the map (a select:
  30 s, 1 min…).
- **share links**: buttons copy a link to your build, your team or your list of units ("ta liste"). Opening the link
  loads it; a banner offers to undo.
- a **"Nouveautés"** page ("What's new"): changes of the game's Update 14 and of the site.

All the other texts are already translated. You translate **only the 76 ids listed in `a_traduire.json`**
(`{id, fr, ou}`; `ou` is context only).

## What to do
1. Read `consignes_traduction.md` (hard rules, number formats, tone, glossary). For `de`, `ru`, `pt` also read
   `consignes_traduction_2.md`. Everything there applies (informal "you", like the rest of the site).
2. Open your language file `trad_<lang>.json` (`{id: translation}`), **keep every existing translation**, and add the
   translations of all 76 ids of `a_traduire.json`. Save with Python `json.dump(d, f, ensure_ascii=False, indent=1)`.
3. Run `python -I verifier_trad.py <lang>` in this folder and fix every ERREUR until it prints `OK`.
   Read the ALERTE lines (text left in French by mistake).
4. Do not edit or create any other file: other translators work on the other languages at the same time.
   Do not open web pages.

## Glossary (French → English · Spanish · Portuguese BR · Portuguese PT · German · Russian)
Use the same word for "perso(s)" as your file already does (units · unidades · unidades · unidades · Einheiten · юниты).
- Mes persos (page name and menu) → My units · Mis unidades · Minhas unidades · As minhas unidades · Meine Einheiten · Мои юниты
- Seulement mes persos → Only my units · Solo mis unidades · Só minhas unidades · Só as minhas unidades · Nur meine Einheiten · Только мои юниты
- Je l'ai (toggle button) → I have it · Lo tengo · Eu tenho · Tenho · Hab ich · Есть у меня
- Nouveautés (page name and menu) → What's new · Novedades · Novidades · Novidades · Neuigkeiten · Что нового
- Jauge de contrôle → Control meter · Medidor de control · Medidor de controle · Medidor de controlo · Kontrollanzeige · Шкала контроля
- lien (de partage) → link · enlace · link · link (ligação) · Link · ссылка ; copier le lien → copy the link
- ma / ta liste (the visitor's list of owned units) → my / your list · mi / tu lista · minha / sua lista · a minha / a tua lista · meine / deine Liste · мой / твой список
- coché(s) / cocher / décocher → ticked / tick / untick (or checked) — use the natural word of your language for a checkbox
- Recul (control that pushes enemies back, the game's "Walking Backwards") → reuse your file's word for "Recul"
- Prise de Griffon (Griffon (Light)'s ability that grabs every enemy and holds it) → Griffon's grab · Agarre de Griffon · Agarrão do Griffon · Agarrão do Griffon · Griffons Griff · Захват Griffon
- Ralenti en plus (extra time the enemy is only slowed) → Also slowed · Además ralentizado · Também lento · Também abrandado · Zusätzlich verlangsamt · Ещё замедлен
- avatar (the player's own character, who holds swords) → avatar in every language (аватар)
- roue des tickets → ticket wheel · ruleta de tickets · roleta de tickets · roleta de bilhetes · Ticket-Rad · колесо билетов
- kills ou assists → kills or assists (keep these two gaming words, ru: убийств или ассистов)
- Dates: « 24 novembre 2026 » → November 24, 2026 · 24 de noviembre de 2026 · 24 de novembro de 2026 · 24 de novembro de 2026 · 24. November 2026 · 24 ноября 2026 (same for 22 and 20 novembre)
- Keep in English, exactly: Time Stop, Stun / Freeze, CC Lockout, Infinite Tower, Update 14, Demon Slayer, Slayer,
  Marked, Snake, Wind, Tonjira (Sun), Snake (Marked), Wind (Marked), Tonjira (Marked), Blaze Sword, Ken, Bleed,
  Hemorrhage, Laceration, Astral, Honored, Discord, Index, Gameplay, OK.
- "Monde" (page name, in one sentence) → reuse your file's translation of the menu name "Monde".
- "Limitée" (sword rarity) → reuse your file's translation of "Limitée".

## Placeholders in the new texts
`{nom}`, `{mode}`, `{n}`, `{m}`, `{liste}` — keep them all, exactly.

## Russian plurals (new pair)
`({n} perso coché)` / `({n} persos cochés)`: write the same 3 forms in both texts of the pair, as in
`consignes_traduction_2.md`: `(…для 1…|…для 2-4…|…для 5+…)`, each form with its own brackets, e.g.
`({n} юнит отмечен)|({n} юнита отмечено)|({n} юнитов отмечено)`. Other languages: normal singular and plural.
