/* Meilleure mutation (Seraph, Genius ou Honored) de chaque perso, selon le mode de jeu -> mutations_conseil.json
   (fusionné dans les persos par construire.py, champ « mc »).

   Les 3 mutations donnent toutes ×3 dégâts : seul leur effet en plus change le choix.
   - Seraph : +15 % de vitesse d'attaque -> tout ce qui vient des attaques (coups, effets sur coup, contrôles sur coup).
   - Genius : +15 % de chance crit et crits ×1,25 -> tout ce qui peut faire un crit (coups, et la plupart des capacités).
   - Honored : −15 % de recharge de la capacité (en plus de la limite de 50 %) -> capacité plus souvent.
   Pour chaque perso et chaque mutation, on calcule avec le moteur du site (build max) :
   - ses dégâts sur 1 ennemi (coups + capacité sur la cible) et en vagues (capacité de zone sur plusieurs ennemis) ;
   - ses contrôles (étourdir, ralentir, faire reculer) : par la capacité ou par les attaques ;
   - ses buffs d'équipe : par la capacité, par les attaques ou toujours actifs.
   Puis on pèse selon le mode : Tour infinie (les contrôles comptent beaucoup), Zones, Raids, Raid de guilde / World Raid
   (un seul boss : seulement les dégâts sur 1 ennemi et les buffs d'équipe).
   Les capacités sont décrites à la main dans capacites_mut.json (lues dans le texte du jeu).

   node mutations_conseil.js   (après un construire.py : il lit le site fabriqué)
*/
"use strict";
const fs = require("fs"), vm = require("vm"), path = require("path");
const ICI = __dirname;
const SITE = path.join(ICI, "..", "..", "site_simulateur");
const elFaux = () => ({ innerHTML: "", textContent: "", style: {}, classList: { add() {}, remove() {}, toggle() {} }, setAttribute() {}, getAttribute() { return null; }, addEventListener() {}, querySelector() { return null; }, querySelectorAll() { return []; }, appendChild() {}, closest() { return null; } });
const ctx = { console, Math, JSON, Date, Object, Array, String, Number, Boolean, RegExp, Error, isNaN, parseFloat, parseInt, Infinity, NaN,
  navigator: { language: "fr" }, location: { hash: "", search: "", pathname: "/fr/index.html", href: "" }, localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
  document: { documentElement: { lang: "fr", setAttribute() {}, getAttribute() { return "fr"; }, dataset: {} }, getElementById: () => elFaux(), querySelector: () => null, querySelectorAll: () => [], addEventListener() {}, createElement: elFaux, body: elFaux() },
  addEventListener() {}, setTimeout() {}, clearTimeout() {} };
ctx.window = ctx; ctx.self = ctx; vm.createContext(ctx);
for (const f of ["donnees/persos.js", "donnees/jeu.js", "fr/jeu_fr.js", "commun/js/1_langue.js", "commun/js/2_regles.js", "commun/js/3_calcul.js", "commun/js/4_interface.js", "commun/js/6_boosts.js", "commun/js/8_team.js"])
  vm.runInContext(fs.readFileSync(path.join(SITE, f), "utf8"), ctx, { filename: f });
const S = vm.runInContext("({ PERSOS: PERSOS, buildMax: buildMax, calc: calc, MECA: MECA, SOUTIENS: SOUTIENS, MUT: MUT, dpsMax: dpsMax })", ctx);
const CAPA = JSON.parse(fs.readFileSync(path.join(ICI, "capacites_mut.json"), "utf8"));
const ROLES = JSON.parse(fs.readFileSync(path.join(ICI, "roles.json"), "utf8"));

