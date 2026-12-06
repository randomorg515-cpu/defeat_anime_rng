/* ---------------- créateur de team ---------------- */
var MODES = [
  { id: "raid", nom: "Raid", places: 5, txt: "5 persos" },
  { id: "tour", nom: "Tour infinie", places: 10, txt: "10 persos" },
  { id: "normal", nom: "Normal", places: 0, txt: "2 à 10 persos (Unit Slot)" }
];
var MODE = {}; MODES.forEach(function (m) { MODE[m.id] = m; });
etat.teams = sauve.teams && typeof sauve.teams === "object" ? sauve.teams : {};
etat.modeTeam = MODE[sauve.modeTeam] ? sauve.modeTeam : "raid";
etat.nivSlot = Math.max(2, niveau(sauve.nivSlot, 10, 10));
function placesMode(m) { return m === "normal" ? etat.nivSlot : MODE[m].places; }
function teamStockee(m) {
  var t = Array.isArray(etat.teams[m]) ? etat.teams[m] : [];
  var max = m === "normal" ? 10 : MODE[m].places;
  t = t.slice(0, max).map(function (b) { return b ? normaliser(b) : null; });
  while (t.length < max) t.push(null);
  etat.teams[m] = t;
  return t;
}
function teamVisible() { return teamStockee(etat.modeTeam).slice(0, placesMode(etat.modeTeam)); }

/* Boosts entre persos comptés dans le DPS : seulement les effets toujours actifs (passifs, voisins, synergies).
   Les effets de capacité, ou qui demandent des kills, un boss, un saignement… ne sont pas comptés. */
var SYN_MIN = 3;
var REGLES_BOOSTS = [
  { de: "Apa", fn: function (c, i) { var v = c.syn("Adventurer's Party") ? 10 : 5; c.tous(function (j) { c.donne(i, j, "spa", v, "Apa : −" + v + " % de temps entre 2 attaques"); }); } },
  { de: "Kazuma", fn: function (c, i) { var v = c.syn("Adventurer's Party") ? 10 : 5; c.tous(function (j) { c.donne(i, j, "cc", v, "Kazuma : +" + v + " % de chance de crit"); }); } },
  { de: "Explosion", fn: function (c, i) { var v = c.syn("Adventurer's Party") ? 20 : 10; c.tous(function (j) { if (c.p(j).ca === "M") c.donne(i, j, "dmg", v, "Explosion : +" + v + " % de dégâts (persos Magiques)"); }); } },
  { de: "Meeku", unique: true, fn: function (c, i) { var v = 10 + 2 * (c.b(i).etoiles || 0); c.allies(i, function (j) { c.donne(i, j, "dmg", v, "Meeku : +" + v + " % de dégâts"); }); } },
  { de: "Tote", unique: true, fn: function (c, i) { c.allies(i, function (j) { c.donne(i, j, "dmg", 15, "Tote : +15 % de dégâts"); c.donne(i, j, "vit", 10, "Tote : +10 % de vitesse d'attaque"); }); } },
  { de: "Griffon (Light)", fn: function (c, i) { c.voisins(i).forEach(function (j) { c.donne(i, j, "cd", 35, "Griffon (Light), voisin : +35 % de dégâts crit"); c.donne(i, j, "cc", 5, "Griffon (Light), voisin : +5 % de chance de crit"); }); } },
  { de: "Atomic", fn: function (c, i) { var v = c.voisins(i); if (v.length === 2 && v.every(function (j) { return c.p(j).ca === "M"; })) c.donne(i, i, "dmg", 15, "Atomic : ses 2 voisins sont Magiques, +15 % de dégâts"); } },
  { de: "Run", fn: function (c, i) {
    var v = c.voisins(i);
    if (v.length === 2 && v.every(function (j) { return c.aTag(j, "Egoist"); })) { c.donne(i, i, "dmg", 20, "Run : 2 voisins Egoist, +20 % de dégâts"); c.donne(i, i, "cd", 10, "Run : 2 voisins Egoist, +10 % de dégâts crit"); }
    if (c.syn("Egoist")) { var n = c.nb("Egoist"); c.donne(i, i, "dmg", 5 * n, "Run, synergie : +" + 5 * n + " % de dégâts (" + n + " Egoist)"); c.donne(i, i, "cd", 10 * n, "Run, synergie : +" + 10 * n + " % de dégâts crit"); }
  } },
  { de: "Isel", fn: function (c, i) { if (c.syn("Leveling")) c.donne(i, i, "spa", 15, "Isel, synergie : −15 % de temps entre 2 attaques"); } },
  { de: "Ibiko (Chains)", fn: function (c, i) { if (c.syn("Soul Reaper")) { c.donne(i, i, "dmg", 25, "Ibiko (Chains), synergie : +25 % de dégâts"); c.donne(i, i, "spa", 10, "Ibiko (Chains), synergie : −10 % de temps entre 2 attaques"); } } },
  { de: "Sensei", fn: function (c, i) { if (c.syn("Team 7")) c.donne(i, i, "spa", 20, "Sensei, synergie : −20 % de temps entre 2 attaques"); } },
  { de: "Maturo", fn: function (c, i) { if (c.syn("Team 7")) c.donne(i, i, "vit", 5, "Maturo, synergie : +5 % de vitesse d'attaque"); } },
  { de: "Karusa", fn: function (c, i) {
    if (!c.syn("Team 7")) return;
    c.donne(i, i, "dmg", 2.5, "Karusa, synergie : +2,5 % de dégâts"); c.donne(i, i, "vit", 2.5, "Karusa, synergie : +2,5 % de vitesse d'attaque");
    c.tous(function (j) { if (c.aTag(j, "Team 7")) c.donne(i, j, "cd", 25, "Karusa, synergie : +25 % de dégâts crit (Team 7)"); });
  } },
  { de: "Tasuke", fn: function (c, i) { if (c.syn("Team 7")) c.donne(i, i, "dmg", 5, "Tasuke, synergie : +5 % de dégâts"); } },
  { de: "Tasuke (Susan)", fn: function (c, i) { if (c.syn("Team 7")) c.donne(i, i, "cc", 10, "Tasuke (Susan), synergie : +10 % de chance de crit"); } },
  { de: "Speed", fn: function (c, i) { if (c.syn("Villain Association")) c.donne(i, i, "cc", 20, "Speed, synergie : +20 % de chance de crit"); } },
  { de: "UwU", fn: function (c, i) {
    if (!c.syn("Quincy Blood")) return;
    c.donne(i, i, "vit", 5, "UwU, synergie : +5 % de vitesse d'attaque");
    c.allies(i, function (j) { if (c.aTag(j, "Quincy Blood")) c.donne(i, j, "vit", 10, "UwU, synergie : +10 % de vitesse d'attaque (Quincy Blood)"); });
  } }
];
var IMMUNISES = { "Crusher": true }; // Full Borg : aucun buff d'allié
var COMPTEES = {}; REGLES_BOOSTS.forEach(function (r) { COMPTEES[r.de] = true; });

