s=open('app.html').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)

# ---- 1. courbe de niveaux + titres
i=s.index("const lvAt=n=>60*(n-1)*(n-1);");j=s.index("const lvTitle=")
s=s[:i]+"""const LA=90,LEXP=1.74;
const lvAt=n=>Math.round(LA*Math.pow(Math.max(0,n-1),LEXP));
function lvInfo(xp){xp=Math.max(0,xp);let lv=Math.floor(Math.pow(xp/LA,1/LEXP))+1;while(lvAt(lv+1)<=xp)lv++;while(lv>1&&lvAt(lv)>xp)lv--;const a=lvAt(lv),b=lvAt(lv+1);return{lv,a,b,cur:xp-a,need:b-xp,span:b-a,pct:(xp-a)/(b-a)}}
const LTITLES=[[1,'Graine'],[3,'Pousse'],[6,'Jeune plant'],[10,'Rameau'],[15,'Arbre'],[20,'Palmier'],[30,'Olivier'],[40,'Jardin'],[50,'Noor']];
"""+s[j:]

# ---- 2. xpAgg inclut les récompenses de succès
rep("ks.forEach(k=>{const p=xpParts(k);tot+=p.tot;ver+=p.ver});return{tot,ver}}","ks.forEach(k=>{const p=xpParts(k);tot+=p.tot;ver+=p.ver});return{tot:tot+achXP(),base:tot,ver}}")

