# Lire le kit d'un perso et le traduire en chiffres

Jeu Roblox **Defeat Anime RNG** (tower defense : des ennemis avancent vers la base, tes persos posés les attaquent).
But : pour chaque perso, transformer **tout son texte de jeu** (passifs, passif 3★, capacité active, synergie, lien)
en chiffres qu'un programme utilise pour faire une tier list par mode de jeu. Lis **chaque ligne** du texte.

## Ce que le programme sait déjà (ne pas le recompter)
- Ses stats de base : dégâts d'un coup, temps entre 2 attaques (SPA), chance de crit, dégâts crit.
- Le build max : 10★, meilleur trait, meilleure mutation, accessoires. Les crits moyens sont déjà dans « un coup ».
- **Unité de mesure** : sauf indication, tout est en **% d'un coup normal du perso** (« 100 » = un coup de plus).

## Deux situations à décrire à chaque fois
- **un** : contre **un seul boss**, combat long (3 min), aucun autre ennemi, **aucun kill** (le boss ne meurt pas).
  Les cumuls sur le même ennemi montent au maximum. Les effets « à chaque kill » ne marchent pas.
- **vagues** : des vagues d'ennemis faibles et normaux, **environ 8 ennemis** sur la carte, ils meurent vite
  (environ **1 kill toutes les 2 s** pour ce perso), des Elites de temps en temps, rarement un boss.
  Les cumuls sur un même ennemi restent petits (l'ennemi meurt avant). Les effets « à chaque kill » marchent bien.

## Synergies et liens
**Compte-les comme actifs** (on suppose que le joueur joue la famille ou le perso lié) — sauf si la famille a moins de
3 persos dans le jeu (le nombre est donné dans `tags`) ou si le lien demande un perso qui n'existe pas. Mets dans `notes`
ce qui vient d'une synergie ou d'un lien (ex. « +10 % dégâts (synergie Hashira) »).

## Format : un objet JSON par perso (tous les champs sont optionnels sauf `n`)
```json
{
  "n": "nom exact du perso",
  "att_un": 0,          // dégâts EN PLUS à chaque attaque normale contre le boss, en % du coup (procs, Bleed/Burn posés par les attaques, follow-ups, coups bonus), en moyenne (chance × effet)
  "att_vagues": 0,      // pareil en vagues, en additionnant les autres ennemis touchés (zone, ricochet, perçant : ex. 40 % à ~2 ennemis proches = +80)
  "att_crit": false,    // true si ces dégâts en plus peuvent faire des crits
  "dot_un": 0,          // dégâts par SECONDE qui ne dépendent pas des attaques (aura, DOT qui tique tout seul), en % du coup par seconde
  "dot_vagues": 0,      // pareil en vagues, additionné sur tous les ennemis touchés
  "soi_un": {},         // boosts sur lui-même en régime normal contre le boss, MOYENNÉS dans le temps : {"dmg": %, "vit": % vitesse d'attaque, "cc": % chance crit, "cd": % dégâts crit, "boss": % dégâts aux boss}
  "soi_vagues": {},     // pareil en vagues (ex. bonus après un kill, cumuls qui retombent)
  "capa": {             // sa capacité active (bloc [CAPACITÉ]) ; absent s'il n'en a pas
    "declencheur": "recharge",   // "recharge" (normal), "attaques" (revient tous les n attaques), "kills" (il faut n kills), "une_fois", "aucun" (ne fait rien d'utile ici)
    "n": 0,             // pour "attaques" ou "kills" : combien
    "un": 0,            // dégâts sur le boss à chaque utilisation, en % du coup (tous les coups et ticks additionnés)
    "vagues": 0,        // dégâts en vagues à chaque utilisation, ADDITIONNÉS sur tous les ennemis touchés (toute la carte = 8 ennemis)
    "crit": true,       // ses dégâts peuvent faire des crits ?
    "soi": {},          // boost sur lui pendant la capacité : {"dmg", "vit", "cc", "cd", "dur": secondes}
    "sans_attaque": 0   // secondes pendant lesquelles il n'attaque plus (canalise, se stun lui-même…)
  },
  "ctl": [              // contrôles des ennemis
    {"type": "stun", "s": 2, "zone": "carte", "source": "capa", "boss": false}
    // type : stun (étourdir, geler, arrêter le temps, soulever), recul (faire marcher en arrière, repousser), slow (ralentir : mets "force": % de ralentissement)
    // zone : carte (tous les ennemis), zone (une zone, plusieurs ennemis), cible (un seul)
    // source : capa (à chaque capacité), attaques (mets "chance": % par attaque, ou "n": toutes les n attaques), passif (mets "uptime": part du temps 0 à 1)
    // boss : true seulement si le texte dit que ça marche aussi sur les boss
  ],
  "soutien": [          // ce qu'il donne aux AUTRES persos (buffs d'alliés, malus sur les ennemis qui aident toute l'équipe)
    {"stat": "dmg", "val": 10, "portee": "equipe", "source": "toujours", "un": true, "vagues": true}
    // stat : dmg, vit, spa (− % de temps entre attaques), cc, cd, ampli (ennemi Vulnerable/Broken/Exposed : prend + % de dégâts), boss (dégâts aux boss)
    // portee : equipe, voisins (ses 2 voisins ou quelques cases), tag:NomDuTag (une famille), physiques, magiques
    // source : toujours, capa (mets "dur": secondes), attaques (mets "uptime" 0 à 1)
    // un / vagues : est-ce que ça marche contre un boss seul / en vagues
  ],
  "invoc_un": 0,        // dégâts par seconde de ses invocations contre le boss, en % du coup par seconde
  "invoc_vagues": 0,    // pareil en vagues (additionné sur les ennemis)
  "notes": "phrase courte en français simple : les hypothèses, ce qui vient d'une synergie, ce qui est incertain"
}
```

## Règles
- **Tout en moyenne** : un effet à 30 % de chance qui fait 50 % → 15. Un buff de 20 s toutes les 60 s → 1/3 du buff.
- **Ne compte pas deux fois** : un effet de la capacité va dans `capa`, pas dans `att_*` ni `soi_*`.
- Un effet qui **change avec les étoiles** : prends la version 10★ (donc les passifs 3★ sont actifs).
- Une **transformation temporaire** (formes Marked, Resurreccion…) : moyenne selon le temps passé dans la forme, sauf si
  le perso lui-même EST la forme (son texte dit « Forme temporaire » : décris-le dans sa forme).
- Un **exécute** (tue un ennemi sous X % de PV) : en vagues compte un peu de dégâts en plus ; contre le boss : X % des PV
  du boss une fois → presque rien sur 3 min, mets-le dans `notes`.
- Si un chiffre manque dans le texte (ex. « deals damage » sans % ), mets une valeur prudente et dis-le dans `notes`.
- Les effets de soin, de PV, de bouclier, d'XP, d'or, de chance de butin : ne comptent pas (mets-les dans `notes` si importants).
- **Aucune invention** : seulement ce que dit le texte du perso.

## Exemples (à suivre)
**Ken (Centipede)** (Faim +1/s, −10 par ennemi tué ; paliers 30/60/100 ; à 3★ ses attaques font saigner 2 ticks de Faim % du coup ;
coups qui touchent aussi à 40 % les ennemis à 10 studs ; capacité +30 Faim, synergie Ghoul +50 Faim et +10 % dégâts 10 s) :
```json
{"n": "Ken (Centipede)", "att_un": 240, "att_vagues": 120, "soi_un": {"dmg": 100, "cc": 100, "cd": 50},
 "soi_vagues": {}, "capa": {"declencheur": "recharge", "un": 0, "vagues": 0, "soi": {"dmg": 10, "dur": 10}},
 "notes": "Contre un boss la Faim monte à 120 (palier 100 + saignement 2 × 120 %). En vagues, −10 de Faim par kill : elle reste vers 20 (saignement 2 × 20 % + coup de zone 40 % sur ~2 ennemis). Capacité : +50 de Faim et +10 % 10 s (synergie Ghoul)."}
```
**Joe (Act 4)** (Infinite Spin : DOT qui tique chaque seconde, posé une fois par ennemi, 5 → 20 % par tick selon le nombre de procs,
ralentit jusqu'à 20 %, rend Vulnerable jusqu'à 20 % à 3★ ; capacité : Tusk Beatdown une seule fois par ennemi après 20 procs) :
```json
{"n": "Joe (Act 4)", "dot_un": 20, "dot_vagues": 50, "capa": {"declencheur": "une_fois", "un": 150, "vagues": 0},
 "ctl": [{"type": "slow", "force": 20, "s": 0, "zone": "cible", "source": "passif", "uptime": 0.8}],
 "soutien": [{"stat": "ampli", "val": 20, "portee": "equipe", "source": "toujours", "un": true, "vagues": false}],
 "notes": "Infinite Spin tique tout seul chaque seconde (20 % par tick au maximum contre un boss). En vagues les ennemis meurent avant les gros paliers. Vulnerable 20 % surtout contre un boss."}
```
**Gometa** (capacité : ×1,5 dégâts et vitesse 20 s ; synergie Super Warriors : toutes les 25 s un Super Warrior au hasard gagne +50 % dégâts et +15 % vitesse 10 s) :
```json
{"n": "Gometa", "soi_un": {"dmg": 7, "vit": 2}, "soi_vagues": {"dmg": 7, "vit": 2},
 "capa": {"declencheur": "recharge", "un": 0, "vagues": 0, "soi": {"dmg": 50, "vit": 50, "dur": 20}},
 "notes": "Synergie Limit Break comptée : environ 1 fois sur 3 pour lui (3 Super Warriors), soit +50 % pendant 10 s toutes les 75 s."}
```

## À rendre
Un fichier JSON `effets/lot_<numéro>.json` : une **liste** avec un objet par perso du lot (dans le même ordre).
Écris-le avec Python (`json.dump(liste, f, ensure_ascii=False, indent=1)`) puis relis-le pour vérifier qu'il se charge.