function famillesDe(team) {
  var vus = {}, nb = {};
  team.forEach(function (b) {
    if (!b) return; var p = PAR_NOM[b.perso]; if (!p || vus[p.n]) return; vus[p.n] = 1;
    (p.tags || []).forEach(function (t) { nb[t] = (nb[t] || 0) + 1; });
  });
  return nb;
}
function boostsTeam(team) {
  var n = team.length, fam = famillesDe(team);
  var res = team.map(function () { return { dmg: 0, vit: [], spa: [], cc: 0, cd: 0, recus: [], bloques: 0 }; });
  var c = {
    p: function (j) { return PAR_NOM[team[j].perso]; },
    b: function (j) { return team[j]; },
    nb: function (t) { return fam[t] || 0; },
    syn: function (t) { return (fam[t] || 0) >= SYN_MIN; },
    aTag: function (j, t) { return (c.p(j).tags || []).indexOf(t) >= 0; },
    tous: function (f) { for (var j = 0; j < n; j++) if (team[j]) f(j); },
    allies: function (i, f) { for (var j = 0; j < n; j++) if (team[j] && j !== i) f(j); },
    voisins: function (i) { return [i - 1, i + 1].filter(function (j) { return j >= 0 && j < n && team[j]; }); },
    donne: function (de, j, quoi, val, texte) {
      if (!val) return;
      if (de !== j && IMMUNISES[team[j].perso]) { res[j].bloques++; return; }
      var r = res[j];
      if (quoi === "vit" || quoi === "spa") r[quoi].push(val); else r[quoi] += val;
      r.recus.push(texte);
    }
  };
  var dejaUnique = {};
  for (var i = 0; i < n; i++) {
    if (!team[i]) continue;
    REGLES_BOOSTS.forEach(function (r) {
      if (r.de !== team[i].perso) return;
      if (r.unique) { if (dejaUnique[r.de]) return; dejaUnique[r.de] = 1; }
      r.fn(c, i);
    });
  }
  return { parSlot: res, familles: fam };
}
function calcTeam(team) {
  var bt = boostsTeam(team), total = 0, totalSeul = 0;
  var lignes = team.map(function (b, i) {
    if (!b) return null;
    var p = PAR_NOM[b.perso];
    var seul = calc(p, b), avec = calc(p, b, bt.parSlot[i]);
    total += avec.dps; totalSeul += seul.dps;
    return { p: p, b: b, seul: seul, avec: avec, boosts: bt.parSlot[i] };
  });
  return { lignes: lignes, total: total, totalSeul: totalSeul, familles: bt.familles };
}

