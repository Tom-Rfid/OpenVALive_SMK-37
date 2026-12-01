#!/usr/bin/env python3
"""evo/: the visual guide of the evo preview (DIST, motion lanes, creative FORCE, the MIDI clock kept).

Made from the published guide (../index.html, ../fr.html): a banner, a section "evo" that explains the creative
layer, the motion lane, the DIST page and the MIDI clock, and the ARP / SEL layers' data updated. Not linked from
the published pages until evo is released.

    python3 evo/make_evo.py        (from the gh-pages branch's root)
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREVIEW = "https://github.com/Tom-Rfid/OpenVALive_SMK-37/releases/tag/preview-evo"

CSS = """
.evo-banner{background:#1d2a20;border:1px solid var(--green);border-radius:10px;padding:12px 16px;margin:18px 0}
.evo-banner b{color:var(--green)}
.evo-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:18px}
.evo-grid div{background:var(--panel);border-radius:10px;padding:16px 18px}
.evo-grid h3{font:700 23px/1.1 "Barlow Condensed",sans-serif;margin:0 0 8px}
.evo-grid p,.evo-grid li{color:var(--dim);font-size:14.5px}
.evo-table{width:100%;border-collapse:collapse;margin-top:16px;font-size:14.5px}
.evo-table th,.evo-table td{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left;vertical-align:top}
.evo-table td:first-child{font:700 17px "Barlow Condensed",sans-serif;white-space:nowrap}
.evo-table td:last-child{color:var(--dim)}
@media (max-width:900px){.evo-grid{grid-template-columns:1fr}}
"""

TEXT = {
    "fr": {
        "nav": '<a href="#evo">Nouveautés evo</a>',
        "banner": f'<div class="evo-banner"><b>Préversion evo</b> — pas une version publiée : à essayer. Le firmware : '
                  f'<a href="{PREVIEW}">preview-evo</a> (OpenVALive-SMK37-Elite / Pro). Ce qui change : la page DIST, '
                  f'la piste de mouvement, la FORCE des gestes créatifs, l’horloge MIDI gardée.</div>',
        "section": """<section id="evo"><h2>Nouveautés de la préversion evo</h2>
