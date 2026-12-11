s=open('app_v5.html').read()
def rep(old,new):
    global s
    assert s.count(old)==1,('count',s.count(old),old[:80])
    s=s.replace(old,new)

# ---------- CSS ----------
css=r'''
/* Agenda & tâches */
input[type=time],input[type=date]{width:100%;min-height:52px;border-radius:18px;border:1.5px solid var(--line);background:var(--surface);padding:0 16px;color:var(--ink);font-weight:600}
.wkh{display:flex;align-items:center;justify-content:space-between;gap:8px}
.wkh b{font-size:16px;font-weight:800;letter-spacing:-.02em}
.wkh .icon-btn{width:38px;height:38px}
.wks{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;background:var(--surface);border:1px solid var(--line);border-radius:26px;padding:8px 4px;box-shadow:var(--shadow)}
.wd{display:flex;flex-direction:column;align-items:center;gap:3px;padding:2px 0;font-weight:700}
.wd span.l{font-size:11.5px;color:var(--ink3)}
.wd b{font-size:16px;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;font-weight:800}
.wd.tod b{box-shadow:inset 0 0 0 2px var(--accent)}
.wd.sel b{background:var(--accent);color:var(--accentInk);box-shadow:none}
.wd.sel span.l{color:var(--ink)}
.wd .dts{display:flex;gap:3px;height:5px}
.wd .dt{width:5px;height:5px;border-radius:50%;background:var(--c)}
.ag{padding:8px 16px 8px 14px}
.agi,.agn,.agg{position:relative;display:grid;grid-template-columns:44px 50px 1fr 36px;gap:10px;align-items:start;padding:7px 0}
.agi::before,.agn::before,.agg::before{content:"";position:absolute;left:calc(44px + 10px + 24px);top:0;bottom:0;width:2px;background:var(--line)}
.agi .tlt{padding-top:16px}
.agi .tlp{height:var(--ph,50px);border-radius:25px;background:var(--fillbg,var(--pbg));align-self:start}
.agi.done .tlp{background:var(--pfg);color:var(--pbg)}
.agi .tlm{padding-top:3px;align-self:start}
.agi .tlm b{font-size:16px}
.agi .tlc{margin-top:8px}
.agi.done .tlc{background:var(--stc,var(--accent));border-color:var(--stc,var(--accent));color:var(--accentInk)}
.agi.done .tlm b{color:var(--ink2);text-decoration:line-through;text-decoration-color:var(--ink3)}
.agi.s-late{--stc:var(--late)}.agi.s-qaza{--stc:var(--sky)}
.agi.live .tlp::after{content:"";position:absolute;inset:-4px;border-radius:29px;border:2px solid var(--pfg);opacity:.6}
.agi.pr1 .tlc:not(:disabled){border-color:var(--st-missed)}
.agn{align-items:center;padding:3px 0}
.agn .tlt{color:var(--accent);font-weight:800}
:root:not([data-theme="light"]) .agn .tlt{color:var(--lime)}
@media (prefers-color-scheme:light){:root:not([data-theme="dark"]) .agn .tlt{color:var(--accent)}}
.nowdot{justify-self:center;width:12px;height:12px;border-radius:50%;background:var(--lime);box-shadow:0 0 0 4px color-mix(in srgb,var(--lime) 30%,transparent);position:relative;z-index:1}
.nowl{display:flex;align-items:center;gap:8px;grid-column:3/5;font-size:11.5px;font-weight:800;color:var(--ink2)}
.nowl::after{content:"";flex:1;height:2px;border-radius:2px;background:var(--lime)}
.agg .gapx{grid-column:3/5;font-size:12.5px;color:var(--ink3);font-weight:600;padding:2px 0 6px}
.gapx button{font-weight:800;color:var(--noor);margin-left:6px}
.row.pr1:not(.done) .ckc{border-color:var(--st-missed);background:color-mix(in srgb,var(--st-missed) 14%,transparent)}
.row.pr2:not(.done) .ckc{border-color:var(--late);background:color-mix(in srgb,var(--late) 14%,transparent)}
.row.pr3:not(.done) .ckc{border-color:var(--sky);background:color-mix(in srgb,var(--sky) 14%,transparent)}
.cell.fut{background:var(--surface2);color:var(--ink3)}
.cell .td{position:absolute;bottom:4px;width:5px;height:5px;border-radius:50%;background:currentColor;opacity:.7}
.qa{display:flex;gap:8px}
.qa input{flex:1}
.chips.scroll{flex-wrap:nowrap;overflow-x:auto;margin:0 calc(-1*var(--gx));padding:0 var(--gx);scrollbar-width:none}
.chips.scroll::-webkit-scrollbar{display:none}
.chips.scroll .chip{flex:none}
.chip.pc1.on{background:var(--st-missed);color:#fff}.chip.pc2.on{background:var(--late);color:#1A0A00}.chip.pc3.on{background:var(--sky);color:#001520}.chip.pc4.on{background:var(--ink3);color:#fff}
.addopt{display:flex;align-items:center;gap:14px;width:100%;padding:12px;border-radius:22px;background:var(--surface);border:1px solid var(--line);text-align:left;margin-top:10px}
.addopt b{display:block;font-size:16px;font-weight:700}
.addopt small{color:var(--ink2);font-size:12.5px}
'''
rep("@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}", css+"@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}")

