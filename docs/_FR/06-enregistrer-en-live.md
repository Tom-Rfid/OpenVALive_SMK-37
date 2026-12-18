# 06 — Enregistrer en live, pas à pas

Tout ici marche sur le SMK-37 et sur son jumeau, avec les mêmes gestes. Sur le SMK-37 : **GLOBE** fait les boucles,
**REC** enregistre par-dessus, **SCALE** annule et **CHORD** rétablit (8 pas par piste). Les pads LIVE 2 ont aussi LOOP REC (tapé / tenu, comme GLOBE), les mutes, UNDO et REDO. Les boucles jouent sur une
horloge commune ; l’écran montre la boucle de chaque piste sur sa ligne, la tête de lecture allant de gauche à droite.

Avant tout : **PLAY** (enregistrer demande le transport en marche ; à l’arrêt, l’écran dit « PLAY FIRST »), et choisis
la piste avec SELECT (K1) (1 à 4 ; après 4 vient **A**, la ligne live, qui se joue et ne s’enregistre jamais).

## Les quatre gestes d’un coup d’œil

| Je veux… | Geste | Nom |
|---|---|---|
| faire une nouvelle boucle, de barre à barre | **GLOBE tapé**, je joue, **GLOBE tapé** encore | LOOP REC |
| garder ce que je viens de jouer, sans rien avoir armé | **GLOBE tenu** 0,4 s | GRAB |
| remplacer un passage d’une boucle | **REC tenu** + touches | PUNCH |
| ajouter une couche à chaque tour | **REC tapé** (encore pour arrêter) | overdub |

Chaque prise est un pas d’annulation : **SCALE** la retire, **CHORD** la remet.

## LOOP REC : de barre à barre

![LOOP REC](../img/rec-looprec-fr.svg)

1. Les boucles jouent. Tape **GLOBE** : il clignote vite, un signe infini rouge s’affiche, l’ancienne boucle de la piste
   se tait.
2. Joue. La ligne se peint en vert depuis le début de la prise ; à sa droite, sa longueur et le prochain repère.
3. Tape **GLOBE** encore (ou n’importe quel bouton de menu, ou choisis une autre ligne) : la prise se termine sur la
   barre la plus proche de cet appui. « LOOP CAPTURED T1 3 BARS ». Aucune note jouée : « NO NOTE », rien ne change.

Les deux appuis n’ont jamais besoin d’être exacts : chacun va à la **barre la plus proche, une demi-mesure de chaque
côté**.

![Où elle démarre](../img/rec-snap-fr.svg)

- Appuyé un peu en retard (juste après le « 1 ») : la prise démarre sur ce « 1 », avec les notes jouées depuis.
- Appuyé en avance (tard dans la mesure d’avant) : elle démarre sur le « 1 » suivant.
- À la fin, appuyé tard dans une mesure : la mesure est d’abord finie. Appuyé juste après une barre : elle se termine
  dessus, et ce que tu as joué depuis est déjà le tour suivant de la boucle.
- N’importe quelle longueur, de 1 à 12 mesures (3, 5, 7 aussi). À 12, elle se termine d’elle-même.

**Les repères** à droite de la ligne aident à t’arrêter sur une longueur qui va avec les autres boucles :
« 3/4 BARS » en orange (tu es à 3, la prochaine longueur qui va est 4), « 4 BARS » en menthe (cette longueur va :
arrête maintenant).

**La première boucle règle les autres** : chaque piste vide prend sa longueur (et son départ), et REC dessus enregistre
dans cette longueur. Une piste qui a déjà des notes garde la sienne.

### Exemples

**Une basse de 4 mesures sur la batterie.** La batterie joue sur T4. Choisis T2, tape **GLOBE** juste avant un « 1 »,
joue tes 4 mesures, tape **GLOBE** quand la ligne dit « 4 BARS » en menthe. La basse tourne avec la batterie.

**Une phrase qui démarre en retard.** Tu tapes **GLOBE** un temps après le « 1 » : pas de souci, la prise démarre sur ce
« 1 » et garde les notes jouées pendant ce temps.

**Une boucle de 3 mesures contre 4.** Arrête-toi sur « 3/4 BARS » (orange) au lieu de « 4 BARS » : la boucle fait
3 mesures et glisse contre la batterie, une polyrythmie ; elle se recale toutes les 12 mesures.

**Une boucle lancée n’importe où.** Lancée à la mesure 5, le « 1 » d’une boucle de 3 mesures est quand même à gauche de
sa ligne, et sa tête de lecture repart de là à chaque tour :

![Le « 1 » de la boucle](../img/rec-phase-fr.svg)

## GRAB : garder ce que tu viens de jouer

![GRAB](../img/rec-grab-fr.svg)

Joue librement, sans rien armer. Quand une phrase était bonne, **tiens GLOBE 0,4 s** : la phrase (jusqu’à ta dernière
mesure de silence, 12 mesures au plus) devient la boucle, de la barre de sa première note à la barre la plus proche
de l’appui. À l’arrêt, GRAB prend la dernière phrase et lance le transport avec elle.

