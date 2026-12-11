import re
s=open('app_v12.html').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]);s=s.replace(old,new)

# ===== state
rep("spent:[]}}","spent:[],acct:{email:'',on:false},qt:null}}")

# ===== XP engine: verified split
i=s.index("function xpParts(k){");j=s.index("const lvAt=")
s=s[:i]+r"""const XP_DCAP=100,VERN=30,MINPP=2;
function xpParts(k){
  const d=S.days[k]||EMPTY,pf=d.proof||{};let pr=0,on=0,onv=0,ver=0;
  SAL.forEach(p=>{const st=d.salah[p];if(XPS[st]){pr+=XPS[st];if(st==='ontime'){on++;if(pf[p]){onv++;ver+=XPS.ontime}}}});
  const q=d.quran.done?XP_Q:0;if(d.quran.done&&d.quran.v)ver+=XP_Q;
  const ad=(d.am?XP_A:0)+(d.pm?XP_A:0);ver+=ad;
  const dz=Math.min(XP_DCAP,Math.floor((d.tasbih||0)/50));ver+=dz;
  let hb=0;S.habits.forEach(h=>{if(d.habits[h.id])hb+=XP_H});
  let tk=0;S.tasks.forEach(t=>{const ok=t.rec?!!(t.dd&&t.dd[k]):(t.done&&(t.doneAt||t.date)===k);if(ok)tk+=tXP(t.prio)});tk=Math.min(tk,XP_TCAP);
  let bo=0;if(on===5){bo+=XP_ALL5;if(onv===5)ver+=XP_ALL5}if(k>=S.installDate&&S.days[k]&&score(k)>=1)bo+=XP_FULL;
  return{pr,q,ad,dz,hb,tk,bo,tot:pr+q+ad+dz+hb+tk+bo,ver};
}
const xpDayV=k=>xpParts(k).tot;
const verDay=k=>xpParts(k).ver>0;
function xpAgg(){const ks=new Set(Object.keys(S.days));S.tasks.forEach(t=>{if(t.doneAt)ks.add(t.doneAt);if(t.dd)for(const k in t.dd)ks.add(k);if(t.done&&!t.rec&&t.date&&!t.doneAt)ks.add(t.date)});let tot=0,ver=0;ks.forEach(k=>{const p=xpParts(k);tot+=p.tot;ver+=p.ver});return{tot,ver}}
const xpTot=()=>xpAgg().tot;
"""+s[j:]
rep("const ptsBal=()=>Math.max(0,xpTot()-spentTot());",r"""const acct=()=>S.acct||(S.acct={email:'',on:false});
function ptsInfo(){const a=acct(),ag=xpAgg(),run=streakP(verDay),best=bestStreak(verDay),sp=spentTot(),unl=!!a.on&&best>=VERN,pend=Math.max(0,ag.ver-sp);return{logged:!!a.on,run,best,unl,ver:ag.ver,spent:sp,pend,avail:unl?pend:0}}
const ptsBal=()=>ptsInfo().avail;""")

