import re
s=open('app_v9.html').read()
def rep(old,new,cnt=1):
    global s
    assert s.count(old)==cnt,(s.count(old),old[:90]);s=s.replace(old,new)
def seg(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]

# ---- state
rep("settings:{theme:'auto',method:c.m,asr:'standard',email:''}}}","settings:{theme:'auto',method:c.m,asr:'standard',email:''},spent:[]}}")
# ---- icons
rep(" arrowur:'<path d=\"M7 17L17 7M8 7h9v9\"/>',",""" arrowur:'<path d="M7 17L17 7M8 7h9v9"/>',
 star:'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.200 9.500l6.100-.9z"/>',
 zap:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 gift:'<path d="M3 9h18v4H3zM5 13v8h14v-8M12 9v12M12 9c-2.500 0-4-1-4-2.500S9.500 4 12 9zm0 0c2.500 0 4-1 4-2.500S14.500 4 12 9z"/>',
 lock:'<rect x="5" y="11" width="14" height="10" rx="2.500"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',""")

# ---- XP engine, inserted before commit's let POP line
engine = r"""
/* ---------- XP · niveaux · points ---------- */
const XPS={ontime:20,late:12,qaza:8},XP_Q=25,XP_A=15,XP_H=10,XP_T={1:30,2:20,3:15,4:10},XP_TCAP=120,XP_FULL=50,XP_ALL5=30;
const tXP=p=>XP_T[p]||10;
function xpParts(k){
  const d=S.days[k]||EMPTY;let pr=0,on=0;
  SAL.forEach(p=>{const st=d.salah[p];if(XPS[st]){pr+=XPS[st];if(st==='ontime')on++}});
  const q=d.quran.done?XP_Q:0,ad=(d.am?XP_A:0)+(d.pm?XP_A:0);
  let hb=0;S.habits.forEach(h=>{if(d.habits[h.id])hb+=XP_H});
  let tk=0;S.tasks.forEach(t=>{const ok=t.rec?!!(t.dd&&t.dd[k]):(t.done&&(t.doneAt||t.date)===k);if(ok)tk+=tXP(t.prio)});tk=Math.min(tk,XP_TCAP);
  let bo=0;if(on===5)bo+=XP_ALL5;if(k>=S.installDate&&S.days[k]&&score(k)>=1)bo+=XP_FULL;
  return{pr,q,ad,hb,tk,bo,tot:pr+q+ad+hb+tk+bo};
}
const xpDayV=k=>xpParts(k).tot;
function xpTot(){const ks=new Set(Object.keys(S.days));S.tasks.forEach(t=>{if(t.doneAt)ks.add(t.doneAt);if(t.dd)for(const k in t.dd)ks.add(k);if(t.done&&!t.rec&&t.date&&!t.doneAt)ks.add(t.date)});let n=0;ks.forEach(k=>{n+=xpDayV(k)});return n}
const lvAt=n=>60*(n-1)*(n-1);
function lvInfo(xp){const lv=Math.floor(Math.sqrt(Math.max(0,xp)/60))+1,a=lvAt(lv),b=lvAt(lv+1);return{lv,a,b,cur:xp-a,need:b-xp,span:b-a,pct:(xp-a)/(b-a)}}
const LTITLES=[[1,'Graine'],[3,'Pousse'],[5,'Rameau'],[10,'Arbre'],[15,'Palmier'],[20,'Olivier'],[30,'Noor']];
const lvTitle=l=>{let t=LTITLES[0][1];LTITLES.forEach(x=>{if(l>=x[0])t=x[1]});return t};
const spentTot=()=>(S.spent||[]).reduce((a,x)=>a+(x.pts||0),0);
const ptsBal=()=>Math.max(0,xpTot()-spentTot());
const nf=n=>Math.round(n).toLocaleString('fr-FR');
function showXP(delta,x,y){const f=$('#fx');if(!f||!delta)return;const e=document.createElement('div');e.className='xpf'+(delta<0?' neg':'');e.textContent=(delta>0?'+':'−')+Math.abs(delta)+' XP';
  if(x==null){x=innerWidth/2;y=innerHeight*.4}e.style.left=Math.min(innerWidth-50,Math.max(50,x))+'px';e.style.top=(y-18)+'px';f.appendChild(e);setTimeout(()=>e.remove(),1500)}
function levelUp(lv){const o=document.createElement('div');o.className='lvup';o.innerHTML=`<div class="lvc"><span class="lvs">${ic('star')}</span><p>Niveau supérieur</p><b class="num">${lv}</b><h3>${lvTitle(lv)}</h3><small>Macha'Allah, continue comme ça.</small><button class="btn" data-lvx="1">Continuer</button></div>`;
  o.addEventListener('click',()=>o.remove());document.body.appendChild(o);burst(innerWidth/2,innerHeight/2.3,30);setTimeout(()=>o.remove(),6000)}
"""
rep("let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';",engine+"let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';")
seg("function commit(fn,o={}){","function setSalah(",
"""function commit(fn,o={}){
  const x0=xpTot(),l0=lvInfo(x0).lv;fn();save();POP=o.pop||null;render();
  const hasEv=o.ev&&o.ev.clientX!=null;
  if(hasEv)burst(o.ev.clientX,o.ev.clientY);
  const x1=xpTot(),dx=x1-x0,l1=lvInfo(x1).lv;
  if(dx)showXP(dx,hasEv?o.ev.clientX:null,hasEv?o.ev.clientY:null);
  if(l1>l0)setTimeout(()=>levelUp(l1),450);
  if(SHEET)renderSheet();
}
""")

