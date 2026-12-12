# 24 — Le SMK-37 dans le navigateur (émulateur)

**[tom-rfid.github.io/OpenVALive_SMK-37/emu/](https://tom-rfid.github.io/OpenVALive_SMK-37/emu/)** (Kids :
[/emu-kids/](https://tom-rfid.github.io/OpenVALive_SMK-37/emu-kids/)) : le firmware OpenVALive du SMK-37, le même code
que le clavier, sur un SMK-37 dessiné. **Switch on**, puis joue les touches (souris, doigt ou clavier de l'ordinateur :
A..; et W..P, Z / X l'octave), les pads, les potards (glisser, molette ou flèches), les faders et les molettes.

- Les live sets et les réglages sont gardés dans ce navigateur (comme la flash les garde sur le clavier).
- Pas ici : l'USB et le MIDI, la prise MIDI OUT, le Bluetooth, la pression des pads, la batterie (affichée bien chargée).
- **Sons de dev** : le [labo de sons](https://tom-rfid.github.io/OpenVALive_CORE/lab/) d'OpenVALive CORE envoie les sons
  que tu y changes à cet émulateur, en direct (la carte des émulateurs du labo, clavier SMK-37), ou en `.json`
  (**Load dev sounds**). Ils sont joués par-dessus les sons d'usine sans nouveau firmware ; **Forget dev sounds**
  revient aux sons d'usine. Rien ne va sur un clavier, rien ne part en release : un son n'entre dans le firmware que
  quand sa table est mise dans OpenVALive CORE.

Comment c'est fait : `targets/smk37/web/` (`smk_web.c` : l'app sur le faux SDK et le faux panneau du test hôte ;
`worklet.js` ; `index.html` : le panneau, le simulateur SMK-37 de Felucca SMK par Chance Roth tel que FMini-1 par
Guilherme Ruppert l'a mis en forme, GPL-3.0). `python3 targets/smk37/build.py --web [--profile kids]` le construit
dans `targets/smk37/build/web/` ; sers ce dossier (`python3 -m http.server`) et ouvre-le. La CI le construit et le
teste à chaque push (`tests/emu_test.mjs`) et le met sur le site depuis `main`. En détail : la doc 25 d'OpenVALive
CORE (le labo de sons, de l'intérieur).
