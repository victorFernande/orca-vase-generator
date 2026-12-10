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

async function checkThemeText(browser, view) {
  const storage=fs.mkdtempSync(path.join(output,'theme-'));
  const page=await browser.newPage({viewport:{width:view==='dock'?440:1560,height:950}});
  const results=[];
  try {
    await page.setContent(backend('html',storage,{view}));
    await page.locator('#lang-select').selectOption('en');
    // The native host can inject its document foreground after plugin CSS.
    // Explicit body colors must not leak into plugin titles or field labels.
    await page.addStyleTag({content:'body {color: #333333 !important;}'});
    for(const object of ['vase','lamp']) {
      await page.locator('#object-mode').selectOption(object);
      for(const theme of ['dark','light','dark']) {
        if(await page.locator('html').getAttribute('data-theme')!==theme) await page.locator('#btn-theme').click();
        for(const tab of view==='dock'?['shape','textures']:['page']) {
          if(view==='dock') await page.locator('.dock-tab-btn[data-tab="'+tab+'"]').click();
          const readings=await page.evaluate(()=>{
            const rgba=s=>s.match(/[\d.]+/g).map(Number);
            const over=(fg,bg)=>fg.slice(0,3).map((n,i)=>n*(fg[3]??1)+bg[i]*(1-(fg[3]??1)));
            const lum=c=>c.slice(0,3).map(n=>{n/=255;return n<=0.04045?n/12.92:((n+0.055)/1.055)**2.4;})
              .reduce((v,n,i)=>v+n*[0.2126,0.7152,0.0722][i],0);
            return [...document.querySelectorAll('.brand-title,.card-title,.tex-title-wrap [data-i18n],.lamp-fields label,.lamp-subtitle,.ctrl-label')]
              .filter(el=>el.getClientRects().length&&getComputedStyle(el).visibility!=='hidden')
              .map(el=>{
                const chain=[];for(let p=el;p;p=p.parentElement) chain.unshift(p);
                let bg=[255,255,255];for(const p of chain) bg=over(rgba(getComputedStyle(p).backgroundColor),bg);
                const foreground=getComputedStyle(el).color,fg=over(rgba(foreground),bg);
                const a=lum(fg),b=lum(bg);
                return {text:el.textContent.trim(),foreground,background:bg,contrast:(Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)};
              });
          });
          assert(readings.length>0,'Theme audit must inspect visible controls');
          results.push({object,theme,tab,readings});
          const failed=readings.filter(r=>r.contrast<4.5);
          assert.deepEqual(failed,[],view+' '+object+' '+theme+' '+tab+' text contrast below 4.5:1');
          if(object==='lamp'&&theme==='dark') await page.screenshot({path:path.join(output,view+'-theme-'+tab+'.png')});
        }
      }
    }
  } finally {
    fs.writeFileSync(path.join(output,view+'-theme-contrast.json'),JSON.stringify(results,null,2));
    await page.close();fs.rmSync(storage,{recursive:true,force:true});
  }
}

async function checkGallery(browser, view, storage) {
  const page=await browser.newPage({viewport:{width:view==='dock'?360:1400,height:930}});
  try {
    await page.setContent(backend('html',storage,{view}));
    await page.locator('#lang-select').selectOption('pt');
    await page.locator('#chk-include-saucer').evaluate(el=>el.click());
    if(view==='dock') await page.locator('[data-tab="print"]').click();
    await page.locator('#object-mode').selectOption('lamp');
    if(view==='dock') {
      assert(await page.locator('[data-tab="print"]').isHidden(),'Empty Lamp print tab');
      assert.equal(await page.locator('body').getAttribute('data-dock-tab'),'shape');
      await page.locator('[data-tab="presets"]').click();
    }
    const names=page.locator('.preset-name');
    assert.equal(await names.count(),2);
    assert(await names.evaluateAll(nodes=>nodes.every(n=>n.scrollWidth<=n.clientWidth)), 'PT Lamp names are clipped');
    const choices=page.locator('#presets-grid').getByRole('button');
    assert.equal(await choices.count(),2,'Both Lamp presets must support keyboard selection');
    for(const [index,key,section] of [[1,'Enter','rounded_polygon'],[0,'Space','legacy']]) {
      await choices.nth(index).focus();
      await choices.nth(index).press(key);
      assert.equal(await page.evaluate(()=>VaseStudioMath.state.params.cross_section),section);
    }
    await page.locator('#btn-reset').click();
    await page.locator('#object-mode').selectOption('vase');
    assert(await page.locator('#chk-include-saucer').isChecked(),'Lamp reset cleared Vase tray selection');
  } finally {await page.close();}
}

