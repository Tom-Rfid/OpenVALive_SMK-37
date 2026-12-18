# 06 — Recording live, step by step

Everything here works on the SMK-37 and on its twin, with the same gestures. On the SMK-37: **GLOBE** makes loops,
**REC** records over them, **SCALE** undoes and **CHORD** redoes (8 steps a track). The LIVE 2 pads have LOOP REC too (tapped / held, as GLOBE), the mutes, UNDO and REDO. The loops play on a common
clock; the screen shows each track's loop on its line, the playhead running from left to right.

Before anything: **PLAY** (recording needs the transport running; stopped, the screen says "PLAY FIRST"), and pick the
track with SELECT (K1) (1 to 4; past 4 is **A**, the live line, which is played and never recorded).

## The four gestures at a glance

| I want to… | Gesture | Name |
|---|---|---|
| make a new loop, from bar line to bar line | **GLOBE tapped**, play, **GLOBE tapped** again | LOOP REC |
| keep what I just played, without having armed anything | **GLOBE held** 0.4 s | GRAB |
| replace a passage of a loop | **REC held** + keys | PUNCH |
| add a layer on each round | **REC tapped** (again to stop) | overdub |

Each take is one undo step: **SCALE** takes it back, **CHORD** puts it back.

## LOOP REC: from bar line to bar line

![LOOP REC](../img/rec-looprec-en.svg)

1. The loops play. Tap **GLOBE**: it blinks fast, a red infinity sign shows, the track's old loop goes quiet.
2. Play. The line paints green from the take's start; on its right, its length so far and the next guide.
3. Tap **GLOBE** again (or any menu button, or select another line): the take ends on the bar line nearest that press.
   "LOOP CAPTURED T1 3 BARS". No note played: "NO NOTE", nothing changes.

The two presses never need to be exact: each one goes to the **nearest bar line, half a bar either side**.

![Where it starts](../img/rec-snap-en.svg)

- Pressed a little late (just after the "1"): the take starts on that "1", with the notes you played since.
- Pressed early (late in the bar before): it starts on the next "1".
- At the end, pressed late in a bar: the bar is finished first. Pressed just after a bar line: it ends on it, and
  what you played since is already the loop's next round.
- Any length, 1 to 12 bars (3, 5, 7 too). At 12 it ends by itself.

**The guides** on the right of the line help to stop at a length that fits the other loops: "3/4 BARS" in orange
(you are at 3, the next length that fits is 4), "4 BARS" in mint (this length fits: stop now).

**The first loop sets the others**: every empty track takes its length (and its start), so REC on them records in
that length. A track that already has notes keeps its own.

### Examples

**A 4-bar bass line over the drums.** The drums play on T4. Select T2, tap **GLOBE** just before a "1", play your
4 bars, tap **GLOBE** when the line says "4 BARS" in mint. The bass loops with the drums.

**A phrase that starts late.** You tap **GLOBE** a beat after the "1": no harm, the take starts on that "1" and keeps
the notes you played in that beat.

**A 3-bar loop against 4 bars.** Stop on "3/4 BARS" (orange) instead of "4 BARS": the loop is 3 bars and drifts
against the drums, a polyrhythm; it comes back in line every 12 bars.

**A loop started anywhere.** Started on bar 5, a 3-bar loop's "1" is still at the left of its line, and its
playhead starts there on each round:

