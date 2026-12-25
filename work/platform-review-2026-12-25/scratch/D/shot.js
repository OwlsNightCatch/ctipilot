const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--no-proxy-server']});const p=await b.newPage({viewport:{width:1280,height:1600}});
const errs=[];p.on('pageerror',e=>errs.push(String(e)));
await p.goto('http://127.0.0.1:8931/');await p.waitForTimeout(1500);
const read=()=>p.evaluate(()=>({runs:[...document.querySelectorAll('#brief-timeline > div')].map(d=>d.classList.contains('tl-run')?'|':((d.querySelector('.badges,.tl-body')||d).textContent.trim().match(/critical|high|notable|routine/i)||['?'])[0][0]).join(''),
 tasks:[...document.querySelectorAll('[data-action-list] li')].map(l=>l.dataset.entryId)}));
const ssr=await (await fetch('http://127.0.0.1:8931/')).text();
const d=await read();
const ssrIds=[...ssr.slice(ssr.indexOf('id="brief-timeline"'),ssr.indexOf('data-window-more')).matchAll(/data-entry-id="([^"]+)"/g)].map(m=>m[1]);
const ssrT=[...ssr.slice(ssr.indexOf('id="action-items"')).matchAll(/data-entry-id="([^"]+)"/g)].map(m=>m[1]);
await p.selectOption('[data-window-select]','24').catch(()=>{});
await p.click('[data-window-more]');await p.waitForTimeout(300);const d48=await read();
await p.selectOption('[data-window-select]',{index:0});await p.waitForTimeout(300);
await p.evaluate(()=>{const s=document.querySelector('[data-window-select]');s.value='24';s.dispatchEvent(new Event('change'))});await p.waitForTimeout(300);
const d24=await read();const ids=await p.evaluate(()=>[...document.querySelectorAll('#brief-timeline [data-entry-id]')].map(x=>x.dataset.entryId));
console.log('ssr feed==client',JSON.stringify(ssrIds)===JSON.stringify(ids),'tasks==client',JSON.stringify(ssrT)===JSON.stringify(d24.tasks),ids.length,ssrIds.length);
console.log(d.runs,'48h:',d48.runs,'errs',errs);
await p.screenshot({path:'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/D/landing.png'});await b.close();})();
