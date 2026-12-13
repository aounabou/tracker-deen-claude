const {chromium}=require('playwright');const fonts=require(process.argv[2]+'/fonts.js');
(async()=>{const SP=process.argv[2],theme=process.argv[3]||'light';const b=await chromium.launch();const errs=[];
const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,colorScheme:theme,timezoneId:'Europe/Paris',locale:'fr-FR'});
await fonts(ctx);await ctx.route('**/supabase.min.js',r=>r.abort());
const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.clock.install({time:new Date('2026-12-12T09:40:00Z')});
await p.goto('file:///home/claude/tracker-deen/app.html');await p.waitForTimeout(400);
await p.click('[data-act="obdemo"]');await p.waitForTimeout(600);
const go=(v)=>p.evaluate(v=>{const e=document.createElement('button');e.dataset.act='go';e.dataset.v=v;document.body.appendChild(e);e.click()},v);
await go('xp');await p.waitForTimeout(600);
for(const t of ['up','ach','shop']){await p.click(`[data-act="xpt"][data-t="${t}"]`);await p.waitForTimeout(500);await p.evaluate(()=>{document.querySelector('#nav').style.display='none'});await p.screenshot({path:`${SP}/au/n_${theme}_${t}.png`,fullPage:true})}
console.log('ERR',errs);await b.close()})();
