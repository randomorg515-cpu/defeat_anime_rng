"use strict";
var dernierFocus = null, ficheOuverte = "";
/* image du perso (la couverture de sa carte sur le Trello officiel) ; le cadre coupe les boutons du jeu, à droite de l'image */
function imagePerso(p, classe) {
  if (!p.im) return '<span class="' + classe + ' sans-image" aria-hidden="true"></span>';
  return '<span class="' + classe + '"><img src="../commun/persos/' + esc(p.im) + '.webp" alt="" loading="lazy" decoding="async"></span>';
}
/* ---------------- mutation conseillée selon le mode de jeu ---------------- */
var LETTRES_MUT = { S: "seraph", G: "genius", H: "honored" };
var RANGS_MUT = [N("Recommandée"), N("Alternative"), N("Alternative 2")];
var RANGS_MUT_COURT = [N("recommandée"), N("alternative"), N("alternative 2")];
var RAISONS_MUT = {
  crit: N("Il fait beaucoup de coups critiques : Genius les rend ×1,25 plus forts."),
  vitesse: N("Tout vient de ses attaques : Seraph le fait attaquer 15 % plus vite."),
  capa: N("Sa capacité fait une grosse partie de ses dégâts : Honored la relance plus souvent."),
  ctl: N("Il sert surtout à contrôler les ennemis avec sa capacité : Honored la relance plus souvent."),
  eq: N("Il sert surtout à booster l'équipe avec sa capacité : Honored la relance plus souvent."),
  ctl_att: N("Ses contrôles viennent de ses attaques : Seraph le fait attaquer plus vite."),
  eq_att: N("Son boost d'équipe vient de ses attaques : Seraph le fait attaquer plus vite.")
};
function choixMut(p) {
  var c = (p.mc || {})[etat.modeMut]; if (!c) return [];
  return c.o.split("").map(function (l, i) { return { m: MUT[LETTRES_MUT[l]], e: c.e[i] }; });
}
function rangMut(p, id) { var l = choixMut(p); for (var i = 0; i < l.length; i++) if (l[i].m.id === id) return i; return -1; }
function selectModeMut() {
  return '<select class="mode-mut" data-mode-mut aria-label="' + esc(T("Mode de jeu")) + '">' + MODES_MUT.map(function (m) {
    return '<option value="' + m.id + '"' + (etat.modeMut === m.id ? " selected" : "") + ">" + esc(T(m.nom)) + "</option>";
  }).join("") + "</select>";
}
function blocMutation(p) {
  var l = choixMut(p); if (!l.length) return "";
  var c = p.mc[etat.modeMut];
  return '<div class="mut-conseil">' + selectModeMut() + '<ul class="mut-choix">' + l.map(function (x, i) {
    var ecart = !i ? "" : Math.abs(x.e) < 0.5 ? T("presque pareil") : T("{v} % de moins", { v: dec(Math.round(Math.abs(x.e))) });
    return "<li><span class=\"chip" + (i ? "" : " bon") + '">' + esc(T(RANGS_MUT[i])) + "</span> <b>" + esc(x.m.nom) + "</b>" + (ecart ? ' <span class="aide">' + esc(ecart) + "</span>" : "") + "</li>";
  }).join("") + "</ul>" + (RAISONS_MUT[c.r] ? '<p class="aide">' + esc(T(RAISONS_MUT[c.r])) + "</p>" : "") + "</div>";
}
/* changer de mode : partout sur le site (gardé), la fiche ouverte et la page se refont */
document.addEventListener("change", function (e) {
  var s = e.target.closest ? e.target.closest("[data-mode-mut]") : null; if (!s) return;
  etat.modeMut = s.value; ecrire();
  if (ficheOuverte) ouvrirFiche(ficheOuverte, true);
  if (typeof surModeMut === "function") surModeMut();
});
/* la même chose à partir d'un nom (rien si ce n'est pas un perso) */
function imageNom(n, classe) { return PAR_NOM[n] ? imagePerso(PAR_NOM[n], classe) : ""; }
/* image d'un objet, accessoire, épée, zone ou raid (couverture de sa carte Trello) ; rien s'il n'en a pas */
function imageObjet(n, classe) {
  var f = (JEU.imgObj || {})[n];
  return f ? '<span class="' + classe + '"><img src="../commun/objets/' + esc(f) + '.webp" alt="" loading="lazy" decoding="async"></span>' : "";
}
/* ---------- Update 16 : la quête de Simo, sur les fiches de Simo, Simo (Mecha) et Simo (Spiral) ----------
   Les 8 endroits viennent du jeu (JEU.quete_simo.sites, dans le même ordre) : le jeu en donne 4 à chaque joueur. */
