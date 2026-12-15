"""Test the offline API, local asset policy, and job isolation without opening CAD."""

import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import TestCase
from unittest.mock import patch

import t30_engine as engine


def room():
    return {
        "walls": [{"start": [0, 0], "end": [6000, 0], "thickness": 200, "height": 3300}],
        "openings": [{"wall": 0, "kind": "door", "offset": 1200, "width": 900, "height": 2100}],
        "dimensions": True,
    }


class EngineTests(TestCase):
    def test_preview(self):
        a = engine.preview("architecture", room())
        self.assertEqual(a["counts"], dict(walls=1, openings=1, notes=0))
        self.assertIs(a["plan"]["dimensions"], True)
        self.assertEqual(a["plan"]["openings"][0]["point"], [1200, 0])
        b = engine.preview("structure", {"columns": [{"x": 0, "y": 0, "b": 500, "h": 600}]})
        self.assertEqual(b["counts"], dict(columns=1, beams=0, footings=0, slabs=0))

    def test_dimensions(self):
        with self.assertRaises(ValueError):
            engine.preview("architecture", dict(room(), dimensions="true"))

    def test_xy(self):
        self.assertEqual(engine.xy([1000, 0]), "1000,0")
        self.assertEqual(engine.xy([-4.001, 6000.0]), "-4.001,6000")

    def test_json_worker_without_site_packages(self):
        # An invalid spec must be rejected without loading any COM dependencies.
        proc = subprocess.run(
            [sys.executable, "-B", "-S", str(Path(engine.__file__))],
            input=json.dumps({"kind": "architecture", "spec": {}}),
            text=True,
            capture_output=True,
            check=True,
            timeout=10,
        )
        result = json.loads(proc.stdout)
        self.assertFalse(result["ok"])
        self.assertEqual(result["stage"], "预检")

    @patch.dict(os.environ, T30_OPENINGS="")
    @patch.object(engine, "active_application")
    def test_native_request_needs_local_asset_before_connection(self, connect):
        result = engine.worker({"kind": "architecture", "mode": "strict", "spec": room()})
        self.assertFalse(result["ok"])
        self.assertIn("T30_OPENINGS", result["error"])
        connect.assert_not_called()

    @patch.dict(os.environ, T30_OPENINGS="")
    def test_guides_without_template(self):
        j = engine.Job()
        with patch.object(engine, "active_application", side_effect=RuntimeError("offline")):
            with self.assertRaisesRegex(RuntimeError, "offline"):
                j.start("architecture", room(), "auto")
        self.assertIsNone(j.openings_path)
        self.assertIn("未开洞", j.notes[0])
        # Pretend the first wall was drawn. No door command or template should run.
        wall = SimpleNamespace(
            Handle="1",
            ObjectName="TDbWall",
            Layer="WALL",
            LeftWidth=100,
            RightWidth=100,
            Height=3300,
            Update=lambda: None,
        )
        with (
            patch.object(j, "create", return_value=wall) as create,
            patch.object(j, "save"),
            patch.object(j, "guard"),
            patch.object(engine, "typed", lambda e: e),
            patch("arch_details.render", return_value=[]) as render,
        ):
            j.arch()
        create.assert_called_once_with("TGWall", [[0, 0], [6000, 0]], "TDbWall")
        self.assertEqual(render.call_args.args[2], {0})
        self.assertEqual(j.natives[0]["holes"], 0)

    def test_template_search_and_overrides(self):
        with (
            TemporaryDirectory() as tmp,
            patch.dict(os.environ, T30_ROOT=tmp, T30_STRUCT_TEMPLATE="", T30_ARCH_TEMPLATE=""),
        ):
            root = Path(tmp).resolve()
            with self.assertRaises(ValueError):
                engine.template_for("architecture")
            template = root / "TAsdT30V2" / "sys24x64" / "acad.dwt"
            template.parent.mkdir(parents=True)
            template.touch()
            self.assertEqual(engine.template_for("structure"), template)
            selected = root / "chosen.dwt"
            selected.touch()
            os.environ["T30_STRUCT_TEMPLATE"] = str(selected)
            self.assertEqual(engine.template_for("structure"), selected)
            local = root / "example.dwg"
            local.touch()
            os.environ["T30_OPENINGS"] = str(local)
            self.assertEqual(engine.opening_template(room(), "strict"), local)
            self.assertIsNone(engine.opening_template(room(), "detail"))

    def test_only_untouched_generated_stages_deleted_after_success(self):
        with TemporaryDirectory() as tmp, patch.dict(os.environ, T30_OUTPUT=tmp):
            j = engine.Job()
            j.folder = j.owned_folder = engine.output_root() / "test_123abcd"
            j.folder.mkdir()
            j.path = j.folder / "final.dwg"
            j.path.write_bytes(b"final")
            clean, edited, locked, external = [
                j.folder / f"{name}_123abcd.dwg" for name in ("起始", "墙体", "柱网", "other")
            ]
            for path in (clean, edited, locked, external):
                path.write_bytes(b"sample")
                j.remember_stage(path)
            edited.write_bytes(b"edited")
            locked.with_suffix(".dwl2").touch()
            success = {"ok": True, "file": str(j.path), "reopened": str(j.path)}
            j.clean_stages(success)
            self.assertTrue(clean.exists())
            j.record("核验.json", success)
            j.clean_stages(dict(success, ok=False))
            self.assertTrue(clean.exists())
            j.clean_stages(success)
            self.assertFalse(clean.exists())
            self.assertTrue(all(p.exists() for p in (edited, locked, external, j.path)))