async function checkActiveEditorControls(browser, view) {
  const storage=fs.mkdtempSync(path.join(output,'active-control-'));
  const page=await browser.newPage({viewport:{width:view==='dock'?440:1500,height:950}});
  const deliver=message=>page.evaluate(m=>window.deliver(m),message);
  const process=msg=>backend('message',storage,{...msg,mode:view})[0];
  const last=type=>page.evaluate(t=>requests.filter(m=>m.type===t).at(-1),type);
  try {
    await page.evaluate(()=>{
      window.requests=[]; window.orca={postMessage:m=>requests.push(m),onMessage:cb=>window.deliver=cb};
    });
    await page.setContent(backend('html',storage,{view}));
    const initial=process({type:'ready'});
    const range=page.locator('[data-slider="height_mm"] input[type="range"]');
    await range.dispatchEvent('pointerdown');
    await range.evaluate(el=>{el.value='154';el.dispatchEvent(new Event('input',{bubbles:true}));});
    const draft=await page.evaluate(()=>VaseStudioMath.state.params.height_mm);
    await deliver(initial);
    const beforeRelease=await page.evaluate(()=>requests.filter(m=>m.type==='set_working').length);
    await range.dispatchEvent('pointerup');
    const write=await last('set_working');
    if(write) await deliver(process(write));
    const height=backend('reopen',storage,{}).height_mm;
    await page.locator('#object-mode').selectOption('lamp');
    await deliver(process(await last('switch_object')));
    const field=page.locator('[data-lamp-field="module_diameter_mm"]');
    await field.fill('39');
    const local=await last('set_working');
    const remote=JSON.parse(JSON.stringify(local));
    remote.params.lamp.module_diameter_mm=47;
    const accepted=process({...remote,request_id:'other-view'});
    assert.equal(accepted.params.lamp.module_diameter_mm,47);
    const refused=process(local);
    assert(refused.conflict);
    await deliver(refused);
    const focused=await field.evaluate(el=>[el===document.activeElement,el.value,VaseStudioMath.state.params.lamp.module_diameter_mm]);
    await field.press('Tab');
    const blurred=await field.inputValue();
    assert.deepEqual({draft,beforeRelease,height,focused,blurred},
      {draft:154,beforeRelease:0,height:154,focused:[true,'47',47],blurred:'47'},view+' active editor controls');
  } finally {await page.close();fs.rmSync(storage,{recursive:true,force:true});}
}

