#!/usr/bin/env python3
"""Convert the PECO70_SPLIT ZMK keymap (both halves, positions 0-70) to QMK/Vial data
for PECO_UNION (one XIAO RP2040 Plus, 6 x 13 matrix).

Usage: peco2vial.py <PECO70_SPLIT/config/peco70.keymap> keyboards/peco_union/keymaps/vial
Writes <out_dir>/keymap_data.h and <out_dir>/report.txt

ZMK position -> PECO_UNION key: positions 0-77 keep their order except 63 (no key on
PECO70_SPLIT) and 78 (right row-5 Col6: PECO_UNION has 13 columns), so LAYOUT() takes
77 keys in ZMK order.
"""
import re
import sys

SRC, OUT = sys.argv[1], sys.argv[2]
NKEYS = 79
DROP = {63, 78}             # 63: PECO70_SPLIT placeholder (no key); 78: right row 5 Col6 (no 14th column here)
KEEP = [p for p in range(NKEYS) if p not in DROP]
raw = open(SRC, encoding="utf-8").read()
text = re.sub(r"/\*.*?\*/", "", raw, flags=re.S)
text = re.sub(r"//[^\n]*", "", text)

KEYS = {
    **{f"N{i}": f"KC_{i}" for i in range(10)},
    **{f"NUMBER_{i}": f"KC_{i}" for i in range(10)},
    **{c: f"KC_{c}" for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"},
    **{f"F{i}": f"KC_F{i}" for i in range(1, 25)},
    **{f"KP_NUMBER_{i}": f"KC_P{i}" for i in range(10)},
    **{f"KP_N{i}": f"KC_P{i}" for i in range(10)},
    "MINUS": "KC_MINS", "EQUAL": "KC_EQL", "BACKSPACE": "KC_BSPC", "BSPC": "KC_BSPC",
    "TAB": "KC_TAB", "ESCAPE": "KC_ESC", "ESC": "KC_ESC",
    "LEFT_BRACKET": "KC_LBRC", "LBKT": "KC_LBRC", "RIGHT_BRACKET": "KC_RBRC", "RBKT": "KC_RBRC",
    "BACKSLASH": "KC_BSLS", "BSLH": "KC_BSLS", "ENTER": "KC_ENT", "RET": "KC_ENT", "RETURN": "KC_ENT",
    "LSHFT": "KC_LSFT", "LSHIFT": "KC_LSFT", "LEFT_SHIFT": "KC_LSFT", "RSHFT": "KC_RSFT", "RIGHT_SHIFT": "KC_RSFT",
    "LALT": "KC_LALT", "LEFT_ALT": "KC_LALT", "RALT": "KC_RALT", "RIGHT_ALT": "KC_RALT",
    "LCTRL": "KC_LCTL", "LEFT_CONTROL": "KC_LCTL", "LCTL": "KC_LCTL",
    "RCTRL": "KC_RCTL", "RIGHT_CONTROL": "KC_RCTL",
    "LGUI": "KC_LGUI", "LEFT_GUI": "KC_LGUI", "LWIN": "KC_LGUI", "LMETA": "KC_LGUI", "LEFT_META": "KC_LGUI",
    "RGUI": "KC_RGUI", "RIGHT_GUI": "KC_RGUI", "RMETA": "KC_RGUI",
    "SPACE": "KC_SPC", "SPC": "KC_SPC", "LEFT": "KC_LEFT", "LEFT_ARROW": "KC_LEFT", "RIGHT": "KC_RGHT",
    "RIGHT_ARROW": "KC_RGHT", "UP": "KC_UP", "UP_ARROW": "KC_UP", "DOWN": "KC_DOWN",
    "DOWN_ARROW": "KC_DOWN", "COMMA": "KC_COMM", "DOT": "KC_DOT", "PERIOD": "KC_DOT",
    "FSLH": "KC_SLSH", "SLASH": "KC_SLSH", "GRAVE": "KC_GRV", "DELETE": "KC_DEL", "DEL": "KC_DEL",
    "PG_UP": "KC_PGUP", "PAGE_UP": "KC_PGUP", "PG_DN": "KC_PGDN", "PAGE_DOWN": "KC_PGDN",
    "HOME": "KC_HOME", "END": "KC_END", "PRINTSCREEN": "KC_PSCR", "PSCRN": "KC_PSCR",
    "SCROLLLOCK": "KC_SCRL", "PAUSE_BREAK": "KC_PAUS", "INS": "KC_INS", "INSERT": "KC_INS",
    "SEMI": "KC_SCLN", "SEMICOLON": "KC_SCLN", "APOS": "KC_QUOT", "SINGLE_QUOTE": "KC_QUOT",
    "SQT": "KC_QUOT", "CAPSLOCK": "KC_CAPS", "CAPS": "KC_CAPS",
    "C_VOL_DN": "KC_VOLD", "C_VOLUME_DOWN": "KC_VOLD", "C_MUTE": "KC_MUTE",
    "C_VOL_UP": "KC_VOLU", "C_VOLUME_UP": "KC_VOLU", "C_PP": "KC_MPLY", "C_PLAY_PAUSE": "KC_MPLY",
    "C_NEXT": "KC_MNXT", "C_PREV": "KC_MPRV",
    "TILDE": "KC_TILD", "EXCLAMATION": "KC_EXLM", "EXCL": "KC_EXLM", "AT": "KC_AT", "AT_SIGN": "KC_AT",
    "HASH": "KC_HASH", "POUND": "KC_HASH", "DOLLAR": "KC_DLR", "DLLR": "KC_DLR", "PERCENT": "KC_PERC", "PRCNT": "KC_PERC",
    "CARET": "KC_CIRC", "AMPERSAND": "KC_AMPR", "AMPS": "KC_AMPR", "ASTRK": "KC_ASTR", "ASTERISK": "KC_ASTR", "STAR": "KC_ASTR",
    "UNDERSCORE": "KC_UNDS", "UNDER": "KC_UNDS", "PLUS": "KC_PLUS", "COLON": "KC_COLN",
    "LEFT_PARENTHESIS": "KC_LPRN", "LPAR": "KC_LPRN", "RIGHT_PARENTHESIS": "KC_RPRN",
    "RPAR": "KC_RPRN", "DOUBLE_QUOTES": "KC_DQUO", "DQT": "KC_DQUO",
    "LEFT_BRACE": "KC_LCBR", "LBRC": "KC_LCBR", "RIGHT_BRACE": "KC_RCBR", "RBRC": "KC_RCBR",
    "PIPE": "KC_PIPE", "QUESTION": "KC_QUES", "QMARK": "KC_QUES", "LESS_THAN": "KC_LT", "LT": "KC_LT",
    "GREATER_THAN": "KC_GT", "GT": "KC_GT", "K_APP": "KC_APP", "K_APPLICATION": "KC_APP",
    "KP_MINUS": "KC_PMNS", "KP_PLUS": "KC_PPLS", "KP_SLASH": "KC_PSLS", "KP_DIVIDE": "KC_PSLS",
    "KP_ASTERISK": "KC_PAST", "KP_MULTIPLY": "KC_PAST", "KP_DOT": "KC_PDOT", "KP_ENTER": "KC_PENT",
    "INT_YEN": "KC_INT3", "INT_RO": "KC_INT1", "LANG1": "KC_LNG1", "LANG2": "KC_LNG2",
}
MODFN = {"LS": "S", "LC": "C", "LA": "A", "LG": "G", "RS": "RSFT", "RC": "RCTL", "RA": "RALT", "RG": "RGUI"}
MT_MOD = {"RCTRL": "MOD_RCTL", "RIGHT_CONTROL": "MOD_RCTL", "LCTRL": "MOD_LCTL", "LEFT_CONTROL": "MOD_LCTL",
          "LSHFT": "MOD_LSFT", "LEFT_SHIFT": "MOD_LSFT", "RSHFT": "MOD_RSFT", "LALT": "MOD_LALT",
          "LEFT_ALT": "MOD_LALT", "RALT": "MOD_RALT", "LGUI": "MOD_LGUI", "LEFT_GUI": "MOD_LGUI"}
MOUSE_BTN = {f"MB{i}": f"MS_BTN{i}" for i in range(1, 6)}


def key(expr):
    expr = expr.strip()
    m = re.fullmatch(r"(\w+)\((.*)\)", expr)
    if m:
        return f"{MODFN[m.group(1)]}({key(m.group(2))})"
    return KEYS[expr]


TOK = re.compile(r"&\w+(?:\s+(?!&)[^&\s]+)*")


def node(label):
    m = re.search(r"\b" + re.escape(label) + r"\s*:\s*[\w-]+\s*\{", text)
    if not m:
        raise KeyError(label)
    i, d = m.end(), 1
    while d:
        d += {"{": 1, "}": -1}.get(text[i], 0)
        i += 1
    return text[m.end():i - 1]


def block(start_pat):
    i = re.search(start_pat, text).start()
    j, d = text.index("{", i), 0
    k = j
    while True:
        d += {"{": 1, "}": -1}.get(text[k], 0)
        if d == 0:
            break
        k += 1
    return text[j + 1:k]


def bindings_of(body):
    m = re.search(r"(?<![-\w])bindings\s*=\s*(.*?);", body, re.S)
    return " ".join(re.findall(r"<([^>]*)>", m.group(1)))


# ---------------------------------------------------------------- what is a Vial macro
macros_block = block(r"\n    macros \{")
macro_names = re.findall(r"(\w+)\s*:\s*[\w-]+\s*\{", macros_block)
td_names = [n for n in re.findall(r"(\w+)\s*:\s*[\w-]+\s*\{", text)
            if re.search(r"behavior-tap-dance", node(n))]
CUSTOM = {"bls": "BRUSH"}  # hold Alt + right mouse button while held
used_macros = []


def binding(tok, ctx=""):
    b, args = tok[0], tok[1:]
    if b == "&kp":
        return key(args[0])
    if b == "&trans":
        return "KC_TRNS"
    if b == "&none":
        return "KC_NO"
    if b == "&lt":
        return f"LT({args[0]}, {key(args[1])})"
    if b == "&mt":
        return f"MT({MT_MOD[args[0]]}, {key(args[1])})"
    if b == "&mo":
        return f"MO({args[0]})"
    if b == "&to":
        return f"TO({args[0]})"
    if b == "&tog":
        return f"TG({args[0]})"
    if b == "&sl":
        return f"OSL({args[0]})"
    if b == "&sk":
        return f"OSM(MOD_{ {'LSHFT':'LSFT','LCTRL':'LCTL','LALT':'LALT','LGUI':'LGUI','RSHFT':'RSFT'}[args[0]] })"
    if b == "&msc":
        return {"SCRL_DOWN": "MS_WHLD", "SCRL_UP": "MS_WHLU",
                "SCRL_LEFT": "MS_WHLL", "SCRL_RIGHT": "MS_WHLR"}[args[0]]
    if b in ("&mkp", "&mbx"):
        return MOUSE_BTN[args[0]]
    if b == "&mb3_scroll":           # hold = layer, tap = mouse button
        return f"LT({args[0]}, {MOUSE_BTN[args[1]]})"
    if b == "&mo_x":
        return f"MO({args[0]})"
    if b == "&bootloader":
        return "QK_BOOT"
    if b == "&sys_reset":
        return "QK_RBT"
    if b == "&caps_word":
        return "CW_TOGG"
    if b in ("&bt", "&out", "&studio_unlock", "&rgb_ug", "&ext_power"):
        return "KC_NO"
    if b in ("&rotate_step_l", "&rotate_step"):   # one trackball on PECO_UNION
        return "ROT_CW" if args[0] == "1" else "ROT_CCW"
    name = b[1:]
    if name in CUSTOM:
        return CUSTOM[name]
    if name in td_names:
        return f"TD({td_names.index(name)})"
    if name in macro_names:
        if name not in used_macros:
            used_macros.append(name)
        return ("MACRO", name)
    raise KeyError((ctx, tok))


def tokens(s):
    return [t.split() for t in TOK.findall(s)]


# ---------------------------------------------------------------- layers + encoder
km = block(r"\n    keymap \{")
layers = []
for m in re.finditer(r"(\w+)\s*\{(.*?)\n        \}", km, re.S):
    name, body = m.group(1), m.group(2)
    if "bindings" not in body:
        continue
    toks = tokens(bindings_of(body))
    keys = [binding(t, name) for t in toks[:NKEYS]]
    sb = re.search(r"sensor-bindings\s*=\s*(.*?);", body, re.S)
    enc = None
    if sb:
        first = tokens(re.findall(r"<([^>]*)>", sb.group(1))[0])[0]
        assert first[0] == "&inc_dec_kp", first
        enc = (key(first[1]), key(first[2]))  # (clockwise, counter-clockwise)
    layers.append((name, keys, enc))

# ---------------------------------------------------------------- combos
cb = block(r"\n    combos \{")
term = int(re.search(r"timeout-ms\s*=\s*<(\d+)>", cb).group(1))
combos, dropped = [], []
for name, body in re.findall(r"(\w+)\s*\{([^{}]*)\}", cb):
    m = re.search(r"key-positions\s*=\s*<([^>]*)>", body)
    if not m:
        continue
    pos = [int(x) for x in m.group(1).split()]
    if any(p in DROP for p in pos):
        dropped.append(name)
        continue
    out = binding(tokens(bindings_of(body))[0], name)
    lay = re.search(r"layers\s*=\s*<([^>]*)>", body)
    lay = [int(x) for x in lay.group(1).split()] if lay else []
    assert len(pos) <= 4 and "require-prior-idle" not in body
    combos.append(dict(name=name, pos=pos, out=out, layers=lay))

# Combo reference layer (QMK combos match keycodes, ZMK combos match positions):
# a copy of the base layer where duplicated keycodes are made unique, so every
# position can be told apart. COMBO_ONLY_FROM_LAYER points at this layer.
base = layers[0][1]
ref = list(base)
spare = [f"KC_F{i}" for i in range(24, 12, -1)] + ["KC_INT4", "KC_INT5", "KC_INT6", "KC_INT7", "KC_INT8",
         "KC_INT9", "KC_LNG3", "KC_LNG4", "KC_LNG5", "KC_LNG6", "KC_LNG7", "KC_LNG8", "KC_LNG9"]
for i, k in enumerate(base):
    if i in DROP:
        continue
    if [base[j] for j in range(i + 1, NKEYS) if j not in DROP].count(k):   # keep the last one
        ref[i] = spare.pop(0)
assert len(set(map(str, [ref[p] for p in KEEP]))) == len(KEEP), "reference layer not unique"
REF_LAYER = len(layers)
layers.append(("combo_map", ref, None))
for c in combos:
    c["keys"] = [ref[p] for p in c["pos"]]
    for l in c["layers"]:
        assert l < REF_LAYER

# ---------------------------------------------------------------- tap dances
tds = []
for n in td_names:
    body = node(n)
    b = tokens(bindings_of(body))
    t = re.search(r"tapping-term-ms\s*=\s*<(\d+)>", body)
    tds.append(dict(name=n, tap=binding(b[0], n), double=binding(b[1], n), term=int(t.group(1)) if t else 200))

# ---------------------------------------------------------------- macros (Vial)
CHAR = {**{f"N{i}": str(i) for i in range(10)}, **{f"NUMBER_{i}": str(i) for i in range(10)},
        **{c: c.lower() for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"},
        "MINUS": "-", "DLLR": "$", "EXCL": "!", "LEFT_PARENTHESIS": "(", "RPAR": ")",
        "LEFT_BRACKET": "[", "RIGHT_BRACKET": "]", "DOUBLE_QUOTES": '"', "SPACE": " "}
BASIC = {"KC_LEFT": 0x50, "KC_LALT": 0xE2, "KC_LSFT": 0xE1, "KC_LCTL": 0xE0,
         **{f"KC_{c}": 0x04 + i for i, c in enumerate("ABCDEFGHIJKLMNOPQRSTUVWXYZ")}}


def macro_seq(name):
    body = node(name)
    wait = re.search(r"wait-ms\s*=\s*<(\d+)>", body)
    wait = int(wait.group(1)) if wait else 0
    seq, mode = [], "tap"
    for tok in tokens(bindings_of(body)):
        b = tok[0]
        if b in ("&macro_tap", "&macro_press", "&macro_release"):
            mode = b[7:]
            continue
        if b == "&macro_wait_time":
            seq.append(("delay", int(tok[1])))
            continue
        if b == "&none":
            continue
        assert b == "&kp", (name, tok)
        k = tok[1]
        if mode == "tap":
            sh = re.fullmatch(r"LS\((\w)\)", k)
            if k in CHAR:
                seq.append(("text", CHAR[k]))
            elif sh:
                seq.append(("text", sh.group(1).upper()))
            else:
                seq.append(("tap", key(k)))
        else:
            seq.append(("down" if mode == "press" else "up", key(k)))
    # keys pressed in "press" mode but never released (ZMK keymap quirk): release at the end
    held = []
    for kind, v in seq:
        if kind == "down":
            held.append(v)
        elif kind == "up" and v in held:
            held.remove(v)
    seq += [("up", v) for v in reversed(held)]
    if wait:
        out = []
        for it in seq:
            if out and out[-1][0] != "delay" and it[0] != "delay":
                out.append(("delay", wait))
            out.append(it)
        seq = out
    return seq


def c_bytes(seq):
    out = []
    for kind, v in seq:
        if kind == "text":
            out += [f"'{ch}'" if ch not in "'\\" else f"'\\{ch}'" for ch in v]
        elif kind in ("tap", "down", "up"):
            code = {"tap": 1, "down": 2, "up": 3}[kind]
            if v in BASIC:
                out += ["0x01", f"0x{code:02X}", f"0x{BASIC[v]:02X} /* {v} */"]
            else:
                raise KeyError(v)
        elif kind == "delay":
            out += ["0x01", "0x04", str(v % 255 + 1), f"{v // 255 + 1} /* {v}ms */"]
    return out


def resolve(x):
    return f"QK_MACRO_{used_macros.index(x[1])}" if isinstance(x, tuple) else x


# macro_01 .. macro_09 type password-like text: not written to this public repository.
# Their Vial slots stay empty; fill them in with Vial (stored only on the keyboard).
PRIVATE = re.compile(r"macro_\d+$")
macros = {n: ([] if PRIVATE.match(n) else macro_seq(n)) for n in used_macros}

# ---------------------------------------------------------------- emit
L = []
w = L.append
w("// AUTO-GENERATED by tools/peco2vial.py from the PECO70_SPLIT ZMK keymap (both halves).")
w("#pragma once\n")
w(f"#define PECO_LAYER_COUNT {len(layers)}")
w(f"#define PECO_COMBO_REF_LAYER {REF_LAYER}  /* combo_map */\n")
w("const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {")
for i, (n, keys, _) in enumerate(layers):
    k = [resolve(keys[p]) for p in KEEP]
    # ZMK rows: left 0-37 (7,7,7,8,6,3), right 38-70 minus 63 (6,6,6,6,5,3),
    # row 5 added keys: left 71-74 (4), right 75-77 (3)
    cuts = [7, 7, 7, 8, 6, 3, 6, 6, 6, 6, 5, 3, 4, 3]
    rows, i0 = [], 0
    for n_ in cuts:
        rows.append(k[i0:i0 + n_]); i0 += n_
    assert i0 == len(k) == 77
    w(f"    /* {i}: {n} */")
    w(f"    [{i}] = LAYOUT(")
    w(",\n".join("        " + ", ".join(r) for r in rows))
    w("    )" + ("," if i < len(layers) - 1 else ""))
w("};\n")
w("#ifdef ENCODER_MAP_ENABLE")
w("const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {")
for i, (n, _, enc) in enumerate(layers):
    v = f"ENCODER_CCW_CW({enc[1]}, {enc[0]})" if enc else "ENCODER_CCW_CW(KC_TRNS, KC_TRNS)"
    w(f"    [{i}] = {{ {v} }}," + f" /* {n} */")
w("};")
w("#endif\n")
w(f"#define PECO_COMBO_TERM {term}")
w(f"#define PECO_COMBO_COUNT {len(combos)}")
w("static const vial_combo_entry_t PROGMEM peco_combos[PECO_COMBO_COUNT] = {")
for c in combos:
    ins = c["keys"] + ["COMBO_END"] * (4 - len(c["keys"]))
    w(f"    {{ {{ {', '.join(ins)} }}, {resolve(c['out'])} }}, /* {c['name']} {c['pos']} */")
w("};")
w("/* ZMK `layers = <...>` per default combo slot, as a layer bitmask (0 = any layer). */")
w("static const uint16_t PROGMEM peco_combo_layers[PECO_COMBO_COUNT] = {")
w("    " + ", ".join(f"0x{sum(1 << l for l in c['layers']):04X}" for c in combos))
w("};\n")
w(f"#define PECO_TD_COUNT {len(tds)}")
w("static const vial_tap_dance_entry_t PROGMEM peco_tap_dances[PECO_TD_COUNT] = {")
for t in tds:
    w(f"    {{ {resolve(t['tap'])}, KC_NO, {resolve(t['double'])}, KC_NO, {t['term']} }}, /* {t['name']} */")
w("};\n")
w(f"#define PECO_MACRO_COUNT {len(used_macros)}")
w("#define PECO_MACRO_BUFFER \\")
for i, n in enumerate(used_macros):
    w(f"    /* M{i}: {n} */ " + ", ".join(c_bytes(macros[n]) + ["0"]) + ", \\")
w("")
open(f"{OUT}/keymap_data.h", "w").write("\n".join(L) + "\n")

R = []
for i, (n, keys, enc) in enumerate(layers):
    R.append(f"layer {i} {n}: " + " | ".join(resolve(x) for x in keys) + f"   enc={enc}")
for c in combos:
    R.append(f"combo {c['name']}: pos={c['pos']} keys={c['keys']} out={resolve(c['out'])} layers={c['layers']}")
R.append(f"dropped combos (use right-half keys): {dropped}")
for t in tds:
    R.append(f"td {t['name']}: tap={resolve(t['tap'])} double={resolve(t['double'])} term={t['term']}")
for i, n in enumerate(used_macros):
    R.append(f"macro M{i} {n}: " + ("(private: left empty)" if PRIVATE.match(n) else str(macros[n])))
open(f"{OUT}/report.txt", "w").write("\n".join(R) + "\n")
print(f"layers={len(layers)} combos={len(combos)} dropped={len(dropped)} tds={len(tds)} macros={len(used_macros)}")
