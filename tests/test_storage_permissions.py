"""Permission boundaries and persistent data in host-provided plugin storage."""
from __future__ import annotations

import json
import struct
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from vase_studio import plugin_main


class TestStoragePermissions(unittest.TestCase):
    def test_registration_requests_only_threading(self):
        with (
            patch.object(plugin_main.orca, "request_permissions") as request,
            patch.object(plugin_main, "_resolve_storage_dir") as storage_lookup,
        ):
            plugin_main.OrcaVaseStudioPlugin().register_capabilities()
        request.assert_called_once_with(threading=True)
        storage_lookup.assert_not_called()

    def test_host_storage_preserves_presets_preferences_and_exports(self):
        for folder in ("local/orca_vase_generator", "_subscribed/user-id/plugin-id"):
            with self.subTest(folder=folder), tempfile.TemporaryDirectory() as directory:
                storage = Path(directory) / "plugin_data" / folder
                storage.mkdir(parents=True)
                (storage / "ui_preferences.json").write_text('{"language":"ja"}', encoding="utf8")
                exports = storage / "exports"
                exports.mkdir()
                previous_export = exports / "previous.stl"
                previous_export.write_bytes(b"existing user export")
                with patch.object(plugin_main.orca.host.plugin, "storage", return_value=str(storage)):
                    controller = plugin_main.VaseStudioController()
                    self.assertEqual(controller.read_host_context()["lang"], "ja")
                    self.assertEqual(controller.get_presets_dir(), storage / "presets")
                    self.assertEqual(controller.get_export_dir(), exports)
                    params = controller.current_params
                    params.update(name="Stored Vase", resolution_angular=36, resolution_vertical=24)
                    for preset_id, name in (("existing", "Existing vase"), ("new", "New vase")):
                        replies = []
                        controller.handle_message({"type": "preset_save", "id": preset_id,
                                                   "name": name, "params": params}, replies.append)
                        self.assertEqual(replies[-1]["type"], "presets_updated")
                    restored = plugin_main.VaseStudioController()
                    presets = restored.build_initial_context()["user_presets"]
                    self.assertEqual({item["id"] for item in presets}, {"existing", "new"})
                    self.assertEqual(next(item["name"] for item in presets if item["id"] == "existing"), "Existing vase")
                    restored.handle_message({"type": "set_language", "lang": "fr"}, lambda _: None)
                    self.assertEqual(plugin_main.VaseStudioController().read_host_context()["lang"], "fr")
                    self.assertEqual(json.loads((storage / "ui_preferences.json").read_text()), {"language": "fr"})
                    for fmt in ("stl", "3mf"):
                        replies = []
                        restored.handle_message({"type": "export_file", "format": fmt,
                                                 "params": params}, replies.append)
                        result = next(item for item in replies if item["type"] == "action_result")
                        self.assertTrue(result["ok"], result)
                        exported = Path(result["path"])
                        self.assertEqual(exported.parent, exports)
                        if fmt == "stl":
                            data = exported.read_bytes()
                            count = struct.unpack_from("<I", data, 80)[0]
                            self.assertGreater(count, 0)
                            self.assertEqual(len(data), 84 + 50 * count)
                        else:
                            with zipfile.ZipFile(exported) as archive:
                                self.assertIsNone(archive.testzip())
                                self.assertIn("3D/3dmodel.model", archive.namelist())
                    self.assertEqual(previous_export.read_bytes(), b"existing user export")

    def test_blocked_exports_directory_stays_inside_host_storage(self):
        with tempfile.TemporaryDirectory() as directory:
            storage = Path(directory) / "storage"
            storage.mkdir()
            (storage / "exports").write_bytes(b"existing file blocking the subdirectory")
            for filename in ("Fallback.stl", "Fallback.3mf", "Fallback_plater.stl"):
                (storage / filename).write_bytes(b"preserve existing root file")
            outside_home = Path(directory) / "home"
            with (
                patch.object(plugin_main.orca.host.plugin, "storage", return_value=str(storage)),
                patch.object(Path, "home", return_value=outside_home),
            ):
                controller = plugin_main.VaseStudioController()
                export_dir = controller.get_export_dir()
                self.assertEqual(export_dir.parent, storage)
                self.assertEqual(controller.get_export_dir(), export_dir)
                for fmt in ("stl", "3mf"):
                    replies = []
                    controller.handle_message({"type": "export_file", "format": fmt,
                                               "params": {"name": "Fallback", "resolution_angular": 36,
                                                          "resolution_vertical": 24}}, replies.append)
                    result = next(item for item in replies if item["type"] == "action_result")
                    self.assertTrue(result["ok"], result)
                    self.assertEqual(Path(result["path"]).parent, export_dir)
                # A second controller/account gets its own safe fallback folder.
                self.assertNotEqual(plugin_main.VaseStudioController().get_export_dir(), export_dir)
                other_storage = Path(directory) / "other_storage"
                other_storage.mkdir()
                (other_storage / "exports").write_bytes(b"blocked")
                with patch.object(plugin_main.orca.host.plugin, "storage", return_value=str(other_storage)):
                    self.assertEqual(controller.get_export_dir().parent, other_storage)
            self.assertFalse(outside_home.exists())
            self.assertEqual((storage / "exports").read_bytes(), b"existing file blocking the subdirectory")
            for filename in ("Fallback.stl", "Fallback.3mf", "Fallback_plater.stl"):
                self.assertEqual((storage / filename).read_bytes(), b"preserve existing root file")

    def test_failed_icon_writes_do_not_touch_documents(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            # Every internal icon write fails because its parent is an existing file.
            blocked = root / "blocked"
            blocked.write_bytes(b"preserve")
            outside_home = root / "home"
            with (
                patch.object(plugin_main.orca.host.plugin, "storage", return_value=str(blocked)),
                patch.object(plugin_main, "_default_plugin_data_dir", return_value=blocked),
                patch.object(plugin_main, "_default_installed_plugin_dir", return_value=blocked),
                patch.object(plugin_main, "__file__", str(blocked / "plugin.py")),
                patch.object(Path, "home", return_value=outside_home),
            ):
                self.assertEqual(plugin_main.VaseStudioPageCapability().get_icon(), "")
            self.assertFalse(outside_home.exists())
            self.assertEqual(blocked.read_bytes(), b"preserve")

    def test_folder_launch_reports_host_denial_and_retains_the_path(self):
        with tempfile.TemporaryDirectory() as directory:
            storage = Path(directory)
            for denied in (False, True):
                with (
                    self.subTest(denied=denied),
                    patch.object(plugin_main.orca.host.plugin, "storage", return_value=str(storage)),
                    patch.object(plugin_main.os, "startfile", create=True,
                                 side_effect=PermissionError("Host denied launch") if denied else None) as launch,
                ):
                    replies = []
                    plugin_main.VaseStudioController().handle_message(
                        {"type": "open_exports_folder"}, replies.append)
                    result = next(item for item in replies if item["type"] == "action_result")
                    self.assertEqual(result["ok"], not denied)
                    self.assertEqual(Path(result["path"]), storage / "exports")
                    launch.assert_called_once_with(str(storage / "exports"))


if __name__ == "__main__":
    unittest.main()