const MUTS = { S: "seraph", G: "genius", H: "honored" };
const MODES = ["tour", "zones", "raid", "boss"];
const K_CTL = { tour: 1.2, zones: 0.35, raid: 0.3, boss: 0 };        // poids des contrôles (× force de contrôle / 10)
const NB = { carte: 8, zone: 4, petit: 2 };                           // ennemis touchés en vagues, en plus de la cible
const AIRE = { carte: 3, zone: 2, cible: 1, "": 1 };                  // un contrôle de toute la carte vaut plus
const SOUT = {}; S.SOUTIENS.forEach(x => { SOUT[x.de] = x; });
const SOUT_ATTAQUE = { "Shaman": 1, "Joe (Act 4)": 1, "Maturo (Fox)": 1, "Insect": 1 };   // leur buff/malus vient de leurs attaques
const SOUT_CUMULS = { "Joe (Act 4)": 1, "Insect": 1 };   // cumuls sur l'ennemi : contre un seul boss, vite au maximum (la vitesse ne change plus rien)
// poids des dégâts d'un perso : selon sa force en DPS (un perso de contrôle ou de soutien qui tape peu, ses dégâts comptent peu)
const DPS_TRIES = S.PERSOS.filter(p => p.d > 0 && p.s > 0).map(p => S.dpsMax(p)).sort((a, b) => b - a);
const DPS_HAUT = DPS_TRIES[Math.floor(DPS_TRIES.length * 0.15)];

/* ---- tier list : une note par mode, avec la meilleure mutation du mode ----
   note = dégâts (sur 1 ennemi ou en vagues) + contrôles + boost d'équipe, tout ramené en « DPS d'équipe en plus ».
   Une équipe de référence = 4 persos forts (DPS du 15e % du haut). */
const EQUIPE_REF = 4 * DPS_HAUT;
const K_CTL_NOTE = { tour: 3, zones: 0.8, raid: 0.5, boss: 0 };     // en Tour infinie, tenir les ennemis vaut très cher
const AIRE_NOTE = { carte: 1, zone: 0.6, cible: 0.25, "": 0.6 };
const TYPE_CTL = { stun: 1, recul: 1, slow: 0.35, copie: 0.6 };      // un ralentissement tient moins qu'un étourdissement
function forceSoutien(x) {                                           // % de DPS d'équipe en plus quand le boost marche
  let e = x.e || {};
  if (x.par) { const n = x.param ? x.param.defaut : 1; e = {}; Object.keys(x.par).forEach(k => { e[k] = x.par[k] * n + ((x.base || {})[k] || 0); }); }
  const pct = (e.dmg || 0) + (e.vit || 0) + (e.spa || 0) + 1.2 * (e.cc || 0) + 0.5 * (e.cd || 0) + (e.ampli || 0) + (e.mult || 0);
  return pct * (x.cible ? 0.5 : x.voisin ? 0.4 : 1);
}
function dureeCapa(p) {                                               // durée du boost de sa capacité (texte des options), sinon 10 s
  const o = (S.MECA[p.n] || []).filter(x => x.capa)[0];
  const m = o && String(o.txt || "").match(/(\d+) s/);
  return m ? +m[1] : 10;
}

/* ---- l'état du perso en combat dépend du mode : contre un seul boss (« un ») ou en vagues (« vagues ») ----
   [valeur contre un boss, valeur en vagues] ; un seul nombre = pareil partout. Les options qui demandent une synergie ou un
   lien avec un autre perso sont à 0 : la tier list note le perso seul. Les autres barres sont au maximum. */