# ---------- icons ----------
rep(" moon:'"," calendar:'<rect x=\"3.500\" y=\"5\" width=\"17\" height=\"15.500\" rx=\"3\"/><path d=\"M3.500 10h17M8 3v4M16 3v4\"/>',\n clock:'<circle cx=\"12\" cy=\"12\" r=\"8.500\"/><path d=\"M12 7.500V12l3 2\"/>',\n moon:'")

# ---------- state ----------
rep("function defaultState(){const c=cityFromTz();return{v:1,","function defaultState(){const c=cityFromTz();return{v:1,tasks:[],")
rep("  S.challenges={salah30:{start:addDays(t,-12)}};","  seedTasks();S.challenges={salah30:{start:addDays(t,-12)}};")

js=r'''
/* ---------- Agenda & tâches ---------- */
UI.ad=null;UI.ag='day';UI.amo=0;UI.tf={proj:'all',prio:0};UI.qa='';UI.nt=null;
const PRIO={1:{l:'P1 · Urgent',c:'var(--st-missed)'},2:{l:'P2 · Important',c:'var(--late)'},3:{l:'P3 · Normal',c:'var(--sky)'},4:{l:'P4 · Libre',c:'var(--ink3)'}};
const RECL={'':'Une fois',d:'Chaque jour',wd:'Jours ouvrés',w:'Chaque semaine',m:'Chaque mois'};
const agDate=()=>UI.ad||today();
function occurs(t,k){if(!t.date||k<t.date)return false;if(!t.rec)return t.date===k;const dw=dateK(k).getUTCDay();return t.rec==='d'||(t.rec==='wd'&&dw>0&&dw<6)||(t.rec==='w'&&dw===dateK(t.date).getUTCDay())||(t.rec==='m'&&parseK(k)[2]===parseK(t.date)[2])}
const tDone=(t,k)=>t.rec?!!(t.dd&&t.dd[k]):!!t.done;
const tasksOn=k=>S.tasks.filter(t=>occurs(t,k));
const tmin=s=>{const[h,m]=s.split(':').map(Number);return h*60+m};
const minT=m=>`${pad(Math.floor(m/60)%24)}:${pad(m%60)}`;
const overdue=()=>{const t=today();return S.tasks.filter(x=>!x.rec&&!x.done&&x.date&&x.date<t)};
const nextDow=w=>{let k=today();while(dateK(k).getUTCDay()!==w)k=addDays(k,1);return k};
function relD(k){const d=diffDays(today(),k);return d===0?"Aujourd'hui":d===1?'Demain':d===-1?'Hier':cap(fmtD(k,{weekday:'short',day:'numeric',month:'short'}))}
const durL=m=>m<60?m+' min':(m%60?Math.floor(m/60)+' h '+pad(m%60):Math.floor(m/60)+' h');
function seedTasks(){const t=today(),T=(title,off,time,dur,prio,proj,rec)=>({id:'t'+Math.random().toString(36).slice(2,8),title,date:off===null?null:addDays(t,off),time:time||'',dur:dur||0,prio:prio||4,proj:proj||'autre',rec:rec||'',done:false,dd:{}});
  S.tasks=[T("Réunion d'équipe",0,'10:00',60,2,'travail'),T('Séance de sport',0,'18:30',60,2,'sport','wd'),T('Appeler les parents',0,'',0,3,'social'),T('Préparer les repas de la semaine',1,'',0,4,'sante'),T('Rendre le rapport',2,'14:00',90,1,'travail'),T('Lecture 20 pages',0,'21:00',30,4,'esprit','d'),T('Payer le loyer',5,'',0,1,'finance'),T('Idées de projets',null,'',0,4,'autre'),T('Rendez-vous médecin',-1,'',0,2,'sante')]}
function toggleTask(id,k,ev){commit(()=>{const t=S.tasks.find(x=>x.id===id);if(!t)return;if(t.rec){t.dd=t.dd||{};if(t.dd[k])delete t.dd[k];else t.dd[k]=true}else{t.done=!t.done;t.doneAt=t.done?today():null}},{ev,pop:'t'+id});buzz()}
function toggleHabitK(id,k,ev){const h=S.habits.find(x=>x.id===id);commit(()=>{const d=day(k,true);if(d.habits[id]){delete d.habits[id];if(d.hv)delete d.hv[id]}else{d.habits[id]=true;if(h.type==='count'){d.hv=d.hv||{};d.hv[id]=h.target}}},{ev,pop:'h'+id});buzz()}
function parseQuick(str){let date=null,time='',prio=4,proj='autre',rec='',title=' '+str+' ';
  const m=(re,fn)=>{title=title.replace(re,(...a)=>{fn(a);return ' '})};
  m(/\s(p[1-4])(?=\s)/i,a=>prio=+a[1][1]);
  m(/\s#([\wéèêàç]+)(?=\s)/i,a=>{const q=a[1].toLowerCase();const c=CAT.find(c=>c.id.startsWith(q)||c.n.toLowerCase().startsWith(q));if(c)proj=c.id});
  m(/\s(?:chaque jour|tous les jours)(?=\s)/i,()=>{rec='d';date=date||today()});
  m(/\s(?:chaque semaine)(?=\s)/i,()=>{rec='w'});
  m(/\sapr[eè]s[- ]demain(?=\s)/i,()=>date=addDays(today(),2));
  m(/\sdemain(?=\s)/i,()=>date=addDays(today(),1));
  m(/\s(?:aujourd'hui|auj)(?=\s)/i,()=>date=today());
  const dn=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
  m(/\s(dimanche|lundi|mardi|mercredi|jeudi|vendredi|samedi)(?=\s)/i,a=>{const w=dn.indexOf(a[1].toLowerCase());let k=addDays(today(),1);while(dateK(k).getUTCDay()!==w)k=addDays(k,1);date=k});
  m(/\s(?:à\s*)?(\d{1,2})[h:](\d{2})?(?=\s)/i,a=>{const h=+a[1],mi=+(a[2]||0);if(h<24&&mi<60){time=`${pad(h)}:${pad(mi)}`;date=date||today()}});
  title=title.replace(/\s+/g,' ').trim();return{title,date,time,prio,proj,rec}}
function newT(date,time,dur){return{id:null,title:'',date:date===undefined?agDate():date,time:time||'',dur:time?(dur||30):0,prio:4,proj:'autre',rec:''}}
function taskRow(x,k,showDate){const c=catOf(x.proj),meta=[];if(showDate&&x.date)meta.push(relD(x.date));if(x.time)meta.push(x.time+(x.dur?'–'+minT(tmin(x.time)+x.dur):''));meta.push(c.n);if(x.rec)meta.push('↻ '+RECL[x.rec]);
  return rowH({id:'t'+x.id,ico:c.e,tone:TONE[x.proj]||'la',title:esc(x.title),sub:meta.join(' · '),done:tDone(x,k),cls:'pr'+x.prio,act:'ttog',data:`data-id="${x.id}" data-k="${k}"`,mact:'edittask',mdata:`data-id="${x.id}"`})}
function homeTasks(k){
  const L=tasksOn(k).concat(overdue().filter(x=>x.date!==k)).sort((a,b)=>tDone(a,k)-tDone(b,k)||(a.time||'99').localeCompare(b.time||'99')||a.prio-b.prio);
  const open=L.filter(x=>!tDone(x,k)).length;
  return `<div class="sec-h"><h3>Tâches du jour</h3><button class="tiny" data-act="go" data-v="plan">${L.length?open+' à faire · ':''}Agenda</button></div>`+(L.length?`<div class="list">${L.slice(0,5).map(x=>taskRow(x,k,x.date&&x.date<k)).join('')}</div>`:`<button class="list" style="width:100%;text-align:left;padding:16px 18px" data-act="newtask" data-date="${k}"><b>Aucune tâche aujourd'hui</b><p class="muted small">Ajoute ce que tu as à faire : travail, courses, rendez-vous…</p></button>`);
}
function dayItems(k){
  const items=[],t=ptimes(k),d=day(k);
  SAL.forEach(p=>items.push({kind:'prayer',p,start:Math.round(t[p]*60),dur:20,done:isDone(d.salah[p]),st:d.salah[p]}));
  tasksOn(k).filter(x=>x.time).forEach(x=>items.push({kind:'task',t:x,start:tmin(x.time),dur:x.dur||30,done:tDone(x,k)}));
  return items.sort((a,b)=>a.start-b.start);
}
function agItem(it,k,isT,nowM){
  const live=isT&&nowM>=it.start&&nowM<it.start+it.dur&&!it.done,end=it.start+it.dur;
  let pill,main,chk,cls='agi',st='';
  if(it.kind==='prayer'){const p=it.p;st=`--pbg:var(--${{fajr:'la',dhuhr:'bu',asr:'mi',maghrib:'co',isha:'sk'}[p]}-bg);--pfg:var(--${{fajr:'la',dhuhr:'bu',asr:'mi',maghrib:'co',isha:'sk'}[p]}-fg)`;
    pill=ic(PICO[p]);main=`<button class="tlm" data-act="shk" data-p="${p}" data-k="${k}"><b>${SALN[p]}<span class="kufi">${ARN[p]}</span></b><small>${it.st?SLBL[it.st]:'Prière'} · ${durL(it.dur)}</small></button>`;
    chk=`<button class="tlc" data-act="salk" data-p="${p}" data-k="${k}" aria-label="Cocher ${SALN[p]}">${ic('check')}</button>`;cls+=` p-${p} ${it.st?'s-'+it.st:''}`}
  else{const x=it.t,c=catOf(x.proj),tone=TONE[x.proj]||'la';st=`--pbg:var(--${tone}-bg);--pfg:var(--${tone}-fg)`;
    pill=`<span style="font-size:22px;line-height:1">${c.e}</span>`;
    main=`<button class="tlm" data-act="edittask" data-id="${x.id}"><b>${esc(x.title)}</b><small>${minT(it.start)}–${minT(end)} · ${durL(it.dur)}${x.rec?' · ↻':''}</small></button>`;
    chk=`<button class="tlc" data-act="ttog" data-id="${x.id}" data-k="${k}" aria-label="Cocher ${esc(x.title)}">${ic('check')}</button>`;cls+=` pr${x.prio}`}
  const ph=it.kind==='prayer'?50:Math.min(150,Math.max(50,Math.round(it.dur*1.05)));
  if(live){const f=Math.round((nowM-it.start)/it.dur*100);st+=`;--fillbg:linear-gradient(to bottom,color-mix(in srgb,var(--pfg) 40%,var(--pbg)) ${f}%,var(--pbg) ${f}%)`}
  return `<div class="${cls} ${it.done?'done':''} ${live?'live':''} ${POP==='s'+it.p||POP==='t'+(it.t&&it.t.id)?'pop':''}" style="${st};--ph:${ph}px"><span class="tlt">${minT(it.start)}</span><span class="tlp">${pill}</span>${main}${chk}</div>`;
}
function vTimeline(k){
  const isT=k===today(),n=nowIn(S.loc.tz),nowM=Math.round(n.h*60),items=dayItems(k);let h='',nd=!isT,prevEnd=null;
  const nowRow=`<div class="agn"><span class="tlt">${minT(nowM)}</span><span class="nowdot"></span><span class="nowl">Maintenant</span></div>`;
  items.forEach(it=>{
    if(!nd&&it.start>nowM){h+=nowRow;nd=true}
    if(prevEnd!==null&&it.start-prevEnd>=60&&(k>=today()))h+=`<div class="agg"><span></span><span></span><div class="gapx">${durL(it.start-prevEnd)} libres <button data-act="newtask" data-date="${k}" data-time="${minT(Math.min(prevEnd+10,23*60))}">+ Ajouter</button></div></div>`;
    h+=agItem(it,k,isT,nowM);prevEnd=Math.max(prevEnd===null?0:prevEnd,it.start+it.dur)});
  if(!nd)h+=nowRow;
  return `<div class="tl ag">${h}</div>`;
}
function weekStrip(k){
  const dow=(dateK(k).getUTCDay()+6)%7,start=addDays(k,-dow),t=today();let h='';
  for(let i=0;i<7;i++){const kk=addDays(start,i),dots=tasksOn(kk).slice(0,3).map(x=>`<span class="dt" style="--c:var(--${TONE[x.proj]||'la'}-fg)"></span>`).join('');
    h+=`<button class="wd ${kk===k?'sel':''} ${kk===t?'tod':''}" data-act="agday" data-k="${kk}" aria-label="${fmtD(kk,{weekday:'long',day:'numeric',month:'long'})}"><span class="l">${fmtD(kk,{weekday:'narrow'}).toUpperCase()}</span><b class="num">${parseK(kk)[2]}</b><span class="dts">${dots}</span></button>`}
  return `<div class="stack" style="gap:10px"><div class="wkh"><button class="icon-btn" data-act="agweek" data-n="-1" aria-label="Semaine précédente">${ic('chevL')}</button><b>${cap(fmtD(k,{month:'long',year:'numeric'}))}</b><div class="row-flex" style="gap:6px">${k!==t?`<button class="btn sm soft" data-act="agtoday">Aujourd'hui</button>`:''}<button class="icon-btn" data-act="agweek" data-n="1" aria-label="Semaine suivante">${ic('chevR')}</button></div></div><div class="wks">${h}</div></div>`;
}
function monthAg(){
  const t=today(),k=agDate(),[y,m]=parseK(t),base=new Date(Date.UTC(y,m-1+UI.amo,1,12)),Y=base.getUTCFullYear(),M=base.getUTCMonth()+1,dim=new Date(Date.UTC(Y,M,0)).getUTCDate(),off=(base.getUTCDay()+6)%7;
  let c=['L','M','M','J','V','S','D'].map(x=>`<div class="dn">${x}</div>`).join('')+'<i class="cell void"></i>'.repeat(off);
  for(let i=1;i<=dim;i++){const kk=`${Y}-${pad(M)}-${pad(i)}`,n=tasksOn(kk).length,cls=kk>t?'fut':kk<S.installDate?'':'l'+lvl(kk);
    c+=`<button class="cell ${cls} ${kk===t?'today':''} ${kk===k?'sel':''}" data-act="agday" data-k="${kk}">${i}${n?'<span class="td"></span>':''}</button>`}
  const lab=new Intl.DateTimeFormat('fr-FR',{timeZone:'UTC',month:'long',year:'numeric'}).format(base);
  return `<div class="card pad stack" style="gap:12px"><div class="row-flex between"><button class="icon-btn" data-act="agmo" data-n="-1" aria-label="Mois précédent">${ic('chevL')}</button><b style="font-size:18px;text-transform:capitalize">${lab}</b><button class="icon-btn" data-act="agmo" data-n="1" aria-label="Mois suivant">${ic('chevR')}</button></div><div class="cal">${c}</div><p class="tiny muted">Couleur : ta régularité du jour · point : tâches prévues.</p></div>`;
}
function dayBody(k){
  const T=tasksOn(k),isT=k===today(),d=day(k),tdn=T.filter(x=>tDone(x,k)).length,habs=S.habits.filter(h=>habActive(h,k)),hdn=habs.filter(h=>d.habits[h.id]).length;
  const sum=`<div class="card pad row-flex between"><div><p class="eyebrow">${isT?"Aujourd'hui":relD(k)}</p><b style="font-size:18px;font-weight:800;letter-spacing:-.02em">${tdn}/${T.length} tâches · ${hdn}/${habs.length} habitudes</b></div><button class="limebtn" style="background:var(--lime)" data-act="newtask" data-date="${k}">${ic('plus')} Tâche</button></div>`;
  const un=T.filter(x=>!x.time).map(x=>taskRow(x,k)).join('');
  let ib='';if(isT){const qd=d.quran.done,U=S.quran.unit==='minutes'?'min':S.quran.unit;
    ib=rowH({id:'quran',ico:'book',tone:'bu',title:'Quran',sub:qd?`${d.quran.amt} ${U} lus`:`objectif ${S.quran.goal} ${U}`,done:qd,act:'quran',mact:'go',mdata:'data-v="track" data-sub="quran"'})
     +rowH({id:'am',ico:'sunrise',tone:'pe',title:'Adhkar du matin',sub:d.am?'terminés':'après le fajr',done:d.am,act:'adhtog',mact:'go',data:'data-w="am"',mdata:'data-v="track" data-sub="dhikr" data-w="am"'})
     +rowH({id:'pm',ico:'moon',tone:'la',title:'Adhkar du soir',sub:d.pm?'terminés':"après l'asr",done:d.pm,act:'adhtog',mact:'go',data:'data-w="pm"',mdata:'data-v="track" data-sub="dhikr" data-w="pm"'})}
  const hb=habs.map(h=>isT?habRow(h,d):rowH({id:'h'+h.id,ico:h.e,tone:TONE[h.cat]||'la',title:esc(h.name),sub:'',done:!!d.habits[h.id],act:'hk',data:`data-id="${h.id}" data-k="${k}"`,mact:'go',mdata:'data-v="track" data-sub="habits"'})).join('');
  return `${sum}<div><div class="sec-h" style="margin-top:6px"><h3>Programme</h3><span class="tiny">${esc(S.loc.n)}</span></div>${vTimeline(k)}</div>
  ${un?`<div><div class="sec-h" style="margin-top:6px"><h3>Sans horaire</h3></div><div class="list">${un}</div></div>`:''}
  ${(ib||hb)?`<div><div class="sec-h" style="margin-top:6px"><h3>Habitudes & ibadah</h3></div><div class="list">${ib}${hb}</div></div>`:''}`;
}
function vTasks(){
  const t=today(),F=UI.tf,ft=x=>(F.proj==='all'||x.proj===F.proj)&&(!F.prio||x.prio===F.prio);
  const srt=a=>a.slice().sort((x,y)=>(x.time||'99').localeCompare(y.time||'99')||x.prio-y.prio);
  const sec=(ti,rows,right)=>`<div><div class="sec-h" style="margin-top:6px"><h3>${ti}</h3>${right||''}</div><div class="list">${rows}</div></div>`;
  let h='';
  const od=overdue().filter(ft).sort((a,b)=>a.date.localeCompare(b.date));
  if(od.length)h+=sec('En retard',od.map(x=>taskRow(x,x.date,true)).join(''),`<button class="tiny" data-act="resched">Tout reporter à aujourd'hui</button>`);
  for(let i=0;i<7;i++){const k=addDays(t,i),L=srt(tasksOn(k).filter(ft));if(!L.length&&i>0)continue;
    h+=sec(i===0?"Aujourd'hui":i===1?'Demain':cap(fmtD(k,{weekday:'long',day:'numeric',month:'long'})),L.length?L.map(x=>taskRow(x,k)).join(''):`<p class="muted small" style="padding:14px 4px">Rien de prévu. Profite, ou ajoute une tâche.</p>`,`<span class="tiny">${L.filter(x=>tDone(x,k)).length}/${L.length}</span>`)}
  const later=S.tasks.filter(x=>!x.rec&&!x.done&&x.date&&x.date>addDays(t,6)&&ft(x)).sort((a,b)=>a.date.localeCompare(b.date));
  if(later.length)h+=sec('Plus tard',later.map(x=>taskRow(x,x.date,true)).join(''));
  const ib=S.tasks.filter(x=>!x.date&&!x.done&&ft(x));
  if(ib.length)h+=sec('Boîte de réception',ib.map(x=>taskRow(x,t)).join(''),`<span class="tiny">${ib.length}</span>`);
  const dn=S.tasks.filter(x=>!x.rec&&x.done&&ft(x)).sort((a,b)=>(b.doneAt||'').localeCompare(a.doneAt||'')).slice(0,8);
  if(dn.length)h+=sec('Terminées',dn.map(x=>taskRow(x,t,true)).join(''));
  const chips=[['all','Tout']].concat(CAT.map(c=>[c.id,c.e+' '+c.n])).map(x=>`<button class="chip ${F.proj===x[0]?'on':''}" data-act="tflt" data-v="${x[0]}">${x[1]}</button>`).join('');
  const pchips=[0,1,2,3,4].map(p=>`<button class="chip ${p?'pc'+p:''} ${F.prio===p?'on':''}" data-act="pflt" data-v="${p}" style="min-height:34px;font-size:13px">${p?'P'+p:'Toutes priorités'}</button>`).join('');
  return `<div class="qa"><input type="text" id="qadd" data-bind="qadd" maxlength="90" placeholder="Ajouter… ex. Sport demain 18h p2 #sport" value="${esc(UI.qa)}"><button class="btn" style="padding:0 18px" data-act="qadd" aria-label="Ajouter">${ic('plus')}</button></div>
  <div class="chips scroll">${chips}</div><div class="chips scroll">${pchips}</div>${h||'<p class="muted small" style="text-align:center">Aucune tâche pour ce filtre.</p>'}`;
}
function vPlan(){
  const k=agDate(),sub=UI.ag;
  const seg=`<div class="seg">${[['day','Jour'],['month','Mois'],['tasks','Tâches']].map(x=>`<button class="${sub===x[0]?'on':''}" data-act="agsub" data-s="${x[0]}">${x[1]}</button>`).join('')}</div>`;
  const body=sub==='tasks'?vTasks():(sub==='month'?monthAg():weekStrip(k))+dayBody(k);
  return `${header('Agenda',sub==='tasks'?'Tout ce que tu as à faire':cap(fmtD(k,{weekday:'long',day:'numeric',month:'long'}))+' · '+hijri(k).replace(/\s*\d{4}$/,''),`<button class="icon-btn" data-act="newtask" data-date="${k}" aria-label="Nouvelle tâche">${ic('plus')}</button>`)}<div class="stack">${seg}${body}</div>`;
}
function taskSheet(){
  const n=UI.nt,t=today();
  const dch=[["Aujourd'hui",t],['Demain',addDays(t,1)],['Week-end',nextDow(6)],['Sans date','']].map(x=>`<button class="chip ${(n.date||'')===x[1]?'on':''}" data-act="tdate" data-v="${x[1]}">${x[0]}</button>`).join('');
  const dur=[15,30,45,60,90,120].map(m=>`<button class="chip ${n.dur===m?'on':''}" data-act="tdur" data-v="${m}">${durL(m)}</button>`).join('');
  const pr=[1,2,3,4].map(p=>`<button class="chip pc${p} ${n.prio===p?'on':''}" data-act="tprio" data-v="${p}">${PRIO[p].l}</button>`).join('');
  const pj=CAT.map(c=>`<button class="chip ${n.proj===c.id?'on':''}" data-act="tproj" data-v="${c.id}">${c.e} ${c.n}</button>`).join('');
  const rc=Object.keys(RECL).map(r=>`<button class="chip ${n.rec===r?'on':''}" data-act="trec" data-v="${r}">${RECL[r]}</button>`).join('');
  return `<h2 style="font-size:24px">${n.id?'Modifier la tâche':'Nouvelle tâche'}</h2>
  <div class="stack" style="gap:14px;margin-top:14px">
  <div><label class="f" for="ttitle">Titre</label><input type="text" id="ttitle" data-bind="ttitle" maxlength="80" placeholder="Que dois-tu faire ?" value="${esc(n.title)}"></div>
  <div><label class="f">Date</label><div class="chips" style="margin-bottom:8px">${dch}</div><input type="date" data-bind="tdate" value="${n.date||''}" aria-label="Choisir une date"></div>
  <div><label class="f">Heure (optionnel)</label><div class="row-flex"><input type="time" data-bind="ttime" value="${n.time}" aria-label="Heure">${n.time?`<button class="chip" data-act="ttimeclr">Retirer</button>`:''}</div>${n.time?`<div class="chips" style="margin-top:8px">${dur}</div>`:''}</div>
  <div><label class="f">Priorité</label><div class="chips">${pr}</div></div>
  <div><label class="f">Catégorie</label><div class="chips">${pj}</div></div>
  <div><label class="f">Répéter</label><div class="chips">${rc}</div></div>
  <div class="row-flex"><button class="btn grow big" data-act="tsave">${n.id?'Enregistrer':'Ajouter'}</button>${n.id?`<button class="btn ghost" data-act="tdel" style="${UI.arm==='tdel'?'background:var(--st-missed);color:#fff;border-color:transparent':''}" aria-label="Supprimer">${UI.arm==='tdel'?'Confirmer':ic('trash')}</button>`:''}</div></div>`;
}
function addSheet(){
  return `<h2 style="font-size:24px">Ajouter</h2><div>
  <button class="addopt" data-act="newtask" data-date="${agDate()}"><span class="bub t-mi">${ic('check')}</span><span><b>Tâche</b><small>Une chose à faire, avec ou sans horaire</small></span></button>
  <button class="addopt" data-act="newevent"><span class="bub t-sk">${ic('calendar')}</span><span><b>Événement planifié</b><small>Un créneau dans ta journée (rendez-vous, sport…)</small></span></button>
  <button class="addopt" data-act="newhab"><span class="bub t-bu">${ic('leaf')}</span><span><b>Habitude</b><small>Un geste quotidien qui fait pousser ton jardin</small></span></button></div>`;
}
'''
rep("const VIEWS={home:vHome,track:vTrack,garden:vGarden,chal:vChal,stats:vStats,settings:vSettings};", js+"const VIEWS={home:vHome,plan:vPlan,track:vTrack,garden:vGarden,chal:vChal,stats:vStats,settings:vSettings};")

