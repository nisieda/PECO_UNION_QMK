# Trackball sensor, picked at build time:
#   make peco_union:vial TRACKBALL_SENSOR=pmw3360   (default, 8-pin PMW3360 breakout)
#   make peco_union:vial TRACKBALL_SENSOR=pmw3610
TRACKBALL_SENSOR ?= pmw3360
ifeq ($(strip $(TRACKBALL_SENSOR)), pmw3360)
    POINTING_DEVICE_DRIVER = pmw3360
    OPT_DEFS += -DTRACKBALL_PMW3360
else ifeq ($(strip $(TRACKBALL_SENSOR)), pmw3610)
    POINTING_DEVICE_DRIVER = custom
    SRC += pmw3610_sdio.c
    OPT_DEFS += -DTRACKBALL_PMW3610
else
    $(error TRACKBALL_SENSOR must be pmw3360 or pmw3610 (got "$(TRACKBALL_SENSOR)"))
endif

# Auto mouse layer exit timer (keymap.c)
DEFERRED_EXEC_ENABLE = yes

# Layer indicator on the on-board NeoPixel (layer_led.c)
WS2812_DRIVER_REQUIRED = yes
WS2812_DRIVER = vendor
SRC += layer_led.c
