/* Offline Chromium / real Python controller bridge, including reordered delivery. */
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const {spawnSync} = require('node:child_process');
const {chromium} = require(process.env.ORCA_PLAYWRIGHT_MODULE || 'playwright');
const root = path.resolve(__dirname, '..');
const output = path.join(root, 'test-output', 'lamp-studio');
fs.mkdirSync(output, {recursive:true});
const python = process.env.ORCA_TEST_PYTHON || 'python';

function backend(action, storage, input) {
  const program = `
import json,sys,threading
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, 'src')
from vase_studio import plugin_main as p
request=json.load(sys.stdin)
with patch.object(p, '_resolve_storage_dir', return_value=Path(sys.argv[2])):
 c=p.VaseStudioController()
 if sys.argv[1]=='html':
  print(json.dumps(p.get_studio_html(request['view'],c.build_initial_context(request['view']))))
 elif sys.argv[1]=='config':
  messages=[]
  view=request['view']
  c.handle_message({'type':'ready','mode':view},messages.append,view)
  capability=p.VaseStudioDockCapability(c)
  assert capability.save_config(json.dumps(request['config']))
  print(json.dumps([m for m in messages if m['type']=='working_updated']))
 elif sys.argv[1]=='reopen':
  print(json.dumps(c.current_params))
 else:
  results=[]
  done=threading.Event()
  def post(m):
   results.append(m)
   done.set()
  c.handle_message(request,post,request.get('mode','page'))
  if request['type']=='lamp_preview':
   assert done.wait(10)
  print(json.dumps(results))
`;
  const res = spawnSync(python, ['-B','-W','error','-c',program,action,storage], {
    cwd:root, input:JSON.stringify(input), encoding:'utf8', maxBuffer:32*1024*1024});
  assert.equal(res.status,0,res.stderr);
  return JSON.parse(res.stdout);
}

