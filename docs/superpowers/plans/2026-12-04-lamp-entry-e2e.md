# Lamp entry E2E correction

Spec: docs/superpowers/specs/2026-12-04-lamp-entry-e2e-design.md

## Global constraints
- Native project/other plugins and user files preserved; no print starts.
- Example kit36/8/8/5/0mm, explicit example guidance; measured and partial kits preserved.
- Missing imports stay invalid; old all-blank working kit may receive preview examples.
- Camera fits first preview and part/layout changes; ordinary edits preserve orbit.
- Ten offline catalogs, no new deps/grants, support footer remains discreet.
- New1.4.2; old1.4.1 tag never rewritten; keep its draft unpublished.

### Task 1: Preview defaults, visible validation and camera
Files: presets_catalog.py, plugin_main.py, studio_ui.py, locales/*.json, tests/test_lamp_studio.py, scripts/check_lamp_studio.cjs; version/package/docs.
- [ ] Pin sample preset/default migration and measured/partial preservation with failing controller tests.
- [ ] Reproduce missing-guide and clipped-camera behavior in actual Python-backed browser E2E. Camera RED already projects maxX1.98/maxY4.21 outside the viewport.
- [ ] Seed sample measurements in Lamp presets; migrate only wholly unconfigured working kits; keep canonical/fallback missing import validation strict.
- [ ] Add high-visibility guidance for invalid/empty previews and localized example note; fit first/part/layout preview only.
- [ ] Run E2E page/dock (examples, empty/recovery, camera, real export), full Python/publisher and package audits. Build1.4.2 without changing other installs.
- [ ] One scoped independent review. Verify private Cloud risk; update existing native plugin and test the corrected interface while preserving the open project.
- [ ] New PR, CI, merge,1.4.2 tag/release, exact artifact/receipt checks, official listing description/risk. Original publication authorization persists.