# ---- habits: time field
rep("function newH(c){c=c||'islam';return{name:'',","function newH(c){c=c||'islam';return{time:'',name:'',")
rep("days:p.days,created:today()}}","days:p.days,time:p.time||'',created:today()}}")
rep("days:nh.days.slice()}))});UI.newHabit=newH(nh.cat);render();toast('Une nouvelle graine est plantée dans ton jardin 🌱');break}","days:nh.days.slice(),time:nh.time||''}))});UI.newHabit=newH(nh.cat);render();toast('Habitude ajoutée · +10 XP à chaque fois ⚡');break}")
rep("""   <div><label class="f">Jours concernés</label>""","""   <div><label class="f" for="htime">Heure habituelle (optionnel)</label><input type="time" id="htime" data-bind="htime" value="${nh.time||''}"></div>
   <div><label class="f">Jours concernés</label>""")
rep("Ajouter à mon jardin</button></div>`;","Ajouter à ma journée</button></div>`;")
rep("Chaque habitude devient une plante.","Chaque habitude cochée rapporte 10 XP.")
rep("else if(b==='htarget')UI.newHabit.target=t.value;","else if(b==='htime')UI.newHabit.time=t.value;else if(b==='htimeset'){const h=S.habits.find(x=>x.id===t.dataset.id);if(h){h.time=t.value;save()}}else if(b==='htarget')UI.newHabit.target=t.value;")
rep("""${daysLbl(h)} · série ${streakFor(h.id)} j</p></div>""","""${daysLbl(h)} · série ${streakFor(h.id)} j</p></div><input type="time" class="tin" data-bind="htimeset" data-id="${h.id}" value="${h.time||''}" aria-label="Heure de ${esc(h.name)}">""")
rep("Un geste quotidien qui fait pousser ton jardin","Un geste quotidien qui rapporte de l'XP")

