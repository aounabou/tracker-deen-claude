const {chromium}=require('playwright');const fonts=require(process.argv[2]+'/fonts.js');
(async()=>{const SP=process.argv[2];const b=await chromium.launch();const out=[];
for(const [w,h,theme] of [[360,740,'light'],[390,844,'dark'],[1280,800,'light']]){
 const ctx=await b.newContext({viewport:{width:w,height:h},colorScheme:theme,timezoneId:'Europe/Paris',locale:'fr-FR'});
 await fonts(ctx);await ctx.route('**/supabase.min.js',r=>r.abort());
 await ctx.route('https://cdn.jsdelivr.net/npm/quran-qcf4@1.1.0/fonts-woff2/*',r=>{const n=r.request().url().split('/').pop();r.fulfill({path:'/tmp/qq/package/fonts-woff2/'+n,contentType:'font/woff2',headers:{'access-control-allow-origin':'*'}})});
 const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.clock.install({time:new Date('2026-12-12T09:40:00Z')});
 await p.goto('file:///home/claude/tracker-deen/app.html');await p.waitForTimeout(400);
 await p.click('[data-act="obdemo"]');await p.waitForTimeout(500);
 const click=(sel,d)=>p.evaluate(([a,d])=>{const e=document.createElement('button');e.dataset.act=a;for(const k in d)e.dataset[k]=d[k];document.body.appendChild(e);e.click()},[sel,d||{}]);
 const views=[['go',{v:'home'}],['go',{v:'plan'}],['go',{v:'track',sub:'salah'}],['go',{v:'track',sub:'quran'}],['go',{v:'track',sub:'dhikr'}],['go',{v:'track',sub:'habits'}],['go',{v:'xp'}],['go',{v:'chal'}],['go',{v:'stats'}],['go',{v:'settings'}]];
 for(const [a,d] of views){await click(a,d);await p.waitForTimeout(250);
  const r=await p.evaluate(()=>{const sw=document.documentElement.scrollWidth,iw=innerWidth;const bad=[];document.querySelectorAll('#view *').forEach(e=>{const r=e.getBoundingClientRect();if(r.width>0&&r.right>iw+2&&!e.closest('.wk-bars,.chips,.tabs,.scroll,.rail,[style*="overflow"]'))bad.push((e.className||e.tagName).toString().slice(0,30))});return{sw,iw,bad:[...new Set(bad)].slice(0,6)}});
  if(r.sw>r.iw+1||r.bad.length)out.push(`${w}x${theme} ${JSON.stringify(d)} sw=${r.sw}/${r.iw} bad=${r.bad}`)}
 // mushaf : 12 pages
 await click('rdopen');await p.waitForTimeout(800);
 for(const pg of [1,2,3,49,77,187,262,302,396,440,522,604]){
  await p.evaluate(pg=>{window.__go&&0},pg);
  await p.evaluate(pg=>{const s=JSON.parse(localStorage.getItem('tracker-deen-v1'));s.rd={page:pg,fs:30};localStorage.setItem('tracker-deen-v1',JSON.stringify(s))},pg);
  await p.reload();await p.waitForTimeout(400);await click('rdopen');await p.waitForTimeout(1300);
  const r=await p.evaluate(()=>{const mp=document.getElementById('mp');if(!mp)return{nomp:true};const W=mp.clientWidth;const ls=[...mp.querySelectorAll('.ml')];let over=0,maxr=0;ls.forEach(l=>{const sw=l.scrollWidth;if(sw>W+1)over++;maxr=Math.max(maxr,sw/W)});return{lines:ls.length,over,maxr:maxr.toFixed(2),pre:mp.classList.contains('pre'),fs:getComputedStyle(mp).getPropertyValue('--mfs')}});
  if(r.nomp||r.over||r.pre||(r.lines!==15&&pg>2))out.push(`${w} mushaf p${pg} ${JSON.stringify(r)}`)}
 if(errs.length)out.push(`${w} errs ${errs.slice(0,3)}`);
 await ctx.close()}
console.log(out.length?out.join('\n'):'NO ISSUES');await b.close()})();
