import re
src=open('v4.html').read().split('\n')
body='\n'.join(src[342:350])   # shell divs
js='\n'.join(src[350:1088])    # <script>..</body></html>
def rep(old,new,cnt=1):
    global js
    assert js.count(old)>=1,('missing',old[:70])
    js=js.replace(old,new) if cnt==0 else js.replace(old,new,cnt)

# icons
rep(" sun:'<circle"," moon:'<path d=\"M20 14.500A8 8 0 0 1 9.500 4a8 8 0 1 0 10.500 10.500z\"/>',\n sunrise:'<path d=\"M3 19h18M7.500 19a4.500 4.500 0 0 1 9 0M12 4v5M9.500 6.500L12 4l2.500 2.500M5 12l1.500 1.500M19 12l-1.500 1.500\"/>',\n sunset:'<path d=\"M3 19h18M7.500 19a4.500 4.500 0 0 1 9 0M12 4v5M9.500 6.500L12 9l2.500-2.500M5 12l1.500 1.500M19 12l-1.500 1.500\"/>',\n arrowur:'<path d=\"M7 17L17 7M8 7h9v9\"/>',\n bars:'<path d=\"M5 20V10M12 20V4M19 20v-7\"/>',\n sun:'<circle")

# rowH with bubble + circle check
old_row=js[js.index("function rowH(o){"):js.index("function ring(")]
new_row='''function rowH(o){const bub=o.ico?`<span class="bub t-${o.tone||'mi'}">${o.ico.length<4&&!/^[a-z]+$/.test(o.ico)?o.ico:ic(o.ico)}</span>`:'';return `<div class="row ${o.done?'done':''} ${o.cls||''} ${o.lock?'lock':''} ${POP===o.id?'pop':''}">${bub}<div class="row-main" data-act="${o.mact}" ${o.mdata||o.data||''}><b>${o.title}</b><small>${o.sub||''}</small></div>${o.tag||''}<button class="chk" ${o.lock?'disabled':''} data-act="${o.act}" ${o.data||''} aria-label="Cocher : ${esc(o.title.replace(/<[^>]+>/g,''))}"><span class="ckc">${ic('check')}</span></button></div>`}
const TONE={islam:'mi',travail:'sk',sport:'pe',sante:'mi',esprit:'la',social:'bu',finance:'bu',autre:'la'};
const PICO={fajr:'sunrise',dhuhr:'sun',asr:'sun',maghrib:'sunset',isha:'moon'};
const greetWord=()=>{const h=nowIn(S.loc.tz).h;return h<5?'Bonne nuit':h<12?'Bonjour':h<18?'Bon après-midi':'Bonsoir'};
'''
js=js.replace(old_row,new_row)

# habRow: emoji bubble, tag before check
rep("return rowH({id:'h'+h.id,title:`${h.e} ${esc(h.name)}`,","return rowH({id:'h'+h.id,ico:h.e,tone:TONE[h.cat]||'la',title:`${esc(h.name)}`,")

