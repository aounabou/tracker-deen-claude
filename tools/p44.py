s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
rep("pfi.addEventListener('change',async()=>{","""async function verifyPhoto(kind,count,img){
  try{if(!sb||!acct().on)return{err:'compte'};
    const r=await sb.functions.invoke('verify-photo',{body:{kind,count,image:img}});
    if(r.error||!r.data||typeof r.data.ok!=='boolean')return{err:'reseau'};
    return{ok:r.data.ok,reason:String(r.data.reason||'')}}
  catch(e){return{err:'reseau'}}
}
function vfyShow(on){let e=document.getElementById('vfy');if(!on){if(e)e.remove();return}
  if(!e){e=document.createElement('div');e.id='vfy';e.style.cssText='position:fixed;inset:0;z-index:99999;display:grid;place-items:center;background:rgba(5,15,11,.72);color:#F4F7EC;font:600 16px system-ui;text-align:center;padding:24px';document.body.appendChild(e)}
  e.innerHTML='<div><div style="font-size:34px;margin-bottom:10px">🔍</div>Vérification de ta photo…<div style="font-weight:400;opacity:.7;font-size:13px;margin-top:6px">Quelques secondes</div></div>'}
pfi.addEventListener('change',async()=>{""")
rep("catch(e){toast('Photo illisible. Réessaie.');return}\n if(job.mode==='prayer'){const{p,k}=job;",
"""catch(e){toast('Photo illisible. Réessaie.');return}
 if(UI.verifying)return;UI.verifying=true;vfyShow(true);
 const vr=await verifyPhoto(job.mode,job.n,img);UI.verifying=false;vfyShow(false);
 if(!vr.ok){
   if(job.mode==='prayer'){commit(()=>{const d=day(job.k,true);if(!d.salah[job.p])d.salah[job.p]='late'})}
   toast(vr.err?(vr.err==='compte'?'Connecte-toi à ton compte pour valider avec une photo. Ta prière compte « en retard ».':'Vérification impossible (connexion). Ta prière compte « en retard ».'):'Photo refusée : '+esc(vr.reason)+(job.mode==='prayer'?' Elle compte « en retard ».':''));
   if(job.mode==='dhikr'&&vr.err)toast(vr.err==='compte'?'Connecte-toi à ton compte pour valider avec une photo.':'Vérification impossible (connexion). Réessaie.');
   return}
 if(job.mode==='prayer'){const{p,k}=job;""")
open('app.html','w',encoding='utf-8').write(s)
