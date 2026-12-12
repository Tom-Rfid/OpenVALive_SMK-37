// OpenVALive SMK-37 - the browser emulator's module (targets/smk37/web, build.py --web): it boots, a key sounds, a
// dev sound (VOLUME 0 on every synth sound) silences it, and forgetting it brings the sound back. node tests/emu_test.mjs smk.wasm
import fs from "fs";
const { instance } = await WebAssembly.instantiate(fs.readFileSync(process.argv[2]), {});
const e = instance.exports;
if (e._initialize) e._initialize();
e.web_flash_erase_all();
e.web_boot();
const out = () => new Float32Array(e.memory.buffer, e.web_out_l(), 1024);
function run(s) { let pk = 0; for (let i = 0; i < s * 44118 / 1024; i++) { e.web_render(1024); for (const x of out()) pk = Math.max(pk, Math.abs(x)); } return pk; }
function key() { e.web_key(24, 110); const p = run(0.5); e.web_key(24, 0); run(1); return p; }
let bad = 0;
const check = (ok, what) => { console.log((ok ? "ok   " : "FAIL ") + what); if (!ok) bad++; };
run(2);
const a = key();
check(a > 0.01, `a key sounds (peak ${a.toFixed(3)})`);
for (let s = 0; s < 120; s++) e.web_dev_sound(s, 39, 0);              // VA_P_VOLUME
check(e.web_dev_apply() > 0, "the dev sounds reload the lines playing them");
run(0.3);
check(key() < 1e-4, "a dev sound (VOLUME 0) silences it");
e.web_dev_forget(-1); e.web_dev_apply(); run(0.3);
check(key() > 0.01, "forgotten, the factory sound again");
check(new Uint16Array(e.memory.buffer, e.web_screen(), 240 * 240).some((p) => p !== 0), "the screen is drawn");
process.exit(bad ? 1 : 0);
