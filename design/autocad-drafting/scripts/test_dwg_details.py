import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import dwg_details as detail
from transform import prepare


class Named(dict):
    def Item(self, name):
        return self[name]

    def Add(self, name):
        assert name not in self
        self[name] = SimpleNamespace()
        return self[name]


class Model(list):
    def __getattr__(self, method):
        kind = {
            "AddText": "AcDbText",
            "AddLine": "AcDbLine",
            "AddLightWeightPolyline": "AcDbPolyline",
            "AddDimAligned": "AcDbAlignedDimension",
        }[method]

        def add(*args):
            e = SimpleNamespace(Handle=f"{len(self) + 1:X}", ObjectName=kind, args=args)
            self.append(e)
            return e

        return add


@patch.object(detail, "_array", tuple)
class TestEditableDetails(unittest.TestCase):
    def setUp(self):
        self.d = SimpleNamespace(ModelSpace=Model(), Layers=Named(), TextStyles=Named())
        self.plan = prepare(
            dict(
                columns=[
                    dict(x=x, y=y, b=400, h=400)
                    for x, y in [(0, 0), (6000, 0), (0, 4200), (6000, 4200)]
                ],
                beams=[dict(start=[0, 0], end=[6000, 0], b=250, h=500, tag="KL1")],
                slabs=[dict(x=3000, y=2100, b=6000, h=4200, t=130)],
                footings=[dict(x=0, y=0, b=1500, h=1600, tag="DJ1")],
            )
        )

    def test_native_skip_and_geometry(self):
        result = detail.render(self.d, self.plan, {0, 2}, {0})
        self.assertEqual(len(result), len(self.d.ModelSpace))
        self.assertEqual(len({e["handle"] for e in result}), len(result))
        self.assertFalse(any(e["role"] == "edge" for e in result))
        self.assertEqual(
            [e["index"] for e in result if e["kind"] == "columns" and e["role"] == "outline"],
            [1, 3],
        )
        self.assertEqual(sum(e["role"] == "dimension" for e in result), 2)
        labels = [e["text"] for e in result if e["role"] == "label"]
        self.assertEqual(len(labels), 7)
        self.assertIn("KL1  250×500", labels)
        self.assertIn("B1  6000×4200  厚130", labels)
        for e, record in zip(self.d.ModelSpace, result):
            self.assertEqual(e.Layer, record["layer"])
            if e.ObjectName == "AcDbPolyline":
                self.assertTrue(e.Closed)
                self.assertEqual(len(e.args[0]), 8)
        json.dumps(result, allow_nan=False)

    def test_standard_edges_and_existing_resources(self):
        self.d.Layers.Add("T30P-梁-轮廓").color = 45
        self.d.TextStyles.Add("T30P-GB").fontFile = "existing.shx"
        result = detail.render(self.d, self.plan, set(), set())
        lines = [e for e in result if e["role"] == "edge"]
        self.assertEqual(len(lines), 2)
        self.assertEqual(lines[0]["start"], [200, 125])
        self.assertEqual(lines[0]["end"], [5800, 125])
        self.assertEqual(self.d.Layers["T30P-梁-轮廓"].color, 45)
        self.assertEqual(self.d.TextStyles["T30P-GB"].fontFile, "existing.shx")

    def test_invalid_indices_have_no_side_effects(self):
        with self.assertRaises(ValueError):
            detail.render(self.d, self.plan, {4}, set())
        self.assertFalse(self.d.ModelSpace or self.d.Layers or self.d.TextStyles)


if __name__ == "__main__":
    unittest.main()
