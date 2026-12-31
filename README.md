# Keyboards

Keyboard concepts shared as open source and open hardware: PCB (KiCad), 3D printed cases and build guides.

| Project | Description | Controller | State |
| --- | --- | --- | --- |
| [Kanagawa rev2.1](Kanagawa/rev2.1) | 75%, ANSI and ISO, OLED, encoder, RGB per key | Raspberry Pi Pico | Built, see the [build guide](Kanagawa/rev2.1/build-guide) |
| [Kanagawa rev2](Kanagawa/rev2) | First RGB version, ANSI | Raspberry Pi Pico | Replaced by rev2.1 |
| [Kanagawa rev1](Kanagawa/rev1) | First version, no RGB per key | Elite-C | Replaced by rev2.1 |
| [Pallas](Pallas) | 75 keys, inspired by the Alice layout | Elite-C | Prototype, rev 0.3 |

Wonderland, a more modern take on Pallas, is still being designed on the [`Wonderland`](https://github.com/Ciaanh/keyboards/tree/Wonderland) branch.

## Other folders

- `kicad/`: symbols, footprints and 3D models used by the boards
- `docs/`: useful links and controller pin assignment
- `script/`: script that splits a board into its base, middle and top PCBs
- `talk/`: talk about keyboards, in French

## Firmware

The QMK firmware is in the [`ciaanh`](https://github.com/Ciaanh/qmk_firmware/tree/ciaanh/keyboards/ciaanh) branch of the QMK fork.

## License

Copyright Ciaanh 2020-2026.

This source describes Open Hardware and is licensed under the CERN-OHL-S v2. You may redistribute and modify it and make products using it under the terms of the [CERN-OHL-S v2](LICENSE.txt). It is distributed WITHOUT ANY EXPRESS OR IMPLIED WARRANTY, INCLUDING OF MERCHANTABILITY, SATISFACTORY QUALITY AND FITNESS FOR A PARTICULAR PURPOSE. Please see the CERN-OHL-S v2 for applicable conditions.

Source location: https://github.com/Ciaanh/keyboards

This license does not cover the parts made by others, which keep their own terms:

- `generate_pcbs.py` scripts: derived from [Ergoslab](https://github.com/tomsaleeba/ergoslab) by Tom Saleeba, [MIT](LICENSES/ergoslab-MIT.txt)
- `kicad/keyboard.3dshapes/`: 3D models from several authors. `USB4085-GF-A_REVA4.step` is CC BY-ND 4.0 (CADENAS)
- Keebio footprints and other third-party footprints and symbols in `kicad/` and `Pallas/libraries/`
- `Kanagawa/Oled/font.c` and `Kanagawa/Oled/oledfont.c`: standard OLED fonts
- `Kanagawa/rev2.1/Firmware/`: built from QMK, under the licenses of QMK
- `talk/`: the talk and its pictures
