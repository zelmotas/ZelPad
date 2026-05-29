# ZelPad — Hackpad Submission
> A compact 3-key + rotary encoder macropad by **zelmotas**

---

## Full Render

![Full View](Images/Full%20View.png)
![Side View](Images/Side%20view.png)

---

## Inspiration & Challenges

I built ZelPad to solve a simple daily frustration — constantly alt-tabbing and hunting through menus for actions I repeat dozens of times a day. I wanted a small, dedicated pad that could mute/unmute my mic, toggle my camera, and control media volume without ever touching the keyboard.

The biggest challenge was routing the PCB around the encoder's mechanical pins while keeping trace lengths short for the XIAO. Getting the case tolerances right in SolidWorks took several iterations — the 0.25 mm clearance on the PCB pocket and the USB-C cutout alignment were the trickiest parts to get right.

---

## PCB

![PCB](Images/PCB.png)

- **Board size:** 92.95 mm × 63.9 mm (under the 100 × 100 mm limit)
- **Layers:** 2 (F.Cu / B.Cu)
- **MCU:** Seeed Studio XIAO (SAMD21) — top side
- **Switches:** SW1, SW2, SW3 — Cherry MX footprint, 1U spacing
- **Encoder:** SW4 — Alps EC11E, vertical mount
- **Mounting holes:** 4× M3 (3.2 mm drill), 4 mm inset from each corner
- **DRC:** 0 errors

---

## Schematic

![Schematic](Images/Schematic.png)

| Signal | XIAO Pin | Board Label |
|--------|----------|-------------|
| SW1    | Pin 11   | PA6 / D10 / MOSI |
| SW2    | Pin 10   | PA5 / D9 / MISO  |
| SW3    | Pin 9    | PA7 / D8 / SCK   |
| Encoder A | Pin 8 | PB09 / D7 / RX  |
| Encoder B | Pin 7 | PB08 / D6 / TX  |
| Encoder button | Pin 6 | PA9 / D5 / SCL |
| GND    | Pin 13   | Common ground for all switches + encoder C |

---

## Case

![Full View](Images/Full%20View.png)

Two-part 3D printed case:

| Part | Colour | File |
|------|--------|------|
| Top plate | Red | `Production/TopPlate.STEP` |
| Bottom tray | Blue | `Production/BottomCase.STEP` |
| Full assembly | — | `CAD/FinalPad.STEP` |

- No supports required on either part
- 0.25 mm tolerance on all fitment surfaces
- USB-C cutout on front wall: 9.5 mm × 4.0 mm, centred at 46.49 mm from left inner wall
- Branding debossed on bottom of tray: **"Made by zelmotas"**
- Fastened with 4× M3 × 8 mm screws through top plate → PCB → bottom tray standoffs

---

## Bill of Materials (BOM)

| # | Component | Quantity | Notes |
|---|-----------|----------|-------|
| 1 | Seeed Studio XIAO (SAMD21) | 1 | Microcontroller |
| 2 | Cherry MX Switch (any variant) | 3 | SW1, SW2, SW3 |
| 3 | 1U Keycap | 3 | Any MX-compatible |
| 4 | Alps EC11E Rotary Encoder | 1 | SW4, vertical mount |
| 5 | Encoder knob | 1 | Any 6 mm shaft knob |
| 6 | Custom PCB | 1 | `PCB/macropad.kicad_pcb` |
| 7 | 3D printed top plate | 1 | `Production/TopPlate.STEP` |
| 8 | 3D printed bottom tray | 1 | `Production/BottomCase.STEP` |
| 9 | M3 × 8 mm screw | 4 | Fastens top plate to tray |
| 10 | M3 nut | 4 | Seated in tray standoffs |
| 11 | USB-C cable | 1 | For connection to PC |

---

## Firmware

**Framework:** KMK (CircuitPython)  
**File:** `Firmware/main.py`

| Control | Action |
|---------|--------|
| Left switch (SW1) | Ctrl + Shift + M |
| Middle switch (SW2) | Ctrl + Shift + D |
| Right switch (SW3) | Play / Pause |
| Encoder rotate left | Volume Down |
| Encoder rotate right | Volume Up |
| Encoder press | Mute |

### Installation
1. Download the [KMK firmware](https://github.com/KMKfw/kmk_firmware) and copy the `kmk/` folder to the root of your XIAO's drive
2. Copy `Firmware/main.py` to the root of the drive alongside the `kmk/` folder
3. The macropad runs automatically on plug-in — no flashing required

---

## File Structure

```
ZelPad/
├── CAD/
│   └── FinalPad.STEP          # Full assembly
├── Firmware/
│   └── main.py                # KMK firmware
├── Images/
│   ├── Full View.png
│   ├── Side view.png
│   ├── PCB.png
│   └── Schematic.png
├── PCB/
│   ├── macropad.kicad_pcb
│   ├── macropad.kicad_pro
│   └── macropad.kicad_sch
├── Production/
│   ├── TopPlate.STEP
│   ├── BottomCase.STEP
│   └── gerbers.zip
└── README.md
```

---

## Submission Checklist

- [x] DRC run with zero errors (silkscreen warnings only)
- [x] PCB under 100 mm × 100 mm (92.95 × 63.9 mm)
- [x] No more than 16 switches, 2 encoders, 1 OLED, 16 LEDs
- [x] All parts branded with hackpad name (PCB silkscreen + case deboss)
- [x] 3D printed parts require no supports
- [x] 0.25 mm tolerances included on all fitment surfaces
- [x] M3 mounting holes placed using footprint (not Edge.Cuts)
- [x] STEP file of full assembly included
- [x] Gerbers included
- [x] KMK firmware included
- [x] README with renders, BOM, schematic, and PCB photos

---

*Made with ❤️ by zelmotas for Hackpad — Hack Club*
