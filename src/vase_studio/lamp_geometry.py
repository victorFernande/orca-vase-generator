"""Printable LED puck housing and continuous open diffuser, in millimetres."""
from __future__ import annotations

from dataclasses import dataclass
import math

from .cross_sections import polygon_ring_count, rounded_polygon_radius
from .mesh_generator import MeshData, _MeshBuilder, evaluate_radius_grid
from .schema import normalize_params
import numpy as np


@dataclass
class LampMeshes:
    base: MeshData
    shade: MeshData
    shade_z_mm: float
    info: dict


def _lamp_wall_limit(z, angles, outer, thickness):
    """Maximum inner radii guaranteeing 3-D facet-to-facet wall clearance.

    Shrinking XY about the axis sweeps nested triangulated surfaces on the
    fixed angular grid. At each facet the normal travel per unit change of
    XY scale is at least dot(normal_xy, original_xy): under inward scaling
    the horizontal normal component only increases. The minimum is attained
    at a vertex. Restrict the bound to slabs reachable within one thickness
    of either neighbouring inner triangle, including their end rings.
    """
    xy = np.stack((outer * np.cos(angles), outer * np.sin(angles)), axis=-1)
    points = np.concatenate((xy, np.broadcast_to(z[:, None, None], (*outer.shape, 1))), axis=-1)
    a = points[:-1]
    b = np.roll(a, -1, axis=1)
    d = points[1:]
    c = np.roll(d, -1, axis=1)
    supports = []
    for first, second, third in ((a, b, c), (a, c, d)):
        n = np.cross(second - first, third - first)
        n /= np.linalg.norm(n, axis=-1, keepdims=True)
        supports.append(np.minimum.reduce([
            np.sum(n[:, :, :2] * v[:, :, :2], axis=-1) for v in (first, second, third)
        ]).min(axis=1))
    facet_limit = np.minimum(*supports)
    lower = np.maximum(0, np.searchsorted(z, np.r_[z[0], z[:-1]] - thickness) - 1)
    upper = np.minimum(len(facet_limit), np.searchsorted(z, np.r_[z[1:], z[-1]] + thickness, side="right"))
    available = np.array([facet_limit[lo:hi].min() for lo, hi in zip(lower, upper)])
    if np.any(available <= thickness):
        raise ValueError("shade_wall_mm leaves no open diffuser bore. Reduce wall, relief or profile slope.")
    return outer * (1 - thickness / available[:, None])


