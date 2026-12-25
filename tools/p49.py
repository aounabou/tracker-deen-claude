s=open('app.html',encoding='utf-8').read()
i=s.index("function wdgGallery(nx){");j=s.index("\nfunction ",i+10)
new=r'''function wdgGallery(nx){
  const n=nowIn(S.loc.tz),k=n.key,tm=t=>{const m=/^(\d+):(\d+)/.exec(t||'');return m?+m[1]+ +m[2]/60:null};
  const isD=t=>t.rec?!!(t.dd&&t.dd[k]):!!t.done;
  const tk=tasksOn(k).filter(t=>!isD(t)).map(t=>({t,h:tm(t.time)})).sort((a,b)=>(a.h==null)-(b.h==null)||(a.h||0)-(b.h||0));
  const up=tk.filter(x=>x.h!=null&&x.h>=n.h-0.0001),first=up[0]||tk[0],pct=Math.round(score(k)*100);
  const lft=h=>{const d=h-n.h;return d<0?'en cours':'dans '+fmtIn(d)};
  const tt=ptimes(k),L=[['fajr','Fajr','🌅'],['sunrise','Chourouk','🌄'],['dhuhr','Dhuhr','☀️'],['asr','Asr','🌤️'],['maghrib','Maghrib','🌇'],['isha','Isha','🌙']];
  let cur=-1;L.forEach((x,i)=>{if(tt[x[0]]<=n.h)cur=i});
  let hij='';try{hij=new Intl.DateTimeFormat('fr-u-ca-islamic-umalqura',{day:'numeric',month:'long',year:'numeric'}).format(new Date()).replace(/\s*(AH|H)\s*$/i,'')}catch(e){}
  const ico=SALN[nx.p]==='Fajr'?'🌅':SALN[nx.p]==='Dhuhr'?'☀️':SALN[nx.p]==='Asr'?'🌤️':SALN[nx.p]==='Maghrib'?'🌇':'🌙';
  const row=(x,i)=>`<div class="tr ${cur===i?'cu':''}"><span>${x[2]}</span><b>${x[1]}</b><i>${fmtT(tt[x[0]])}</i></div>`;
  const one=first?`<p class="wl1">Prochaine tâche</p><b class="wbig" style="font-size:22px;margin-top:6px;display:block">${first.h!=null?esc(lft(first.h)):'À faire'}</b><p style="font-weight:700;margin:auto 0 0;font-size:15px;line-height:1.25">${esc(first.t.title)}</p><p class="wsub">${first.h!=null?fmtT(first.h):'Sans horaire'}</p>`:`<p class="wl1">Prochaine tâche</p><b class="wbig" style="font-size:22px;margin-top:auto">Tout est fait 🌿</b>`;
  const many=tk.slice(0,3).map(x=>`<div class="wtk"><time>${x.h!=null?fmtT(x.h):'·'}</time><span>${esc(x.t.title)}</span>${x.h!=null?`<em>${esc(lft(x.h))}</em>`:''}</div>`).join('')||`<div class="wtk"><span>Rien à faire pour le moment 🌿</span></div>`;
  return `<div class="wgs">
   <div class="widget lt ctr"><span style="font-size:26px">${ico}</span><b style="font-size:17px">${SALN[nx.p]} dans</b><span class="wpill">${fmtIn(nx.in)}</span><small>${fmtT(nx.t)}</small></div>
   <div class="widget lt"><p class="wl1" style="text-align:center">${esc(S.loc.n)}</p><div class="trs">${L.map(row).join('')}</div></div>
   <div class="widget lt wide"><div class="wtop"><span>${esc(hij)}</span><span>${esc(S.loc.n)}</span></div><div class="ctr" style="padding:2px 0 8px"><span class="wpill">${SALN[nx.p]} dans ${fmtIn(nx.in)}</span></div><div class="wcols">${L.map((x,i)=>`<div class="${cur===i?'cu':''}"><span>${x[2]}</span><small>${x[1]}</small><b>${fmtT(tt[x[0]])}</b></div>`).join('')}</div></div>
   <div class="widget lt wide big2"><div class="wtop"><span>${esc(hij)}</span><span>${esc(S.loc.n)}</span></div><div class="w2c"><div>${L.slice(0,3).map(row).join('')}</div><div>${L.slice(3).map((x,i)=>row(x,i+3)).join('')}</div></div></div>
   <div class="widget lt">${one}</div>
   <div class="widget lt wide"><p class="wl1">À venir aujourd'hui</p><div>${many}</div></div>
   <div class="widget lt ctr"><p class="wl1">Ma journée</p><div class="wring" style="--p:${pct}"><b>${pct}%</b></div></div>
  </div>`;
}'''
s=s[:i]+new+s[j:]
css=r'''
.widget.lt{background:var(--surface);color:var(--ink);border:1px solid var(--line);box-shadow:0 6px 18px -12px rgba(0,0,0,.35)}
.widget.lt .wl1,.widget.lt .wsub,.widget.lt small{color:var(--ink3);opacity:1}
.widget.lt .wbig{color:var(--accent)}
.widget.lt .wtk{border-top-color:var(--line)}.widget.lt .wtk time{color:var(--accent)}.widget.lt .wtk em{color:var(--ink3);opacity:1}
.widget.lt .wring{background:conic-gradient(var(--accent) calc(var(--p)*1%),var(--surface2) 0)}.widget.lt .wring b{background:var(--surface);color:var(--ink)}
.widget.ctr{align-items:center;justify-content:center;text-align:center;gap:7px}
.wpill{background:var(--accent);color:var(--accentInk);padding:6px 14px;border-radius:30px;font-weight:800;font-variant-numeric:tabular-nums;font-size:15px}
.widget .trs{display:flex;flex-direction:column;gap:2px;margin-top:4px}
.widget .tr{display:flex;align-items:center;gap:6px;font-size:11.5px;padding:2px 6px;border-radius:7px}
.widget .tr span{width:16px;font-size:11px}.widget .tr b{flex:1;font-weight:700}.widget .tr i{font-style:normal;font-variant-numeric:tabular-nums}
.widget .tr.cu,.widget .wcols .cu{background:var(--surface2);color:var(--accent)}
.widget .wtop{display:flex;justify-content:space-between;font-size:12px;color:var(--ink3);margin-bottom:6px}
.widget .wcols{display:flex;justify-content:space-between}.widget .wcols>div{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;font-size:10px;padding:5px 0;border-radius:9px;color:var(--ink3)}.widget .wcols span{font-size:15px}.widget .wcols b{font-size:11.5px;font-variant-numeric:tabular-nums}
.widget .w2c{display:grid;grid-template-columns:1fr 1fr;gap:12px}.widget .w2c .tr{font-size:14px;padding:8px}
.widget.lt.lk::after{display:none}
.widget.lt{display:flex;flex-direction:column}
'''
anchor=".widget .wlk{position:absolute!important"
assert s.count(anchor)==1
s=s.replace(anchor,css+anchor)
open('app.html','w',encoding='utf-8').write(s)
