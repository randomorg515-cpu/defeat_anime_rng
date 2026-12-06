/* ---------------- règles du jeu ----------------
   Traits, mutations et accessoires : chiffres lus dans la base de données du jeu
   (TraitDatabase, MutationDatabase, AccessoryDatabase) le 20/11/2026. Étoiles : Trello officiel. */
var ETOILES = [1, 1.5, 2.1, 2.8, 3.0, 3.3];
/* dmg : dégâts ×dmg · vit : le temps entre 2 attaques est divisé par vit
   cc : + % chance crit · cdm : un coup critique fait ×cdm de plus
   acd : − % recharge de la capacité (acdLibre : sans limite) · special : pas dans les tirages normaux */
var MUTATIONS = [
  { id: "none", nom: "Aucune", dmg: 1, txt: "Pas de bonus", pour: "—", ou: "" },
  { id: "seraph", nom: "Seraph", dmg: 3, vit: 1.15, txt: "+15 % vitesse d'attaque", pour: "Tous les persos qui tapent beaucoup.", ou: "Météo Evangelion : 10 % · Dreamscape : 3,3 %", g: "S" },
  { id: "genius", nom: "Genius", dmg: 3, cc: 15, cdm: 1.25, txt: "+15 % chance crit · crits ×1,25", pour: "Les builds qui ont déjà beaucoup de crit (Instinct, Berserker, Marksman, stats crit).", ou: "Météo Sakura : 10 % · Dreamscape : 3,3 %", g: "G" },
  { id: "honored", nom: "Honored", dmg: 3, acd: 15, acdLibre: true, txt: "−15 % recharge de la capacité, sans limite", pour: "Les persos qui vivent de leur capacité active.", ou: "Météo Celestial : 10 % · Dreamscape : 3,3 %", g: "H" },
  { id: "angelic", nom: "Angelic", dmg: 2.5, vit: 1.1, txt: "+10 % vitesse d'attaque", pour: "Version faible de Seraph.", ou: "Météo Evangelion : 15 % · Dreamscape : 5 %", g: "S" },
  { id: "blossom", nom: "Blossom", dmg: 2.5, cc: 10, cdm: 1.15, txt: "+10 % chance crit · crits ×1,15", pour: "Version faible de Genius.", ou: "Météo Sakura : 15 % · Dreamscape : 5 %", g: "G" },
  { id: "astral", nom: "Astral", dmg: 2.5, acd: 10, txt: "−10 % recharge de la capacité", pour: "Version faible de Honored.", ou: "Météo Celestial : 15 % · Dreamscape : 5 %", g: "H" },
  { id: "diamond", nom: "Diamond", dmg: 2, txt: "Rien d'autre que les dégâts", pour: "En attendant une mutation de météo.", ou: "Sans météo : 2,5 %" },
  { id: "gold", nom: "Gold", dmg: 1.5, txt: "Rien d'autre que les dégâts", pour: "En attendant une mutation de météo.", ou: "Sans météo : 5 %" },
  { id: "psychic", nom: "Psychic", dmg: 3.5, special: true, txt: "Rien d'autre que les dégâts (la plus forte)", pour: "Tous, si tu l'as.", ou: "Pas dans les tirages normaux" },
  { id: "godspeed", nom: "Godspeed", dmg: 2, special: true, txt: "Rien d'autre que les dégâts", pour: "—", ou: "Pas dans les tirages normaux" },
  { id: "ignited", nom: "Ignited", dmg: 1.5, special: true, txt: "Rien d'autre que les dégâts", pour: "—", ou: "Pas dans les tirages normaux" }
];
MUTATIONS.forEach(function (m) { if (!m.vit) m.vit = 1; if (!m.cdm) m.cdm = 1; m.cc = m.cc || 0; m.acd = m.acd || 0; m.g = m.g || ""; });
var MUT = {}; MUTATIONS.forEach(function (m) { MUT[m.id] = m; });
var GROUPES_MUT = { G: "Genius / Blossom", S: "Seraph / Angelic", H: "Honored / Astral" };

/* dmg : + % dégâts · spd : % sur le temps entre 2 attaques (−30 = 30 % plus court)
   cc / cd : + % chance crit / dégâts crit · acd : − % recharge de la capacité
   boss / bas : + % contre les boss / les ennemis sous 50 % de PV (seulement en combat) */