# book icon + hijri
a=js.index(" book:'");b=js.index("\n",a)
js=js[:a]+" book:'<path d=\"M12 7C10.500 5.500 8.300 4.800 5 4.800v12.400c3.300 0 5.500.7 7 2 1.500-1.300 3.700-2 7-2V4.800c-3.300 0-5.500.7-7 2.200zM12 7v12.200\"/>',"+js[b:]
# vHome
a=js.index("function vHome(){");b=js.index("function vSalah(){")
vhome=r'''function vHome(){
  const k=today(),d=day(k),u=units(k),nx=nextPrayer(),t=ptimes(k),n=nowIn(S.loc.tz),gs=streakFor('all'),model=plantModel();
  const pct=Math.round(u.done/u.total*100),C=2*Math.PI*54,off=C*(1-u.done/u.total),initial=(S.name||'D').trim().charAt(0).toUpperCase();
  const qd=d.quran.done,U=S.quran.unit==='minutes'?'min':S.quran.unit,pc=SAL.filter(p=>isDone(d.salah[p])).length;
  const greet=`<header class="greet"><span class="av">${esc(initial)}</span><div class="grow"><p class="g1">${greetWord()},</p><p class="g2">${S.name?esc(S.name):'Salam'}</p><p class="g3">${cap(fmtD(k,{weekday:'long',day:'numeric',month:'long'}))} · ${hijri(k).replace(/\\s*\\d{4}$/,'')}</p></div><button class="icon-btn" data-act="go" data-v="stats" aria-label="Statistiques">${ic('bars')}</button><button class="icon-btn" data-act="go" data-v="settings" aria-label="Réglages">${ic('gear')}</button></header>`;
  const hero=`<section class="hero"><div class="hero-top"><span class="lab">Ma journée</span><button class="arrow-btn" data-act="go" data-v="stats" aria-label="Voir les statistiques">${ic('arrowur')}</button></div>
  <div class="hero-main"><div class="rb"><svg viewBox="0 0 128 128" aria-hidden="true"><circle class="t" cx="64" cy="64" r="54"/><circle class="f" cx="64" cy="64" r="54" stroke-dasharray="${C}" stroke-dashoffset="${UI.cu&&!reduce?C:off}" data-off="${off}"/></svg><div class="c"><b class="num">${pct}<sup>%</sup></b><span>${u.done} / ${u.total}</span></div></div>
  <div class="hero-txt"><div><p class="hl">${u.done===u.total?"Journée complète. Macha'Allah.":u.done===0?'On commence doucement ?':'Belle avancée, continue.'}</p><p class="sb">${gs>0?gs+(gs>1?' jours':' jour')+' de constance':'Chaque geste compte'}</p></div>${u.done<u.total?`<button class="limebtn" data-act="checkall">${ic('check')} Tout cocher</button>`:''}</div></div>
  <button class="np" data-act="go" data-v="track" data-sub="salah"><span class="kufi">${ARN[nx.p]}</span><span><b>${SALN[nx.p]}</b><small id="nxc">dans ${fmtIn(nx.in)}</small></span><span class="tm num">${fmtT(nx.t)}</span></button></section>`;
  const bento=`<div class="bento">
   <button class="tile t-pe" data-act="go" data-v="stats"><span class="ib">${ic('flame')}</span><b class="num">${gs}<small>j</small></b><span class="l">Série</span></button>
   <button class="tile t-mi" data-act="go" data-v="track" data-sub="salah"><span class="ib">${ic('moon')}</span><b class="num">${pc}<small>/5</small></b><span class="l">Prières</span></button>
   <button class="tile t-bu" data-act="go" data-v="track" data-sub="quran"><span class="ib">${ic('book')}</span><b class="num">${qd?d.quran.amt:0}<small>/${S.quran.goal}</small></b><span class="l">Quran</span></button>
   <button class="tile t-la" data-act="go" data-v="track" data-sub="dhikr"><span class="ib">${ic('sun')}</span><b class="num">${(d.am?1:0)+(d.pm?1:0)}<small>/2</small></b><span class="l">Adhkar</span></button></div>`;
  const tl=SAL.map(p=>{const st=d.salah[p],open=t[p]<=n.h,isN=nx.p===p&&nx.day===k;
    const cls=['tli','p-'+p,isDone(st)?'done':'',st?'s-'+st:'',open?'':'lock',isN?'next':'',POP==='s'+p?'pop':''].join(' ');
    const sub=st?SLBL[st]:isN?'Prochaine prière':open?'Entrée · à cocher':'À venir';
    return `<div class="${cls}"><span class="tlt">${fmtT(t[p])}</span><button class="tlp" data-act="shp" data-p="${p}" aria-label="Détails ${SALN[p]}">${ic(PICO[p])}</button><button class="tlm" data-act="shp" data-p="${p}"><b>${SALN[p]}<span class="kufi">${ARN[p]}</span></b><small>${sub}</small></button><button class="tlc" data-act="salq" data-p="${p}" aria-label="Cocher ${SALN[p]}">${ic('check')}</button></div>`}).join('');
  const rest=rowH({id:'quran',ico:'book',tone:'bu',title:'Quran',sub:qd?`${d.quran.amt} ${U} lus`:`objectif ${S.quran.goal} ${U}`,done:qd,act:'quran',mact:'go',mdata:'data-v="track" data-sub="quran"'})
   +rowH({id:'am',ico:'sunrise',tone:'pe',title:'Adhkar du matin',sub:d.am?'terminés':'après le fajr',done:d.am,act:'adhtog',mact:'go',data:'data-w="am"',mdata:'data-v="track" data-sub="dhikr" data-w="am"'})
   +rowH({id:'pm',ico:'moon',tone:'la',title:'Adhkar du soir',sub:d.pm?'terminés':'après l\'asr',done:d.pm,act:'adhtog',mact:'go',data:'data-w="pm"',mdata:'data-v="track" data-sub="dhikr" data-w="pm"'});
  let wkN=0;const wk=[6,5,4,3,2,1,0].map(i=>{const kk=addDays(k,-i),s=kk<S.installDate?0:score(kk);if(s>=.5)wkN++;return `<div class="wk-c ${i===0?'today':''}"><div class="wk-t"><i style="height:${s>0?Math.max(8,s*100):0}%"></i></div><span>${fmtD(kk,{weekday:'narrow'}).toUpperCase()}</span></div>`}).join('');
  const garden=`<button class="gcard" data-act="go" data-v="garden" aria-label="Ouvrir mon jardin">${gardenSVG({model,uid:'hg',vb:'10 300 340 220',par:'xMidYMax slice'})}<div class="gt"><small>Ton jardin</small><b>${esc(gardenMood(model))}</b></div><span class="arrow-btn">${ic('arrowur')}</span></button>`;
  return `${greet}${hero}${bento}
  <div class="sec-h"><h3>Prières<span class="kufi">الصلاة</span></h3><span class="tiny">${esc(S.loc.n)}</span></div><div class="tl">${tl}</div>
  <div class="sec-h"><h3>Quran & dhikr</h3></div><div class="list">${rest}</div>
  ${habSections(d)}
  <div class="sec-h"><h3>Cette semaine</h3><span class="tiny">${wkN}/7 jours</span></div><div class="card wk"><div class="wk-bars">${wk}</div></div>
  <div class="sec-h"><h3>Mon jardin</h3></div>${garden}`;
}
'''
js=js[:a]+vhome+js[b:]

