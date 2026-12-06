/* Meilleure mutation (Seraph, Genius ou Honored) et note de tier list de chaque perso, pour chaque mode de jeu
   -> mutations_conseil.json (fusionné dans les persos par construire.py, champ « mc » : {mode: {o, e, r, t}}).

   Version 2 (3 décembre 2026) : chaque perso est décrit en chiffres à partir de TOUT son texte de jeu (passifs, passif 3★,
   capacité, synergie, lien) dans effets_persos.json (fait à partir de effets/lot_*.json, règles dans effets/consignes.md).
   Deux situations : « un » = un seul boss, combat long, sans kill ; « vagues » = ~8 ennemis qui meurent vite.
   (La version 1, avec capacites_mut.json, est gardée dans mutations_conseil_v1.js.)

   Les 3 mutations donnent toutes ×3 dégâts : seul leur effet en plus change le choix.
   - Seraph : +15 % de vitesse d'attaque -> tout ce qui vient des attaques (coups, effets sur coup, contrôles et buffs sur coup).
   - Genius : +15 % de chance crit et crits ×1,25 -> tout ce qui peut faire un crit (calculé par le moteur du site).
   - Honored : −15 % de recharge de la capacité (en plus de la limite de 50 %) -> capacité plus souvent.

   Note de tier list d'un mode = dégâts du mode + contrôles × poids du mode + boosts d'équipe, en « DPS d'équipe ».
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
const S = vm.runInContext("({ PERSOS: PERSOS, buildMax: buildMax, calc: calc, MECA: MECA, MUT: MUT, dpsMax: dpsMax })", ctx);
const EFFETS = {};
JSON.parse(fs.readFileSync(path.join(ICI, "effets_persos.json"), "utf8")).forEach(e => { EFFETS[e.n] = e; });
const ROLES = JSON.parse(fs.readFileSync(path.join(ICI, "roles.json"), "utf8"));

const MUTS = { S: "seraph", G: "genius", H: "honored" };
const MODES = ["tour", "zones", "raid", "boss"];
const K_CTL = { tour: 1.2, zones: 0.35, raid: 0.3, boss: 0 };         // poids des contrôles dans le choix de mutation
const K_CTL_NOTE = { tour: 2, zones: 1.5, raid: 1, boss: 0 };         // poids des contrôles dans la note (la taille d'équipe compte déjà : 10 persos en Tour infinie)
const ZONE = { carte: 1, zone: 0.6, cible: 0.25 };
const POIDS_STAT = { dmg: 1, vit: 1, spa: 1, cc: 1.2, cd: 0.5, ampli: 1, boss: 1 };
const DPS_TRIES = S.PERSOS.filter(p => p.d > 0 && p.s > 0).map(p => S.dpsMax(p)).sort((a, b) => b - a);
const DPS_HAUT = DPS_TRIES[Math.floor(DPS_TRIES.length * 0.15)];
const EQUIPE_REF = 4 * DPS_HAUT;                                        // une équipe de 4 persos forts
const num = x => (typeof x === "number" && isFinite(x) ? x : 0);
function critF(cc, cd, cdm) { return 1 + Math.min(Math.max(cc, 0), 100) / 100 * ((1 + cd / 100) * cdm - 1); }
// part de l'équipe touchée : toute l'équipe 1, voisins 0,4, un seul perso (lien) 0,25, les invocations 0,3, une famille / un type 0,5
function portee(x) { x = String(x || "equipe"); return x === "equipe" ? 1 : x === "voisins" ? 0.4 : x.indexOf("perso:") === 0 ? 0.25 : x === "invocations" ? 0.3 : 0.5; }

/* un perso, une mutation, une situation ("un" ou "vagues") */
function mesurer(p, lettre, contexte) {
  const iU = contexte === "un", E = EFFETS[p.n] || {};
  const b = S.buildMax(p.n);
  b.mut = MUTS[lettre];
  b.opts = {};                                                          // les effets du texte remplacent les options du site…
  (S.MECA[p.n] || []).forEach(o => { if (o.defaut) b.opts[o.id] = true; });   // …sauf ce qui est toujours actif (formes Marked)
  const soi = (iU ? E.soi_un : E.soi_vagues) || {};
  const r = S.calc(p, b, { equipe: true, dmg: num(soi.dmg), vit: soi.vit ? [num(soi.vit)] : [], spa: [], mult: [], ampli: 0, cc: num(soi.cc), cd: num(soi.cd), recus: [] });
  const mut = S.MUT[b.mut], cf = r.critF || 1;
  const coup = r.combat * r.spa, coupNC = coup / cf;
  // attaques normales + ce qu'elles font en plus
  let att = r.combat * (1 + num(iU ? E.att_un : E.att_vagues) / 100 * (E.att_crit ? 1 : 1 / cf));
  // capacité
  const C = E.capa || {};
  let freq = 0;
  const cdCapa = r.capa ? r.capa.eff : 0;
  if (C.declencheur === "recharge" && cdCapa > 0) freq = 1 / cdCapa;
  else if (C.declencheur === "attaques") freq = 1 / (Math.max(1, num(C.n) || 10) * r.spa);
  else if (C.declencheur === "kills") freq = iU ? 0 : 1 / (Math.max(1, num(C.n) || 10) * 2);
  if (C.soi && freq) {
    const u = Math.min(1, num(C.soi.dur) * freq);
    const cfB = critF(r.cc + num(C.soi.cc), p.cd + r.cdBonus + num(C.soi.cd), mut.cdm);
    const fb = (1 + num(C.soi.dmg) / 100) * Math.max(0.05, 1 + num(C.soi.vit) / 100) * (r.cc > 0 ? cfB / cf : 1);
    att *= 1 + u * (fb - 1);
  }
  if (num(C.sans_attaque) && freq) att *= Math.max(0, 1 - num(C.sans_attaque) * freq);
  const capa = freq * num(iU ? C.un : C.vagues) / 100 * (C.crit === false ? coupNC : coup);
  const dot = num(iU ? E.dot_un : E.dot_vagues) / 100 * coupNC;
  const invoc = num(iU ? E.invoc_un : E.invoc_vagues) / 100 * coupNC;
  const boss = iU ? 1 + num(soi.boss) / 100 : 1;
  const degats = (att + capa + dot + invoc) * boss;
  // contrôles (en vagues : contre un boss seul ils ne comptent pas)
  let ctlFrac = 0;
  if (!iU) (E.ctl || []).forEach(c => {
    const type = c.type === "slow" ? Math.min(1, (num(c.force) || 30) / 100) : 1;
    const z = ZONE[c.zone] || 0.25;
    let part = 0;
    if (c.source === "capa") part = num(c.s) * freq;
    else if (c.source === "attaques" && num(c.s)) part = num(c.s) * (num(c.chance) ? num(c.chance) / 100 : num(c.n) ? 1 / num(c.n) : 0.1) / r.spa;
    else part = Math.min(1, num(c.uptime) * (c.source === "attaques" ? mut.vit : 1));
    // CC Lockout : après un contrôle, l'ennemi est protégé (étourdir 6 s, faire reculer 20 s) : un même ennemi ne peut pas être tenu tout le temps
    const lock = c.type === "recul" ? 20 : c.type === "slow" ? 0 : 6;
    if (lock && num(c.s)) part = Math.min(part, num(c.s) / (num(c.s) + lock));
    ctlFrac += part * type * z;
  });
  ctlFrac = Math.min(1, ctlFrac);
  // boosts donnés à l'équipe (la note compte les synergies et les liens comme actifs ; le créateur de team, lui, vérifie la condition « si »)
  let sup = 0;
  const liste = [];                                                     // pour le créateur de team : [stat, % moyen, portée, condition, % sans la condition]
  (E.soutien || []).forEach(s => {
    if (iU ? s.un === false : s.vagues === false) return;
    if (s.stat === "boss" && !iU) return;
    const uDe = dur => s.source === "capa" ? Math.min(1, num(dur) * freq) : s.source === "attaques" ? Math.min(1, (num(s.uptime) || 0.7) * mut.vit) : 1;
    const u = uDe(s.dur);
    sup += num(s.val) * (POIDS_STAT[s.stat] || 0.5) * portee(s.portee) * u / 100;   // part du DPS de l'équipe
    const v = Math.round(num(s.val) * u * 100) / 100;
    if (!v) return;
    const e = [s.stat, v, s.portee || "equipe"];
    if (s.si) e.push(s.si, Math.round(num(s.sinon) * uDe(s.sinon_dur || s.dur) * 100) / 100);
    liste.push(e);
  });
  const attPlus = num(iU ? E.att_un : E.att_vagues);
  return { degats, ctlFrac, sup, liste, attPlus, partCapa: capa / Math.max(1e-9, degats), partDot: (dot + invoc) * boss / Math.max(1e-9, degats), partInv: invoc * boss / Math.max(1e-9, degats) };
}