const ETATS = {
  "Ant": { vit: 0, liege: 0 },                         // synergie Shadow Army, lien My Liege
  "Dino": { pursuit: [5, 1] },                         // cumuls sur le même ennemi : en vagues, l'ennemi meurt avant
  "Insect": { wis: [10, 3] },
  "Jaw": { resu: [false, true], force: [0, 50] },      // Resurreccion après 15 kills : jamais contre un boss seul
  "Kami": { ack: 0 },                                  // lien Ackermans
  "Ken (Centipede)": { hunger: [120, 20] },            // −10 de Faim à chaque ennemi tué : en vagues elle reste basse
  "Mab (100%)": { anger: true, animosity: true, ecstasy: [false, true], rejection: [false, true] },
  "Mozzarella": { rot: 0 },                            // synergie Ball Race
  "Radama": { lust: [0, 50] },                         // Bloodlust : +3 par kill, perdu après 10 s sans kill
  "Run": { egoist: 0 },                                // synergie Egoist
  "Streetkid (Ts)": { runner: 0 },                     // synergie Edgerunner
  "Superstar": { hype: [0, 35] },                      // Hype : 1 par kill
  "Wind": { hashira: [100, 5] }                        // +1 % par coup sur le même ennemi
};
/* bonus de kills (ou de boss) écrits dans le texte du jeu, qui ne sont pas des options du site */
const EXTRAS = {
  "Blood": { vagues: { dmg: 35 } }, "Bomb": { vagues: { dmg: 35 } }, "Bomb (Hybrid)": { vagues: { dmg: 35 } },
  "Control": { vagues: { dmg: 35 } }, "Danji": { vagues: { dmg: 35 } },          // +5 % par kill pendant 10 s (jusqu'à 35 %)
  "Wind": { vagues: { vit: 25 } },                                                 // +25 % de vitesse 5 s après un kill
  "Powder": { vagues: { vit: 20 } },                                               // +40 % de vitesse 6 s après un Elite ou un boss tué
  "Tasuke (Ts)": { vagues: { dmg: 15, cd: 15 } },                                  // Curse Mark 120 s tous les 50 kills
  "Mab (100%)": { un: { dmg: 25 } }                                                // Courage : +25 % de dégâts aux boss
};
const DUREE_VAGUES = { "Light": 30, "Tonjira (Sun)": 60 };                       // leur capacité dure plus longtemps avec les kills

function critF(cc, cd, cdm) { return 1 + Math.min(Math.max(cc, 0), 100) / 100 * ((1 + cd / 100) * cdm - 1); }

