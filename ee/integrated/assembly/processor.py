"""D3-03 U201 and J301 grid and aperture checks on the exported X2 artwork.

All positions are integer nanometres in the plot coordinate system.
The board template has U201 on the rear at -45 degrees in KiCad CSV.
"""

import csv
import math
from pathlib import Path
import re

from shapely import Point, STRtree
from stencil import require

PINOUT = Path(__file__).resolve().parents[1] / "T527" / "pinout.csv"
COPPER = "Copper,L8,Bot"
MASK = "Soldermask,Bot"
PASTE = "Paste,Bot"
SIZES = {COPPER: 0.240, MASK: 0.240, PASTE: 0.270}
LETTERS = "ABCDEFGHJKLMNPRTUVWY"
ROWS = list(LETTERS) + ["A" + s for s in LETTERS[:13]]


def ball_positions():
    """Use the T527 library's populated subset of the 33 × 33 grid."""
    result = {}
    with PINOUT.open() as stream:
        for row in csv.DictReader(stream):
            pin = row["ball"]
            m = re.fullmatch(r"([A-Z]+)([1-9]|[12]\d|3[0-3])", pin)
            require(m and m[1] in ROWS and pin not in result, f"Invalid ball {pin}")
            i, j = ROWS.index(m[1]), int(m[2]) - 1
            result[pin] = (
                row["name"] + "_" + pin,
                (
                    round(64_292_893 + 500_000 * (i + j - 32) / math.sqrt(2)),
                    round(-56_850_000 + 500_000 * (i - j) / math.sqrt(2)),
                ),
            )
    require(len(result) == 664, "Expected 664 T527 balls")
    return result


def inspect(source, layer, balls):
    """Verify the dedicated U201 flash group in a KiCad 10 X2 plot."""
    header, sep, body = source.partition("G04 APERTURE END LIST*")
    polarity = "Negative" if layer == MASK else "Positive"
    required = (
        "%FSLAX46Y46*%",
        "%MOMM*%",
        "%TF.SameCoordinates,Original*%",
        "%TF.FileFunction," + layer + "*%",
        "%TF.FilePolarity," + polarity + "*%",
    )
    require(
        sep
        and all(header.splitlines().count(text) == 1 for text in required)
        and not re.search(r"%(?:LPC|LR|LS|LM|OF|SR|IP|MI|SF|AS|IR|AB|MOIN)", source),
        f"Check U201 units, polarity and transforms on {layer}",
    )
    kind = "%TO.P,U201," if layer == COPPER else "%TO.C,U201*%"
    require(
        body.count(kind) == (664 if layer == COPPER else 1),
        f"U201 attributes on {layer}",
    )
    prefix, _, section = body.partition(kind)
    section, sep, _ = (kind + section).partition("%TD*%")
    tool = re.fullmatch(r"D(\d+)\*", prefix.rstrip().splitlines()[-1])
    require(sep and tool, f"U201 aperture selection on {layer}")
    defs = re.findall(r"%ADD" + tool[1] + r"([^\d][^*]*)\*%", header)
    require(defs == [f"C,{SIZES[layer]:.6f}"], f"U201 diameter on {layer}")
    actual = set()
    pending = None
    for line in section.splitlines():
        if layer == COPPER:
            if m := re.fullmatch(r"%TO\.P,U201,(\w+),([^*]+)\*%", line):
                require(pending is None and m[1] in balls, "Unexpected U201 pin")
                name, pending = balls[m[1]]
                require(m[2] == name, f"U201.{m[1]} signal name")
                continue
            if line.startswith("%TO.N,") and line.endswith("*%"):
                continue
        elif line == kind:
            continue
        m = re.fullmatch(r"X(\d+)Y(-\d+)D03\*", line)
        require(m, f"Check U201 flash on {layer}")
        pt = (int(m[1]), int(m[2]))
        require(pt not in actual, f"Duplicated U201 flash on {layer}")
        if layer == COPPER:
            require(pt == pending, "U201 ball location or orientation")
            pending = None
        actual.add(pt)
    require(actual == {pt for _, pt in balls.values()}, f"U201 grid on {layer}")


