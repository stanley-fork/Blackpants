# The Blackhat
![](img/blackpants.jpg)

The Blackhat is a combination of the [Flipper Blackhat](https://github.com/o7-machinehum/flipper-blackhat) and the "Blackpants" (this repo). They combine to make a completely open source, handheld Linux computer.

## Integrated board D3-03

Open the [KiCad 10 project](ee/integrated/blackpants.kicad_pro) or the
[schematic PDF](ee/integrated/capture/review.pdf). The board uses an [Allwinner T527M00X0DCH](ee/integrated/T527/README.md),
a W395HDC001-A display, KeebDeck keyboard, a rear DDR3L SO-DIMM and
two individually fused 18650 holders sharing the AXP717C charger.
Keep the holders empty for bench testing. See the [cell and fuse limits](ee/integrated/capture/power.md#two-removable-cells).

* [Layout, electrical checks and bring-up](ee/integrated/README.md)
* [Blackhat enclosure in Onshape](https://cad.onshape.com/documents/6a1c0bed9d7b2185bd681ce7/w/bfe141fd2b901c9fb6331148/e/e46e1d66bc329892300ebf7a)
* [Enclosure STLs](mech/dual-18650/print/) and [M2 insert drawing](mech/dual-18650/print/M2-inserts.pdf)
* [Assembly options](ee/integrated/assembly/README.md) and [sourcing gaps](ee/integrated/assembly/stock-gaps.csv)

[R0.1](ee/integrated/out/R0.1/) contains the T527 quote files, schematic
and [board STEP](ee/integrated/out/R0.1/blackpants.step). Use this STEP for
board fit. The board shown in Onshape predates this revision.

**Engineering review only.** Qualify the panel, memory, PMIC programming,
cell circuitry and fabrication process before releasing a build.
