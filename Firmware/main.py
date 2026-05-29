import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners.keypad import KeysScanner
from kmk.modules.encoder import EncoderHandler

keyboard = KMKKeyboard()

# -------------------------------------------------------
# PIN MAPPING — Seeeduino XIAO (SAMD21)
# verified against schematic
# -------------------------------------------------------
#  SW1 (left switch)   → PA6 / D10 / MOSI → board.MOSI → Ctrl+Shift+M
#  SW2 (middle switch) → PA5 / D9  / MISO → board.MISO → Ctrl+Shift+D
#  SW3 (right switch)  → PA7 / D8  / SCK  → board.SCK  → Play/Pause
#  Encoder A           → PB09/ D7  / RX   → board.RX
#  Encoder B           → PB08/ D6  / TX   → board.TX
#  Encoder button (S2) → PA9 / D5  / SCL  → board.SCL  → Mute
#  Encoder C / GND     → GND
# -------------------------------------------------------

# Direct pin scanner (all switches share GND on pad 2)
keyboard.matrix = KeysScanner(
    pins=[board.MOSI, board.MISO, board.SCK],
    value_when_pressed=False,  # switches pull to GND when pressed
)

# Rotary encoder
encoder_handler = EncoderHandler()
encoder_handler.pins = (
    (board.RX, board.TX, board.SCL, False),
    # (pin_A,   pin_B,   button,    is_inverted)
)
keyboard.modules.append(encoder_handler)

# -------------------------------------------------------
# KEYMAP
# -------------------------------------------------------
keyboard.keymap = [
    [
        # --- Switches (left to right) ---
        KC.LCTL(KC.LSFT(KC.M)),   # SW1 · Ctrl + Shift + M
        KC.LCTL(KC.LSFT(KC.D)),   # SW2 · Ctrl + Shift + D
        KC.MPLY,                   # SW3 · Play / Pause
    ]
]

# Encoder: rotate left = vol down, rotate right = vol up, press = mute
encoder_handler.map = [
    (
        (KC.VOLD, KC.VOLU, KC.MUTE),
    )
]

if __name__ == '__main__':
    keyboard.go()
