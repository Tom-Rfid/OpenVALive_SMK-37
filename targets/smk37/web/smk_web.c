/* SPDX-License-Identifier: GPL-3.0-only WITH GPL-3.0-linking-exception
 * OpenVALive - SMK-37 in the browser: the same app (smk37_app.c, the Live Core, the engines) on a fake SDK and a fake
 * panel, as tests/host_test.c runs it, compiled to WebAssembly for the page (web/index.html, web/worklet.js).
 *
 * The page hands over what the panel's scanner would find (a key and its velocity, a pad, an encoder's detents, a
 * fader, the wheels, the 18 buttons); the worklet calls web_render() for each block of sound, which also runs the
 * control loop (smk_app_poll) once a millisecond of sound, so the app keeps the time the audio keeps. The screen, the
 * button LEDs, the pads' colours and the flash come back through the exports below. Not here: USB, the MIDI OUT jack,
 * Bluetooth, the battery (well charged), the pads' pressure, the calibration.
 *
 * Built by build.py --web (emcc, as tests: -DFM1_HOST_TEST), with PLAT_WEB and OLS_DEV_SOUNDS: the sound lab's dev
 * sounds (va/app/src/dev_sounds.c, web_dev_*), as on the FM-1's emulator. Nothing of it is in a firmware. */
#include <string.h>
#include "../smk37_app.c"

#define EXPORT __attribute__((used, visibility("default")))

/* ------------------------------------------------------------ the fake SDK (as tests/host_test.c) */
static uint32_t now_ms;
static uint8_t flash[600 * 1024];
static uint32_t flash_writes;
static uint8_t flash_dirty[sizeof flash / 4096];     /* the sectors written since the page last took them */
static smk_render_fn render_fn;
static uint32_t leds_on, pad_rgb[16], master_q12 = 2900;
static uint16_t screen[240 * 240];
static uint32_t screen_draws;
static int booting;

uint32_t fm1_millis(void) { return booting ? now_ms++ : now_ms; }   /* (the boot waits on the clock) */
unsigned fm1_midi_ready_ports(void) { return 0u; }                  /* (no MIDI out of the browser) */
int fm1_midi_send_port(unsigned port, const uint8_t *m, size_t n) { (void)port; (void)m; (void)n; return 0; }
uint32_t fm1_flash_size(void) { return 536576u; }
void fm1_device_recovery(void) {}
int fm1_device_usb_connected(void) { return 0; }
int fm1_flash_read(uint32_t off, void *d, size_t n)
{
    if (off + n > sizeof flash)
        return -1;
    memcpy(d, flash + off, n);
    return 0;
}
int fm1_flash_erase(uint32_t off)
{
    if (off + 4096u > sizeof flash)
        return -1;
    memset(flash + off, 0xFF, 4096);
    flash_dirty[off / 4096u] = 1;
    return 0;
}
int fm1_flash_write(uint32_t off, const void *d, size_t n)
{
    if (off + n > sizeof flash)
        return -1;
    const uint8_t *s = d;
    for (size_t i = 0; i < n; i++)
        flash[off + i] &= s[i];                 /* NOR: 1 -> 0 only */
    for (uint32_t k = off / 4096u; k <= (off + (uint32_t)n - 1u) / 4096u; k++)
        flash_dirty[k] = 1;
    flash_writes++;
    return 0;
}
int fm1_bluetooth_configure(unsigned f) { (void)f; return 0; }
void fm1_audio_suspend(void) {}
void fm1_audio_resume(void) {}
void smk_panel_init(void) {}
void smk_panel_poll(void) {}
void smk_panel_service(void) {}
void smk_led(unsigned b, unsigned on) { leds_on = on ? (leds_on | 1u << b) : (leds_on & ~(1u << b)); }
void smk_pad_rgb(unsigned p, uint32_t rgb)
{
    if (p < 16u)
        pad_rgb[p] = rgb;
}
unsigned smk_battery_raw(void) { return 600u; }  /* (a battery well charged) */
void smk_screen_fill(unsigned x, unsigned y, unsigned w, unsigned h, uint16_t c)
{
    for (unsigned j = y; j < y + h && j < 240u; j++)
        for (unsigned i = x; i < x + w && i < 240u; i++)
            screen[j * 240u + i] = c;
    screen_draws++;
}
void smk_screen_blit_be(unsigned x, unsigned y, unsigned w, unsigned h, const uint16_t *p)
{
    for (unsigned j = 0; j < h && y + j < 240u; j++)
        for (unsigned i = 0; i < w && x + i < 240u; i++) {
            uint16_t v = p[j * w + i];
            screen[(y + j) * 240u + x + i] = (uint16_t)((v >> 8) | (v << 8));
        }
    screen_draws++;
}
uint32_t smk_ticks24(void) { return now_ms * 24000u; }
void smk_audio_set_render(smk_render_fn fn) { render_fn = fn; }
void smk_audio_set_master(uint32_t q12) { master_q12 = q12; }
uint32_t smk_audio_cpu_pct(void) { return 0; }

