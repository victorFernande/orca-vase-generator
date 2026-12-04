# Faces slider implementation

Spec: docs/superpowers/specs/2026-12-04-faces-slider-design.md

## Global constraints
- Existing isolated worktree/branch; preserve protected storage plan and all user files.
- Faces integer 3..8 above Silhouette & 2D Curve, page and dock, both profile modes.
- Preserve circle/legacy presets until explicit Faces edit; Lamp remains round/square.
- Ten offline catalogs, threading-only permission, existing discreet support footer.
- Local candidate 1.4.1 and private Homolog_ only; no native install/public release.

## Review focus
- Circle/legacy controls must not silently convert a loaded preset.
- Seven/eight sides must survive every normalizer, saved preset and reopen.
- Keyboard edits, undo and host synchronization must preserve face count.
- Curve profile, tray geometry and printer limits must use actual selected shape.
- Lamp must not gain unsupported polygon choices.

### Task 1: Faces control and complete polygon range
Files: schema.py, presets_catalog.py, studio_ui.py, locales/*.json, tests/test_polygon_sections.py, tests/test_lamp_studio.py, scripts/check_polygon_sections.cjs, tests/test_plugin_bundle_and_bridge.py, version metadata, generated dist and release notes.
Interfaces: existing section_sides field and rounded_polygon geometry; no new stored field or bridge message.
- [x] Extend mesh/topology tests to 7/8; assert canonical/fallback normalization and real controller persistence of eight-sided Vase.
- [x] Add browser regression for visible Faces slider before heading, 3..8 integer bounds, range/number/keyboard changes, curve mode, undo, circle preservation and Lamp hiding; observe RED.
- [x] Expand Vase limits; add slider using existing gesture/persistence pipeline and localized labels; keep nonpolygon numeric field blank.
- [x] Run focused tests and browser checks GREEN; build 1.4.1 with --no-install, preserving prior distributions.
- [x] Run full suite, publisher and actual archive/geometry verification; record screenshots and hashes.
- [x] Commit only task files; one independent review of this task diff. Address material findings with RED/GREEN.
- [ ] Publish verified private Homolog_ candidate and confirm actual visibility/risk; preserve official listing.

