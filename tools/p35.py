p='app.html';s=open(p,encoding='utf8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]);s=s.replace(a,b)
rep("let PF=null;",r"""let PF=null,CAMS=null;
function closeCam(){if(CAMS){CAMS.getTracks().forEach(t=>t.stop());CAMS=null}const c=document.getElementById('cam');if(c)c.remove()}
async function openCam(){
  if(!(navigator.mediaDevices&&navigator.mediaDevices.getUserMedia)){PF=null;toast("L'appareil photo n'est pas disponible ici. Ta prière comptera « en retard ».");return}
  closeCam();
  const w=document.createElement('div');w.id='cam';
  w.innerHTML=`<video playsinline muted autoplay></video><p class="camh">${PF&&PF.mode==='dhikr'?"Cadre l'écran de ton compteur":'Cadre ton tapis de prière'}<small>Photo en direct, la galerie n'est pas acceptée</small></p><div class="camb"><button class="btn ghost" data-act="camx">Annuler</button><button class="camshot" data-act="camshot" aria-label="Prendre la photo"></button><span></span></div>`;
  document.body.appendChild(w);
  try{CAMS=await navigator.mediaDevices.getUserMedia({video:{facingMode:{ideal:'environment'},width:{ideal:1280}},audio:false});const v=w.querySelector('video');v.srcObject=CAMS;await v.play().catch(()=>{})}
  catch(e){closeCam();PF=null;toast("Autorise l'appareil photo pour valider avec une photo en direct.")}
}""")
rep("""PF={mode:'prayer',p,k};$('#pf').click();toast("📷 Photo de ton tapis de prière pour valider « à l'heure ». Sans photo : en retard.");return}""","""PF={mode:'prayer',p,k};openCam();return}""")
rep("PF={mode:'dhikr',n};$('#pf').click();break}","PF={mode:'dhikr',n};openCam();break}")
rep("  case 'qpace':","""  case 'camx':closeCam();PF=null;break;
  case 'camshot':{const v=document.querySelector('#cam video');if(!v||!v.videoWidth)break;const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;c.getContext('2d').drawImage(v,0,0);c.toBlob(b=>{closeCam();if(!b){PF=null;return}const f=new File([b],'live.jpg',{type:'image/jpeg'});const dt=new DataTransfer();dt.items.add(f);const pfi=$('#pf');pfi.files=dt.files;pfi.dispatchEvent(new Event('change'))},'image/jpeg',.9);break}
  case 'qpace':""")
rep(".tls{background:none;",""".cam0{display:none}
#cam{position:fixed;inset:0;z-index:130;background:#000;display:flex;flex-direction:column}
#cam video{flex:1;min-height:0;width:100%;object-fit:cover;background:#000}
#cam .camh{position:absolute;top:calc(env(safe-area-inset-top,0px) + 16px);left:16px;right:16px;margin:0;color:#fff;font-weight:700;font-size:16px;text-align:center;text-shadow:0 1px 6px rgba(0,0,0,.6)}
#cam .camh small{display:block;font-weight:500;font-size:12px;opacity:.85;margin-top:4px}
#cam .camb{position:absolute;left:0;right:0;bottom:0;padding:18px 24px calc(env(safe-area-inset-bottom,0px) + 22px);display:grid;grid-template-columns:1fr auto 1fr;align-items:center;background:linear-gradient(transparent,rgba(0,0,0,.55))}
#cam .camb .btn{justify-self:start;color:#fff;border-color:rgba(255,255,255,.5)}
.camshot{width:72px;height:72px;border-radius:50%;border:4px solid #fff;background:rgba(255,255,255,.25);box-shadow:inset 0 0 0 5px #fff;cursor:pointer}
.tls{background:none;""")
open(p,'w',encoding='utf8').write(s)