**Exemple : improviser, puis attraper.** Sur une piste vide ou coupée, improvise sur la batterie. Après une phrase qui
te plaît, tiens GLOBE : elle boucle tout de suite, en mesure. Sur une piste qui joue, GRAB remplace sa boucle : joue
par-dessus puis attrape, pour lancer une nouvelle couche.

## PUNCH : remplacer un passage

![PUNCH](../img/rec-punch-fr.svg)

**Tiens REC et joue** : dès la première touche, l’ancienne boucle de la piste se tait et ce que la tête de lecture
croise est remplacé par ce que tu joues, jusqu’à REC relâché (« PUNCH DONE »). Le reste de la boucle ne bouge pas.

**Exemple : un nouveau break.** Le dernier temps de la boucle est faible. Tiens REC juste avant, joue le break, lâche
REC après. Pas bon ? **SCALE**.

## Overdub : couche par couche

![Overdub](../img/rec-overdub-fr.svg)

**Tape REC** : la boucle tourne et chaque tour ajoute ce que tu joues ; tape REC encore pour arrêter. Idéal pour la
batterie : la grosse caisse au premier tour, la caisse claire au deuxième, le charley au troisième.

## Quantize : en place, toujours joué

À la fin d’une prise, ses notes sont ramenées vers la grille (QUANTIZE et QUANT FORCE dans OPTION CONTROL, AUTO à 60 %
par défaut) : la première note va sur la double croche la plus proche et le reste suit ; chaque note fait ensuite une
partie du chemin vers sa propre double croche. Un glissé sur les touches garde son rythme, un doublé rapide reste deux
notes, les roulements vont aux triples croches ou aux triolets.

## Jouer les boucles

| Geste | Ce que ça fait |
|---|---|
| **NOTE REPEAT + touches blanches 1–4** | couper / rétablir les pistes 1–4. Couper est immédiat ; rétablir en lecture attend (la touche et la ligne de la piste clignotent vite) |
| **NOTE REPEAT + 2e touche noire** | **UNMUTE ON** : BAR (retour à la mesure suivante) ou LP (retour au début de la boucle de la piste : sa phrase depuis sa première note) |
| **NOTE REPEAT + touche blanche 5** | **MO**, MUTE OTHERS : la piste choisie seule ; encore : les mutes comme avant |
| **NOTE REPEAT + 1re touche noire** | MUTE ALL (A continue) |
| **SEQ + touches blanches 1–5** | boucles de jeu 1 mesure … 1/16 : elles redivisent la boucle en cours (une boucle de DJ) ; SEQ tapé relâche à la double croche suivante |
| **BT + touches blanches** | scènes : 1–8 charger, 9–16 sauver (les sons et les mutes, pas les boucles) |
| **OCT− / OCT+**, une boucle de jeu en cours | la boucle deux fois plus longue / plus courte |

![UNMUTE ON](../img/rec-unmute-fr.svg)

## STEP REC : une boucle pas à pas, à l’arrêt

Transport arrêté, une piste sélectionnée (pas A) : **tape REC**. L’écran affiche STEP REC (piste synthé) ou la BEAT
GRID (piste batterie). REC à nouveau, ou un bouton de menu, pour sortir ; **ENV annule tout** d’un coup. La boucle d’une
piste vide grandit d’une mesure à la fois (12 au plus) ; sur une piste qui a déjà une boucle, les pas remplacent ses
notes pas par pas, en faisant le tour. LOOP REC, GRAB, PUNCH et l’overdub ne changent pas : STEP REC n’est que ce que
fait REC à l’arrêt.

**Une piste synthé** : chaque note jouée est un pas (une double croche), puis le curseur avance.

| Tu fais | Ça enregistre |
|---|---|
| une touche | une note sur ce pas, à la vélocité de la touche |
| 3 ou 4 touches ensemble | un accord sur un pas (pour l’ARP, ou joué en bloc). Les touches comptent ensemble dans une courte fenêtre : une double croche au tempo avec le métronome, sinon 70 ms |
| une touche encore tenue depuis le pas d’avant | elle rejoint le nouvel accord seulement si elle reste tenue toute la fenêtre ; relâchée pendant, elle reste dans le pas d’avant (relâche tardive) |
| une touche à peine effleurée (< 25 ms) | rien |
| **SEL** (SMK-37 : **NOTE**) avec une touche encore tenue | une liaison : le pas d’avant dure un pas de plus |
| **SEL** / **NOTE** sans touche tenue | un silence |
| **EDIT** | un pas en arrière, ce pas vidé |
| SELECT | le curseur un pas en arrière / en avant · OCT- / OCT+ l’octave des touches · PLAY joue la boucle pendant l’édition |

**Une piste batterie : la BEAT GRID.** Le kit sur 6 lignes, toujours dans le même ordre : KICK, SNARE (caisse claire,
caisse claire 2, clap), HATS (fermé, ouvert, pédale), TOMS (aigu, médium, grave, basse), CYMBAL (crash, ride), PERC
(rim, cloche, claves, tambourin). Chaque ligne est coupée en voies de même hauteur, une par instrument, chacune sa couleur (jaune,
menthe, bleu, rose) : chaque instrument a sa propre ligne, le curseur va sur n’importe laquelle. Les 16 pas de la mesure
en largeur ; le titre affiche la mesure et le temps.pas du curseur (« BAR 1  3.2 »).

