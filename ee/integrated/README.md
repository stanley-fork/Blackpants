# Blackpants D3-03

Open [blackpants.kicad_pro](blackpants.kicad_pro) in KiCad 10. The active
design uses an [Allwinner T527M00X0DCH](T527/README.md), AXP717C and AXP323, an eight-layer
90 × 153 mm board and an 8 mm TE 2013297-1 DDR3L SO-DIMM socket on the rear.
F1 and F2 fuse the two removable 18650 holders individually.
The cells share a parallel bus. U501 provides the only charger. USB power can start charging
before the processor boots. See [battery limits and bench checks](capture/power.md#two-removable-cells).
The front carries a 720 × 720 W395HDC001-A and the KeebDeck keyboard.

Use the [Blackhat assembly in Onshape](https://cad.onshape.com/documents/6a1c0bed9d7b2185bd681ce7/w/bfe141fd2b901c9fb6331148/e/e46e1d66bc329892300ebf7a)
for the enclosure and one-piece screen plate. The board instance there predates this revision. Use the [current carrier STEP](blackpants.step)
and [shell coordinates](layout/battery-and-models.md#usb-fit) for fit checks. The printed cover geometry, mounting centres and
port locations are unchanged. Install J301 and the RAM on the rear.
Fit the RAM before closing the case.

Print one each of the [front cover](../../mech/dual-18650/print/Front-cover.stl),
[rear cover](../../mech/dual-18650/print/Rear-cover.stl) and
[screen plate](../../mech/dual-18650/print/Screen-plate.stl) in millimetres at 100%.
Fit the [four M2 inserts](../../mech/dual-18650/print/M2-inserts.pdf)
in the empty rear cover. Leave both middle pins intact.
Follow the [screen fitting sequence](capture/display.md) before tightening the case.

**Production on hold.** Start electrical tests with current-limited
cell emulators and empty bays. Resolve the [powered-bay reversal risk](capture/power.md#reverse-insertion-with-a-powered-bay).
The unmodified module interface needs
board-specific initialization, training, timing and power validation.
Confirm PMIC factory programming, qualify the cell circuits and obtain
stack and assembly approvals before manufacturing a production lot.
Confirm the screen's cable, pin numbering, electrical limits, startup
sequence and optics on samples from the intended supplier.

| Review | Project files |
| --- | --- |
| Schematics | [28-sheet PDF](capture/review.pdf) and [connections](capture/README.md) |
| Power | [Startup and readback](capture/power.md), [capacitor review](capture/bypass.md) and [PMIC preflight](capture/pmic_readback.h) |
| Radio | [FCS960K wiring and supply checks](capture/radio.md) and [SDIO measurements](layout/sdio.csv) |
| Display | [Pin map, power and backlight](capture/display.md) and [native-resolution test card](capture/panel-720.png) |
| Fabrication | [Stack, T527 clearances and slots](layout/README.md#stack-and-process) and [fill coordinates](assembly/README.md#via-treatment) |
| Memory | [Module and firmware requirements](DDR3L/README.md), [SRAM reader](DDR3L/README.md#capture-from-t527-sram), [carrier lengths](DDR3L/routes.csv) and [channel estimates](DDR3L/channel/README.md) |
| Board | [Routing and stack](layout/README.md), [battery and keyboard](layout/battery-and-models.md) and [key map](layout/key-matrix.csv) |
| Mechanical | [Board STEP](blackpants.step), [model sources](layout/models.csv) and [enclosure and plate in Onshape](https://cad.onshape.com/documents/6a1c0bed9d7b2185bd681ce7/w/bfe141fd2b901c9fb6331148/e/2238ffaeb92b0cc40d3147a2) |
| Assembly | [Build options](assembly/README.md), [BOM](assembly/bom.csv), [five-board estimate](assembly/README.md#purchasing-and-cost), [JLCPCB classes](assembly/jlc-stock.csv), [earlier substitutions](assembly/substitutions.csv), [stock gaps](assembly/stock-gaps.csv) and [change in parts cost](assembly/buy-comparison.csv) |
| References | [Device data, pin map and source documents](T527/README.md) |

[R0.1](out/R0.1/) contains the [schematic](out/R0.1/blackpants.pdf),
[mechanical model](out/R0.1/blackpants.step) and the matching
[2R quote package](out/R0.1/fab/). Rebuild from the project root with
`./release.sh`. Use the Gerber ZIP, BOM and placement file from the same
release.

Use a 4 GB 1Rx8 PC3L-12800S module for initial characterization.
The 8 GB 2Rx8 target would provide 4 GiB before software reservations
if both ranks train. Only four of the eight byte lanes are connected.
The extra chips still consume power. The production target and bench
population options share the same bare board.

The LPDDR4 library, sketches and September migration scripts document
earlier layouts. Running those generators over D3-03 would replace
current work. The integrated project is independent of the older A33 board.