def inspect_socket(source, layer):
    """Check TE 2013297, sheet 3, in the assembled rear-side orientation."""
    header, _, body = source.partition("G04 APERTURE END LIST*")
    tag = "%TO.P,J301," if layer == COPPER else "%TO.C,J301*%"
    before, found, raw = body.partition(tag)
    require(found and body.count(tag) == (205 if layer == COPPER else 1),
            f"J301 attributes on {layer}")
    group, end, _ = (tag + raw).partition("%TD*%")
    require(end, "Missing J301 attribute terminator")
    tools = dict(re.findall(r"%ADD(\d+)([RC],[^*]*)\*%", header))
    # The two contact rows are 8.2 mm apart. The key follows pins 71 and 72.
    contact = "R,0.350000X2.000000"
    anchor = "R,4.700000X6.800000"
    targets = {
        (44_157_107 + 300_000 * (i - 1) + (2_400_000 if i > 72 else 0),
         -31_550_000 if i % 2 else -39_750_000): (contact, str(i))
        for i in range(1, 205)
    }
    for x in (38_457_107, 113_157_107):
        targets[x, -46_950_000] = (anchor, "")
    if layer == MASK:
        targets[42_407_107, -35_650_000] = ("C,1.600000", "")
        targets[109_207_107, -35_650_000] = ("C,1.100000", "")
    tool = pin = None
    for line in [before.rstrip().splitlines()[-1], *group.splitlines()]:
        if m := re.fullmatch(r"D(\d+)\*", line):
            tool = tools.get(m[1])
        elif layer == COPPER and line.startswith(tag):
            pin = line[len(tag):].split(",")[0].removesuffix("*%")
        elif line == tag or line.startswith("%TO.N,"):
            continue
        else:
            m = re.fullmatch(r"X(\d+)Y(-\d+)D03\*", line)
            require(m, f"Unexpected J301 command on {layer}")
            x, y = int(m[1]), int(m[2])
            # Some nm coordinates on a flipped footprint truncate by 1 nm.
            point = next((pt for pt in targets
                          if abs(pt[0] - x) <= 1 and abs(pt[1] - y) <= 1), None)
            require(point is not None, f"J301 flash location on {layer}")
            size, number = targets.pop(point)
            require(size == tool, f"J301 aperture on {layer}")
            if layer == COPPER:
                require(pin == number, f"J301 contact number at {point}")
    require(not targets, f"Missing J301 contacts on {layer}")



def check(copper, mask, paste, drills):
    balls = ball_positions()
    for layer, text in ((COPPER, copper), (MASK, mask), (PASTE, paste)):
        inspect(text, layer, balls)
        inspect_socket(text, layer)
    for x, diameter in [(42.407, 1.6), (109.207, 1.1)]:
        near = [
            (plated, slot, size) for cut, plated, slot, size in drills
            if cut.centroid.distance(Point(x, -35.65)) < 0.001
        ]
        require(near == [(False, False, diameter)], f"J301 locating hole at {x}")
    holes = STRtree([entry[0] for entry in drills])

    def clearance(item):
        tag, (_, (x, y)) = item
        centre = Point(x / 1e6, y / 1e6)
        gap = centre.distance(holes.geometries[holes.nearest(centre)]) - SIZES[MASK] / 2
        return gap, tag

    gap, pin = min(map(clearance, balls.items()))
    # Flag a regression from the nominal D3-03 plots. No registration error here.
    require(gap >= 0.100, f"U201.{pin} drill to mask clearance changed")
    return {
        "balls": len(balls),
        "land_mm": SIZES[COPPER],
        "opening_mm": SIZES[MASK],
        "paste_mm": SIZES[PASTE],
        "closest_drill_ball": pin,
        "min_drill_to_opening_mm": round(gap, 5),
    }