var PAIRES_MAIN_TXT = [["", "", "Aucune"], ["cdr", "cdr", "Cooldown + Cooldown"], ["cdr", "dmg", "Cooldown + Dégâts"], ["dmg", "dmg", "Dégâts + Dégâts"], ["cdr", "cd", "Cooldown + Dégâts crit"], ["dmg", "cd", "Dégâts + Dégâts crit"], ["cd", "cd", "Dégâts crit + Dégâts crit"]];
var PAIRES_SUB_TXT = [["", "", "Aucune"], ["cc", "cc", "Chance crit + Chance crit"], ["cc", "acd", "Chance crit + Cooldown capacité"], ["acd", "acd", "Cooldown capacité ×2"], ["cc", "dot", "Chance crit + DOT"], ["acd", "dot", "Cooldown capacité + DOT"], ["dot", "dot", "DOT + DOT"]];
function indexPaire(liste, a, b) { for (var k = 0; k < liste.length; k++) { if ((liste[k][0] === a && liste[k][1] === b) || (liste[k][0] === b && liste[k][1] === a)) return k; } return 0; }
var OPTIONS_PERSOS = (function () {
  var groupes = {};
  PERSOS.forEach(function (p) { var r = p.ra || "Autres"; (groupes[r] = groupes[r] || []).push(p); });
  return RARETES.concat(["Autres"]).filter(function (r) { return groupes[r]; }).reverse().map(function (r) {
    return '<optgroup label="' + esc(r) + '">' + groupes[r].sort(function (a, b) { return a.n.localeCompare(b.n); }).map(function (p) { return '<option value="' + esc(p.n) + '">' + esc(p.n) + "</option>"; }).join("") + "</optgroup>";
  }).join("");
})();
function optSel(liste, val) { return liste.map(function (o) { return '<option value="' + esc(o[0]) + '"' + (String(o[0]) === String(val) ? " selected" : "") + ">" + esc(o[1]) + "</option>"; }).join(""); }

