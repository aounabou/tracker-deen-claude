s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:60]);s=s.replace(o,n)
# widget data
rep("function wdgGallery(nx){",r'''function widgetData(){
  const n=nowIn(S.loc.tz),k=n.key,now=Date.now(),pr=[],tk=[];
  for(let d=0;d<3;d++){const kk=d?addDays(k,d):k,t=ptimes(kk);for(const p of SAL){const ms=now+((t[p]-n.h)+24*d)*3600e3;if(ms>now-60000)pr.push({n:SALN[p],t:Math.round(ms)})}}
  const isD=t=>t.rec?!!(t.dd&&t.dd[k]):!!t.done;
  tasksOn(k).filter(t=>!isD(t)).forEach(t=>{const m=/^(\d+):(\d+)/.exec(t.time||'');tk.push({n:String(t.title||'').slice(0,60),t:m?Math.round(now+((+m[1]+ +m[2]/60)-n.h)*3600e3):0})});
  return {v:1,upd:now,pr:pr.slice(0,8),tk:tk.slice(0,6),pct:Math.round(score(k)*100)};
}
function wdgGallery(nx){''')
rep("window.__td={S:()=>S,","window.__td={wd:widgetData,S:()=>S,")
# notif fix
i=s.index("  case 'obnotif':");j=s.index("\n",i)
s=s[:i]+"  case 'obnotif':{S.settings.notif=true;save();const go=()=>obGo(UI.ob.step+1);try{if(window.TDNative&&TDNative.schedule){TDNative.schedule();go();break}if('Notification' in window&&Notification.requestPermission){Notification.requestPermission().then(go).catch(go);break}}catch(e){}go();break}"+s[j:]
open('app.html','w',encoding='utf-8').write(s)