# ---- home
hero_new = r"""  const xt=xpTot(),L=lvInfo(xt),xd=xpDayV(k),pts=ptsBal(),offL=C*(1-Math.max(.02,L.pct));
  const hero=`<section class="hero"><div class="hero-top"><span class="lab">Niveau ${L.lv} · ${lvTitle(L.lv)}</span><button class="arrow-btn" data-act="go" data-v="xp" aria-label="Voir mon niveau">${ic('arrowur')}</button></div>
  <div class="hero-main"><div class="rb"><svg viewBox="0 0 128 128" aria-hidden="true"><circle class="t" cx="64" cy="64" r="54"/><circle class="f" cx="64" cy="64" r="54" stroke-dasharray="${C}" stroke-dashoffset="${UI.cu&&!reduce?C:offL}" data-off="${offL}"/></svg><div class="c"><b class="num">${L.lv}</b><span>NIVEAU</span></div></div>
  <div class="hero-txt"><div><p class="hl num">${nf(xt)} XP</p><p class="sb">Encore ${nf(L.need)} XP pour le niveau ${L.lv+1}</p><span class="xpchip">${ic('zap')} +${nf(xd)} aujourd'hui</span></div>${u.done<u.total?`<button class="limebtn" data-act="checkall">${ic('check')} Tout cocher</button>`:''}</div></div>
  <button class="np" data-act="go" data-v="track" data-sub="salah"><span class="kufi">${ARN[nx.p]}</span><span><b>${SALN[nx.p]}</b><small id="nxc">dans ${fmtIn(nx.in)}</small></span><span class="tm num">${fmtT(nx.t)}</span></button></section>`;
  const bento=`<div class="bento">
   <button class="tile t-pe" data-act="go" data-v="stats"><span class="ib">${ic('flame')}</span><b class="num">${gs}<small>j</small></b><span class="l">Série</span></button>
   <button class="tile t-bu" data-act="go" data-v="xp"><span class="ib">${ic('star')}</span><b class="num">${nf(pts)}</b><span class="l">Points</span></button>
   <button class="tile t-la" data-act="go" data-v="xp"><span class="ib">${ic('zap')}</span><b class="num">+${nf(xd)}</b><span class="l">XP du jour</span></button>
   <button class="tile t-mi" data-act="go" data-v="stats"><span class="ib">${ic('check')}</span><b class="num">${Math.round(u.done/u.total*100)}<small>%</small></b><span class="l">Journée</span></button></div>`;
  const plan=hourPlan(k);
"""
seg("  const hero=`<section class=\"hero\">","  let wkN=0;",hero_new)
# remove the old garden-based vars usage fine; new return
ret_new = r"""  return `${greet}${hero}${bento}
  <div class="sec-h"><h3>Ma journée, heure par heure</h3><button class="tiny" data-act="go" data-v="plan">Agenda</button></div>${plan.html}
  ${plan.un?`<div class="sec-h"><h3>Dans la journée</h3><span class="tiny muted">${plan.unOpen} à faire</span></div><div class="list">${plan.un}</div>`:''}
  <button class="btn soft block" style="margin-top:14px" data-act="newtask" data-date="${k}">${ic('plus')} Ajouter à ma journée</button>
  <div class="sec-h"><h3>Cette semaine</h3><span class="tiny">${wkN}/7 jours</span></div><div class="card wk"><div class="wk-bars">${wk}</div></div>
  <button class="btn soft block" style="margin-top:18px" data-act="go" data-v="chal">${ic('flag')} Défis 30 jours</button>`;
}
"""
seg("  const garden=`<button class=\"gcard\"","function vSalah(){",ret_new)

