# Keyboards

Keyboard concepts shared as open source and open hardware: PCB (KiCad), 3D printed cases and build guides.

| Project | Description | Controller | State |
| --- | --- | --- | --- |
| [Kanagawa rev2.1](Kanagawa/rev2.1) | 75%, ANSI and ISO, OLED, encoder, RGB per key | Raspberry Pi Pico | Built, see the [build guide](Build%20guides/Kanagawa%20rev2.1/Kanagawa-build-guide.md) |
| [Kanagawa rev2](Kanagawa/rev2) | First RGB version, ANSI | Raspberry Pi Pico | Replaced by rev2.1 |
| [Kanagawa rev1](Kanagawa/rev1) | First version, no RGB per key | Elite-C | Replaced by rev2.1 |
| [Pallas](Pallas) | 75 keys, inspired by the Alice layout | Elite-C | Prototype, rev 0.3 |

Wonderland, a more modern take on Pallas, is still being designed on the [`Wonderland`](https://github.com/Ciaanh/keyboards/tree/Wonderland) branch.

## Other folders

- `kicad/`: symbols, footprints and 3D models used by the boards
- `script/`: script that splits a board into its base, middle and top PCBs
- `talk/`: talk about keyboards, in French

## Firmware

The QMK firmware is in the [`ciaanh`](https://github.com/Ciaanh/qmk_firmware/tree/ciaanh/keyboards/ciaanh) branch of the QMK fork.
