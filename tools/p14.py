s=open('app_v13.html').read()
def rep(old,new):
    global s
    assert s.count(old)==1,(s.count(old),old[:80]);s=s.replace(old,new)

# SDK
rep("\n<script>\n",'\n<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.min.js"></script>\n<script>\n')
rep("acct:{email:'',on:false},qt:null}}","acct:{email:'',on:false},qt:null,outbox:[],srv:null}}")

# ptsInfo from server
i=s.index("function ptsInfo(){");j=s.index("const ptsBal=")
s=s[:i]+"""function ptsInfo(){const a=acct(),ag=xpAgg(),sv=S.srv;
  if(a.on&&sv)return{logged:true,run:sv.run||0,best:sv.best||0,unl:(sv.best||0)>=VERN,ver:ag.ver,spent:0,pend:Math.max(0,ag.ver-(sv.xp||0)),avail:sv.pts||0,srv:sv};
  return{logged:!!a.on,run:streakP(verDay),best:bestStreak(verDay),unl:false,ver:ag.ver,spent:0,pend:ag.ver,avail:0}}
"""+s[j:]

# Supabase client + outbox
sb=r"""
/* ---------- Serveur (Supabase) ---------- */
const SB_URL='https://yfhbjyejstnlnqeysmbp.supabase.co',SB_KEY='sb_publishable_6euhtLD9wis7Of_p5BIuKA_AWhS6aVz';
let sb=null;try{if(window.supabase)sb=window.supabase.createClient(SB_URL,SB_KEY)}catch(e){sb=null}
let syncing=false;
function dataBlob(u){const p=u.split(','),m=/:(.*?);/.exec(p[0])[1],b=atob(p[1]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return new Blob([a],{type:m})}
function enqueue(kind,subtype,meta,img){S.outbox=S.outbox||[];S.outbox.push({id:Date.now().toString(36)+Math.floor(Math.random()*999),kind,subtype:subtype||null,meta:meta||{},img:img||null});save();setTimeout(syncOutbox,0)}
async function refreshStatus(){if(!sb||!acct().on)return;try{const r=await sb.rpc('my_status');if(!r.error&&r.data){S.srv=r.data;save();const a=document.activeElement;if(!(a&&/INPUT|SELECT/.test(a.tagName)))render()}}catch(e){}}
async function syncOutbox(){
  if(!sb||!acct().on||syncing)return;syncing=true;
  try{
    const g=await sb.auth.getSession(),ses=g.data&&g.data.session;if(!ses)return;const uid=ses.user.id;S.outbox=S.outbox||[];
    for(const it of S.outbox.slice()){
      let path=it.path||null;
      if(it.img&&!path){path=`${uid}/${it.id}.jpg`;const up=await sb.storage.from('proofs').upload(path,dataBlob(it.img),{contentType:'image/jpeg',upsert:true});if(up.error)break;it.path=path;delete it.img;save()}
      const r=await sb.from('actions').insert({user_id:uid,kind:it.kind,subtype:it.subtype,proof_path:path,meta:it.meta||{}});
      if(r.error&&r.error.code!=='23505'&&r.error.code!=='P0001')break;
      if(r.error&&r.error.code==='P0001')toast('Une action a été refusée par le serveur : '+esc(r.error.message));
      S.outbox=S.outbox.filter(x=>x!==it);save();
    }
  }catch(e){}finally{syncing=false}
  await refreshStatus();
}
function sbSession(ses){const a=acct();
  if(ses&&ses.user){if(!a.on||a.email!==ses.user.email){S.acct={email:ses.user.email,on:true};save()}setTimeout(syncOutbox,0)}
  else if(a.on){S.acct={email:'',on:false};S.srv=null;save()}
  const el=document.activeElement;if(!(el&&/INPUT|SELECT/.test(el.tagName)))render()}
async function sbInit(){if(!sb)return;try{const g=await sb.auth.getSession();sbSession(g.data&&g.data.session);sb.auth.onAuthStateChange((ev,ses)=>{if(ev==='TOKEN_REFRESHED')return;setTimeout(()=>sbSession(ses),0)})}catch(e){}}
"""
rep("let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';",sb+"let POP=null,SHEET=null,CARD_CV=null,cardTok=0,toastT=null,lastSig='';")

