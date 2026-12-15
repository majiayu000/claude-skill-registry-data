import math
import unittest

from transform import prepare


def col(x=0, y=0):
    return dict(x=x, y=y, b=400, h=500)


def beam(start=(0, 0), end=(6000, 0), b=200):
    return dict(start=list(start), end=list(end), b=b, h=450)


class TestPlan(unittest.TestCase):
    def test_horizontal_and_rectangles(self):
        spec = dict(
            columns=[col(), col(6000)],
            beams=[beam()],
            slabs=[dict(x=3000, y=0, b=6000, h=4000, t=120)],
            footings=[dict(x=0, y=0, b=1200, h=1400, tag="DJ-1")],
        )
        out = prepare(spec)
        line = out["beams"][0]
        self.assertEqual(line["edges"], [[[200, 100], [5800, 100]], [[200, -100], [5800, -100]]])
        self.assertEqual(line["label_pos"], [3000, 250])
        self.assertEqual(out["footings"][0]["polygon"][0], [-600, -700])
        self.assertIsInstance(out["slabs"][0]["t"], float)
        self.assertEqual(out["warnings"], [])
        self.assertNotIn("edges", spec["beams"][0])

    def test_skew_beam_both_sides_land_on_faces(self):
        out = prepare(dict(columns=[col(), col(4000, 4000)], beams=[beam(end=(4000, 4000))]))
        line = out["beams"][0]
        self.assertAlmostEqual(line["angle"], math.pi / 4)
        for edge in line["edges"]:
            for point, centre in zip(edge, (0, 4000)):
                x, y = (abs(n - centre) for n in point)
                self.assertAlmostEqual(max(x / 200, y / 250), 1)
                self.assertAlmostEqual(abs(x - y) / math.sqrt(2), 100)

    def test_free_and_reversed_ends(self):
        result = prepare(dict(columns=[col()], beams=[beam(start=(0, 4000), end=(0, 0))]))
        line = result["beams"][0]
        self.assertEqual(line["clipped_start"], [0, 4000])
        self.assertEqual(line["clipped_end"], [0, 250])
        self.assertAlmostEqual(line["angle"], math.pi / 2)
        self.assertEqual(len(result["warnings"]), 1)
        self.assertEqual(len(prepare({"beams": [beam()]})["warnings"]), 2)

    def test_bad_connections(self):
        for spec in [
            dict(columns=[col(), col(100)]),
            dict(columns=[col()], beams=[beam(end=(100, 0))]),
            dict(columns=[col()], beams=[beam(b=600)]),
            dict(columns=[col(3000)], beams=[beam()]),
            dict(columns=[col(), col(400)], beams=[beam(end=(400, 0))]),
            dict(beams=[beam(), beam((6000, 0), (0, 0))]),
            dict(beams=[beam(end=(0, 0))]),
        ]:
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                prepare(spec)

    def test_invalid_input(self):
        for spec in [
            {},
            {"test": []},
            dict(columns=[col()] * 1001),
            dict(columns=[dict(col(), extra="x")]),
            dict(slabs=[col()]),
            dict(slabs=[dict(col(), t=0)]),
            dict(footings=[col(), col()]),
            dict(columns=[dict(col(), b=70_000)]),
            *[dict(columns=[col(v)]) for v in (True, math.nan, math.inf, -math.inf, 10**500, "1")],
            *[dict(beams=[dict(beam(), tag=t)]) for t in ("x\n_QSAVE", "x;z", "%%u", "Z" * 49)],
        ]:
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                prepare(spec)


if __name__ == "__main__":
    unittest.main()
