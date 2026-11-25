// PMW3610 trackball on its single SDIO line (on PECO UNION: the MISO line, D9 = GP4),
// MOSI (D10 = GP3) is left alone. Polled; MOTION is not used.
// Selected with TRACKBALL_SENSOR = pmw3610 (rules.mk).

#include "quantum.h"
#include "pointing_device.h"
#include "debug.h"
#include "trackball_sdio.h"

#ifndef TRACKBALL_CPI
#    define TRACKBALL_CPI 800 // 200 - 3200, step 200
#endif

#define REG_PRODUCT_ID 0x00
#define REG_PERFORMANCE 0x11
#define REG_MOTION_BURST 0x12
#define REG_OBSERVATION 0x2D
#define REG_POWER_UP_RESET 0x3A
#define REG_SPI_CLK_ON_REQ 0x41
#define REG_RES_STEP 0x85
#define REG_SPI_PAGE0 0x7F

static bool     ready;
static uint16_t cpi = TRACKBALL_CPI;
static uint32_t retry_timer;

static void reg_write(uint8_t reg, uint8_t val) {
    tb_cs(true);
    tb_write_byte(reg | 0x80);
    tb_write_byte(val);
    tb_cs(false);
    wait_us(30);
}

static uint8_t reg_read(uint8_t reg) {
    tb_cs(true);
    tb_write_byte(reg & 0x7F);
    wait_us(10);
    uint8_t v = tb_read_byte();
    tb_cs(false);
    wait_us(10);
    return v;
}

// most registers need the SPI clock turned on for writes
static void reg_write_clk(uint8_t reg, uint8_t val) {
    reg_write(REG_SPI_CLK_ON_REQ, 0xBA);
    wait_us(300);
    reg_write(reg, val);
    reg_write(REG_SPI_CLK_ON_REQ, 0xB5);
}

static void set_cpi_reg(uint16_t c) {
    if (c < 200) c = 200;
    if (c > 3200) c = 3200;
    cpi = c;
    uint8_t v = (c / 200) & 0x1F;
#ifdef TRACKBALL_INVERT_X
    v |= 1 << 6;
#endif
#ifdef TRACKBALL_INVERT_Y
    v |= 1 << 5;
#endif
    reg_write(REG_SPI_CLK_ON_REQ, 0xBA);
    wait_us(300);
    reg_write(REG_SPI_PAGE0, 0xFF); // page 1
    reg_write(REG_RES_STEP, v);
    reg_write(REG_SPI_PAGE0, 0x00); // page 0
    reg_write(REG_SPI_CLK_ON_REQ, 0xB5);
}

static bool pmw3610_init(void) {
    tb_pins_init();
    wait_ms(50);

    // reset the SPI port, then the sensor
    tb_cs(true);
    wait_us(40);
    tb_cs(false);
    wait_us(40);
    reg_write(REG_POWER_UP_RESET, 0x5A);
    wait_ms(20);

    // self test: clear OB1, wait, all four low bits must be set
    reg_write_clk(REG_OBSERVATION, 0x00);
    wait_ms(150);
    uint8_t ob  = reg_read(REG_OBSERVATION);
    uint8_t pid = reg_read(REG_PRODUCT_ID);
    dprintf("PMW3610: product id 0x%02X (0x3E), observation 0x%02X (0x0F)\n", pid, ob);
    if (pid != 0x3E || (ob & 0x0F) != 0x0F) {
        return false;
    }

    for (uint8_t r = 0x02; r <= 0x05; r++) {
        reg_read(r);
    }
    reg_write_clk(REG_PERFORMANCE, 0xFD); // wired: force awake, 4 ms run rate
    set_cpi_reg(cpi);
    return true;
}

void pointing_device_driver_init(void) {
    ready       = pmw3610_init();
    retry_timer = timer_read32();
}

// 12-bit two's complement
static int16_t s12(uint16_t v) {
    return (v & 0x800) ? (int16_t)(v | 0xF000) : (int16_t)v;
}

report_mouse_t pointing_device_driver_get_report(report_mouse_t mouse_report) {
    if (!ready) {
        if (timer_elapsed32(retry_timer) > 1000) {
            ready       = pmw3610_init();
            retry_timer = timer_read32();
        }
        return mouse_report;
    }

    // burst: motion, delta_x_l, delta_y_l, delta_xy_h (x in the high nibble)
    uint8_t b[4];
    tb_cs(true);
    tb_write_byte(REG_MOTION_BURST);
    wait_us(10);
    for (uint8_t i = 0; i < sizeof(b); i++) {
        b[i] = tb_read_byte();
    }
    tb_cs(false);
    wait_us(10);

    if (b[0] & 0x80) {
        int16_t dx = s12(b[1] | ((b[3] & 0xF0) << 4));
        int16_t dy = s12(b[2] | ((b[3] & 0x0F) << 8));
        mouse_report.x = tb_clamp8(dx);
        mouse_report.y = tb_clamp8(dy);
    }
    return mouse_report;
}

uint16_t pointing_device_driver_get_cpi(void) {
    return cpi;
}

void pointing_device_driver_set_cpi(uint16_t c) {
    if (ready) {
        set_cpi_reg(c);
    } else {
        cpi = c;
    }
}