var TRAITS = [
  { id: "none", nom: "Aucun" },
  { id: "instinct", nom: "Instinct", rar: "Secret", chance: 0.01, pitie: 15000, dmg: 150, spd: -30, cc: 25, cd: 50, acd: 15 },
  { id: "psychic", nom: "Psychic", rar: "Secret", chance: 0.02, pitie: 7500, dmg: 125, spd: -35, cc: 15, cd: 30, acd: 30, autre: "Il faut ce trait pour faire évoluer Mab en Mab (100%)." },
  { id: "berserker", nom: "Berserker", rar: "Mythic", chance: 0.1, pitie: 1500, dmg: 100, cc: 25, cd: 50, autre: "Quand il tue, les dégâts en trop passent sur un ennemi proche (30 studs)." },
  { id: "limitless", nom: "Limitless", rar: "Mythic", chance: 0.25, pitie: 600, dmg: 75, spd: -25, autre: "Toutes les 10 attaques : −3 s sur la recharge de sa capacité." },
  { id: "hollow", nom: "Hollow", rar: "Mythic", chance: 0.4, pitie: 375, dmg: 60, autre: "+50 % de dégâts sur ses dégâts dans le temps (brûlure, saignement…)." },
  { id: "awakened", nom: "Awakened", rar: "Mythic", chance: 0.5, pitie: 300, dmg: 50, boss: 35, autre: "+35 % de dégâts contre les boss." },
  { id: "midas", nom: "Midas", rar: "Legendary", chance: 1, dmg: 30, autre: "Un ennemi tué a 3 % de chance de donner 2 fois plus d'or et d'XP." },
  { id: "blitz", nom: "Blitz", rar: "Legendary", chance: 3, spd: -30 },
  { id: "marksman", nom: "Marksman", rar: "Legendary", chance: 6, cc: 35, cd: 40 },
  { id: "assassin", nom: "Assassin", rar: "Legendary", chance: 9, dmg: 20, bas: 20, autre: "+20 % de dégâts contre les ennemis sous 50 % de PV." },
  { id: "precise", nom: "Precise", rar: "Rare", chance: 26.57, cc: 20 },
  { id: "superior", nom: "Superior", rar: "Rare", chance: 26.57, dmg: 10 },
  { id: "swift", nom: "Swift", rar: "Rare", chance: 26.57, spd: -10 }
];
TRAITS.forEach(function (t) { ["chance", "pitie", "dmg", "spd", "cc", "cd", "acd", "boss", "bas"].forEach(function (k) { if (typeof t[k] !== "number") t[k] = 0; }); t.rar = t.rar || ""; t.autre = t.autre || ""; });
var TR = {}; TRAITS.forEach(function (t) { TR[t.id] = t; });

/* Coups critiques : le DPS affiché par le jeu les compte en moyenne.
   Un crit fait (1 + dégâts crit de base) × (1 + bonus de dégâts crit) × mutation.
   Base du Trello : 10 % de chance, 25 % de dégâts (l'Index du jeu affiche bien DPS × 1,025). */
var CRIT_FIXE = { "Bald (Serious)": 50 }; // son passif : 50 % de crit qui ne peut pas monter

