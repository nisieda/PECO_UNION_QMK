// PECO UNION - Vial keymap configuration
#pragma once

#define VIAL_KEYBOARD_UID {0x50, 0x45, 0x43, 0x4F, 0x55, 0x4E, 0x31, 0x51}
// Hold the top-left key (0,0) + the right end of row 2 on the left half (2,6, G on Base) to unlock Vial
#define VIAL_UNLOCK_COMBO_ROWS { 0, 2 }
#define VIAL_UNLOCK_COMBO_COLS { 0, 6 }

#define DYNAMIC_KEYMAP_LAYER_COUNT 16   // ZMK layers 0-14 + 15 = combo_map
#define VIAL_COMBO_ENTRIES 120          // 98 ported + spare
#define VIAL_TAP_DANCE_ENTRIES 16
#define DYNAMIC_KEYMAP_MACRO_COUNT 32
#define WEAR_LEVELING_LOGICAL_SIZE 8192
#define WEAR_LEVELING_BACKING_SIZE 16384

// Timing copied from the ZMK keymap
#define TAPPING_TERM 170
#define QUICK_TAP_TERM 170
#define HOLD_ON_OTHER_KEY_PRESS_PER_KEY
#define PERMISSIVE_HOLD_PER_KEY
#define COMBO_TERM 40
#define COMBO_ONLY_FROM_LAYER 15        // combos use key positions (layer 15 = combo_map)
#define COMBO_SHOULD_TRIGGER            // ZMK combo `layers = <...>`
