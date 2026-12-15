from copy import deepcopy
import math
import unittest

from archplan import prepare_arch


def wall(a=(0, 0), b=(6000, 0)):
    return dict(start=list(a), end=list(b), thickness=200, height=3000)


def door(**kwargs):
    return dict(dict(wall=0, offset=2000, kind="door", width=900, height=2100), **kwargs)


def note(text="会议室 23.20㎡"):
    return dict(point=[1000, 2000], text=text, height=180)


class TestArchitecturalPlan(unittest.TestCase):
    def test_room(self):
        spec = dict(
            walls=[wall(), wall((6000, 0), (6000, 4000))],
            openings=[door(), door(wall=1, kind="window", width=1500, height=1500, sill=900)],
            notes=[note()],
        )
        before = deepcopy(spec)
        result = prepare_arch(spec)
        self.assertEqual(result["walls"][1]["length"], 4000)
        self.assertEqual(result["openings"][0]["sill"], 0)
        self.assertEqual(result["openings"][0]["point"], [2000, 0])
        self.assertEqual(result["openings"][1]["point"], [6000, 2000])
        self.assertEqual(result["notes"][0], note())
        self.assertEqual(spec, before)

    def test_direction_and_rounding(self):
        for end, expected in [((-5000, 2), [-1000, 2]), ((1000, -5000), [1000, -1998])]:
            plan = prepare_arch(dict(walls=[wall((1000.0001, 2), end)], openings=[door()]))
            self.assertEqual(plan["openings"][0]["point"], expected)
        self.assertEqual(prepare_arch(dict(walls=[wall()]))["notes"], [])
        self.assertEqual(
            prepare_arch(dict(walls=[wall(b=(1234.5678, 0))]))["walls"][0]["length"], 1234.568
        )

    def test_walls_and_junctions(self):
        for other in [
            wall(),
            wall((6000, 0), (0, 0)),
            wall((5000, 0), (9000, 0)),
            wall((3000, 185), (9000, 185)),
            wall((0, 0), (1, 2)),
            wall(b=(0.1, 0)),
            wall((0, 1e7), (3000, 1e7)),
        ]:
            with self.subTest(other=other), self.assertRaises(ValueError):
                prepare_arch(dict(walls=[wall(), other]))
        for x in (2000, 2500):
            walls = [wall(), wall((x, 0), (x, 3000))]
            self.assertEqual(len(prepare_arch(dict(walls=walls))["walls"]), 2)
            with self.assertRaises(ValueError):
                prepare_arch(dict(walls=walls, openings=[door()]))
        plan = prepare_arch(
            dict(walls=[wall(), wall((6000, 0), (12000, 0))], openings=[door(), door(offset=2900)])
        )
        self.assertEqual(len(plan["openings"]), 2)

    def test_openings(self):
        for invalid in [
            door(wall=1),
            door(wall=-1),
            door(wall=False),
            door(wall=0.0),
            door(kind="window"),
            door(kind="window", sill=901),
            door(sill=1),
            door(kind="window", sill=-1),
            door(kind="unknown"),
            door(w=900),
            door(offset=449),
            door(offset=5551),
            door(height=3001),
            door(width=0),
        ]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                prepare_arch(dict(walls=[wall()], openings=[invalid]))
        with self.assertRaises(ValueError):
            prepare_arch(dict(walls=[wall()], openings=[door(), door(offset=2899.999)]))

    def test_input_validation(self):
        for spec in [
            None,
            {},
            {"walls": []},
            {"walls": "123"},
            dict(walls=[wall()], invalid=[]),
            dict(walls=[dict(wall(), length=6000)]),
            dict(walls=[wall()] * 1001),
            dict(walls=[dict(wall(), start=[1])]),
            dict(walls=[wall()], notes=[dict(note(), extra=1)]),
            dict(walls=[wall()], openings=[{"wall": 0}]),
        ]:
            with self.assertRaises(ValueError):
                prepare_arch(spec)
        for x in [False, True, None, "123", math.inf, -math.inf, math.nan, 1e7 + 1, -(10**500)]:
            for spec in (
                dict(walls=[wall((x, 0))]),
                dict(walls=[wall()], openings=[door(width=x)]),
            ):
                with self.assertRaises(ValueError):
                    prepare_arch(spec)
        for text in ["", "  ", "x\n_QSAVE", "M1;Q", "%%u", "A" * 81, "测试\u202e", "A\\P", 30]:
            with self.assertRaises(ValueError):
                prepare_arch(dict(walls=[wall()], notes=[note(text)]))


if __name__ == "__main__":
    unittest.main()
