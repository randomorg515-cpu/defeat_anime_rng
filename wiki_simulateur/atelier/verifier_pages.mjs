// Ouvre toutes les pages du site dans toutes les langues (Edge sans fenêtre) et signale les erreurs JavaScript.
// Usage (dans atelier/) : node verifier_pages.mjs   — lance son propre serveur sur le port 8767.
import { spawn } from "node:child_process";
import { existsSync, mkdtempSync, readdirSync, rmSync } from "node:fs";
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
const PORT = 8767, DEBUG = 9334;
const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
const LANGUES = ["fr", "en", "es", "br", "pt", "de", "ru"];
const PAGES = readdirSync(join(SITE, "fr")).filter((f) => f.endsWith(".html"));

// le port doit être libre, sinon on testerait un autre serveur
try { await fetch(`http://localhost:${PORT}/`); console.error(`Le port ${PORT} est déjà pris : ferme l'autre serveur et relance.`); process.exit(1); } catch { /* libre */ }
const srv = spawn("python", ["-I", "-m", "http.server", String(PORT)], { cwd: SITE, stdio: "ignore" });
await dormir(1200);
const profil = mkdtempSync(join(tmpdir(), "edge-pages-"));
const edge = spawn(EDGE, ["--headless=new", "--disable-gpu", `--remote-debugging-port=${DEBUG}`, `--user-data-dir=${profil}`, "about:blank"], { stdio: "ignore" });
const finir = async (code) => { edge.kill(); srv.kill(); await dormir(800); try { rmSync(profil, { recursive: true, force: true }); } catch { /* Edge pas encore fermé */ } process.exit(code); };
let cibles = null;
for (let i = 0; i < 30 && !cibles; i++) { await dormir(300); try { cibles = await (await fetch(`http://127.0.0.1:${DEBUG}/json/list`)).json(); } catch { /* pas prêt */ } }
const cible = cibles && cibles.find((t) => t.type === "page");
if (!cible) { console.error("Edge n'a pas démarré."); await finir(1); }
const ws = new WebSocket(cible.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r));
let id = 0; const attente = new Map(), ecouteurs = [], erreurs = [];
ws.addEventListener("message", (m) => {
  const d = JSON.parse(m.data);
  if (d.id && attente.has(d.id)) { attente.get(d.id)(d); attente.delete(d.id); return; }
  if (d.method === "Runtime.exceptionThrown") erreurs.push(d.params.exceptionDetails.exception?.description?.split("\n")[0] || d.params.exceptionDetails.text);
  if (d.method === "Runtime.consoleAPICalled" && d.params.type === "error") erreurs.push(d.params.args.map((a) => a.value || a.description).join(" "));
  ecouteurs.forEach((f) => f(d));
});
const envoyer = (method, params = {}) => new Promise((r) => { const k = ++id; attente.set(k, r); ws.send(JSON.stringify({ id: k, method, params })); });
const evenement = (nom, ms) => new Promise((r) => { const t = setTimeout(() => r(null), ms); const f = (d) => { if (d.method === nom) { clearTimeout(t); ecouteurs.splice(ecouteurs.indexOf(f), 1); r(d); } }; ecouteurs.push(f); });
async function js(expr) { const r = await envoyer("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true }); return r.result?.result?.value; }
await envoyer("Page.enable"); await envoyer("Runtime.enable");

let mauvaises = 0;
for (const l of LANGUES) {
  for (const p of PAGES) {
    erreurs.length = 0;
    const e = evenement("Page.loadEventFired", 15000);
    await envoyer("Page.navigate", { url: `http://localhost:${PORT}/${l}/${p}` });
    await e; await dormir(500);
    // essai de la recherche sur chaque page
    const rech = await js("(() => { const c = document.getElementById('rs-champ'); if (!c) return 'pas de recherche'; c.value = 'light'; c.dispatchEvent(new Event('input')); const n = document.querySelectorAll('#rs-liste [data-rs]').length; c.value = ''; c.dispatchEvent(new Event('input')); return n + ' résultats'; })()");
    if (erreurs.length) { mauvaises++; console.log(`${l}/${p}`.padEnd(22), "ERREURS :", erreurs.join(" / ")); }
    else if (!/^\d+ résultats$/.test(rech) || rech === "0 résultats") { mauvaises++; console.log(`${l}/${p}`.padEnd(22), "recherche :", rech); }
  }
}
console.log(mauvaises ? `${mauvaises} page(s) à revoir` : `OK : ${LANGUES.length * PAGES.length} pages sans erreur, recherche active partout`);
await finir(mauvaises ? 1 : 0);