var PERSOS_QUETE_SIMO = { "Simo": 1, "Simo (Mecha)": 1, "Simo (Spiral)": 1 };
var ENDROITS_SIMO = [
  [N("Tour infinie"), N("Derrière tes persos, derrière le pilier.")],
  [N("Le jeu de base (là où tu arrives)"), N("À gauche du portail des raids.")],
  [N("Raid Rio's Mansion (n'importe quelle difficulté)"), N("Au pilier le plus proche de Rio, de son côté.")],
  [N("Zone 22 : 11th Ward"), N("En haut à gauche de la zone.")],
  [N("Raid Crimson Gate, le portail d'Igris (n'importe quelle difficulté)"), N("À gauche du boss.")],
  [N("Zone 3 : Planek"), N("Dans le coin en haut à droite, derrière l'arbre.")],
  [N("Zone 23 : Falconia"), N("Au centre de la carte.")],
  [N("Raid de guilde (entraînement ou vrai)"), N("Derrière le support des persos.")]
];
function blocQueteSimo(p) {
  var q = JEU.quete_simo; if (!PERSOS_QUETE_SIMO[p.n] || !q || !q.sites) return "";
  var lignes = q.sites.map(function (x, i) {
    var fr = ENDROITS_SIMO[i], ou = fr ? T(fr[0]) : String(x.en || "").split(" - ")[0], quoi = fr ? T(fr[1]) : String(x.en || "").split(" - ").slice(1).join(" - ");
    return '<tr><td class="num">' + (i + 1) + "</td><td><b>" + esc(ou) + "</b></td><td>" + esc(quoi) + "</td></tr>";
  }).join("");
  var barres = (q.barres || []).map(function (b) { return esc(b[0]) + " " + nb(b[1]); }).join(" · ");
  return '<details class="pli quete-simo" open><summary>' + T("La quête de Simo : où creuser les pièces du Mecha") + "</summary>" +
    '<ol class="etapes">' +
    "<li>" + T("Il te faut un Simo et une Hand Drill. Les deux tombent au World Raid Anti-Spiral (30 % chacun ; la Hand Drill seulement si Simo tombe aussi).") + "</li>" +
    "<li>" + T("Parle au gamin dans la Plaza : il te donne {n} endroits où creuser, tirés au hasard parmi les {t} du tableau.", { n: q.par_partie || 4, t: q.sites.length }) + "</li>" +
    "<li>" + T("Tiens la Hand Drill en main : elle brille quand tu es à moins de {b} studs d'un de tes endroits, de plus en plus fort quand tu t'approches. À moins de {r} studs, appuie sur {k} pour creuser.", { b: q.brille || 220, r: q.creuser || 7, k: esc(q.touche || "F") }) + "</li>" +
    "<li>" + T("Chaque endroit donne une pièce : {liste}. Avec les {n}, retourne voir le gamin et lie-les à un Simo : il devient Simo (Mecha).", { liste: (q.pieces || []).map(esc).join(", "), n: (q.pieces || []).length || 4 }) + "</li>" +
    "<li>" + T("Fais combattre Simo (Mecha) pour charger les 4 barres du Mecha (objectifs du jeu : {b}).", { b: barres }) + "</li>" +
    "<li>" + T("Quand le Mecha est chargé, fais-lui taper l'Anti-Spiral au World Raid : il devient Simo (Spiral).") + "</li>" +
    "</ol>" +
    '<div class="tableau"><table><thead><tr><th>#</th><th>' + T("Où") + "</th><th>" + T("Endroit exact") + "</th></tr></thead><tbody>" + lignes + "</tbody></table></div>" +
    '<p class="aide">' + T("Tes endroits ne sont pas les mêmes que ceux des autres joueurs. Si ta Hand Drill reste éteinte à un endroit du tableau, ce n'est pas un des tiens (le jeu dit « Your drill feels no spiral energy here »). Le gamin peut tout recommencer : la foreuse montre alors de nouveaux endroits, et tu gardes les pièces déjà trouvées.") + "</p>" +
    "</details>";
}
function ouvrirFiche(nom, garderFocus) {
  var p = PAR_NOM[nom]; if (!p) return;
  if (!garderFocus) dernierFocus = document.activeElement;
  ficheOuverte = nom;
  var setConseil = conseilSet(p);
  var sp = p.ex && SPECIAUX[p.ex] ? SPECIAUX[p.ex].map(function (x) { return x.nom + (x.v ? " (+" + x.v + signePct() + ")" : ""); }).join(", ") : "";
  el("fenetre").innerHTML =
    '<div class="fenetre-tete">' + (p.im ? imagePerso(p, "fiche-img") : "") + '<div class="fiche-nom"><h2 id="fen-titre">' + esc(p.n) + '</h2><span class="vrai">' + esc(p.v) + (p.tg ? " · " + esc(p.tg) : "") + '</span><div class="chips">' + rarChip(p.ra) + typeChip(p.ca) + elChip(p) + sourceChip(p) + chipsRoles(p) + '</div></div><button type="button" class="btn petit" id="fen-fermer">' + T("Fermer") + "</button></div>" +
    '<div class="stats"><div class="stat"><span>' + T("Dégâts") + "</span><b>" + (p.d > 0 ? fmt(p.d) : "?") + '</b></div><div class="stat"><span>' + T("Attaque") + "</span><b>" + (p.s > 0 ? secondes(p.s) : "?") + '</b></div><div class="stat"><span>' + T("Crit") + "</span><b>" + pct(p.cc) + '</b></div><div class="stat"><span>' + T("Dégâts crit") + "</span><b>" + pct(p.cd) + '</b></div><div class="stat"><span>' + T("DPS max") + "</span><b>" + fmt(dpsMax(p)) + "</b></div></div>" +
    (p.w ? "<p>" + esc(T(p.w)) + "</p>" : "") + (p.no ? '<p class="aide">' + esc(T(p.no)) + "</p>" : "") +
    '<dl class="conseils" style="margin:0">' +
      (setConseil ? "<div><dt>" + T("Set conseillé") + "</dt><dd>" + esc(setConseil) + "</dd></div>" : "") +
      (sp ? "<div><dt>" + T("Accessoire spécial") + "</dt><dd>" + esc(sp) + "</dd></div>" : "") +
      (p.mc ? "<div><dt>" + T("Mutation") + "</dt><dd>" + blocMutation(p) + "</dd></div>" : "") +
      (p.sy && p.sy.nom ? "<div><dt>" + T("Synergie") + "</dt><dd>" + esc(p.sy.nom) + (p.sy.condition ? dp() + esc(condSyn(p.sy.condition)) : "") + "</dd></div>" : "") +
      (p.de && p.de.length ? "<div><dt>" + T("Vient de") + "</dt><dd>" + p.de.map(lienFiche).join(", ") + "</dd></div>" : "") +
      (p.ev && p.ev.length ? "<div><dt>" + T("Évolue en") + "</dt><dd>" + p.ev.map(lienFiche).join(", ") + "</dd></div>" : "") +
    "</dl>" + blocQueteSimo(p) +
    '<div class="ligne-btn"><button type="button" class="btn prim" id="fen-simuler">' + T("Tester ce perso") + '</button><button type="button" class="btn" id="fen-jelai" aria-pressed="' + jeLAi(p.n) + '">' + (jeLAi(p.n) ? "✓ " + T("Je l'ai") : T("Je l'ai")) + "</button>" + (p.t ? '<a class="btn" href="https://trello.com/c/' + esc(p.t) + '" target="_blank" rel="noopener">' + T("Carte Trello") + "</a>" : "") + "</div>" +
    "<h3>" + T("Capacités (texte du jeu)") + '</h3><div class="kit" style="max-height:none">' + kitHtml(p.k) + "</div>";
  el("voile").hidden = false;
  if (!garderFocus) el("fen-fermer").focus();
  el("fen-fermer").addEventListener("click", fermerFiche);
  el("fen-simuler").addEventListener("click", function () { fermerFiche(); testerPerso(p.n); });
  el("fen-jelai").addEventListener("click", function () {
    basculerJeLAi(p.n);
    this.setAttribute("aria-pressed", String(jeLAi(p.n)));
    this.textContent = jeLAi(p.n) ? "✓ " + T("Je l'ai") : T("Je l'ai");
  });
  el("fenetre").querySelectorAll("[data-fiche-lien]").forEach(function (a) { a.addEventListener("click", function () { ouvrirFiche(a.getAttribute("data-fiche-lien")); }); });
}
function lienFiche(n) { return PAR_NOM[n] ? '<button type="button" class="btn lien" data-fiche-lien="' + esc(n) + '">' + esc(n) + "</button>" : esc(n); }
function fermerFiche() { el("voile").hidden = true; ficheOuverte = ""; if (dernierFocus && dernierFocus.focus) dernierFocus.focus(); }
el("voile").addEventListener("click", function (e) { if (e.target === el("voile")) fermerFiche(); });
document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !el("voile").hidden) fermerFiche(); });
