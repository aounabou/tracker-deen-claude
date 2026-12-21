s=open('app.html',encoding='utf-8').read()
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:70]);s=s.replace(o,n)
# ---------- CSS ----------
css=r'''
.onb.wl{background:#050F0B}
.onb.wl .glow{position:absolute;inset:-20% -30% auto;height:75%;background:radial-gradient(closest-side,rgba(208,242,76,.20),rgba(208,242,76,0) 70%);filter:blur(6px);animation:wglow 9s ease-in-out infinite alternate}
.onb.wl .star{position:absolute;left:50%;top:22%;width:min(120vw,520px);aspect-ratio:1;transform:translate(-50%,-50%);opacity:.5;animation:wspin 90s linear infinite}
@keyframes wglow{from{transform:translateY(0) scale(1)}to{transform:translateY(8%) scale(1.15)}}
@keyframes wspin{to{transform:translate(-50%,-50%) rotate(360deg)}}
.onb .obf{position:sticky;bottom:0;margin-top:auto;padding-top:22px;background:linear-gradient(to top,#06150F 65%,rgba(6,21,15,0))}
.onb .och button{transition:transform .15s,background .2s,border-color .2s}
.onb .och button:active{transform:scale(.98)}
.onb .och button.on::after{content:"✓";margin-left:auto;font-weight:800}
.onb .btn.gold.big{box-shadow:0 10px 30px -10px rgba(208,242,76,.55);min-height:56px;font-size:17px}
.onb .btn.gold.big:active{transform:scale(.985)}
@media (prefers-reduced-motion:no-preference){.onb .obb>*{animation:obin .55s cubic-bezier(.2,.8,.2,1) both}.onb .obb>*:nth-child(2){animation-delay:.07s}.onb .obb>*:nth-child(3){animation-delay:.14s}.onb .obb>*:nth-child(4){animation-delay:.21s}.onb .obb>*:nth-child(5){animation-delay:.28s}}
.pwe{font-size:11px;letter-spacing:.14em;font-weight:800;color:var(--lime);margin:0}
.onb .pwlist,.pwlist{display:flex;flex-direction:column;gap:10px;margin:0;padding:0;list-style:none}
.pwlist li{display:grid;grid-template-columns:30px 1fr;gap:10px;font-size:14.5px;line-height:1.35}
.pwlist li>span{font-size:22px;line-height:1}
.pwlist li small{display:block;opacity:.72;font-size:13px}
.pw-plans{display:flex;flex-direction:column;gap:9px}
.pw-plan{position:relative;display:flex;align-items:center;gap:12px;text-align:left;padding:14px 16px;border-radius:18px;border:1.5px solid var(--line);background:var(--surface);color:var(--ink);cursor:pointer;min-height:64px;font:inherit}
.pw-plan>span{flex:1}.pw-plan b{display:block;font-size:16px}.pw-plan small{display:block;opacity:.7;font-size:12.5px;font-weight:400}
.pw-plan strong{font-size:18px;text-align:right;font-variant-numeric:tabular-nums}.pw-plan strong small{font-size:11.5px}
.pw-plan i{position:absolute;top:-9px;right:14px;font-style:normal;font-size:10.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;background:var(--lime);color:#121A06;padding:3px 9px;border-radius:20px}
.pw-plan.on{border-color:var(--lime);background:rgba(208,242,76,.12);box-shadow:0 0 0 3px rgba(208,242,76,.18)}
.onb .pw-plan{color:#F4F7EC;border-color:rgba(255,255,255,.2)}
.pwfine{font-size:11.5px;opacity:.6;text-align:center;margin:0;line-height:1.4}
.pwh{border-radius:24px;padding:20px 18px;background:linear-gradient(160deg,#0F4733,#06160F);color:#F4F7EC;margin-bottom:14px;display:flex;flex-direction:column;gap:8px}
.pwh h2{font-size:26px;line-height:1.12;letter-spacing:-.03em;margin:0}
.pwh p{margin:0}
.pwh .sub{opacity:.78;font-size:14.5px;line-height:1.45}
.widget.lk{cursor:pointer}.widget.lk>*:not(.wlk){opacity:.38;filter:blur(1.5px)}
.widget .wlk{position:absolute!important;inset:auto 12px 12px auto;z-index:3;background:#D0F24C;color:#121A06;font-size:11px;font-weight:800;padding:5px 10px;border-radius:20px}
'''
rep(".widget>*:not(.g){position:relative;z-index:2}",".widget>*:not(.g){position:relative;z-index:2}"+css)

