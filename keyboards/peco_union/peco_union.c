// Copyright 2026 nisieda
// SPDX-License-Identifier: GPL-2.0-or-later

#include "quantum.h"

// Bootmagic: hold either ROW0/COL1 (left block) or ROW0/COL7 (right block)
// while plugging in USB to jump to the UF2 bootloader.
// (QMK's default only checks the single key in keyboard.json "bootmagic".)
// Note: as with standard Bootmagic, this also clears EEPROM (Vial keymap
// edits go back to the firmware defaults).
bool bootmagic_should_reset(void) {
    matrix_row_t row0 = matrix_get_row(0);
    return (row0 & ((matrix_row_t)1 << 1)) || (row0 & ((matrix_row_t)1 << 7));
}
