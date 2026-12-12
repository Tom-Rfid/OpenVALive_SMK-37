# 24 — The SMK-37 in the browser (emulator)

**[tom-rfid.github.io/OpenVALive_SMK-37/emu/](https://tom-rfid.github.io/OpenVALive_SMK-37/emu/)** (Kids:
[/emu-kids/](https://tom-rfid.github.io/OpenVALive_SMK-37/emu-kids/)): the SMK-37's own OpenVALive firmware, the same
code the keyboard runs, on a drawn SMK-37. **Switch on**, then play the keys (mouse, touch or the computer keyboard:
A..; and W..P, Z / X the octave), the pads, the knobs (drag, scroll or arrow keys), the faders and the wheels.

- The live sets and settings are kept in this browser (as the flash keeps them on the keyboard).
- Not here: USB and MIDI, the MIDI OUT jack, Bluetooth, the pads' pressure, the battery (shown well charged).
- **Dev sounds**: the [sound lab](https://tom-rfid.github.io/OpenVALive_CORE/lab/) of OpenVALive CORE sends the sounds
  you change there to this emulator, live (the lab's emulator card, keyboard SMK-37), or as a `.json` (**Load dev
  sounds**). They are played over the factory sounds without a new firmware; **Forget dev sounds** goes back to the
  factory's. Nothing goes to a keyboard, and nothing is released: a sound goes into the firmware only when its table is
  put into OpenVALive CORE.

How it is made: `targets/smk37/web/` (`smk_web.c`: the app on the host test's fake SDK and panel; `worklet.js`;
`index.html`: the panel, Felucca SMK's SMK-37 simulator by Chance Roth as FMini-1 by Guilherme Ruppert restyled it,
GPL-3.0). `python3 targets/smk37/build.py --web [--profile kids]` builds it into `targets/smk37/build/web/`; serve that
folder (`python3 -m http.server`) and open it. CI builds and tests it at each push (`tests/emu_test.mjs`) and puts it on
the site from `main`. In detail: OpenVALive CORE's doc 25 (the sound lab, inside).