function mesurer(p, lettre, contexte) {
  const iC = contexte === "un" ? 0 : 1;
  const b = S.buildMax(p.n);
  b.mut = MUTS[lettre];
  // barres qui montent pendant le combat (Faim, cumuls…) : au maximum, c'est l'état normal d'un long combat
  const opts = Object.assign({}, b.opts);
  (S.MECA[p.n] || []).forEach(o => { if (o.type === "barre" && !o.capa && !(o.etoiles && b.etoiles < o.etoiles)) opts[o.id] = o.max; });
  const et = ETATS[p.n] || {};
  Object.keys(et).forEach(id => { const x = Array.isArray(et[id]) ? et[id][iC] : et[id]; if (x === false || x === 0) delete opts[id]; else opts[id] = x; });
  b.opts = opts;
  const x = (EXTRAS[p.n] || {})[contexte] || {};
  const r = S.calc(p, b, { equipe: true, dmg: x.dmg || 0, vit: x.vit ? [x.vit] : [], spa: [], mult: [], ampli: 0, cc: x.cc || 0, cd: x.cd || 0, recus: [] });
  const a = CAPA[p.n] || {};
  const mut = S.MUT[b.mut];
  const cf = r.critF || 1;
  const coupMoyen = r.combat * r.spa;                                 // dégâts moyens d'une attaque (crits compris)
  // capacité : combien de fois par seconde
  let freq = 0;
  if (r.capa && !a.rien && !a.unique) {
    const cd = a.fixe ? r.capa.base : r.capa.eff;
    freq = cd > 0 ? 1 / cd : 0;
    if (a.att) freq = 1 / (r.capa.base * r.spa / (p.s || r.spa));      // revient avec les attaques
  }
  // buff sur lui pendant sa capacité
  let base = r.combat;
  // Ken (Centipede) à 3★ : chaque attaque saigne 2 fois, Faim % du coup chacune
  if (p.n === "Ken (Centipede)" && b.etoiles >= 3) base *= 1 + 2 * (opts.hunger || 0) / 100;
  if (a.bs && freq) {
    const bs = a.bs, u = Math.min(1, (contexte === "vagues" && DUREE_VAGUES[p.n] || bs.dur) * freq);
    const cfB = critF(r.cc + (bs.cc || 0), p.cd + r.cdBonus + (bs.cd || 0), mut.cdm);
    const fb = (1 + (bs.dmg || 0) / 100) * Math.max(0.05, 1 + (bs.vit || 0) / 100) * (r.cc > 0 ? cfB / cf : 1);
    base = r.combat * (1 + u * (fb - 1));
  }
  const coupCapa = a.crit ? coupMoyen : coupMoyen / cf;
  const capa1 = freq * (a.d || 0) / 100 * coupCapa;
  const capaZ = freq * ((a.d || 0) + (a.z || 0) * (NB[a.n] || 0)) / 100 * coupCapa;
  const passif = (a.pd || 0) / 100 * coupMoyen;
  // contrôles : par la capacité (recharge) ou par les attaques
  let ctl = 0;
  const lc = (ROLES[p.n] || {}).ctl || [];
  lc.forEach(c => {
    // contrôle par la capacité : seulement si elle sert vraiment (pas « rien » ni « une seule fois »)
    if (c[2] === "cap") ctl += (a.ctl ? a.ctl.s : 2) * AIRE[c[1] || ""] * (TYPE_CTL[c[0]] || 1) * freq * 10;
    else ctl += AIRE[c[1] || ""] * (TYPE_CTL[c[0]] || 1) / r.spa;
  });
  if (!lc.length && a.ctl) ctl += a.ctl.s * AIRE[a.ctl.a] * freq * 10;
  // buffs d'équipe
  let eq = 0;
  if (a.tb && freq) eq += freq * 100;
  if (SOUT[p.n] && !SOUT[p.n].capa) eq += SOUT_ATTAQUE[p.n] ? 100 / r.spa : 1;
  const eqBoss = SOUT_CUMULS[p.n] ? 1 : eq;
  if (SOUT[p.n] && SOUT[p.n].capa && !a.tb) eq += (freq || 0) * 100;
  // pour la tier list : part du temps où les ennemis sont tenus, et boost d'équipe en DPS
  let ctlFrac = 0;
  lc.forEach(c => {
    if (c[2] === "cap") ctlFrac += (a.ctl ? a.ctl.s : 2) * AIRE_NOTE[c[1] || ""] * (TYPE_CTL[c[0]] || 1) * freq;
    else ctlFrac += 0.3 * AIRE_NOTE[c[1] || ""] * (TYPE_CTL[c[0]] || 1) / r.spa;
  });
  if (!lc.length && a.ctl) ctlFrac += a.ctl.s * AIRE_NOTE[a.ctl.a] * freq;
  ctlFrac = Math.min(1, ctlFrac);
  let sup = 0, supBoss = 0;
  if (SOUT[p.n]) {
    const x = SOUT[p.n], u = x.capa ? Math.min(1, dureeCapa(p) * (freq || (r.capa ? 1 / r.capa.eff : 0))) : SOUT_ATTAQUE[p.n] ? 0.6 : 1;
    sup = forceSoutien(x) / 100 * u * EQUIPE_REF;
    supBoss = SOUT_CUMULS[p.n] ? forceSoutien(x) / 100 * EQUIPE_REF : sup;
  } else if (a.tb && freq) {
    sup = supBoss = 15 / 100 * Math.min(1, 10 * freq) * EQUIPE_REF;
  }
  return { un: base + capa1 + passif, vagues: base + capaZ + passif, ctl, eq, eqBoss, ctlFrac, sup, supBoss, capaPart1: (capa1) / (base + capa1 + passif), capaPartZ: capaZ / (base + capaZ + passif) };
}

