"""Polar boundaries of regular polygons with tangent circular corner fillets."""
from __future__ import annotations

import math


def _polygon_sector(theta, apothem, sides, corner_mm):
    import numpy as np

    half = math.pi / sides
    angle = np.asarray(theta, dtype=np.float64)
    a = np.asarray(apothem, dtype=np.float64)
    r = np.clip(corner_mm, 0.0, a)
    local = (angle + half) % (2 * half) - half
    u = np.abs(local)
    # In the sector adjacent to +X the face ends at (a, straight).
    straight = (a - r) * math.tan(half)
    on_face = a * np.tan(u) <= straight
    center = (a - r) / math.cos(half)
    delta = half - u
    distance = center * np.sin(delta)
    arc_radius = center * np.cos(delta) + np.sqrt(np.maximum(0, (r - distance) * (r + distance)))
    radius = np.where(on_face | (r == 0), a / np.cos(u), arc_radius)
    return angle, half, local, u, a, r, straight, on_face, radius


def rounded_polygon_radius(theta, apothem, sides, corner_mm):
    """Distance to the boundary in mm. The face normal at zero points along +X."""
    return _polygon_sector(theta, apothem, sides, corner_mm)[-1]


def polygon_perimeter_phase(theta, apothem, sides, corner_mm):
    """Unwrapped azimuth proportional to contour length, zero at the +X face center."""
    import numpy as np

    angle, half, local, u, a, r, straight, on_face, radius = _polygon_sector(theta, apothem, sides, corner_mm)
    arc_normal = np.arctan2(radius * np.sin(u) - straight, radius * np.cos(u) - (a - r))
    length = np.where(on_face | (r == 0), a * np.tan(u), straight + r * arc_normal)
    return angle - local + np.sign(local) * half * length / (straight + half * r)


def polygon_ring_count(requested, sides):
    """Include every face midpoint and every corner bisector in a manufacturing ring."""
    period = 2 * sides
    return period * math.ceil(requested / period)


def inset_polygon_ring(radii, thickness, min_bore):
    """First contact of each ray with a thickness-radius disk swept along the outer edges.

    The input is a uniformly spaced angular ring in CCW order. The inset of a
    fluted contour includes both offset straight segments and arcs at reentrant
    corners. A small central bore is retained for profiles thinner than the wall.
    """
    import numpy as np

    count = len(radii)
    step = 2 * math.pi / count
    min_distance = radii.min() * math.cos(step / 2)
    reach = math.ceil(math.asin(min(1, thickness / min_distance)) / step) + 1
    offsets = np.arange(-reach, reach + 1)
    indices = (np.arange(count)[:, None] + offsets) % count
    neighbours = radii[indices]
    x = neighbours * np.cos(offsets * step)
    y = neighbours * np.sin(offsets * step)
    # First contact with an endpoint disk.
    root = np.sqrt(np.maximum(0, thickness**2 - y*y))
    disks = np.where((np.abs(y) <= thickness) & (x + root >= 0), x - root, np.inf)
    # First contact with an inward-offset segment, including its full projection.
    dx, dy = np.diff(x, axis=1), np.diff(y, axis=1)
    length = np.hypot(dx, dy)
    sx = x[:, :-1] - thickness * dy / length
    sy = y[:, :-1] + thickness * dx / length
    hit = np.divide(-sy, dy, out=np.full_like(dy, -1), where=np.abs(dy) > 1e-12)
    segments = np.where((hit >= 0) & (hit <= 1), sx + hit * dx, np.inf)
    return np.maximum(min_bore, np.minimum(disks.min(axis=1), segments.min(axis=1)))
