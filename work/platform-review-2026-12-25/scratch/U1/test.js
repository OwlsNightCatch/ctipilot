const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const B='http://localhost:8812/';
const ok=(n,v,x)=>console.log(v?'PASS':'FAIL',n,x===undefined?'':x);
for(const w of [1440,390]){const c=await b.newContext({viewport:{width:w,height:w>800?900:844},colorScheme:'dark'});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()=='error'&&errs.push(m.text()));
await p.goto(B);await p.waitForTimeout(800);const n=s=>p.locator(s).count();
ok(w+' rows',await n('.row')==12,await n('.row'));ok('quiet',await n('.qrow')==2,await n('.qrow'));
// client = server
const cl=await p.$$eval('.row,.qrow',a=>a.map(x=>x.dataset.entryId+x.dataset.state));
const c2=await b.newContext({javaScriptEnabled:false});const q=await c2.newPage();await q.goto(B);const sv=await q.$$eval('.row,.qrow',a=>a.map(x=>x.dataset.entryId+x.dataset.state));ok('client list equals server list',JSON.stringify(cl)==JSON.stringify(sv));ok('no-JS shows tasks',await q.locator('#action-items').isVisible());
await p.click('[data-tab=tasks]');ok('tasks visible',await p.locator('#action-items').isVisible()&&!await p.locator('#brief-timeline').isVisible(),p.url());
const li=await n('#action-items li');const cnt=await p.textContent('[data-tab=tasks] b');ok('task count',+cnt>0,cnt+' li '+li);
const m=await p.evaluate(()=>{const t=document.querySelector('#action-items').innerText.trim().split(/\s+/).length;return [t,document.querySelector('#action-items li').getBoundingClientRect().top,document.querySelector('#action-items').getBoundingClientRect().height]});console.log('   tasks words/top/height',m);
const cb=p.locator('#action-items input[type=checkbox], #action-items [data-act-done], #action-items button').first();console.log('   tick ctl',await cb.count());
await p.screenshot({path:`/tmp/U1/a1/tasks${w}.png`});
await p.click('[data-tab=findings]');
await p.selectOption('[data-window-select]','168');await p.waitForTimeout(300);
console.log('   7d', await p.evaluate(()=>({rows:document.querySelectorAll('.row').length,chg:document.querySelectorAll('.row--changed').length,quiet:document.querySelectorAll('.qrow').length,h:document.documentElement.scrollHeight/innerHeight,feedwords:document.querySelector('#brief-timeline').innerText.split(/\s+/).length,tasks:document.querySelector('[data-window-act]').textContent})));
await p.selectOption('[data-window-select]','24');await p.waitForTimeout(200);
await p.click('.ftoggle');await p.waitForTimeout(400);await p.screenshot({path:`/tmp/U1/a1/filter${w}.png`});
await p.click('[data-order=run]');await p.waitForTimeout(200);ok('by run',await n('.tl-item')==14,await n('.tl-item'));await p.click('[data-order=priority]');await p.waitForTimeout(200);
await p.click('[data-view=compact]');await p.waitForTimeout(200);ok('compact hides summaries',!await p.locator('.row-s').first().isVisible());await p.click('[data-view=full]');
const chip=p.locator('.filterbar [data-pri="notable"], .filterbar [data-value="notable"], .filterbar button:has-text("notable")').first();if(await chip.count()){await chip.click();await p.waitForTimeout(300);ok('filter notable',await n('.row')<12,await n('.row')+' '+await p.locator('.crit-hidden').allTextContents());}else console.log('no chip');
ok('overflow',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
await p.goto(B);await p.waitForTimeout(700);if(w>800){await p.keyboard.press('j');await p.keyboard.press('j');await p.waitForTimeout(100);console.log('   j focus',await p.evaluate(()=>document.activeElement.className+' | '+(document.querySelector('.kb,.is-active,.focus,.active-item')||{}).className));await p.keyboard.press('o');await p.waitForTimeout(600);ok('o opens',p.url().includes('/entries/'),p.url());}
await p.goto(B+'entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net/');const id=await p.evaluate(()=>document.querySelector('.hist').id);
await p.goto(p.url()+'#'+id);await p.waitForTimeout(400);ok('anchor opens history',await p.evaluate(i=>document.getElementById(i).open,id),id);
await p.goto(B+'entries/2026-12-10/cve-2026-142748-nemesiis-microsoft-net-framework-asp-net/#sources');await p.waitForTimeout(400);ok('#sources opens',await p.evaluate(()=>document.getElementById('sources').open));
ok('entry overflow',await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));ok('errors',!errs.length,errs.join('|'));}
await b.close()})()
