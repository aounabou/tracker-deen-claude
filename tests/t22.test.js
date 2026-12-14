const {chromium}=require('playwright');const fonts=require(process.argv[2]+'/fonts.js');
(async()=>{const SP=process.argv[2];const b=await chromium.launch();const errs=[];
const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark',timezoneId:'Europe/Paris',locale:'fr-FR'});
await fonts(ctx);await ctx.route('**/supabase.min.js',r=>r.abort());
const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.clock.install({time:new Date('2026-12-12T09:40:00Z')});
await p.goto('file:///home/claude/tracker-deen/app.html');await p.waitForTimeout(400);
await p.click('[data-act="obdemo"]');await p.waitForTimeout(800);
await p.evaluate(()=>{const e=document.createElement('button');e.dataset.act='go';e.dataset.v='plan';document.body.appendChild(e);e.click()});await p.waitForTimeout(500);
// tap empty slot at 09:00
const box=await p.locator('.gin').boundingBox();
await p.mouse.click(box.x+200,box.y+3*60+10);await p.waitForTimeout(500);
const tv=await p.evaluate(()=>document.querySelector('input[type=time][data-bind="ttime"]')?.value);console.log('slot time',tv);
await p.fill('#ttitle','Test A');
await p.click('[data-act="tsave"]').catch(async()=>{});await p.waitForTimeout(400);
console.log('blocks',await p.locator('.gb.tk').count());
await p.screenshot({path:`${SP}/au/agenda_dark.png`});
// tap block opens edit
await p.locator('.gb.tk').first().click();await p.waitForTimeout(400);
console.log('edit title',await p.inputValue('#ttitle'));
console.log('ERR',errs);await b.close()})();