# hooks
rep("commit(()=>{const d=day(k,true);d.salah[p]='ontime';d.proof=d.proof||{};d.proof[p]={t:Date.now(),img};pruneProofs()},{pop:'s'+p});buzz();","commit(()=>{const d=day(k,true);d.salah[p]='ontime';d.proof=d.proof||{};d.proof[p]={t:Date.now(),img};pruneProofs()},{pop:'s'+p});enqueue('prayer',p,{local_day:k},img);buzz();")
rep("d.tx=(d.tx||[]).concat({n:job.n,t:Date.now(),img});pruneProofs()});UI.dxn='';","d.tx=(d.tx||[]).concat({n:job.n,t:Date.now(),img});pruneProofs()});enqueue('dhikr',null,{count:job.n},img);UI.dxn='';")
rep("commit(()=>{day(today(),true).quran={done:true,amt:pg,u:'pages',v:true,min:cr};S.qt=null},{ev,pop:'quran'});UI.qpg=null;","commit(()=>{day(today(),true).quran={done:true,amt:pg,u:'pages',v:true,min:cr};S.qt=null},{ev,pop:'quran'});enqueue('quran',null,{pages:pg,minutes:cr});UI.qpg=null;")
rep("case 'atap':case 'adone':{const it=ADH[D.w].find(x=>x.id===D.id);let fin=false;","case 'atap':case 'adone':{const it=ADH[D.w].find(x=>x.id===D.id);let fin=false;const was=!!day(k0)[D.w];")
rep("if(fin&&ev)burst(ev.clientX,ev.clientY,10);buzz(10);break}","if(fin&&ev)burst(ev.clientX,ev.clientY,10);if(!was&&day(k0)[D.w])enqueue('adhkar',D.w,{});buzz(10);break}")

# auth acts
i=s.index("  case 'login':");j=s.index("  case 'ttarget':S.tasbih.target")
s=s[:i]+r"""  case 'signup':case 'signin':{const m=(UI.am2||'').trim(),pw=UI.pw||'';if(!sb){toast('Le serveur est injoignable depuis cet écran.');break}if(!/^\S+@\S+\.\S+$/.test(m)){toast('Entre une adresse email valide.');break}if(pw.length<8){toast('Mot de passe : 8 caractères minimum.');break}
    (async()=>{try{if(a==='signup'){const r=await sb.auth.signUp({email:m,password:pw});if(r.error)throw r.error;toast(r.data&&r.data.session?'Compte créé ✓':'Compte créé. Confirme ton email, puis connecte-toi.')}else{const r=await sb.auth.signInWithPassword({email:m,password:pw});if(r.error)throw r.error;toast('Connecté ✓')}UI.pw=''}catch(e){toast(esc(e.message||'Connexion impossible'))}})();break}
  case 'logout':(async()=>{try{if(sb)await sb.auth.signOut()}catch(e){}S.acct={email:'',on:false};S.srv=null;save();render()})();break;
"""+s[j:]
rep("else if(b==='acctmail')UI.am2=t.value;","else if(b==='acctmail')UI.am2=t.value;else if(b==='acctpw')UI.pw=t.value;")

# UI card
rep("""`<div class="row-flex"><input type="email" data-bind="acctmail" placeholder="ton@email.com" value="${esc(UI.am2||'')}" autocomplete="email" aria-label="Email"><button class="btn" data-act="login">Connexion</button></div><p class="tiny muted" style="margin-top:-6px">Connexion locale pour l'instant : la connexion sécurisée arrive avec la boutique.</p>`""","""`<div class="stack" style="gap:8px"><input type="email" data-bind="acctmail" placeholder="ton@email.com" value="${esc(UI.am2||'')}" autocomplete="email" aria-label="Email"><input type="password" data-bind="acctpw" placeholder="Mot de passe (8 caractères min.)" value="${esc(UI.pw||'')}" autocomplete="current-password" aria-label="Mot de passe"><div class="row-flex"><button class="btn grow" data-act="signin">Connexion</button><button class="btn soft grow" data-act="signup">Créer un compte</button></div></div>`""")
rep("""<small>${PI.logged?esc(acct().email):'Connecte-toi pour pouvoir utiliser tes points.'}</small>""","""<small>${PI.logged?esc(acct().email)+(PI.srv?` · ${PI.srv.pending} en attente de relecture${PI.srv.rejected?`, ${PI.srv.rejected} refusée${PI.srv.rejected>1?'s':''}`:''}${(S.outbox||[]).length?`, ${(S.outbox||[]).length} à envoyer`:''}`:''):'Connecte-toi pour que tes actions soient enregistrées et validées sur le serveur.'}</small>""")
rep("""Tant que les deux conditions ne sont pas remplies, ton XP et ton niveau montent, mais aucun point n'est utilisable. Un jour sans action vérifiée remet le compteur à zéro.""","""Chaque action est envoyée au serveur, qui la relit avant de la valider. Tant que les deux conditions ne sont pas remplies, ton XP et ton niveau montent, mais aucun point n'est utilisable. Un jour sans action validée remet le compteur à zéro.""")

# init
rep("setInterval(tick,1000);\n})();","setInterval(tick,1000);\nsbInit();\n})();")
open('app.html','w').write(s);print('ok',len(s))
