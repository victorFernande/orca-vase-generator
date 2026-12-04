# Polygon vases and LED table lamp Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans. Tasks use TDD and each ends in a tested commit.

**Goal:** Deliver a complete offline Vase Studio 1.4.0 candidate with rounded 3–6-sided vases/trays and the approved USB LED table-lamp mode.

**Architecture:** Shared parametric contours; separate manifold Lamp generator; existing controller, WebGL view, storage and multi-object exporters. Legacy numerical branches remain untouched. Lamp preview consumes Python-generated mesh data with request-version guarding.

**Tech Stack:** Python 3.12+, NumPy, inline JavaScript/WebGL2, unittest and existing browser validation scripts.

**Spec:** docs/superpowers/specs/2026-12-02-polygon-lamp-design.md

## Global Constraints

- Base commit d337f6ac9cb9068a90f9bc8869fa0110d099c3af, official 1.3.5.
- Preserve original presets' vertices/triangles/normals byte-for-byte and all user state.
- Preserve ten offline languages and page/dock functionality.
- No new dependencies, automatic network requests, filesystem/process grants or changes to native permission state. Declared permissions remain threading=True only.
- Package executable Python/HTML/JS source stays readable. Never use test-only fake host code in runtime distribution.
- No native installation or public GitHub/Cloud release. Existing private Homolog_Orca Vase Studio may receive the tested candidate.
- Keep discreet support link at UI footer and last in Cloud description; ordinary browser audit applies.
- Add Roman_SET credit only for the square-vase idea, linked to https://cloud.orcaslicer.com/app/user/Roman_SET.
- Full suite command uses Python 3.12 with PYTHONPATH=src plus the existing Orca cp312 package directory; never install into host to run tests.
- Follow test-driven-development: reproduce missing behavior RED, implement, focused GREEN, full suite before committing. Redirect verbose output to .superpowers task workspace.

## Review Focus

- Legacy parameters/presets must never be reinterpreted as the new polygon branch.
- Thin walls, maximum fillets and twisted textured polygon corners must not intersect or produce open/degenerate meshes.
- Cable and rigid outlet must fit under assembled shade, with actual radial-vs-diametral clearance.
- Stale previews, rapid mode switches and two WebViews must not apply wrong-mode meshes or overwrite another mode's saved settings.
- Lamp send/export must never inherit spiral settings or silently mutate active process/other objects.

### Task 1: Rounded polygon bodies, matching trays and shared section UI

**Files:** Create src/vase_studio/cross_sections.py; modify schema.py, mesh_generator.py, presets_catalog.py, studio_ui.py, scripts/build_and_install.py and locales; add tests/test_polygon_sections.py and focused JS parity coverage.

**Interfaces:**
- New params: cross_section='legacy'|'rounded_polygon' (default legacy), section_sides integer 3..6 (default4), section_corner_mm float>=0 (default5.0). Legacy polygon_sides/polygon_roundness keep all old semantics.
- object_mode='vase'|'lamp' default vase is reserved for integration; this task need not expose Lamp controls.
- cross_sections.rounded_polygon_radius(theta, apothem, sides, corner_mm) -> numpy array broadcast to theta/apothem, finite positive radial boundary. Equivalent JS helper must use same equations. rounded section keeps apothem a and uses corner r capped at a.
- For n=4, a=40,r=5, radius(0)=40 and radius(pi/4)=(35*sqrt(2)+5); r=40 becomes circle radius40. For r=0 use exact regular-polygon planes, no artificial corner clipping.
- Uniform-perimeter phase helper may be added to this module; new-texture angle uses this to avoid clustered ribs on faces/corners. Document the helper consumed by later geometry.
- generate_vase_mesh and generate_saucer_mesh keep signatures. New branch supports true inner contour offset, existing vertical profile/twist/textures and matching polygon tray clearances. Legacy path untouched.
- UI direct shape choices: Circular, Triangular, Square, Pentagonal, Hexagonal plus Advanced polygon for old customized polygons. Existing saved polygon4 stays old customized polygon, never silently new square. New corner radius is mm, old roundness remains available only for old path. English keys localized in all ten catalogs.
- Add at least new plain/canelled polygon vase examples without changing old preset parameters/IDs. Tests must select the original12 by IDs instead of loosening their mesh fixtures.

