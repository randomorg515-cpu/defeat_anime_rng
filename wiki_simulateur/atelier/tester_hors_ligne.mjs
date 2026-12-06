// Test « sans internet » : Edge sans fenêtre, piloté par le protocole DevTools.
// 1) ouvre le site (serveur local), laisse le service worker garder les fichiers ; 2) coupe le serveur ; 3) rouvre des pages.
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readdirSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Edge : variable d'environnement EDGE, sinon les emplacements habituels de Windows
const EDGE = [process.env.EDGE, "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
  "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
  ...(() => { try { const d = "C:/Program Files (x86)/Microsoft/EdgeCore"; return readdirSync(d).sort().reverse().map((v) => `${d}/${v}/msedge.exe`); } catch { return []; } })(),
].find((f) => f && existsSync(f));
if (!EDGE) { console.error("Edge introuvable : mets son chemin dans la variable EDGE."); process.exit(1); }
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "..", "site_simulateur"); // defeat_anime_rng/site_simulateur
const PORT = 8766, DEBUG = 9333;
const dormir = (ms) => new Promise((r) => setTimeout(r, ms));

let srv = spawn("python", ["-I", "-m", "http.server", String(PORT)], { cwd: SITE, stdio: "ignore" });
await dormir(1200);
const profil = mkdtempSync(join(tmpdir(), "edge-sw-"));
const edge = spawn(EDGE, ["--headless=new", "--disable-gpu", `--remote-debugging-port=${DEBUG}`, `--user-data-dir=${profil}`, "about:blank"], { stdio: "ignore" });
let cibles = null;
for (let i = 0; i < 30 && !cibles; i++) { await dormir(300); try { cibles = await (await fetch(`http://127.0.0.1:${DEBUG}/json/list`)).json(); } catch { /* pas prêt */ } }
const page = cibles.find((t) => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r));
let id = 0; const attente = new Map(), ecouteurs = [];
const erreurs = [];
ws.addEventListener("message", (m) => {
  const d = JSON.parse(m.data);
  if (d.id && attente.has(d.id)) { attente.get(d.id)(d); attente.delete(d.id); return; }
  if (d.method === "Runtime.exceptionThrown") erreurs.push(d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text);
  if (d.method === "Runtime.consoleAPICalled" && d.params.type === "error") erreurs.push(d.params.args.map((a) => a.value || a.description).join(" "));
  ecouteurs.forEach((f) => f(d));
});
const envoyer = (method, params = {}) => new Promise((r) => { const k = ++id; attente.set(k, r); ws.send(JSON.stringify({ id: k, method, params })); });
const evenement = (nom, ms) => new Promise((r) => { const t = setTimeout(() => r(null), ms); const f = (d) => { if (d.method === nom) { clearTimeout(t); ecouteurs.splice(ecouteurs.indexOf(f), 1); r(d); } }; ecouteurs.push(f); });
async function aller(url) { const e = evenement("Page.loadEventFired", 15000); await envoyer("Page.navigate", { url }); await e; await dormir(400); }
async function js(expr) { const r = await envoyer("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true }); return r.result?.result?.value ?? r.result?.exceptionDetails?.text; }

await envoyer("Page.enable"); await envoyer("Runtime.enable");
const base = `http://localhost:${PORT}`;
await aller(`${base}/`);
console.log("accueil redirige vers :", await js("location.pathname"));
await aller(`${base}/fr/index.html`);
console.log("service worker :", await js("navigator.serviceWorker.ready.then(r => r.active ? r.active.state : 'aucun')"));
await dormir(5000); // il garde les pages de la langue
console.log("cache :", JSON.stringify(await js("caches.keys().then(async ks => { const o = {}; for (const k of ks) o[k] = (await (await caches.open(k)).keys()).length; return o; })")));
await aller(`${base}/fr/index.html`);
console.log("page contrôlée par le service worker :", await js("!!navigator.serviceWorker.controller"));
console.log("manifeste :", await js("fetch('/manifest.webmanifest').then(r => r.json()).then(m => m.name + ' · ' + m.icons.length + ' icônes')"));

srv.kill(); await dormir(1000);
console.log("--- serveur coupé (comme sans internet) ---");
console.log("le serveur répond encore ?", await js(`fetch('${base}/fr/index.html', {cache: 'no-store'}).then(() => 'oui (par le cache)').catch(() => 'non')`));
for (const p of ["team.html", "traits.html", "collection.html", "world.html", "gear.html", "news.html"]) {
  erreurs.length = 0;
  await aller(`${base}/fr/${p}`);
  console.log(p.padEnd(16), await js("document.title + ' | contenu : ' + (document.querySelector('main section') ? 'oui' : 'NON') + ' | persos : ' + (window.DONNEES_PERSOS || []).length"), erreurs.length ? "ERREURS " + erreurs.join(" / ") : "");
}
await aller(`${base}/de/team.html`);
console.log("de/team (jamais ouverte) :", await js("document.title + ' · ' + location.pathname"));
edge.kill();
process.exit(0);