# ===== proofs, quran timer helpers
engine2=r"""
/* ---------- Preuves · minuteur Quran ---------- */
let PF=null;
const mmss=n=>pad(Math.floor(n/60))+':'+pad(n%60);
function winEnd(k,p){const t=ptimes(k);return p==='fajr'?t.sunrise:p==='dhuhr'?t.asr:p==='asr'?t.maghrib:p==='maghrib'?t.isha:24}
function canOntime(k,p){return k===today()&&prayerOpen(k,p)&&nowIn(S.loc.tz).h<winEnd(k,p)}
function shrink(file,max=360,q=.55){return new Promise((res,rej)=>{const fr=new FileReader();fr.onerror=rej;fr.onload=()=>{const im=new Image();im.onerror=rej;im.onload=()=>{const r=Math.min(1,max/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(im.width*r));c.height=Math.max(1,Math.round(im.height*r));c.getContext('2d').drawImage(im,0,0,c.width,c.height);res(c.toDataURL('image/jpeg',q))};im.src=fr.result};fr.readAsDataURL(file)})}
function pruneProofs(){const lim=addDays(today(),-10);for(const k in S.days){if(k>=lim)continue;const d=S.days[k];if(d.proof)for(const p in d.proof)delete d.proof[p].img;if(d.tx)d.tx.forEach(x=>{delete x.img})}}
function qtCredit(){const q=S.qt;if(!q)return 0;return Math.max(0,Math.min(q.min,Math.floor(((q.fin||Date.now())-q.start)/60000)))}
function toggleQuran(ev){const d=day(today());if(d.quran.done){commit(()=>{day(today(),true).quran={}},{ev,pop:'quran'});buzz()}else openSheet({type:'qt'})}
function qtSheet(){
  const q=S.qt,mins=UI.qtmin||20;
  if(!q)return `<h2 style="font-size:24px">Lire le Quran</h2><p class="muted small" style="margin:6px 0 14px">Pour que ta lecture compte, lance un minuteur, lis, puis déclare tes pages. Compte au moins ${MINPP} min par page : on ne peut pas déclarer plus que ce que le temps permet.</p><div class="chips" style="margin-bottom:14px">${[10,15,20,30,45,60].map(m=>`<button class="chip ${mins===m?'on':''}" data-act="qtd" data-n="${m}">${m} min</button>`).join('')}</div><button class="btn block" data-act="qtstart">${ic('book')} Démarrer · ${mins} min</button><p class="tiny muted" style="margin-top:12px;text-align:center">Bientôt : le Quran en ligne dans l'app, avec un suivi automatique de ta lecture.</p>`;
  if(!q.fin){const el=Math.floor((Date.now()-q.start)/1000),tot=q.min*60,rem=Math.max(0,tot-el);
    return `<h2 style="font-size:24px">Lecture en cours</h2><p class="muted small" style="margin:6px 0">Minuteur de ${q.min} min. Lis tranquillement, tu reviens ensuite déclarer ce que tu as lu.</p><div class="qtc num" id="qtc">${rem>0?mmss(rem):'Terminé'}</div><div class="bar0"><i id="qtb" style="width:${Math.min(100,el/tot*100)}%"></i></div><div class="stack" style="gap:8px;margin-top:16px"><button class="btn block" data-act="qtfin">J'ai fini de lire</button><button class="btn ghost block" data-act="qtcancel">Annuler le minuteur</button></div>`}
  const cr=qtCredit(),mx=Math.floor(cr/MINPP),pg=Math.max(1,Math.min(mx,UI.qpg||mx));
  if(mx<1)return `<h2 style="font-size:24px">Pas encore une page</h2><p class="muted small" style="margin:6px 0 14px">Tu as lu ${cr} min. Il faut au moins ${MINPP} min pour valider une page. Reprends ta lecture, ou annule.</p><div class="stack" style="gap:8px"><button class="btn block" data-act="qtresume">Continuer à lire</button><button class="btn ghost block" data-act="qtcancel">Annuler</button></div>`;
  return `<h2 style="font-size:24px">Qu'as-tu lu ?</h2><p class="muted small" style="margin:6px 0 14px">${cr} min de lecture : tu peux déclarer jusqu'à ${mx} page${mx>1?'s':''}.</p><div class="row-flex between card pad" style="margin-bottom:14px"><span>Pages lues</span><div class="stepper"><button data-act="qpg" data-n="-1" aria-label="Moins">−</button><b class="num">${pg}</b><button data-act="qpg" data-n="1" aria-label="Plus">+</button></div></div><button class="btn block" data-act="qtok">Valider · +${XP_Q} XP</button>`;
}
"""
rep("let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';",engine2+"let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';")

# ===== setSalah with proof
rep("function setSalah(k,p,s,ev){commit(()=>{const d=day(k,true);if(d.salah[p]===s||!s)delete d.salah[p];else d.salah[p]=s},{ev,pop:'s'+p});buzz()}",
r"""function setSalah(k,p,s,ev){
  if(s==='ontime'&&day(k).salah[p]!=='ontime'){
    if(!canOntime(k,p)){toast(k!==today()?"« À l'heure » se valide le jour même, avec la photo du tapis. Choisis En retard ou Qaza.":prayerOpen(k,p)?"Le temps de cette prière est passé : elle compte « en retard ».":`${SALN[p]} n'est pas encore entrée.`);return}
    PF={mode:'prayer',p,k};$('#pf').click();toast("📷 Photo de ton tapis de prière pour valider « à l'heure ». Sans photo : en retard.");return}
  commit(()=>{const d=day(k,true);if(d.salah[p]===s||!s)delete d.salah[p];else d.salah[p]=s;if(d.salah[p]!=='ontime'&&d.proof)delete d.proof[p]},{ev,pop:'s'+p});buzz()}""")
rep("Comment s'est passée cette prière ?</p>","Comment s'est passée cette prière ? « À l'heure » demande la photo de ton tapis, prise pendant le temps de la prière. Sinon, elle compte en retard.</p>${(day(k).proof&&day(k).proof[p]&&day(k).proof[p].img)?`<img class=\"pimg\" src=\"${day(k).proof[p].img}\" alt=\"Preuve\">`:''}")
rep("${SLBL[s]}${s==='qaza'?' · rattrapée':''}</button>`).join('')}</div>`}","${s==='ontime'?\"📷 À l'heure · photo du tapis\":SLBL[s]}${s==='qaza'?' · rattrapée':''}</button>`).join('')}</div>`}")
rep("Qaza = prière rattrapée après son temps.","« À l'heure » se valide avec la photo de ton tapis. Qaza = prière rattrapée après son temps.")
rep("  else if(SHEET.type==='task')h=taskSheet();","  else if(SHEET.type==='qt')h=qtSheet();\n  else if(SHEET.type==='task')h=taskSheet();")