- [ ] Write tests for analytic section values above, shape count3..6, zero/max fillet, wall/tray clearance, sharp-corner tessellation, texture/twist, preset normalization and legacy fixture bytes. Run and retain expected RED output.
- [ ] Implement core section equations and bodies/trays. Acknowledge folded_petals incompatibility explicitly; never silently switch a saved cross_section to legacy.
- [ ] Add equivalent JS helper and shape controls using existing theme/layout. Adapt new-section normals/UV/perimeter placement without changing old branch results.
- [ ] Add modules to single-file bundle module order and wheel smoke. Move the planned version bump here so source/HTML and regenerated packages can be tested coherently: set project/plugin/__init__/build/test metadata to1.4.0 and commit current generated .py/_any.py/new1.4.0 wheel. These are unpublished intermediate candidate artifacts. Preserve historical1.3.4/1.3.5 wheels byte-for-byte from official base d337f6a after build cleanup.
- [ ] Run focused polygon tests, existing geometric/browser parity coverage and full unittest suite. Check no install. Commit only this task's files.
- [ ] Write full report with RED/GREEN commands/results, exact exposed interfaces, commit and concerns to the task report path supplied by coordinator.

### Task 2: Complete manifold LED base and open diffuser shade

**Files:** Create src/vase_studio/lamp_geometry.py and tests/test_lamp_geometry.py; extend schema.py defaults/normalization and presets fallback normalization for lamp; update build module order. Do not modify UI/controller/exporters yet.

**Interfaces:**
- object_mode='lamp' selects new behavior downstream; cross_section legacy with polygon_sides=0 means round, rounded_polygon with section_sides=4 means square. Other Lamp shapes rejected with explanation.
- lamp dict: module_diameter_mm, module_height_mm, outlet_width_mm, outlet_height_mm, outlet_length_mm start None (required measured positive finite dimensions; outlet_length may be zero if no rigid projection). These outlet dimensions cover the larger cable/rigid strain-relief envelope. fit_clearance_mm default0.25 RADIAL, shade_wall_mm default1.2, base_floor_mm default3.2, base_margin_mm default5, collar_height_mm default5, seat_thickness_mm default2. All geometric values must be finite and within space available; report invalid measurements rather than silently substitute a hardware size.
- LampMeshes dataclass: base:MeshData, shade:MeshData, shade_z_mm:float (assembled shade offset), info:dict of documented geometric dimensions. Material parts each have finite vertices, correctly oriented closed manifold faces and positive volume, no overlapping closed sub-solids used to fake union.
- generate_lamp_meshes(params:dict, layer_height_mm:float=.2)->LampMeshes is authority for both full export and lower tessellation previews. validate_lamp_params(params)->dict normalized or ValueError useful reason.
- Round LED rests in top-facing pocket with diameter D+2*clearance; pocket floor has requested thickness. Base height provides module/outlet envelope; radial channel stays open to exterior and through any collar area. Hidden circular collar with removable gravity-fit shade, female diameter = male diameter+2*clearance. Assembled shade must not cover/pinch outlet/cable. Use polygon/circle base footprint to match shade form, with enough room or reject.
- Shade top OPEN, continuous hollow diffuser wall, lower mounting opening/annular seat; no full gardening floor, drainage, saucer or spiral cap. Only compatible relief patterns; folded_petals unavailable. Respect requested minimum wall and reject self-intersections at aggressive dimensions.
- Emit all meshes with own minZ=0; shade_z_mm is assembly only, never baked into printable mesh coordinates. info documents collar dimensions, pocket dimensions and cable envelope for real validation.