def _lamp_prepare(params):
    p = normalize_params(params)
    if p["object_mode"] != "lamp":
        raise ValueError("Select lamp object mode.")
    round_shade = p["cross_section"] == "legacy" and p["polygon_sides"] == 0
    square_shade = p["cross_section"] == "rounded_polygon" and p["section_sides"] == 4
    if -1 in (p["polygon_sides"], p["section_sides"]) or not (round_shade or square_shade):
        raise ValueError("Lamp supports round and rounded square shades only.")
    relief = p["textures"]["geometric"]
    if relief["enabled"] and relief["pattern"] == "folded_petals":
        raise ValueError("Folded petals require a vase. Choose a continuous relief for the lamp.")
    lamp = p["lamp"]
    for key, number in lamp.items():
        allow_zero = key == "outlet_length_mm"
        if number is None or number < 0 or (number == 0 and not allow_zero):
            kind = "nonnegative" if allow_zero else "positive"
            raise ValueError(f"Enter a finite {kind} measurement for {key} in mm.")
    clearance = lamp["fit_clearance_mm"]
    pocket = lamp["module_diameter_mm"] / 2 + clearance
    male = pocket + lamp["base_margin_mm"]
    female = male + clearance
    half_slot = lamp["outlet_width_mm"] / 2 + clearance
    if half_slot >= pocket:
        raise ValueError("outlet_width_mm is too wide for the round module pocket.")
    if lamp["collar_height_mm"] + lamp["seat_thickness_mm"] >= p["height_mm"]:
        raise ValueError("collar_height_mm and seat_thickness_mm must leave room for the diffuser.")
    # The output format stores float32 vertices. Avoid vanishing faces or
    # overflowing bounds for measurements too dissimilar to represent together.
    puck_top = lamp["base_floor_mm"] + lamp["module_height_mm"]
    # The user measures the rigid outlet's height, not its vertical offset.
    # Reserve the full envelope even when the lateral exit is at the puck top.
    outlet_top = puck_top + lamp["outlet_height_mm"]
    seat_z = outlet_top + clearance
    assembly_height = seat_z + p["height_mm"]
    if not math.isfinite(assembly_height) or max(assembly_height, female) >= 1e30:
        raise ValueError("Lamp measurements exceed the mesh coordinate range.")
    tolerance = max(assembly_height, female, p["base_diameter_mm"]) * 2e-7
    for key in ("base_floor_mm", "shade_wall_mm", "fit_clearance_mm", "collar_height_mm",
                "seat_thickness_mm", "base_margin_mm", "module_diameter_mm"):
        if lamp[key] <= tolerance:
            raise ValueError(f"{key} is too small for the mesh precision at these dimensions.")
    count = polygon_ring_count(p["resolution_angular"], 4)
    z, theta, shape = evaluate_radius_grid(p, n_theta=count)
    foot = shape[0, 0]
    # Inscribe the male collar. Circumscribe the pocket and female bore so
    # even at preview tessellation a round puck/collar can turn freely.
    facet_factor = math.cos(math.pi / count)
    female_vertex = female / facet_factor
    if male * facet_factor <= pocket / facet_factor + tolerance:
        raise ValueError("base_margin_mm is too thin for the collar at this angular resolution.")
    if female_vertex >= foot - tolerance:
        raise ValueError("The module diameter, base margin and fit clearance exceed the shade footprint.")
    mount_height = lamp["collar_height_mm"] + lamp["seat_thickness_mm"]
    z = np.r_[0, lamp["collar_height_mm"], mount_height + z * ((p["height_mm"] - mount_height) / p["height_mm"])]
    if np.any(np.diff(z.astype(np.float32)) <= 0):
        raise ValueError("Reduce collar_height_mm or seat_thickness_mm, or increase height_mm "
                         "to leave distinct diffuser levels at this vertical resolution.")
    outer = np.vstack((shape[0], shape[0], shape))
    inner = _lamp_wall_limit(z, theta, outer, lamp["shade_wall_mm"])
    if np.any(inner[:2] <= female_vertex + tolerance):
        raise ValueError("shade_wall_mm and the fitted collar need a wider shade footprint or a smaller module diameter.")
    inner[:2] = female_vertex
    info = {
        "module_diameter_mm": lamp["module_diameter_mm"], "module_height_mm": lamp["module_height_mm"],
        "base_floor_mm": lamp["base_floor_mm"], "base_margin_mm": lamp["base_margin_mm"],
        "pocket_diameter_mm": 2 * pocket,
        "pocket_floor_z_mm": lamp["base_floor_mm"],
        "pocket_depth_mm": seat_z + lamp["collar_height_mm"] - lamp["base_floor_mm"],
        "module_top_z_mm": puck_top, "outlet_envelope_top_z_mm": outlet_top,
        "male_diameter_mm": 2 * male, "female_diameter_mm": 2 * female,
        "collar_height_mm": lamp["collar_height_mm"],
        "fit_clearance_mm": clearance, "shade_wall_mm": lamp["shade_wall_mm"],
        "seat_thickness_mm": lamp["seat_thickness_mm"], "shade_z_mm": seat_z,
        "slot_width_mm": 2 * half_slot, "slot_height_mm": seat_z - lamp["base_floor_mm"],
        "outlet_width_mm": lamp["outlet_width_mm"], "outlet_height_mm": lamp["outlet_height_mm"],
        "outlet_length_mm": lamp["outlet_length_mm"],
        "outlet_end_x_mm": lamp["module_diameter_mm"] / 2 + lamp["outlet_length_mm"],
    }
    return p, info, z, theta, outer, inner


def validate_lamp_params(params: dict) -> dict:
    """Return normalized parameters, or raise ValueError with the failing fit/dimension."""
    return _lamp_prepare(params)[0]


