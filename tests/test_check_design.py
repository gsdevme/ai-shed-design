"""Tests for scripts/check_design.py."""

import copy
import importlib.util
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("check_design", ROOT / "scripts/check_design.py")
check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check)


class CheckDesignTest(unittest.TestCase):
    def setUp(self):
        text = (ROOT / "design/parameters.toml").read_text(encoding="utf-8")
        self.p = copy.deepcopy(tomllib.loads(text))

    def problems(self):
        return check.check_limits(self.p, check.derive(self.p))

    def test_repository_is_consistent(self):
        self.assertEqual(check.main(["check_design.py"]), 0)

    def test_geometry_of_a_flat_roof(self):
        """With no fall, every height is the plain sum of the layers."""
        self.p["walls"]["rear_height"] = self.p["walls"]["front_height"] = 2000
        d = check.derive(self.p)
        self.assertEqual(d["pitch"], 0)
        for key in ("rear_tip", "zone_height", "eaves", "overall"):
            self.assertAlmostEqual(d[key], 268 + 2000 + 120)
        self.assertAlmostEqual(d["rafter"], 2000)

    def test_too_close_to_boundary_breaks_the_height_limit(self):
        self.p["site"]["rear_boundary"] = 200
        self.assertIn("boundary zone", self.problems()[0])

    def test_limit_does_not_apply_beyond_the_shed(self):
        """A shed wholly inside the zone is judged at its own highest point."""
        self.p["limits"]["boundary_zone"] = 10000
        d = check.derive(self.p)
        self.assertAlmostEqual(d["zone_height"], d["overall"])

    def test_door_must_fit(self):
        self.p["door"]["trimmer_length"] = 1900
        self.assertEqual(self.problems(), ["the door leaf does not fit its opening"])

    def test_rear_wall_layers_must_clear_the_rafters(self):
        """Sheathing level with the rear plate would hold the rafters up."""
        self.p["walls"]["rear_osb_top"] = self.p["walls"]["rear_height"]
        self.assertEqual(self.problems(), ["the rear wall osb hits the rafters"])

    def test_front_wall_layers_must_clear_the_rafters(self):
        self.p["walls"]["front_layers_top"] = self.p["walls"]["front_height"]
        self.assertEqual(self.problems(), ["the front wall layers hit the rafters"])

    def test_eaves_blocks_must_leave_a_gap(self):
        self.p["timber"]["rafter_depth"] = 80
        self.assertIn(
            "the eaves blocks leave no ventilation gap under the roof deck", self.problems()
        )

    def test_changed_dimension_makes_documents_stale(self):
        self.p["walls"]["front_height"] = 2250
        claims = check.document_claims(self.p, check.derive(self.p))
        stale = {problem.split(":")[0] for problem in check.check_documents(ROOT, claims)}
        self.assertLessEqual(
            {"00-overview.md", "01-planning-regulations.md", "03-structural-design.md",
             "04-materials-and-costings.md", "05-build-guide.md"},
            stale,
        )

    def test_costing_errors_are_reported(self):
        table = (
            "| Product | Qty | Unit | Total |\n|---|---|---|---|\n"
            "| Joist | 2 | £7.03 | {row} |\n| **Subtotal ex. VAT** | | | **{sub}** |\n"
            "| **VAT (20%)** | | | **£2.81** |\n| **TOTAL inc. VAT** | | | **{total}** |\n"
        )
        good = {"row": "£14.06", "sub": "£14.06", "total": "£16.87"}
        self.assertEqual(check.check_costings(table.format(**good)), [])
        for key, line in (("row", ":3:"), ("sub", ":4:"), ("total", ":6:")):
            found = check.check_costings(table.format(**{**good, key: "£99.00"}))
            self.assertTrue(any(line in problem for problem in found), (key, found))


if __name__ == "__main__":
    unittest.main()
