"""Cross-check procurement data against the dated D3-03 population."""

import unittest
from collections import Counter, defaultdict
from decimal import Decimal

from bill import HERE, read
from build import parts
from stencil import POST_REFLOW


def indexed(name):
    data = read(HERE / (name + ".csv"))
    result = {row["MPN"]: row for row in data}
    if len(data) != len(result):
        raise ValueError(f"Duplicate order code in {name}")
    return result


class Sourcing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bill = parts(read(HERE / "bom.csv"))
        cls.stock = indexed("jlc-stock")
        cls.units = indexed("sources")

    def test_purchasing_fields_and_populations(self):
        self.assertEqual(set(self.stock), set(self.units))
        self.assertEqual(set(self.stock), {r["MPN"] for r in self.bill.values()})
        code_map = {}
        by_part = defaultdict(lambda: {"Fit": set(), "DNP": set()})
        for ref, item in self.bill.items():
            mpn = item["MPN"]
            by_part[mpn][item["Population"]].add(ref)
            self.assertEqual(item["Manufacturer"], self.units[mpn]["Manufacturer"])
            code = item["LCSC"]
            self.assertEqual(code, self.units[mpn]["LCSC"], ref)
            self.assertEqual(code, self.stock[mpn]["LCSC"], ref)
            if code:
                self.assertRegex(code, r"^C[1-9]\d+$")
                self.assertEqual(code_map.setdefault(code, mpn), mpn)
        counts = Counter()
        for mpn, pop in by_part.items():
            row = self.stock[mpn]
            self.assertEqual((row["JLCPCB class"] == "External"), not row["LCSC"])
            for name, key in [("Fitted", "Fit"), ("DNP", "DNP")]:
                refs = pop[key]
                self.assertEqual(set(row[name + " references"].split()), refs)
                for src in (row, self.units[mpn]):
                    self.assertEqual(int(src[name + " per board"]), len(refs))
                counts[key] += len(refs)
        self.assertEqual(counts, {"Fit": 449, "DNP": 8})

    def test_no_conflated_ratings(self):
        by_group = {}
        for part in self.bill.values():
            key = part["Value"], part["Footprint"]
            self.assertEqual(by_group.setdefault(key, part["MPN"]), part["MPN"], key)
        for ref, code in {
            "C310": "C19702",
            "C342": "C1549",
            "C344": "C3855387",
            "L306": "C576528",
            "L307": "C576528",
            "C501": "C318563",
            "C553": "C318563",
            "C505": "C962136",
            "R501": "C25879",
            "R37": "C25744",
            "R38": "C25744",
            "R338": "C326602",
            "J801": "C262645",
            "J701": "C496551",
            "F1": "C178979",
            "F2": "C178979",
            "R901": "C17901",
            "R902": "C17901",
            "D913": "C2128",
            "D914": "C2128",
            "Q907": "C20917",
            "Q908": "C20917",
            "U924": "C92243",
            "U925": "C92243",
            "U1": "C88447",
            "U102": "C10425",
            "U922": "C2067172",
            "U923": "C554948",
            "R346": "C2144832",
            "R336": "C858575",
            "L302": "C7295738",
            "L501": "C55562686",
            "L502": "C48888308",
            "L503": "C48888308",
            "R109": "C11702",
            "R352": "C852883",
            "R334": "C2693059",
            "R335": "C852332",
            "J301": "C5379045",
            "U201": "C28310420",
            "U304": "C2066907",
            "U701": "C56665006",
            "J105": "C49260564",
            "C703": "C16780",
            "C708": "C52923",
            **{f"R{i}": "C473048" for i in (710, 711, 712, 713, 714, 721)},
        }.items():
            self.assertEqual(self.bill[ref]["LCSC"], code)
        self.assertIn("DS801", POST_REFLOW)
        self.assertEqual(self.bill["DS801"]["MPN"], "W395HDC001-A")
        self.assertEqual(
            {r for r, row in self.bill.items() if not row["LCSC"]}, {"DS801"}
        )

    def test_five_board_assembly(self):
        lines = Counter()
        cpl = read(HERE / "jlcpcb/2r/jlc-cpl.csv")
        side = {p["Designator"]: p["Layer"] for p in cpl}
        self.assertEqual(len(cpl), len(side))
        self.assertEqual(Counter(side.values()), {"top": 246, "bottom": 198})
        self.assertEqual(side["C502"], "bottom")
        self.assertEqual(side["C236"], "bottom")
        self.assertEqual(side["C237"], "bottom")
        for r in ("C213", "C218", "C219", "C227", "C246"):
            self.assertEqual(side[r], "top")
        self.assertEqual(side["U201"], "bottom")
        self.assertEqual(side["J301"], "bottom")
        cost = Decimal(0)
        shared = 0
        short = {}
        for mpn, row in self.stock.items():
            fitted = int(row["Fitted per board"])
            refs = set(row["Fitted references"].split())
            if not fitted:
                self.assertEqual(row["Process"], "DNP")
            elif refs <= POST_REFLOW:
                self.assertEqual(row["Process"], "After reflow")
            else:
                self.assertFalse(refs & POST_REFLOW, mpn)
                self.assertEqual(row["Process"], "JLC SMT")
                placement = Counter(side.pop(ref) for ref in refs)
                shared += len(placement) == 2
                minimum = int(row["Minimum per side"])
                loss = int(row["Loss per side"])
                required = 0
                for layer in ("Top", "Bottom"):
                    count = placement[layer.lower()]
                    self.assertEqual(count, int(row[layer + " per board"]), mpn)
                    charged = max(5 * count + loss, minimum) if count else 0
                    self.assertEqual(charged, int(row[layer + " billed for five"]), mpn)
                    required += charged
                self.assertEqual(required, int(row["Total billed for five"]), mpn)
                units = int(row["JLCPCB stock"])
                if units < required:
                    short[mpn] = required - units
                screen = "Zero" if units == 0 else "Short" if units < required else "Listed"
                self.assertEqual(row["Five-board screen"], screen, mpn)
                subtotal = required * Decimal(row["Tier USD with setup"])
                self.assertEqual(subtotal, Decimal(row["Lot USD with setup"]), mpn)
                cost += subtotal
                lines[row["JLCPCB class"]] += 1
        self.assertFalse(side)
        self.assertEqual(shared, 23)
        self.assertEqual(short, {})
        report = next(r for r in read(HERE / "price-review.csv") if r["Boards"] == "5")
        self.assertEqual(cost, Decimal(report["Updated lot USD with setup"]))
        self.assertEqual(lines, {"Basic": 30, "Preferred": 2, "Extended": 78})
        self.assertEqual(cost, Decimal("421.8230"))

    def test_current_prices(self):
        for item in self.stock.values():
            self.assertEqual(item["Review date"], "2026-12-30")
            if item["LCSC"]:
                self.assertTrue(item["JLCPCB listing"].endswith("/" + item["LCSC"]))
                self.assertGreaterEqual(int(item["JLCPCB stock"]), 0)
        for row in read(HERE / "price-review.csv"):
            n = int(row["Boards"])
            delta = Decimal(row["Previous USD per board"]) - Decimal(row["Updated USD per board"])
            self.assertEqual(delta, Decimal(row["Saving USD per board"]))
            self.assertEqual(n * delta, Decimal(row["Saving USD for lot"]))
            if n in (1, 5):
                field = "Unit USD at 1 board" if n == 1 else "Unit USD at 5 boards"
                cost = sum(
                    int(x["Fitted per board"]) * Decimal(x[field])
                    for x in self.stock.values() if x["Process"] == "JLC SMT"
                )
                self.assertEqual(cost, Decimal(row["Updated USD per board"]))
            delta = Decimal(row["Previous lot USD with setup"]) - Decimal(row["Updated lot USD with setup"])
            self.assertEqual(delta, Decimal(row["Saving USD with setup"]))

    def test_quoted_shortages_and_tiers(self):
        claimed = set()
        quoted = Counter()
        savings = Decimal(0)
        for row in read(HERE / "substitutions.csv"):
            if row["Batch"] != "R1.1 quote":
                continue
            # The full cost of shared codes includes their unchanged placements.
            codes = {row["From ID"], row["To ID"]} - {""}
            self.assertFalse(codes & claimed)
            claimed.update(codes)
            before = Decimal(row["Previous related codes USD with setup"])
            after = Decimal(row["Updated related codes USD with setup"])
            self.assertEqual(after - before, Decimal(row["Delta USD for five with setup"]))
            savings += before - after
            if row["Quoted shortage line units"]:
                self.assertGreaterEqual(int(row["Quoted shortage line units"]), 5 * int(row["Quantity"]))
                self.assertEqual(before, Decimal(row["Quoted shortage line USD"]))
                quoted[row["From ID"]] = before
        self.assertEqual(len(quoted), 16)
        self.assertEqual(sum(quoted.values()), Decimal("100.9405"))
        # Original R1.1 quote. Keep the historical savings separate.
        self.assertEqual(savings, Decimal("259.3729"))

    def test_review_exception_list(self):
        gaps = indexed("stock-gaps")
        needed = set()
        for mpn, part in self.stock.items():
            qty = int(part["Fitted per board"])
            self.assertEqual(int(part["Five boards"]), 5 * qty)
            if not qty:
                self.assertEqual(part["Five-board screen"], "DNP")
                continue
            vendor = self.units[mpn]
            if vendor["Finding"] == "Listed":
                self.assertIn(vendor["Distributor"], ("Mouser", "DigiKey", "LCSC"))
                self.assertGreaterEqual(int(vendor["Units shown"]), qty, mpn)
                self.assertTrue(vendor["Source"].startswith("https://"))
            else:
                self.assertFalse(vendor["Units shown"])
                self.assertTrue(vendor["Restriction"])
                needed.add(mpn)
            required = int(part["Total billed for five"] or 5 * qty)
            if (part["LCSC"] in {"C49260564", "C5379045", "C56665006"}
                    or not part["LCSC"] or int(part["JLCPCB stock"]) < required
                    or vendor["Restriction"].startswith("Indexed LCSC pages disagree")):
                needed.add(mpn)
        self.assertEqual(set(gaps), needed)
        for mpn, row in gaps.items():
            self.assertEqual(row["References"], self.stock[mpn]["Fitted references"])
            self.assertEqual(row["LCSC"], self.stock[mpn]["LCSC"])

    def test_processor_comparison(self):
        report = next(r for r in read(HERE / "price-review.csv") if r["Boards"] == "5")
        sides = {p["Designator"]: p["Layer"] for p in read(HERE / "jlcpcb/2r/jlc-cpl.csv")}
        savings = Decimal()
        refs = {"Previous": set(), "Updated": set()}
        codes = set()
        for row in read(HERE / "buy-comparison.csv"):
            code = row["LCSC"]
            self.assertNotIn(code, codes)
            codes.add(code)
            self.assertTrue(row["Source"].endswith("/" + code))
            for when in ("Previous", "Updated"):
                billed = 0
                for side in ("top", "bottom"):
                    group = row[when + " " + side].split()
                    if group:
                        billed += max(5 * len(group) + int(row["Loss per side"]),
                                      int(row["Minimum per side"]))
                    self.assertEqual(len(group), len(set(group)))
                    self.assertTrue(refs[when].isdisjoint(group))
                    refs[when].update(group)
                    if when == "Updated":
                        for ref in group:
                            self.assertEqual(sides[ref], side)
                            self.assertEqual(self.bill[ref]["LCSC"], code)
                            self.assertEqual(self.bill[ref]["MPN"], row["MPN"])
                self.assertEqual(int(row[when + " units"]), billed)
                self.assertEqual(Decimal(row[when + " unit USD"]) * billed,
                                 Decimal(row[when + " lot USD"]))
            if row["MPN"] in self.stock:
                part = self.stock[row["MPN"]]
                self.assertEqual(part["Total billed for five"], row["Updated units"])
                self.assertEqual(part["Lot USD with setup"], row["Updated lot USD"])
            delta = Decimal(row["Previous lot USD"]) - Decimal(row["Updated lot USD"])
            self.assertEqual(delta, Decimal(row["Saving USD for five"]))
            savings += delta
        # The old A523 was outside the catalogue cost. There are 30 new
        # fitted passives plus one newly priced processor.
        self.assertEqual(len(refs["Updated"]) - len(refs["Previous"]), 31)
        self.assertIn("U201", refs["Updated"])
        self.assertNotIn("U201", refs["Previous"])
        self.assertEqual(len(codes), 34)
        self.assertEqual(refs["Updated"], {
            r for r in sides if self.bill[r]["LCSC"] in codes
        })
        self.assertEqual(savings, Decimal(report["Saving USD with setup"]))
        self.assertEqual(savings, Decimal("-89.7416"))
        self.assertEqual(report["Updated short codes with setup"], "0")

    def test_substitution_costs(self):
        # The historical quote predates the single-charger schematic.
        # Its old references must stay out of both processor variants.
        retired = set()
        previous = {
            r: (row["MPN"], row["LCSC"])
            for row in read(HERE / "buy-comparison.csv")
            for side in ("Previous top", "Previous bottom") for r in row[side].split()
        }
        touched = set()
        saving = Decimal(0)
        saving_five = Decimal(0)
        updated = set()
        removed = set()
        for row in read(HERE / "substitutions.csv"):
            refs = row["References"].split()
            count = int(row["Quantity"])
            if row["To"] == "Removed":
                self.assertEqual(count, 0)
                self.assertEqual(row["To ID"], "")
                self.assertEqual(Decimal(row["New unit USD"]), 0)
                self.assertEqual(row["Batch"], "R1.1 quote")
                self.assertEqual(set(refs).intersection(self.bill), set())
                self.assertTrue(set(refs).isdisjoint(removed | touched))
                removed.update(refs)
            else:
                self.assertEqual(len(refs), count)
            for ref in refs:
                if row["To"] == "Removed":
                    continue
                self.assertNotIn(ref, removed)
                self.assertNotIn(ref, touched)
                touched.add(ref)
                if ref in previous:
                    self.assertEqual(previous[ref], (row["To"], row["To ID"]))
                elif ref not in self.bill:
                    retired.add(ref)
                else:
                    self.assertEqual(self.bill[ref]["MPN"], row["To"])
                    self.assertEqual(self.bill[ref]["LCSC"], row["To ID"])
            old_count = int(row["Previous quantity"])
            if set(refs) in ({"C501", "C553"}, {"R37", "R38", "R933"}):
                self.assertEqual(old_count, 1)
            elif set(refs) <= {"C925", "U923"}:
                self.assertEqual(old_count, 0)
                self.assertFalse(row["From ID"])
            else:
                self.assertEqual(old_count, len(refs))
            delta = (
                Decimal(row["New unit USD"]) * count
                - Decimal(row["Old unit USD"]) * old_count
            )
            self.assertEqual(delta, Decimal(row["Delta USD per board"]))
            if row["Batch"] == "R1.1 quote":
                if count:
                    updated.update(refs)
                saving -= delta
                saving_five -= Decimal(row["Delta USD at five boards"])
            else:
                self.assertEqual(row["Batch"], "Earlier selection")
        self.assertEqual(retired, set(
            "R942 R962 U919 C987 R948 R968 U910 U911 U912 R932 R943 R963 "
            "R954 R974 R933 R944 R964 R950 R970 R996 R997".split()
        ))
        self.assertEqual(len(updated), 53)
        self.assertEqual(removed, {"D501", "R505", "SW1", "D1"})
        self.assertEqual(len(touched), 91)
        for ref in ("C44", "C802"):
            self.assertIn(ref, touched)
            self.assertEqual(self.bill[ref]["LCSC"], "C50254")
            self.assertEqual(self.stock[self.bill[ref]["MPN"]]["JLCPCB class"], "Basic")
        self.assertEqual(saving, Decimal("56.8257"))
        self.assertEqual(saving_five, Decimal("265.3705"))


if __name__ == "__main__":
    unittest.main()
