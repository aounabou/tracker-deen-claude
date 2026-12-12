import json
SP='/tmp/claude-0/-home-claude/1b5ce8c3-8509-5b5b-8cff-c79652a9af1c/scratchpad/'
s=open('app_v15.html').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]);s=s.replace(old,new)
qd=open(SP+'qd/qdata.json').read()
assert '</' not in qd
# font + data
rep("family=Amiri:wght@400;700&display=swap","family=Amiri:wght@400;700&family=Amiri+Quran&display=swap")
rep('<script src="https://cdn.jsdelivr.net/npm/@supabase','<script id="qdata" type="application/json">'+qd+'</script>\n<script src="https://cdn.jsdelivr.net/npm/@supabase')

# phonetics + verse flags
ph={
'kursi':"Allâhu lâ ilâha illâ huwa, al-Hayyul-Qayyûm. Lâ ta'khudhuhû sinatun wa lâ nawm. Lahû mâ fis-samâwâti wa mâ fil-ard. Man dhal-ladhî yashfa'u 'indahû illâ bi-idhnih. Ya'lamu mâ bayna aydîhim wa mâ khalfahum, wa lâ yuhîtûna bi-shay'in min 'ilmihî illâ bi-mâ shâ'. Wasi'a kursiyyuhus-samâwâti wal-ard, wa lâ ya'ûduhû hifzuhumâ, wa huwal-'Aliyyul-'Azîm.",
'ikh':"Bismillâhir-Rahmânir-Rahîm. Qul huwa Allâhu ahad. Allâhus-samad. Lam yalid wa lam yûlad. Wa lam yakun lahû kufuwan ahad.",
'fal':"Bismillâhir-Rahmânir-Rahîm. Qul a'ûdhu bi-rabbil-falaq. Min sharri mâ khalaq. Wa min sharri ghâsiqin idhâ waqab. Wa min sharrin-naffâthâti fil-'uqad. Wa min sharri hâsidin idhâ hasad.",
'nas':"Bismillâhir-Rahmânir-Rahîm. Qul a'ûdhu bi-rabbin-nâs. Malikin-nâs. Ilâhin-nâs. Min sharril-waswâsil-khannâs. Alladhî yuwaswisu fî sudûrin-nâs. Minal-jinnati wan-nâs.",
'asb':"Asbahnâ wa asbahal-mulku lillâh, wal-hamdu lillâh, lâ ilâha illallâhu wahdahû lâ sharîka lah, lahul-mulku wa lahul-hamd, wa huwa 'alâ kulli shay'in qadîr. Rabbi as'aluka khayra mâ fî hâdhal-yawm, wa khayra mâ ba'dah, wa a'ûdhu bika min sharri mâ fî hâdhal-yawm, wa sharri mâ ba'dah. Rabbi a'ûdhu bika minal-kasali wa sû'il-kibar. Rabbi a'ûdhu bika min 'adhâbin fin-nâr, wa 'adhâbin fil-qabr.",
'ams':"Amsaynâ wa amsal-mulku lillâh, wal-hamdu lillâh, lâ ilâha illallâhu wahdahû lâ sharîka lah, lahul-mulku wa lahul-hamd, wa huwa 'alâ kulli shay'in qadîr. Rabbi as'aluka khayra mâ fî hâdhihil-laylah, wa khayra mâ ba'dahâ, wa a'ûdhu bika min sharri mâ fî hâdhihil-laylah, wa sharri mâ ba'dahâ. Rabbi a'ûdhu bika minal-kasali wa sû'il-kibar. Rabbi a'ûdhu bika min 'adhâbin fin-nâr, wa 'adhâbin fil-qabr.",
'bikam':"Allâhumma bika asbahnâ, wa bika amsaynâ, wa bika nahyâ, wa bika namûtu, wa ilaykan-nushûr.",
'bikap':"Allâhumma bika amsaynâ, wa bika asbahnâ, wa bika nahyâ, wa bika namûtu, wa ilaykal-masîr.",
'ist':"Allâhumma anta rabbî lâ ilâha illâ ant, khalaqtanî wa anâ 'abduk, wa anâ 'alâ 'ahdika wa wa'dika mastata't. A'ûdhu bika min sharri mâ sana't. Abû'u laka bi-ni'matika 'alayya, wa abû'u bi-dhanbî faghfir lî, fa-innahû lâ yaghfirudh-dhunûba illâ ant.",
'ashm':"Allâhumma innî asbahtu ushhiduk, wa ushhidu hamalata 'arshik, wa malâ'ikataka, wa jamî'a khalqik, annaka antallâhu lâ ilâha illâ anta wahdaka lâ sharîka lak, wa anna Muhammadan 'abduka wa rasûluk.",
'ashp':"Allâhumma innî amsaytu ushhiduk, wa ushhidu hamalata 'arshik, wa malâ'ikataka, wa jamî'a khalqik, annaka antallâhu lâ ilâha illâ anta wahdaka lâ sharîka lak, wa anna Muhammadan 'abduka wa rasûluk.",
'afi':"Allâhumma 'âfinî fî badanî. Allâhumma 'âfinî fî sam'î. Allâhumma 'âfinî fî basarî. Lâ ilâha illâ ant.",
'kuf':"Allâhumma innî a'ûdhu bika minal-kufri wal-faqr, wa a'ûdhu bika min 'adhâbil-qabr. Lâ ilâha illâ ant.",
'has':"Hasbiyallâhu lâ ilâha illâ huwa, 'alayhi tawakkaltu wa huwa rabbul-'arshil-'azîm.",
'bis':"Bismillâhil-ladhî lâ yadurru ma'asmihî shay'un fil-ardi wa lâ fis-samâ', wa huwas-Samî'ul-'Alîm.",
'rad':"Radîtu billâhi rabbâ, wa bil-islâmi dînâ, wa bi-Muhammadin sallallâhu 'alayhi wa sallama nabiyyâ.",
'hay':"Yâ Hayyu yâ Qayyûmu bi-rahmatika astaghîth, aslih lî sha'nî kullah, wa lâ takilnî ilâ nafsî tarfata 'ayn.",
'sub':"Subhânallâhi wa bi-hamdih.",
'lai':"Lâ ilâha illallâhu wahdahû lâ sharîka lah, lahul-mulku wa lahul-hamd, wa huwa 'alâ kulli shay'in qadîr.",
'ist2':"Astaghfirullâha wa atûbu ilayh.",
'sal':"Allâhumma salli wa sallim 'alâ nabiyyinâ Muhammad.",
'kal':"A'ûdhu bi-kalimâtillâhit-tâmmâti min sharri mâ khalaq."}
add="const ADPH="+json.dumps(ph,ensure_ascii=False)+";Object.keys(ADPH).forEach(k=>{AK[k].ph=ADPH[k]});AK.ikh.ay=AK.fal.ay=AK.nas.ay=true;AK.kursi.ayn=255;\n"
rep("const P=(c,n,e,o)=>Object.assign",add+"const P=(c,n,e,o)=>Object.assign")
rep("""<p class="ar ${it.ar.length>140?'long':''}">${it.ar}</p><p style="margin-top:4px"><b>${it.fr}</b></p>""","""<p class="ar ${it.ar.length>140?'long':''}">${adAr(it)}</p>${it.ph?`<p class="ph"><span>Prononciation</span>${esc(it.ph)}</p>`:''}<p style="margin-top:4px"><b>${it.fr}</b></p>""")