# ===== checkAll: habits only
rep("SAL.forEach(p=>{if(!isDone(d.salah[p])&&t[p]<=n.h)d.salah[p]='ontime'});d.quran.done=true;d.quran.amt=d.quran.amt||S.quran.goal;d.quran.u=d.quran.u||S.quran.unit;d.am=true;d.pm=true;S.habits","S.habits")
rep("Macha'Allah, tout est coché. Les prières à venir t'attendent.","Habitudes cochées. Prières, Quran et adhkar se valident avec leur preuve.")
rep("""${u.done<u.total?`<button class="limebtn" data-act="checkall">${ic('check')} Tout cocher</button>`:''}""","""${S.habits.some(h=>habActive(h,k)&&!d.habits[h.id])?`<button class="limebtn" data-act="checkall">${ic('check')} Cocher mes habitudes</button>`:''}""")
rep("""<span class="ib">${ic('star')}</span><b class="num">${nf(pts)}</b><span class="l">Points</span>""","""<span class="ib">${ic(ptsInfo().unl?'star':'lock')}</span><b class="num">${nf(pts)}</b><span class="l">Points</span>""")

# ===== quran UI
rep("""sub=d.quran.done?`${d.quran.amt} ${u} lus`:`Suggéré · ${S.quran.goal} ${u}`""","""sub=d.quran.done?`${d.quran.amt} ${d.quran.u==='minutes'?'min':(d.quran.u||'pages')} lus`:S.qt?'Minuteur en cours':'Lecture chronométrée'""")
rep("""sub=d[w]?'Terminés':'Suggéré'""","""sub=d[w]?'Terminés':'À compter dans l\\'app'""")
rep("""J'ai lu aujourd'hui"}</button>""","""'+(S.qt?'Reprendre ma lecture':'Lancer une lecture chronométrée')+'"}</button>""") if False else None
rep(""":"J'ai lu aujourd'hui"}</button>""",""":(S.qt?'Reprendre ma lecture':'Lancer une lecture chronométrée')}</button>""")
lines=s.split('\n')
idx=[n for n,l in enumerate(lines) if l.startswith("  ${done?`<div class=\"card pad row-flex between\"><span class=\"muted\">Quantité lue")]
assert len(idx)==1
lines[idx[0]]="""  <p class="muted small" style="text-align:center">${done?'Lecture validée. Une page = au moins '+MINPP+' min de minuteur.':'Le minuteur évite de se tromper soi-même : tes pages sont plafonnées à 1 page toutes les '+MINPP+' min. Bientôt : le Quran en ligne dans l\\'app.'}</p>"""
s='\n'.join(lines)

# ===== adhkar
rep("""<button class="btn sm soft" data-act="adone" data-w="${w}" data-id="${it.id}">Valider</button>""","")
rep("""<p class="ar">${it.ar}</p>""","""<p class="ar ${it.ar.length>140?'long':''}">${it.ar}</p>""")
rep("""<p class="muted small">Une sélection de adhkar authentiques à compléter avec ton livre habituel. Touche une carte pour compter, ou « Valider ».</p>""","""<p class="muted small">Texte complet, d'après le Hisn al-Muslim. Touche la carte à chaque récitation : c'est le compteur de l'app qui valide tes adhkar, pas une case.</p>""")
rep("""<button class="btn block ${d[sub]?'soft':'gold'}" data-act="adhtog" data-w="${sub}">${d[sub]?'Marquer comme non fait':`Tout valider (${sub==='am'?'matin':'soir'})`}</button>""","""${d[sub]?`<button class="btn block soft" data-act="adhtog" data-w="${sub}">Marquer comme non fait</button>`:`<p class="muted small" style="text-align:center">Compte chaque dhikr jusqu'au bout : les adhkar se valident quand tout est compté (+${XP_A} XP).</p>`}""")
rep("function toggleAdh(w,ev){commit(()=>{const d=day(today(),true);d[w]=!d[w]},{ev,pop:w});buzz()}","""function toggleAdh(w,ev){const d0=day(today());if(!d0[w]){UI.view='track';UI.sub='dhikr';UI.dsub=w;UI.arm=null;UI.enter=true;render();window.scrollTo(0,0);toast('Compte tes adhkar un par un pour les valider.');return}commit(()=>{const d=day(today(),true);d[w]=false;d[w+'p']={}},{ev,pop:w});buzz()}""")
rep("""Total cumulé : <b class="num" id="ttotal">${T.total}</b> dhikr</p>`""","""Total cumulé : <b class="num" id="ttotal">${T.total}</b> dhikr</p>
    <div class="card pad stack" style="gap:10px"><b>Compté ailleurs ?</b><p class="muted small">Chapelet électronique : indique ton total et ajoute la photo de l'écran du compteur. Sans photo, rien n'est ajouté. (1 XP tous les 50 dhikr, jusqu'à ${XP_DCAP} XP par jour)</p><div class="row-flex"><input type="text" inputmode="numeric" data-bind="dxn" placeholder="Nombre affiché" value="${esc(UI.dxn||'')}" aria-label="Nombre de dhikr"><button class="btn" data-act="dxphoto">📷 Photo</button></div></div>`""")