# ---- 3. moteur de succès + ancrage (inséré avant const spentTot)
engine=r"""
/* ---------- Succès (150+) · ancrage des habitudes ---------- */
const TXP=[0,10,25,50,100,250];
let _S=null,_ACH=null,_ACHM=null;
const MS={3:'Trois jours',7:'Une semaine',14:'Deux semaines',21:'Trois semaines',30:'Un mois',40:'Quarante jours',66:'Habitude ancrée',100:'Cent',200:'Deux cents',365:'Une année'};
function fam(key,cat,icn,label,thr,val,desc,name){return thr.map((n,i)=>{const tier=Math.min(5,1+Math.floor(i*5/thr.length));return{id:key+n,cat,ic:icn,t:n,tier,xp:TXP[tier],v:()=>val(_S),name:name?name(n):label+' · '+(MS[n]||nf(n)),d:desc(n)}})}
function buildAch(){
  const L=[];const add=a=>a.forEach(x=>L.push(x));
  add(fam('pd','pr','moon','Prières',[1,10,50,100,250,500,1000,2500,5000],x=>x.done,n=>n===1?'Ta première prière':nf(n)+' prières accomplies',n=>n===1?'Première prière':nf(n)+' prières'));
  add(fam('po','pr','moon','À l\'heure',[10,50,100,250,500,1000],x=>x.ontime,n=>nf(n)+' prières à l\'heure',n=>'À l\'heure · '+nf(n)));
  add(fam('pf','pr','sunrise','Fajr',[1,10,30,66,100,365],x=>x.per.fajr,n=>nf(n)+' Fajr accomplis',n=>'Fajr · '+nf(n)));
  ['dhuhr','asr','maghrib','isha'].forEach(p=>add(fam('p'+p[0]+p[1],'pr','moon',SALN[p],[30,100],x=>x.per[p],n=>nf(n)+' '+SALN[p]+' accomplis',n=>SALN[p]+' · '+n)));
  add(fam('p5','pr','check','5 prières',[1,7,30,66,100],x=>x.d5,n=>n===1?'Les 5 prières en une journée':n+' journées avec les 5 prières',n=>n===1?'Journée pleine':n+' journées pleines'));
  add(fam('p5o','pr','check','5 à l\'heure',[1,7,30],x=>x.d5on,n=>n===1?'Les 5 prières à l\'heure en une journée':n+' journées avec les 5 à l\'heure',n=>'Ponctuelle · '+n));
  add(fam('ps','pr','flame','Série prières',[3,7,14,30,66],x=>x.sSal,n=>n+' jours d\'affilée avec les 5 prières',n=>'Prières · '+(MS[n]||n+' jours')));
  add(fam('pfs','pr','sunrise','Série Fajr',[3,7,21,40],x=>x.sFajr,n=>n+' jours de Fajr d\'affilée',n=>'Fajr · '+(MS[n]||n+' jours')));
  add(fam('qd','qu','book','Lecture',[1,7,21,30,66,100,200,365],x=>x.qd,n=>n===1?'Un premier jour de Quran':n+' jours de lecture',n=>n===1?'Première lecture':'Lecture · '+(MS[n]||n+' jours')));
  add(fam('qp','qu','book','Pages',[10,50,100,300,604,1208],x=>x.pages,n=>nf(n)+' pages lues',n=>n===604?'Un Coran complet':n===1208?'Deux Khatm':nf(n)+' pages'));
  add(fam('qs','qu','flame','Série Quran',[3,7,21,40,100],x=>x.sQ,n=>n+' jours de Quran d\'affilée',n=>'Quran · '+(MS[n]||n+' jours')));
  add(fam('qr','qu','book','Dans l\'app',[1,10,50],x=>x.rp,n=>nf(n)+' page'+(n>1?'s':'')+' lue'+(n>1?'s':'')+' dans le lecteur',n=>'Lecteur · '+nf(n)));
  add(fam('am','dh','sunrise','Adhkar du matin',[1,7,30,66,100],x=>x.amd,n=>n+' matin'+(n>1?'s':'')+' d\'adhkar',n=>'Matins · '+(MS[n]||n)));
  add(fam('pm','dh','moon','Adhkar du soir',[1,7,30,66,100],x=>x.pmd,n=>n+' soir'+(n>1?'s':'')+' d\'adhkar',n=>'Soirs · '+(MS[n]||n)));
  add(fam('bo','dh','sun','Matin et soir',[7,30,66],x=>x.bothd,n=>n+' jours avec matin et soir',n=>'Gardien · '+(MS[n]||n)));
  add(fam('ds','dh','flame','Série adhkar',[7,21,40],x=>x.sDh,n=>n+' jours d\'adhkar matin et soir d\'affilée',n=>'Adhkar · '+(MS[n]||n+' jours')));
  add(fam('tt','dh','zap','Tasbih',[100,1000,10000,50000,100000],x=>x.td,n=>nf(n)+' dhikr au tasbih',n=>'Tasbih · '+nf(n)));
  add(fam('tm','dh','zap','Tasbih du jour',[500,1000,3000],x=>x.tdMax,n=>nf(n)+' dhikr en une journée',n=>'Un jour · '+nf(n)));
  add(fam('hc','hb','check','Habitudes',[10,50,100,500,1000],x=>x.hb,n=>nf(n)+' habitudes cochées',n=>'Habitudes · '+nf(n)));
  add(fam('tk','hb','list','Tâches',[1,10,50,100,500],x=>x.tasks,n=>n===1?'Ta première tâche terminée':nf(n)+' tâches terminées',n=>n===1?'Première tâche':'Tâches · '+nf(n)));
  add(fam('hn','hb','check','Mes habitudes',[1,3,5,10],x=>x.hn,n=>n+' habitude'+(n>1?'s':'')+' créée'+(n>1?'s':''),n=>n===1?'Une graine':n+' habitudes'));
  add(fam('ha','hb','check','Tout coché',[1,7,30],x=>x.hall,n=>n+' jour'+(n>1?'s':'')+' avec toutes tes habitudes (3 minimum)',n=>'Habitudes complètes · '+n));
  add(fam('ac','hb','calendar','Jours actifs',[1,7,14,30,66,100,200,365],x=>x.active,n=>n+' jour'+(n>1?'s':'')+' avec au moins une action',n=>n===1?'Premier pas':'Présence · '+(MS[n]||n+' jours')));
  add(fam('sa','cs','flame','Constance',[3,7,14,21,30,40,66,100,200,365],x=>x.sAll,n=>n+' jours de série',n=>'Série · '+(MS[n]||n+' jours')));
  add(fam('fu','cs','star','Journées complètes',[1,7,30,66],x=>x.full,n=>n+' journée'+(n>1?'s':'')+' entièrement cochée'+(n>1?'s':''),n=>'Parfait · '+n));
  add(fam('sv','cs','lock','Série vérifiée',[7,30,66],x=>x.srv,n=>n+' jours d\'actions vérifiées (compte connecté)',n=>'Vérifié · '+(MS[n]||n)));
  add(fam('bk','cs','flame','Reprise',[1,3],x=>x.back,n=>n===1?'Revenir après une pause, sans culpabilité':'Reprendre '+n+' fois après une pause',n=>n===1?'Revenir':'Toujours debout'));
  add(fam('lv','lv','star','Niveau',[3,5,8,10,15,20,25,30,40,50],x=>x.lv,n=>'Atteindre le niveau '+n,n=>'Niveau '+n));
  add(fam('xp','lv','zap','XP',[1000,5000,10000,25000,50000,100000],x=>x.xt,n=>nf(n)+' XP au total',n=>nf(n)+' XP'));
  add([{id:'ap1',cat:'ap',ic:'pin',t:1,tier:1,xp:10,v:()=>acct().on?1:0,name:'Compte créé',d:'Connecte-toi pour valider tes actions'},{id:'ap2',cat:'ap',ic:'check',t:1,tier:1,xp:10,v:()=>_S.proof>0?1:0,name:'Première preuve',d:'Une photo ou un minuteur validé'}]);
  return L}
const ACHL=()=>_ACH||(_ACH=buildAch());
const ACHM=()=>_ACHM||(_ACHM=Object.fromEntries(ACHL().map(a=>[a.id,a])));
function achXP(){let n=0;const m=ACHM();for(const id in (S.ach||{}))if(m[id])n+=m[id].xp;return n}
function stats(){
  const o={done:0,ontime:0,per:{fajr:0,dhuhr:0,asr:0,maghrib:0,isha:0},d5:0,d5on:0,qd:0,pages:quranTotals().tot,rp:0,amd:0,pmd:0,bothd:0,td:(S.tasbih&&S.tasbih.total)||0,tdMax:0,hb:0,hn:S.habits.length,hall:0,active:0,full:0,proof:0,back:0,tasks:0};
  const act=[];
  Object.keys(S.days).forEach(k=>{const d=S.days[k];let n=0,on=0;SAL.forEach(p=>{const st=d.salah&&d.salah[p];if(isDone(st)){o.done++;o.per[p]++;n++}if(st==='ontime'){o.ontime++;on++}});
    if(n===5)o.d5++;if(on===5)o.d5on++;const q=d.quran&&d.quran.done;if(q)o.qd++;if(d.am)o.amd++;if(d.pm)o.pmd++;if(d.am&&d.pm)o.bothd++;
    o.tdMax=Math.max(o.tdMax,d.tasbih||0);const hc=Object.values(d.habits||{}).filter(Boolean).length;o.hb+=hc;
    if(d.quran&&d.quran.rp)o.rp+=Object.values(d.quran.rp).reduce((a,b)=>a+b,0);
    if(d.proof&&Object.keys(d.proof).length)o.proof++;
    if(n||q||d.am||d.pm||hc)o.active++,act.push(k);
    if(k>=S.installDate&&(n||q||d.am||d.pm||hc)&&score(k)>=1)o.full++;
    const ah=S.habits.filter(h=>habActive(h,k));if(S.habits.length>=3&&ah.length&&ah.every(h=>d.habits&&d.habits[h.id]))o.hall++});
  act.sort();for(let i=1;i<act.length;i++)if(diffDays(act[i-1],act[i])>=4)o.back++;
  o.tasks=S.tasks.filter(t=>t.done).length+S.tasks.reduce((a,t)=>a+(t.dd?Object.keys(t.dd).length:0),0);
  o.sAll=bestStreak(predFor('all'));o.sSal=bestStreak(predFor('salah'));o.sFajr=bestStreak(predFor('fajr'));o.sQ=bestStreak(predFor('quran'));o.sDh=bestStreak(predFor('dhikr'));
  o.srv=(S.srv&&S.srv.best)||0;o.xt=xpTot();o.lv=lvInfo(o.xt).lv;return o}
function checkAch(){S.ach=S.ach||{};_S=stats();const nw=[];for(let it=0;it<4;it++){let ch=false;for(const a of ACHL()){if(!S.ach[a.id]&&a.v()>=a.t){S.ach[a.id]=today();nw.push(a);ch=true}}if(!ch)break;_S.xt=xpTot();_S.lv=lvInfo(_S.xt).lv}return nw}
const ACATS=[['pr','Prière','moon'],['qu','Quran','book'],['dh','Adhkar et dhikr','sun'],['hb','Habitudes et tâches','check'],['cs','Constance','flame'],['lv','Niveaux et XP','star'],['ap','Découverte','pin']];
function achUI(){
  _S=stats();const A=ACHL(),got=S.ach||{},un=A.filter(a=>got[a.id]);
  const card=a=>{const ok=!!got[a.id],v=ok?a.t:Math.min(a.t,a.v()),pct=Math.round(v/a.t*100);return `<div class="bdg ${ok?'on':''}" data-t="${a.tier}"><span class="bi">${ic(ok?a.ic:'lock')}</span><b>${esc(a.name)}</b><small>${esc(a.d)}</small>${ok?`<em class="bx">+${a.xp} XP</em>`:`<div class="bp"><i style="width:${pct}%"></i></div><em class="bx">${nf(v)} / ${nf(a.t)}</em>`}</div>`};
  const next=A.filter(a=>!got[a.id]).map(a=>({a,r:Math.min(1,a.v()/a.t)})).sort((x,y)=>y.r-x.r).slice(0,3).map(x=>x.a);
  const last=un.slice().sort((x,y)=>(got[y.id]>got[x.id]?1:got[y.id]<got[x.id]?-1:y.tier-x.tier)).slice(0,3);
  const cats=ACATS.map(c=>{const l=A.filter(a=>a.cat===c[0]),n=l.filter(a=>got[a.id]).length;return `<details class="achc" ${UI.achOpen===c[0]?'open':''}><summary data-act="achc" data-c="${c[0]}"><span class="bi">${ic(c[2])}</span><b>${c[1]}</b><span class="tag num">${n} / ${l.length}</span></summary><div class="bdgs">${l.map(card).join('')}</div></details>`}).join('');
  return `<div class="sec-h"><h3>Succès</h3><span class="tiny num">${un.length} / ${A.length}</span></div>
  ${last.length?`<p class="eyebrow" style="margin:0 2px 6px">Derniers débloqués</p><div class="bdgs" style="margin-bottom:14px">${last.map(card).join('')}</div>`:''}
  <p class="eyebrow" style="margin:0 2px 6px">Les plus proches</p><div class="bdgs" style="margin-bottom:14px">${next.map(card).join('')}</div>
  <div class="stack" style="gap:8px">${cats}</div>
  <p class="tiny muted" style="margin-top:10px">Chaque succès donne de l'XP une seule fois (10 à 250). Cet XP fait monter ton niveau, mais ne donne pas de points pour la boutique : seules les actions vérifiées en donnent.</p>`}
const STG=[[.9,'Ancrée'],[.7,'Presque automatique'],[.45,'Elle prend racine'],[.2,'En construction'],[0,'Étincelle']];
function ema(fn,from){const t=today();let v=0;for(let i=diffDays(from,t);i>=0;i--){const k=addDays(t,-i),r=fn(k);if(r===null)continue;if(k===t&&!r)continue;v+=(r-v)*.05}return v}
function ancrageUI(){
  const D=k=>S.days[k]||EMPTY;
  const rows=[['Prières','moon',ema(k=>SAL.filter(p=>isDone(D(k).salah[p])).length/5,S.installDate)],['Quran','book',ema(k=>D(k).quran.done?1:0,S.installDate)],['Adhkar','sun',ema(k=>(D(k).am?.5:0)+(D(k).pm?.5:0),S.installDate)]];
  S.habits.slice(0,5).forEach(h=>rows.push([h.name,'check',ema(k=>{const r=predFor(h.id)(k);return r===null?null:(r?1:0)},habStart(h.id))]));
  const li=v=>STG.find(x=>v>=x[0])[1];
  return `<div class="sec-h"><h3>Ancrage des habitudes</h3></div><div class="card pad stack" style="gap:12px">${rows.map(r=>`<div><div class="row-flex" style="justify-content:space-between;margin-bottom:5px"><b style="font-size:14px">${esc(r[0])}</b><span class="tiny muted">${li(r[2])} · <span class="num">${Math.round(r[2]*100)} %</span></span></div><div class="pb"><i style="width:${Math.max(3,Math.round(r[2]*100))}%"></i></div></div>`).join('')}<p class="tiny muted">Une habitude s'installe en plusieurs semaines : environ 2 mois pour devenir automatique. Cette jauge suit ta régularité récente. Un oubli la fait à peine bouger : seule la constance compte.</p></div>`}
"""
rep("const spentTot=",engine+"const spentTot=")

