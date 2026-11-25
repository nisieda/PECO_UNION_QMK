// Layer indicator on the XIAO RP2040 (Plus) on-board RGB LED (WS2812 "NeoPixel").
//
// The LED stays on, dimmed, in the colour of the highest active layer that
// has a colour (LAYER_LED_COLORS); layers without a colour keep the colour of
// the layer below them. Same behaviour as the ZMK version (src/layer_led.c in PECO70_SPLIT).
//
// Hardware notes (Seeed wiki, XIAO RP2040 Plus):
//  * NeoPixel data on GP12 (WS2812_DI_PIN), its power switch RGB_EN on GP11,
//    driven high here.
//  * The colour is re-sent every LAYER_LED_REFRESH_MS in case the LED loses it.

#include "quantum.h"
#include "ws2812.h"

#ifndef LAYER_LED_BRIGHTNESS
#    define LAYER_LED_BRIGHTNESS 1         // 0-255 (the NeoPixel is bright; 1 = dimmest)
#endif
#ifndef LAYER_LED_REFRESH_MS
#    define LAYER_LED_REFRESH_MS 100
#endif
#ifndef LAYER_LED_COLORS
// 0xRRGGBB per layer, -1 = inherit. Layer 0 blue, layer 1 green, layer 2 red.
#    define LAYER_LED_COLORS { 0x0000FF, 0x00FF00, 0xFF0000 }
#endif
#ifndef LAYER_LED_POWER_PIN
#    define LAYER_LED_POWER_PIN GP11
#endif

static const int32_t layer_colors[] = LAYER_LED_COLORS;
static uint32_t      current_rgb;
static bool          led_on = true;
static uint16_t      refresh_timer;
static bool          ready;          // ws2812_init() done

// QMK calls layer_state_set_kb() (and may call the suspend hooks) during
// keyboard_init(), before keyboard_post_init_kb(). Touching the WS2812 driver
// before ws2812_init() waits on an uninitialised semaphore / DMA channel and
// hangs the MCU (the keyboard is then not recognised), so do nothing until ready.
static void layer_led_show(void) {
    if (!ready) return;
    uint32_t rgb = led_on ? current_rgb : 0;
    ws2812_set_color_all(((rgb >> 16) & 0xFF) * LAYER_LED_BRIGHTNESS / 255,
                         ((rgb >> 8) & 0xFF) * LAYER_LED_BRIGHTNESS / 255,
                         (rgb & 0xFF) * LAYER_LED_BRIGHTNESS / 255);
    ws2812_flush();
    refresh_timer = timer_read();
}

static uint32_t color_for(layer_state_t state) {
    for (int8_t layer = ARRAY_SIZE(layer_colors) - 1; layer >= 0; layer--) {
        if (layer_colors[layer] >= 0 && (layer == 0 || (state & ((layer_state_t)1 << layer)))) {
            return (uint32_t)layer_colors[layer];
        }
    }
    return 0;
}

void keyboard_post_init_kb(void) {
    gpio_set_pin_output(LAYER_LED_POWER_PIN);
    gpio_write_pin_high(LAYER_LED_POWER_PIN);
    ws2812_init();
    ready = true;
    current_rgb = color_for(layer_state | default_layer_state);
    layer_led_show();
    keyboard_post_init_user();
}

layer_state_t layer_state_set_kb(layer_state_t state) {
    state = layer_state_set_user(state);
    uint32_t rgb = color_for(state | default_layer_state);
    if (rgb != current_rgb || !ready) {
        current_rgb = rgb;
        layer_led_show();
    }
    return state;
}

void housekeeping_task_kb(void) {
    if (timer_elapsed(refresh_timer) > LAYER_LED_REFRESH_MS) {
        layer_led_show();
    }
    housekeeping_task_user();
}

void suspend_power_down_kb(void) {
    led_on = false;
    layer_led_show();
    suspend_power_down_user();
}

void suspend_wakeup_init_kb(void) {
    led_on = true;
    layer_led_show();
    suspend_wakeup_init_user();
}
