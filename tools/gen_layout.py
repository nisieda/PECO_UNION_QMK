#!/usr/bin/env python3
"""Generate keyboards/peco_union/keyboard.json and keymaps/vial/vial.json.

Physical positions: the PECO70_SPLIT ZMK physical layout (peco70.dtsi, units of
1/100 key), both halves on one board. ZMK position 63 (no key) is left out, so
the 77 keys keep the ZMK order (that is also the order of LAYOUT()); ZMK 78
(right row-5 Col6) has no column on this board.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.join(HERE, "..", "keyboards", "peco_union")

# (w, x, y) per ZMK position 0-70, from peco70.dtsi
PHYS = [(100, 0, 0), (100, 125, 0), (100, 225, 0), (100, 325, 0), (100, 425, 0), (100, 525, 0), (100, 625, 0),
        (100, 0, 100), (150, 125, 100), (100, 275, 100), (100, 375, 100), (100, 475, 100), (100, 575, 100), (100, 675, 100),
        (100, 0, 200), (175, 125, 200), (100, 300, 200), (100, 400, 200), (100, 500, 200), (100, 600, 200), (100, 700, 200),
        (100, 0, 300), (125, 125, 300), (100, 250, 300), (100, 350, 300), (100, 450, 300), (100, 550, 300), (100, 650, 300), (100, 750, 300),
        (125, 125, 400), (125, 250, 400), (125, 375, 400), (125, 500, 400), (100, 625, 400), (125, 725, 400),
        (100, 525, 525), (100, 625, 525), (100, 725, 525),
        (100, 900, 0), (100, 1000, 0), (100, 1100, 0), (100, 1200, 0), (100, 1300, 0), (100, 1400, 0),
        (100, 950, 100), (100, 1050, 100), (100, 1150, 100), (100, 1250, 100), (100, 1350, 100), (100, 1450, 100),
        (100, 975, 200), (100, 1075, 200), (100, 1175, 200), (100, 1275, 200), (100, 1375, 200), (100, 1475, 200),
        (100, 1025, 300), (100, 1125, 300), (100, 1225, 300), (100, 1325, 300), (100, 1425, 300), (100, 1525, 300),
        (150, 1025, 400), (0, 1175, 400), (125, 1175, 400), (125, 1300, 400), (100, 1425, 400), (100, 1525, 400),
        (100, 1025, 525), (100, 1125, 525), (100, 1225, 525),
        # row 5 keys added on PECO70_SPLIT (ZMK 71-78), 1u
        (100, 125, 525), (100, 225, 525), (100, 325, 525), (100, 425, 525),
        (100, 1325, 525), (100, 1425, 525), (100, 1525, 525), (100, 1625, 525)]

# matrix position of each ZMK position on PECO_UNION (6 rows x 13 cols)
#   left  = PECO70_SPLIT left matrix (cols 0-6)
#   right = PECO70_SPLIT right matrix shifted to cols 7-12, except
#           row 4: Col7 has no key, the first thumb key (ZMK 62) is on Col8
#           row 5: the three thumb keys (ZMK 68-70) are on Col10-Col12,
#                  the keys added later (ZMK 75-77) on Col7-Col9
#   row 5 uses all 13 columns
MATRIX = ([(0, c) for c in range(7)] + [(1, c) for c in range(7)] + [(2, c) for c in range(7)] +
          [(3, c) for c in range(7)] + [(4, 0)] + [(4, c) for c in range(1, 7)] + [(5, 4), (5, 5), (5, 6)] +
          [(0, c) for c in range(7, 13)] + [(1, c) for c in range(7, 13)] + [(2, c) for c in range(7, 13)] +
          [(3, c) for c in range(7, 13)] + [(4, 8), None, (4, 9), (4, 10), (4, 11), (4, 12)] +
          [(5, 10), (5, 11), (5, 12)] +
          [(5, 0), (5, 1), (5, 2), (5, 3)] +          # ZMK 71-74: left row 5 Col0-Col3
          [(5, 7), (5, 8), (5, 9), None])             # ZMK 75-77 -> Col7-Col9, 78 has no column here
assert len(PHYS) == len(MATRIX) == 79
KEYS = [(m, p) for m, p in zip(MATRIX, PHYS) if m is not None]
assert len(KEYS) == 77 and len({m for m, _ in KEYS}) == 77
assert (4, 7) not in {m for m, _ in KEYS}

# XIAO RP2040 Plus pad -> GPIO (Seeed wiki pin map)
PINS = {
    "rows": ["GP15", "GP6", "GP16", "GP7", "GP17", "GP10"],   # D22, D4, D23, D5, D24, D25
    "cols": ["GP26", "GP5", "GP27", "GP13", "GP28", "GP14", "GP29",   # D0, D19, D1, D20, D2, D21, D3
             "GP23", "GP22", "GP19", "GP20", "GP21", "GP18"],          # D17, D16, D15, D14, D13, D12
}

layout = []
for (r, c), (w, x, y) in KEYS:
    k = {"matrix": [r, c], "x": x / 100, "y": y / 100}
    if w != 100:
        k["w"] = w / 100
    layout.append(k)

kb = {
    "manufacturer": "nisieda",
    "keyboard_name": "PECO UNION",
    "maintainer": "nisieda",
    "processor": "RP2040",
    "bootloader": "rp2040",
    "usb": {"vid": "0x4B52", "pid": "0x5055", "device_version": "1.0.0"},
    "features": {"bootmagic": True, "mousekey": True, "extrakey": True, "nkro": True,
                 "caps_word": True, "encoder": True, "pointing_device": True},
    "diode_direction": "COL2ROW",
    "matrix_pins": PINS,
    "encoder": {"rotary": [{"pin_a": "GP8", "pin_b": "GP9", "resolution": 4}]},  # Enc1_A = D27, Enc1_B = D26
    "layouts": {"LAYOUT": {"layout": layout}},
}
json.dump(kb, open(os.path.join(KB, "keyboard.json"), "w"), indent=4)

# ---------------------------------------------------------------- Vial (KLE)
rows = {}
for (r, c), (w, x, y) in KEYS:
    rows.setdefault(y, []).append((x, w, f"{r},{c}"))
kle, prev_y = [], -100
for y in sorted(rows):
    line, cx = [], 0
    if y - prev_y != 100:
        line.append({"y": (y - prev_y - 100) / 100})
    prev_y = y
    for x, w, legend in sorted(rows[y]):
        props = {}
        if x != cx:
            props["x"] = (x - cx) / 100
        if w != 100:
            props["w"] = w / 100
        if props:
            line.append(props)
        line.append(legend)
        cx = x + w
    kle.append(line)
# Vial encoder: "index,direction" with "e" as the 10th legend (0 = CCW, 1 = CW)
kle[0] += [{"x": 0.75}, "0,0\n\n\n\n\n\n\n\n\ne", "0,1\n\n\n\n\n\n\n\n\ne"]
vial = {
    "name": "PECO UNION",
    "vendorId": "0x4B52",
    "productId": "0x5055",
    "lighting": "none",
    "matrix": {"rows": 6, "cols": 13},
    "customKeycodes": [
        {"name": "BRUSH", "title": "Alt + right mouse button while held (ZMK &bls)", "shortName": "BRUSH"},
        {"name": "ROT_CW", "title": "Rotate trackball direction +15 degrees", "shortName": "ROT+"},
        {"name": "ROT_CCW", "title": "Rotate trackball direction -15 degrees", "shortName": "ROT-"},
    ],
    "layouts": {"keymap": kle},
}
json.dump(vial, open(os.path.join(KB, "keymaps", "vial", "vial.json"), "w"), indent=2)
print("keys", len(layout))
