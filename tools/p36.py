import re
s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:60]);s=s.replace(o,n)
# CSS
css='''
.onb.st .in{justify-content:flex-start;gap:14px;padding-bottom:calc(20px + env(safe-area-inset-bottom,0px));min-height:100%}
.onb .obt{display:flex;align-items:center;gap:12px;min-height:36px}
.onb .obt .bk{width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:none;color:#F4F7EC;font-size:18px;cursor:pointer;flex:none}
.onb .obt .bk[disabled]{opacity:0;pointer-events:none}
.onb .obt .bar{flex:1;height:4px;border-radius:4px;background:rgba(255,255,255,.14);overflow:hidden}
.onb .obt .bar i{display:block;height:100%;background:var(--lime);border-radius:4px;transition:width .35s}
.onb .obt .skp{background:none;border:0;color:rgba(244,247,236,.6);font-size:14px;cursor:pointer;min-width:52px;text-align:right}
.onb .obb{flex:1;display:flex;flex-direction:column;gap:14px;justify-content:center;padding:8px 0}
.onb .obb h2{font-size:clamp(26px,8vw,34px);line-height:1.1;letter-spacing:-.03em;font-weight:800;margin:0}
.onb .obb h2 em{font-style:normal;color:var(--lime)}
.onb .obb .sub{opacity:.75;font-size:15px;line-height:1.45;margin:0}
.onb .ba{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.onb .ba>div{border-radius:18px;padding:16px 14px;display:flex;flex-direction:column;gap:6px;font-size:14px;line-height:1.35}
.onb .ba .bf{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14)}
.onb .ba .af{background:rgba(208,242,76,.14);border:1px solid rgba(208,242,76,.5)}
.onb .ba b{font-size:11px;letter-spacing:.08em;text-transform:uppercase;opacity:.7}
.onb .ba .big{font-size:34px;line-height:1}
.onb .ch{display:flex;flex-direction:column;gap:9px}
.onb .ch button{display:flex;align-items:center;gap:12px;text-align:left;padding:14px 16px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.06);color:#F4F7EC;font-size:16px;cursor:pointer;min-height:54px}
.onb .ch button.on{background:var(--lime);color:#121A06;border-color:transparent;font-weight:600}
.onb .ch button span.e{font-size:22px}
.onb .ch button small{display:block;opacity:.7;font-size:12.5px;font-weight:400}
.onb .obf{display:flex;flex-direction:column;gap:8px;padding-top:6px}
.onb .obf .btn{width:100%}
.onb .plan{display:flex;flex-direction:column;gap:7px}
.onb .plan div{display:flex;gap:12px;align-items:center;padding:11px 14px;border-radius:14px;background:rgba(255,255,255,.07);font-size:15px}
.onb .plan time{font-variant-numeric:tabular-nums;font-weight:700;color:var(--lime);min-width:50px}
.onb .plan .hb{background:rgba(208,242,76,.12)}
.onb .prom{padding:16px;border-radius:18px;border:1px solid rgba(208,242,76,.5);background:rgba(208,242,76,.1);font-size:17px;line-height:1.5}
.onb .prom li{margin:6px 0}
.onb .crv{width:100%;height:auto;display:block}
@media (prefers-reduced-motion:no-preference){.onb .obb{animation:obin .35s ease both}}
@keyframes obin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
'''
rep(".onb .btn.ghost{color:#F4F7EC;border-color:rgba(255,255,255,.3)}",".onb .btn.ghost{color:#F4F7EC;border-color:rgba(255,255,255,.3)}"+css)