hour_fn = r"""
const HT={fajr:'la',dhuhr:'bu',asr:'mi',maghrib:'co',isha:'sk'};
function hcard(it,k){
  const d=day(k),t=ptimes(k),n=nowIn(S.loc.tz);let tone='la',ico='',title='',sub='',act='',data='',mact='',mdata='',pop='',xp=0,lock=false;
  if(it.kind==='prayer'){const p=it.p,st=d.salah[p],open=k!==today()||t[p]<=n.h;tone=HT[p];ico=ic(PICO[p]);title=`${SALN[p]}<span class="kufi">${ARN[p]}</span>`;sub=`${fmtT(t[p])} · ${st?SLBL[st]:open?'À cocher':'À venir'}`;act='salq';data=`data-p="${p}"`;mact='shp';mdata=data;pop='s'+p;xp=XPS[st]||XPS.ontime;lock=!open&&!st}
  else if(it.kind==='task'){const x=it.t,c=catOf(x.proj);tone=TONE[x.proj]||'la';ico=`<span class="em">${c.e}</span>`;title=esc(x.title);sub=`${x.time}${x.dur?'–'+minT(tmin(x.time)+x.dur):''} · ${c.n}${x.rec?' · ↻':''}`;act='ttog';data=`data-id="${x.id}" data-k="${k}"`;mact='edittask';mdata=`data-id="${x.id}"`;pop='t'+x.id;xp=tXP(x.prio)}
  else if(it.kind==='hab'){const h=it.h,cnt=h.type==='count',v=(d.hv||{})[h.id]||0;tone=TONE[h.cat]||'la';ico=`<span class="em">${h.e}</span>`;title=esc(h.name);sub=`${h.time}${cnt?` · ${v}/${h.target} ${esc(h.unit)}`:''}`;act='hab';data=`data-id="${h.id}"`;mact='go';mdata='data-v="track" data-sub="habits"';pop='h'+h.id;xp=XP_H}
  else if(it.kind==='quran'){tone='bu';ico=ic('book');title='Quran';sub=d.quran.done?`${d.quran.amt} ${S.quran.unit==='minutes'?'min':S.quran.unit} lus`:`Suggéré · objectif ${S.quran.goal} ${S.quran.unit==='minutes'?'min':S.quran.unit}`;act='quran';mact='go';mdata='data-v="track" data-sub="quran"';pop='quran';xp=XP_Q}
  else{const w=it.kind;tone=w==='am'?'pe':'la';ico=ic(w==='am'?'sunrise':'moon');title=w==='am'?'Adhkar du matin':'Adhkar du soir';sub=d[w]?'Terminés':'Suggéré';act='adhtog';data=`data-w="${w}"`;mact='go';mdata=`data-v="track" data-sub="dhikr" data-w="${w}"`;pop=w;xp=XP_A}
  return `<div class="hc ${it.done?'done':''} ${it.sug?'sug':''} ${lock?'lock':''} ${POP===pop?'pop':''}" style="--pbg:var(--${tone}-bg);--pfg:var(--${tone}-fg)"><span class="hi">${ico}</span><button class="hm" data-act="${mact}" ${mdata}><b>${title}</b><small>${sub}</small></button><span class="hx">+${xp}</span><button class="hk" data-act="${act}" ${data} ${lock?'aria-disabled="true"':''} aria-label="Cocher : ${esc(title.replace(/<[^>]+>/g,''))}">${ic('check')}</button></div>`;
}
function hourPlan(k){
  const isT=k===today(),n=nowIn(S.loc.tz),nowM=Math.round(n.h*60),t=ptimes(k),d=day(k),items=[];
  SAL.forEach(p=>items.push({kind:'prayer',p,start:Math.round(t[p]*60),done:isDone(d.salah[p])}));
  const tk=tasksOn(k);
  tk.filter(x=>x.time).forEach(x=>items.push({kind:'task',t:x,start:tmin(x.time),done:tDone(x,k)}));
  const hb=S.habits.filter(h=>habActive(h,k));
  hb.filter(h=>h.time).forEach(h=>items.push({kind:'hab',h,start:tmin(h.time),done:!!d.habits[h.id]}));
  items.push({kind:'am',sug:1,start:Math.round((t.fajr+.33)*60),done:!!d.am});
  items.push({kind:'quran',sug:1,start:Math.round((t.fajr+.75)*60),done:!!d.quran.done});
  items.push({kind:'pm',sug:1,start:Math.round((t.asr+.33)*60),done:!!d.pm});
  if(isT)items.push({kind:'now',start:nowM});
  items.sort((a,b)=>a.start-b.start||(a.kind==='now')-(b.kind==='now'));
  const by={};items.forEach(it=>{const h=Math.min(23,Math.floor(it.start/60));(by[h]=by[h]||[]).push(it)});
  const hs=Object.keys(by).map(Number),h0=Math.min(...hs),h1=Math.max(...hs);let html='',run=0,runStart=0;
  const flush=()=>{if(run){html+=`<div class="hrr gap"><span class="hrl">${pad(runStart)}:00</span><div class="hcs"><div class="hfree">${run>1?run+' h':'1 h'} libre${k>=today()?` <button data-act="newtask" data-date="${k}" data-time="${pad(runStart)}:00">+ Ajouter</button>`:''}</div></div></div>`;run=0}};
  for(let h=h0;h<=h1;h++){const g=by[h];
    if(!g){if(!run)runStart=h;run++;continue}flush();
    html+=`<div class="hrr ${isT&&Math.floor(nowM/60)===h?'cur':''}"><span class="hrl">${pad(h)}:00</span><div class="hcs">${g.map(it=>it.kind==='now'?`<div class="hnow"><span></span><b>Maintenant · ${minT(nowM)}</b></div>`:hcard(it,k)).join('')}</div></div>`}
  flush();
  const od=isT?overdue().filter(x=>x.date!==k):[];
  const unT=tk.filter(x=>!x.time).concat(od).sort((a,b)=>tDone(a,k)-tDone(b,k)||a.prio-b.prio);
  const unH=hb.filter(h=>!h.time);
  const un=unT.map(x=>taskRow(x,k,x.date&&x.date<k)).join('')+unH.map(h=>habRow(h,d)).join('');
  const unOpen=unT.filter(x=>!tDone(x,k)).length+unH.filter(h=>!d.habits[h.id]).length;
  return{html:`<div class="hrt">${html}</div>`,un,unOpen};
}
function vHome(){"""
rep("function vHome(){",hour_fn.lstrip('\n'))

