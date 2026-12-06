# Translation brief — Update 15 additions (only the NEW texts)

## What changed
The game got its Update 15 ("Crossover" event). The fan site (see `consignes_traduction.md`) now has:
- 5 new units of the **Crossover** family: 4A, Uhato, Love, Phantom, Vincent, each with two tips
  ("perso X : à quoi il sert" = what the unit does, "perso X : conseil" = how to get it + advice);
- a new "Update 15" block on the **News** page and a dated line in "New on the site";
- one changed sentence on the **World** page (Infinite Tower seasons: Champion unit + trophies);
- two Tonjira tips changed ("2 copies" became "1 copie": evolutions now need 1 copy).

All the other texts are already translated. You translate **only the ids listed in `a_traduire.json`**
(37 texts, `{id, fr, ou}`; `ou` is context only).

## What to do
1. Read `consignes_traduction.md` (hard rules, number formats, tone, glossary). For `de`, `ru`, `pt` also read
   `consignes_traduction_2.md`. Everything there applies. Look at how similar texts are already translated in your
   `trad_<lang>.json` (for example the Update 14 block of the News page: ids t1245–t1262, and the tips of
   Sound, Thunder, Snake: ids around t1050–t1070) and keep the same words.
2. Open your language file `trad_<lang>.json` (`{id: translation}`), **keep every existing translation**, and add
   the translations of all 37 ids of `a_traduire.json`. Save with Python
   `json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)`.
3. Run `python -I verifier_trad.py <lang>` in this folder and fix every ERREUR until it prints `OK`.
   Read the ALERTE lines (text left in French by mistake).
4. Do not edit or create any other file: other translators work on the other languages at the same time.
   Do not open web pages.

## New glossary (French → English · Spanish · Portuguese BR · Portuguese PT · German · Russian)
- Crossover, Crossover Express, Crossover Capsule, Express Pass, Pod, Laser, Wave, Slow, P Shield, Self Destruct,
  Love Bites, Nox Nostra, Sanguine Retreat, Rake, Nightveil, Arcana names (The World…), Pyro, Judgement Cut,
  Judgement Cut End, Spawn Rate, Trait Shard(s), Star Shard(s), Limited Essence, Cosmic Crate, Divine Crate,
  Seraph / Honored / Genius, CC Lockout → game names: keep them in English, exactly.
- Champion (the new rarity) → keep "Champion" (game name) in every language.
- passe Express → Express Pass (keep the game name); passe gratuit / passe premium → free track / premium track
  (translate naturally: pase gratuito / premium, passe grátis / premium, kostenloser / Premium-Pass, бесплатный / премиум пропуск).
- passe de combat → Battle Pass · Pase de batalla · Passe de Batalha · Passe de Batalha · Battle Pass · боевой пропуск
- palier (of a pass) → tier · nivel · nível · nível · Stufe · уровень
- trophée(s) / boutique des trophées → Trophy / Trophy Shop (game names: keep "Trophy Shop" in English, the word
  "trophées" alone may be translated: trofeos, troféus, troféus, Trophäen, трофеи)
- cadeaux du jour → daily rewards (already in the glossary)
- chauves-souris → bats · murciélagos · morcegos · morcegos · Fledermäuse · летучие мыши
- Arcanes → Arcana (game word) · Arcanos · Arcanos · Arcanos · Arkana · Арканы
- mi-chemin de la base → halfway to the base · a mitad de camino de la base · no meio do caminho até a base ·
  a meio caminho da base · auf halbem Weg zur Basis · на полпути к базе
- relance(s) (Judgement Cut re-triggering itself) → re-trigger(s) · reactivación · reativação · reativação ·
  erneute Auslösung · повторное срабатывание
- 3★ stays 3★. Dates: write them the normal way for your language ("December 20, 2026", "20 de diciembre de 2026"…).