function rendreModes() {
  el("modes-team").innerHTML = MODES.map(function (m) {
    var n = placesMode(m.id);
    return '<button type="button" class="choix" data-mode="' + m.id + '" aria-pressed="' + (etat.modeTeam === m.id) + '"><b>' + esc(m.nom) + "</b><small>" + (m.id === "normal" ? n + " persos (Unit Slot " + etat.nivSlot + ")" : esc(m.txt)) + "</small></button>";
  }).join("");
}
function rendreSlot(b, i, n, ligne) {
  var fl = '<span class="slot-fleches"><button type="button" data-act="gauche" aria-label="Déplacer à gauche"' + (i === 0 ? " disabled" : "") + '>←</button><button type="button" data-act="droite" aria-label="Déplacer à droite"' + (i === n - 1 ? " disabled" : "") + '>→</button>' + (b ? '<button type="button" data-act="vider" aria-label="Retirer ce perso">✕</button>' : "") + "</span>";
  var tete = '<div class="slot-tete"><span class="slot-num">' + (i + 1) + '</span><select data-champ="perso" aria-label="Perso de la place ' + (i + 1) + '"><option value="">— Place vide —</option>' + OPTIONS_PERSOS.replace('value="' + (b ? esc(b.perso) : "\u0000") + '"', 'value="' + (b ? esc(b.perso) : "") + '" selected') + "</select>" + fl + "</div>";
  if (!b) return '<div class="slot vide-slot" data-slot="' + i + '">' + tete + "</div>";
  var p = ligne.p, r = ligne.avec, s = ligne.seul;
  var sp = p.ex && SPECIAUX[p.ex] ? SPECIAUX[p.ex] : null;
  var champs =
    '<label class="champ">Étoiles<select data-champ="etoiles">' + optSel(ETOILES.map(function (m, k) { return [k, k + "★ (" + fois(m) + ")"]; }), b.etoiles) + "</select></label>" +
    '<label class="champ">Mutation<select data-champ="mut">' + optSel(MUTATIONS.map(function (m) { return [m.id, m.nom]; }), b.mut) + "</select></label>" +
    '<label class="champ">Trait<select data-champ="trait">' + optSel(TRAITS.map(function (t) { return [t.id, t.nom]; }), b.trait) + "</select></label>" +
    '<label class="champ">Set (2 pièces)<select data-champ="set">' + optSel([["", "Aucun"]].concat(SETS.map(function (x) { return [x.id, x.nom]; })), b.haut.set === b.bas.set ? b.haut.set : "") + "</select></label>" +
    '<label class="champ">Pièces<select data-champ="et"' + (b.haut.set ? "" : " disabled") + ">" + optSel([[1, "1★"], [2, "2★"], [3, "3★"]], b.haut.et) + "</select></label>" +
    '<label class="champ">Stats principales<select data-champ="mains"' + (b.haut.set ? "" : " disabled") + ">" + optSel(PAIRES_MAIN_TXT.map(function (x, k) { return [k, x[2]]; }), indexPaire(PAIRES_MAIN_TXT, b.haut.main, b.bas.main)) + "</select></label>" +
    '<label class="champ">Stats secondaires<select data-champ="subs"' + (b.haut.set ? "" : " disabled") + ">" + optSel(PAIRES_SUB_TXT.map(function (x, k) { return [k, x[2]]; }), indexPaire(PAIRES_SUB_TXT, b.haut.sub, b.bas.sub)) + "</select></label>" +
    (sp ? '<label class="champ">Accessoire spécial<select data-champ="special">' + optSel([["", "Aucun"]].concat(sp.map(function (x) { return [x.id, x.nom]; })), b.special) + "</select></label>" : "");
  var bo = ligne.boosts, chips = bo.recus.map(function (t) { return '<span class="chip bon">' + esc(t) + "</span>"; }).join("");
  if (bo.bloques) chips += '<span class="chip">Full Borg : il ne reçoit aucun buff d\'allié</span>';
  return '<div class="slot" data-slot="' + i + '">' + tete +
    '<div class="chips">' + rarChip(p.ra) + typeChip(p.ca) + elChip(p) + (p.tags || []).map(function (t) { return '<span class="chip">' + esc(t) + "</span>"; }).join("") + "</div>" +
    '<div class="slot-dps"><div><span class="etiq">DPS dans la team</span><br><b>' + fmt(r.dps) + "</b></div><span>seul : " + fmt(s.dps) + (r.dps > s.dps * 1.0001 ? "<br>boosts : " + fois(r.dps / s.dps) : "") + "</span></div>" +
    '<div class="grille2">' + champs + "</div>" +
    (chips ? '<div class="recus">' + chips + "</div>" : "") +
    '<div class="ligne-btn"><button type="button" class="btn petit" data-act="max">Build max</button><button type="button" class="btn petit" data-act="simuler">Ouvrir dans le simulateur</button></div>' +
    "</div>";
}
function rendreSynergies(res, team) {
  var html = [], fam = res.familles;
  var presents = {}; team.forEach(function (b) { if (b) presents[b.perso] = 1; });
  var tags = Object.keys(fam).sort(function (a, b) { return fam[b] - fam[a] || a.localeCompare(b); });
  var lignes = tags.map(function (t) {
    var on = fam[t] >= SYN_MIN;
    var effets = [];
    PERSOS.forEach(function (p) { if (!presents[p.n]) return; (p.syn || []).forEach(function (s) { if (s.tag === t) effets.push({ p: p, s: s }); }); });
    return '<div class="syn' + (on ? " on" : "") + '"><div><b>' + esc(t) + "</b> · " + fam[t] + " / " + SYN_MIN + " persos " + '<span class="etat ' + (on ? "mesure" : "inconnu") + '">' + (on ? "active" : "pas active") + "</span></div>" +
      (effets.length ? "<div>" + effets.map(function (e) { return "<b>" + esc(e.p.n) + "</b> — " + esc(e.s.nom.replace(/^Synergy \| /, "")) + " : " + esc(e.s.txt) + (COMPTEES[e.p.n] && on ? ' <span class="oui">(compté)</span>' : ""); }).join("<br>") + "</div>" : '<div class="aide">Aucun perso posé de cette famille n\'a de synergie.</div>') + "</div>";
  });
  var supports = team.filter(function (b) { return b && COMPTEES[b.perso] && !(PAR_NOM[b.perso].syn || []).length; }).map(function (b) { return esc(b.perso); });
  html.push(lignes.length ? '<div class="syn-liste">' + lignes.join("") + "</div>" : '<div class="vide">Pose des persos pour voir leurs familles et leurs synergies.</div>');
  if (supports.length) html.push('<p class="aide">Boosts de support comptés : ' + supports.join(", ") + ".</p>");
  return html.join("");
}
function rendreTeam() {
  rendreModes();
  var team = teamVisible(), n = team.length, res = calcTeam(team);
  var poses = team.filter(Boolean).length;
  el("team-titre").textContent = "DPS de la team · " + MODE[etat.modeTeam].nom;
  el("team-dps").textContent = fmt(res.total);
  el("team-sous").textContent = poses + " / " + n + " persos posés · sans les boosts entre persos : " + fmt(res.totalSeul) + (res.totalSeul > 0 && res.total > res.totalSeul * 1.0001 ? " (boosts : " + fois(res.total / res.totalSeul) + ")" : "");
  el("team-arbre").textContent = "Arbre de compétences : Unit Damage niveau " + etat.nivDmg + ", Unit Crit niveau " + etat.nivCc + ", Unit Slot niveau " + etat.nivSlot + ". Change-les dans l'onglet Arbre.";
  el("team-slots").innerHTML = team.map(function (b, i) { return rendreSlot(b, i, n, res.lignes[i]); }).join("");
  el("team-synergies").innerHTML = rendreSynergies(res, team);
}
function majTeam(f) { var t = teamStockee(etat.modeTeam); f(t); etat.teams[etat.modeTeam] = t; rendreTeam(); ecrire(); }
el("modes-team").addEventListener("click", function (e) { var t = e.target.closest("[data-mode]"); if (!t) return; etat.modeTeam = t.getAttribute("data-mode"); rendreTeam(); ecrire(); });
el("team-slots").addEventListener("change", function (e) {
  var s = e.target.closest("[data-slot]"), champ = e.target.getAttribute("data-champ"); if (!s || !champ) return;
  var i = +s.getAttribute("data-slot"), v = e.target.value;
  majTeam(function (t) {
    if (champ === "perso") {
      if (!v) { t[i] = null; return; }
      if (t[i]) { var nb = normaliser(Object.assign({}, t[i], { perso: v })); if (!specialDe(PAR_NOM[v], nb.special)) nb.special = ""; t[i] = nb; }
      else t[i] = buildMax(v);
      return;
    }
    var b = t[i]; if (!b) return;
    if (champ === "etoiles") b.etoiles = +v;
    else if (champ === "mut") b.mut = v;
    else if (champ === "trait") b.trait = v;
    else if (champ === "special") b.special = v;
    else if (champ === "set") { b.haut.set = v; b.bas.set = v; if (v && !b.haut.main) { b.haut.main = "cdr"; b.bas.main = "cdr"; b.haut.sub = "cc"; b.bas.sub = "cc"; } }
    else if (champ === "et") { b.haut.et = +v; b.bas.et = +v; }
    else if (champ === "mains") { var m = PAIRES_MAIN_TXT[+v]; b.haut.main = m[0]; b.bas.main = m[1]; }
    else if (champ === "subs") { var u = PAIRES_SUB_TXT[+v]; b.haut.sub = u[0]; b.bas.sub = u[1]; }
    t[i] = normaliser(b);
  });
});
el("team-slots").addEventListener("click", function (e) {
  var bt = e.target.closest("[data-act]"), s = e.target.closest("[data-slot]"); if (!bt || !s) return;
  var i = +s.getAttribute("data-slot"), act = bt.getAttribute("data-act"), n = placesMode(etat.modeTeam);
  if (act === "simuler") { var b0 = teamStockee(etat.modeTeam)[i]; if (b0) { etat.build = normaliser(b0); rendreTout(); location.hash = "#simulateur"; window.scrollTo(0, 0); } return; }
  majTeam(function (t) {
    if (act === "gauche" && i > 0) { var x = t[i - 1]; t[i - 1] = t[i]; t[i] = x; }
    else if (act === "droite" && i < n - 1) { var y = t[i + 1]; t[i + 1] = t[i]; t[i] = y; }
    else if (act === "vider") t[i] = null;
    else if (act === "max" && t[i]) t[i] = buildMax(t[i].perso);
  });
});
el("team-remplir").addEventListener("click", function () {
  var n = placesMode(etat.modeTeam);
  var meilleurs = PERSOS.filter(function (p) { return p.d > 0; }).sort(function (a, b) { return dpsMax(b) - dpsMax(a); }).slice(0, n);
  majTeam(function (t) { for (var i = 0; i < n; i++) t[i] = meilleurs[i] ? buildMax(meilleurs[i].n) : null; });
});
el("team-max").addEventListener("click", function () { majTeam(function (t) { t.forEach(function (b, i) { if (b) t[i] = buildMax(b.perso); }); }); });
el("team-vider").addEventListener("click", function () { majTeam(function (t) { for (var i = 0; i < t.length; i++) t[i] = null; }); });