# full ADH
i=s.index("const ADH={");j=s.index("const P=(c,n,e,o)")
adh=r"""const AK={
 kursi:{id:'kursi',n:1,src:'Ayat al-Kursi · Al-Baqara 255 · 1 fois',ar:'اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ الْحَيُّ الْقَيُّومُ ۚ لَا تَأْخُذُهُ سِنَةٌ وَلَا نَوْمٌ ۚ لَّهُ مَا فِي السَّمَاوَاتِ وَمَا فِي الْأَرْضِ ۗ مَن ذَا الَّذِي يَشْفَعُ عِندَهُ إِلَّا بِإِذْنِهِ ۚ يَعْلَمُ مَا بَيْنَ أَيْدِيهِمْ وَمَا خَلْفَهُمْ ۖ وَلَا يُحِيطُونَ بِشَيْءٍ مِّنْ عِلْمِهِ إِلَّا بِمَا شَاءَ ۚ وَسِعَ كُرْسِيُّهُ السَّمَاوَاتِ وَالْأَرْضَ ۖ وَلَا يَئُودُهُ حِفْظُهُمَا ۚ وَهُوَ الْعَلِيُّ الْعَظِيمُ',fr:"Allah ! Il n'y a de divinité à part Lui, le Vivant, Celui qui subsiste par Lui-même. Ni somnolence ni sommeil ne Le saisissent. À Lui appartient tout ce qui est dans les cieux et sur la terre. Qui peut intercéder auprès de Lui sans Sa permission ? Il connaît leur passé et leur futur. Et, de Sa science, ils n'embrassent que ce qu'Il veut. Son Trône déborde les cieux et la terre, dont la garde ne Lui coûte aucune peine. Et Il est le Très-Haut, le Très-Grand."},
 ikh:{id:'ikh',n:3,src:'Sourate Al-Ikhlas · 3 fois',ar:'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ ۝ قُلْ هُوَ اللَّهُ أَحَدٌ ۝ اللَّهُ الصَّمَدُ ۝ لَمْ يَلِدْ وَلَمْ يُولَدْ ۝ وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ',fr:"Dis : « Il est Allah, Unique. Allah, le Seul à être imploré pour ce que nous désirons. Il n'a jamais engendré, n'a pas été engendré non plus. Et nul n'est égal à Lui. »"},
 fal:{id:'fal',n:3,src:'Sourate Al-Falaq · 3 fois',ar:'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ ۝ قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ ۝ مِن شَرِّ مَا خَلَقَ ۝ وَمِن شَرِّ غَاسِقٍ إِذَا وَقَبَ ۝ وَمِن شَرِّ النَّفَّاثَاتِ فِي الْعُقَدِ ۝ وَمِن شَرِّ حَاسِدٍ إِذَا حَسَدَ',fr:"Dis : « Je cherche protection auprès du Seigneur de l'aube naissante, contre le mal des êtres qu'Il a créés, contre le mal de l'obscurité quand elle s'approfondit, contre le mal de celles qui soufflent sur les nœuds, et contre le mal de l'envieux quand il envie. »"},
 nas:{id:'nas',n:3,src:'Sourate An-Nas · 3 fois',ar:'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ ۝ قُلْ أَعُوذُ بِرَبِّ النَّاسِ ۝ مَلِكِ النَّاسِ ۝ إِلَٰهِ النَّاسِ ۝ مِن شَرِّ الْوَسْوَاسِ الْخَنَّاسِ ۝ الَّذِي يُوَسْوِسُ فِي صُدُورِ النَّاسِ ۝ مِنَ الْجِنَّةِ وَالنَّاسِ',fr:"Dis : « Je cherche protection auprès du Seigneur des hommes, le Souverain des hommes, le Dieu des hommes, contre le mal du mauvais conseiller, furtif, qui souffle le mal dans les poitrines des hommes, qu'il soit djinn ou humain. »"},
 ist:{id:'ist',n:1,src:'Sayyid al-istighfar · 1 fois',ar:'اللَّهُمَّ أَنْتَ رَبِّي لَا إِلَٰهَ إِلَّا أَنْتَ، خَلَقْتَنِي وَأَنَا عَبْدُكَ، وَأَنَا عَلَىٰ عَهْدِكَ وَوَعْدِكَ مَا اسْتَطَعْتُ، أَعُوذُ بِكَ مِنْ شَرِّ مَا صَنَعْتُ، أَبُوءُ لَكَ بِنِعْمَتِكَ عَلَيَّ، وَأَبُوءُ بِذَنْبِي فَاغْفِرْ لِي فَإِنَّهُ لَا يَغْفِرُ الذُّنُوبَ إِلَّا أَنْتَ',fr:"Ô Allah, Tu es mon Seigneur, il n'y a de divinité que Toi. Tu m'as créé et je suis Ton serviteur, et je me tiens à Ton engagement et à Ta promesse autant que je le peux. Je cherche refuge auprès de Toi contre le mal de ce que j'ai fait. Je reconnais Ton bienfait envers moi et je reconnais mon péché : pardonne-moi, car nul autre que Toi ne pardonne les péchés."},
 afi:{id:'afi',n:3,src:'Invocation pour la santé · 3 fois',ar:'اللَّهُمَّ عَافِنِي فِي بَدَنِي، اللَّهُمَّ عَافِنِي فِي سَمْعِي، اللَّهُمَّ عَافِنِي فِي بَصَرِي، لَا إِلَٰهَ إِلَّا أَنْتَ',fr:"Ô Allah, accorde-moi la santé dans mon corps. Ô Allah, accorde-moi la santé dans mon ouïe. Ô Allah, accorde-moi la santé dans ma vue. Il n'y a de divinité que Toi."},
 kuf:{id:'kuf',n:3,src:'Protection · 3 fois',ar:'اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْكُفْرِ وَالْفَقْرِ، وَأَعُوذُ بِكَ مِنْ عَذَابِ الْقَبْرِ، لَا إِلَٰهَ إِلَّا أَنْتَ',fr:"Ô Allah, je cherche refuge auprès de Toi contre la mécréance et la pauvreté, et je cherche refuge auprès de Toi contre le châtiment de la tombe. Il n'y a de divinité que Toi."},
 has:{id:'has',n:7,src:'Hasbiya Allah · 7 fois',ar:'حَسْبِيَ اللَّهُ لَا إِلَٰهَ إِلَّا هُوَ عَلَيْهِ تَوَكَّلْتُ وَهُوَ رَبُّ الْعَرْشِ الْعَظِيمِ',fr:"Allah me suffit : il n'y a de divinité que Lui. En Lui je place ma confiance, et Il est le Seigneur du Trône immense."},
 bis:{id:'bis',n:3,src:'Protection · 3 fois',ar:'بِسْمِ اللَّهِ الَّذِي لَا يَضُرُّ مَعَ اسْمِهِ شَيْءٌ فِي الْأَرْضِ وَلَا فِي السَّمَاءِ وَهُوَ السَّمِيعُ الْعَلِيمُ',fr:"Au nom d'Allah, avec le nom de qui rien ne peut nuire, ni sur la terre ni dans le ciel. Et Il est l'Audient, l'Omniscient."},
 rad:{id:'rad',n:3,src:'Satisfaction · 3 fois',ar:'رَضِيتُ بِاللَّهِ رَبًّا، وَبِالْإِسْلَامِ دِينًا، وَبِمُحَمَّدٍ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ نَبِيًّا',fr:"Je suis satisfait d'Allah comme Seigneur, de l'islam comme religion et de Muhammad ﷺ comme prophète."},
 hay:{id:'hay',n:1,src:'Demande de secours · 1 fois',ar:'يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ، أَصْلِحْ لِي شَأْنِي كُلَّهُ وَلَا تَكِلْنِي إِلَىٰ نَفْسِي طَرْفَةَ عَيْنٍ',fr:"Ô Vivant, ô Celui qui subsiste par Lui-même, c'est par Ta miséricorde que je demande secours : arrange toute ma situation et ne me laisse pas à moi-même, ne serait-ce que le temps d'un clin d'œil."},
 sub:{id:'sub',n:100,src:'Tasbih · 100 fois',ar:'سُبْحَانَ اللَّهِ وَبِحَمْدِهِ',fr:'Gloire et louange à Allah.'},
 lai:{id:'lai',n:10,src:'Tahlil · 10 fois',ar:'لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ',fr:"Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose."},
 ist2:{id:'ist2',n:10,src:'Istighfar · 10 fois (au moins)',ar:'أَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِلَيْهِ',fr:'Je demande pardon à Allah et je reviens vers Lui.'},
 sal:{id:'sal',n:10,src:'Salawat · 10 fois',ar:'اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَىٰ نَبِيِّنَا مُحَمَّدٍ',fr:'Ô Allah, couvre de Tes éloges et de Ta paix notre prophète Muhammad ﷺ.'},
 asb:{id:'asb',n:1,src:'Invocation du matin · 1 fois',ar:'أَصْبَحْنَا وَأَصْبَحَ الْمُلْكُ لِلَّهِ وَالْحَمْدُ لِلَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَٰذَا الْيَوْمِ وَخَيْرَ مَا بَعْدَهُ، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَٰذَا الْيَوْمِ وَشَرِّ مَا بَعْدَهُ، رَبِّ أَعُوذُ بِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ',fr:"Nous voici au matin et la royauté appartient à Allah. Louange à Allah. Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Seigneur, je Te demande le bien de ce jour et le bien de ce qui le suit, et je cherche refuge auprès de Toi contre le mal de ce jour et le mal de ce qui le suit. Seigneur, je cherche refuge auprès de Toi contre la paresse et la mauvaise vieillesse. Seigneur, je cherche refuge auprès de Toi contre un châtiment dans le Feu et un châtiment dans la tombe."},
 ams:{id:'ams',n:1,src:'Invocation du soir · 1 fois',ar:'أَمْسَيْنَا وَأَمْسَى الْمُلْكُ لِلَّهِ وَالْحَمْدُ لِلَّهِ، لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ وَهُوَ عَلَىٰ كُلِّ شَيْءٍ قَدِيرٌ، رَبِّ أَسْأَلُكَ خَيْرَ مَا فِي هَٰذِهِ اللَّيْلَةِ وَخَيْرَ مَا بَعْدَهَا، وَأَعُوذُ بِكَ مِنْ شَرِّ مَا فِي هَٰذِهِ اللَّيْلَةِ وَشَرِّ مَا بَعْدَهَا، رَبِّ أَعُوذُ بِكَ مِنَ الْكَسَلِ وَسُوءِ الْكِبَرِ، رَبِّ أَعُوذُ بِكَ مِنْ عَذَابٍ فِي النَّارِ وَعَذَابٍ فِي الْقَبْرِ',fr:"Nous voici au soir et la royauté appartient à Allah. Louange à Allah. Il n'y a de divinité qu'Allah, Seul, sans associé. À Lui la royauté, à Lui la louange, et Il est capable de toute chose. Seigneur, je Te demande le bien de cette nuit et le bien de ce qui la suit, et je cherche refuge auprès de Toi contre le mal de cette nuit et le mal de ce qui la suit. Seigneur, je cherche refuge auprès de Toi contre la paresse et la mauvaise vieillesse. Seigneur, je cherche refuge auprès de Toi contre un châtiment dans le Feu et un châtiment dans la tombe."},
 bikam:{id:'bikam',n:1,src:'Invocation du matin · 1 fois',ar:'اللَّهُمَّ بِكَ أَصْبَحْنَا، وَبِكَ أَمْسَيْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ النُّشُورُ',fr:"Ô Allah, c'est par Toi que nous atteignons le matin, par Toi que nous atteignons le soir, par Toi nous vivons et par Toi nous mourons, et vers Toi est la résurrection."},
 bikap:{id:'bikap',n:1,src:'Invocation du soir · 1 fois',ar:'اللَّهُمَّ بِكَ أَمْسَيْنَا، وَبِكَ أَصْبَحْنَا، وَبِكَ نَحْيَا، وَبِكَ نَمُوتُ، وَإِلَيْكَ الْمَصِيرُ',fr:"Ô Allah, c'est par Toi que nous atteignons le soir, par Toi que nous atteignons le matin, par Toi nous vivons et par Toi nous mourons, et vers Toi est le retour final."},
 ashm:{id:'ashm',n:4,src:'Prise à témoin · 4 fois',ar:'اللَّهُمَّ إِنِّي أَصْبَحْتُ أُشْهِدُكَ، وَأُشْهِدُ حَمَلَةَ عَرْشِكَ، وَمَلَائِكَتَكَ، وَجَمِيعَ خَلْقِكَ، أَنَّكَ أَنْتَ اللَّهُ لَا إِلَٰهَ إِلَّا أَنْتَ وَحْدَكَ لَا شَرِيكَ لَكَ، وَأَنَّ مُحَمَّدًا عَبْدُكَ وَرَسُولُكَ',fr:"Ô Allah, au matin je Te prends à témoin, ainsi que les porteurs de Ton Trône, Tes anges et toute Ta création : Tu es Allah, il n'y a de divinité que Toi, Seul, sans associé, et Muhammad est Ton serviteur et Ton messager."},
 ashp:{id:'ashp',n:4,src:'Prise à témoin · 4 fois',ar:'اللَّهُمَّ إِنِّي أَمْسَيْتُ أُشْهِدُكَ، وَأُشْهِدُ حَمَلَةَ عَرْشِكَ، وَمَلَائِكَتَكَ، وَجَمِيعَ خَلْقِكَ، أَنَّكَ أَنْتَ اللَّهُ لَا إِلَٰهَ إِلَّا أَنْتَ وَحْدَكَ لَا شَرِيكَ لَكَ، وَأَنَّ مُحَمَّدًا عَبْدُكَ وَرَسُولُكَ',fr:"Ô Allah, au soir je Te prends à témoin, ainsi que les porteurs de Ton Trône, Tes anges et toute Ta création : Tu es Allah, il n'y a de divinité que Toi, Seul, sans associé, et Muhammad est Ton serviteur et Ton messager."},
 kal:{id:'kal',n:3,src:'Protection du soir · 3 fois',ar:'أَعُوذُ بِكَلِمَاتِ اللَّهِ التَّامَّاتِ مِنْ شَرِّ مَا خَلَقَ',fr:"Je cherche refuge dans les paroles parfaites d'Allah contre le mal de ce qu'Il a créé."}
};
const ADH={
 am:[AK.kursi,AK.ikh,AK.fal,AK.nas,AK.asb,AK.bikam,AK.ist,AK.ashm,AK.afi,AK.kuf,AK.has,AK.bis,AK.rad,AK.hay,AK.sub,AK.lai,AK.ist2,AK.sal],
 pm:[AK.kursi,AK.ikh,AK.fal,AK.nas,AK.ams,AK.bikap,AK.ist,AK.ashp,AK.afi,AK.kuf,AK.has,AK.bis,AK.rad,AK.hay,AK.kal,AK.sub,AK.lai,AK.ist2,AK.sal]
};
"""
s=s[:i]+adh+s[j:]