# nav
a=js.index("function renderNav(){");b=js.index("function countUp(){")
nav='''function renderNav(){
  const tab=(v,l,i)=>`<button class="tab ${UI.view===v?'on':''}" data-act="go" data-v="${v}" aria-label="${l}"><span class="ni">${ic(i)}</span>${l}</button>`;
  $('#nav').innerHTML=`<div class="nav-in">${tab('home','Jour','home')}${tab('track','Suivi','list')}<button class="fab" data-act="go" data-v="track" data-sub="habits" aria-label="Ajouter une habitude">${ic('plus')}</button>${tab('garden','Jardin','leaf')}${tab('chal','Défis','flag')}</div>`;
  $('#nav').style.display=UI.view==='settings'?'none':'';
}
'''
js=js[:a]+nav+js[b:]

# countUp -> animate ring
a=js.index("function countUp(){");b=js.index("function render(){")
js=js[:a]+"function countUp(){const f=$('.rb .f');if(!f||reduce)return;const o=f.dataset.off;requestAnimationFrame(()=>requestAnimationFrame(()=>f.setAttribute('stroke-dashoffset',o)))}\n"+js[b:]

# render wrapper: home inside page
rep("$('#view').innerHTML=v==='home'?html:`<div class=\"page gx ${v==='garden'?'nopt':''}\">${html}</div>`;","$('#view').innerHTML=`<div class=\"page gx ${v==='garden'?'nopt':''}\">${html}</div>`;")

# share card fonts
rep("document.fonts.load('800 200px \"Bricolage Grotesque\"'),document.fonts.load('400 30px \"DM Mono\"')","document.fonts.load('800 200px \"Plus Jakarta Sans\"'),document.fonts.load('600 30px \"Plus Jakarta Sans\"')")
rep("const FD='\"Bricolage Grotesque\",\"Arial Narrow\",sans-serif'","const FD='\"Plus Jakarta Sans\",sans-serif'")
rep("FM='\"DM Mono\",monospace'","FM='\"Plus Jakarta Sans\",sans-serif'")
# remove stray stage/scroll var usage harmlessly kept
open('app.html','w').write(open('head.html').read()+open('new.css').read()+body+'\n'+js)
print('built',len(open('app.html').read()))
