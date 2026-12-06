# Translation brief — Update 14 additions (only the NEW texts)

## What changed
The fan site (see `consignes_traduction.md`) got new pages for the game's Update 14: **Gameplay** (game rules:
summons, stats, crits, cooldowns, elements, status effects, CC lockout, weather, offline gains, enemies, synergies),
**Monde / World** (codes, the 26 zones, raids, raid shops, World Raid, Element Tower, Infinite Tower seasons,
challenges, quests, daily rewards), a **materials / items** list and **crafting** table on the Items page,
an **evolutions** table on the Index page, and 13 new units (Demon Slayer event) with their tips.

All the other texts are already translated. You translate **only the ids listed in `a_traduire.json`**
(313 texts, `{id, fr, ou}`; `ou` is context only).

## What to do
1. Read `consignes_traduction.md` (hard rules, number formats, tone, glossary). For `de`, `ru`, `pt` also read
   `consignes_traduction_2.md`. Everything there applies.
2. Open your language file `trad_<lang>.json` (`{id: translation}`), **keep every existing translation**, add the
   translations of all ids of `a_traduire.json`, and **delete the ids that are not in `textes_fr.json`** any more
   (4 old texts were removed). Save with Python `json.dump(d, f, ensure_ascii=False, indent=1)`.
3. Run `python -I verifier_trad.py <lang>` in this folder and fix every ERREUR until it prints `OK`.
   Read the ALERTE lines (text left in French by mistake).
4. Do not edit or create any other file: other translators work on the other languages at the same time.
   Do not open web pages.

## New glossary (French → English · Spanish · Portuguese BR · Portuguese PT · German · Russian)
- Gameplay (tab) → Gameplay in every language
- Monde (tab) → World · Mundo · Mundo · Mundo · Welt · Мир
- Zones, raids et tours (page title) → Zones, raids and towers (translate naturally)
- zone(s) → zone(s) · zona(s) · zona(s) · zona(s) · Zone(n) · зона(-ы) ; monde 1 / monde 2 → World 1 / World 2 (keep the number)
- règle spéciale (of a zone, the game calls it "gimmick") → special rule · regla especial · regra especial · regra especial · Sonderregel · особое правило
- butin → drops / loot · botín · drop · drop · Beute · добыча ; or par kill → gold per kill
- défi(s) → challenge(s) · desafío(s) · desafio(s) · desafio(s) · Herausforderung(en) · испытание(-я) ; malus → debuff(s)
- quête(s) → quest(s) · misión(es) · missão(ões) · missão(ões) · Quest(s) · квест(ы)
- cadeaux du jour → daily rewards · recompensas diarias · recompensas diárias · recompensas diárias · tägliche Belohnungen · ежедневные награды
- codes actifs → active codes · códigos activos · códigos ativos · códigos ativos · aktive Codes · активные коды
- matériaux → materials · materiales · materiais · materiais · Materialien · материалы ; craft → crafting · fabricación · craft · fabrico · Herstellung · крафт
- évolution / faire évoluer → evolution / evolve · evolución / evolucionar · evolução / evoluir · evolução / evoluir · Entwicklung / entwickeln · эволюция / эволюционировать
- Forme temporaire (how a unit is obtained) → Temporary form · Forma temporal · Forma temporária · Forma temporária · Temporäre Form · Временная форма
- protection (in the CC Lockout section = the lockout time) → lockout · bloqueo · bloqueio · bloqueio · Sperre · блокировка
- Amplificateur(s) (status effect group: the enemy takes more damage) → Amplifier(s) · Amplificador(es) · Amplificador(es) · Amplificador(es) · Verstärker · усилитель(-и)
- Marque(s) → Mark(s) · Marca(s) · Marca(s) · Marca(s) · Markierung(en) · метка(-и)
- Dégâts dans le temps → Damage over time · Daño en el tiempo · Dano ao longo do tempo · Dano ao longo do tempo · Schaden über Zeit · урон со временем
- Keep in English, exactly: Element Tower, World Raid, Night City, Infinite Tower, CC Lockout, Hard CC 1, Hard CC 2,
  Soft CC, Time Stop, Stun, Freeze, Suspended, Walking Backwards, Silenced, Dodged, Target, Auto Ability, Basic, Elite,
  Boss, Blacksmith, Offline (upgrade name), Ability Haste, Ability CD, Crit Chance, Crit Damage, Cooldown, Unit Damage,
  all zone / raid / item / unit / mutation / weather / currency names (Wisteria, Crimson Gate, Tree Hideout,
  Slayer Coins, Trait Shard, Star Shard, Divine Crate, Dungeon, Red Gate, Diamond 1, Kamaboko, Hashira…).
- New units (keep their names): Boar, Snake, Snake (Marked), Blaze, Wind, Wind (Marked), Insect, Tonjira,
  Tonjira (Water), Tonjira (Sun), Tonjira (Marked), Sound, Thunder. In their tips, "Laceration", "Wisteria",
  "Hinokami Kagura", "Ninth Form", "Deteriorate", "Score" are game names: keep them.

## New placeholders
`{d}` (a duration like "2 h", "10 min"), `{t}`, `{e}`, `{s}`, `{p}`, `{k}`, `{z}`, `{r}`, `{g}`, `{m}`, `{f}`, `{sp}`,
`{c}`, `{q}`, `{x}` — keep them all, exactly. `{z}` / `{r}` are often wrapped in `<b>` by the code: keep word order natural.

## Russian plurals (new pairs)
Same rule as `consignes_traduction_2.md` for these pairs: `{n} jour` / `{n} jours`, `{n} joueur max` /
`{n} joueurs max`, `{n} objet affiché` / `{n} objets affichés`, `{n} copie` / `{n} copies` — write the same
3 forms in both texts of a pair: `форма для 1|для 2-4|для 5+`. Other languages: normal singular and plural.