# reader engine
reader=r"""
/* ---------- Quran (Hafs) : lecteur ---------- */
const arN=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
const ayB=n=>`<span class="ayn">${arN(n)}</span>`;
function adAr(it){
  if(it.ay){const p=it.ar.split('۝').map(x=>x.trim());return p.map((x,i)=>i===0?x:x+' '+ayB(i)).join(' ')}
  if(it.ayn)return it.ar+' '+ayB(it.ayn);
  return it.ar}
let QD=null;
function qdata(){if(!QD){const e=document.getElementById('qdata');QD=JSON.parse(e.textContent)}return QD}
function suraOf(i){const s=qdata().s;let lo=0,hi=113;while(lo<hi){const m=(lo+hi+1)>>1;if(s[m][4]<=i)lo=m;else hi=m-1}return lo}
function juzOf(i){const j=qdata().j;let r=1;for(let n=0;n<30;n++)if(j[n]<=i)r=n+1;return r}
function pageOfIdx(i){const p=qdata().p;let lo=0,hi=603;while(lo<hi){const m=(lo+hi+1)>>1;if(p[m]<=i)lo=m;else hi=m-1}return lo+1}
const MINSEC=120,BSM='بِسۡمِ ٱللَّهِ ٱلرَّحۡمَٰنِ ٱلرَّحِيمِ';
const rd=()=>S.rd||(S.rd={page:1,fs:30});
function goalPages(){const q=S.quran;return q.unit==='pages'?q.goal:q.unit==='minutes'?Math.max(1,Math.ceil(q.goal/(MINSEC/60))):1}
function pageHtml(pg){
  const D=qdata(),a=D.p[pg-1],b=pg<604?D.p[pg]:6236;let h='',run='';
  const flush=()=>{if(run){h+=`<div class="qtx" dir="rtl" lang="ar">${run}</div>`;run=''}};
  for(let i=a;i<b;i++){const si=suraOf(i),s0=D.s[si];
    if(s0[4]===i){flush();h+=`<div class="shdr"><b dir="rtl" lang="ar">سورة ${s0[0]}</b><small>${esc(s0[1])} · ${s0[2]} versets · ${s0[3]?'Mecquoise':'Médinoise'}</small></div>`;if(si!==0&&si!==8)h+=`<p class="bsm2" dir="rtl" lang="ar">${BSM}</p>`}
    run+=`<span class="vs">${esc(D.v[i])}</span>${ayB(i-s0[4]+1)} `}
  flush();return h}
function vRead(){
  const r=rd(),pg=Math.max(1,Math.min(604,r.page)),D=qdata(),i0=D.p[pg-1],si=suraOf(i0),juz=juzOf(i0);
  const q=day(today()).quran,rp=q.rp||{},n=Object.keys(rp).length;
  return `<div class="rdbar"><button class="icon-btn" data-act="go" data-v="track" data-sub="quran" aria-label="Fermer">${ic('chevL')}</button>
   <button class="rdt" data-act="rdjump"><b>${esc(D.s[si][1])}</b><small>Page ${pg} · Juz ${juz}</small></button>
   <div class="row-flex" style="gap:6px"><button class="icon-btn txt" data-act="rdfs" data-n="-2" aria-label="Texte plus petit">A−</button><button class="icon-btn txt" data-act="rdfs" data-n="2" aria-label="Texte plus grand">A+</button></div></div>
  <article class="mushaf" style="--qfs:${r.fs||30}px">${pageHtml(pg)}<p class="qpg">${arN(pg)}</p></article>
  <p class="tiny muted rdcred">Texte hafs ʿan ʿĀṣim · The Noble Qur'an Encyclopedia (quranenc.com), CC BY 4.0, via quran-json.</p>
  <div class="rdfoot"><button class="btn soft" data-act="rdgo" data-n="-1" ${pg<=1?'disabled':''}>${ic('chevL')} Précédente</button>
   <div class="rdpill" id="rdpill">${rdPillText()}</div>
   <button class="btn" data-act="rdgo" data-n="1" ${pg>=604?'disabled':''}>Suivante ${ic('chevR')}</button></div>`;
}
function rdPillText(){
  const r=rd(),q=day(today()).quran,rp=q.rp||{},rs=q.rs||{};
  if(q.done&&!q.rp)return 'Lecture du jour validée';
  if(rp[r.page])return `✓ Page comptée · ${Object.keys(rp).length} aujourd'hui`;
  if(UI.idle)return 'En pause · touche l\'écran';
  const left=Math.max(0,MINSEC-(rs[r.page]||0));return `Page comptée dans ${mmss(left)}`}
function paintPill(){const e=document.getElementById('rdpill');if(e)e.textContent=rdPillText()}
function pageCounted(pg){
  const was=!!day(today()).quran.done;
  commit(()=>{const q=day(today(),true).quran;q.rp=q.rp||{};q.rs=q.rs||{};q.rp[pg]=1;const n=Object.keys(q.rp).length;q.amt=n;q.u='pages';q.v=true;q.min=Math.floor(Object.values(q.rs).reduce((a,b)=>a+b,0)/60);if(!q.done&&n>=goalPages())q.done=true},{pop:'quran'});
  const q=day(today()).quran;
  if(!was&&q.done){enqueue('quran',null,{pages:q.amt,minutes:q.min});toast(`Objectif de lecture atteint · +${XP_Q} XP`)}else toast(`Page ${pg} comptée ✓`)}
function rdTick(){
  if(UI.view!=='read'||document.hidden)return;
  if(Date.now()-(UI.lastAct||0)>45000){if(!UI.idle){UI.idle=true;paintPill()}return}
  UI.idle=false;const pg=rd().page,d=day(today(),true),q=d.quran;
  if(q.done&&!q.rp){paintPill();return}
  q.rs=q.rs||{};q.rp=q.rp||{};
  if(q.rp[pg]){paintPill();return}
  q.rs[pg]=(q.rs[pg]||0)+1;
  if(q.rs[pg]>=MINSEC)pageCounted(pg);else{if(q.rs[pg]%5===0)save();paintPill()}}
function jumpSheet(){
  const D=qdata(),cur=suraOf(D.p[rd().page-1]);
  return `<h2 style="font-size:24px">Aller à…</h2>
  <div class="row-flex" style="margin:12px 0"><input type="text" inputmode="numeric" data-bind="rdpg" placeholder="Page (1 à 604)" aria-label="Numéro de page"><button class="btn" data-act="rdpgo">Aller</button></div>
  <p class="eyebrow" style="margin:8px 0">Juz</p><div class="chips" style="margin-bottom:12px">${Array.from({length:30},(_,n)=>`<button class="chip" data-act="rdto" data-i="${D.j[n]}">${n+1}</button>`).join('')}</div>
  <p class="eyebrow" style="margin:8px 0">Sourates</p><div class="sulist">${D.s.map((s,n)=>`<button class="${n===cur?'on':''}" data-act="rdto" data-i="${s[4]}"><span class="num">${n+1}</span><b>${esc(s[1])}</b><span class="ar" dir="rtl" lang="ar">${s[0]}</span></button>`).join('')}</div>`}
"""
rep("let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';",reader+"let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';")