<p class="lead">Quatre ajouts, tous jouables pendant le live, sans menu.</p>
<div class="evo-grid">
<div><h3>La FORCE des gestes créatifs</h3><p>ARP tenu + <b>K1</b> (encodeur 3 sur le SMK-37) règle la force de chaque geste de la couche créative : VEL (aussi fort que la touche est frappée, comme avant), ou fixe de 0 à 100 % par pas de 10 %. 50 % à l’allumage. Elle s’affiche à droite du titre quand ARP est tenu. À 0 %, CHANCE remet toutes les notes à 100 % et RATCHET enlève tous les ratchets.</p></div>
<div><h3>La piste de mouvement (MOTION)</h3><p>La boucle en lecture, ARP tenu + <b>K2</b> (encodeur 4) : tant qu’ARP est tenu, chaque 1/16 que la tête de lecture passe prend la valeur de K2. Tourne K2 pendant une mesure : le mouvement rejoue à chaque mesure. Elle module le son (au départ la coupure du filtre : MOTION → CUTOFF, +50 %, posé dans le premier emplacement libre de la matrice ; SOUND EDIT change la cible : hauteur, PW, résonance, niveau…). ARP + <b>1re touche noire</b> (MCL) l’efface. Gardée dans le live set (SAVE ALL).</p></div>
<div><h3>La page DIST (verte)</h3><p>FX, après EQ, sur une piste synthé ou A ; chaque piste la sienne. K1 <b>MODE</b> : TUBE (saturation douce, celle qu’avaient tous les sons), HARD (écrêtage dur : carré, agressif), FOLD (wavefolder : l’onde se replie, le timbre s’éclaircit et bouge avec le drive). K2 DRIVE, K3 CRUSH, K4 VOLUME (pour rattraper le niveau). Avec DRIVE à 0, le mode ne change rien.</p></div>
<div><h3>L’horloge MIDI</h3><p>SEL + 8e blanche (CKI) : suit l’horloge MIDI qui arrive (start, continue, stop, le tempo mesuré). SEL + 9e blanche (CKO) : envoie l’horloge et START / STOP, en USB et par la prise MIDI OUT du SMK-37 ; <b>l’horloge continue transport arrêté</b>, pour que la boîte à rythmes affiche le tempo. Les deux sont maintenant <b>gardés par SAVE ALL</b> et reviennent à l’allumage.</p></div>
</div>
<h3 class="sub">La couche créative en détail (ARP tenu)</h3>
<p class="paddesc">Sur une piste, la touche est prise quand ARP est relâché en premier (menthe), abandonnée quand la touche est relâchée en premier ; sur A, elle agit tout de suite. Chaque geste est un pas d’UNDO (ENV / SCALE).</p>
<table class="evo-table"><tr><th>Touche</th><th>Geste</th><th>La FORCE</th></tr>
<tr><td>1 MUT</td><td>MUTATE : des notes changent de hauteur (parmi celles de la boucle), vélocités et pas un peu bougés</td><td>combien</td></tr>
<tr><td>2 HUM</td><td>HUMANIZE : petits écarts de temps et de vélocité, comme un musicien</td><td>combien</td></tr>
<tr><td>3 FIL</td><td>FILL : des notes ajoutées dans les trous, plus fortes vers la fin de la boucle</td><td>combien</td></tr>
<tr><td>4 SMP</td><td>SIMPLIFY : les notes faibles (douces, à contretemps) partent d’abord, les temps forts restent</td><td>combien</td></tr>
<tr><td>5 / 6 RO&lt; RO&gt;</td><td>ROTATE : la boucle décalée d’un pas</td><td>—</td></tr>
<tr><td>7 REV</td><td>REVERSE : la boucle à l’envers</td><td>—</td></tr>
<tr><td>8 / 9 T-1 T+1</td><td>TRANSPOSE d’un demi-ton</td><td>—</td></tr>
<tr><td>10 EXP / 11 CON</td><td>EXPAND (deux fois plus longue et lente) / CONTRACT (la moitié)</td><td>—</td></tr>
<tr><td>12 CHA</td><td>CHANCE : les notes à contretemps reçoivent une probabilité, les temps jouent toujours : la boucle varie seule</td><td>de 100 % à 40 % ; 0 % : tout rejoue</td></tr>
<tr><td>13 RAT</td><td>RATCHET : des notes deviennent 2 à 4 coups rapides</td><td>jusqu’à 40 % des notes ; 0 % : enlevés</td></tr>
<tr><td>14 / 15 O- O+</td><td>OCTAVE vers le bas / le haut</td><td>—</td></tr>
<tr><td>1re noire MCL</td><td>MOTION CLEAR : la piste de mouvement s’arrête</td><td>—</td></tr>
</table>
</section>
""",
        "arp_note_old": '"Validé au relâché (lâcher ARP en premier)."',
        "arp_note_new": '"Validé au relâché (lâcher ARP en premier). ARP + K1 : la FORCE des gestes ; ARP + K2 (en lecture) : MOTION REC."',
        "arp_last_old": '["O+", "g", "Octave +"]]]',
        "arp_last_new": '["O+", "g", "Octave +"], ["MCL", "r", "Noire 1 : MOTION CLEAR, la piste de mouvement s’arrête"]]]',
        "cki_old": '["CKI", "w", "CLOCK IN : suit l’horloge MIDI externe"], ["CKO", "w", "CLOCK OUT : envoie l’horloge MIDI"]',
        "cki_new": '["CKI", "w", "CLOCK IN : suit l’horloge MIDI externe (gardé par SAVE ALL)"], ["CKO", "w", "CLOCK OUT : envoie l’horloge MIDI, aussi à l’arrêt (gardé par SAVE ALL)"]',
    },
    "en": {
        "nav": '<a href="#evo">evo: what is new</a>',
        "banner": f'<div class="evo-banner"><b>evo preview</b> — not a release: to try. The firmware: '
                  f'<a href="{PREVIEW}">preview-evo</a> (OpenVALive-SMK37-Elite / Pro). What changes: the DIST page, '
                  f'the motion lane, the creative gestures’ FORCE, the MIDI clock kept.</div>',
        "section": """<section id="evo"><h2>What is new in the evo preview</h2>