def _lamp_base_contour(radius, corner, half_slot, count):
    """Split one CCW contour at both exact sides of the straight +X slot."""
    def radial(angle):
        if corner is None:
            return np.broadcast_to(radius, np.shape(angle))
        return rounded_polygon_radius(angle, radius, 4, corner)

    if corner is None:
        cut = math.asin(half_slot / radius)
    else:
        # On the first quadrant y increases monotonically, including across
        # the face-to-fillet transition. Choose the first crossing.
        lo, hi = 0., math.pi / 2
        for _ in range(48):
            mid = (lo + hi) / 2
            if radial(mid) * math.sin(mid) < half_slot:
                lo = mid
            else:
                hi = mid
        cut = (lo + hi) / 2

    def interval(start, stop):
        # Include the square corner bisector if this interval crosses it.
        bisector = math.pi / 4
        split = bisector if start + 1e-6 < bisector < stop - 1e-6 else (start + stop) / 2
        return np.r_[np.linspace(start, split, count // 8, endpoint=False),
                     np.linspace(split, stop, count // 8 + 1)]

    front = interval(0, cut)
    side = interval(cut, math.pi / 2)
    back = np.linspace(math.pi / 2, 3 * math.pi / 2, count // 2 + 1)
    angles = np.r_[side[:-1], back[:-1], (2 * math.pi - side[::-1])[:-1],
                   (2 * math.pi - front[::-1])[:-1], front[:-1] + 2 * math.pi]
    arc_end = len(side) * 2 + len(back) - 3
    radii = radial(angles)
    return np.column_stack((radii * np.cos(angles), radii * np.sin(angles))), arc_end


def _lamp_open_strip(builder, a, b):
    """Connect two open, equally sampled arcs with the same winding as add_quad_strip."""
    builder.add_triangles(np.column_stack((a[:-1], a[1:], b[1:])))
    builder.add_triangles(np.column_stack((a[:-1], b[1:], b[:-1])))


def _lamp_shelf(builder, outer, inner):
    """Triangulate between convex coplanar arcs ending on the slot cut planes.

    Advancing one vertex at a time keeps the spoke near a common ray even
    when a wide channel clips very different fractions of the two contours.
    """
    xy = builder.get_vertices_array()[:, :2]
    outer_angle = np.unwrap(np.arctan2(xy[outer, 1], xy[outer, 0]))
    inner_angle = np.unwrap(np.arctan2(xy[inner, 1], xy[inner, 0]))
    faces = []
    i = j = 0
    while i < len(outer) - 1 or j < len(inner) - 1:
        advance_outer = j + 1 == len(inner)
        if i + 1 < len(outer) and j + 1 < len(inner):
            advance_outer = abs(outer_angle[i + 1] - inner_angle[j]) < abs(inner_angle[j + 1] - outer_angle[i])
        if advance_outer:
            faces.append((outer[i], outer[i + 1], inner[j]))
            i += 1
        else:
            faces.append((outer[i], inner[j + 1], inner[j]))
            j += 1
    builder.add_triangles(np.array(faces))


def _lamp_make_base(p, info, foot, count):
    b = _MeshBuilder()
    half_slot = info["slot_width_mm"] / 2
    floor = info["pocket_floor_z_mm"]
    seat = info["shade_z_mm"]
    top = seat + info["collar_height_mm"]
    outer_corner = p["section_corner_mm"] if p["cross_section"] == "rounded_polygon" else None
    outer_xy, end = _lamp_base_contour(foot, outer_corner, half_slot, count)
    male_xy, _ = _lamp_base_contour(info["male_diameter_mm"] / 2, None, half_slot, count)
    pocket_vertex = info["pocket_diameter_mm"] / (2 * math.cos(math.pi / count))
    pocket_xy, _ = _lamp_base_contour(pocket_vertex, None, half_slot, count)

    def ring(xy, z):
        return b.add_vertices(np.column_stack((xy, np.full(len(xy), z))))

    bottom = ring(outer_xy, 0)
    floor_outer = ring(outer_xy, floor)
    floor_pocket = ring(pocket_xy, floor)
    b.add_disk_fan(b.add_vertex(0, 0, 0), bottom, normal_up=False)
    b.add_quad_strip(bottom, floor_outer)
    b.add_disk_fan(b.add_vertex(0, 0, floor), floor_pocket)
    slot = np.r_[end:len(bottom), 0]
    _lamp_shelf(b, floor_outer[slot], floor_pocket[slot])

    # Above the floor the slotted base is a single stepped C-shaped extrusion.
    # Walk from the outer wall up the shoulder/collar and back down the pocket.
    arc = slice(0, end + 1)
    shoulder_outer = ring(outer_xy[arc], seat)
    shoulder_inner = ring(male_xy[arc], seat)
    collar_outer = ring(male_xy[arc], top)
    collar_inner = ring(pocket_xy[arc], top)
    _lamp_open_strip(b, floor_outer[arc], shoulder_outer)
    _lamp_shelf(b, shoulder_outer, shoulder_inner)
    _lamp_open_strip(b, shoulder_inner, collar_outer)
    _lamp_shelf(b, collar_outer, collar_inner)
    _lamp_open_strip(b, collar_inner, floor_pocket[arc])

    # Each cheek is one stepped polygon in an XZ plane, closed against
    # the same indices as the floor, shoulder, collar and pocket.
    for index in (0, -1):
        outside = floor_outer[arc][index]
        inside = floor_pocket[arc][index]
        step = shoulder_inner[index]
        tip = collar_outer[index]
        faces = np.array([[outside, shoulder_outer[index], step], [outside, step, inside],
                          [inside, step, tip], [inside, tip, collar_inner[index]]])
        b.add_triangles(faces if index == 0 else faces[:, ::-1])
    return b.build()


def generate_lamp_meshes(params: dict, layer_height_mm: float = .2) -> LampMeshes:
    """Build independent Z=0 parts. Only the assembly raises the shade by shade_z_mm.

    resolution_angular and resolution_vertical control preview and export detail.
    The measured seat, pocket and cable dimensions are independent of slicer layers.
    """
    if not math.isfinite(layer_height_mm) or layer_height_mm <= 0:
        raise ValueError("layer_height_mm must be finite and positive.")
    p, info, z, theta, outer, inner = _lamp_prepare(params)
    base = _lamp_make_base(p, info, outer[0, 0], len(theta))
    b = _MeshBuilder()
    exterior = [b.add_polar_ring(row, theta, level) for row, level in zip(outer, z)]
    cavity = [b.add_polar_ring(row, theta, level) for row, level in zip(inner, z)]
    b.add_tube_grid(exterior)
    b.add_tube_grid(cavity, reverse=True)
    b.add_quad_strip(exterior[-1], cavity[-1])
    b.add_quad_strip(cavity[0], exterior[0])
    return LampMeshes(base, b.build(), info["shade_z_mm"], info)