# views / nav
rep("{home:vHome,plan:vPlan,track:vTrack,xp:vXp,garden:vGarden,","{home:vHome,plan:vPlan,track:vTrack,read:vRead,xp:vXp,garden:vGarden,")
rep("$('#nav').style.display=UI.view==='settings'?'none':'';","$('#nav').style.display=(UI.view==='settings'||UI.view==='read')?'none':'';")
rep("  else if(SHEET.type==='qt')h=qtSheet();","  else if(SHEET.type==='qt')h=qtSheet();\n  else if(SHEET.type==='qjump')h=jumpSheet();")
# actions
acts=r"""  case 'rdopen':{closeSheet();UI.view='read';UI.enter=true;UI.lastAct=Date.now();render();window.scrollTo(0,0);break}
  case 'rdgo':{const r=rd();r.page=Math.max(1,Math.min(604,r.page+ +D.n));UI.lastAct=Date.now();UI.idle=false;save();render();window.scrollTo(0,0);break}
  case 'rdfs':{const r=rd();r.fs=Math.max(22,Math.min(44,(r.fs||30)+ +D.n));save();render();break}
  case 'rdjump':openSheet({type:'qjump'});break;
  case 'rdto':{const r=rd();r.page=pageOfIdx(+D.i);closeSheet();UI.lastAct=Date.now();save();render();window.scrollTo(0,0);break}
  case 'rdpgo':{const n=parseInt(UI.rdpg,10);if(!(n>=1&&n<=604)){toast('Entre un numéro de page entre 1 et 604.');break}const r=rd();r.page=n;closeSheet();UI.lastAct=Date.now();save();render();window.scrollTo(0,0);break}
  case 'ttarget':S.tasbih.target"""