var MAINS = [
  { id: "", nom: "Aucune" },
  { id: "dmg", nom: "Dégâts", en: "Damage Buff", effet: "+ % de dégâts sur chaque coup", main: true },
  { id: "cdr", nom: "Cooldown", en: "Cooldown Reduction", effet: "Moins de temps entre 2 attaques", main: true },
  { id: "cd", nom: "Dégâts crit", en: "Crit Damage", effet: "Les coups critiques font plus mal", main: true }
];
var SUBS = [
  { id: "", nom: "Aucune" },
  { id: "cc", nom: "Chance crit", en: "Crit Chance", effet: "Plus de coups critiques", main: true },
  { id: "acd", nom: "Cooldown capacité", en: "Ability CD Reduction", effet: "La capacité active revient plus vite", main: false },
  { id: "dot", nom: "Dégâts DOT", en: "DOT Damage Buff", effet: "Brûlures, saignements… font plus mal", main: false }
];
var SETS = [
  { id: "union", nom: "Union", haut: "Union Helmet", bas: "Union Wings", rar: "Secret", fr: "+10 % de dégâts Physiques", ou: "Craft : Secret Essence + Grimoire", compte: "Oui, si le perso est Physique" },
  { id: "emperor", nom: "Emperor", haut: "Emperor Hat", bas: "Emperor Sword", rar: "Secret", fr: "+10 % de dégâts Magiques", ou: "Craft : Secret Essence + Blaze", compte: "Oui, si le perso est Magique" },
  { id: "berserker", nom: "Berserker", haut: "Berserker Helmet", bas: "Berserker Armor", rar: "Cosmic", fr: "Dégâts ×1,5, mais plus aucun coup critique. Sur Slayer, les 2 pièces se bloquent et il évolue pour toujours en Slayer (Berserk).", ou: "Craft : Cosmic Essence + Cursed Iron", compte: "Oui (×1,5, sans crit)" },
  { id: "pirate", nom: "Pirate", haut: "Pirate Earring", bas: "Pirate Coat", rar: "Secret", fr: "+10 % de dégâts contre les boss", ou: "Craft : Secret Essence + Sand Crystal", compte: "Non, seulement contre un boss", combat: 10 },
  { id: "ken", nom: "Ken", haut: "Ken Mask", bas: "Ken Kagune", rar: "Mythic", fr: "Quand il fait saigner (Bleed ou Hemorrhage) : +10 % de dégâts pendant 10 s (ne se cumule pas)", ou: "RC Cells Shop, ou raid 11th Ward en Hard+", compte: "Non, seulement en combat", combat: 10 },
  { id: "jason", nom: "Jason", haut: "Jason Mask", bas: "Jason Kagune", rar: "Rare + Legendary", fr: "Persos « Ghoul » : +1 % de dégâts crit par kill (max +20 %, ne se perd jamais)", ou: "Butin du raid 11th Ward (Medium)", compte: "Non, seulement en combat", combatCd: 20 },
  { id: "sorcerer", nom: "Sorcerer", haut: "Sorcerer Glasses", bas: "Sorcerer Uniform", rar: "Divine", fr: "Quand sa capacité active fait un contrôle : +20 % de dégâts pendant 10 s (recharge 20 s)", ou: "Craft : Divine Essence + Cursed Orb", compte: "Non, seulement en combat", combat: 20 },
  { id: "crimson", nom: "Crimson", haut: "Crimson's Helmet", bas: "Crimson's Armor", rar: "Divine", fr: "Quand il invoque : +10 % de dégâts pendant 10 s (max +30 %)", ou: "Shadow Energy Shop, ou raid Crimson Gate en rang A+", compte: "Non, seulement en combat", combat: 30 },
  { id: "fireman", nom: "Fireman", haut: "Fireman Hat", bas: "Fireman Jacket", rar: "Legendary", fr: "Ses brûlures font +15 % de dégâts", ou: "Craft : Legendary Essence + Blaze", compte: "Non (brûlures)" },
  { id: "rio", nom: "Rio", haut: "Rio's Headband", bas: "Rio's Belt", rar: "Divine", fr: "Ses invocations ont +25 % de PV (recharge 10 s)", ou: "Blood Vial Shop, ou raid Egypt en Hard+", compte: "Non (invocations)" },
  { id: "streetkid", nom: "Streetkid", haut: "Streetkid's Jacket", bas: "Streetkid's Sandevistan", rar: "Cosmic", fr: "Les buffs qu'il reçoit sont ×1,2", ou: "12,5 % de chance au raid Night City World", compte: "Non (buffs d'alliés)" },
  { id: "joseph", nom: "Joseph", haut: "Joseph's Hat", bas: "Joseph's Hermit Purple", rar: "Rare", fr: "Ses kills donnent ×1,1 XP et ×1,1 or", ou: "Butin du raid Egypt (Medium)", compte: "Non (XP et or)" }
];
var SET = {}; SETS.forEach(function (s) { SET[s.id] = s; });
/* v : + % de dégâts (le jeu écrit DamageMultiplier = 1 + v/100). Case « Relic », sauf l'Egg qui prend la place du haut. */
var SPECIAUX = {
  daggers: [{ id: "daggers", nom: "Junwo's Daggers", pour: "Junwo (Monarch)", v: 100, rar: "Cosmic", effet: "Améliore Shadow Servants (recharge 105 s) : invoque Ant et Crimson pendant 35 s, plus 5 soldats de l'ombre.", ou: "Craft : Cosmic Essence + Shadow Soul + The System" }],
  cape: [{ id: "cape", nom: "Choi's Cape", pour: "Choi", v: 175, rar: "Divine", effet: "Flame Annihilation passe à 200 % (recharge 180 s). Ses attaques brûlent (3 × 10 %).", ou: "Craft : Divine Essence + Flaming Soul" }],
  key: [{ id: "key", nom: "Basement Key", pour: "Ereh", v: 175, rar: "Divine", effet: "Ses titans affaiblissent : les ennemis prennent +5 % de dégâts Magiques ou Physiques pendant 5 s.", ou: "Craft : Divine Essence + Research Note" }],
  wings: [{ id: "wings", nom: "Uwu's Wings", pour: "UwU", v: 350, rar: "Divine", effet: "Rien d'autre que les dégâts.", ou: "Guild Shop : 1500 Guild Coins" }],
  mask: [{ id: "mask", nom: "Cifer Mask", pour: "Quiora", v: 750, rar: "Secret", effet: "Segunda Etapa : il se transforme 45 s et ses attaques font 125 %.", ou: "Craft : Secret Essence + Portal" }],
  egg: [
    { id: "egg", nom: "Egg", pour: "Griffon", v: 0, rar: "Secret", haut: true, effet: "Prend la place de la pièce du haut. Gagne 1 sacrifice par ennemi tué avec sa marque. À 1000 sacrifices, il devient le Completed Egg.", ou: "Tour infinie, vagues 150+" },
    { id: "cegg", nom: "Completed Egg", pour: "Griffon", v: 0, rar: "Cosmic", haut: true, effet: "Prend la place de la pièce du haut. Sert à faire évoluer Griffon en Griffon (Dark).", ou: "Egg arrivé à 1000 sacrifices" }
  ]
};
