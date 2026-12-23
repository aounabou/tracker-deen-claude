s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
# plans: essai 7 jours mensuel et annuel
rep("{id:'m',n:'Mensuel',p:'4,99 €',per:' /mois',sub:'Sans engagement'}","{id:'m',n:'Mensuel',p:'4,99 €',per:' /mois',sub:'7 jours offerts · sans engagement'}")
rep("{id:'l',n:'À vie',p:'79,99 €',per:'',sub:'Un seul paiement, pour toujours'}","{id:'l',n:'À vie',p:'79,99 €',per:'',sub:'Un seul paiement, pour toujours'}")
rep("function pwCta(id){return id==='y'?'Commencer mes 7 jours offerts':id==='m'?'Débloquer Premium · 4,99 €/mois':'Débloquer à vie · 79,99 €'}","function pwCta(id){return id==='l'?'Débloquer à vie · 79,99 €':'Commencer mes 7 jours offerts'}")
rep("id==='m'?'4,99 € par mois, renouvelé automatiquement. Annulable à tout moment dans les réglages de ton compte App Store.'","id==='m'?'7 jours gratuits, puis 4,99 €/mois, renouvelé automatiquement. Annulable à tout moment dans les réglages de ton compte App Store, au moins 24 h avant la fin de l\\'essai.'")
# gate habits removed
rep("if(!isPrem()&&S.habits.length>=FREE_HABITS){openPrem('habits');break}","")
# onboarding paywall: no free exit
rep("""f=`<div class="obf" style="padding-top:10px"><button class="btn ghost sm" data-act="pwfree" style="align-self:center;border:0;opacity:.8">Continuer avec la version gratuite</button></div>`;""","""f=`<div class="obf" style="padding-top:10px">${pwLegal()}</div>`;""")
rep("Les 3 widgets</b><small>Prière, prochaine tâche, anneau de ta journée.</small>","Les 3 widgets</b><small>Prière, prochaine tâche, anneau de ta journée.</small>")
rep("<b>Habitudes illimitées</b><small>Au lieu de ${FREE_HABITS} en version gratuite.</small>","<b>Habitudes illimitées</b><small>Prières, Coran, adhkar, sport, travail : tout au même endroit.</small>")
# legal block + restore + test button flag
rep("function premBody(){","""const WEB_TEST=true;
function pwLegal(){return `<p class="pwfine"><a href="${LEGAL}terms.html" target="_blank" rel="noopener" style="color:inherit">Conditions d'utilisation</a> · <a href="${LEGAL}privacy.html" target="_blank" rel="noopener" style="color:inherit">Confidentialité</a></p>`}
function premReady(){const N=window.TDNative;return !N||N.ready}
function pwallSync(force){
  const need=!!S.onboarded&&!isPrem()&&premReady()&&!document.querySelector('#onb .onb');
  let e=document.getElementById('pwall');
  if(!need){if(e)e.remove();return}
  if(e&&!force)return;
  if(!e){e=document.createElement('div');e.id='pwall';e.style.cssText='position:fixed;inset:0;z-index:9000;overflow:auto;background:#06150F;color:#F4F7EC;padding:max(22px,env(safe-area-inset-top,0px)) 20px calc(26px + env(safe-area-inset-bottom,0px))';document.body.appendChild(e)}
  UI.plan=UI.plan||'y';
  e.innerHTML=`<div class="onb" style="position:static;background:none;min-height:0"><div class="obb" style="gap:14px;max-width:520px;margin:0 auto;display:flex;flex-direction:column"><p class="pwe">DEEN PREMIUM</p><h2 style="font-size:30px;line-height:1.1;letter-spacing:-.03em;margin:0">Ta constance commence par <em style="font-style:normal;color:#D0F24C">7 jours offerts</em>.</h2><p class="sub" style="opacity:.8;margin:0">Prières à l'heure vérifiées par photo, agenda autour des prières, Coran, adhkar, XP, widgets. Essaie tout sans payer pendant 7 jours, annule quand tu veux.</p>${premBody()}${pwLegal()}</div></div>`}
function premBody(){""")
rep("function render(){const y=window.scrollY,","function render(){try{pwallSync()}catch(e){}const y=window.scrollY,")
rep("if(ch){if(SHEET&&SHEET.type==='prem')renderSheet();","if(ch){try{pwallSync(true)}catch(e){}if(SHEET&&SHEET.type==='prem')renderSheet();")
# test-only web preview line
rep("'<p class=\"pwfine\">Aperçu web : le vrai paiement se fait dans l\\'app iPhone. Ce bouton active l\\'aperçu Premium pour tester.</p>'","(WEB_TEST?'<p class=\"pwfine\">Aperçu web : le vrai paiement se fait dans l\\'app iPhone. Ce bouton active l\\'essai pour tester.</p>':'<p class=\"pwfine\">Le paiement se fait dans l\\'app iPhone.</p>')")
rep("if(window.TDNative){TDNative.buy(UI.plan)","if(!window.TDNative&&!WEB_TEST){toast(\"Le paiement se fait dans l'app iPhone.\");break}if(window.TDNative){TDNative.buy(UI.plan)")
# settings card text
rep("'Habitudes illimitées, les 3 widgets et toutes les nouveautés à venir. À partir de 2,50 € par mois.'","'7 jours offerts, puis à partir de 2,50 € par mois.'")
open('app.html','w',encoding='utf-8').write(s)