<p class="lead">Four additions, all playable during the set, no menu.</p>
<div class="evo-grid">
<div><h3>The creative gestures’ FORCE</h3><p>ARP held + <b>K1</b> (encoder 3 on the SMK-37) sets how strong each gesture of the creative layer is: VEL (as hard as the key is hit, as before), or a fixed 0 to 100 % by 10 %. 50 % at power-on. It shows at the right of the title while ARP is held. At 0 %, CHANCE puts every note back to 100 % and RATCHET removes every ratchet.</p></div>
<div><h3>The motion lane (MOTION)</h3><p>The loop playing, ARP held + <b>K2</b> (encoder 4): while ARP is held, each 1/16 the playhead passes takes K2’s value. Turn K2 during a bar: the movement plays again every bar. It modulates the sound (at first the filter cutoff: MOTION → CUTOFF, +50 %, put in the matrix’s first free slot; SOUND EDIT changes the target: pitch, PW, resonance, level…). ARP + the <b>1st black key</b> (MCL) clears it. Kept in the live set (SAVE ALL).</p></div>
<div><h3>The DIST page (green)</h3><p>FX, after EQ, on a synth line or A; each track its own. K1 <b>MODE</b>: TUBE (soft saturation, the one every sound had), HARD (a hard clip: square, aggressive), FOLD (wavefolder: the wave folds back, the tone gets brighter and moves with the drive). K2 DRIVE, K3 CRUSH, K4 VOLUME (to bring the level back). With DRIVE at 0 the mode changes nothing.</p></div>
<div><h3>The MIDI clock</h3><p>SEL + 8th white key (CKI): follows an incoming MIDI clock (start, continue, stop, the tempo measured). SEL + 9th white key (CKO): sends the clock and START / STOP, over USB and the SMK-37’s MIDI OUT jack; <b>the clock goes on with the transport stopped</b>, so a drum machine shows the tempo. Both are now <b>kept by SAVE ALL</b> and come back at power-on.</p></div>
</div>
<h3 class="sub">The creative layer in detail (ARP held)</h3>
<p class="paddesc">On a track, the key is taken when ARP is let go first (mint), given up when the key is let go first; on A it acts at once. Each gesture is one UNDO step (ENV / SCALE).</p>
<table class="evo-table"><tr><th>Key</th><th>Gesture</th><th>The FORCE</th></tr>
<tr><td>1 MUT</td><td>MUTATE: some notes move to other pitches of the loop, velocities and steps nudged</td><td>how many</td></tr>
<tr><td>2 HUM</td><td>HUMANIZE: small timing and velocity variations, like a player</td><td>how much</td></tr>
<tr><td>3 FIL</td><td>FILL: notes added in the gaps, louder towards the end of the loop</td><td>how many</td></tr>
<tr><td>4 SMP</td><td>SIMPLIFY: the weak notes (quiet, off-beat) go first, the downbeats stay</td><td>how many</td></tr>
<tr><td>5 / 6 RO&lt; RO&gt;</td><td>ROTATE: the loop shifted one step</td><td>—</td></tr>
<tr><td>7 REV</td><td>REVERSE: the loop backwards</td><td>—</td></tr>
<tr><td>8 / 9 T-1 T+1</td><td>TRANSPOSE one semitone</td><td>—</td></tr>
<tr><td>10 EXP / 11 CON</td><td>EXPAND (twice as long and slow) / CONTRACT (half)</td><td>—</td></tr>
<tr><td>12 CHA</td><td>CHANCE: the off-beat notes get a probability, the beats always play: the loop varies by itself</td><td>100 % down to 40 %; 0 %: all play again</td></tr>
<tr><td>13 RAT</td><td>RATCHET: some notes become 2–4 quick hits</td><td>up to 40 % of the notes; 0 %: removed</td></tr>
<tr><td>14 / 15 O- O+</td><td>OCTAVE down / up</td><td>—</td></tr>
<tr><td>1st black MCL</td><td>MOTION CLEAR: the motion lane stops</td><td>—</td></tr>
</table>
</section>
""",
        "arp_note_old": '"Valid on release (let ARP go first)."',
        "arp_note_new": '"Valid on release (let ARP go first). ARP + K1: the gestures’ FORCE; ARP + K2 (playing): MOTION REC."',
        "arp_last_old": '["O+", "g", "Octave +"]]]',
        "arp_last_new": '["O+", "g", "Octave +"], ["MCL", "r", "Black key 1: MOTION CLEAR, the motion lane stops"]]]',
        "cki_old": '["CKI", "w", "CLOCK IN: follows the external MIDI clock"], ["CKO", "w", "CLOCK OUT: sends the MIDI clock"]',
        "cki_new": '["CKI", "w", "CLOCK IN: follows the external MIDI clock (kept by SAVE ALL)"], ["CKO", "w", "CLOCK OUT: sends the MIDI clock, stopped too (kept by SAVE ALL)"]',
    },
}


def replace_once(s, old, new, what):
    if s.count(old) != 1:
        raise SystemExit(f"make_evo: {what}: found {s.count(old)} times")
    return s.replace(old, new)


def make(name, lang):
    t = TEXT[lang]
    s = (ROOT / name).read_text(encoding="utf-8")
    s = replace_once(s, "</style>", CSS + "</style>", "style")
    s = replace_once(s, '<nav class="toc">', '<nav class="toc">' + t["nav"], "nav")
    s = replace_once(s, '<section id="produit">', t["banner"] + "\n" + t["section"] + '<section id="produit">', "section")
    s = replace_once(s, t["arp_note_old"], t["arp_note_new"], "ARP note")
    s = replace_once(s, t["arp_last_old"], t["arp_last_new"], "ARP keys")
    s = replace_once(s, t["cki_old"], t["cki_new"], "clock keys")
    s = s.replace('href="https://github.com/Tom-Rfid/OpenVALive_SMK-37/releases">', f'href="{PREVIEW}">', 1)
    (ROOT / "evo" / name).write_text(s, encoding="utf-8")
    print(f"evo/{name}: {len(s)} bytes")


make("index.html", "en")
make("fr.html", "fr")
