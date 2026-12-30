Blackpants R0.1   |   D3-03 integrated board   |   2R engineering quote

PRODUCTION HOLD. The design has not been powered or trained on hardware.
Use fab/gerbers.zip, fab/bom.csv and fab/pos.csv together. The BOM and
CPL cover 444 SMT placements on two sides. blackpants_R0.1.zip also includes
the assembly notes. Check part matches, rotations, pin 1 and nozzle
offsets in the placement preview. Refer to the matching PDF and STEP.

Upload pos.csv as supplied. Do not apply another rotation or mirror.
Angles are for the JLC library, counterclockwise on the mounting face.
X/Y stay in the unmirrored board frame. J101, J801, PWR_BUTTON1 and
D15-D22 use the supplier origins. J801 pin 1 is lower left on the front.
View the rear with the socket at the top. U1 is 270 degrees, pin 1 at
the upper left triangle. U201 is 225 degrees, A1 at the right vertex
(X 52.979185, Y -56.850000 mm). U201 is T527M00X0DCH, C28310420.

Confirm the following eight placements on the factory drawing. Their
exact JLC zero orientations could not be checked against library pads.
Front U701 pin 1 upper left. Rear U501 pin 1 lower right. C33 positive
stripe left, C34 positive stripe right. J4 and J105 open left, J5 right.
J301 pin 1 is in the upper row at the right, key toward the right and
latches toward the batteries. J301 is the 8 mm TE 2013297-1 (C5379045).
Confirm that the shop can reflow all 204 contacts and both anchors.
Use the peg row origin. Check J105 DM3AT-SF-PEJM5(21) lot drawings,
card entry and switch closure at pins 9 and 10. U304 uses TPS389001DSET.
Use only the single-antenna FCS960KAAMD for U701. Fit 10 k pull-ups at
R710-R714 and R721, 47 uF at C703 and 1 uF at C708. Verify the module
lands, enable and supply timing, drivers and firmware. See the sourcing
table in assembly/README.md. Stock was checked without reserving parts.

Obtain both X-Powers factory profiles for this circuit. Verify AXP323
pin 14 is EN and RTCLDO is always on at 1.8 V. Confirm dual-phase
operation and startup with separate coils feeding the same CPU-B rail.
Keep U502 ALDO1 (eFuse programming) off. Require panel outputs off at
power-up. Confirm reset timing and all supplies at the loads. Read
capture/power.md and the PMIC notes in fab/asm/assembly_notes.csv.

Leave R213 open and fit R215. For this 2R build, fit L306/L307 (6.2 nH)
and L304/L305 (7.5 nH). C342 is 18 pF C0G. C344 is 10 nF C0G. Qualify
clock, contact currents, VTT and training. An 8 GB 2Rx8 PC3L-12800S with
4 Gbit x8 devices is the target. The 32-bit bus can address up to 4 GiB
of it. Use a 4 GB 1Rx8 test stick first. Check SPD and loader settings.

Use fab/asm/secondary.csv for the remaining joints and post-reflow work.
Source DS801 and TH901 separately. Install RAM with the rear cover off.
Seat the screen plate at H6 and H7. With power disconnected pass the
W395HDC001-A flex through the right slot, lock J801 and roll the panel
into its seat. No adhesive. Check pin order and contact face before
powering. Confirm glass clearance before tightening the two M2 x 12
screws at the top and two M2 x 8 below the keyboard.

Keep both holders empty. Use isolated current-limited source/sink
emulators with independent returns. The first bay can energize the
second bay's MOSFET before contact. Reversal can exceed its rating
before either 2.5 A fuse opens. R901/R902 still connect the tabs
through 200 ohms with a fuse open. U501 can charge before boot on USB
attach. Secure insulated TH901 at BT1. BT2 has no separate sensor.
Cell use requires a qualified solution to the insertion and fault risks.

90 x 153 mm, eight layers, nominal 1.60 mm, ENIG, controlled impedance.
Quote JLC081611-1080G with 1 oz copper on all eight layers.
Impedance model copper thicknesses are 40.64 um on L1/L8 and 30.48 um on L2-L7.
Confirm final stack, plating, 0.35/0.15 mm through vias, 0.0762 mm
escapes and finished 1.10 x 0.40 mm plated switch slots (+0.10/-0.00).
Obtain a minimum via barrel thickness and quote a 25 um option. Check
impedance, rail losses and current sharing against actual dimensions.
Minimum nominal via-drill clearance to unrelated copper is 0.200 mm.

Review the rear BGA on the return plots before tooling. U201 has
664 circular 0.240 mm copper lands and matching mask openings. Minimum
nominal mask-to-other-net gap there is 0.09175 mm. Retain the 0.270 mm
paste circles on 0.100 mm foil. Check paste transfer and X-ray the BGA
and rear thermal joints. Require epoxy filling, leveling and copper caps
on the vias, including 21 thermal holes and 6 under screen plate feet.
Match layout/thermal-vias.csv and layout/support-vias.csv. Four U901
thermal holes are pad drills. Keep locating holes and component holes
open, including the 1.60 mm socket NPTH under a plate foot.
