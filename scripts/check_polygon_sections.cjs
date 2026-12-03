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
      const fit = await page.evaluate(() => {
        const api = window.VaseStudioMath, state = api.state;
        const params = api.normalizeParams({...state.params, height_mm:60, resolution_vertical:61,
          cross_section:'rounded_polygon', section_sides:4, section_corner_mm:0, lip_bevel_mm:0,
          saucer:{clearance_mm:3, rim_height_mm:15, wall_thickness_mm:2.4, floor_thickness_mm:2,
            inner_ribs_height_mm:0, match_vase_texture:false}});
        state.includeSaucer = true;
        state.saucerLayout = 'nested';
        Object.assign(state.printer,{bed_shape:'rectangular',bed_x:110,bed_y:110});
        const plain = api.buildFullStudioGeometry(params,false);
        let left=Infinity, right=-Infinity;
        for (let i=0; i<plain.parts.length; i++) {
          if (plain.parts[i] === 1) {
            left = Math.min(left, plain.positions[3*i]);
            right = Math.max(right, plain.positions[3*i]);
          }
        }
        const measuredWidth = Math.abs((right-left)-96.6666) < 0.01;
        const rectangular = state.clientMetrics.fitsBed;
        Object.assign(state.printer,{bed_x:97,bed_y:97});
        api.buildFullStudioGeometry(params,false);
        const closeRectangular = state.clientMetrics.fitsBed;
        state.includeSaucer = false;
        Object.assign(state.printer,{bed_shape:'circular',bed_x:100,bed_y:100});
        api.buildFullStudioGeometry(params,false);
        const circular = state.clientMetrics.fitsBed;
        state.includeSaucer = true;
        params.global_twist_deg = 180;
        const mesh = api.buildFullStudioGeometry(params,false);
        const lipZ = 15 - 2.4/2, inner = [], passing = [];
        for (let i=0; i<mesh.parts.length; i++) {
          const x=mesh.positions[3*i], y=mesh.positions[3*i+1], z=mesh.positions[3*i+2];
          if (mesh.parts[i] === 1 && mesh.roles[i] === 1 && Math.abs(z-lipZ) < 1e-4) inner.push([x,y]);
          if (mesh.parts[i] === 0 && mesh.roles[i] === 0 && z <= lipZ) passing.push([x,y]);
        }
        let clearance = Infinity;
        for (let j=0; j<inner.length; j++) {
          const [x,y] = inner[j], [nextX,nextY] = inner[(j+1)%inner.length];
          const dx=nextX-x, dy=nextY-y, length=Math.hypot(dx,dy);
          for (const [vx,vy] of passing) clearance = Math.min(clearance, ((x-vx)*dy-(y-vy)*dx)/length);
        }
        const inserted = inner.length > 0 && passing.some(([x]) => x > 54.64) && clearance >= 3-1e-4;
        return {rectangular, closeRectangular, measuredWidth, circular, inserted};
      });
      assert.deepEqual(fit, {rectangular:true, closeRectangular:true, measuredWidth:true, circular:false, inserted:true},
        'Rectangular tray footprint, circular vase footprint and twisting insertion in ' + mode);
      const sampling = await page.evaluate(() => {
        const api = VaseStudioMath, p = api.normalizeParams({...api.state.params,
          height_mm:160, resolution_vertical:400, resolution_angular:360, cross_section:'rounded_polygon',
          textures:{cellular:{enabled:true}}, auto_clamp_overhang:false});
        const full = evaluateRadiusGrid(p,400,360,true);
        const prefix = evaluateRadiusGrid(p,400,360,true,18);
        const exact = prefix.radii.every((row,i)=>row.every((r,j)=>r===full.radii[i][j]));
        const timings = [];
        for (const fast of [true,false]) {
          const t=performance.now(); api.buildFullStudioGeometry(p,fast);
          timings.push(Math.round(performance.now()-t));
        }
        return {count:prefix.radii.length, exact, timings};
      });
      assert.equal(sampling.count,46,'Tray samples stop just above insertion height');
      assert(sampling.exact,'Tray samples must equal production resolution');
      console.log(mode+' max-resolution interactive/settled milliseconds '+sampling.timings.join('/'));
      await page.close();
      console.log(mode + ' polygon selection, geometry and legacy roundness OK');
    }
  } finally {
    await browser.close();
  }
})().catch(e => {console.error(e); process.exitCode = 1;});
