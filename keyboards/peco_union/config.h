// PECO UNION on a Seeed XIAO RP2040 Plus
#pragma once

// ---------------------------------------------------------------- trackball
// 8-pin FFC: NCS D6 = GP0, MOTION D7 = GP1 (not used, the sensor is polled),
// SCLK D8 = GP2, MISO D9 = GP4, MOSI D10 = GP3.
// The sensor is picked at build time (TRACKBALL_SENSOR in rules.mk).
#ifndef TRACKBALL_CPI
#    define TRACKBALL_CPI 800       // PMW3360: 100-12000 (step 100), PMW3610: 200-3200 (step 200)
#endif
// #define TRACKBALL_INVERT_X       // if the movement is mirrored
// #define TRACKBALL_INVERT_Y

#ifdef TRACKBALL_PMW3360
// PMW3360 breakout (4-wire SPI) with QMK's own pmw3360 driver on SPI0
#    define SPI_DRIVER SPID0
#    define SPI_SCK_PIN GP2
#    define SPI_MOSI_PIN GP3
#    define SPI_MISO_PIN GP4
#    define PMW33XX_CS_PIN GP0
#    define PMW33XX_CPI TRACKBALL_CPI
#    ifdef TRACKBALL_INVERT_X
#        define POINTING_DEVICE_INVERT_X
#    endif
#    ifdef TRACKBALL_INVERT_Y
#        define POINTING_DEVICE_INVERT_Y
#    endif
#endif

#ifdef TRACKBALL_PMW3610
// PMW3610 has one data line (SDIO): it is read on the MISO line (GP4) with a
// bit-banged SPI (pmw3610_sdio.c); MOSI (GP3) stays an input.
#    define TRACKBALL_SCLK_PIN GP2
#    define TRACKBALL_SDIO_PIN GP4
#    define TRACKBALL_CS_PIN GP0
#endif

// ---------------------------------------------------------------- layer LED
// On-board NeoPixel (layer_led.c)
#define WS2812_DI_PIN GP12
#define WS2812_LED_COUNT 1
#define WS2812_PIO_USE_PIO1             // keep PIO0 free
// #define LAYER_LED_BRIGHTNESS 1      // 0-255 (1 = dimmest)
// #define LAYER_LED_COLORS { 0x0000FF, 0x00FF00, 0xFF0000 }   // per layer 0xRRGGBB, -1 = inherit

// Double-tap the XIAO reset button to enter the UF2 bootloader
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET_TIMEOUT 500U