# ---- vXp
vxp = r"""
const BADGES=[
 ['Premier pas','Une première prière cochée','moon',()=>Object.keys(S.days).some(k=>SAL.some(p=>isDone(S.days[k].salah[p])))],
 ['Fajr x10','10 Fajr accomplis','sunrise',()=>Object.keys(S.days).filter(k=>isDone(S.days[k].salah.fajr)).length>=10],
 ['Journée complète','Tout coché sur une journée','check',()=>Object.keys(S.days).some(k=>k>=S.installDate&&score(k)>=1)],
 ['Constance 7','7 jours de série','flame',()=>bestStreak(predFor('all'))>=7],
 ['Constance 30','30 jours de série','flame',()=>bestStreak(predFor('all'))>=30],
 ['Lecteur','7 jours de Quran','book',()=>Object.keys(S.days).filter(k=>S.days[k].quran.done).length>=7],
 ['Khatm','Un Coran complet','book',()=>quranTotals().khatms>=1],
 ['Dhikr 1000','1 000 dhikr au tasbih','sun',()=>(S.tasbih.total||0)>=1000],
 ['Organisée','10 tâches terminées','list',()=>S.tasks.filter(t=>t.done).length+S.tasks.reduce((a,t)=>a+(t.dd?Object.keys(t.dd).length:0),0)>=10],
 ['Niveau 5','Atteindre le niveau 5','star',()=>lvInfo(xpTot()).lv>=5],
 ['Niveau 10','Atteindre le niveau 10','star',()=>lvInfo(xpTot()).lv>=10],
 ['Niveau 20','Atteindre le niveau 20','star',()=>lvInfo(xpTot()).lv>=20]];
const TIERS=[[5,'Bronze',5],[10,'Argent',10],[20,'Or',15],[30,'Platine',20]];
const SHOP=[['🕌','Tapis de prière','Mousse douce, voyage',1200,10],['📿','Chapelet en bois','33 perles, fait main',600,5],['📖','Coran de poche','Édition française bilingue',900,10],['🌴','Dattes Medjool','Boîte 1 kg',700,5],['🪔','Bakhoor & brûleur','Coffret découverte',1500,15],['🧴','Huile d\'oud','Sans alcool, 10 ml',2200,20]];
function vXp(){
  const k=today(),xt=xpTot(),L=lvInfo(xt),pts=ptsBal(),xd=xpParts(k),C=2*Math.PI*54;
  const days=[13,12,11,10,9,8,7,6,5,4,3,2,1,0].map(i=>addDays(k,-i)),vals=days.map(xpDayV),mx=Math.max(60,...vals);
  const bars=days.map((kk,i)=>`<div class="wk-c ${i===13?'today':''}"><div class="wk-t" title="${vals[i]} XP"><i style="height:${vals[i]?Math.max(8,vals[i]/mx*100):0}%"></i></div><span>${parseK(kk)[2]}</span></div>`).join('');
  const earn=[['moon','Prière à l\'heure',XPS.ontime,'la'],['moon','Prière en retard / qaza',XPS.late+' / '+XPS.qaza,'mi'],['book','Quran',XP_Q,'bu'],['sun','Adhkar matin ou soir',XP_A,'pe'],['check','Habitude',XP_H,'sk'],['list','Tâche (P1 à P4)',XP_T[1]+' → '+XP_T[4],'co'],['star','5 prières à l\'heure','+'+XP_ALL5,'la'],['flame','Journée complète','+'+XP_FULL,'pe']]
   .map(e=>`<div class="erow"><span class="bub t-${e[3]}">${ic(e[0])}</span><b>${e[1]}</b><span class="tag num">+${e[2]}</span></div>`).join('');
  const bd=BADGES.map(b=>{const ok=!!b[3]();return `<div class="bdg ${ok?'on':''}"><span class="bi">${ic(ok?b[2]:'lock')}</span><b>${b[0]}</b><small>${b[1]}</small></div>`}).join('');
  const cur=TIERS.filter(t=>L.lv>=t[0]).pop(),nxt=TIERS.find(t=>L.lv<t[0]);
  const tiers=TIERS.map(t=>`<div class="tier ${L.lv>=t[0]?'on':''}"><b>${t[1]}</b><span class="num">Niv. ${t[0]}</span><em>−${t[2]} %</em></div>`).join('');
  const shop=SHOP.map(p=>{const can=pts>=p[3];return `<div class="prod"><span class="pe">${p[0]}</span><div class="grow"><b>${p[1]}</b><small>${p[2]}</small><div class="pb"><i style="width:${Math.min(100,pts/p[3]*100)}%"></i></div></div><div class="pr"><b class="num">${nf(p[3])} pts</b><small>−${p[4]} %</small><button class="btn sm ghost" disabled>${can?'Bientôt':'Bientôt'}</button></div></div>`}).join('');
  const hist=(S.spent||[]).slice().reverse().slice(0,8).map(x=>`<div class="erow"><b>${esc(x.label)}</b><span class="tag num">−${nf(x.pts)}</span></div>`).join('');
  return `${header('Niveau','Ton XP, tes points et tes récompenses')}<div class="stack">
  <section class="hero"><div class="hero-top"><span class="lab">${lvTitle(L.lv)}</span></div><div class="hero-main"><div class="rb"><svg viewBox="0 0 128 128" aria-hidden="true"><circle class="t" cx="64" cy="64" r="54"/><circle class="f" cx="64" cy="64" r="54" stroke-dasharray="${C}" stroke-dashoffset="${C*(1-Math.max(.02,L.pct))}"/></svg><div class="c"><b class="num">${L.lv}</b><span>NIVEAU</span></div></div>
  <div class="hero-txt"><div><p class="hl num">${nf(xt)} XP</p><p class="sb">${nf(L.cur)} / ${nf(L.span)} XP vers le niveau ${L.lv+1}</p></div></div></div></section>
  <div class="kpis"><div class="kpi"><p class="eyebrow">Points disponibles</p><b class="num">${nf(pts)}</b></div><div class="kpi"><p class="eyebrow">XP aujourd'hui</p><b class="num">+${nf(xd.tot)}</b></div><div class="kpi"><p class="eyebrow">Série</p><b class="num">${streakFor('all')} j</b></div><div class="kpi"><p class="eyebrow">Record</p><b class="num">${bestStreak(predFor('all'))} j</b></div></div>
  <div class="sec-h"><h3>XP des 14 derniers jours</h3></div><div class="card wk"><div class="wk-bars xp14">${bars}</div></div>
  <div class="sec-h"><h3>Comment gagner de l'XP</h3></div><div class="card pad">${earn}<p class="tiny muted" style="margin-top:10px">Les tâches comptent jusqu'à ${XP_TCAP} XP par jour. Décocher retire l'XP : rien n'est figé, tout reste juste.</p></div>
  <div class="sec-h"><h3>Succès</h3><span class="tiny">${BADGES.filter(b=>b[3]()).length}/${BADGES.length}</span></div><div class="bdgs">${bd}</div>
  <div class="sec-h"><h3>Avantages par niveau</h3></div><div class="card pad"><div class="tiers">${tiers}</div><p class="muted small" style="margin-top:12px">${cur?`Palier actuel : <b>${cur[1]}</b> (−${cur[2]} %).`:'Premier palier au niveau 5.'} ${nxt?`Prochain : ${nxt[1]} au niveau ${nxt[0]}, encore ${nf(lvAt(nxt[0])-xt)} XP.`:'Palier maximum atteint.'}</p></div>
  <div class="sec-h"><h3>Boutique</h3><span class="tag">Aperçu · bientôt</span></div>
  <div class="card pad stack" style="gap:6px"><p class="muted small">Bientôt, tes points se transformeront en réductions sur des produits physiques. Voici un aperçu de ce qui t'attendra. Tes points s'accumulent déjà.</p>${shop}</div>
  <div class="sec-h"><h3>Historique des points</h3></div><div class="card pad">${hist||'<p class="muted small">Rien de dépensé pour l\'instant. Tous tes points sont disponibles.</p>'}</div>
  </div>`;
}
const VIEWS="""
rep("\nconst VIEWS=",vxp.rstrip('\n'))
rep("const VIEWS=\n{home:vHome","const VIEWS={home:vHome") if False else None
rep("{home:vHome,plan:vPlan,track:vTrack,garden:vGarden,","{home:vHome,plan:vPlan,track:vTrack,xp:vXp,garden:vGarden,")
rep("${tab('garden','Jardin','leaf')}","${tab('xp','Niveau','star')}")