# ---- 4. commit : vérifie les succès
rep("const x0=xpTot(),l0=lvInfo(x0).lv;fn();save();POP=o.pop||null;render();","const x0=xpTot(),l0=lvInfo(x0).lv;fn();const nwA=checkAch();save();POP=o.pop||null;render();")
rep("if(l1>l0)setTimeout(()=>levelUp(l1),450);","if(l1>l0)setTimeout(()=>levelUp(l1),450);\n  if(nwA.length)setTimeout(()=>toast(nwA.length===1?`Succès : ${esc(nwA[0].name)} · +${nwA[0].xp} XP`:`${nwA.length} succès débloqués · +${nwA.reduce((a,x)=>a+x.xp,0)} XP`),900);")

# ---- 5. vue XP
i=s.index("const BADGES=[");j=s.index("const TIERS=")
s=s[:i]+s[j:]
rep("const bd=BADGES.map(b=>{const ok=!!b[3]();return `<div class=\"bdg ${ok?'on':''}\"><span class=\"bi\">${ic(ok?b[2]:'lock')}</span><b>${b[0]}</b><small>${b[1]}</small></div>`}).join('');","")
i=s.index('  <div class="sec-h"><h3>Succès</h3><span class="tiny">${BADGES');j=s.index('  <div class="sec-h"><h3>Avantages par niveau</h3>')
s=s[:i]+"  ${ancrageUI()}\n  ${achUI()}\n"+s[j:]
rep('<span class="lab">${lvTitle(L.lv)}</span>','<span class="lab">${lvTitle(L.lv)} · Jour ${diffDays(S.installDate,k)+1}</span>')
rep("['star','5 prières à l\\'heure',XP_ALL5,'la'],","['star','5 prières à l\\'heure',XP_ALL5,'la'],['star','Succès débloqué (une fois)','10 → 250','sk'],")
# boutique : prix cohérents + jours estimés
rep("const SHOP=[['🕌','Tapis de prière','Mousse douce, voyage',1200,10],['📿','Chapelet en bois','33 perles, fait main',600,5],['📖','Coran de poche','Édition française bilingue',900,10],['🌴','Dattes Medjool','Boîte 1 kg',700,5],['🪔','Bakhoor & brûleur','Coffret découverte',1500,15],['🧴','Huile d\\'oud','Sans alcool, 10 ml',2200,20]];","const SHOP=[['📿','Chapelet en bois','33 perles, fait main',3000,5],['🌴','Dattes Medjool','Boîte 1 kg',4000,5],['📖','Coran de poche','Édition française bilingue',5000,10],['🕌','Tapis de prière','Mousse douce, voyage',6000,10],['🪔','Bakhoor & brûleur','Coffret découverte',7500,15],['🧴','Huile d\\'oud','Sans alcool, 10 ml',10000,20]];")
rep("const shop=SHOP.map(p=>{const can=pts>=p[3];","const avg=days.reduce((a,kk)=>a+xpParts(kk).ver,0)/14;const shop=SHOP.map(p=>{const can=pts>=p[3];")
rep("<small>${p[2]}</small><div class=\"pb\">","<small>${p[2]}${avg>0?` · ≈ ${Math.ceil(p[3]/avg)} j à ton rythme`:''}</small><div class=\"pb\">")
rep("Seules les actions avec preuve (photo, minuteur, compteur) rapportent des points pour la boutique.","1 XP vérifié = 1 point. Seules les actions avec preuve (photo, minuteur, compteur) rapportent des points pour la boutique.")

