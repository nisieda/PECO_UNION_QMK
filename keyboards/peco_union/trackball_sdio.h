// Bit-banged SPI (mode 3) on one bidirectional data line (SDIO), shared by
// the PMW3360 / PMW3610 drivers. The line is driven only while writing and
// released (input) while reading, so a PMW3360 module that joins MOSI and
// MISO (through 1 kOhm) on SDIO works as well as the 3-wire PMW3610.
// Pins (J9): TRACKBALL_SCLK_PIN, TRACKBALL_SDIO_PIN, TRACKBALL_CS_PIN (config.h)
#pragma once

#include <stdint.h>
#include "gpio.h"
#include "wait.h"

static inline void tb_pins_init(void) {
    gpio_write_pin_high(TRACKBALL_CS_PIN);
    gpio_set_pin_output(TRACKBALL_CS_PIN);
    gpio_write_pin_high(TRACKBALL_SCLK_PIN); // mode 3: clock idles high
    gpio_set_pin_output(TRACKBALL_SCLK_PIN);
    gpio_set_pin_input_high(TRACKBALL_SDIO_PIN);
}

static inline void tb_cs(bool active) {
    if (active) {
        gpio_write_pin_low(TRACKBALL_CS_PIN);
    } else {
        gpio_write_pin_high(TRACKBALL_CS_PIN);
    }
}

// shift out on the falling edge, the sensor samples on the rising edge
static inline void tb_write_byte(uint8_t v) {
    gpio_set_pin_output(TRACKBALL_SDIO_PIN);
    for (int8_t b = 7; b >= 0; b--) {
        gpio_write_pin_low(TRACKBALL_SCLK_PIN);
        if (v & (1 << b)) {
            gpio_write_pin_high(TRACKBALL_SDIO_PIN);
        } else {
            gpio_write_pin_low(TRACKBALL_SDIO_PIN);
        }
        wait_us(1);
        gpio_write_pin_high(TRACKBALL_SCLK_PIN);
        wait_us(1);
    }
    gpio_set_pin_input_high(TRACKBALL_SDIO_PIN); // release the line
}

// the sensor shifts out on the falling edge, sample on the rising edge
static inline uint8_t tb_read_byte(void) {
    gpio_set_pin_input_high(TRACKBALL_SDIO_PIN);
    uint8_t v = 0;
    for (uint8_t i = 0; i < 8; i++) {
        gpio_write_pin_low(TRACKBALL_SCLK_PIN);
        wait_us(1);
        gpio_write_pin_high(TRACKBALL_SCLK_PIN);
        v = (v << 1) | (gpio_read_pin(TRACKBALL_SDIO_PIN) ? 1 : 0);
        wait_us(1);
    }
    return v;
}

static inline int8_t tb_clamp8(int32_t v) {
    return v > 127 ? 127 : (v < -127 ? -127 : (int8_t)v);
}