/* ------------------------------------------------------------ the page's calls */
#define BLOCK 128u
static int32_t lr[2 * BLOCK];
static float out_l[2048], out_r[2048];
static uint32_t frac;                           /* sound frames past the last millisecond (x1000) */
static uint32_t buttons;

EXPORT uint32_t web_sample_rate(void) { return DSP_SAMPLE_RATE; }
EXPORT uint8_t *web_flash(void) { return flash; }
EXPORT uint32_t web_flash_size(void) { return sizeof flash; }
EXPORT uint32_t web_flash_writes(void) { return flash_writes; }
EXPORT uint8_t *web_flash_dirty(void) { return flash_dirty; }   /* one byte a sector (4 KB): 1 written since taken */
EXPORT uint32_t web_flash_sectors(void) { return sizeof flash_dirty; }
EXPORT void web_flash_erase_all(void) { memset(flash, 0xFF, sizeof flash); }
EXPORT uint16_t *web_screen(void) { return screen; }            /* 240 x 240 RGB565 */
EXPORT uint32_t web_screen_draws(void) { return screen_draws; }
EXPORT uint32_t web_leds(void) { return leds_on; }              /* bit b: button b's LED */
EXPORT uint32_t *web_pads(void) { return pad_rgb; }             /* 16 x 0xRRGGBB */
EXPORT uint32_t web_now_ms(void) { return now_ms; }
EXPORT float *web_out_l(void) { return out_l; }
EXPORT float *web_out_r(void) { return out_r; }

EXPORT void web_boot(void)
{
    booting = 1;
    smk_app_boot();
    booting = 0;
}

/* n frames of sound (2048 at most) into web_out_l / web_out_r; the control loop runs once a millisecond of it */
EXPORT void web_render(uint32_t n)
{
    if (n > 2048u)
        n = 2048u;
    for (uint32_t done = 0; done < n;) {
        uint32_t c = n - done < BLOCK ? n - done : BLOCK;
        if (render_fn) {
            render_fn(lr, c, master_q12);
            for (uint32_t i = 0; i < c; i++) {
                out_l[done + i] = (float)lr[2 * i] * (1.0f / 8388608.0f);
                out_r[done + i] = (float)lr[2 * i + 1] * (1.0f / 8388608.0f);
            }
        } else {
            memset(out_l + done, 0, c * sizeof(float));
            memset(out_r + done, 0, c * sizeof(float));
        }
        frac += c * 1000u;
        while (frac >= DSP_SAMPLE_RATE) {
            frac -= DSP_SAMPLE_RATE;
            now_ms++;
            smk_app_poll();
        }
        done += c;
    }
}

/* the panel: a key (0..36, C3..C6) or a pad (0..15: top row 0..7) and its velocity (0: let go) */
EXPORT void web_key(uint32_t k, int32_t vel) { smk_input_event(SMK_KEY, k, vel); }
EXPORT void web_pad(uint32_t p, int32_t vel) { smk_input_event(SMK_PAD, p, vel); }
/* an encoder (0..7, left to right: K1 SELECT, K2 PRESET, K3..K6, K7 TEMPO, K8 MASTER) turned n detents */
EXPORT void web_enc(uint32_t e, int32_t n) { smk_input_event(SMK_ENCODER, e, n); }
/* a fader (0..3) or a wheel (4 pitch, 64 at rest; 5 mod), 0..127 */
EXPORT void web_fader(uint32_t i, int32_t v) { smk_input_event(SMK_FADER, i, v); }
/* the 18 buttons, bit b button b (glue.h's numbers): each change pressed / let go */
EXPORT void web_buttons(uint32_t mask)
{
    uint32_t changed = mask ^ buttons;
    buttons = mask;
    for (uint32_t b = 0; b < SMK_BUTTONS; b++)
        if ((changed >> b) & 1u)
            smk_input_event(SMK_BUTTON, b, (int)((mask >> b) & 1u));
}

/* the sound lab's dev sounds (va/app/src/dev_sounds.c): a factory sound's parameter (value < 0: the factory's) */
EXPORT void web_dev_sound(uint32_t sound, uint32_t id, float value) { app_dev_sound(sound, (uint16_t)id, value); }
EXPORT void web_dev_forget(int32_t sound) { app_dev_forget(sound); }
EXPORT int32_t web_dev_apply(void) { return app_dev_apply(); }
