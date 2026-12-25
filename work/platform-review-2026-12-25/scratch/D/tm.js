const {chromium}=require('/opt/node22/lib/node_modules/playwright');(async()=>{const b=await chromium.launch({args:['--no-proxy-server']});
for(const [n,w,h] of [['desk',1280,1900],['phone',390,1700]]){const p=await b.newPage({viewport:{width:w,height:h}});const e=[];p.on('pageerror',x=>e.push(String(x)));p.on('console',m=>{if(m.type()=='error')e.push(m.text())});
await p.goto('http://127.0.0.1:8931/threat-map/');await p.waitForTimeout(600);
console.log(n,await p.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.scrollHeight,innerWidth,document.querySelector('.subnav-in').scrollWidth,document.querySelector('.subnav-in').clientWidth]),e.filter(x=>!/net::|Content Security/.test(x)));
await p.screenshot({path:'/home/user/ctipilot/work/platform-review-2026-12-25/scratch/D/tm-'+n+'.png'});}
await b.close();})();
