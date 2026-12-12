// SPDX-License-Identifier: GPL-3.0-only
// OpenVALive - SMK-37 in the browser: the worklet. It runs smk.wasm (web/smk_web.c: the app on a fake SDK) at the
// sound's pace: each block renders the sound and runs the control loop; about 30 times a second it sends the page
// the screen (when it changed), the button LEDs and the pads' colours, and the flash sectors written (kept by the
// page in this browser). The page sends the panel (keys, pads, encoders, faders, wheels, buttons) and the sound lab's
// dev sounds.
class OpenVALiveSMK extends AudioWorkletProcessor {
  constructor() {
    super();
    this.ex = null;
    this.draws = -1;
    this.writes = 0;
    this.leds = -1;
    this.pads = "";
    this.since = 0;
    this.port.onmessage = (e) => this.onMessage(e.data);
  }

  async onMessage(m) {
    const ex = this.ex;
    if (m.type === "load") {
      try {
        const { instance } = await WebAssembly.instantiate(m.wasm, {});
        const x = instance.exports;
        if (x._initialize) x._initialize();
        x.web_flash_erase_all();
        const flash = new Uint8Array(x.memory.buffer, x.web_flash(), x.web_flash_size());
        for (const [k, bytes] of Object.entries(m.sectors || {})) {
          const at = +k * 4096;
          if (at + bytes.length <= flash.length) flash.set(bytes, at);
        }
        x.web_boot();
        new Uint8Array(x.memory.buffer, x.web_flash_dirty(), x.web_flash_sectors()).fill(0);
        this.writes = x.web_flash_writes();
        this.ex = x;
        this.port.postMessage({ type: "ready", rate: x.web_sample_rate() });
      } catch (err) {
        this.port.postMessage({ type: "error", message: String((err && err.message) || err) });
      }
      return;
    }
    if (!ex) return;
    if (m.type === "key") ex.web_key(m.k, m.vel | 0);
    else if (m.type === "pad") ex.web_pad(m.p, m.vel | 0);
    else if (m.type === "enc") ex.web_enc(m.e, m.n | 0);
    else if (m.type === "fader") ex.web_fader(m.i, m.v | 0);
    else if (m.type === "buttons") ex.web_buttons(m.mask >>> 0);
    else if (m.type === "dev") {
      // the sound lab's dev sounds: { forget, sounds: { "<sound>": { params: { "<id>": value } } } }
      if (m.forget) ex.web_dev_forget(-1);
      let n = 0;
      for (const [sound, s] of Object.entries(m.sounds || {})) {
        ex.web_dev_forget(+sound);
        for (const [id, v] of Object.entries((s && s.params) || {})) ex.web_dev_sound(+sound, +id, +v);
        n++;
      }
      this.port.postMessage({ type: "devApplied", lines: ex.web_dev_apply(), sounds: n });
    }
  }

  frame() {
    const ex = this.ex, mem = ex.memory.buffer, msg = { type: "frame" };
    const draws = ex.web_screen_draws();
    if (draws !== this.draws) {
      this.draws = draws;
      msg.fb = new Uint16Array(mem, ex.web_screen(), 240 * 240).slice();
    }
    const leds = ex.web_leds(), pads = Array.from(new Uint32Array(mem, ex.web_pads(), 16)), key = pads.join(",");
    if (leds !== this.leds || key !== this.pads) {
      this.leds = leds;
      this.pads = key;
      msg.leds = leds;
      msg.pads = pads;
    }
    const writes = ex.web_flash_writes();
    if (writes !== this.writes) {
      this.writes = writes;
      const dirty = new Uint8Array(mem, ex.web_flash_dirty(), ex.web_flash_sectors()), flash = new Uint8Array(mem, ex.web_flash(), ex.web_flash_size());
      msg.sectors = {};
      for (let k = 0; k < dirty.length; k++)
        if (dirty[k]) { msg.sectors[k] = flash.slice(k * 4096, k * 4096 + 4096); dirty[k] = 0; }
    }
    if (msg.fb || msg.leds !== undefined || msg.sectors) this.port.postMessage(msg);
  }

  process(_inputs, outputs) {
    const out = outputs[0];
    if (!this.ex) return true;
    const n = out[0].length, ex = this.ex;
    ex.web_render(n);
    out[0].set(new Float32Array(ex.memory.buffer, ex.web_out_l(), n));
    if (out[1]) out[1].set(new Float32Array(ex.memory.buffer, ex.web_out_r(), n));
    this.since += n;
    if (this.since >= 1470) {               // ~30 frames a second
      this.since = 0;
      this.frame();
    }
    return true;
  }
}
registerProcessor("openvalive-smk", OpenVALiveSMK);