(async () => {
  const browser = await chromium.launch({headless:true, executablePath:process.env.ORCA_CHROMIUM_EXECUTABLE || undefined});
  const errors = [];
  const storage = fs.mkdtempSync(path.join(output,'session-'));
  try {
    for (const view of ['page','dock']) {
      const page = await browser.newPage({viewport:view==='page'?{width:1560,height:950}:{width:440,height:950}});
      page.on('pageerror', e=>errors.push(String(e)));
      page.on('console', m=>{if(m.type()==='error')errors.push(m.text());});
      await page.evaluate(() => {
        window.requests=[];
        window.orca={postMessage:m=>window.requests.push(m),onMessage:cb=>window.deliver=cb};
      });
      await page.setContent(backend('html',storage,{view}));
      const state = () => page.evaluate(()=>VaseStudioMath.state.params);
      const dispatch = async (type) => {
        const msg = await page.evaluate(t=>window.requests.filter(m=>m.type===t).at(-1),type);
        assert(msg,'Missing bridge message '+type);
        const responses=backend('message',storage,{...msg,mode:view});
        for (const response of responses) await page.evaluate(m=>deliver(m),response);
        return responses.at(-1);
      };
      assert.equal(await page.locator('#object-mode').count(),1,'Object mode control');
      if(view==='page') {
        const changes=backend('config',storage,{view,config:{default_print_mode:'spiral_vase',
          auto_configure_slicer:false,stl_always_open_hollow:false}});
        for(const m of changes) await page.evaluate(update=>deliver(update),m);
        const height=page.locator('[data-slider="height_mm"] input[type="number"]');
        await height.fill('148');await height.press('Tab');
        await dispatch('set_working');
        const reopened=backend('reopen',storage,{});
        assert.deepEqual([reopened.height_mm,reopened.print_mode,reopened.auto_configure_slicer,reopened.stl_always_open_hollow],
          [148,'spiral_vase',false,false],'A height edit in an open view must preserve a native configuration save');
        await page.locator('#sel-cross-section').selectOption('5');
        await page.locator('#object-mode').selectOption('lamp');
        await dispatch('switch_object');
        assert.equal((await state()).object_mode,'lamp');
        assert.equal(await page.locator('[data-action="export_stl"]:visible').first().isDisabled(),true);
        await page.locator('#sel-cross-section').selectOption('4');
        for(const [key,val] of Object.entries({module_diameter_mm:36,module_height_mm:8,outlet_width_mm:8,outlet_height_mm:5,outlet_length_mm:0})) {
          const field=page.locator('[data-lamp-field="'+key+'"]');
          await field.fill(String(val));await field.press('Tab');
        }
        await page.waitForFunction(()=>requests.some(m=>m.type==='lamp_preview'));
        const preview=await dispatch('lamp_preview');
        assert(preview.ok,JSON.stringify(preview.message));
        const assembled=await page.evaluate(()=>VaseStudioMath.state.clientMetrics.dims.slice());
        assert(await page.evaluate(()=>Boolean(document.querySelector('#gl-canvas').getContext('webgl2'))));
        const probe=await page.evaluate(async () => {
          const canvas=document.querySelector('#gl-canvas'), gl=canvas.getContext('webgl2');
          // Read the composited canvas during a real render frame.
          document.querySelector('#btn-vp-spin').click();
          await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
          const pixels=new Uint8Array(gl.drawingBufferWidth*gl.drawingBufferHeight*4);
          gl.readPixels(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
          document.querySelector('#btn-vp-spin').click();
          let count=0;
          for(let i=0;i<pixels.length;i+=4) if(pixels[i+1]>90 && pixels[i+1]>pixels[i]*1.5) count++;
          return count;
        });
        assert(probe>1000,'Rendered diffuser should cover many teal pixels');
        const oldPreview = {...preview, shade_z_mm:9999};
        const field=page.locator('[data-lamp-field="module_height_mm"]');
        await field.fill('10'); await field.press('Tab');
        await page.waitForFunction(id=>requests.filter(m=>m.type==='lamp_preview').at(-1).request_id!==id,preview.request_id);
        await page.evaluate(m=>deliver(m),oldPreview);
        assert(await page.locator('[data-action="export_3mf"]:visible').first().isDisabled(),
          'A stale response must not enable export while a newer preview is pending');
        await dispatch('lamp_preview');
        await page.locator('#lamp-layout').selectOption('print');
        const placed=await page.evaluate(()=>VaseStudioMath.state.clientMetrics.dims.slice());
        assert(assembled[2]>placed[2] && placed[0]>assembled[0]);
        await page.locator('[data-action="export_3mf"]:visible').first().click();
        const exported=await dispatch('export_file');
        assert(exported.ok && fs.statSync(exported.path).size>20000);
        await page.screenshot({path:path.join(output,view+'.png')});
        await page.locator('#object-mode').selectOption('vase');
        await dispatch('switch_object');
        await page.evaluate(m=>deliver(m),preview);
        assert.equal((await state()).section_sides,5);
        assert.equal((await state()).object_mode,'vase');
        await page.locator('#object-mode').selectOption('lamp');
        await dispatch('switch_object');
      }
      assert.equal((await state()).lamp.outlet_length_mm,0);
      assert.equal((await state()).section_sides,4);
      for (const code of ['en','pt','de','es','fr','it','ru','cs','zh','ja']) {
        await page.locator('#lang-select').selectOption(code);
        const label=await page.locator('label[for="lamp-module_diameter_mm"]').textContent();
        assert(label && (code==='en'||label!=='Module diameter'),code+' untranslated module label');
      }
      if(view==='dock') {
        await page.waitForFunction(()=>requests.some(m=>m.type==='lamp_preview'));
        const valid=await dispatch('lamp_preview');
        assert(valid.ok);
        await page.screenshot({path:path.join(output,view+'.png')});
        const fitted=await state();
        Object.assign(fitted,{cross_section:"legacy",polygon_sides:0,height_mm:80,use_custom_profile:true,
          profile_points:[[0,40],[1,40]],resolution_angular:240,resolution_vertical:60});
        fitted.lamp.module_diameter_mm=66.55;
        await page.evaluate(params=>deliver({type:'working_updated',params}),fitted);
        await page.waitForFunction(id=>requests.filter(m=>m.type==='lamp_preview').at(-1).request_id!==id,valid.request_id);
        const fine=await dispatch('lamp_preview');
        assert(fine.ok,'Valid selected-resolution collar should enable export');
        assert(await page.locator('[data-action="export_stl"]:visible').first().isEnabled());
        const bad=await state();
        bad.cross_section='rounded_polygon'; bad.section_sides=3;
        await page.evaluate(params=>deliver({type:'working_updated',params}),bad);
        await page.waitForFunction(id=>requests.filter(m=>m.type==='lamp_preview').at(-1).request_id!==id,fine.request_id);
        const invalid=await dispatch('lamp_preview');
        assert.equal(invalid.ok,false);
        assert.equal((await state()).section_sides,3);
        assert(await page.locator('[data-action="export_stl"]:visible').first().isDisabled());
      }
      await page.close();
    }
    assert.deepEqual(errors,[]);
    console.log('PASS page/dock, ten languages, real backend preview + project, disk reload, stale response');
  } finally {await browser.close(); fs.rmSync(storage,{recursive:true,force:true});}
})().catch(err=>{console.error(err);process.exitCode=1;});