/* ---------------- arbre de compétences ---------------- */
var JEU = JSON.parse(document.getElementById("donnees-jeu").textContent);
var GROUPES_ARBRE = [["Arbre", "Arbre principal", "Payé en or (¥)."], ["Loot", "Loot", "S'ouvre avec « Loot » dans l'arbre principal. Payé en or."], ["Player", "Player", "S'ouvre avec « Player » dans l'arbre principal. Payé en or."], ["Prestige", "Arbre de prestige", "S'ouvre avec « Timers » dans l'arbre principal. Payé en points de prestige."]];
var NOEUDS_DPS = { UnitDamageLv: "compte dans le DPS", UnitCritChanceLv: "compte dans le DPS", PlacementSlotLv: "taille de la team normale" };
function rendreArbre() {
  el("arbre-groupes").innerHTML = GROUPES_ARBRE.map(function (g) {
    var noeuds = JEU.arbre.filter(function (x) { return x.groupe === g[0]; });
    return '<div class="section"><h3>' + esc(g[1]) + ' <span class="aide">· ' + noeuds.length + " améliorations</span></h3><p>" + esc(g[2]) + '</p><div class="tableau"><table><thead><tr><th>Amélioration</th><th>Ce que ça fait</th><th>Niveaux</th><th>Au départ → au max</th><th>Coût total</th></tr></thead><tbody>' +
      noeuds.map(function (x) {
        var niv = x.infini ? "∞" : String(x.max);
        var vals = x.infini ? esc(x.detail) + "<br><span class=\"aide\">Il faut : " + esc(x.requis) + "</span>" : esc(x.depart) + " → <b>" + esc(x.niveaux[x.niveaux.length - 1].v) + "</b>";
        var detail = x.infini ? "" : '<details class="noeud-niveaux"><summary class="aide">Voir chaque niveau</summary><table><tbody>' + x.niveaux.map(function (l) { return "<tr><td>Niv. " + l.n + "</td><td>" + esc(l.v) + "</td><td>" + esc(l.p) + "</td></tr>"; }).join("") + "</tbody></table>" + (x.detail ? '<p class="aide">' + esc(x.detail) + "</p>" : "") + "</details>";
        return "<tr><td><b>" + esc(x.nom) + "</b>" + (NOEUDS_DPS[x.id] ? '<br><span class="noeud-dps">' + NOEUDS_DPS[x.id] + "</span>" : "") + "</td><td>" + esc(x.effet) + detail + '</td><td class="num">' + niv + "</td><td>" + vals + '</td><td class="num">' + (x.infini ? "—" : esc(x.total)) + "</td></tr>";
      }).join("") + "</tbody></table></div></div>";
  }).join("");
}
function rendreNiveauxArbre() {
  [["arbre-dmg", etat.nivDmg], ["arbre-cc", etat.nivCc], ["arbre-slot", etat.nivSlot]].forEach(function (x) { if (document.activeElement !== el(x[0])) el(x[0]).value = x[1]; });
}
function majNiveaux() {
  etat.nivDmg = niveau(el("arbre-dmg").value, 10, etat.nivDmg);
  etat.nivCc = niveau(el("arbre-cc").value, 5, etat.nivCc);
  etat.nivSlot = Math.max(2, niveau(el("arbre-slot").value, 10, etat.nivSlot));
  el("niv-dmg").value = etat.nivDmg; el("niv-cc").value = etat.nivCc;
  cacheMax = null; cacheClasse = {};
  rendreResultat(); rendreGardes(); rendreCartes(); rendreTableMutations(); rendreTableTraits(); rendreTeam(); ecrire();
}
["arbre-dmg", "arbre-cc", "arbre-slot"].forEach(function (id) {
  el(id).addEventListener("input", majNiveaux);
  el(id).addEventListener("change", rendreNiveauxArbre);
});