- [ ] Write failing tests using EXAMPLE dimensions D60,H8,outletW8,H5,L12 (test fixture only, never product default). Assert pocket diameter60.5 for0.25radial clearance and female-male diametral difference0.5.
- [ ] Test manifold edges/orientation/volume, actual pocket/floor/channel bounds, cable envelope in assembled geometry, round and square forms, top opening, minimum walls, invalid/blank/nonfinite sizes, oversized kit vs shade, mode constraints and no source/legacy regression.
- [ ] Implement geometry with proper shared topology. Use existing MeshData/_MeshBuilder or focused helper interfaces; triangulation details may be engineered but document them. Do not add external boolean libraries.
- [ ] Verify focused tests, build smoke and full suite, then commit. Restore historical wheels after no-install build. Write report with interfaces/RED/GREEN/evidence and limitations; no physical kit has been tested.

### Task 3: Full product integration, ten languages, packaging and credits

**Files:** Modify plugin_main.py, studio_ui.py, schema/presets as needed, exporters.py, all10locale files, scripts/build_and_install.py/check scripts, __init__/pyproject, README, CHANGELOG and new1.4.0 release/Cloud description docs; add integration/UI behavior tests.

**Consumes:** Task1 normalized section fields and generation; Task2 generate_lamp_meshes and LampMeshes. Preserve their public signatures unless an evidence-backed ruling is recorded.

**Produces:** Complete page/dock Vase/Lamp mode, persisted presets and current-state separation, assembled/printable preview, named exports/send and1.4.0 candidate distributions.

- [ ] Write failing real-boundary tests for per-mode persistence, disk roundtrip/reload, current shape/kit restoration in page+dock, actual generated2part exports/3MF contents, bed arrangement, spiral-mode send refusal without any preset transaction and no stale preview acceptance.
- [ ] Mode selector shows Lamp-only Model/Base/LED controls, shape round/square only, module measurement fields and adjustable wall/clearance. Missing dimensions prevent Lamp generation/export with localized useful prompts. Existing Vases and 3–6shape UI continue working. Modes do not overwrite another mode's parameters.
- [ ] Lamp preview uses backend-generated lower tessellation meshes through a documented bridge action, request id, latest-response handling and debouncing. Do not recompute heavy meshes on every slider event in host UI thread. Reuse existing worker/post pattern; UI remains responsive, stale geometry never replaces a newer mode. Assembled vs print-parts uses returned assembly offset vs arranged Z=0 transforms. Verify real UI, not only markup strings.
- [ ] Export base+shade as separate named STL files or a single3MF with two objects; selected part supported. Use actual mesh extents for bed checks; no scaling or overlap. Native Lamp send does NOT call preset begin_update/commit. If active spiral mode, refuse with guidance and retain project. Standalone Lamp3MF has explicit non-spiral project settings; legacy Vase settings unchanged.
- [ ] Persist additive new fields in host storage, including fallback preset normalizer and mode-specific working settings. Old presets default legacy Vase with no altered geometry; no permission changes.
- [ ] Add default Lamp examples (round/square) as parameter templates that still require real kit measurements. Translate all new controls, errors, statuses, preset descriptions and credits using the ten existing offline catalogs. Keep discretionary support link footer in both views.
- [ ] Add linked Roman_SET thanks for square idea to README PT/EN, changelog/release notes all10languages and prepared PT/EN Cloud description; preserve existing content/languages, support link LAST. Do not add an intrusive UI banner.
- [ ] Confirm metadata consistently remains1.4.0 and regenerate the final candidate from all features. Preserve prior1.3.4/1.3.5 wheels byte-for-byte from official base d337f6a; build readable .py/_any.py/wheel with --no-install. Run publisher tests, whole suite, multilingual page+dock and actual geometry/export browser checks. Expand those checks with Lamp/polygon cases, including render sanity, console errors, invalid measurement and shape compatibility behavior. No native installation.
- [ ] Capture evidence and candidate SHA manifest. Commit tested complete implementation and write report. Coordinator will dispatch task review then whole-branch review before private homologation.

## Final validation and delivery

- [ ] Review full branch against approved design including late3–6side request/credit; fix actionable findings with reproduction tests.
- [ ] Upload only verified candidate to existing private Homolog_Orca Vase Studio UUID5049e406-7340-44b3-831f-f196efb4f15d; verify private switch/name/version and actual security result. Preserve public1.3.5 and other plugins.
- [ ] Document exact test results, artifacts/hashes, private URL/risk and absence of physical validation. Keep source/worktree available; no public release or native installation.