async function checkReorderedEditors(browser) {
  const storage=fs.mkdtempSync(path.join(output,'orders-'));
  const views={};
  const post=(view,msg)=>views[view].evaluate(m=>deliver(m),msg);
  const last=(view,type)=>views[view].evaluate(t=>requests.filter(m=>m.type===t).at(-1),type);
  const deliverRequest=(view,msg)=>backend('message',storage,{...msg,mode:view})[0];
  try {
    for(const view of ['page','dock']) {
      const page=views[view]=await browser.newPage({viewport:{width:view==='dock'?440:1500,height:950}});
      await page.evaluate(()=>{
        window.requests=[]; window.orca={postMessage:m=>requests.push(m),onMessage:cb=>window.deliver=cb};
      });
      await page.setContent(backend('html',storage,{view}));
    }
    for(const [sender,peer,height] of [['page','dock',154],['dock','page',156]]) {
      const config={default_print_mode:sender==='page'?'spiral_vase':'shelled_hollow',auto_configure_slicer:sender!=='page'};
      const [staleInit,staleReport]=backend('message',storage,{type:'ready',mode:sender});
      const sendPage=views[sender], peerPage=views[peer];
      await peerPage.locator('#object-mode').selectOption('lamp');
      const staleSwitch=await last(peer,'switch_object');
      const [change]=backend('config',storage,{view:sender,config});
      await post(sender,change);
      const field=sendPage.locator('[data-slider="height_mm"] input[type="number"]');
      await field.fill(String(height)); await field.press('Tab');
      await field.fill(String(height+1)); await field.press('Tab');
      const first=deliverRequest(sender,await last(sender,'set_working'));
      await post(sender,first);
      const second=deliverRequest(sender,await last(sender,'set_working'));
      await post(sender,second);
      const refused=deliverRequest(peer,staleSwitch);
      assert.equal(refused.conflict,true);
      await post(peer,refused);
      for(const view of [sender,peer]) {
        const reportBefore=await views[view].evaluate(()=>VaseStudioMath.state.hostReport);
        for(const late of [change,first,staleInit,staleReport]) await post(view,late);
        assert.deepEqual(await views[view].evaluate(()=>VaseStudioMath.state.hostReport),reportBefore);
        assert.deepEqual(await views[view].evaluate(()=>[VaseStudioMath.state.params.height_mm,
          VaseStudioMath.state.params.print_mode,document.querySelector('#object-mode').value]),
          [height+1,config.default_print_mode,'vase']);
      }
      const saved=backend('reopen',storage,{});
      assert.deepEqual([saved.height_mm,saved.print_mode,saved.auto_configure_slicer],
        [height+1,config.default_print_mode,config.auto_configure_slicer]);
      // An independent commit can reach the view before its earlier ACK. A
      // coalesced second height must never be sent with newly received flags.
      await field.fill(String(height+2)); await field.press('Tab');
      const heldAck=deliverRequest(sender,await last(sender,'set_working'));
      await field.fill(String(height+3)); await field.press('Tab');
      const count=await sendPage.evaluate(()=>requests.filter(m=>m.type==='set_working').length);
      const [configWins]=backend('config',storage,{view:peer,config:{stl_always_open_hollow:sender!=='page'}});
      await post(sender,configWins);
      await post(sender,heldAck);
      await post(peer,configWins);
      assert(await sendPage.locator('#toast-banner.error').isVisible(),'Pending edit must be explicitly declined');
      assert.equal(await sendPage.evaluate(()=>requests.filter(m=>m.type==='set_working').length),count);
      const restored=backend('reopen',storage,{});
      assert.deepEqual([restored.height_mm,restored.stl_always_open_hollow],[height+2,sender!=='page']);
      assert.equal(await field.inputValue(),String(height+2));
    }
  } finally {
    for(const page of Object.values(views)) await page.close();
    fs.rmSync(storage,{recursive:true,force:true});
  }
}