# ---- 6. CSS + acte accordéon
rep(".bdg.on .bi{background:var(--la-fg);color:var(--la-bg)}",""".bdg.on .bi{background:var(--la-fg);color:var(--la-bg)}
.bdg{--tc:#B87A44;position:relative}.bdg[data-t="2"]{--tc:#8E9AA6}.bdg[data-t="3"]{--tc:#D4A63A}.bdg[data-t="4"]{--tc:#4FB6A0}.bdg[data-t="5"]{--tc:#8E6FE0}
.bdg.on .bi{box-shadow:0 0 0 2px var(--surface),0 0 0 4px var(--tc)}
.bdg .bx{font-style:normal;font-size:10.5px;font-weight:800;color:var(--ink2)}.bdg.on .bx{color:var(--tc)}
.bdg .bp{width:100%;height:5px;border-radius:5px;background:var(--line);overflow:hidden}.bdg .bp i{display:block;height:100%;background:var(--tc);border-radius:5px}
.bdg{opacity:.8}.bdg.on{opacity:1}
.achc{border-radius:20px;background:var(--surface);border:1px solid var(--line);overflow:hidden}
.achc summary{display:flex;align-items:center;gap:12px;padding:12px 14px;cursor:pointer;list-style:none}.achc summary::-webkit-details-marker{display:none}
.achc summary b{flex:1;font-size:15px}.achc summary .bi{width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--surface2);color:var(--ink2)}
.achc .bdgs{padding:0 10px 12px}""")
open('app.html','w').write(s)
# + accordéon achC via toggle (manuel)
# + checkAch au démarrage (manuel)
# + checkAch après seedDemo (manuel)