# ===== actions
acts=r"""  case 'qtd':UI.qtmin=+D.n;renderSheet();break;
  case 'qtstart':S.qt={start:Date.now(),min:UI.qtmin||20};save();renderSheet();render();break;
  case 'qtcancel':S.qt=null;UI.qpg=null;save();closeSheet();render();break;
  case 'qtfin':if(S.qt){S.qt.fin=Date.now();UI.qpg=null;save();renderSheet()}break;
  case 'qtresume':if(S.qt){delete S.qt.fin;save();renderSheet()}break;
  case 'qpg':{const mx=Math.floor(qtCredit()/MINPP),cur=Math.max(1,Math.min(mx,UI.qpg||mx));UI.qpg=Math.max(1,Math.min(mx,cur+ +D.n));renderSheet();break}
  case 'qtok':{if(!S.qt)break;const cr=qtCredit(),mx=Math.floor(cr/MINPP);if(mx<1)break;const pg=Math.max(1,Math.min(mx,UI.qpg||mx));closeSheet();commit(()=>{day(today(),true).quran={done:true,amt:pg,u:'pages',v:true,min:cr};S.qt=null},{ev,pop:'quran'});UI.qpg=null;buzz();break}
  case 'dxphoto':{const n=parseInt(UI.dxn,10);if(!(n>=1&&n<=100000)){toast('Indique le nombre affiché sur ton compteur.');break}PF={mode:'dhikr',n};$('#pf').click();break}
  case 'login':{const m=(UI.am2||'').trim();if(!/^\S+@\S+\.\S+$/.test(m)){toast('Entre une adresse email valide.');break}S.acct={email:m,on:true};save();render();toast('Compte connecté sur cet appareil ✓');break}
  case 'logout':S.acct={email:'',on:false};save();render();break;
  case 'ttarget':S.tasbih.target"""
