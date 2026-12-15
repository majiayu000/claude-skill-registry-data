"""Exercise the two offline CLI commands from outside the skill directory."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CLI = Path(__file__).resolve().with_name("t30.py")
WALL = {"start": [0, 0], "end": [6000, 0], "thickness": 200, "height": 3300}
COLUMN = {"x": 0, "y": 0, "b": 500, "h": 700, "tag": "柱一"}


class OfflineCLI(unittest.TestCase):
    def invoke(self, data=None, expected=0):
        with tempfile.TemporaryDirectory() as tmp:
            args = ["schema"]
            if data is not None:
                path = Path(tmp) / "平面图.json"
                raw = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
                path.write_text(raw, encoding="utf-8-sig")
                args = ["preview", path.name]
            result = subprocess.run(
                [sys.executable, "-I", "-B", "-X", "utf8", str(CLI), *args],
                cwd=tmp,
                capture_output=True,
                encoding="utf-8",
                timeout=20,
            )
            self.assertEqual(result.returncode, expected, result.stderr or result.stdout)
            return json.loads(result.stdout)

    def test_published_examples_are_usable(self):
        examples = self.invoke()
        for kind in ("architecture", "structure"):
            with self.subTest(kind=kind):
                result = self.invoke(examples[kind])
                self.assertTrue(result["ok"])
                self.assertEqual(result["mode"], kind)
                self.assertEqual(result["tool"], "t30_draw_" + kind)
                self.assertGreater(sum(result["counts"].values()), 0)

    def test_raw_and_wrapped_plans(self):
        arch = self.invoke({"walls": [WALL]})
        self.assertEqual(arch["plan"]["walls"][0]["length"], 6000)
        struct = self.invoke(
            {"spec": {"columns": [COLUMN]}, "mode": "strict", "discipline": "structure"}
        )
        self.assertEqual(struct["mode_argument"], "strict")
        self.assertEqual(struct["plan"]["columns"][0]["tag"], "柱一")

    def test_mixed_preview_keeps_disciplines_separate(self):
        result = self.invoke({"walls": [WALL], "columns": [COLUMN]})
        self.assertTrue(result["ok"])
        self.assertEqual(result["mode"], "mixed")
        self.assertCountEqual(
            [(item["tool"], item["spec_fields"]) for item in result["proposals"]],
            [("t30_draw_architecture", ["walls"]), ("t30_draw_structure", ["columns"])],
        )

    def test_validation_errors_are_machine_readable(self):
        arch = {"walls": [WALL]}
        door = {"wall": 0, "offset": 100, "kind": "door", "width": 900, "height": 2100}
        diagonal = {"start": [0, 0], "end": [3000, 4000], "b": 250, "h": 500}
        cases = {
            "malformed JSON": '{"walls":',
            "unknown option": {"spec": arch, "extra": 1},
            "unknown mode": {"spec": arch, "mode": "mistyped"},
            "wrong discipline": {"spec": arch, "discipline": "structure"},
            "door outside wall": {**arch, "openings": [door]},
            "strict diagonal": {"spec": {"beams": [diagonal]}, "mode": "strict"},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                result = self.invoke(data, expected=1)
                self.assertIs(result["ok"], False)
                self.assertTrue(result["error"])