/* ---------------- prestiges ---------------- */
var COULEURS_RANG = { Unranked: "#8a8fa8", Bronze: "#b0703c", Silver: "#8f9bb0", Gold: "#d4a017", Platinum: "#22a39a", Diamond: "#4f8ff7", Master: "#a855f7", Grandmaster: "#ef4444", Challenger: "#f59e0b" };
function rangChip(r) { var t = r.split(" ")[0]; return '<span class="rang-chip" style="--c:' + (COULEURS_RANG[t] || "#8a8fa8") + '">' + esc(r) + "</span>"; }
function rendrePrestiges() {
  el("table-prestiges").innerHTML = JEU.prestiges.map(function (x) {
    return '<tr><td class="num"><b>' + x.p + "</b></td><td>" + rangChip(x.rang) + '</td><td class="num">' + x.niveau + '</td><td class="num">+' + x.or + ' %</td><td class="num">+' + x.chance + ' %</td><td class="num">+' + x.points + '</td><td class="num">' + x.total + "</td></tr>";
  }).join("");
}

/* ---------------- index ---------------- */
function rendreIndex() {
  var q = norm(el("i-texte").value.trim());
  function garde(p) { return !q || norm(p.n + " " + p.v + " " + (p.tags || []).join(" ") + " " + (p.al || "")).indexOf(q) >= 0; }
  var groupes = {};
  PERSOS.forEach(function (p) { if (garde(p)) (groupes[p.ra || "Autres"] = groupes[p.ra || "Autres"] || []).push(p); });
  var ordre = RARETES.concat(["Autres"]).reverse();
  el("index-rarete").innerHTML = ordre.filter(function (r) { return groupes[r]; }).map(function (r) {
    var l = groupes[r].sort(function (a, b) { return a.n.localeCompare(b.n); });
    return '<div class="rar-groupe"><h3>' + rarChip(r) + ' <span class="aide">' + l.length + " perso" + (l.length > 1 ? "s" : "") + '</span></h3><div class="mini-cartes">' + l.map(function (p) {
      return '<button type="button" class="mini-carte" data-fiche="' + esc(p.n) + '"><b>' + esc(p.n) + '</b><span class="vrai">' + esc(p.v) + '</span><span class="chips">' + typeChip(p.ca) + elChip(p) + (p.tags || []).map(function (t) { return '<span class="chip">' + esc(t) + "</span>"; }).join("") + "</span></button>";
    }).join("") + "</div></div>";
  }).join("") || '<div class="vide">Aucun perso trouvé.</div>';
  el("index-familles").innerHTML = JEU.familles.filter(function (f) { return !q || norm(f.tag + " " + f.serie + " " + f.membres.join(" ")).indexOf(q) >= 0; }).map(function (f) {
    return '<div class="famille"><span class="serie">' + esc(f.serie || "Autres") + "</span><h3>" + esc(f.tag) + ' <span class="aide">· ' + f.membres.length + ' persos</span></h3><div class="chips">' + f.membres.map(function (m) { return '<button type="button" class="chip" data-fiche="' + esc(m) + '">' + esc(m) + "</button>"; }).join("") + "</div>" +
      (f.effets.length ? "<ul>" + f.effets.map(function (e) { return "<li><b>" + esc(e.perso) + "</b> (" + e.nb + " persos) : " + esc(e.txt) + "</li>"; }).join("") + "</ul>" : '<p class="aide">Pas de synergie pour cette famille.</p>') + "</div>";
  }).join("");
}
el("i-texte").addEventListener("input", rendreIndex);
el("vue-index").addEventListener("click", function (e) { var t = e.target.closest("[data-fiche]"); if (t) ouvrirFiche(t.getAttribute("data-fiche")); });

