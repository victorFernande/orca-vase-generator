"""Metric section boundaries, printed walls, matching trays and legacy selection."""
import importlib.util
import math
import unittest

import test_geometry_manifold as topology
import numpy as np
from vase_studio.mesh_generator import evaluate_radius_grid, generate_saucer_mesh, generate_vase_mesh
from vase_studio.presets_catalog import BUILTIN_PRESETS
from vase_studio.schema import normalize_params


def straight(sides=4, corner=5, **overrides):
    return normalize_params(dict({
        "cross_section": "rounded_polygon", "section_sides": sides, "section_corner_mm": corner,
        "use_custom_profile": True, "profile_points": [[0, 40], [1, 40]],
        "height_mm": 60, "resolution_vertical": 61, "resolution_angular": 67,
        "lip_bevel_mm": 0, "wall_thickness_mm": 3, "textures": {"waves": {"enabled": False}},
        "saucer": {"clearance_mm": 6, "inner_ribs_height_mm": 0, "match_vase_texture": False},
    }, **overrides))


class TestPolygonSections(unittest.TestCase):
    def test_analytic_boundary_and_equal_perimeter_phases(self):
        self.assertIsNotNone(importlib.util.find_spec("vase_studio.cross_sections"), "Missing metric section geometry")
        from vase_studio.cross_sections import rounded_polygon_radius, polygon_perimeter_phase
        for sides in range(3, 7):
            alpha = math.pi / sides
            theta = np.array([0, alpha, 2 * alpha, -alpha])
            for corner in (0, 5, 40, 80):
                r = min(40, corner)
                vertex = (40 - r) / math.cos(alpha) + r
                np.testing.assert_allclose(rounded_polygon_radius(theta, 40, sides, corner),
                                           [40, vertex, 40, vertex], atol=1e-12)
        # The sharp square face spans y=-40..40. Along y=0..40, y=20 is halfway.
        self.assertAlmostEqual(float(polygon_perimeter_phase(math.atan(0.5), 40, 4, 0)), math.pi / 8)
        radius = rounded_polygon_radius(np.array([0, math.pi / 4]), np.array([[8], [40]]), 4, 10)
        np.testing.assert_allclose(radius, [[8, 8], [40, 30 * math.sqrt(2) + 10]])
        theta = np.linspace(-7, 8, 201)
        np.testing.assert_allclose(polygon_perimeter_phase(theta, 40, 4, 45), theta, atol=1e-13)

    def test_saved_advanced_polygon_and_new_specs_remain_distinct(self):
        old = normalize_params({"polygon_sides": 4, "polygon_roundness": 0.62})
        self.assertEqual(old.get("cross_section"), "legacy")
        self.assertEqual((old["polygon_sides"], old["polygon_roundness"]), (4, 0.62))
        self.assertEqual((old["section_sides"], old["section_corner_mm"]), (4, 5))
        for invalid, expected in ((2, 3), (7, 6)):
            p = straight(invalid, -3)
            self.assertEqual((p["cross_section"], p["section_sides"], p["section_corner_mm"]),
                             ("rounded_polygon", expected, 0))
        examples = [x["params"] for x in BUILTIN_PRESETS if x["params"].get("cross_section") == "rounded_polygon"]
        self.assertTrue(any(p["textures"]["ribbed"]["enabled"] for p in examples))
        self.assertTrue(any(not any(t["enabled"] for t in p["textures"].values()) for p in examples))

    def test_folded_petals_declines_polygon_without_losing_selection(self):
        p = straight(textures={"geometric": {"enabled": True, "pattern": "folded_petals"}})
        self.assertEqual(p.get("cross_section"), "rounded_polygon")
        for generate in (generate_vase_mesh, generate_saucer_mesh):
            with self.assertRaisesRegex(ValueError, "(?i)round|circular"):
                generate(p)

    def test_mesh_contains_actual_vertices_at_each_twisted_sharp_corner(self):
        for sides in range(3, 7):
            p = straight(sides, 0, global_twist_deg=37)
            mesh = generate_vase_mesh(p)
            for height in (0, 19, 60):
                ring = mesh.vertices[np.isclose(mesh.vertices[:, 2], height), :2]
                extent = 40 / math.cos(math.pi / sides)
                for j in range(sides):
                    angle = math.pi * (2*j+1) / sides - math.radians(37) * height / 60
                    vertex = extent * np.array([math.cos(angle), math.sin(angle)])
                    self.assertLess(np.linalg.norm(ring - vertex, axis=1).min(), 1e-4, (sides, height, j))

    def test_inner_wall_and_matching_tray_true_parallel_offsets(self):
        check = topology.TestGeometryManifold(methodName="runTest")
        for sides in range(3, 7):
            p = straight(sides)
            vase, tray = generate_vase_mesh(p), generate_saucer_mesh(p)
            alpha = math.pi / sides
            center_distance = 35 / math.cos(alpha)
            for mesh, z, face, corner in ((vase, 60, 37, center_distance + 2),
                                          (tray, p["saucer"]["floor_thickness_mm"], 46, center_distance + 11)):
                ring = mesh.vertices[np.isclose(mesh.vertices[:, 2], z), :2]
                for point in ([face, 0], corner * np.array([math.cos(alpha), math.sin(alpha)])):
                    self.assertLess(np.linalg.norm(ring - point, axis=1).min(), 1e-4, (sides, z, point))
                bbox_x = 0 if sides % 2 == 0 else (35 - center_distance) / 2
                check.assert_strict_2_manifold(mesh, str((sides, z)), expected_genus=0, expected_bbox_center_x=bbox_x)

    def test_twisted_vase_clears_tray_during_vertical_insertion(self):
        p = straight(4, 0, global_twist_deg=180, saucer={"clearance_mm": 3, "rim_height_mm": 15,
                     "floor_thickness_mm": 2, "inner_ribs_height_mm": 0, "match_vase_texture": False})
        vase = generate_vase_mesh(p)
        tray = generate_saucer_mesh(p)
        floor = p["saucer"]["floor_thickness_mm"]
        # The inner ring just below the rounded lip is the second ring at this height.
        z = 15 - p["saucer"]["wall_thickness_mm"] / 2
        rings = tray.vertices[np.isclose(tray.vertices[:, 2], z), :2].astype(float)
        outer, inner = np.split(rings, 2)
        self.assertGreater(outer[:, 0].max(), inner[:, 0].max())
        seated = vase.vertices[vase.vertices[:, 2] <= z-floor, :2].astype(float)
        self.assertGreater(seated[:, 0].max(), 54.64)
        # The convex opening must contain every lower slice with the selected clearance.
        edges = np.roll(inner, -1, axis=0) - inner
        normals = np.stack((edges[:, 1], -edges[:, 0]), axis=1)
        normals /= np.linalg.norm(normals, axis=1)[:, None]
        clearance = (inner * normals).sum(axis=1) - (seated @ normals.T).max(axis=0)
        self.assertGreaterEqual(float(clearance.min()), 3 - 1e-4)

    def test_overhang_clamp_limits_world_space_slopes_on_twisted_corners(self):
        p = straight(3, 0, global_twist_deg=180, auto_clamp_overhang=True,
                     max_safe_overhang_deg=35, print_mode="spiral_vase")
        mesh = generate_vase_mesh(p)
        # Intersect the triangle edges of every printed outer ring with the fixed +X ray.
        profile = []
        for height in range(61):
            points = mesh.vertices[np.isclose(mesh.vertices[:, 2], height), :2]
            points = points[np.linalg.norm(points, axis=1) > 1]
            next_points = np.roll(points, -1, axis=0)
            cuts = (points[:, 1] <= 0) & (next_points[:, 1] > 0)
            start, end = points[cuts], next_points[cuts]
            x = start[:, 0] - start[:, 1] * (end[:, 0] - start[:, 0]) / (end[:, 1] - start[:, 1])
            profile.append(x.max())
        self.assertLessEqual(np.abs(np.diff(profile)).max(), math.tan(math.radians(35)) + 1e-5)

    def test_fluted_wall_keeps_clearance_from_adjacent_outer_ribs(self):
        p = straight(corner=4, resolution_angular=160, textures={"waves": {"enabled": False},
                     "ribbed": {"enabled": True, "depth_mm": 4, "count": 16, "twist_deg": 0}})
        mesh = generate_vase_mesh(p)
        ring = mesh.vertices[np.isclose(mesh.vertices[:, 2], 30), :2].astype(float)
        outside, inside = np.split(ring, 2)
        edges = np.roll(outside, -1, axis=0) - outside
        delta = inside[:, None, :] - outside
        fraction = np.clip((delta * edges).sum(axis=2) / (edges * edges).sum(axis=1), 0, 1)
        gap = np.linalg.norm(delta - fraction[..., None] * edges, axis=2).min(axis=1)
        np.testing.assert_allclose(gap, 3, atol=2e-5)

    def test_ribs_follow_face_distance_even_on_twisted_shape(self):
        p = straight(corner=0, global_twist_deg=30,
                     textures={"waves": {"enabled": False}, "ribbed": {"enabled": True, "depth_mm": 2,
                     "count": 16, "twist_deg": 0, "duty_cycle": 0.5, "sharpness": 1}})
        plain = straight(corner=0, global_twist_deg=30)
        _, theta, rows = evaluate_radius_grid(p, 3, 720)
        delta = rows[1] - evaluate_radius_grid(plain, 3, 720)[2][1]
        # Material x=40, perimeter 320, pitch 20. Centers on this half-face are y=10 and 30.
        for y in (10, 30):
            angle = math.atan2(y, 40) - math.radians(15)
            j = int(round(angle / (2*math.pi) * len(theta))) % len(theta)
            self.assertGreater(delta[j], 1.75)
