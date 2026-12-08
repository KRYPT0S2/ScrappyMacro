import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys

kb = KMKKeyboard()
enc = EncoderHandler()

kb.modules.append(Layers())
kb.modules.append(enc)
kb.extensions.append(MediaKeys())

kb.col_pins = (board.P0_31, board.P0_29, board.P0_02, board.P1_15, board.P1_13)
kb.row_pins = (board.P0_17, board.P0_20, board.P0_22, board.P0_24, board.P1_00)
kb.diode_orientation = DiodeOrientation.COL2ROW

enc.pins = ((board.P1_11, board.P0_10, None),)

l0 = [
    KC.NLCK, KC.PSLS, KC.PAST, KC.PMNS, KC.NO,
    KC.P7,   KC.P8,   KC.P9,   KC.PPLS, KC.NO,
    KC.P4,   KC.P5,   KC.P6,   KC.BSPC, KC.MUTE,
    KC.P1,   KC.P2,   KC.P3,   KC.UP,   KC.MPLY,
    KC.MO(1),KC.P0,   KC.PDOT, KC.LEFT, KC.PENT,
]

l1 = [
    KC.F1,   KC.F2,   KC.F3,   KC.F4,   KC.NO,
    KC.F5,   KC.F6,   KC.F7,   KC.F8,   KC.NO,
    KC.F9,   KC.F10,  KC.F11,  KC.F12,  KC.MPLY,
    KC.MPRV, KC.MNXT, KC.HOME, KC.PGUP, KC.END,
    KC.TRNS, KC.INS,  KC.DEL,  KC.PGDN, KC.PENT,
]

kb.keymap = [l0, l1]

enc.map = [
    ((KC.VOLD, KC.VOLU, None),),
    ((KC.MPRV, KC.MNXT, None),),
]

if __name__ == '__main__':
    kb.go()