rep("  case 'ttarget':S.tasbih.target",acts)
rep("else if(b==='dxn')UI.dxn=","else if(b==='rdpg')UI.rdpg=t.value.replace(/\\D/g,'');else if(b==='dxn')UI.dxn=")
rep("setInterval(tick,1000);\nsbInit();","setInterval(tick,1000);\nsetInterval(rdTick,1000);\n['pointerdown','keydown','scroll','touchstart'].forEach(ev=>document.addEventListener(ev,()=>{UI.lastAct=Date.now();if(UI.idle&&UI.view==='read'){UI.idle=false;paintPill()}},{passive:true}));\nsbInit();")

# Quran tab + timer sheet wording
rep("""<button class="readbtn ${done?'done':''}" data-act="quran">${done?`✓ Lu aujourd'hui · ${d.quran.amt} ${u}`:(S.qt?'Reprendre ma lecture':'Lancer une lecture chronométrée')}</button>
  <p class="muted small" style="text-align:center">${done?'Lecture validée. Une page = au moins '+MINPP+' min de minuteur.':'Le minuteur évite de se tromper soi-même : tes pages sont plafonnées à 1 page toutes les '+MINPP+' min. Bientôt : le Quran en ligne dans l\\'app.'}</p>""","""<button class="readbtn ${done?'done':''}" data-act="rdopen">${done?`✓ Lu aujourd'hui · ${d.quran.amt} ${d.quran.u==='minutes'?'min':(d.quran.u||'pages')}`:'Lire le Quran'}<small>Page ${rd().page} · ${esc(qdata().s[suraOf(qdata().p[rd().page-1])][1])}</small></button>
  <button class="btn soft block" data-act="quran">${done?'Annuler la lecture du jour':(S.qt?'Reprendre mon minuteur':'J\\'ai lu dans mon Coran papier (minuteur)')}</button>
  <p class="muted small" style="text-align:center">Dans l'app, chaque page compte après ${MINSEC/60} min de lecture. Avec le minuteur, tes pages sont plafonnées à 1 page toutes les ${MINPP} min.</p>""")