# new showOnb
i=s.index("function showOnb(){");j=s.index("function tick(){")
new=r'''const OBMOT=[['🕌','Être plus régulier dans mes prières'],['📖','Lire le Coran chaque jour'],['🤲','Retrouver la paix et la sérénité'],['🗓️','Mieux organiser ma journée'],['🌱','Construire de bonnes habitudes']];
const OBOBS=[['⏰','Je perds la notion du temps'],['📱','Je suis souvent distrait'],['🌀','Je ne sais pas par où commencer'],['💤','Je manque d\'énergie'],['🔁','Je commence, puis je lâche']];
const OBN=13;
function obPlan(){const c=CITIES[UI.ob.city]||CITIES[0],o=S.loc;try{if(!S.loc.auto)S.loc={n:c.n,la:c.la,lo:c.lo,tz:c.tz,cc:CCP[c.n]};return ptimes(today(),S.loc.auto?undefined:c.m)}finally{S.loc=o}}
function obHTML(){
  const o=UI.ob,n=o.step,q=o.q,nm=o.name.trim();
  const sel=(k,arr)=>`<div class="ch">${arr.map((x,i)=>`<button class="${q[k].includes(i)?'on':''}" data-act="obq" data-k="${k}" data-v="${i}"><span class="e">${x[0]}</span>${x[1]}</button>`).join('')}</div>`;
  const top=`<div class="obt"><button class="bk" data-act="obprev" ${n<=1?'disabled':''} aria-label="Retour">‹</button><div class="bar"><i style="width:${Math.round(n/(OBN-1)*100)}%"></i></div><button class="skp" data-act="obnext">${[4,5,6,9,11].includes(n)?'Passer':''}</button></div>`;
  const cta=(t,a='obnext')=>`<div class="obf"><button class="btn gold big" data-act="${a}">${t}</button></div>`;
  let b='',f=cta('Continuer');
  if(n===1)b=`<h2>Plus <em>constant</em> dans tes prières ?</h2><div class="ba"><div class="bf"><b>Avant</b><span class="big">🌫️</span>Les journées filent, les prières se bousculent.</div><div class="af"><b>Avec Deen</b><span class="big">🌅</span>Un rythme clair, une prière après l'autre.</div></div><p class="sub">Chaque prière validée te fait gagner de l'XP. Aucune pression, juste de la régularité.</p>`,f=cta('Oui, je veux ça 💪');
  else if(n===2)b=`<h2>Une journée <em>mieux organisée</em> autour des prières ?</h2><div class="ba"><div class="bf"><b>Avant</b><span class="big">🗂️</span>Des tâches partout, sans repère.</div><div class="af"><b>Avec Deen</b><span class="big">🧭</span>Ton agenda s'organise autour des horaires de prière.</div></div><p class="sub">Travail, sport, repas : tout trouve sa place à côté de l'essentiel.</p>`,f=cta('Oui, je veux ça 💪');
  else if(n===3)b=`<h2>Plus <em>serein</em> et plus proche d'Allah ?</h2><div class="ba"><div class="bf"><b>Avant</b><span class="big">😮‍💨</span>L'impression de courir sans cesse.</div><div class="af"><b>Avec Deen</b><span class="big">🤲</span>Des petits gestes réguliers : adhkar, Coran, dhikr.</div></div><p class="sub">Un geste après l'autre, à ton rythme et sans culpabilité.</p>`,f=cta('Oui, je veux ça 💪');
  else if(n===4)b=`<h2>Qu'est-ce qui te motive <em>le plus</em> ?</h2><p class="sub">Tu peux en choisir plusieurs.</p>${sel('mot',OBMOT)}`;
  else if(n===5)b=`<h2>Qu'est-ce qui te <em>freine</em> parfois ?</h2><p class="sub">Aucun jugement : ça nous aide à mieux t'accompagner.</p>${sel('obs',OBOBS)}`;
  else if(n===6)b=`<h2>Ton rythme de <em>lecture du Coran</em></h2><div class="ch">${Object.keys(PACES).map(x=>`<button class="${o.pace===x?'on':''}" data-act="obpace" data-p="${x}">${PACES[x].n}<small>${PACES[x].d} · ${paceL(PACES[x].s)} par page</small></button>`).join('')}</div><p class="sub" id="obpd">Une page compte après ce temps de lecture. Tu pourras le changer plus tard.</p>`;
  else if(n===7)b=`<h2>Une habitude se construit <em>doucement</em></h2><svg class="crv" viewBox="0 0 320 170" role="img" aria-label="Courbe de formation d'une habitude"><path d="M10 150 C70 140 90 70 140 55 C200 38 250 30 310 28" fill="none" stroke="#D0F24C" stroke-width="4" stroke-linecap="round"/><g fill="#D0F24C"><circle cx="50" cy="128" r="6"/><circle cx="150" cy="53" r="6"/><circle cx="305" cy="28" r="6"/></g><g fill="#F4F7EC" font-size="12" text-anchor="middle"><text x="50" y="152">7 j</text><text x="150" y="78">21 j</text><text x="300" y="52">66 j</text></g></svg><p class="sub">En moyenne, il faut environ 66 jours pour qu'un geste devienne naturel (études de psychologie, de 18 à 254 jours selon les personnes). Un jour manqué ne casse rien : on reprend, tout simplement.</p>`;
  else if(n===8)b=`<h2>Faisons <em>connaissance</em></h2><div><label class="f" for="obname">Ton prénom (facultatif)</label><input type="text" id="obname" data-bind="obname" maxlength="24" placeholder="Ton prénom" autocomplete="given-name" value="${esc(o.name)}"></div><div><label class="f" for="obcity">Ta ville · horaires de prière</label><button class="btn ghost sm" data-act="obgeo" style="margin-bottom:10px">📍 Utiliser ma position</button><p class="tiny" id="obgeo" style="margin:-4px 0 8px;opacity:.8"></p><select id="obcity" data-bind="obcity">${CITIES.map((c,i)=>`<option value="${i}" ${i===o.city?'selected':''}>${c.n}</option>`).join('')}</select></div>`;
  else if(n===9)b=`<h2>Et dans ta vie de <em>tous les jours</em> ?</h2><p class="sub">Choisis des habitudes à suivre en plus de la prière. Facultatif.</p><div class="chips">${OBPRE.map(i=>`<button class="chip ${o.pre.includes(i)?'on':''}" data-act="obpre" data-i="${i}">${PRESETS[i].e} ${PRESETS[i].n}</button>`).join('')}</div>`;
  else if(n===10){let r={};try{r=obPlan()||{}}catch(e){}const row=(k,l)=>r[k]!=null?`<div><time>${fmtT(r[k])}</time>${l}</div>`:'';b=`<h2>Voici ton plan${nm?', '+esc(nm):''}</h2><p class="sub">Tes prières du jour à ${esc((CITIES[o.city]||CITIES[0]).n)}${S.loc.auto?' (ta position)':''}.</p><div class="plan">${row('fajr','Fajr')}${row('dhuhr','Dhuhr')}${row('asr','Asr')}${row('maghrib','Maghrib')}${row('isha','Isha')}${o.pre.map(i=>`<div class="hb"><time>${PRESETS[i].e}</time>${PRESETS[i].n}</div>`).join('')}<div class="hb"><time>🌅</time>Adhkar du matin et du soir</div></div>`}
  else if(n===11)b=`<h2>Ne manque pas <em>ta prière</em></h2><p class="sub">Autorise les rappels pour être prévenu à l'approche de chaque prière. Tu pourras les régler ou les couper à tout moment.</p><div class="ba"><div class="af" style="grid-column:1/-1"><b>Deen</b><span>🕌 Asr dans 10 minutes</span></div></div>`,f=`<div class="obf"><button class="btn gold big" data-act="obnotif">Autoriser les rappels</button><button class="btn ghost" data-act="obnext">Plus tard</button></div>`;
  else if(n===12){const m=o.q.mot.map(i=>OBMOT[i][1].replace(/^./,c=>c.toLowerCase())).slice(0,3);b=`<h2>Ta <em>niyya</em></h2><div class="prom"><p style="margin:0 0 6px">Bismillah${nm?', '+esc(nm):''}. Je m'engage, à mon rythme et avec bienveillance, à :</p><ul style="padding-left:20px;margin:0">${(m.length?m:['avancer un geste après l\'autre']).map(x=>`<li>${esc(x)}</li>`).join('')}<li>reprendre sans culpabilité quand je trébuche</li></ul></div><p class="sub">Allah ne regarde pas la perfection, mais la sincérité.</p>`,f=cta('Je commence 🌙','obgo')}
  else b=`<p class="bsm">بِسْمِ اللَّهِ</p><h1>Deen</h1><p class="serif">Cultive ta constance, un geste après l'autre. Chaque bonne action te fait gagner de l'XP et monter en niveau.</p>`,f=`<div class="obf"><button class="btn gold big" data-act="obnext">Commencer</button><button class="btn ghost" data-act="obdemo">Voir une démo avec des données</button><p class="eyebrow" style="text-align:center;color:rgba(255,248,230,.5)">Tes données restent sur ton appareil</p></div>`;
  if(n===0)return `<div class="onb st"><div class="bgsvg">${gardenSVG({uid:'ob',par:'xMidYMax slice',phase:'dawn',still:false})}</div><div class="in" style="justify-content:flex-end">${b}${f}</div></div>`;
  return `<div class="onb st"><div class="in">${top}<div class="obb">${b}</div>${f}</div></div>`;
}
function showOnb(){
  UI.ob={name:'',city:Math.max(0,CITIES.findIndex(c=>c.n===S.loc.n)),pre:[],pace:'deb',step:0,q:{mot:[],obs:[]}};
  $('#onb').innerHTML=obHTML();
}
function obGo(n){UI.ob.step=Math.max(0,Math.min(OBN-1,n));$('#onb').innerHTML=obHTML();const e=document.querySelector('#onb .onb');if(e)e.scrollTop=0}
'''
s=s[:i]+new+s[j:]
# actions
rep("  case 'obpre':",'''  case 'obnext':obGo(UI.ob.step+1);break;
  case 'obprev':obGo(UI.ob.step-1);break;
  case 'obq':{const a=UI.ob.q[D.k],v=+D.v,x=a.indexOf(v);if(x>=0)a.splice(x,1);else a.push(v);el.classList.toggle('on');break}
  case 'obnotif':{S.settings.notif=false;const go=()=>obGo(UI.ob.step+1);try{if('Notification' in window&&Notification.requestPermission){Notification.requestPermission().then(p=>{S.settings.notif=(p==='granted');go()}).catch(go);break}}catch(e){}go();break}
  case 'obpre':''')
# obpace: also toggle on chips inside .ch
rep("document.querySelectorAll('.onb [data-act=\"obpace\"]').forEach(b=>b.classList.toggle('on',b.dataset.p===D.p));const t=document.getElementById('obpd');if(t)t.textContent=PACES[D.p].d+' · '+paceL(PACES[D.p].s)+' par page.'}","document.querySelectorAll('.onb [data-act=\"obpace\"]').forEach(b=>b.classList.toggle('on',b.dataset.p===D.p))}")
# persist profile on finish
rep("S.settings.pace=(UI.ob&&PACES[UI.ob.pace])?UI.ob.pace:'deb';S.onboarded=true;","S.settings.pace=(UI.ob&&PACES[UI.ob.pace])?UI.ob.pace:'deb';if(UI.ob.q&&(UI.ob.q.mot.length||UI.ob.q.obs.length))S.profile={mot:UI.ob.q.mot.slice(),obs:UI.ob.q.obs.slice()};S.onboarded=true;")
open('app.html','w',encoding='utf-8').write(s)