# ---------- premium logic ----------
prem=r'''
const PLANS=[{id:'y',n:'Annuel',p:'29,99 €',per:' /an',sub:'2,50 €/mois · 7 jours offerts',tag:'Le plus choisi'},{id:'m',n:'Mensuel',p:'4,99 €',per:' /mois',sub:'Sans engagement'},{id:'l',n:'À vie',p:'79,99 €',per:'',sub:'Un seul paiement, pour toujours'}];
const FREE_HABITS=5;
const isPrem=()=>{const N=window.TDNative;return !!(N?N.premium:S.settings.premPreview)};
function openPrem(why){UI.plan=UI.plan||'y';openSheet({type:'prem',why:why||''})}
function pwCta(id){return id==='y'?'Commencer mes 7 jours offerts':id==='m'?'Débloquer Premium · 4,99 €/mois':'Débloquer à vie · 79,99 €'}
function pwFine(id){return id==='y'?'7 jours gratuits, puis 29,99 €/an. Annulable à tout moment dans les réglages de ton compte App Store, au moins 24 h avant la fin de l\'essai.':id==='m'?'4,99 € par mois, renouvelé automatiquement. Annulable à tout moment dans les réglages de ton compte App Store.':'Paiement unique de 79,99 €, sans abonnement.'}
function premBody(){const id=UI.plan||'y';
  return `<div class="pw-plans">${PLANS.map(p=>`<button class="pw-plan ${id===p.id?'on':''}" data-act="plan" data-id="${p.id}">${p.tag?`<i>${p.tag}</i>`:''}<span><b>${p.n}</b><small>${p.sub}</small></span><strong>${p.p}<small>${p.per}</small></strong></button>`).join('')}</div>
  <button class="btn gold big block" id="pwcta" data-act="prem_buy" style="width:100%">${pwCta(id)}</button><p class="pwfine" id="pwfine">${pwFine(id)}</p>
  ${window.TDNative?'<button class="btn ghost sm" data-act="prem_restore" style="align-self:center">Restaurer mes achats</button>':'<p class="pwfine">Aperçu web : le vrai paiement se fait dans l\'app iPhone. Ce bouton active l\'aperçu Premium pour tester.</p>'}`}
function premSheet(){const w=SHEET.why;
  const T={habits:['Tu as une vraie routine. Ne la limite pas.','Tu as déjà '+FREE_HABITS+' habitudes. Avec Premium, tu en suis autant que ta vie en demande.'],widgets:['Garde ta journée sous les yeux.','Tes tâches et ton anneau du jour, directement sur ton écran d\'accueil.']}[w]||['Ce que tu construis chaque jour mérite d\'être protégé.','Deen Premium, pour rester constant quand la vie accélère.'];
  return `<div class="pwh"><p class="pwe">DEEN PREMIUM</p><h2>${T[0]}</h2><p class="sub">${T[1]}</p></div>
  <ul class="pwlist" style="margin-bottom:16px"><li><span>♾️</span><div><b>Habitudes illimitées</b><small>Au lieu de ${FREE_HABITS} en version gratuite.</small></div></li><li><span>📱</span><div><b>Les 3 widgets</b><small>Prière, prochaine tâche, anneau de ta journée.</small></div></li><li><span>🌙</span><div><b>Tout ce qui arrive ensuite</b><small>Chaque nouveauté Premium est incluse.</small></div></li><li><span>💚</span><div><b>Un projet indépendant, soutenu par toi</b><small>Pas de publicité, jamais.</small></div></li></ul>
  <div class="stack" style="gap:10px">${premBody()}<button class="btn ghost" data-act="sheetclose">Plus tard</button></div>`}
function wdgGallery(nx){'''
rep("function wdgGallery(nx){",prem)
rep("  else if(SHEET.type==='qt')h=qtSheet();","  else if(SHEET.type==='prem')h=premSheet();\n  else if(SHEET.type==='qt')h=qtSheet();")