# ---- demo / texts
rep("seedDemo();UI.view='garden';render();window.scrollTo(0,0);setTimeout(replay,200);toast('Jardin de démonstration chargé 🌿')","seedDemo();UI.view='home';UI.cu=true;render();window.scrollTo(0,0);toast('Démo chargée · regarde ton niveau ⚡')")
rep("if(a==='obdemo'){seedDemo();UI.view='garden'}","if(a==='obdemo'){seedDemo();UI.view='home'}")
rep("if(a==='obdemo')setTimeout(replay,250);break}","break}")
rep("Charger un jardin de démonstration","Charger des données de démonstration")
rep("Prochaine prière, série principale et mini jardin.","Prochaine prière, série et niveau.")
rep("""<div class="g">${gardenSVG({vb:'20 330 320 190',par:'xMidYMax slice',model,uid:'wg',still:true})}</div></div></div>""","""<div class="wlv"><b class="num">${lvInfo(xpTot()).lv}</b><small>NIVEAU</small></div></div></div>""")
rep("Chaque bonne action fait pousser ton jardin.","Chaque bonne action te fait gagner de l'XP et monter en niveau.")
rep("Voir un jardin déjà fleuri (démo)","Voir une démo avec des données")

# ---- CSS
css = """
/* XP / niveaux */
.xpchip{display:inline-flex;align-items:center;gap:5px;margin-top:8px;padding:5px 11px 5px 8px;border-radius:99px;background:rgba(208,242,76,.16);color:#D0F24C;font-size:12px;font-weight:800}
.xpchip svg.i{width:13px;height:13px}
.hero .hl.num{font-size:26px;letter-spacing:-.02em}
.hero .rb .c b{font-size:40px}
.hero .rb .c span{letter-spacing:.14em;font-size:9.5px;font-weight:800}
.xpf{position:fixed;transform:translate(-50%,0);font-weight:900;font-size:22px;letter-spacing:-.02em;color:#D0F24C;text-shadow:0 2px 14px rgba(0,0,0,.55),0 0 18px rgba(208,242,76,.6);animation:xpup 1.4s cubic-bezier(.2,.8,.2,1) forwards;white-space:nowrap}
:root:not([data-theme="dark"]) .xpf{color:#0F5A43;text-shadow:0 2px 12px rgba(255,255,255,.9),0 0 16px rgba(201,240,79,.9)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .xpf{color:#D0F24C;text-shadow:0 2px 14px rgba(0,0,0,.55),0 0 18px rgba(208,242,76,.6)}}
:root[data-theme="dark"] .xpf{color:#D0F24C}
.xpf.neg{color:var(--ink3);text-shadow:none}
@keyframes xpup{0%{opacity:0;transform:translate(-50%,10px) scale(.7)}15%{opacity:1;transform:translate(-50%,0) scale(1.15)}100%{opacity:0;transform:translate(-50%,-64px) scale(1)}}
.lvup{position:fixed;inset:0;z-index:90;display:grid;place-items:center;background:rgba(5,12,9,.62);backdrop-filter:blur(8px);animation:fadein .3s}
@keyframes fadein{from{opacity:0}}
.lvc{width:min(320px,86vw);padding:30px 24px 24px;border-radius:34px;background:#0B2A20;color:#F4F7EC;text-align:center;display:flex;flex-direction:column;align-items:center;gap:4px;box-shadow:0 30px 80px -20px rgba(0,0,0,.7);animation:pop .6s cubic-bezier(.3,1.5,.5,1)}
.lvc .lvs{width:54px;height:54px;border-radius:50%;display:grid;place-items:center;background:#D0F24C;color:#0B2A20}
.lvc .lvs svg.i{width:28px;height:28px}
.lvc p{margin-top:12px;font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;opacity:.7}
.lvc b{font-size:84px;line-height:1;font-weight:800;letter-spacing:-.05em;color:#D0F24C}
.lvc h3{font-size:22px}
.lvc small{opacity:.7;margin-bottom:14px}
.hrt{position:relative;display:flex;flex-direction:column}
.hrr{display:grid;grid-template-columns:44px 1fr;gap:10px;padding:5px 0;position:relative}
.hrr::before{content:"";position:absolute;left:51px;top:0;bottom:0;width:1px;background:var(--line)}
.hrl{font-size:12px;font-weight:800;color:var(--ink3);padding-top:14px;font-variant-numeric:tabular-nums}
.hrr.cur .hrl{color:var(--ink)}
.hcs{display:flex;flex-direction:column;gap:8px;padding-left:12px;min-width:0}
.hc{display:flex;align-items:center;gap:11px;padding:11px 12px;border-radius:22px;background:var(--pbg);color:var(--pfg);min-height:62px;transition:transform .15s,opacity .2s}
.hc.sug{background:transparent;border:1.5px dashed color-mix(in srgb,var(--pfg) 45%,transparent)}
.hc.done{opacity:.6}
.hc.done .hm b{text-decoration:line-through;text-decoration-thickness:1.5px}
.hc.lock{opacity:.55}
.hc.pop{animation:pop .5s cubic-bezier(.3,1.7,.5,1)}
.hi{flex:none;width:38px;height:38px;border-radius:13px;display:grid;place-items:center;background:rgba(255,255,255,.55);color:var(--pfg)}
:root:not([data-theme="light"]) .hi{background:rgba(255,255,255,.1)}
@media (prefers-color-scheme:light){:root:not([data-theme="dark"]) .hi{background:rgba(255,255,255,.6)}}
:root[data-theme="light"] .hi{background:rgba(255,255,255,.6)}
.hi svg.i{width:19px;height:19px}.hi .em{font-size:20px;line-height:1}
.hm{flex:1;min-width:0;text-align:left;display:flex;flex-direction:column;gap:2px}
.hm b{font-size:15px;font-weight:700;color:var(--ink);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.hm b .kufi{margin-left:8px;font-size:13px;opacity:.7}
.hm small{font-size:12px;color:var(--pfg);font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.hx{flex:none;font-size:11.5px;font-weight:800;padding:3px 8px;border-radius:99px;background:rgba(255,255,255,.55);color:var(--pfg);font-variant-numeric:tabular-nums}
:root:not([data-theme="light"]) .hx{background:rgba(255,255,255,.1)}
@media (prefers-color-scheme:light){:root:not([data-theme="dark"]) .hx{background:rgba(255,255,255,.6)}}
:root[data-theme="light"] .hx{background:rgba(255,255,255,.6)}
.hk{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;border:2px solid color-mix(in srgb,var(--pfg) 55%,transparent);color:transparent;transition:background .2s}
.hk svg.i{width:17px;height:17px}
.hc.done .hk{background:var(--pfg);border-color:var(--pfg);color:var(--pbg)}
.hfree{font-size:12.5px;font-weight:600;color:var(--ink3);padding:12px 2px;display:flex;gap:10px;align-items:center}
.hfree button{font-weight:800;color:var(--accent)}
.hnow{display:flex;align-items:center;gap:8px;padding:2px 0}
.hnow span{width:9px;height:9px;border-radius:50%;background:#FF5B4D;box-shadow:0 0 0 4px rgba(255,91,77,.2);flex:none}
.hnow::after{content:"";flex:1;height:1.5px;background:#FF5B4D;opacity:.6}
.hnow b{font-size:11.5px;font-weight:800;color:#FF5B4D;order:2;white-space:nowrap}
.hnow span{order:1}.hnow::after{order:3}
.tin{flex:none;width:92px;padding:6px 8px;border-radius:12px;border:1px solid var(--line);background:var(--surface2);color:var(--ink);font:inherit;font-size:13px;font-weight:700}
.wlv{display:flex;flex-direction:column;align-items:center;line-height:1}
.wlv b{font-size:34px;color:#D0F24C;font-family:var(--fd)}.wlv small{font-size:9px;letter-spacing:.14em;font-weight:800;opacity:.7;margin-top:2px}
.xp14{grid-template-columns:repeat(14,1fr);gap:4px}
.xp14 .wk-t{max-width:22px;border-radius:8px}.xp14 .wk-t i{border-radius:8px}.xp14 .wk-c span{font-size:9.5px}
.erow{display:flex;align-items:center;gap:12px;padding:9px 0}.erow+.erow{border-top:1px solid var(--line)}
.erow b{flex:1;font-size:14px;font-weight:700}
.erow .bub{width:34px;height:34px;border-radius:12px}
.bdgs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.bdg{display:flex;flex-direction:column;align-items:center;text-align:center;gap:4px;padding:14px 8px 12px;border-radius:22px;background:var(--surface);border:1px solid var(--line);opacity:.55}
.bdg.on{opacity:1;background:var(--la-bg);border-color:transparent}
.bdg .bi{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--surface2);color:var(--ink3)}
.bdg.on .bi{background:var(--la-fg);color:var(--la-bg)}
.bdg .bi svg.i{width:19px;height:19px}
.bdg b{font-size:12.5px;font-weight:800;color:var(--ink)}.bdg small{font-size:10.5px;color:var(--ink3);line-height:1.25}
.bdg.on small{color:var(--la-fg)}
.tiers{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.tier{display:flex;flex-direction:column;align-items:center;gap:3px;padding:12px 4px;border-radius:18px;background:var(--surface2);opacity:.6;font-size:12px}
.tier.on{opacity:1;background:var(--la-bg);color:var(--la-fg)}
.tier b{font-size:13px;color:var(--ink)}.tier em{font-style:normal;font-weight:800;font-size:15px}
.prod{display:flex;align-items:center;gap:12px;padding:12px 0}.prod+.prod{border-top:1px solid var(--line)}
.prod .pe{flex:none;width:46px;height:46px;border-radius:15px;display:grid;place-items:center;background:var(--surface2);font-size:24px}
.prod b{display:block;font-size:14px}.prod small{display:block;font-size:12px;color:var(--ink3)}
.prod .pb{height:5px;border-radius:5px;background:var(--line);margin-top:7px;overflow:hidden}.prod .pb i{display:block;height:100%;background:var(--accent);border-radius:5px}
.prod .pr{flex:none;display:flex;flex-direction:column;align-items:flex-end;gap:3px}
.prod .pr .btn{margin-top:3px;opacity:.6}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open('app.html','w').write(s)
print('ok',len(s))
