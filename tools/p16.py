s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
# delete account button
rep('data-act="logout">Se déconnecter</button>`:','data-act="logout">Se déconnecter</button><button class="btn ghost sm" style="align-self:flex-start;${UI.arm===\'delacct\'?\'background:var(--st-missed);color:#fff;border-color:transparent\':\'\'}" data-act="delacct">${UI.arm===\'delacct\'?\'Confirmer : supprimer mon compte et mes données serveur\':\'Supprimer mon compte\'}</button>`:')
rep("case 'logout':","""case 'delacct':if(UI.arm!=='delacct'){UI.arm='delacct';render();setTimeout(()=>{if(UI.arm==='delacct'){UI.arm=null;render()}},6000);break}
    UI.arm=null;(async()=>{try{const r=await sb.functions.invoke('delete-account');if(r.error)throw r.error;try{await sb.auth.signOut()}catch(e){}S.acct={email:'',on:false};S.srv=null;S.outbox=[];save();render();toast('Compte supprimé. Tes données serveur sont effacées.')}catch(e){toast('Suppression impossible pour le moment. Réessaie, ou écris-nous.')}})();break;
  case 'prem_buy':window.TDNative&&TDNative.buy().then(()=>render());break;
  case 'prem_restore':window.TDNative&&TDNative.restore().then(()=>render());break;
  case 'prem_manage':window.TDNative&&TDNative.manage();break;
  case 'logout':""")
# settings: wording, legal, hide demo on native, premium card
rep("Tes données restent sur cet appareil. Laisse ton email pour être prévenue quand la synchronisation arrivera (pas encore active).","Tes données restent sur cet appareil. Pour la boutique et les points, connecte-toi depuis l'onglet Niveau.")
rep('<button class="btn soft" data-act="demo">Charger des données de démonstration</button>','${IS_NATIVE?\'\':\'<button class="btn soft" data-act="demo">Charger des données de démonstration</button>\'}')
rep("""  <p class="tiny muted" style="text-align:center">Tracker Deen · version de départ</p></div>`;""","""  ${premCard()}
  <div class="card pad stack" style="gap:10px"><b style="font-family:var(--fd);font-size:18px">Légal</b><a class="btn ghost" href="${LEGAL}privacy.html" target="_blank" rel="noopener">Politique de confidentialité</a><a class="btn ghost" href="${LEGAL}terms.html" target="_blank" rel="noopener">Conditions d'utilisation</a><p class="tiny muted">Contact : ${CONTACT}</p></div>
  <p class="tiny muted" style="text-align:center">Tracker Deen · version ${APPV}</p></div>`;""")
rep("function vSettings(){","""const IS_NATIVE=!!(window.Capacitor&&Capacitor.isNativePlatform&&Capacitor.isNativePlatform());
const LEGAL='https://aounabou.github.io/tracker-deen-claude/',CONTACT='contact@tracker-deen.app',APPV='1.0.0';
function premCard(){const N=window.TDNative;if(!N||!N.ready)return '';const on=N.premium;
  return `<div class="card pad stack" style="gap:10px"><b style="font-family:var(--fd);font-size:18px">Tracker Deen Premium</b><p class="muted small">${on?'Abonnement actif. Merci pour ton soutien.':'Soutiens le projet et débloque les options Premium.'}</p>${on?'<button class="btn ghost" data-act="prem_manage">Gérer mon abonnement</button>':'<button class="btn" data-act="prem_buy">Voir les offres</button>'}<button class="btn ghost sm" data-act="prem_restore">Restaurer mes achats</button></div>`}
function vSettings(){""")
rep("sbInit();","window.__td={S:()=>S,today,ptimes,SAL,SALN,fmtT:typeof fmtT==='function'?fmtT:null};window.dispatchEvent(new Event('td-ready'));\nsbInit();")
rep('</body></html>','<script src="native.js"></script>\n</body></html>')
open('app.html','w').write(s)
# (suite appliquée à la main) : __td expose sb ; écouteur td-rerender