# ---------- settings card ----------
i=s.index("function premCard(){");j=s.index("function vSettings(){")
s=s[:i]+r'''function premCard(){const on=isPrem(),N=window.TDNative;
  return `<div class="card pad stack" style="gap:10px"><b style="font-family:var(--fd);font-size:18px">Deen Premium</b><p class="muted small">${on?'Premium actif. Merci, ça compte vraiment pour la suite du projet.':'Habitudes illimitées, les 3 widgets et toutes les nouveautés à venir. À partir de 2,50 € par mois.'}</p>${on?(N?'<button class="btn ghost" data-act="prem_manage">Gérer mon abonnement</button>':'<button class="btn ghost" data-act="prem_off">Désactiver l\'aperçu Premium</button>'):'<button class="btn" data-act="prem_open">Découvrir Premium</button>'}${N?'<button class="btn ghost sm" data-act="prem_restore">Restaurer mes achats</button>':''}</div>`}
'''+s[j:]
# ---------- actions ----------
rep("  case 'prem_buy':window.TDNative&&TDNative.buy().then(()=>render());break;",r'''  case 'prem_open':openPrem(D.why);break;
  case 'prem_off':S.settings.premPreview=false;save();render();break;
  case 'plan':{UI.plan=D.id;buzz(8);document.querySelectorAll('.pw-plan').forEach(b=>b.classList.toggle('on',b.dataset.id===D.id));document.querySelectorAll('#pwcta').forEach(b=>b.textContent=pwCta(D.id));document.querySelectorAll('#pwfine').forEach(b=>b.textContent=pwFine(D.id));break}
  case 'prem_buy':{const fin=()=>{if(UI.ob&&UI.ob.step===13&&!S.onboarded){act('obgo',el,ev)}else{if(SHEET)closeSheet();render();toast('Bienvenue dans Deen Premium 🌙')}};
    if(window.TDNative){TDNative.buy().then(()=>{if(isPrem())fin();else render()})}else{S.settings.premPreview=true;save();fin()}break}
  case 'pwfree':act('obgo',el,ev);break;''')
rep("if(S.habits.length>=MAXH){toast(`${MAXH} habitudes au maximum.`);break}","if(S.habits.length>=MAXH){toast(`${MAXH} habitudes au maximum.`);break}if(!isPrem()&&S.habits.length>=FREE_HABITS){openPrem('habits');break}")
# buzz in ob selections
rep("case 'obq':{const a=UI.ob.q[D.k]","case 'obq':{buzz(8);const a=UI.ob.q[D.k]")
# widgets lock
rep('<div class="widget"><p class="wl1" style="text-align:center">Ma journée</p>','<div class="widget ${lk}" ${lka}><p class="wl1" style="text-align:center">Ma journée</p>')
rep('<div class="widget">${one}</div>','<div class="widget ${lk}" ${lka}>${one}</div>')
rep('<div class="widget wide"><p class="wl1">À venir aujourd\'hui</p>','<div class="widget wide ${lk}" ${lka}><p class="wl1">À venir aujourd\'hui</p>')
rep("  return `<div class=\"wgs\">\n","  const pm=isPrem(),lk=pm?'':'lk',lka=pm?'':'data-act=\"prem_open\" data-why=\"widgets\"';\n  return `<div class=\"wgs\">\n")
# the lock badge: append after content via CSS ::after
s=s.replace(".widget .wlk{position:absolute!important",".widget.lk::after{content:\"🔒 Premium\";position:absolute;right:12px;bottom:12px;z-index:3;background:#D0F24C;color:#121A06;font-size:11px;font-weight:800;padding:5px 10px;border-radius:20px}\n.widget .wlk{position:absolute!important")
# widget data flag
rep("pct:Math.round(score(k)*100)};","pct:Math.round(score(k)*100),prem:isPrem()};")