![The loop's "1"](../img/rec-phase-en.svg)

## GRAB: keep what you just played

![GRAB](../img/rec-grab-en.svg)

Play freely, without arming anything. When a phrase was good, **hold GLOBE 0.4 s**: the phrase (back to your last
bar of silence, 12 bars at most) becomes the loop, from the bar line at its first note to the bar line nearest the
press. Stopped, GRAB takes the last phrase and starts the transport with it.

**Example: jam, then grab.** On an empty or muted track, improvise over the drums. After a phrase you like, hold
GLOBE: it loops at once, in time. On a track that plays, GRAB replaces its loop: play over it, then grab, to start
a new layer.

## PUNCH: replace a passage

![PUNCH](../img/rec-punch-en.svg)

**Hold REC and play**: from the first key, the track's old loop goes quiet and what the playhead passes is replaced
by what you play, until REC is let go ("PUNCH DONE"). The rest of the loop stays as it was.

**Example: a new fill.** The loop has a weak last beat. Hold REC just before it, play the fill, let REC go after it.
Not good? **SCALE**.

## Overdub: layer by layer

![Overdub](../img/rec-overdub-en.svg)

**Tap REC**: the loop runs and every round adds what you play; tap REC again to stop. Ideal for drums: the kick on
the first round, the snare on the second, the hats on the third.

## Quantize: in time, still played

When a take ends, its notes are brought to the grid (QUANTIZE and QUANT FORCE in OPTION CONTROL, AUTO at 60 % by
default): the take's first note goes on the nearest 16th and the rest follows; each note then goes part of the way to
its own 16th. A slide across the keys keeps its rhythm, a fast double stays two notes, rolls go to 32nds or triplets.

## Playing the loops

| Gesture | What it does |
|---|---|
| **NOTE REPEAT + white keys 1–4** | mute / unmute tracks 1–4. Muting is at once; unmuting while playing waits (the key and the track's line blink fast) |
| **NOTE REPEAT + 2nd black key** | **UNMUTE ON**: BAR (back on the next bar) or LP (back at the start of the track's own loop: its phrase from its first note) |
| **NOTE REPEAT + white key 5** | **MO**, MUTE OTHERS: the selected track alone; again: the mutes as they were |
| **NOTE REPEAT + 1st black key** | MUTE ALL (A plays on) |
| **SEQ + white keys 1–5** | perform loops 1 bar … 1/16: they divide the running loop (a DJ loop); SEQ tapped lets go on the next 1/16 |
| **BT + white keys** | scenes: 1–8 load, 9–16 save (the sounds and the mutes, not the loops) |
| **OCT− / OCT+**, a perform loop running | the loop twice as long / half as long |

![UNMUTE ON](../img/rec-unmute-en.svg)

## STEP REC: a loop one step at a time, stopped

Transport stopped, a track selected (not A): **tap REC**. The screen shows STEP REC (a synth track) or the BEAT GRID
(a drum track). REC again, or a menu button, leaves; **ENV undoes the whole of it** in one go. An empty track's loop
grows a bar at a time (up to 12); on a track that has a loop, the steps replace its notes step by step, round the loop.
LOOP REC, GRAB, PUNCH and overdub work as before: STEP REC is only what REC does at STOP.

**A synth track**: every note played is a step (a 1/16), then the cursor moves on.

| You do | It records |
|---|---|
| a key | a note on this step, at the key's velocity |
| 3 or 4 keys together | a chord on one step (for the ARP, or played as a block). Keys count as together within a short window: a 1/16 at the tempo with the metronome on, else 70 ms |
| a key still held from the step before | it joins the new chord only if it stays held through the whole window; let go during it, it stays in the step before (a late release) |
| a key barely touched (< 25 ms) | nothing |
| **SEL** (SMK-37: **NOTE**) with a key still held | a tie: the step before lasts one more step |
| **SEL** / **NOTE** with no key held | a rest |
| **EDIT** | one step back, that step emptied |
| SELECT | the cursor a step back / on · OCT- / OCT+ the keys' octave · PLAY plays the loop while you edit |

**A drum track: the BEAT GRID.** The kit in 6 rows, always in the same order: KICK, SNARE (snare, snare 2, clap),
HATS (closed, open, pedal), TOMS (high, mid, low, floor), CYMBAL (crash, ride), PERC (rim, cowbell, claves,
tambourine). Each row is cut in lanes of the same height, one per instrument, each its colour (yellow, mint, blue, pink): every
instrument has its own line, the cursor goes on any of them. The bar's 16 steps across; the title shows the bar and
the cursor's beat.step ("BAR 1  3.2").

| You do | It does |
|---|---|
| SELECT | the cursor's step (left / right) |
| PRESET | the cursor's lane, through every row (up / down; heard as you turn) |
| EDIT (tapped) | the cursor's hit in / out |
| EDIT held + SELECT | the cursor's hit moves a step (its velocity and cut kept), the cursor with it |
| a white key (16 KEYS) | a hit of the cursor's lane on that step; again: taken out |
| K1 (on a hit) | the step cut in 1, 2, 3 or 4 hits: x2 32nds, x3 a triplet, x4 64ths (side by side in the cell) |
| K2 (on a hit) | its velocity |
| SEL | the lane's hits on this bar out |
| ALGO | right: the cursor's hit in; left: out |
| a key (the default, **KEYS ON THE STEP**) | plays, and goes on the cursor's step in its own lane (a kick in KICK, a snare in SNARE); the same again: taken out. The cursor stays |
| FX | the keys' modes in turn: **AUTO** (a key writes on the cursor's step, then the cursor goes to the next once all keys are let go: a chord is one step; EDIT a rest), **16 KEYS** (the 16 white keys are the cursor lane's steps, as a TR), back to KEYS ON THE STEP |
| another key (black keys, the keys after the 16th), or an **SMK-37 pad** | plays, and the cursor goes to its lane |
| OCT- / OCT+ | the bar before / after (an empty track: a new bar after the last, up to 12); the bars shown at the bottom |
| PLAY | plays; the step playing shows red on the grid (and blinks on the FM-1's keys) |

**A synth track: FX goes STEP REC → NOTE GRID (keys on the step) → AUTO → 16 KEYS → STEP REC.** The same grid, a row a note (B down to C), each
cut in three lanes: three octaves from the line's (high yellow on top, mid mint, low blue). Several notes on a step: a
chord, a bass and its fifth. The keys write on the cursor (and put it on the note's lane), as above.

## Also new

- **Metronome**: HOME + the 4th white key, on release (the same as SEL + REC; the key lit while it is on).
- **LOOP EDIT**: PLAY from STOP plays this loop alone (the other tracks held quiet, their mutes untouched) until STOP
  or leaving; the playhead is a red line.
- **Battery**: top right of the header, its level and % (a bolt on USB / charging on the FM-1). The % is provisional
  until the readings of a flat and a full keyboard are taken: OPTION CONTROL shows the raw reading (BAT) in its title.

## Motion lanes: record a knob's movement

![Motion lane](../img/rec-motion-en.svg)

The loop playing, **hold ARP (or REC) and turn K3..K6**: that knob's movement is recorded over a bar (16 steps) and
played back on each bar. Each knob its own lane, four a track; where each goes is set in OPTION CONTROL (MOTION K1..K4:
CUTOFF, RESO, DELAY, PW at first). The track's line shows it in cyan. ARP + the 1st black key clears it.

## Keeping it all

The live set (the four tracks and A: sounds, loops, mutes, levels, the 8 scenes, the settings) **saves itself** when
the transport is stopped, 3 s after the last change. PARA + its 6th black key (**SAVE ALL**) saves at once.
Switch off after a STOP: what was made while playing since the last stop is not kept.

## If something goes wrong

| It… | Why, and what to do |
|---|---|
| says "PLAY FIRST" | recording needs the transport running: PLAY |
| says "NO NOTE" | nothing was played on the selected track during the take |
| a track does not come back right away | it waits for the next bar (or its loop's start, UNMUTE ON LP): its key blinks |
| a loop is not where I expected | SCALE undoes the take; LOOP EDIT (PATCH + the 4th black key) shows it note by note |