async function checkLampSurprise(browser,view) {
  const storage=fs.mkdtempSync(path.join(output,'surprise-'));
  const page=await browser.newPage({viewport:{width:view==='dock'?440:1560,height:950}});
  try {
    const [ctx]=backend('message',storage,{type:'ready',mode:view});
    backend('message',storage,{type:'switch_object',object_mode:'lamp',params:ctx.params,working_revision:ctx.working_revision,mode:view});
    await page.evaluate(()=>{window.requests=[];window.orca={postMessage:m=>requests.push(m),onMessage:cb=>window.deliver=cb};});
    await page.setContent(backend('html',storage,{view}));
    const before=await page.evaluate(()=>JSON.parse(JSON.stringify(VaseStudioMath.state.params)));
    const button=page.locator('#btn-randomize');assert(await button.isVisible(),view+' Lamp Surprise Me button');
    await button.click();
    const request=await page.evaluate(()=>requests.filter(m=>m.type==='randomize').at(-1));
    const reply=backend('message',storage,{...request,mode:view}).at(-1);
    assert.equal(reply.type,'params_updated',JSON.stringify(reply));
    await page.evaluate(m=>deliver(m),reply);
    const chosen=await page.evaluate(()=>VaseStudioMath.state.params);
    assert.equal(chosen.object_mode,'lamp');assert.deepEqual(chosen.lamp,before.lamp);
    assert.notDeepEqual(chosen.profile_points,before.profile_points);
    await page.waitForFunction(()=>requests.filter(m=>m.type==='lamp_preview').at(-1)?.params.name===VaseStudioMath.state.params.name);
    const preview=await page.evaluate(()=>requests.filter(m=>m.type==='lamp_preview').at(-1));
    const rendered=backend('message',storage,{...preview,mode:view}).at(-1);
    assert(rendered.ok,rendered.message);await page.evaluate(m=>deliver(m),rendered);
    await page.locator('[data-action="export_3mf"]:visible').first().click();
    const exported=await page.evaluate(()=>requests.filter(m=>m.type==='export_file').at(-1));
    for(const result of backend('message',storage,{...exported,mode:view})) {
      assert.notEqual(result.ok,false,result.message);await page.evaluate(m=>deliver(m),result);
    }
    await page.screenshot({path:path.join(output,view+'-lamp-surprise.png')});
    await page.locator('#btn-undo').click();
    assert.deepEqual(await page.evaluate(()=>VaseStudioMath.state.params),before,'Undo must restore measured original');
    await page.evaluate(m=>deliver(m),reply);
    assert.deepEqual(await page.evaluate(()=>VaseStudioMath.state.params),before,'Late randomize must not replace restored design');
  } finally {await page.close();fs.rmSync(storage,{recursive:true,force:true});}
}

async function checkLampWallValidation(browser,view) {
  const storage=fs.mkdtempSync(path.join(output,'wall-validation-'));
  const page=await browser.newPage({viewport:{width:view==='dock'?440:1560,height:950}});
  try {
    await page.setContent(backend('html',storage,{view}));
    await page.locator('#lang-select').selectOption('en');
    await page.locator('#object-mode').selectOption('lamp');
    const field=page.locator('#lamp-shade_wall_mm');
    await field.fill('');
    await page.locator('#btn-lamp-measurements').click();
    assert.equal(await field.evaluate(el=>el===document.activeElement),true);
    assert.equal(await field.getAttribute('aria-invalid'),'true');
    assert.equal(await field.evaluate(el=>getComputedStyle(el).borderTopColor),'rgb(255, 179, 0)',
      'Invalid wall must retain the warning border outside lamp-fields');
  } finally {await page.close();fs.rmSync(storage,{recursive:true,force:true});}
}

