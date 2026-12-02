/* Exercise the offline page and dock with saved legacy polygons and metric sections. */
'use strict';
const assert = require('node:assert/strict');
const {spawnSync} = require('node:child_process');
const {chromium} = require(process.env.ORCA_PLAYWRIGHT_MODULE || 'playwright');
const root = require('node:path').resolve(__dirname, '..');
const source = `
import json,sys
sys.path.insert(0, "src")
from vase_studio.studio_ui import get_studio_html
from vase_studio.schema import normalize_params
p = normalize_params({"polygon_sides": 4, "polygon_roundness": .62, "use_custom_profile": True,
    "profile_points": [[0,40],[1,40]], "resolution_angular": 67, "resolution_vertical": 64,
    "textures":{"waves":{"enabled":False}}})
print(json.dumps({mode:get_studio_html(mode, {"params":p, "lang":"en"}) for mode in ("page","dock")}))
`;
(async () => {
  const packet = spawnSync(process.env.ORCA_TEST_PYTHON || 'python',
    ['-B', '-W', 'error', '-c', source], {cwd:root, encoding:'utf8', maxBuffer:8*1024*1024});
  assert.equal(packet.status, 0, packet.stderr);
  const browser = await chromium.launch({executablePath:process.env.ORCA_CHROMIUM_EXECUTABLE || undefined});
  try {
    for (const [mode, html] of Object.entries(JSON.parse(packet.stdout))) {
      const page = await browser.newPage({viewport:mode === 'page' ? {width:1500,height:900} : {width:420,height:900}});
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      await page.setContent(html);
      await page.waitForFunction(() => window.VaseStudioMath?.state.lastGeoData);
      const select = page.getByLabel('Cross section', {exact:true});
      assert.equal(await select.count(), 1, 'Shape selector missing in ' + mode);
      assert.equal(await select.inputValue(), 'advanced');
      const oldRoundness = page.locator('[data-slider="polygon_roundness"]');
      const corner = page.locator('[data-slider="section_corner_mm"]');
      assert(await oldRoundness.isVisible());
      for (const sides of [3,4,5,6]) {
        await select.selectOption(String(sides));
        assert(await corner.isVisible());
        assert(!(await oldRoundness.isVisible()));
        const state = await page.evaluate(() => {
          const api = window.VaseStudioMath;
          const p = api.state.params;
          return {sides:p.section_sides, section:p.cross_section, dims:api.state.clientMetrics.dims,
            radius:api.evaluateSurfaceRadius(p, 0, Math.PI / p.section_sides)};
        });
        assert.equal(state.section, 'rounded_polygon');
        assert.equal(state.sides, sides);
        assert(Math.abs(state.radius - (35 / Math.cos(Math.PI / sides) + 5)) < 1e-8);
        if (sides === 4) assert(Math.abs(state.dims[0] - 80) < 1e-5);
      }
      await select.selectOption('advanced');
      assert(await oldRoundness.isVisible());
      assert.equal(await oldRoundness.locator('input[type=number]').inputValue(), '0.62');
      await select.selectOption('circle');
      assert(!(await corner.isVisible()));
      assert(!(await oldRoundness.isVisible()));
      assert.deepEqual(errors, []);
      await page.close();
      console.log(mode + ' polygon selection, geometry and legacy roundness OK');
    }
  } finally {
    await browser.close();
  }
})().catch(e => {console.error(e); process.exitCode = 1;});