rep("""<button class="btn block" data-act="qtstart">${ic('book')} Démarrer · ${mins} min</button><p class="tiny muted" style="margin-top:12px;text-align:center">Bientôt : le Quran en ligne dans l'app, avec un suivi automatique de ta lecture.</p>`;""","""<button class="btn block" data-act="qtstart">${ic('book')} Démarrer · ${mins} min</button><button class="btn soft block" style="margin-top:8px" data-act="rdopen">Lire dans l'app à la place</button>`;""")

# CSS
css="""
.ayn{display:inline-grid;place-items:center;min-width:1.7em;height:1.7em;padding:0 .2em;border-radius:50%;border:1.5px solid var(--gold);color:var(--gold);font:700 .56em/1 var(--fd);margin:0 .3em;vertical-align:.18em;direction:ltr;font-variant-numeric:tabular-nums}
.adh .ph{margin-top:10px;font-size:14px;line-height:1.6;color:var(--ink);font-style:italic}
.adh .ph span{display:block;font-style:normal;font-size:10.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--ink3);margin-bottom:2px}
.rdbar{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;display:flex;align-items:center;gap:10px;padding:10px 0;background:var(--bg)}
.rdt{flex:1;text-align:center;display:flex;flex-direction:column;line-height:1.2}.rdt b{font-size:16px}.rdt small{font-size:12px;color:var(--ink3);font-weight:600}
.icon-btn.txt{font-weight:800;font-size:13px}
.mushaf{background:var(--surface);border:1px solid var(--line);border-radius:26px;padding:22px 18px 16px;box-shadow:var(--shadow);margin-bottom:10px}
.qtx{font-family:'Amiri Quran','Amiri',serif;font-size:var(--qfs,30px);line-height:2.25;text-align:justify;text-align-last:center;color:var(--ink);word-spacing:.05em}
.qtx .ayn{font-size:.5em}
.shdr{display:flex;flex-direction:column;align-items:center;gap:3px;padding:12px 10px;margin:14px 0 10px;border-radius:18px;border:1.5px solid var(--gold);background:color-mix(in srgb,var(--gold) 10%,transparent)}
.shdr b{font-family:'Amiri Quran','Amiri',serif;font-size:26px;font-weight:400;color:var(--ink)}
.shdr small{font-size:11.5px;font-weight:700;color:var(--ink3)}
.bsm2{font-family:'Amiri Quran','Amiri',serif;font-size:calc(var(--qfs,30px)*.95);text-align:center;margin:6px 0 4px;color:var(--ink)}
.qpg{text-align:center;color:var(--ink3);font:700 13px var(--fd);margin:10px 0 0}
.rdcred{text-align:center;margin:6px 0 96px}
.rdfoot{position:fixed;left:0;right:0;bottom:0;display:flex;align-items:center;gap:8px;padding:10px max(16px,env(safe-area-inset-left,0px)) calc(10px + env(safe-area-inset-bottom,0px));background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(14px);border-top:1px solid var(--line);z-index:6}
.rdfoot .btn{padding:0 14px;min-height:44px;font-size:14px;white-space:nowrap}
.rdfoot .btn svg.i{width:16px;height:16px}
.rdpill{flex:1;text-align:center;font-size:12px;font-weight:700;color:var(--ink2);line-height:1.25;min-width:0}
.sulist{display:flex;flex-direction:column;max-height:42vh;overflow:auto;border:1px solid var(--line);border-radius:18px}
.sulist button{display:flex;align-items:center;gap:12px;padding:11px 14px;text-align:left}
.sulist button+button{border-top:1px solid var(--line)}
.sulist button.on{background:var(--surface2)}
.sulist .num{width:26px;color:var(--ink3);font-size:12px;font-weight:700}
.sulist b{flex:1;font-size:14px}
.sulist .ar{font-size:20px;color:var(--ink2)}
.readbtn small{display:block;font-size:12.5px;font-weight:700;opacity:.7;letter-spacing:0;margin-top:2px}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open('app.html','w').write(s);print('ok',len(s))