async function checkLampWall(browser,view) {
  const storage=fs.mkdtempSync(path.join(output,'wall-'));
  const page=await browser.newPage({viewport:view==='page'?{width:1560,height:950}:{width:440,height:950}});
  try {
    const [ctx]=backend('message',storage,{type:'ready',mode:view});
    backend('message',storage,{type:'switch_object',object_mode:'lamp',params:ctx.params,working_revision:ctx.working_revision,mode:view});
    await page.evaluate(()=>{window.requests=[];window.orca={postMessage:m=>requests.push(m),onMessage:cb=>window.deliver=cb};});
    await page.setContent(backend('html',storage,{view}));
    await page.locator('#lang-select').selectOption('en');
    const slider=page.getByRole('slider',{name:'Diffuser wall thickness',exact:true});
    assert.equal(await slider.count(),1,view+' needs a named diffuser wall slider');
    const number=page.locator('#lamp-shade_wall_mm');
    for(const input of [slider,number]) {
      assert.equal(await input.getAttribute('min'),'0.8');assert.equal(await input.getAttribute('max'),'3');
      assert.equal(await input.getAttribute('step'),'0.1');assert.equal(Number(await input.inputValue()),1.2);
    }
    assert(await page.locator('#lamp-wall-scale').isVisible());
    assert.match(await page.locator('#lamp-wall-scale').innerText(),/0\.8 mm[\s\S]*3\.0 mm/);
    let working=0;
    async function settle(value) {
      for(;;) {
        const request=await page.evaluate(i=>requests.filter(m=>m.type==='set_working')[i],working);
        if(!request)break;working++;
        for(const reply of backend('message',storage,{...request,mode:view})) await page.evaluate(m=>deliver(m),reply);
      }
      await page.waitForFunction(v=>requests.filter(m=>m.type==='lamp_preview').at(-1)?.params.lamp.shade_wall_mm===v,value);
      const request=await page.evaluate(v=>requests.filter(m=>m.type==='lamp_preview'&&m.params.lamp.shade_wall_mm===v).at(-1),value);
      const reply=backend('message',storage,{...request,mode:view}).at(-1);
      assert(reply.ok,reply.message);await page.evaluate(m=>deliver(m),reply);
      assert.equal(await page.locator('[data-action="export_3mf"]:visible').first().isDisabled(),false,
        JSON.stringify(await page.evaluate(()=>({wall:VaseStudioMath.state.params.lamp.shade_wall_mm,
          error:VaseStudioMath.state.geometryError,busy:VaseStudioMath.state.busyAction}))));
      assert.equal(backend('reopen',storage,{}).lamp.shade_wall_mm,value,'Wall must persist');
    }
    for(const [key,value] of [['Home',0.8],['End',3]]) {
      await slider.focus();await slider.press(key);await settle(value);
      assert.equal(Number(await number.inputValue()),value);
      await page.screenshot({path:path.join(output,view+'-wall-'+value+'.png')});
      await page.locator('[data-action="export_3mf"]:visible').first().click();
      const request=await page.evaluate(()=>requests.filter(m=>m.type==='export_file').at(-1));
      assert.equal(request.params.lamp.shade_wall_mm,value,'Export must use chosen physical wall');
      const replies=backend('message',storage,{...request,mode:view});
      assert(replies.at(-1).ok);
      for(const reply of replies) await page.evaluate(m=>deliver(m),reply);
      if(key==='Home') {
        await page.locator('#btn-undo').click();assert.equal(Number(await number.inputValue()),1.2);
        await page.locator('#btn-redo').click();assert.equal(Number(await number.inputValue()),0.8);
      }
    }
    for(const [typed,value] of [['5',3],['0.1',0.8],['2.4',2.4]]) {
      await number.fill(typed);await number.press('Tab');await settle(value);
      assert.equal(Number(await number.inputValue()),value);assert.equal(Number(await slider.inputValue()),value);
    }
    for(const code of ['en','pt','de','es','fr','it','ru','cs','zh','ja']) {
      await page.locator('#lang-select').selectOption(code);
      const label=await page.locator('#lamp-wall-label').textContent();
      assert(label&&(code==='en'||label!=='Diffuser wall thickness'),code+' untranslated wall label');
      assert(await page.locator('#lamp-wall-hint').isVisible());
    }
    const saved=backend('message',storage,{type:'ready',mode:view})[0];
    backend('message',storage,{type:'set_working',params:{...saved.params,lamp:{...saved.params.lamp,shade_wall_mm:4}},working_revision:saved.working_revision,mode:view});
    await page.setContent(backend('html',storage,{view}));
    assert.equal(Number(await number.inputValue()),4,'Existing wall must not be silently changed');
    assert.equal(backend('reopen',storage,{}).lamp.shade_wall_mm,4);
    assert(await page.locator('#lamp-wall-outside').isVisible());
    await page.screenshot({path:path.join(output,view+'-wall-saved.png')});
  } finally {await page.close();fs.rmSync(storage,{recursive:true,force:true});}
}

