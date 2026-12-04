# Vase Studio 1.4.0 — approved polygon and lamp design

Approved in the conversation on 2026-12-02; user then said "Pode fazer então".

## Intent

Extend the SAME Orca Vase Studio with regular triangular, square, pentagonal and hexagonal vases (3–6 sides), genuinely rounded corners, matching trays, and a table-lamp mode. Preserve the official 1.3.5 behavior, all original preset mesh bytes, user data, page/dock workflows and ten offline languages. Deliver a tested candidate to the existing private Homolog_Orca Vase Studio listing; do not release new public GitHub/Cloud versions as part of this implementation.

## Approved product decisions

- Table lamp, not pendant or socket-based lighting.
- Ready-made round USB LED pucks with inline cable switch, as in the user image; no identified vendor/model or measured dimensions.
- Separate base and removable shade; LED faces upward from the base.
- ONLY a continuous diffuser shade, TOP OPEN. No cutout patterns.
- Round or rounded-square lamp. The 3/5/6-sided addition was requested for vases; do not silently broaden the lamp hardware scope.
- Base/shape-matching tray for polygonal vases, including rounded corners.
- Hidden circular slip fit by gravity between lamp base and shade, adjustable clearance.
- Measurements in mm for the real LED puck and its lateral cable/rigid outlet. Do not invent kit compatibility from the photo.
- Open lateral cable passage so the assembled USB connector/switch need not pass through a closed hole.
- Shade thickness initial 1.2 mm; fit clearance initial 0.25 mm RADIAL (diametral gap = 0.5 mm). Both adjustable, not physically certified.
- Assembled and print-parts previews, separate STLs or a 3MF with named objects, selection of an individual part and separated Z=0 placement on the plate.
- Lamp never automatically changes active slicer/process settings. If the active process is spiral, refuse Lamp send-to-plate with actionable guidance; exporting a self-contained non-spiral 3MF remains possible.
- Each application mode remembers its current settings independently.
- Retain existing folded-petal ribbons in their current circular vase use. Explain incompatible new-shape/lamp combinations instead of silently converting saved work.
- Credit the square-vase suggestion specifically to [@Roman_SET](https://cloud.orcaslicer.com/app/user/Roman_SET): "Agradecimento especial ao @Roman_SET pela ideia de adicionar vasos quadrados ao Vase Studio." Localize in README/release notes/Cloud description where those documents have languages. Do not attribute the Lamp idea to that user.
- Keep https://buymeacoffee.com/victorfernande discreetly in page/dock footers and last in Cloud descriptions, preserving other content/languages. Native ordinary browser-launch audit stays in force.

## Geometry and compatibility

Add explicit new-section fields, independent of legacy polygon_sides/polygon_roundness. The existing algorithm blends polygon toward circle and must remain the old algorithm for saved presets. New shapes use real tangent corner fillets and consistent perimeter texture spacing. Reuse existing height profile, but preserve old branch arithmetic and mesh tessellation exactly. Matching polygon trays use a true clearance offset of the vase base contour, not a circular tray enclosing its vertices.

For new polygons, profile radius means the untextured apothem (inscribed-circle radius); corresponding profile diameter remains 2*apothem. For a square this is the real face-to-face width. For odd-sided shapes label it reference size and show measured external width/depth; do not label it distance between opposite faces. A rounded polygon is the Minkowski sum of a regular polygon with apothem a-r and a circle of radius r. Cap effective r at a at each level.

Lamp generation is distinct from vase gardening floors/drainage/trays. Each printed part is a closed oriented manifold material volume; the shade cavity is open at both ends as appropriate to its mounting ring. The base supports the module without guessing a proprietary snap, screw or adhesive connection. The cable slot includes the larger rigid outlet envelope and must not be pinched by the seated shade. Invalid dimensions produce a useful error, not silent scaling or collision.

Physical fit, stability and optical diffusion require a real kit before claiming compatibility. This project does not simulate optical transmission or infer electrical/thermal/material/power ratings from the photo.

## Architecture decisions

- Python >=3.12, NumPy >=1.26, existing inline offline JS/WebGL; no new dependency, network request or permission.
- New section module consumed by Python geometry and an equivalent inline JS helper for vase preview.
- Dedicated Lamp geometry module consumes normalized parameters and returns base/shade meshes plus assembly offset.
- Lamp preview uses the Python-generated meshes (lower display tessellation) as its authority, avoiding a second independently triangulated Lamp implementation. Version/latest-request handling must prevent stale preview updates. Full-quality exports use the same generator.
- Reuse existing multi-object 3MF writer and native bridge. Keep mode-specific slicer behavior behind an explicit Lamp branch.

## Acceptance

Original complete tests/fixtures remain green and unchanged geometry is byte-identical; rounded 3–6-sided bodies/trays have correct measurements, manifold topology and no degenerate faces; Python/JS section agreement; Lamp pocket/clearance/outlet dimensions and no seated cable collision; all outputs are actual named valid STL/3MF parts and fit the bed or report inability without scaling; no mode leakage or data loss; ten-language page/dock/offline behavior; threading-only declared permission and readable distribution sources. Validate candidate using the private Homolog_ listing and report actual risk. Do not install into the user's Orca or change public release 1.3.5.
