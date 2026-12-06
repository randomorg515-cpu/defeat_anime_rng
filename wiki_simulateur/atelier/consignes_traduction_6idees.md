# Translation brief — 6 new features (only the NEW texts)

## What changed
The fan site (see `consignes_traduction.md`) got 6 new features:
- **"Quoi améliorer en premier ?"** ("What to upgrade first?") on the "Mes persos" page: the site tries each upgrade on the
  units of the visitor's team (one more star, a better trait, a better mutation, the account upgrades Unit Damage and
  Unit Crit Chance) and lists what raises the team's damage the most. In the Infinite Tower mode, what raises the
  control meter ("Jauge de contrôle") comes first.
- **"Combien de Trait Shards ?"** ("How many Trait Shards?") on the Traits page: the visitor ticks the trait(s) they want;
  the site computes how many rolls ("tirages") are needed, with the game's chances and pity ("pitié"). 1 roll = 1 Trait Shard.
- **Compare two builds** in the simulator: "Build actuel" = the build being edited now (current build);
  "Build gardé" = a build the visitor saved before (saved build). "Comparer" = compare button.
- **Several saved teams** in the team builder ("Mes teams enregistrées"): each has a name; buttons Charger (load),
  Remplacer (replace it with the team shown now), Supprimer (delete). The chip "affichée" means: this saved team is the
  one shown now in the builder.
- **Search** at the top of every page (placeholder, results list). The "/" key puts the cursor in it.
- **The site can be installed on a phone** (home screen) and opens without internet.

All the other texts are already translated. You translate **only the 87 ids listed in `a_traduire.json`**
(`{id, fr, ou}`; `ou` is context only).

## What to do
1. Read `consignes_traduction.md` (hard rules, number formats, tone, glossary). For `de`, `ru`, `pt` also read
   `consignes_traduction_2.md`. Everything there applies (informal "you", like the rest of the site).
2. Open your language file `trad_<lang>.json` (`{id: translation}`), **keep every existing translation**, and add the
   translations of all 87 ids of `a_traduire.json`. Save with Python `json.dump(d, f, ensure_ascii=False, indent=1)`.
3. Run `python -I verifier_trad.py <lang>` in this folder and fix every ERREUR until it prints `OK`.
   Read the ALERTE lines (text left in French by mistake).
4. Do not edit or create any other file: other translators work on the other languages at the same time.
   Do not open web pages.

## Reuse your file's existing words
Before translating, look in your file for how these French words are already translated, and reuse the same word:
"perso(s)", "team", "tirage(s)" (a roll), "Pitié" (pity), "Mes persos", "Jauge de contrôle", "Builds gardés",
"créateur de team", "Tour infinie", "Arbre" (the tab name), "Mutation", "Trait", "Fiche", "DPS affiché",
"Stats principales", "Accessoire spécial", "Boosts en combat", "Étoiles", "Accessoires".

## Glossary (French → English · Spanish · Portuguese BR · Portuguese PT · German · Russian)
- Quoi améliorer en premier ? → What to upgrade first? · ¿Qué mejorar primero? · O que melhorar primeiro? · O que melhorar primeiro? · Was zuerst verbessern? · Что улучшить в первую очередь?
- Combien de Trait Shards ? → How many Trait Shards? · ¿Cuántos Trait Shards? · Quantos Trait Shards? · Quantos Trait Shards? · Wie viele Trait Shards? · Сколько Trait Shards?
- Build actuel / Build gardé → Current build / Saved build · Build actual / Build guardado · Build atual / Build salvo · Build atual / Build guardado · Aktueller Build / Gespeicherter Build · Текущий билд / Сохранённый билд
- Comparer / Comparaison → Compare / Comparison · Comparar / Comparación · Comparar / Comparação · Comparar / Comparação · Vergleichen / Vergleich · Сравнить / Сравнение
- pareil (chip: same DPS as the current build) → same · igual · igual · igual · gleich · одинаково
- Mes teams enregistrées → My saved teams (keep your file's word for "team")
- Charger / Remplacer / Supprimer → Load / Replace / Delete · Cargar / Reemplazar / Eliminar · Carregar / Substituir / Excluir · Carregar / Substituir / Eliminar · Laden / Ersetzen / Löschen · Загрузить / Заменить / Удалить
- affichée (chip, the saved team shown now; feminine because "team" is feminine in French) → shown · mostrada · exibida · mostrada · angezeigt · показана
- Team {mode} {n} (default name of a saved team, e.g. "Team Raid 2") → use your file's word for "team" + {mode} {n}
- Installer le site → Install the site · Instalar el sitio · Instalar o site · Instalar o site · Website installieren · Установить сайт
- écran d'accueil (phone home screen) → home screen · pantalla de inicio · tela de início · ecrã principal · Startbildschirm · главный экран
- « Sur l'écran d'accueil » (the exact iPhone menu item, keep the quotes of your language) → “Add to Home Screen” · «Añadir a pantalla de inicio» · “Adicionar à Tela de Início” · “Adicionar ao ecrã principal” · „Zum Home-Bildschirm“ · «На экран „Домой“»
- appli (an app on the phone) → app · app · app · aplicação · App · приложение
- Ton compte / Amélioration du compte (account upgrade, counts for all units) → Your account / Account upgrade · Tu cuenta / Mejora de la cuenta · Sua conta / Melhoria da conta · A tua conta / Melhoria da conta · Dein Konto / Konto-Verbesserung · Твой аккаунт / Улучшение аккаунта
- Où l'avoir : {ou} → Where to get it: {ou} (reuse your file's wording if it already has "Où l'avoir")
- Keep in English, exactly: Trait Shard(s), Unit Damage, Unit Crit Chance, Update 14, Raid Kaneki, Tour (only inside the
  placeholder example "ex : Tour, Raid Kaneki", where it is a team name: translate it like your file's short name of the
  Infinite Tower, or keep "Tower"), luck, OK.

## Placeholders in the new texts
`{a}`, `{b}`, `{v}`, `{n}`, `{nom}`, `{mode}`, `{ou}` — keep them all, exactly. The arrow `→` stays.
No new plural pairs in this batch (Russian: normal text, no `|`).
