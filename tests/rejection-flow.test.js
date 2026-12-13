const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];const SP=process.argv[2];
const ctx=await b.newContext({viewport:{width:390,height:844},colorScheme:'dark',timezoneId:'Europe/Paris',locale:'fr-FR'});
// mock supabase SDK
await ctx.route('**/supabase.min.js',r=>r.fulfill({contentType:'application/javascript',body:`
window.__calls=[];window.supabase={createClient:()=>{let ses=null;const L=[];
 return{auth:{getSession:async()=>({data:{session:ses}}),onAuthStateChange:(f)=>{L.push(f)},
  signInWithPassword:async(c)=>{ses={user:{id:'u1',email:c.email}};L.forEach(f=>f('SIGNED_IN',ses));return{data:{session:ses},error:null}},
  signUp:async(c)=>({data:{session:null},error:null}),signOut:async()=>{ses=null;L.forEach(f=>f('SIGNED_OUT',null))}},
  storage:{from:()=>({upload:async(p,b)=>{window.__calls.push(['upload',p,b.size]);return{error:null}}})},
  from:(t)=>({insert:async(row)=>{window.__calls.push(['insert',t,row.kind,row.subtype,JSON.stringify(row.meta),row.proof_path]);window.__ins=1;return{error:null}}}),
  rpc:async(n)=>n==='my_rejections'?{data:window.__ins?[{id:7,kind:'prayer',subtype:'dhuhr',day:'2026-12-11',note:'Photo floue'}]:[],error:null}:{data:{best:3,run:3,pts:0,xp:20,pending:2,rejected:0},error:null}}}};`}));
const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
await p.clock.setFixedTime(new Date('2026-12-11T12:20:00Z'));
await p.route('https://fonts.googleapis.com/**',r=>r.fulfill({contentType:'text/css',body:''}));
await p.goto('file:///home/claude/tracker-deen/app.html');await p.waitForTimeout(400);
await p.click('[data-act="obgo"]');await p.waitForTimeout(400);
const go=v=>p.evaluate(v=>{const e=document.createElement('button');e.dataset.act='go';e.dataset.v=v;document.body.appendChild(e);e.click()},v);
await go('xp');await p.waitForTimeout(300);await p.click('[data-act="xpt"][data-t="shop"]');await p.waitForTimeout(300);
await p.fill('[data-bind="acctmail"]','a@b.fr');await p.fill('[data-bind="acctpw"]','motdepasse1');
await p.click('[data-act="signin"]');await p.waitForTimeout(600);
console.log('logged:',await p.evaluate(()=>JSON.parse(localStorage.getItem('tracker-deen-v1')).acct.on));
await go('home');await p.waitForTimeout(300);
const [fc]=await Promise.all([p.waitForEvent('filechooser'),p.click('.agi.p-dhuhr .tlc')]);await fc.setFiles(SP+'/mat.jpg');await p.waitForTimeout(1200);
console.log('calls',JSON.stringify(await p.evaluate(()=>window.__calls)));
await p.waitForTimeout(500);
await p.evaluate(()=>document.dispatchEvent(new Event('visibilitychange')));await p.waitForTimeout(1200);
const st=await p.evaluate(()=>{const S=JSON.parse(localStorage.getItem('tracker-deen-v1'));const d=S.days['2026-12-11'];return{salah:d.salah,proof:Object.keys(d.proof||{}),rj:S.rj}});
console.log('after rejection',JSON.stringify(st));
console.log('toast:',await p.evaluate(()=>document.querySelector('#toast').innerText));
console.log('ERR',errs);await b.close()})();