async function checkLampGuidance(browser,view) {
  const storage=fs.mkdtempSync(path.join(output,'guidance-'));
  const page=await browser.newPage({viewport:view==='page'?{width:1560,height:950}:{width:440,height:950}});
  try {
    await page.evaluate(()=>{window.requests=[];window.orca={postMessage:m=>requests.push(m),onMessage:cb=>window.deliver=cb};});
    await page.setContent(backend('html',storage,{view}));
    await page.locator('#lang-select').selectOption('en');
    await page.locator('#object-mode').selectOption('lamp');
    const switchRequest=await page.evaluate(()=>requests.find(m=>m.type==='switch_object'));
    for(const reply of backend('message',storage,{...switchRequest,mode:view})) await page.evaluate(m=>deliver(m),reply);
    for(const [key,value] of Object.entries({module_diameter_mm:36,module_height_mm:8,outlet_width_mm:8,outlet_height_mm:5,outlet_length_mm:0})) {
      assert.equal(Number(await page.locator('[data-lamp-field="'+key+'"]').inputValue()),value,'Preview example '+key);
    }
    await page.waitForFunction(()=>requests.some(m=>m.type==='lamp_preview'));
    const previewRequest=await page.evaluate(()=>requests.filter(m=>m.type==='lamp_preview').at(-1));
    const previewReply=backend('message',storage,{...previewRequest,mode:view}).at(-1);
    assert(previewReply.ok,previewReply.message);await page.evaluate(m=>deliver(m),previewReply);
    assert.equal(await page.locator('#lamp-preview-notice').isVisible(),false,'Valid example must show the model');
    assert(await page.locator('#card-lamp').getByText("Preset dimensions are examples. Replace them with your LED kit's actual measurements.",{exact:true}).isVisible());
    await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
    await page.screenshot({path:path.join(output,view+'-lamp-example.png')});
    await page.locator('[data-action="export_3mf"]:visible').first().click();
    const exportRequest=await page.evaluate(()=>requests.filter(m=>m.type==='export_file').at(-1));
    assert(exportRequest,'Export button must reach the real controller');
    const exports=backend('message',storage,{...exportRequest,mode:view});
    assert(exports.at(-1).ok,JSON.stringify(exports));
    for(const reply of exports) await page.evaluate(m=>deliver(m),reply);
    await page.locator('[data-lamp-field="module_diameter_mm"]').fill('');
    const notice=page.locator('#lamp-preview-notice');
    assert(await notice.isVisible(),view+' needs prominent instructions instead of only a bare grid');
    assert.match(await notice.innerText(),/measurement/i);
    await notice.getByRole('button').click();
    assert.equal(await page.locator('[data-lamp-field="module_diameter_mm"]').evaluate(el=>el===document.activeElement),true);
    if(view==='dock') for(const tab of ['presets','textures']) {
      await page.locator('.dock-tab-btn[data-tab="'+tab+'"]').click();
      await notice.getByRole('button').click();
      assert.equal(await page.locator('body').getAttribute('data-dock-tab'),'shape','Guidance must reveal Shape from '+tab);
      assert.equal(await page.locator('[data-lamp-field="module_diameter_mm"]').evaluate(el=>el===document.activeElement),true);
    }
    assert(await page.locator('[data-action="export_stl"]:visible').first().isDisabled());
    assert.equal(await page.locator('[data-lamp-field="module_diameter_mm"]').inputValue(),'');
    await page.screenshot({path:path.join(output,view+'-lamp-measurements-required.png')});
  } finally {await page.close();fs.rmSync(storage,{recursive:true,force:true});}
}

