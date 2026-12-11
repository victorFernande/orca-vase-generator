"""Measured hardware, service clearances and printable material boundaries."""
import math
import unittest

import test_geometry_manifold as topology
import numpy as np

from vase_studio import lamp_geometry, presets_catalog, schema


def lamp_fixture(**changes):
    params = {
        "object_mode": "lamp",
        "resolution_angular": 64,
        "resolution_vertical": 60,
        "height_mm": 80,
        "use_custom_profile": True,
        "profile_points": [[0, 40], [1, 40]],
        "textures": {"waves": {"enabled": False}},
        "lamp": {"module_diameter_mm": 60, "module_height_mm": 8,
                 "outlet_width_mm": 8, "outlet_height_mm": 5, "outlet_length_mm": 12},
    }
    params.update(changes)
    return params


def ray_hits(mesh, origin, direction):
    """Distances to triangle crossings along an arbitrary unit ray (Möller–Trumbore)."""
    tri = mesh.vertices[mesh.triangles].astype(float)
    a, b, c = tri.transpose(1, 0, 2)
    e1, e2 = b - a, c - a
    h = np.cross(direction, e2)
    det = np.einsum("ij,ij->i", e1, h)
    inv = np.divide(1, det, out=np.zeros_like(det), where=abs(det) > 1e-10)
    s = origin - a
    u = inv * np.einsum("ij,ij->i", s, h)
    q = np.cross(s, e1)
    v = inv * (q @ direction)
    t = inv * np.einsum("ij,ij->i", e2, q)
    keep = (abs(det) > 1e-10) & (u >= -1e-9) & (v >= -1e-9) & (u + v <= 1 + 1e-9) & (t > 1e-9)
    return np.unique(np.round(t[keep], 6))


