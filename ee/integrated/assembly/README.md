# D3-03 assembly review

**Hold for engineering qualification.** Keep both 18650 bays empty.
Use current-limited cell emulators for bench work. Fit both fuses.
Resolve the [powered-bay reversal risk](../capture/power.md#reverse-insertion-with-a-powered-bay).
Obtain PMIC programming, a qualified memory configuration, board shop
stack and assembly process approval before production.

## Population

Use [bom.csv](bom.csv) for the standard assembly. The 457 component
references include eight DNPs. [excluded.csv](excluded.csv) covers the 36
board features and nine schematic-only key symbols. The keyboard and
module still need separate procurement. See the [mechanical checks](../layout/battery-and-models.md),
[part notes](assembly_notes.csv) and [DDR3L requirements](../DDR3L/README.md).

| Build | Module for evaluation | SMT | Fit after reflow | DNP |
| --- | --- | ---: | ---: | --- |
| [2r](jlcpcb/2r/) | 8 GB 2Rx8. Also use this assembly to repeat the 4 GB baseline. | 444 | 5 | C701, C702, D701, R5, R206, R207, R213, R504 |
| [1r-bench](jlcpcb/1r-bench/) | 4 GB 1Rx8 only, with CK1 isolated | 442 | 5 | Same eight plus L304 and L305 |

**Both L304 and L305 must be fitted for two ranks.** Change the
configuration only with power disconnected. The L302–L307 inductors look
alike. Keep the three feeders separate.

| References | Value | Murata MPN | Assembly |
| --- | ---: | --- | --- |
| L302, L303 | 6.8 nH | LQG15HN6N8G02D | Both |
| L304, L305 | 7.5 nH | LQG15HS7N5G02D | `2r` only |
| L306, L307 | 6.2 nH | LQG15HS6N2B02D | Both |
| C338 | 4.0 pF | GRM0335C1H4R0BA01D | Both |
| C339 | 2.7 pF | GRM0335C1H2R7BA01D | Both |
| C340 | 3.9 pF | GRM0335C1H3R9BA01D | Both, on CKE |

See the [channel analysis](../DDR3L/channel/README.md) for the test
sequence. The normal KiCad schematic and PCB use `2r`.

U1 is **STM32F042C6T6 in LQFP-48**, with no exposed centre pad. Use
the new rear stencil. Check pin 1 and the four VSS joints at pins 8,
23, 35 and 47. Verify ST-LINK access and the PA1 and PA2 test pads.
U102 uses the five-lead DCK package.

U304 is the adjustable TPS389001DSET, TI DSE0006A without a centre
pad. Pin 1 is the longer land at the lower right on the front view.
Inspect the six joints under the package. Fit 16.5 kΩ R334 and 665 Ω R352 in
series over 10 kΩ R335. Use 0.1% parts
and C341 and C347 at 15 nF C0G, 5%. The VCC_PL divider at U922 uses
16.5 kΩ at R925 and 10 kΩ at R926, both 0.1%, 10 ppm/K.
U922 is a **push-pull** detector. Its outputs go to separate inputs of
U923, a Nexperia 74AUP1G09GW with an open-drain output. Fit C925 and
R927. Never bridge the two detector outputs. See the [reset checks](../capture/power.md#reset-margins).

U7 requires 56 kΩ at R920 and R922 and 20 kΩ at R921. See the
[peripheral rail checks](../capture/radio.md#supply-checks).

Fit **045102.5MRL, 2.5 A** in both F1 and F2. Check Q907/Q908
orientation, EL3H7(C) pin 1 at U924/U925, and the cathodes of D911–D914.
D911 and D912 indicate reversed cells. R901 and R902 form a permanent
200 Ω link between the positive tabs. Remove USB and both cells before
service, even with an open fuse. See [assembly details](../layout/battery-and-models.md#battery-circuit-and-release-limits)
and the [emulator tests](../capture/power.md#two-removable-cells).

C33 and C34 are 150 µF, 10 V polymer aluminium parts. Check the
**positive bar at pad 1** even though the footprint has a tantalum name.
For D15–D22, pad 1 is the cathode. Fit one brightness bin for both strings.

Fit the 44-land [Quectel FCS960KAAMD](../capture/radio.md) with pin 1
at the chamfer on the antenna side. There is no central solder pad.
Fit R719 and R720 at 0 Ω. Use 10 kΩ at R710–R714 and R721.
C703, C708 and C704 filter pin 9 with 47 µF, 1 µF and 100 nF.
Retain C707 at 10 pF. Keep C701,
C702 and D701 open for the first RF measurements. Confirm assembly
order, nozzle and rework access around the shield before committing
the panel.

Use 100 Ω for R121 and R122 in the CC paths to U501. Confirm sink
operation and input current in both orientations with the [USB procedure](../capture/power.md#usb-input-and-charging).

U802 is the five-pin [SN74LVC1G34DBVR](https://www.ti.com/lit/ds/symlink/sn74lvc1g34.pdf).
Pin 1 is unused. Check input on pin 2 and the 1.8 V reset output on pin 4.
Fit J801 with **upper contacts** and its mouth toward the right edge.
Keep C801, C802 and D801 with U801 on the back. The two boost channels
use the same AP3032KTR-G1 but different sense resistors. R802 is 5.62 Ω
and R23 is 10 Ω. Confirm the [panel tail and ratings](../capture/display.md)
before release. Mate DS801 after reflow, with power disconnected.
Its secondary placement row specifies the **centre of the active image**
at X 75.000, Y −71.500 in export coordinates. The physical tray centre is
X 77.075, Y −71.500. Check both in the [assembly](https://cad.onshape.com/documents/6a1c0bed9d7b2185bd681ce7/w/bfe141fd2b901c9fb6331148/e/e46e1d66bc329892300ebf7a)
before closing the cover.


## Purchasing and cost

Use [gerbers.zip](../out/R0.1/fab/gerbers.zip), [bom.csv](../out/R0.1/fab/bom.csv)
and [pos.csv](../out/R0.1/fab/pos.csv) together from one R0.1 run of
[release.sh](../../../release.sh). The 2R package has 117 assembly BOM
rows and 444 CPL entries, 246 top and 198 bottom. Rows group identical
order code, package and value. All SMT placements have an LCSC code.
The [full BOM](bom.csv) also lists the five parts fitted after reflow.
Use [secondary.csv](jlcpcb/2r/secondary.csv) for those operations and
the remaining shield joints. Buy DS801 and TH901 separately.

The 30 December 2026 [JLCPCB inventory snapshot](jlc-stock.csv)
listed 51 [T527M00X0DCH][chip] at $14.9781 each and 40 [TE 2013297-1][sock]
at $8.9705 each for this lot. U201 is in the purchased BOM and the rear
placement file. The J301 listing describes a plug-in part. Require
confirmation of SMT assembly on **204 contacts and two hold-downs**.
See the [TE drawing, revision D][socket] for mount style, peg locations
and dimensions. Reject a 5.2 mm or reverse version.

**All 110 SMT codes covered the five-board estimate on 30 December 2026.**
Counts include setup loss. The public catalogue and a specific assembly
quote can differ. Verify the matches and quantities at checkout. Nothing
is reserved.

| References | Order code | JLCPCB stock / needed | Check before assembly |
| --- | --- | ---: | --- |
| J105 | [DM3AT-SF-PEJM5(21), C49260564](https://jlcpcb.com/partdetail/HRS_Hirose-DM3AT_SF_PEJM5_21/C49260564) | 2,309 / 5 | [Discontinued suffix](https://www.hirose.com/en/product/p/CL0609-0031-0-21). Require a lot drawing or a sample to verify card insertion, lands and detect switch. |
| U304 | [TPS389001DSET, C2066907](https://jlcpcb.com/partdetail/TexasInstruments-TPS389001DSET/C2066907) | 133 / 5 | [Standard grade](https://www.ti.com/lit/ds/symlink/tps3890.pdf), adjustable 1.15 V sense threshold and DSE package. No automotive qualification assumed. |
| U701 | [FCS960KAAMD, C56665006](https://jlcpcb.com/partdetail/Quectel-FCS960KAAMD/C56665006) | 836 / 5 | Use the [single antenna variant](../capture/radio.md). Qualify the driver, firmware, power sequence and rework access. |
| R314, R315, R928 | [RT0402BRD0719K6L, C852589](https://jlcpcb.com/partdetail/YAGEO-RT0402BRD0719K6L/C852589) | 32 / 23 | Recheck availability before purchase. Keep 0.1% tolerance. |
| U8 | [TLV809EA30DBZR, C2860914](https://jlcpcb.com/partdetail/TexasInstruments-TLV809EA30DBZR/C2860914) | 1,001 / 7 | Use the DBZ package. |

For the [other exceptions](stock-gaps.csv), check the dated
[distributor records](sources.csv). R903/R904 retail listings disagree.
Confirm the exact D15–D22 brightness bin, J301 mounting process, and
TH901 lead arrangement and NTC curve. The panel has no verified LCSC
code. Require the actual W395HDC001-A drawing before applying power.

| SMT class | Unique order codes | Placements per board |
| --- | ---: | ---: |
| Basic | 30 | 166 |
| Preferred | 2 | 2 |
| Extended | 78 | 276 |
| Total | 110 | 444 |

| Five boards, USD | Previous, SoC excluded | R0.1, SoC included |
| --- | ---: | ---: |
| Catalogue parts at placement quantities | 306.91 | 396.86 |
| With setup losses, tiers by code | 332.08 | 421.82 |
| With setup losses, tiers by side | 335.12 | 424.64 |

The [comparison](price-review.csv) uses one catalogue snapshot for
both revisions. The previous A523 was customer supplied. In the
$89.74 increase including setup, $74.89 buys five processors and
$17.62 is the difference in socket prices. There are 2,220 SMT placements,
3,309 estimated billed parts, 23 codes shared by both sides and 89
side-specific Extended feeders. The [comparison by part](buy-comparison.csv)
includes changed placement counts. [Earlier substitutions](substitutions.csv)
are historical.

Each side uses the larger of the [order minimum](https://jlcpcb.com/help/article/pcb-assembly-faqs-part-2)
or lot count plus [setup loss](https://jlcpcb.com/blog/reduce-pcb-assembly-cost-prototype).
Prices assume public catalogue tiers. It excludes feeder and assembly charges, secondary parts, bare
boards, keyboard, module, cells, tax and freight.

### Items to qualify

Use the [T527 part table](../T527/README.md) and verify M00 marking
and A1. R213 stays open. Fit 10 kΩ each at R214 and R215, 1 kΩ at
R109, and the 3.2 × 2.5 mm APH322520C1R0MP03 at L501. C285–C299
are 0201. C213–C216, C227–C229, C236, C237 and C246 use 22 µF,
0603. Preserve the bias characteristic of these parts. Verify [rail assignments](../capture/bypass.md) before
accepting substitutes.

The USB-A receptacles use two per board. Allow for setup losses and
order minimums. Confirm traceability, lead time, the radio firmware
and the factory programming of U501 and U502. For U502 require EN
on pin 14, the 1.8 V RTCLDO and an approved start-up profile for two
phases feeding a common load. Verify the [required settings](../capture/power.md#before-applying-power)
with the supplier **before ordering assembled boards**. The catalogue
codes alone do not confirm that configuration.
Do not substitute parts on the basis of package size or resistance alone.

Verify the [BOM](bom.csv) against IPC-2581 by reference. R343 and
R344 are the 2 kΩ, 0.02%, 10 ppm/K pair at U305. C342 at U303 is
[18 pF C0G, C1549](https://jlcpcb.com/partdetail/1901-0402CG180J500NT/C1549).
C344 at U305 remains 10 nF C0G. Keep it separate from the 10 nF X7R
parts. Check both feedback loops and socket current on the bench.
Use unique internal IDs for IPC export to preserve different order
codes on parts with the same value and package.

U306 has eight 0.565 × 0.20 mm paste openings and two 0.565 × 0.36 mm
openings. The latter print on the 0.40 mm wide lands at pins 3 and 8.
R336 and R337 use 10 mΩ PE0603 shunts with two 1.01 × 1.01 mm
apertures each. R346 and R347 toward the socket use 25 mΩ PE0805
with two 1.02 × 1.27 mm apertures. See the
[termination checks](../capture/termination.md).
The filtered paste files have 606 front openings for `2r`, 602 for
`1r-bench` and 1,530 on the back for either build. The closest drill
edge to paste is 0.102 mm on the front at R301 and 0.085 mm on the back
at U502. Check drill registration and paste spread in addition to these
nominal clearances.


## Via treatment

Use [epoxy filling, planarization and copper capping](https://jlcpcb.com/help/article/pcb-via-covering)
for the through vias on this eight-layer job. Match the special locations
in the return plots against these two lists, in KiCad mm with Y increasing
toward the keyboard.

| Location | Distinct plated holes | Action |
| --- | ---: | --- |
| [Thermal pads](../layout/thermal-vias.csv) | 21 | Cap all holes under U3.37, U501.53, U502.21 and U901.11. |
| [Screen plate feet](../layout/support-vias.csv) | 6 | Cap two vias under foot 2 and four under foot 8. |

All 27 locations are distinct. Four U901.11 holes export as footprint
pads. Confirm the shop includes those four even when it separates
component holes from routed vias. Leave the actual component drills,
plated slots, keyboard openings, mounting and locating holes open.
The 1.60 mm J301 NPTH beneath support 1 needs the pin seated below
the front face. Check the [bearing areas](../layout/display_mount.py)
and the actual plate before fitting the display.

## T527 ball array

The rear footprint datum is X 64.292893, Y −56.850000 at −45° in
the KiCad position export. A1 is at X 52.979185, Y −56.850000 in
unmirrored file coordinates. Check orientation in the assembler's
bottom view before authorizing placement. [processor.py](processor.py)
compares each plotted position to the [device map](../T527/pinout.csv)
and checks the socket rows, key gap and hold-downs. X-ray all BGA
joints on the first article.

| Feature | Value |
| --- | ---: |
| Nominal ball / pitch | 0.300 / 0.500 mm |
| ENIG copper land and LDI mask opening | Ø0.240 mm, 1:1 |
| Paste aperture on 0.100 mm foil | Ø0.270 mm |
| Nominal radial paste overprint | 0.015 mm |
| Aperture area / wall area | 0.675 |
| Minimum mask edge to unrelated metal | 0.09175 mm |
| Minimum land edge to drill, W21 | 0.15692 mm |

Confirm [JLCPCB's process limits](https://jlcpcb.com/capabilities/pcb-capabilities)
and [stencil thickness](https://jlcpcb.com/capabilities/pcb-stencil-manufacturing)
in writing. Request the production paste artwork for review. Its
[default BGA treatment](https://jlcpcb.com/help/article/opening-process-standard-of-stencil)
can give a 0.30 mm opening here. Verify that the supplier retains the
specified 0.27 mm diameter and one print per ball. Review registration,
solder release, spread and mask alignment before machining the stencil.

The smallest nominal gap from the 17 mm square package outline to a
nearby passive land is 1.010 mm at R203. Inspect the rotated array
and outline, the crystal, both clock resistors and the PMIC pull-ups.
Some existing QFN bypass groups are closer than the
[shop's 1 mm recommendation](https://jlcpcb.com/help/article/minimum-spacing-for-smd-components).
For example U3 to C14 is about 0.413 mm land to land. Request placement
and rework review for U3, U304, U501 and U502 in particular.

## Prepare a matching set

Use fresh exports of the same saved board. Use the normal absolute KiCad
datum for every file, X2 attributes, metric 4.6 Gerbers with Protel
extensions and separate metric decimal PTH/NPTH drills with G85 slots.
From `ee/integrated`, the following example creates a private inspection
directory. It needs KiCad 10, Python 3.10 or later and Shapely 2.

```bash
set -eu
work=$(mktemp -d)
printf '%s\n' "$work"
mkdir "$work/plots"
kicad-cli pcb export gerbers -o "$work/plots/" \
  --layers F.Cu,In1.Cu,In2.Cu,In3.Cu,In4.Cu,In5.Cu,In6.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,B.Paste,Edge.Cuts blackpants.kicad_pcb
kicad-cli pcb export drill --excellon-separate-th -o "$work/plots/" blackpants.kicad_pcb
kicad-cli pcb export pos --format csv --units mm --side both -o "$work/pos.csv" blackpants.kicad_pcb
kicad-cli pcb export ipc2581 --bom-col-int-id Reference \
  --bom-col-mfg-pn MPN --bom-col-mfg Manufacturer --bom-col-dist-pn LCSC --bom-col-dist LCSC \
  -o "$work/board.xml" blackpants.kicad_pcb
python3 -B DDR3L/verify_copper.py "$work/plots"
python3 -B assembly/build.py "$work/plots" "$work/pos.csv" "$work/board.xml" "$work/2r"
```

For the optional bench build, run the last command with a new output
directory and `--build 1r-bench`. Use just one build's BOM, placement
table and stencil pair together. Never use the raw paste plots for that
order. Review `checks.json` for the file hashes, placements, printed
openings, clearances and omitted features. The original source files
and plots are left intact. Test error detection against the same exports
with the following command.

```bash
(cd assembly && GERBER_JOB_DIR="$work/plots" POSITION_CSV="$work/pos.csv" \
  IPC_2581="$work/board.xml" python3 -B -m unittest discover -v)
```

## Verify component placement

Use the released `fab/pos.csv` with its matching BOM. The placement file
uses [JLCPCB's counterclockwise angles](https://jlcpcb.com/help/article/pick-place-file-for-pcb-assembly).
Do not mirror the file or apply a second rotation table. The raw KiCad
position file and secondary operations retain KiCad angles and origins.

[The export](orientation.py) starts with the front angle, or 180° minus
the KiCad angle viewed from the rear. It adds the correction for the
specific footprint and LCSC number. Recheck a replacement against the
actual library pads before adding a new pair. For example, U5 and U801
share a SOT-23-6 outline but their library zeroes differ by 90°.
C2286 has its cathode on supplier terminal 2, corresponding to board pad 1.
D15–D22 have their cathode on terminal 1 in both libraries. Y1 and Y201
ground terminals 2 and 4.

The review compared the released copper with the LCSC/EasyEDA drawings
for 425 placements across 98 order codes. Connector contacts and mounting
pads set the JLC origin. The signed X corrections in mm on this revision
are +1.300 at J101, −1.065 at J801 and −0.990 at PWR_BUTTON1. D15–D18
move −0.085 mm in Y and D19–D22 move +0.085 mm in Y to the two pad
centres. These adjustments affect the JLC reference point only. Align
J101's four stakes and both locating pins. Match J801's side tabs and
front pin 1 at the lower left. Check that the button faces outward.

No exact library drawing was available for 19 placements. The axis is
sufficient for L3, L801, L302, L303, L306, L307, R343, R344, R346, R347
and R352. Require a factory placement drawing for the remaining eight.
For these eight the export retains the footprint's zero convention
with the rear view transform. Directions below are from the mounting
face with the memory socket at the top. Pad locations are in unmirrored
CPL millimetres, even for the rear side.

| Part | Check on factory drawing | Pad 1 X | Pad 1 Y |
| --- | --- | ---: | ---: |
| U701 front | Upper left | 40.7375 | −44.300 |
| U501 rear | Lower right | 98.115 | −65.400 |
| C33 rear | Positive stripe left | 103.750 | −94.080 |
| C34 rear | Positive stripe right | 46.030 | −104.650 |
| J4 rear | USB-A opens left | 108.500 | −94.800 |
| J5 rear | USB-A opens right | 41.500 | −101.800 |
| J105 rear | Card enters from left | 103.400 | −82.450 |
| J301 rear | Upper row at right, key to right, latches toward cells | 44.157107 | −31.550 |

On the rear, U1 (270°) has pin 1 at the upper left triangle, X 79.9875,
Y −111.950. U201 (225°) has A1 at the far right, X 52.979185, Y −56.850.
Check the actual preview and factory drawings before approval. Missing
3D models do not establish position or polarity.

## Process notes

1. Use `fab/pos.csv` and `fab/asm/fiducials.csv` in millimetres. X increases
   rightward and Y upward. Check nozzle pick points, reel orientation and
   pin 1. J301's datum is at the peg row. Keep that datum for the connector.
2. Plan the reflow sequence and tooling for the rear socket, USB ports
   and processor. Confirm paste release and local thickness with the
   assembler. D101's aperture area to wall area is 0.6604 for a 100 µm
   stencil, right at the [Indium guideline](https://www.indium.com/wp-content/uploads/2025/03/Powder-Choice-and-Stencil-Design-Guidelines-APPNOTE-97742-A4-R4-1.pdf#page=2).
   Check SPI volumes and consider a thinner local step if required.
   Review large anchors separately. The U303 artwork follows
   [TI's DSQ0010A example](https://www.ti.com/lit/ds/symlink/tps51206.pdf)
   with 87% exposed-pad coverage. TI uses 125 µm for that example.
   Check thermal pad wetting, voids, via filling and BGA joints by X-ray.
3. Use `secondary.csv` after reflow. Solder four shield tabs at J101,
   two each at J4 and J5 and two smaller ones at PWR_BUTTON1. The
   contacts of those four parts are already in the SMT file. USB-C's
   four coincident supply and ground apertures each print once. Inspect
   all 204 socket joints and both anchors before mating a module.
4. Limit TH901 lead protrusion to 0.50 mm above the front. Check
   the soldered ends against the [front pockets](../layout/battery-and-models.md#battery-circuit-and-release-limits).
   Fit J701, both empty holders, DS801 and insulated TH901 at BT1
   using an approved secondary process. The
   [holder drawing](https://datasheet.lcsc.com/datasheet/pdf/5f2599547507c2c2cd861970e69d32be.pdf)
   does not establish an oven profile. Check holder seating, posts,
   joint strength, polarity and sensor retention. Inspect and clean
   all 71 keyboard contacts before applying the dome sheet.
5. Complete the [board checks](../layout/README.md) on first articles.
   These files do not certify safety, radio performance, memory timing
   or fabrication capability.

[chip]: https://jlcpcb.com/partdetail/AllwinnerTech-T527M00X0DCH/C28310420
[sock]: https://jlcpcb.com/partdetail/TEConnectivity-20132971/C5379045
[socket]: https://datasheet.lcsc.com/datasheet/pdf/aa6722396ea05956a6c82daace9b328b.pdf?productCode=C5379045