const sortie = {}, journal = [], notes = { tour: {}, zones: {}, raid: {}, boss: {} };
const manquants = [];
const PERSOS_NOTES = S.PERSOS.filter(p => p.d > 0 && p.s > 0);
const MESURES = {};
PERSOS_NOTES.forEach(p => {
  const v = {};
  Object.keys(MUTS).forEach(l => {
    const mU = mesurer(p, l, "un"), mV = mesurer(p, l, "vagues");
    v[l] = { un: mU.degats, vagues: mV.degats, ctlFrac: mV.ctlFrac, supPct: mV.sup, supPctBoss: mU.sup, sU: mU.liste, sV: mV.liste, partInv1: mU.partInv, partInvZ: mV.partInv, partCapa1: mU.partCapa, partCapaZ: mV.partCapa,
      partDot1: mU.partDot, partDotZ: mV.partDot, att1: mU.attPlus, attZ: mV.attPlus };
  });
  MESURES[p.n] = v;
});
/* équipe de référence de chaque mode : les persos forts (15e % du haut) selon les dégâts calculés, × la taille de l'équipe */
const haut = t => { const l = PERSOS_NOTES.map(p => t(MESURES[p.n].G)).sort((a, b) => b - a); return l[Math.floor(l.length * 0.15)]; };
const TAILLE = { tour: 9, zones: 4, raid: 4, boss: 4 };
const REF = { tour: TAILLE.tour * haut(x => x.vagues), zones: TAILLE.zones * haut(x => x.vagues), raid: TAILLE.raid * haut(x => 0.5 * x.un + 0.5 * x.vagues), boss: TAILLE.boss * haut(x => x.un) };
console.log("équipes de référence (en DPS d'un perso fort) :", JSON.stringify(Object.fromEntries(Object.keys(REF).map(k => [k, TAILLE[k]]))));
PERSOS_NOTES.forEach(p => {
  if (!EFFETS[p.n]) manquants.push(p.n);
  const v = MESURES[p.n];
  Object.keys(v).forEach(l => { v[l].sup = v[l].supPct; v[l].supBoss = v[l].supPctBoss; });
  const role = ROLES[p.n] || {};
  const impD = Math.max(0.15, Math.min(1, S.dpsMax(p) / DPS_HAUT));
  const res = {};
  MODES.forEach(M => {
    const supM = x => (M === "boss" ? x.supBoss : x.sup) * REF[M];
    const dmg = x => M === "boss" ? x.un : M === "raid" ? 0.5 * x.un + 0.5 * x.vagues : x.vagues;
    const wT = supM(v.G) > 0 ? Math.min(0.9, supM(v.G) / REF[M] * 4) : 0;
    const wC = v.G.ctlFrac > 0 ? Math.min(1, v.G.ctlFrac * 10) * K_CTL[M] : 0;
    const persoCC = (role.tl || []).indexOf("cc") >= 0 || (role.cs || 0) >= 6 || v.G.ctlFrac >= 0.1;
    const wD = impD * (persoCC && wC ? (M === "tour" ? 0.4 : 0.7) : 1), tot = wD + wC + wT;
    const score = {}, parts = {};
    Object.keys(MUTS).forEach(l => {
      const pD = wD / tot * dmg(v[l]) / Math.max(1e-9, dmg(v.G));
      const pC = wC ? wC / tot * v[l].ctlFrac / v.G.ctlFrac : 0;
      const pT = wT ? wT / tot * supM(v[l]) / supM(v.G) : 0;
      score[l] = pD + pC + pT; parts[l] = { pD, pC, pT };
    });
    const ordre = Object.keys(MUTS).sort((a, b) => score[b] - score[a]);
    const best = ordre[0], p1 = parts[best], p2 = parts[ordre[1]];
    const gains = { D: p1.pD - p2.pD, C: p1.pC - p2.pC, T: p1.pT - p2.pT };
    const moteur = Object.keys(gains).sort((a, b) => gains[b] - gains[a])[0];
    const raison = best === "G" ? "crit" : best === "S" ? (moteur === "C" ? "ctl_att" : moteur === "T" ? "eq_att" : "vitesse") : (moteur === "C" ? "ctl" : moteur === "T" ? "eq" : "capa");
    res[M] = { o: ordre.join(""), e: ordre.map(l => Math.round((score[l] / score[best] - 1) * 1000) / 10), r: raison };
    const vb = v[best];
    const nD = dmg(vb), nC = K_CTL_NOTE[M] * vb.ctlFrac * REF[M], nS = supM(vb);
    notes[M][p.n] = nD + nC + nS;
    // pour la bulle de la tier list : d'où vient la note (parts en %) et les faits principaux
    const mix = (a, b) => M === "boss" ? a : M === "raid" ? (a + b) / 2 : b, tot2 = Math.max(1e-9, nD + nC + nS), r1 = x => Math.round(x);
    res[M].p = [r1(nD / tot2 * 100), r1(nC / tot2 * 100), r1(nS / tot2 * 100)];
    res[M].x = [r1(mix(vb.att1, vb.attZ)), r1(mix(vb.partCapa1, vb.partCapaZ) * 100), r1(mix(vb.partDot1, vb.partDotZ) * 100), r1(vb.ctlFrac * 100), r1((M === "boss" ? vb.supPctBoss : vb.supPct) * 100)];
    // pour le créateur de team : ses dégâts du mode (mis sur 1000 plus bas), ses contrôles (part du temps) et ses boosts d'équipe
    res[M].d = nD;
    res[M].c = Math.round(vb.ctlFrac * 1000) / 1000;
    const sL = M === "boss" ? vb.sU : vb.sV;
    if (sL.length) res[M].s = sL;
    // part des dégâts faite par ses invocations (boosts « invocations », ex. Mia) : donnée dans effets_persos.json (invocateur) ou calculée
    const Ex = EFFETS[p.n] || {};
    const iv = typeof Ex.invocateur === "number" ? Ex.invocateur : mix(vb.partInv1, vb.partInvZ);
    if (iv > 0.005) res[M].iv = Math.round(iv * 100) / 100;
  });
  sortie[p.n] = res;
  const g = v.G;
  journal.push(p.n.padEnd(20) + " un " + (g.un / REF.boss).toFixed(3) + " vagues " + (g.vagues / REF.zones).toFixed(3) + " ctl " + g.ctlFrac.toFixed(3) +
    " sup " + g.sup.toFixed(3) + "/" + g.supBoss.toFixed(3) + " capa " + Math.round(g.partCapa1 * 100) + "/" + Math.round(g.partCapaZ * 100) + "%  " +
    MODES.map(M => M + ":" + res[M].o + res[M].r).join(" "));
});
if (manquants.length) console.log("SANS FICHE D'EFFETS :", manquants.join(", "));
// notes sur 1000 (le meilleur du mode = 1000) : la page Tier list en fait des rangs S+ à D
// le créateur de team utilise la même échelle : « d » = dégâts du perso sur 1000, « k » = note d'un contrôle qui tient les ennemis 100 % du temps
const TIER_K = {};
MODES.forEach(M => {
  const max = Math.max(...Object.values(notes[M]));
  Object.keys(notes[M]).forEach(n => { sortie[n][M].t = Math.round(notes[M][n] / max * 10000) / 10; sortie[n][M].d = Math.round(sortie[n][M].d / max * 10000) / 10; });
  TIER_K[M] = { k: Math.round(K_CTL_NOTE[M] * REF[M] / max * 10000) / 10 };
  console.log("top", M, ":", Object.keys(notes[M]).sort((a, b) => notes[M][b] - notes[M][a]).slice(0, 15).join(", "));
});
console.log("contrôle (note pour 100 % du temps) :", JSON.stringify(TIER_K));
fs.writeFileSync(path.join(ICI, "mutations_conseil.json"), JSON.stringify(Object.assign({ _modes: TIER_K }, sortie)));
fs.writeFileSync(path.join(ICI, "mutations_conseil.txt"), journal.join("\n"));
const compte = {}; Object.values(sortie).forEach(x => MODES.forEach(M => { const k = M + ":" + x[M].o[0]; compte[k] = (compte[k] || 0) + 1; }));
console.log(Object.keys(sortie).length, "persos ·", JSON.stringify(compte));
