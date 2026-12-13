const {chromium}=require('playwright');const fonts=require(process.argv[2]+'/fonts.js');
(async()=>{const SP=process.argv[2];const b=await chromium.launch();const errs=[];
const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,colorScheme:process.argv[3]||'light',timezoneId:'Europe/Paris',locale:'fr-FR'});
await fonts(ctx);await ctx.route('**/supabase.min.js',r=>r.abort());
const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.clock.install({time:new Date('2026-12-12T09:40:00Z')});
await p.goto('file:///home/claude/tracker-deen/app.html');await p.waitForTimeout(400);
await p.click('[data-act="obdemo"]');await p.waitForTimeout(600);
const go=(v)=>p.evaluate(v=>{const e=document.createElement('button');e.dataset.act='go';e.dataset.v=v;document.body.appendChild(e);e.click()},v);
await go('xp');await p.waitForTimeout(500);
console.log('level',await p.innerText('.rb .c'));
await p.evaluate(()=>{document.querySelectorAll('.achc').forEach((d,i)=>{if(i<2)d.open=true})});await p.waitForTimeout(300);
await p.screenshot({path:SP+'/au/xp_'+(process.argv[3]||'light')+'.png',fullPage:true});
console.log('ach text',(await p.innerText('.sec-h .tiny.num')));
// commit: cocher une habitude => pas d'erreur, succès éventuels
await go('home');await p.waitForTimeout(300);
console.log('ERR',errs);await b.close()})();