# nav
rep("${tab('home','Jour','home')}${tab('track','Suivi','list')}<button class=\"fab\" data-act=\"go\" data-v=\"track\" data-sub=\"habits\" aria-label=\"Ajouter une habitude\">${ic('plus')}</button>${tab('garden','Jardin','leaf')}${tab('chal','Défis','flag')}","${tab('home','Jour','home')}${tab('plan','Agenda','calendar')}<button class=\"fab\" data-act=\"fab\" aria-label=\"Ajouter\">${ic('plus')}</button>${tab('track','Suivi','list')}${tab('garden','Jardin','leaf')}")
# home
rep("${greet}${hero}${bento}","${greet}${hero}${bento}${homeTasks(k)}")
rep("<div class=\"sec-h\"><h3>Mon jardin</h3></div>${garden}`;","<div class=\"sec-h\"><h3>Mon jardin</h3></div>${garden}<button class=\"btn soft block\" style=\"margin-top:18px\" data-act=\"go\" data-v=\"chal\">${ic('flag')} Défis 30 jours</button>`;")
rep("header('Constance','Ton calendrier de régularité')","header('Constance','Ton calendrier de régularité',`<button class=\"icon-btn\" data-act=\"go\" data-v=\"chal\" aria-label=\"Défis\">${ic('flag')}</button>`)")
# sheets
rep("  else if(SHEET.type==='city'){","  else if(SHEET.type==='task')h=taskSheet();\n  else if(SHEET.type==='add')h=addSheet();\n  else if(SHEET.type==='city'){")
# actions
acts=r'''  case 'fab':openSheet({type:'add'});break;
  case 'newtask':UI.arm=null;UI.nt=newT(D.date,D.time);openSheet({type:'task'});break;
  case 'newevent':{const m=Math.min(23*60,Math.ceil(nowIn(S.loc.tz).h*60/30)*30);UI.arm=null;UI.nt=newT(agDate(),minT(m),60);openSheet({type:'task'});break}
  case 'newhab':closeSheet();UI.enter=true;UI.view='track';UI.sub='habits';render();window.scrollTo(0,0);break;
  case 'edittask':{const x=S.tasks.find(y=>y.id===D.id);if(!x)break;UI.arm=null;UI.nt={id:x.id,title:x.title,date:x.date,time:x.time||'',dur:x.dur||0,prio:x.prio,proj:x.proj,rec:x.rec||''};openSheet({type:'task'});break}
  case 'tdate':UI.nt.date=D.v||null;if(!D.v)UI.nt.rec='';renderSheet();break;
  case 'ttimeclr':UI.nt.time='';UI.nt.dur=0;renderSheet();break;
  case 'tdur':UI.nt.dur=+D.v;renderSheet();break;
  case 'tprio':UI.nt.prio=+D.v;renderSheet();break;
  case 'tproj':UI.nt.proj=D.v;renderSheet();break;
  case 'trec':UI.nt.rec=D.v;if(D.v&&!UI.nt.date)UI.nt.date=today();renderSheet();break;
  case 'tsave':{const n=UI.nt,title=n.title.trim();if(!title){toast('Donne un titre à ta tâche.');break}
    if((n.time||n.rec)&&!n.date)n.date=today();
    commit(()=>{const o={title:title.slice(0,80),date:n.date||null,time:n.time||'',dur:n.time?(n.dur||30):0,prio:n.prio,proj:n.proj,rec:n.rec};
      if(n.id){const x=S.tasks.find(y=>y.id===n.id);if(x)Object.assign(x,o)}else S.tasks.push(Object.assign({id:'t'+Date.now().toString(36)+Math.floor(Math.random()*99),done:false,dd:{}},o))});
    closeSheet();toast(n.id?'Tâche mise à jour.':'Tâche ajoutée à ton agenda.');break}
  case 'tdel':if(UI.arm==='tdel'){const id=UI.nt.id;commit(()=>{S.tasks=S.tasks.filter(x=>x.id!==id)});UI.arm=null;closeSheet();toast('Tâche supprimée.')}else{UI.arm='tdel';renderSheet()}break;
  case 'ttog':toggleTask(D.id,D.k,ev);break;
  case 'hk':toggleHabitK(D.id,D.k,ev);break;
  case 'salk':{const cur=day(D.k).salah[D.p];if(D.k>k0){toast("Cette prière n'est pas encore arrivée.");break}if(!cur&&!prayerOpen(D.k,D.p)){toast(`${SALN[D.p]} n'est pas encore entrée. Reviens à ${fmtT(ptimes(D.k)[D.p])}.`);break}setSalah(D.k,D.p,cur||'ontime',ev);break}
  case 'shk':if(D.k>k0){toast("Cette prière n'est pas encore arrivée.");break}if(!day(D.k).salah[D.p]&&!prayerOpen(D.k,D.p)){toast(`${SALN[D.p]} n'est pas encore entrée. Reviens à ${fmtT(ptimes(D.k)[D.p])}.`);break}openSheet({type:'prayer',p:D.p,k:D.k});break;
  case 'agsub':UI.ag=D.s;render();window.scrollTo(0,0);break;
  case 'agday':UI.ad=D.k===k0?null:D.k;render();break;
  case 'agweek':UI.ad=addDays(agDate(),7*+D.n);render();break;
  case 'agtoday':UI.ad=null;UI.amo=0;render();break;
  case 'agmo':UI.amo+=+D.n;render();break;
  case 'tflt':UI.tf.proj=D.v;render();break;
  case 'pflt':UI.tf.prio=+D.v;render();break;
  case 'resched':commit(()=>{overdue().forEach(x=>x.date=k0)});toast('Tâches reportées à aujourd\'hui.');break;
  case 'qadd':{const q=parseQuick(UI.qa);if(!q.title){toast('Écris ta tâche, par exemple « Sport demain 18h ».');break}
    commit(()=>{S.tasks.push({id:'t'+Date.now().toString(36)+Math.floor(Math.random()*99),title:q.title.slice(0,80),date:q.date,time:q.time,dur:q.time?30:0,prio:q.prio,proj:q.proj,rec:q.rec,done:false,dd:{}})});
    UI.qa='';render();toast(q.date?`Ajoutée : ${relD(q.date).toLowerCase()}${q.time?' à '+q.time:''}.`:'Ajoutée à ta boîte de réception.');break}
'''
rep("  case 'sheetclose':closeSheet();break;","  case 'sheetclose':closeSheet();break;\n"+acts)
# input binding
rep("else if(b==='obname')UI.ob.name=t.value});","else if(b==='obname')UI.ob.name=t.value;else if(b==='ttitle')UI.nt.title=t.value;else if(b==='qadd')UI.qa=t.value;else if(b==='tdate'){UI.nt.date=t.value||null}else if(b==='ttime'){UI.nt.time=t.value;if(t.value&&!UI.nt.dur)UI.nt.dur=30}});")
rep("else if(b==='obcity')UI.ob.city=+t.value});","else if(b==='obcity')UI.ob.city=+t.value;else if(b==='tdate'||b==='ttime')renderSheet()});")
rep("document.addEventListener('keydown',e=>{if(e.key==='Escape'){","document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id==='qadd'){act('qadd',e.target,e);return}if(e.key==='Enter'&&e.target.id==='ttitle'){act('tsave',e.target,e);return}if(e.key==='Escape'){")
open('app.html','w').write(s)
print('ok',len(s))