rep("  case 'ttarget':S.tasbih.target",acts)
rep("else if(b==='htime')UI.newHabit.time=t.value;","else if(b==='htime')UI.newHabit.time=t.value;else if(b==='dxn')UI.dxn=t.value.replace(/\\D/g,'');else if(b==='acctmail')UI.am2=t.value;")


# remove original toggleQuran
import re as _re
_m=_re.search(r"function toggleQuran\(ev\)\{commit\(\(\)=>\{const d=day\(today\(\),true\);if\(d\.quran\.done\).*\n",s) if False else None
i=s.index("function toggleQuran(ev){commit(()=>{const d=day(today(),true);if(d.quran.done)")
j=s.index("\n",i);s=s[:i]+s[j+1:]

# ===== init: file input + timer tick
rep("applyTheme();UI.cu=true;UI.enter=true;",r"""applyTheme();UI.cu=true;UI.enter=true;
{const pfi=document.createElement('input');pfi.type='file';pfi.accept='image/*';pfi.setAttribute('capture','environment');pfi.id='pf';pfi.style.display='none';document.body.appendChild(pfi);
pfi.addEventListener('change',async()=>{const f=pfi.files&&pfi.files[0];pfi.value='';const job=PF;PF=null;if(!f||!job)return;let img;try{img=await shrink(f)}catch(e){toast('Photo illisible. Réessaie.');return}
 if(job.mode==='prayer'){const{p,k}=job;if(!canOntime(k,p)){toast("Le temps de cette prière est passé : elle compte en retard.");return}commit(()=>{const d=day(k,true);d.salah[p]='ontime';d.proof=d.proof||{};d.proof[p]={t:Date.now(),img};pruneProofs()},{pop:'s'+p});buzz();toast(`${SALN[p]} validée à l'heure · +${XPS.ontime} XP 📷`)}
 else if(job.mode==='dhikr'){commit(()=>{const d=day(today(),true);d.tasbih=(d.tasbih||0)+job.n;S.tasbih.total+=job.n;d.tx=(d.tx||[]).concat({n:job.n,t:Date.now(),img});pruneProofs()});UI.dxn='';render();toast(`${job.n} dhikr ajoutés · photo enregistrée 📷`)}});}
setInterval(()=>{const q=S.qt;if(!SHEET||SHEET.type!=='qt'||!q||q.fin)return;const c=$('#qtc');if(!c)return;const el=Math.floor((Date.now()-q.start)/1000),tot=q.min*60,rem=Math.max(0,tot-el);c.textContent=rem>0?mmss(rem):'Terminé';const b=$('#qtb');if(b)b.style.width=Math.min(100,el/tot*100)+'%'},1000);""")