# ---------- onboarding ----------
rep("const OBN=13;","const OBN=14;")
# welcome
a=s.index("  else b=`<p class=\"bsm\">بِسْمِ اللَّهِ</p><h1>Deen</h1>");b=s.index("\n",s.index("Tes données restent sur ton appareil</p></div>`;",a))
s=s[:a]+r'''  else if(n===13)b=`<p class="pwe">AVANT DE COMMENCER</p><h2>Ne laisse pas une année de plus <em>filer</em>.</h2><p class="sub">Les journées se ressemblent, le temps passe vite, et un jour on se demande où sont passées toutes ces prières qu'on comptait faire « bientôt ». Ta constance d'aujourd'hui, c'est celle que tu auras demain.</p><ul class="pwlist"><li><span>🌫️</span><div>Une prière manquée, puis une autre, et le rythme s'effondre.<small>Deen te rattrape avant, avec tes rappels et ta série.</small></div></li><li><span>📖</span><div>Le Coran repoussé à « plus tard », année après année.<small>Une page par jour, mesurée et visible. À toi.</small></div></li><li><span>⏳</span><div>Le temps n'attend personne, ni toi, ni ceux que tu aimes.<small>Fais de la prière le centre de ta journée, pas ce qui reste d'elle.</small></div></li></ul>${premBody()}`,f=`<div class="obf" style="padding-top:10px"><button class="btn ghost sm" data-act="pwfree" style="align-self:center;border:0;opacity:.8">Continuer avec la version gratuite</button></div>`;
  else b=`<p class="bsm">بِسْمِ اللَّهِ</p><h1>Deen</h1><p class="serif">Prie à l'heure. Lis chaque jour. Deviens constant, un geste après l'autre.</p>`,f=`<div class="obf"><button class="btn gold big" data-act="obnext">Commencer</button><p class="eyebrow" style="text-align:center;color:rgba(255,248,230,.5)">Tes données restent sur ton appareil</p></div>`;'''+s[b:]
# niyya CTA -> next
rep("f=cta('Je commence 🌙','obgo')","f=cta('Continuer 🌙')")
# welcome wrapper
rep("""if(n===0)return `<div class="onb st"><div class="bgsvg">${gardenSVG({uid:'ob',par:'xMidYMax slice',phase:'dawn',still:false})}</div><div class="in" style="justify-content:flex-end">${b}${f}</div></div>`;""",
"""if(n===0)return `<div class="onb st wl"><div class="glow"></div><svg class="star" viewBox="-100 -100 200 200" aria-hidden="true"><g fill="none" stroke="#D0F24C" stroke-opacity=".35" stroke-width=".6"><rect x="-55" y="-55" width="110" height="110"/><rect x="-55" y="-55" width="110" height="110" transform="rotate(45)"/><circle r="62"/><circle r="80" stroke-opacity=".18"/><rect x="-38" y="-38" width="76" height="76" transform="rotate(22.5)" stroke-opacity=".2"/><rect x="-38" y="-38" width="76" height="76" transform="rotate(67.5)" stroke-opacity=".2"/></g></svg><div class="in" style="justify-content:flex-end">${b}${f}</div></div>`;""")
# progress bar to treat step 13 skip: none. final
open('app.html','w',encoding='utf-8').write(s)
