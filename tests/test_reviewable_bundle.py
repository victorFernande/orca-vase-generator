"""Executable UI must be visible to reviewers, with identical Unicode contents."""
import ast
import importlib.util
import tempfile
from unittest.mock import patch
from email import message_from_bytes
from pathlib import Path
import tomllib
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class TestReviewableBundle(unittest.TestCase):
    def test_build_keeps_historical_release_wheels(self):
        spec = importlib.util.spec_from_file_location("vase_build", ROOT / "scripts/build_and_install.py")
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        with tempfile.TemporaryDirectory() as directory, patch.object(builder, "DIST_DIR", Path(directory)):
            old = Path(directory) / "orca_vase_generator-1.3.5-py3-none-any.whl"
            old.write_bytes(b"released")
            builder.build_wheel()
            self.assertTrue(old.exists(), "building a candidate removed the previous release")
            self.assertEqual(old.read_bytes(), b"released")

    def test_wheel_declares_a_valid_distribution_and_the_original_import(self):
        project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf8"))["project"]
        path = ROOT / "dist" / f"orca_vase_generator-{project['version']}-py3-none-any.whl"
        with zipfile.ZipFile(path) as archive:
            meta = message_from_bytes(archive.read(f"orca_vase_generator-{project['version']}.dist-info/METADATA"))
        self.assertEqual(meta["Name"], "orca-vase-generator")
        self.assertEqual(meta["Import-Name"], "vase_studio")

    def test_standalone_keeps_the_executable_document_visible_and_identical(self):
        name = "_STUDIO_UI_HTML_TEMPLATE"
        source = ast.parse((ROOT / "src/vase_studio/studio_ui.py").read_text(encoding="utf8"))
        original = next(node.value.value for node in source.body if isinstance(node, ast.Assign)
                        and any(isinstance(target, ast.Name) and target.id == name for target in node.targets))
        for filename in ("orca_vase_generator.py", "orca_vase_generator_any.py"):
            with self.subTest(filename=filename):
                payload = (ROOT / "dist" / filename).read_bytes()
                self.assertLessEqual(len(payload), 8 * 1024 * 1024)
                tree = ast.parse(payload.decode("utf8"))
                document = next(node.value for node in tree.body if isinstance(node, ast.Assign)
                                and any(isinstance(target, ast.Name) and target.id == name for target in node.targets))
                self.assertIsInstance(document, ast.Constant, "HTML/JavaScript must be readable, not decoded at runtime")
                self.assertEqual(document.value.encode("utf8"), original.encode("utf8"))


if __name__ == "__main__":
    unittest.main()