# ===== demo: mark verified
rep("seedTasks();S.challenges={salah30:{start:addDays(t,-12)}};","for(const kk in S.days){const dd=S.days[kk];if(dd.quran.done)dd.quran.v=true;dd.proof={};SAL.forEach(p=>{if(dd.salah[p]==='ontime')dd.proof[p]={t:0,demo:1}})}\n  seedTasks();S.challenges={salah30:{start:addDays(t,-12)}};")

# ===== Niveau page
rep("const k=today(),xt=xpTot(),L=lvInfo(xt),pts=ptsBal(),xd=xpParts(k),C=2*Math.PI*54;","const k=today(),xt=xpTot(),L=lvInfo(xt),PI=ptsInfo(),pts=PI.avail,xd=xpParts(k),C=2*Math.PI*54;")
rep("""<div class="kpi"><p class="eyebrow">Points disponibles</p><b class="num">${nf(pts)}</b></div>""","""<div class="kpi"><p class="eyebrow">Points disponibles</p><b class="num">${nf(pts)}</b><p class="tiny muted" style="margin-top:4px">${PI.unl?'débloqués':nf(PI.pend)+' en attente'}</p></div>""")
unlock=r"""  <div class="sec-h"><h3>Déblocage des points</h3><span class="tag">${PI.unl?'Débloqués':'Verrouillés'}</span></div>
  <div class="card pad stack" style="gap:14px">
   <div class="chk-r ${PI.logged?'ok':''}"><span class="ci">${ic(PI.logged?'check':'lock')}</span><div class="grow"><b>Compte connecté</b><small>${PI.logged?esc(acct().email):'Connecte-toi pour pouvoir utiliser tes points.'}</small></div></div>
   ${PI.logged?`<button class="btn ghost sm" style="align-self:flex-start" data-act="logout">Se déconnecter</button>`:`<div class="row-flex"><input type="email" data-bind="acctmail" placeholder="ton@email.com" value="${esc(UI.am2||'')}" autocomplete="email" aria-label="Email"><button class="btn" data-act="login">Connexion</button></div><p class="tiny muted" style="margin-top:-6px">Connexion locale pour l'instant : la connexion sécurisée arrive avec la boutique.</p>`}
   <div class="chk-r ${PI.unl&&PI.best>=VERN?'ok':''}"><span class="ci">${ic(PI.best>=VERN?'check':'lock')}</span><div class="grow"><b>${VERN} jours d'affilée avec au moins 1 action vérifiée</b><small>${PI.best>=VERN?'Objectif atteint.':`En cours : ${PI.run} / ${VERN} j`}</small><div class="pb"><i style="width:${Math.min(100,(PI.best>=VERN?VERN:PI.run)/VERN*100)}%"></i></div></div></div>
   <p class="muted small">Action vérifiée = prière à l'heure avec photo du tapis, lecture du Quran au minuteur, adhkar comptés dans l'app, ou dhikr compté avec photo. Tant que les deux conditions ne sont pas remplies, ton XP et ton niveau montent, mais aucun point n'est utilisable. Un jour sans action vérifiée remet le compteur à zéro.</p></div>
"""
rep("""  <div class="sec-h"><h3>XP des 14 derniers jours</h3></div>""",unlock+"""  <div class="sec-h"><h3>XP des 14 derniers jours</h3></div>""")
rep("""[['moon','Prière à l\\'heure',XPS.ontime,'la'],['moon','Prière en retard / qaza',XPS.late+' / '+XPS.qaza,'mi'],['book','Quran',XP_Q,'bu'],['sun','Adhkar matin ou soir',XP_A,'pe'],['check','Habitude',XP_H,'sk'],['list','Tâche (P1 à P4)',XP_T[1]+' → '+XP_T[4],'co'],""","""[['moon','Prière à l\\'heure · photo du tapis',XPS.ontime,'la'],['moon','Prière en retard / qaza · sans points',XPS.late+' / '+XPS.qaza,'mi'],['book','Quran · minuteur + pages',XP_Q,'bu'],['sun','Adhkar matin / soir · compteur app',XP_A,'pe'],['zap','Dhikr · compteur ou photo','1 / 50','la'],['check','Habitude · XP seulement',XP_H,'sk'],['list','Tâche · XP seulement',XP_T[1]+' → '+XP_T[4],'co'],""")
rep("Les tâches comptent jusqu'à ${XP_TCAP} XP par jour. Décocher retire l'XP : rien n'est figé, tout reste juste.","Seules les actions avec preuve (photo, minuteur, compteur) rapportent des points pour la boutique. Les habitudes et tâches déclarées font monter ton niveau, jusqu'à ${XP_TCAP} XP de tâches par jour. Décocher retire l'XP.")
rep("Bientôt, tes points se transformeront en réductions sur des produits physiques. Voici un aperçu de ce qui t'attendra. Tes points s'accumulent déjà.","Bientôt, tes points se transformeront en réductions sur des produits physiques, après ${VERN} jours d'actions vérifiées. Voici un aperçu. Tes points s'accumulent déjà.")

