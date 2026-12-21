// With the seeded QA server running, use node scripts/test-mods.mjs http://localhost:5175 <screenshot-directory>
import { spawn } from 'node:child_process';
import { mkdtempSync, mkdirSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const [BASE, OUT] = [process.argv[2], process.argv[3]];
if (!/^http:\/\/localhost:517[45]$/.test(BASE) || !OUT) throw Error('Expected local test site and screenshot directory');
mkdirSync(OUT, { recursive: true });
const PORT = 19392 + Math.floor(Math.random()*10000);
const chrome = spawn(process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'mods-'))}`, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let url; for (let i = 0; i < 60 && !url; i++) { try { url = (await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json()).webSocketDebuggerUrl; } catch { await sleep(250); } }
const ws = new WebSocket(url); await new Promise((r) => ws.addEventListener('open', r));
let id = 0; const cbs = new Map();
ws.addEventListener('message', (e) => { const m = JSON.parse(e.data); if (m.id && cbs.has(m.id)) { cbs.get(m.id)(m); cbs.delete(m.id); } });
const send = (method, params = {}, sessionId) => new Promise((res) => { const i = ++id; cbs.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });
const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
const S = (m, p) => send(m, p, sessionId);
await S('Page.enable');

try {
  const expr = async expression => {
    const rsp = await S('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});
    if (rsp.result.exceptionDetails) throw Error(rsp.result.exceptionDetails.exception?.description || rsp.result.exceptionDetails.text);
    return rsp.result.result.value;
  };
  async function wait(expression) {
    for(let i=0;i<80;i++){if(await expr(expression))return;await sleep(250)}
    console.log(await expr("document.body.innerText.slice(-800)"));
    throw Error('Timed out waiting for '+expression);
  }
  const screenshot=async name =>writeFileSync(join(OUT,name+'.png'),Buffer.from((await S('Page.captureScreenshot',{format:'png'})).result.data,'base64'));
  async function size(width,height){
    await S('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile:width<600});
    await sleep(350);
    if(await expr("document.documentElement.scrollWidth>innerWidth"))throw Error("horizontal overflow");
  }
  await S('Page.navigate',{url:BASE+'/mods/create/'});
  await sleep(900);await size(1440,1080);
  await wait("!!document.querySelector('.kits img') && [...document.images].every(i=>i.complete)");
  await wait("document.querySelector('#code')?.innerText.includes('Gauge=gauge.scui') && document.querySelector('#code a[download]')");
  await screenshot('guide');
  await expr("document.querySelector('#code').scrollIntoView()");
  await screenshot('code-guide');
  await expr("window.scrollTo(0,0)");
  await size(375,920);await screenshot('guide-phone');
  await size(1280,970);
  await expr("document.querySelector('.heading a.btn-primary').click()");
  await sleep(950);await wait("document.querySelector('.pilot-dialog')?.open");
  await expr("document.querySelector('.close-account').click()");
  await S('Page.navigate',{url:BASE+'/mods/?item=-4'});
  await wait("document.querySelectorAll('#body .previews img').length===3 && document.querySelector('#body .screens a img')?.naturalWidth===1440");
  await expr("document.querySelector('#body .previews button:last-child').click()");
  await wait("document.querySelector('#body .screens a')?.href.endsWith('mint-circuit.png') && document.querySelector('#body .screens img')?.naturalHeight===900");
  await screenshot('flight-capture');
  await size(375,920);await screenshot('flight-phone');
  await size(1280,970);
  await S('Page.navigate',{url:BASE+'/mods/'});
  await sleep(900);
  await size(1440,1260);
  await wait("document.querySelectorAll('#gallery article').length>=5");
  await wait("[...document.images].every(i=>i.complete)");
  await screenshot("market-desktop");
  await size(375,1130);
  if(await expr("document.querySelector('#tabs').scrollWidth>document.querySelector('#tabs').clientWidth"))throw Error("hidden tabs");
  await screenshot("market-phone");
  for (const width of [320,375,430,768,1280]) {
    await size(width,920);
    const fits=await expr(`[...document.querySelectorAll('.choices select')].every(field=>{
      const style=getComputedStyle(field), ctx=document.createElement('canvas').getContext('2d');
      ctx.font=style.font;
      const available=field.clientWidth-parseFloat(style.paddingLeft)-parseFloat(style.paddingRight);
      return field.getBoundingClientRect().right<=innerWidth &&
        [...field.options].every(o=>ctx.measureText(o.text).width<=available+1);
    })`);
    if(!fits)throw Error('Clipped filter at '+width);
  }
  await size(1280,1080);
  const user='Pilot'+Date.now().toString().slice(-8);
  await expr(`document.querySelector('#pilot button:last-child').click();
    const f=document.querySelector('#pilot-form');
    f.elements.username.value='${user}';
    f.elements.email.value='${user}@example.invalid';
    f.elements.password.value=crypto.randomUUID();f.requestSubmit()`);
  await wait("!!window.pilotAccount.user && document.querySelector('#gallery article button.primary:not(:disabled)')");
  await expr("document.querySelector('#upload').click()");
  await wait("!!document.querySelector('#listing')");
  await expr(`(async()=>{
    let form=document.querySelector('#listing');
    form.elements.name.value='Orbital Audio';
    form.elements.description.value='A community mix for deep space travel';
    form.elements.category.value='Audio';
    const dt=new DataTransfer();
    dt.items.add(new File([JSON.stringify({format:1,audio:{music:75,sfx:50,ambient:100,ui:100}})],'audio.json',{type:'application/json'}));
    form.elements.file.files=dt.files;
    const cover=new DataTransfer();
    cover.items.add(new File([await (await fetch('/img/wraith-800.webp')).blob()],'cover.webp',{type:'image/webp'}));
    form.elements.cover.files=cover.files;
    form.elements.screenshots.files=cover.files;
    form.elements.screenshots.dispatchEvent(new Event('change'));
    form.querySelector('[type=checkbox][required]').checked=true;
    form.requestSubmit()
  })()`);
  await wait("document.querySelector('#feedback').textContent.includes('Orbital Audio published')");
  await wait("document.querySelector('#gallery img')?.naturalWidth>0");
  console.log("PASS account and upload with cover");
  await expr("document.querySelector('#gallery .card-open').click()");
  await wait("!!document.querySelector('#body a.download')");
  await wait("document.querySelectorAll('#body .previews img').length===2 && document.querySelector('#body .previews img:last-child')?.naturalWidth>0");
  await expr("document.querySelector('#body .previews button:last-child').click()");
  await wait("document.querySelector('#body img.cover').naturalWidth>0 && document.querySelector('#body img.cover').src.includes('/images/1')");
  await screenshot('gallery-upload');
  const jpeg=await expr(`(async()=>{const response=await fetch(document.querySelector('#body img.cover').src);const data=await response.arrayBuffer();return btoa([...new Uint8Array(data)].map(b=>String.fromCharCode(b)).join(""));})()`);
  writeFileSync(join(OUT,'example.jpg'),Buffer.from(jpeg,'base64'));
  await expr("[...document.querySelectorAll('#body button')].find(x=>x.textContent==='Add to collection').click()");
  await wait("document.querySelector('#body .primary')?.textContent==='Create collection'");
  await expr("document.querySelector('#body .primary').click()");
  await wait("document.querySelector('#candidates')?.innerText.includes('Glacier')");
  await expr(`[...document.querySelectorAll('#candidates .mini')].find(x=>x.innerText.includes('Glacier')).querySelector('button').click();
    document.querySelector('#listing').elements.name.value='Orbital Collection';
    document.querySelector('#listing [type=checkbox][required]').checked=true;
    document.querySelector('#listing').requestSubmit()`);
  await wait("document.querySelector('#feedback').textContent.includes('Orbital Collection published')");
  await expr("document.querySelector('[data-tab=collection]').click()");
  await wait("document.querySelector('#gallery').innerText.includes('First Flight')");
  await screenshot('market-collections');
  await expr("[...document.querySelectorAll('#gallery article')].find(x=>x.innerText.includes('Orbital Collection')).querySelector('.card-actions button').click()");
  await wait("document.querySelector('#feedback').textContent.includes('added to your subscriptions')");
  await expr("document.querySelector('[data-tab=library]').click()");
  await wait("document.querySelectorAll('#gallery article').length===3");
  await expr("document.querySelector('#gallery .card-open').click()");
  await wait("document.querySelectorAll('#body .mini').length===2");
  await screenshot('market-detail');
  await size(375,920);
  await screenshot('market-mobile-collection');
  await size(1280,1080);
  const link=await expr("document.querySelector('#body a.permalink').href");
  await S('Page.navigate',{url:link});
  await sleep(900);
  await wait("document.querySelectorAll('#body .mini').length===2 && document.querySelector('#panel').open");
  await expr("document.querySelector('#body .owner button').click()");
  await wait("document.querySelectorAll('#selected .mini').length===2");
  await expr(`document.querySelector('#selected .mini:last-child button:last-child').click();
     document.querySelector('#listing').elements.name.value='Wing squad';
     document.querySelector('#listing [type=checkbox][required]').checked=true;
     document.querySelector('#listing').requestSubmit()`);
  await wait("document.querySelector('#feedback').textContent.includes('Wing squad updated')");
  await S('Page.navigate',{url:BASE+'/mods/'});await sleep(1200);
  await wait("document.querySelector('#gallery article button.primary:not(:disabled)')");
  await expr("document.querySelector('[data-tab=library]').click()");
  await wait("document.querySelector('#gallery').innerText.includes('Wing squad') && document.querySelectorAll('#gallery article').length===2");
  await expr("document.querySelector('#gallery .following').click()");
  await wait("document.querySelector('#message').innerText.includes('Subscribe to')");
  await expr("document.querySelector('[data-tab=mod]').click()");
  await wait("document.querySelectorAll('#gallery article').length>=5");
  await expr("document.querySelector('#query').value='Glacier';document.querySelector('#filters').requestSubmit()");
  await wait("document.querySelectorAll('#gallery article').length===1 && document.querySelector('#gallery').innerText.includes('Glacier')");
  await expr(`(async()=>{
    for(const kind of ['collection','mod']){
      const {items}=await window.pilotAccount.api('mods?kind='+kind+'&author='+window.pilotAccount.user.username);
      for(const row of items)await window.pilotAccount.api('mods/'+row.id,'DELETE');
    }
  })()`);
  console.log("PASS direct link, add to collection, subscribe, membership, rename, unsubscribe, search, mobile layout");
  await expr("document.querySelector('[data-tab=mod]').click()");
  await expr("document.querySelector('#query').value='';document.querySelector('#query').dispatchEvent(new Event('input'))");
  const card=name=>"[...document.querySelectorAll('#gallery article')].find(x=>x.innerText.includes('"+name+"'))";
  for(const name of ["Ice Vector","Mint Circuit"]){
    await wait(card(name)+"?.querySelector('.card-actions button:enabled')");
    await expr(card(name)+".querySelector('.card-open').click()");
    await wait("document.querySelector('#body button.primary:enabled')");
    if(name==="Mint Circuit") await wait("document.querySelector('#body').innerText.includes('will pause Ice Vector')");
    await expr("document.querySelector('#body button.primary').click()");
    await wait(card(name)+"?.querySelector('.following:enabled')");
  }
  await expr("document.querySelector('[data-tab=library]').click()");
  await wait("document.querySelectorAll('#gallery article').length===2 && document.querySelector('#gallery').innerText.includes('Paused by Mint Circuit')");
  await screenshot("conflict");
  await expr(card("Mint Circuit")+".querySelector('.following').click()");
  await wait("document.querySelectorAll('#gallery article').length===1 && !document.querySelector('#gallery').innerText.includes('Paused by')");
  console.log("PASS pre-subscribe conflict, winner, paused label, automatic restoration");
  await S('Page.navigate',{url:BASE+'/mods/?item=-7'});
  await wait("document.querySelectorAll('#body .previews img').length===6 && !!document.querySelector('#body a[href*=relay-source]')");
  await expr("document.querySelector('#body .previews button:last-child').click()");
  await wait("document.querySelector('#body .screens a')?.href.endsWith('relay-minimap.png') && document.querySelector('#body .screens img')?.naturalWidth===1440");
  console.log("PASS Relay gallery and source download link");
  await S('Page.navigate',{url:BASE+'/mods/?item=-8'});
  await wait("document.querySelectorAll('#body .previews img').length===5 && !!document.querySelector('#body a[href*=vector-source]')");
  await expr("document.querySelector('#body .previews button:last-child').click()");
  await wait("document.querySelector('#body .screens a')?.href.endsWith('vector-minimap.png') && document.querySelector('#body .screens img')?.naturalWidth===1440");
  console.log("PASS Vector gallery and source download link");
  for (const [id,file] of [[-9,'pink-kitty'],[-10,'monochrome']]) {
    await S('Page.navigate',{url:BASE+'/mods/?item='+id});
    await wait("document.querySelectorAll('#body .previews img').length===3 && document.querySelector('#body .screens a')?.href.endsWith('"+file+"-station.png')");
    await expr("document.querySelector('#body .previews button:last-child').click()");
    await wait("document.querySelector('#body .screens a')?.href.endsWith('"+file+"-settings.png') && document.querySelector('#body .screens img')?.naturalWidth===1440");
    await screenshot(file);
  }
  console.log("PASS palette galleries and station covers");
} finally { chrome.kill(); ws.close(); }