async function checkLampCamera(browser,view) {
  const storage=fs.mkdtempSync(path.join(output,'camera-'));
  const page=await browser.newPage({viewport:view==='page'?{width:1560,height:950}:{width:440,height:950}});
  try {
    const [ctx]=backend('message',storage,{type:'ready',mode:view});
    const [lamp]=backend('message',storage,{type:'switch_object',working_revision:ctx.working_revision,params:ctx.params,object_mode:'lamp',mode:view});
    backend('message',storage,{type:'set_working',working_revision:lamp.working_revision,
      params:{...lamp.params,lamp:{...lamp.params.lamp,
        module_diameter_mm:36,module_height_mm:8,outlet_width_mm:8,outlet_height_mm:5,outlet_length_mm:0}}});
    await page.evaluate(()=>{window.requests=[];window.orca={postMessage:m=>requests.push(m),onMessage:cb=>window.deliver=cb};});
    await page.setContent(backend('html',storage,{view}));
    await page.locator('#lang-select').selectOption('en');
    async function preview(part) {
      await page.locator('#lamp-part').selectOption(part);
      await page.waitForFunction(part=>requests.some(m=>m.type==='lamp_preview'&&m.part===part),part);
      const request=await page.evaluate(part=>requests.filter(m=>m.type==='lamp_preview'&&m.part===part).at(-1),part);
      const reply=backend('message',storage,{...request,mode:view}).at(-1);
      assert(reply.ok,reply.message);await page.evaluate(m=>deliver(m),reply);
      await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
      return reply;
    }
    await page.locator('#lamp-layout').selectOption('print');
    await preview('base');
    if(view==='page') await page.getByRole('button',{name:'Fit View',exact:true}).click();
    const reply=await preview('both');
    const projection=await page.evaluate(reply=>{
      const m=VaseStudioMath.state.lastFrameCamera.mvp;
      let maxX=0,maxY=0;
      for(const part of reply.parts) for(const vertex of part.vertices) {
        const [x,y,z]=vertex.map((v,i)=>v+part.placement[i]);
        const w=m[3]*x+m[7]*y+m[11]*z+m[15];
        maxX=Math.max(maxX,Math.abs((m[0]*x+m[4]*y+m[8]*z+m[12])/w));
        maxY=Math.max(maxY,Math.abs((m[1]*x+m[5]*y+m[9]*z+m[13])/w));
      }
      return {maxX,maxY};
    },reply);
    assert(projection.maxX<1 && projection.maxY<1,view+' clips the lamp after Base → Both parts: '+JSON.stringify(projection));
  } finally {await page.close();fs.rmSync(storage,{recursive:true,force:true});}
}