class TestLampGeometry(unittest.TestCase):
    def test_normalizers_keep_missing_measurements_blank_and_preserve_numeric_input(self):
        for normalize in (schema.normalize_params, presets_catalog._presets_fallback_normalize):
            empty = normalize({})
            self.assertIn("lamp", empty)
            for key in lamp_fixture()["lamp"]:
                self.assertIsNone(empty["lamp"][key])
            self.assertEqual(empty["lamp"]["fit_clearance_mm"], .25)
            self.assertEqual(empty["lamp"]["shade_wall_mm"], 1.2)
            p = lamp_fixture(cross_section="rounded_polygon", section_sides=4)
            p["lamp"]["module_height_mm"] = "11.4"
            p["lamp"]["outlet_width_mm"] = math.nan
            normalized = normalize(p)
            self.assertEqual(normalized["object_mode"], "lamp")
            self.assertEqual(normalized["cross_section"], "rounded_polygon")
            self.assertEqual(normalized["lamp"]["module_height_mm"], 11.4)
            self.assertIsNone(normalized["lamp"]["outlet_width_mm"])

    def test_rejects_mount_that_collapses_float32_diffuser_levels(self):
        p = lamp_fixture(lip_flare_mm=0, lip_bevel_mm=0)
        p["lamp"].update(collar_height_mm=5, seat_thickness_mm=74.999999)
        for operation in (lamp_geometry.validate_lamp_params, lamp_geometry.generate_lamp_meshes):
            with self.subTest(operation=operation.__name__), self.assertRaisesRegex(ValueError, "seat_thickness_mm"):
                operation(p)

        # A short but representable diffuser keeps every ring at its own Z.
        p["lamp"]["seat_thickness_mm"] = 74.99
        shade = lamp_geometry.generate_lamp_meshes(p).shade
        self.assertEqual(len(np.unique(shade.vertices[:, 2])), 62)

    def test_invalid_inputs_report_the_field_without_substituting_a_kit(self):

        for key, values in {
            "module_diameter_mm": [None, "", "n/a", False, math.nan, math.inf, -1, 0],
            "module_height_mm": [0, -2], "outlet_width_mm": [0, 80],
            "outlet_height_mm": [0], "outlet_length_mm": [-1],
            "fit_clearance_mm": [0, math.inf], "base_floor_mm": [-1],
            "base_margin_mm": [0], "collar_height_mm": [90],
            "seat_thickness_mm": [100], "shade_wall_mm": [50],
        }.items():
            for value in values:
                with self.subTest(key=key, value=value):
                    p = lamp_fixture()
                    p["lamp"][key] = value
                    with self.assertRaisesRegex(ValueError, key):
                        lamp_geometry.validate_lamp_params(p)
        p = lamp_fixture()
        p["lamp"]["outlet_length_mm"] = 0
        self.assertEqual(lamp_geometry.validate_lamp_params(p)["lamp"]["outlet_length_mm"], 0)
        p["lamp"]["module_diameter_mm"] = 120
        with self.assertRaisesRegex(ValueError, "diameter|footprint"):
            lamp_geometry.generate_lamp_meshes(p)

    def test_rejects_unsupported_modes_sections_and_folded_petals(self):
        cases = [({"object_mode": "vase"}, "mode"),
                 ({"polygon_sides": 4}, "square|round"),
                 ({"cross_section": "oval"}, "square|round"),
                 ({"cross_section": "rounded_polygon", "section_sides": 3}, "square|round"),
                 ({"textures": {"geometric": {"enabled": True, "pattern": "folded_petals"}}}, "[Ff]olded")]
        for changes, message in cases:
            with self.subTest(changes=changes), self.assertRaisesRegex(ValueError, message):
                lamp_geometry.validate_lamp_params(lamp_fixture(**changes))
        for normalize in (schema.normalize_params, presets_catalog._presets_fallback_normalize):
            with self.assertRaisesRegex(ValueError, "square|round"):
                lamp_geometry.validate_lamp_params(normalize(lamp_fixture(polygon_sides=2)))
            with self.assertRaisesRegex(ValueError, "square|round"):
                lamp_geometry.validate_lamp_params(normalize(lamp_fixture(cross_section="oval")))

    def test_round_and_square_are_two_connected_oriented_material_volumes(self):
        check = topology.TestGeometryManifold()
        for section in ("legacy", "rounded_polygon"):
            p = lamp_fixture(cross_section=section, print_mode="spiral_vase", drainage={"enabled": True})
            parts = lamp_geometry.generate_lamp_meshes(p)
            for name, mesh, genus in (("base", parts.base, 0), ("shade", parts.shade, 1)):
                with self.subTest(section=section, part=name):
                    check.assert_strict_2_manifold(mesh, name, expected_genus=genus)
                    angle = math.pi / 4
                    direction = np.array([math.cos(angle), math.sin(angle), 0])
                    hits = ray_hits(mesh, [0, 0, 1.13], direction)
                    if section == "legacy":
                        self.assertAlmostEqual(hits[-1], 40, delta=.06)
                    else:
                        self.assertAlmostEqual(hits[-1], 35 * math.sqrt(2) + 5, delta=.06)
            axial = ray_hits(parts.shade, [.23, .51, -1], np.array([0, 0, 1]))
            self.assertEqual(axial.size, 0, "both ends of the shade must stay open")

    def test_pocket_slot_and_slip_fit_are_real_mesh_dimensions(self):
        for section in ("legacy", "rounded_polygon"):
            result = lamp_geometry.generate_lamp_meshes(lamp_fixture(cross_section=section))
            info = result.info
            self.assertAlmostEqual(info["pocket_diameter_mm"], 60.5)
            self.assertAlmostEqual(info["female_diameter_mm"] - info["male_diameter_mm"], .5)
            hits = ray_hits(result.base, [.15, -.31, -1], np.array([0, 0, 1]))
            np.testing.assert_allclose(hits, [1, 4.2], atol=.0001)
            for angle in np.linspace(.4, 5.8, 19):
                direction = np.array([math.cos(angle), math.sin(angle), 0])
                pocket = ray_hits(result.base, [0, 0, 7.1], direction)[0]
                self.assertGreaterEqual(pocket, 30.25 - 1e-5)
                self.assertLess(pocket, 30.30)
                base = ray_hits(result.base, [0, 0, result.shade_z_mm + 1.13], direction)
                shade = ray_hits(result.shade, [0, 0, 1.13], direction)
                self.assertGreaterEqual(shade[0] - base[-1], .25 - 1e-5)
            for y in (-4.18, .03, 4.18):
                for z in (3.21, 5.71, 8.36):
                    origin = [29.7, y, z]
                    self.assertEqual(len(ray_hits(result.base, origin, np.array([1, 0, 0]))), 0)
                    origin[2] -= result.shade_z_mm
                    self.assertEqual(len(ray_hits(result.shade, origin, np.array([1, 0, 0]))), 0)
            # Vertical access for dropping the assembled cable into the housing.
            for x in (30.5, 32.5, 35.5, 39.0):
                hits = ray_hits(result.base, [x, 3.83, 3.201], np.array([0, 0, 1]))
                self.assertEqual(len(hits), 0)
            # Stock immediately outside the slot has opposed planar faces.
            hits = ray_hits(result.base, [35.91, 0, 6.11], np.array([0, 1, 0]))
            self.assertAlmostEqual(hits[0], 4.25, places=4)

    def test_tapered_shade_meets_minimum_thickness_normal_to_exterior(self):
        for section in ("legacy", "rounded_polygon"):
            for thickness in (0.8, 2.0, 3.0):
                with self.subTest(section=section, thickness=thickness):
                    p = lamp_fixture(cross_section=section, profile_points=[[0, 40], [1, 80]])
                    p["lamp"]["shade_wall_mm"] = thickness
                    shade = lamp_geometry.generate_lamp_meshes(p).shade
                    topology.TestGeometryManifold().assert_strict_2_manifold(shade, "diffuser wall", expected_genus=1)
                    tris = shade.vertices[shade.triangles].astype(float)
                    centers = tris.mean(axis=1)
                    outward = shade.face_normals
                    select = (centers[:, 2] > 25) & (centers[:, 2] < 60) & (outward[:, 0] > .75)
                    samples = list(zip(centers[select][::41], outward[select][::41]))
                    self.assertTrue(samples)
                    for center, normal in samples:
                        hits = ray_hits(shade, center - .0001 * normal, -normal)
                        self.assertGreaterEqual(hits[0] + .0001, thickness - .0001)

    def test_wide_slot_has_only_upward_facing_shelves_and_a_real_collar_wall(self):
        p = lamp_fixture()
        p["lamp"].update(outlet_width_mm=42.4, base_margin_mm=.4)
        mesh = lamp_geometry.generate_lamp_meshes(p).base
        z = mesh.vertices[mesh.triangles][:, :, 2]
        shelves = (z.max(axis=1) == z.min(axis=1)) & (z[:, 0] > 0)
        self.assertTrue((mesh.face_normals[shelves, 2] > .99).all())
        p["lamp"]["base_margin_mm"] = .02
        with self.assertRaisesRegex(ValueError, "base_margin_mm"):
            lamp_geometry.validate_lamp_params(p)

    def test_high_lateral_outlet_clears_the_seated_shade_and_its_mount(self):
        result = lamp_geometry.generate_lamp_meshes(lamp_fixture())
        # The measured 5 mm outlet can start at the top of the 8 mm puck.
        # It projects from x=30 to x=42, beyond the footprint's x=40 edge.
        highest = 3.2 + 8 + 5
        x_direction = np.array([1., 0., 0.])
        for z in (highest - .04, highest + .20):
            self.assertEqual(len(ray_hits(result.base, [29.8, 3.97, z], x_direction)), 0)
            self.assertEqual(len(ray_hits(result.shade, [29.8, 3.97, z - result.shade_z_mm], x_direction)), 0)
        self.assertGreaterEqual(result.shade_z_mm, highest + .25)

    def test_relief_changes_exterior_and_tessellation_changes_triangle_budget(self):
        p = lamp_fixture()
        original = lamp_geometry.generate_lamp_meshes(p)
        p["textures"]["waves"]["enabled"] = True
        textured = lamp_geometry.generate_lamp_meshes(p)
        self.assertGreater(textured.shade.bounds_mm["size"][0], original.shade.bounds_mm["size"][0] + .5)
        p["resolution_vertical"] = 90
        p["resolution_angular"] = 96
        fine = lamp_geometry.generate_lamp_meshes(p)
        self.assertGreater(len(fine.shade.triangles), len(textured.shade.triangles))
        self.assertEqual(fine.shade_z_mm, textured.shade_z_mm)