| Tu fais | Ça fait |
|---|---|
| SELECT | le pas du curseur (gauche / droite) |
| PRESET | la voie du curseur, à travers toutes les lignes (haut / bas ; entendue en tournant) |
| EDIT (tapé) | le coup du curseur mis / retiré |
| EDIT tenu + SELECT | le coup du curseur se décale d’un pas (sa vélocité et sa coupe gardées), le curseur avec |
| une touche blanche (16 TOUCHES) | un coup de la voie du curseur sur ce pas ; à nouveau : retiré |
| K1 (sur un coup) | le pas coupé en 1, 2, 3 ou 4 coups : x2 des triples croches, x3 un triolet, x4 des quadruples (côte à côte dans la case) |
| K2 (sur un coup) | sa vélocité |
| SEL | les coups de la voie sur cette mesure retirés |
| ALGO | à droite : le coup du curseur mis ; à gauche : retiré |
| une touche (par défaut, **TOUCHES SUR LE PAS**) | joue, et se pose sur le pas du curseur dans sa propre voie (un kick dans KICK, une caisse claire dans SNARE) ; la même de nouveau : retirée. Le curseur reste |
| FX | les modes des touches à tour de rôle : **AUTO** (une touche écrit sur le pas du curseur, puis le curseur passe au suivant quand toutes les touches sont lâchées : un accord fait un pas ; EDIT un silence), **16 TOUCHES** (les 16 touches blanches sont les pas de la voie du curseur, comme une TR), retour à TOUCHES SUR LE PAS |
| une autre touche (noires, touches après la 16e), ou un **pad du SMK-37** | joue, et le curseur va sur sa voie |
| OCT- / OCT+ | la mesure d’avant / d’après (piste vide : une nouvelle mesure après la dernière, jusqu’à 12) ; les mesures affichées en bas |
| PLAY | joue ; le pas joué s’affiche en rouge sur la grille (et clignote sur les touches du FM-1) |

**Une piste synthé : FX passe STEP REC → NOTE GRID (touches sur le pas) → AUTO → 16 TOUCHES → STEP REC.** La même grille, une ligne par note (de si à
do), chacune coupée en trois voies : trois octaves à partir de celle de la ligne (aigu jaune en haut, médium menthe, grave
bleu). Plusieurs notes sur un pas : un accord, une basse et sa quinte. Les touches écrivent sur le curseur
(et le mettent sur la voie de la note), comme ci-dessus.

## Aussi nouveau

- **Métronome** : HOME + la 4e touche blanche, au relâché (comme SEL + REC ; la touche allumée tant qu’il marche).
- **LOOP EDIT** : PLAY depuis l’arrêt joue cette boucle seule (les autres pistes tenues muettes, leurs mutes intacts)
  jusqu’à STOP ou la sortie ; la tête de lecture est une ligne rouge.
- **Batterie** : en haut à droite de l’en-tête, son niveau et son % (un éclair sur USB / en charge sur le FM-1). Le % est
  provisoire tant que les lectures d’un clavier vide et d’un clavier plein ne sont pas prises : OPTION CONTROL affiche
  la lecture brute (BAT) dans son titre.

## Motion lanes : enregistrer le mouvement d’un bouton

![Motion lane](../img/rec-motion-fr.svg)

La boucle en lecture, **tiens ARP (ou REC) et tourne K3..K6** : le mouvement de ce bouton est enregistré sur une mesure
(16 pas) et rejoué à chaque mesure. Chaque bouton sa piste de mouvement, quatre par piste ; où va chacun se règle dans
OPTION CONTROL (MOTION K1..K4 : CUTOFF, RESO, DELAY, PW au départ). La ligne de la piste le montre en cyan. ARP + la
1re touche noire l’efface.

## Tout garder

Le live set (les quatre pistes et A : sons, boucles, mutes, volumes, les 8 scènes, les réglages) **s’enregistre tout
seul** quand le transport est arrêté, 3 s après le dernier changement. PARA + sa 6e touche noire (**SAVE ALL**)
enregistre tout de suite. Éteins après un STOP : ce qui a été fait en lecture depuis le dernier arrêt n’est pas gardé.

## Si quelque chose ne va pas

| Il… | Pourquoi, et que faire |
|---|---|
| dit « PLAY FIRST » | enregistrer demande le transport en marche : PLAY |
| dit « NO NOTE » | rien n’a été joué sur la piste choisie pendant la prise |
| une piste ne revient pas tout de suite | elle attend la mesure suivante (ou le début de sa boucle, UNMUTE ON LP) : sa touche clignote |
| une boucle n’est pas où je l’attendais | SCALE annule la prise ; LOOP EDIT (PATCH + la 4e touche noire) la montre note par note |