(async () => {
  const browser = await chromium.launch({headless:true, executablePath:process.env.ORCA_CHROMIUM_EXECUTABLE || undefined});
  const errors = [];
  const storage = fs.mkdtempSync(path.join(output,'session-'));
  try {
    for(const view of ['page','dock']) await checkLampSurprise(browser,view);
    if(process.argv.includes('--lamp-surprise')) {console.log('PASS Lamp Surprise Me page/dock, preserved kit, real preview/export, undo and late response');return;}
    for(const view of ['page','dock']) await checkLampWallValidation(browser,view);
    if(process.argv.includes('--lamp-wall-validation')) {console.log('PASS empty diffuser wall guidance, focus and warning border');return;}
    for(const view of ['page','dock']) await checkLampWall(browser,view);
    if(process.argv.includes('--lamp-wall')) {console.log('PASS diffuser wall range, numeric bounds, ten languages, persistence and real exports');return;}
    for(const view of ['page','dock']) await checkThemeText(browser,view);
    if(process.argv.includes('--theme')) {console.log('PASS page/dock Vase/Lamp text contrast through dark/light changes and late host CSS');return;}
    if(process.argv.includes('--lamp-guide')) {
      for(const view of ['page','dock']) await checkLampGuidance(browser,view);
      console.log('PASS prominent lamp measurement guidance and focus');return;
    }
    for(const view of ['page','dock']) await checkLampCamera(browser,view);
    if(process.argv.includes('--lamp-camera')) {console.log('PASS lamp camera frames both parts after base-only preview');return;}
    for(const view of ['page','dock']) await checkLampGuidance(browser,view);
    for (const view of ['page','dock']) await checkActiveEditorControls(browser,view);
    await checkReorderedEditors(browser);
    for (const view of ['page','dock']) await checkGallery(browser,view,storage);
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
      let deliveredWorking = 0;
      const drainWorking = async () => {
        for (;;) {
          const msg = await page.evaluate(index=>requests.filter(m=>m.type==='set_working')[index],deliveredWorking);
          if (!msg) return;
          deliveredWorking++;
          const replies=backend('message',storage,{...msg,mode:view});
          for (const reply of replies) await page.evaluate(m=>deliver(m),reply);
        }
      };
      const dispatch = async (type) => {
        await drainWorking();
        if (type==='set_working') return;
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
        const faces=page.locator('[data-slider="section_sides"] input[type="range"]');
        await faces.dispatchEvent('pointerdown');
        await faces.fill('8');
        await faces.dispatchEvent('pointerup');
        await dispatch('set_working');
        assert.equal(backend('reopen',storage,{}).section_sides,8,'Faces persists through real controller');
        await page.locator('#sel-cross-section').selectOption('5');
        await page.locator('#object-mode').selectOption('lamp');
        await dispatch('switch_object');
        assert.equal((await state()).object_mode,'lamp');
        assert.equal(await page.locator('[data-slider="section_sides"]').isVisible(),false,'Lamp retains round/square only');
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
        const fittedReply=backend('message',storage,{type:'set_working',params:fitted,
          working_revision:backend('message',storage,{type:'ready',mode:view})[0].working_revision})[0];
        await page.evaluate(msg=>deliver(msg),fittedReply);
        await page.waitForFunction(id=>requests.filter(m=>m.type==='lamp_preview').at(-1).request_id!==id,valid.request_id);
        const fine=await dispatch('lamp_preview');
        assert(fine.ok,'Valid selected-resolution collar should enable export');
        assert(await page.locator('[data-action="export_stl"]:visible').first().isEnabled());
        await page.locator('[data-tab="presets"]').click();
        // Import raw user JSON as an older/external gallery would supply it.
        for (const [section,field,value] of [['rounded_polygon','section_sides',-1],['rounded_polygon','section_sides','triangle'],
                                               ['legacy','polygon_sides',-1],['legacy','polygon_sides','octagon']]) {
          const name='Imported '+field+' '+value;
          const bad={...fitted,cross_section:section,[field]:value};
          const entry={id:'import',name,params:bad};
          fs.writeFileSync(path.join(storage,'presets','user_presets.json'),JSON.stringify([entry]));
          const [context]=backend('message',storage,{type:'ready',mode:view});
          assert.equal(context.user_presets[0].params[field],-1,'Imported file retains an unsupported count');
          // Exercise the canonical file import and the UI normalizer for raw
          // legacy/external entries. Both routes use the visible gallery.
          const user_presets=value===-1 ? context.user_presets : [entry];
          await page.evaluate(presets=>deliver({type:'presets_updated',user_presets:presets}),user_presets);
          await page.locator('.preset-select').filter({hasText:name}).click();
          assert.equal(await page.locator('#sel-cross-section').inputValue(),'unsupported');
          await page.waitForFunction(n=>requests.filter(m=>m.type==='lamp_preview').at(-1)?.params.name===n,name);
          const invalid=await dispatch('lamp_preview');
          assert.equal(invalid.ok,false);
          assert(await page.locator('[data-action="export_stl"]:visible').first().isDisabled());
          const exported=backend('message',storage,{type:'export_file',format:'3mf',params:await state()})[0];
          assert.equal(exported.ok,false);
          assert.deepEqual(exported.paths,[]);
        }
      }
      await page.close();
    }
    assert.deepEqual(errors,[]);
    console.log('PASS page/dock, ten languages, real backend preview + project, disk reload, stale response');
  } finally {await browser.close(); fs.rmSync(storage,{recursive:true,force:true});}
})().catch(err=>{console.error(err);process.exitCode=1;});