# ===== CSS
css="""
.adh .ar.long{font-size:21px;line-height:2}
.adh .ar{white-space:normal}
.pimg{display:block;width:100%;max-height:180px;object-fit:cover;border-radius:18px;margin:0 0 12px}
.qtc{font-size:64px;font-weight:800;letter-spacing:-.04em;text-align:center;margin:18px 0 12px;font-variant-numeric:tabular-nums}
.bar0{height:8px;border-radius:8px;background:var(--line);overflow:hidden}.bar0 i{display:block;height:100%;background:var(--accent);border-radius:8px;transition:width .9s linear}
.chk-r{display:flex;gap:12px;align-items:flex-start}
.chk-r .ci{flex:none;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--surface2);color:var(--ink3)}
.chk-r.ok .ci{background:var(--accent);color:var(--accentInk)}
.chk-r .ci svg.i{width:16px;height:16px}
.chk-r b{display:block;font-size:14.5px}.chk-r small{display:block;font-size:12.5px;color:var(--ink3);margin-top:2px}
.chk-r .pb{height:6px;border-radius:6px;background:var(--line);margin-top:9px;overflow:hidden}.chk-r .pb i{display:block;height:100%;background:var(--accent);border-radius:6px}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open('app.html','w').write(s);print('ok',len(s))
