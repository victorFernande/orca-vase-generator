"""End-to-end working documents, native process guard and actual manufactured parts."""
import json
import struct
import tempfile
import threading
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch
from zipfile import ZipFile

import numpy as np

from test_lamp_geometry import lamp_fixture
from test_polygon_sections import straight
from vase_studio import lamp_geometry, presets_catalog
from vase_studio import plugin_main as plugin


class TestLampStudio(unittest.TestCase):
    def test_randomize_lamp_preserves_hardware_and_generates_real_parts(self):
        params = lamp_fixture()
        for section in ("legacy", "rounded_polygon"):
            params["cross_section"] = section
            result = self.send("randomize", seed=731, params=params)
            self.assertEqual(result["type"], "params_updated", result)
            chosen = result["params"]
            self.assertEqual(chosen["object_mode"], "lamp")
            self.assertEqual(chosen["lamp"], plugin.normalize_params(params)["lamp"])
            self.assertEqual(chosen["cross_section"], section)
            self.assertNotEqual(chosen["profile_points"], params["profile_points"])
            parts = plugin.generate_lamp_meshes(chosen)
            self.assertGreater(len(parts.shade.triangles), 0)
            again = self.send("randomize", seed=731, params=params)
            self.assertEqual(again["params"], chosen)

    def test_randomize_lamp_exhaustion_does_not_replace_working_document(self):
        self.send("switch_object", object_mode="lamp")
        self.send("set_working", params=lamp_fixture())
        saved = (self.storage / "working_models.json").read_bytes()
        with patch.object(plugin, "generate_lamp_meshes", side_effect=ValueError("No fitting lamp")) as generate:
            result = self.send("randomize", seed=5, params=lamp_fixture())
        self.assertFalse(result["ok"])
        self.assertEqual(generate.call_count,16)
        self.assertEqual((self.storage / "working_models.json").read_bytes(),saved)

    def setUp(self):
        self.storage = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.enterContext(patch.object(plugin, "_resolve_storage_dir", return_value=self.storage))
        self.controller = plugin.VaseStudioController()
        self.messages = []

    def send(self, typ, **kwargs):
        if typ in ("set_working", "switch_object"):
            kwargs.setdefault("working_revision", self.controller.build_initial_context()["working_revision"])
        self.controller.handle_message({"type": typ, **kwargs}, self.messages.append, "page")
        return self.messages[-1] if self.messages else {}

    def test_eight_faces_survive_working_document_and_saved_preset(self):
        self.send("set_working", params=straight(8))
        self.send("preset_save", name="Eight faces")
        fresh = plugin.VaseStudioController()
        for view in ("page", "dock"):
            ctx = fresh.build_initial_context(view)
            self.assertEqual(ctx["params"]["section_sides"], 8)
            self.assertEqual(ctx["user_presets"][0]["params"]["section_sides"], 8)
        for sides in (7, 8):
            fallback = presets_catalog._presets_fallback_normalize({"cross_section":"rounded_polygon", "section_sides":sides})
            self.assertEqual(fallback["section_sides"], sides)

    def test_lamp_preview_examples_seed_only_unconfigured_kits(self):
        expected={"module_diameter_mm":36,"module_height_mm":8,"outlet_width_mm":8,
                  "outlet_height_mm":5,"outlet_length_mm":0}
        for preset in presets_catalog.BUILTIN_PRESETS:
            if preset["id"] in ("lamp_round","lamp_square"):
                self.assertEqual({k:preset["params"]["lamp"][k] for k in expected},expected)
        self.send("switch_object",object_mode="lamp")
        self.assertEqual({k:self.controller.current_params["lamp"][k] for k in expected},expected)
        self.send("set_working",params={**self.controller.current_params,"height_mm":143,
                  "lamp":{**self.controller.current_params["lamp"],**dict.fromkeys(expected)}})
        fresh=plugin.VaseStudioController().current_params
        self.assertEqual({k:fresh["lamp"][k] for k in expected},expected)
        self.assertEqual(fresh["height_mm"],143)
        for values in ({"module_diameter_mm":47},dict(expected,module_diameter_mm=52,outlet_length_mm=7)):
            kit={**dict.fromkeys(expected),**values}
            self.send("set_working",params={**self.controller.current_params,
                      "lamp":{**self.controller.current_params["lamp"],**kit}})
            actual=plugin.VaseStudioController().current_params["lamp"]
            self.assertEqual({k:actual[k] for k in expected},kit)

    def test_page_dock_and_disk_restore_distinct_documents(self):
        self.send("set_working", params={"height_mm": 143, "cross_section": "rounded_polygon", "section_sides": 5})
        self.send("switch_object", object_mode="lamp")
        self.assertEqual(self.controller.current_params["object_mode"], "lamp")
        self.send("set_working", params=lamp_fixture(cross_section="rounded_polygon"))
        self.send("preset_save", name="Kit A")
        fresh = plugin.VaseStudioController()
        for view in ("page", "dock"):
            ctx = fresh.build_initial_context(view)
            self.assertEqual(ctx["params"]["lamp"]["outlet_width_mm"], 8)
            self.assertEqual(ctx["params"]["cross_section"], "rounded_polygon")
            self.assertEqual(ctx["user_presets"][0]["params"]["object_mode"], "lamp")
        self.controller = fresh
        self.send("switch_object", object_mode="vase")
        self.assertEqual(fresh.current_params["height_mm"], 143)
        self.assertEqual(fresh.current_params["section_sides"], 5)

    def test_capability_load_and_dock_open_preserve_saved_vase_process(self):
        chosen = {"print_mode":"spiral_vase", "stl_always_open_hollow":False, "auto_configure_slicer":False}
        self.controller.set_current_params(chosen)
        fresh = plugin.VaseStudioController()
        page = plugin.VaseStudioPageCapability(fresh)
        dock = plugin.VaseStudioDockCapability(fresh)
        self.addCleanup(dock.on_unload)
        for cap in (page, dock):
            with patch.object(cap, "get_config", return_value=json.dumps(cap.get_default_config())):
                cap.on_load()
                if cap is dock:
                    dock.execute()
                self.assertEqual({k:fresh.current_params[k] for k in chosen}, chosen)
                cap.on_lifecycle_event(plugin.orca.LifecycleEvent.PresetSelected)
                cap.on_message({"type":"set_language", "lang":"pt"})
                # A passive focus/printer request can arrive from a view still
                # holding the capability defaults while reopening the document.
                cap.on_message({"type":"sync_printer", "params":dict(plugin.DEFAULT_PARAMS, height_mm=143)})
                self.assertEqual({k:fresh.current_params[k] for k in chosen}, chosen)
        restored = plugin.VaseStudioController().current_params
        self.assertEqual({k:restored[k] for k in chosen}, chosen)
        self.assertEqual(restored["height_mm"], self.controller.current_params["height_mm"])
        self.controller = fresh
        self.send("switch_object", object_mode="lamp")
        self.send("set_working", params=lamp_fixture(cross_section="rounded_polygon"))
        before = (self.storage / "working_models.json").read_bytes()
        page.on_message({"type":"sync_printer", "params":plugin.DEFAULT_PARAMS})
        self.assertEqual((self.storage / "working_models.json").read_bytes(), before)
        self.assertEqual(fresh.current_params["object_mode"], "lamp")

    def test_explicit_config_refreshes_both_open_vase_views_before_height_edit(self):
        views = {}
        def receive(view, message):
            if message["type"] in ("init_state", "working_updated"):
                views[view] = dict(message["params"])
        for view in ("page", "dock"):
            self.controller.handle_message({"type":"ready", "mode":view},
                                           lambda message, v=view: receive(v, message), view)
        for cap, editor, spiral in ((plugin.VaseStudioPageCapability, "dock", True),
                                    (plugin.VaseStudioDockCapability, "page", False)):
            with self.subTest(editor=editor):
                mode = "spiral_vase" if spiral else "shelled_hollow"
                config = {"default_print_mode":mode, "auto_configure_slicer":not spiral,
                          "stl_always_open_hollow":not spiral}
                with patch.dict(plugin.orca._saved_configs):
                    self.assertTrue(cap(self.controller).save_config(json.dumps(config)))
                delivered = {v:(params["print_mode"], params["auto_configure_slicer"], params["stl_always_open_hollow"])
                             for v,params in views.items()}
                # Change only height in the other, already-open view.
                height = 148 if spiral else 153
                self.controller.handle_message({"type":"set_working", "working_revision":self.controller.build_initial_context()["working_revision"],
                                                "params":dict(views[editor], height_mm=height)},
                                               lambda m: receive(editor, m), editor)
                restored = plugin.VaseStudioController().current_params
                self.assertEqual((restored["height_mm"], restored["print_mode"], restored["auto_configure_slicer"],
                                  restored["stl_always_open_hollow"]), (height, mode, not spiral, not spiral))
                self.assertEqual(delivered, {view:(mode, not spiral, not spiral) for view in ("page","dock")})

    def test_legacy_config_seeds_missing_vase_then_explicit_save_updates_only_supplied_keys(self):
        page = plugin.VaseStudioPageCapability(self.controller)
        saved = {"default_print_mode":"spiral_vase", "auto_configure_slicer":False}
        with patch.object(page, "get_config", return_value=json.dumps(saved)):
            page.on_load()
        self.assertEqual(self.controller.current_params["print_mode"], "spiral_vase")
        self.assertFalse(self.controller.current_params["auto_configure_slicer"])
        self.send("switch_object", object_mode="lamp")
        self.send("ready", mode="page")
        self.messages.clear()
        with patch.dict(plugin.orca._saved_configs):
            self.assertTrue(page.save_config(json.dumps({"auto_configure_slicer":True})))
        self.assertFalse(any(message["type"] == "working_updated" for message in self.messages))
        self.assertEqual(self.controller.current_params["object_mode"], "lamp")
        self.send("switch_object", object_mode="vase")
        self.assertTrue(self.controller.current_params["auto_configure_slicer"])
        self.assertEqual(self.controller.current_params["print_mode"], "spiral_vase")

    def test_export_actual_named_objects_and_selected_stls(self):
        ctx = dict(self.controller.read_host_context(), max_z=81, bed_x=200, bed_y=100, bed_center=[0, 0])
        self.enterContext(patch.object(self.controller, "read_host_context", return_value=ctx))
        result = self.send("export_file", format=".STL", params=lamp_fixture())
        self.assertEqual(len(result["paths"]), 2, result)
        for path in map(Path, result["paths"]):
            data = path.read_bytes()
            self.assertEqual(len(data), 84 + struct.unpack_from("<I", data, 80)[0] * 50)
        for part, names in (("both", ["Base", "Shade"]), ("shade", ["Shade"])):
            ctx["lang"] = "en"
            result = self.send("export_file", format="3mf", params=lamp_fixture(print_mode="spiral_vase"), part=part)
            with ZipFile(result["path"]) as archive:
                self.assertEqual(json.loads(archive.read("Metadata/project_settings.config"))["spiral_mode"], "0")
                model = ET.fromstring(archive.read("3D/3dmodel.model"))
                objects = model.findall(".//{*}object")
                self.assertEqual([o.get("name") for o in objects], names)
                boxes = []
                for obj, item in zip(objects, model.findall(".//{*}item")):
                    dx, dy, dz = map(float, item.get("transform").split()[-3:])
                    vertices = obj.findall(".//{*}vertex")
                    xs = [float(v.get("x")) + dx for v in vertices]
                    ys = [float(v.get("y")) + dy for v in vertices]
                    self.assertGreaterEqual(min(xs), -100)
                    self.assertLessEqual(max(xs), 100)
                    self.assertGreaterEqual(min(ys), -50)
                    self.assertLessEqual(max(ys), 50)
                    self.assertEqual(min(float(v.get("z")) for v in vertices) + dz, 0)
                    boxes.append((min(xs), max(xs)))
                if len(boxes) == 2:
                    self.assertLess(boxes[0][1], boxes[1][0])
        ctx.update(max_z=60)
        self.assertFalse(self.send("export_file", format="stl", params=lamp_fixture())["ok"])
        self.assertTrue(self.send("export_file", format="stl", params=lamp_fixture(), part="base")["ok"])

    def test_round_parts_can_fit_a_rectangular_bed_diagonally(self):
        ctx = dict(self.controller.read_host_context(), bed_x=150, bed_y=150, bed_center=[75,75])
        self.enterContext(patch.object(self.controller, "read_host_context", return_value=ctx))
        res = self.send("export_file", format="3mf", params=lamp_fixture())
        self.assertTrue(res["ok"], res.get("message"))
        with ZipFile(res["path"]) as archive:
            model = ET.fromstring(archive.read("3D/3dmodel.model"))
            poses = [list(map(float, element.get("transform").split()[-3:]))
                     for element in model.findall(".//{*}item")]
            for x,y,z in poses:
                self.assertTrue(40 <= x <= 110 and 40 <= y <= 110)
                self.assertEqual(z, 0)
            dx,dy = (poses[1][i] - poses[0][i] for i in range(2))
            self.assertGreater(dx * dx + dy * dy, 80 ** 2)

    def test_diagonal_placement_uses_available_bed_travel(self):
        ctx = dict(self.controller.read_host_context(), bed_x=137, bed_y=145, bed_center=[68.5,72.5])
        self.enterContext(patch.object(self.controller, "read_host_context", return_value=ctx))
        result = self.send("export_file", format="3mf", params=lamp_fixture())
        self.assertTrue(result["ok"], result.get("message"))
        with ZipFile(result["path"]) as archive:
            model = ET.fromstring(archive.read("3D/3dmodel.model"))
            clouds = []
            centers = []
            for obj, item in zip(model.findall(".//{*}object"), model.findall(".//{*}item")):
                x,y,z = map(float, item.get("transform").split()[-3:])
                centers.append((x,y))
                vertices = [(float(v.get("x"))+x, float(v.get("y"))+y, float(v.get("z"))+z)
                            for v in obj.findall(".//{*}vertex")]
                self.assertTrue(all(0 <= vx <= 137 and 0 <= vy <= 145 for vx,vy,_ in vertices))
                self.assertEqual(min(vz for _,_,vz in vertices), 0)
                clouds.append(vertices)
            dx,dy = (centers[1][i]-centers[0][i] for i in (0,1))
            norm = (dx*dx + dy*dy)**.5
            projected = [[(x*dx+y*dy)/norm for x,y,_ in vs] for vs in clouds]
            self.assertGreaterEqual(min(projected[1])-max(projected[0]), 4.9998)

    def test_native_process_guard_and_geometry_only_send(self):
        value = {"spiral_mode": None}
        process = SimpleNamespace(name="Active process", config_value=value.get,
                                  begin_update=Mock(), commit=Mock())
        bundle = SimpleNamespace(current_process_preset=process)
        self.enterContext(patch.object(plugin.orca.host, "preset_bundle", return_value=bundle))
        self.enterContext(patch.object(plugin.orca.host.preset, "process", process))
        self.enterContext(patch.object(plugin, "_find_orca_mainframe_hwnd", return_value=1))
        self.enterContext(patch.object(plugin, "_dispatch_copydata_to_hwnd", return_value=(True, "ok")))
        for raw in (True, 1, "1", ["true"], None, "", [], ["0", "1"], "maybe", 3):
            value["spiral_mode"] = raw
            res = self.send("send_to_plater", params=lamp_fixture())
            self.assertFalse(res["ok"], raw)
            self.assertIn("3MF", res["message"])
            self.assertEqual(res["paths"], [])
        for raw in (False, 0, "0", ["false"]):
            value["spiral_mode"] = raw
            res = self.send("send_to_plater", params=lamp_fixture())
            self.assertTrue(res["ok"], res)
            self.assertFalse(res["slicer_configured"])
            with ZipFile(res["path"]) as archive:
                self.assertFalse(any(name.startswith("Metadata/") for name in archive.namelist()))
                model = ET.fromstring(archive.read("3D/3dmodel.model"))
                self.assertEqual(len(model.findall(".//{*}item")), 2)
        process.begin_update.assert_not_called()
        process.commit.assert_not_called()

    def test_preview_keeps_valid_fine_collar_and_rejects_unknown_selection(self):
        params = lamp_fixture(resolution_angular=240)
        for part, field, value, expected in (("both", "base_margin_mm", .04, True),
                                              ("both", "module_diameter_mm", 66.55, True),
                                              ("other", "module_diameter_mm", 60, False)):
            params["lamp"] = dict(lamp_fixture()["lamp"], **{field:value})
            with self.subTest(part=part, field=field):
                received = []
                done = threading.Event()
                def post(message):
                    received.append(message)
                    done.set()
                self.controller.handle_message({"type":"lamp_preview", "request_id":4,
                                                "params":params, "part":part}, post, "page")
                self.assertTrue(done.wait(8))
                self.assertIs(received[0]["ok"], expected, received[0].get("message"))

    def test_backend_preview_uses_real_meshes_on_worker(self):
        finished = threading.Event()
        messages = []
        def post(message):
            messages.append((message, threading.get_ident()))
            finished.set()
        self.controller.handle_message({"type": "lamp_preview", "request_id": 3, "params": lamp_fixture()}, post, "page")
        self.assertTrue(finished.wait(8))
        res, ident = messages[-1]
        self.assertEqual(res["type"], "lamp_preview")
        self.assertNotEqual(ident, threading.get_ident())
        self.assertEqual(res["request_id"], 3)
        self.assertEqual(res["shade_z_mm"], 16.45)
        for part in res["parts"]:
            self.assertGreater(len(part["triangles"]), 50)
            self.assertEqual(min(v[2] for v in part["vertices"]), 0)

    def test_delayed_writes_and_passive_requests_preserve_authoritative_file(self):
        for view, peer in (("dock", "page"), ("page", "dock")):
            with self.subTest(view=view):
                ctx = self.controller.build_initial_context(view)
                old = ctx["params"]
                rev = ctx.get("working_revision", 0)
                changed = not old["auto_configure_slicer"]
                cap = plugin.VaseStudioDockCapability(self.controller)
                with patch.dict(plugin.orca._saved_configs):
                    self.assertTrue(cap.save_config(json.dumps({"auto_configure_slicer": changed})))
                replies = []
                self.controller.handle_message(dict(type="switch_object", object_mode="lamp", params=old,
                                                    working_revision=rev), replies.append, view)
                self.assertTrue(replies[-1].get("conflict"), replies[-1].get("type"))
                self.assertEqual(replies[-1]["params"]["auto_configure_slicer"], changed)
                rev = replies[-1]["working_revision"]
                updated = dict(replies[-1]["params"], height_mm=154 if view == "dock" else 153)
                self.controller.handle_message(dict(type="set_working", params=updated,
                                                    working_revision=rev), replies.append, peer)
                self.controller.handle_message(dict(type="set_working", params=dict(old, height_mm=159),
                                                    working_revision=rev), replies.append, view)
                self.assertTrue(replies[-1]["conflict"])
                path = self.storage / "working_models.json"
                saved = path.read_bytes()
                for typ in ("analyze", "sync_printer", "export_file", "preset_save", "randomize"):
                    self.controller.handle_message(dict(type=typ, params=old, format="stl"), replies.append, view)
                    self.assertEqual(path.read_bytes(), saved, typ)
                self.assertEqual(plugin.VaseStudioController().current_params, updated)

    def test_polygon_3mf_transformed_vertices_with_tray_and_printer_center(self):
        for tray, bx, by, center, shape, fits in (
            (False,125,145,(62.5,72.5),"rectangular",True),
            (True,340,190,(17,-24),"rectangular",True),
            (True,125,145,(62.5,72.5),"rectangular",False),
            (False,161,161,(7,-6),"circular",True),
            (False,145,145,(7,-6),"circular",False),
        ):
            ctx = dict(self.controller.read_host_context(), bed_x=bx, bed_y=by, bed_center=center, bed_shape=shape)
            with self.subTest(tray=tray, shape=shape, bx=bx), patch.object(self.controller, "read_host_context", return_value=ctx):
                res = self.send("export_file", format="3mf", params=straight(3,0), include_saucer=tray)
                self.assertIs(res["ok"], fits, res.get("message"))
                if not fits:
                    continue
                with ZipFile(res["path"]) as archive:
                    model = ET.fromstring(archive.read("3D/3dmodel.model"))
                boxes = []
                for obj, item in zip(model.findall(".//{*}object"), model.findall(".//{*}item")):
                    shift = np.array(item.get("transform").split()[-3:], dtype=float)
                    vertices = np.array([[float(v.get(k)) for k in "xyz"] for v in obj.findall(".//{*}vertex")]) + shift
                    lo, hi = vertices.min(axis=0), vertices.max(axis=0)
                    self.assertEqual(lo[2], 0)
                    self.assertTrue(np.all(lo[:2] >= np.array(center) - [bx/2,by/2]), lo)
                    self.assertTrue(np.all(hi[:2] <= np.array(center) + [bx/2,by/2]), hi)
                    if shape == "circular":
                        self.assertLessEqual(np.linalg.norm(vertices[:,:2]-center,axis=1).max(), bx/2)
                    boxes.append((lo, hi))
                self.assertEqual(len(boxes), 2 if tray else 1)
                if tray:
                    self.assertLess(boxes[0][1][0], boxes[1][0][0])

    def test_float32_shade_survives_both_archive_paths_and_spiral_project_defaults(self):
        p = lamp_fixture(height_mm=30, lip_flare_mm=0, lip_bevel_mm=0)
        p["lamp"].update(collar_height_mm=5, seat_thickness_mm=24.9998)
        source = lamp_geometry.generate_lamp_meshes(p).shade.vertices
        self.assertEqual(len(np.unique(source[:,2])), 62)
        ctx = dict(self.controller.read_host_context(), active_spiral=False)
        self.enterContext(patch.object(self.controller, "read_host_context", return_value=ctx))
        snapshot = dict(spiral_mode="1", spiral_mode_smooth="1", wall_loops="1", top_shell_layers="0",
                        sparse_infill_density="0%", layer_height="0.18", filament_settings_id=["Example PLA"])
        self.enterContext(patch.object(self.controller, "read_full_host_config_snapshot",
                                      return_value=dict(ctx, project_settings=snapshot)))
        self.enterContext(patch.object(plugin, "_find_orca_mainframe_hwnd", return_value=1))
        self.enterContext(patch.object(plugin, "_dispatch_copydata_to_hwnd", return_value=(True,"ok")))
        for action in ("export_file", "send_to_plater"):
            with self.subTest(action=action):
                result = self.send(action, format="3mf", params=p, part="shade")
                self.assertTrue(result["ok"], result.get("message"))
                with ZipFile(result["path"]) as archive:
                    model = ET.fromstring(archive.read("3D/3dmodel.model"))
                    verts = np.array([[float(v.get(k)) for k in "xyz"] for v in model.findall(".//{*}vertex")])
                    faces = np.array([[int(t.get(k)) for k in ("v1","v2","v3")] for t in model.findall(".//{*}triangle")])
                    a,b,c = verts[faces].transpose(1,0,2)
                    self.assertTrue(np.all(np.linalg.norm(np.cross(b-a,c-a),axis=1) > 0))
                    np.testing.assert_array_equal(verts.astype(np.float32),source)
                    if action == "export_file":
                        settings = json.loads(archive.read("Metadata/project_settings.config"))
                        self.assertEqual([settings[k] for k in ("spiral_mode","wall_loops","top_shell_layers","sparse_infill_density",
                                                                 "layer_height","filament_settings_id")],
                                         ["0","2","4","15%","0.18",["Example PLA"]])
                    else:
                        self.assertFalse(any(n.startswith("Metadata/") for n in archive.namelist()))

    def test_malformed_imported_lamp_counts_refuse_manufacturing(self):
        for section, field in (("legacy", "polygon_sides"), ("rounded_polygon", "section_sides")):
            for value in (-1, "triangle", None, False, 4.25):
                raw = lamp_fixture(cross_section=section, **{field:value})
                for normalize in (plugin.normalize_params, presets_catalog._presets_fallback_normalize):
                    with self.subTest(field=field, value=value, normalize=normalize.__name__):
                        imported = normalize(raw)
                        with self.assertRaises(ValueError):
                            lamp_geometry.validate_lamp_params(imported)
                        result = self.send("export_file", format="3mf", params=imported)
                        self.assertFalse(result["ok"])
                        self.assertEqual(result["paths"], [])

    def test_failed_working_write_returns_recoverable_document(self):
        self.send("set_working",params={"height_mm":145})
        saved = self.controller.build_initial_context()
        with patch.object(Path, "replace", side_effect=PermissionError("Disk is read-only")):
            response = self.send("set_working",params={"height_mm":155},request_id="pending")
        self.assertEqual(response.get("type"), "working_updated")
        self.assertTrue(response["conflict"])
        self.assertIn("read-only", response["error"])
        self.assertEqual((response["working_revision"], response["request_id"]), (saved["working_revision"], "pending"))
        self.assertEqual(response["params"], plugin.VaseStudioController().current_params)
        self.assertEqual(response["params"]["height_mm"], 145)

    def test_spiral_host_aliases_and_positive_shells_in_standalone_lamp_archives(self):
        ctx = self.controller.read_host_context()
        for spiral, top, infill, expected in (("on","0","0%",("4","15%")),
                                               (["yes"],"0","0%",("4","15%")),
                                               (1.0,"0","0%",("4","15%")),
                                               (["on"],"7","28%",("7","28%"))):
            with self.subTest(spiral=spiral):
                config = dict(spiral_mode=spiral, top_shell_layers=top, sparse_infill_density=infill,
                              layer_height="0.16",filament_settings_id=["QA"])
                with patch.object(self.controller, "read_full_host_config_snapshot", return_value=dict(ctx, project_settings=config)):
                    result = self.send("export_file", format="3mf", params=lamp_fixture())
                self.assertTrue(result["ok"], result["message"])
                with ZipFile(result["path"]) as archive:
                    settings = json.loads(archive.read("Metadata/project_settings.config"))
                self.assertEqual((settings["top_shell_layers"],settings["sparse_infill_density"]),expected)
                self.assertEqual((settings["spiral_mode"],settings["layer_height"],settings["filament_settings_id"]),
                                 ("0","0.16",["QA"]))