const sortie = {}, journal = [], notes = { tour: {}, zones: {}, raid: {}, boss: {} };
S.PERSOS.filter(p => p.d > 0 && p.s > 0).forEach(p => {
  const v = {};
  Object.keys(MUTS).forEach(l => {
    const mU = mesurer(p, l, "un"), mV = mesurer(p, l, "vagues");
    v[l] = Object.assign({}, mV, { un: mU.un, eqBoss: mU.eqBoss, supBoss: mU.supBoss, capaPart1: mU.capaPart1 });
  });
  const role = ROLES[p.n] || {};
  const cs = role.cs || ((CAPA[p.n] || {}).ctl ? 4 : 0);
  const soutien = !!SOUT[p.n] || (role.tl || []).indexOf("support") >= 0;
  const impD = Math.max(0.15, Math.min(1, S.dpsMax(p) / DPS_HAUT));
  const res = {};
  MODES.forEach(M => {
    const wT = v.S.eq > 0 ? (SOUT[p.n] || soutien ? 0.8 : 0.4) : 0;
    const wC = v.S.ctl > 0 ? cs / 10 * K_CTL[M] : 0;
    // un perso de contrôle (rôle « CC » ou contrôle fort) : en Tour infinie on le joue pour ses contrôles, pas pour ses dégâts
    const persoCC = (role.tl || []).indexOf("cc") >= 0 || cs >= 7;
    const wD = impD * (persoCC && wC ? (M === "tour" ? 0.4 : 0.7) : 1), tot = wD + wC + wT;
    const eqM = x => M === "boss" ? x.eqBoss : x.eq;
    const dmg = x => M === "boss" ? x.un : M === "raid" ? 0.5 * x.un + 0.5 * x.vagues : x.vagues;
    const score = {}, parts = {};
    Object.keys(MUTS).forEach(l => {
      const pD = wD / tot * dmg(v[l]) / dmg(v.S);
      const pC = wC ? wC / tot * v[l].ctl / v.S.ctl : 0;
      const pT = wT ? wT / tot * eqM(v[l]) / eqM(v.S) : 0;
      score[l] = pD + pC + pT; parts[l] = { pD, pC, pT };
    });
    const ordre = Object.keys(MUTS).sort((a, b) => score[b] - score[a]);
    const best = ordre[0];
    // pourquoi : ce qui fait gagner la première par rapport à la deuxième
    const p1 = parts[best], p2 = parts[ordre[1]];
    const gains = { D: p1.pD - p2.pD, C: p1.pC - p2.pC, T: p1.pT - p2.pT };
    const moteur = Object.keys(gains).sort((a, b) => gains[b] - gains[a])[0];
    let raison = best === "G" ? "crit" : best === "S" ? (moteur === "C" ? "ctl_att" : moteur === "T" ? "eq_att" : "vitesse") : (moteur === "C" ? "ctl" : moteur === "T" ? "eq" : "capa");
    res[M] = { o: ordre.join(""), e: ordre.map(l => Math.round((score[l] / score[best] - 1) * 1000) / 10), r: raison };
    // note de tier list, avec la meilleure mutation de ce mode
    const vb = v[best];
    notes[M][p.n] = dmg(vb) + K_CTL_NOTE[M] * vb.ctlFrac * EQUIPE_REF + (M === "boss" ? vb.supBoss : vb.sup);
  });
  sortie[p.n] = res;
  journal.push(p.n.padEnd(20) + " imp " + impD.toFixed(2) + " " + MODES.map(M => M + ":" + res[M].o + "(" + res[M].e.slice(1).join("/") + ")" + res[M].r).join("  ") +
    "  capa1 " + Math.round(v.G.capaPart1 * 100) + "% capaZ " + Math.round(v.G.capaPartZ * 100) + "%");
});
// notes sur 1000 (le meilleur du mode = 1000) : la page Tier list en fait des rangs S+ à D
MODES.forEach(M => {
  const max = Math.max(...Object.values(notes[M]));
  Object.keys(notes[M]).forEach(n => { sortie[n][M].t = Math.round(notes[M][n] / max * 10000) / 10; });
  const top = Object.keys(notes[M]).sort((a, b) => notes[M][b] - notes[M][a]).slice(0, 12);
  console.log("top", M, ":", top.join(", "));
});
fs.writeFileSync(path.join(ICI, "mutations_conseil.json"), JSON.stringify(sortie));
fs.writeFileSync(path.join(ICI, "mutations_conseil.txt"), journal.join("\n"));
const compte = {}; Object.values(sortie).forEach(x => MODES.forEach(M => { const k = M + ":" + x[M].o[0]; compte[k] = (compte[k] || 0) + 1; }));
console.log(Object.keys(sortie).length, "persos ·", JSON.stringify(compte));
