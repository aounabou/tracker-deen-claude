s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
rep("function obHTML(){","""const OBHINT={4:'Choisis au moins une réponse pour continuer.',5:'Choisis au moins une réponse pour continuer.',6:'Choisis ton rythme pour continuer.',8:'Indique ton prénom et choisis ta ville pour continuer.',9:'Choisis au moins une habitude pour continuer.'};
function obOk(n){const o=UI.ob;if(n===4)return o.q.mot.length>0;if(n===5)return o.q.obs.length>0;if(n===6)return !!PACES[o.pace];if(n===8)return o.name.trim().length>0&&!!(o.sel||o.geo);if(n===9)return o.pre.length>0;return true}
function obRefresh(){if(!UI.ob)return;const ok=obOk(UI.ob.step),b=document.querySelector('#onb .obf [data-act=obnext]'),h=$('#obhint');if(b)b.disabled=!ok;if(h)h.style.visibility=ok?'hidden':'visible'}
function obHTML(){""")
# top bar
a=s.index("  const top=`<div class=\"obt\">");b=s.index("\n",a)
s=s[:a]+"""  const top=`<div class="obt"><button class="bk" data-act="obprev" ${n<1?'disabled':''} aria-label="Retour"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button><div class="bar"><i style="width:${Math.round(n/(OBN-1)*100)}%"></i></div><span class="skp" aria-hidden="true"></span></div>`;"""+s[b:]
rep("const cta=(t,a='obnext')=>`<div class=\"obf\"><button class=\"btn gold big\" data-act=\"${a}\">${t}</button></div>`;","const ok=obOk(n),cta=(t,a='obnext')=>`<div class=\"obf\"><button class=\"btn gold big\" data-act=\"${a}\" ${ok?'':'disabled'}>${t}</button>${OBHINT[n]?`<p class=\"pwfine\" id=\"obhint\" style=\"visibility:${ok?'hidden':'visible'}\">${OBHINT[n]}</p>`:''}</div>`;")
# CSS
rep(".onb .obt .bk{width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:none;color:#F4F7EC;font-size:18px;cursor:pointer;flex:none}",
".onb .obt .bk{width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:rgba(255,255,255,.06);color:#F4F7EC;cursor:pointer;flex:none;display:grid;place-items:center;padding:0;transition:background .2s,transform .15s}.onb .obt .bk:active{transform:scale(.92);background:rgba(255,255,255,.14)}.onb .btn[disabled]{opacity:.32;box-shadow:none;cursor:not-allowed}")
rep(".onb .obt .skp{background:none;border:0;color:rgba(244,247,236,.6);font-size:14px;cursor:pointer;min-width:52px;text-align:right}",".onb .obt .skp{width:44px;flex:none}")
# guard
rep("  case 'obnext':obGo(UI.ob.step+1);break;","  case 'obnext':if(!obOk(UI.ob.step)){toast(OBHINT[UI.ob.step]||'');buzz(20);break}obGo(UI.ob.step+1);break;")
rep("document.addEventListener('click',e=>{const t=e.target.closest('[data-act]');if(!t||t.disabled)return;act(t.dataset.act,t,e)});","document.addEventListener('click',e=>{const t=e.target.closest('[data-act]');if(!t||t.disabled)return;act(t.dataset.act,t,e);if(UI.ob&&document.querySelector('#onb .onb'))obRefresh()});")
rep("b==='obname')UI.ob.name=t.value;else if(b==='obq')obSearch(t.value);","b==='obname'){UI.ob.name=t.value;obRefresh()}else if(b==='obq')obSearch(t.value);")
rep("if(n){UI.ob.sel=null;obSel()}});break;","if(n){UI.ob.sel=null;UI.ob.geo=true;obSel();obRefresh()}});break;")
rep("UI.ob.sel=c;UI.ob.res=[];","UI.ob.sel=c;UI.ob.geo=false;UI.ob.res=[];")
rep("  case 'obclear':UI.ob.sel=null;obSel();break;","  case 'obclear':UI.ob.sel=null;UI.ob.geo=false;obSel();break;")
rep("case 'obreplay':UI.view='home';showOnb();UI.ob.name=S.name||'';","case 'obreplay':UI.view='home';showOnb();UI.ob.name=S.name||'';UI.ob.sel={n:S.loc.n,la:S.loc.la,lo:S.loc.lo,tz:S.loc.tz,cc:S.loc.cc,sub:''};")
# name field value prefilled already via value=; ok
open('app.html','w',encoding='utf-8').write(s)
