s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:60]);s=s.replace(o,n)
rep(".widget>*:not(.g){position:relative;z-index:2}",""".widget>*:not(.g){position:relative;z-index:2}
.wgs{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 8px;margin:0 -2px}
.wgs .widget{flex:none;scroll-snap-align:start}
.widget.wide{width:344px;max-width:calc(100vw - 72px)}
.widget .wl1{font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;opacity:.7;margin:0}
.widget .wbig{font-family:var(--fd);font-size:34px;line-height:1;font-weight:800;font-variant-numeric:tabular-nums}
.widget .wsub{font-size:13px;opacity:.8;margin:2px 0 0}
.widget .wring{width:104px;height:104px;border-radius:50%;margin:0 auto;display:grid;place-items:center;background:conic-gradient(#D0F24C calc(var(--p)*1%),rgba(255,255,255,.14) 0)}
.widget .wring b{width:82px;height:82px;border-radius:50%;background:#0A2519;display:grid;place-items:center;font-family:var(--fd);font-size:26px;font-variant-numeric:tabular-nums}
.widget .wtk{display:flex;gap:10px;align-items:baseline;font-size:14px;padding:4px 0;border-top:1px solid rgba(255,255,255,.1)}
.widget .wtk time{font-weight:700;color:#D0F24C;font-variant-numeric:tabular-nums;min-width:44px}
.widget .wtk span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:1}
.widget .wtk em{font-style:normal;opacity:.65;font-size:12px}""")
i=s.index('<div class="widget"><div><p class="tiny" style="opacity:.7;letter-spacing:.1em');j=s.index('</div></div></div>',s.index('class="wlv"',i))+len('</div></div></div>')
# replace from the widget div through its closing (card's closing div kept)
end=s.index('</div></div></div>',s.index('class="wlv"',i))
new='${wdgGallery(nx)}'
s=s[:i]+new+s[end+len('</div></div></div>')-len('</div>'):]
rep("<p class=\"muted small\">Prochaine prière, série et niveau. Sur mobile, ajoute l'app à ton écran d'accueil pour l'avoir sous la main.</p>","<p class=\"muted small\">Aperçu de tes widgets : prochaine prière, prochaines tâches, anneau de la journée. Fais défiler pour les voir. Les vrais widgets d'écran d'accueil arriveront avec l'app iPhone.</p>")
fn=r'''
function wdgGallery(nx){
  const n=nowIn(S.loc.tz),k=n.key,tm=t=>{const m=/^(\d+):(\d+)/.exec(t||'');return m?+m[1]+ +m[2]/60:null};
  const isD=t=>t.rec?!!(t.dd&&t.dd[k]):!!t.done;
  const tk=tasksOn(k).filter(t=>!isD(t)).map(t=>({t,h:tm(t.time)})).sort((a,b)=>(a.h==null)-(b.h==null)||(a.h||0)-(b.h||0));
  const up=tk.filter(x=>x.h!=null&&x.h>=n.h-0.0001),first=up[0]||tk[0],pct=Math.round(score(k)*100);
  const lft=h=>{const d=h-n.h;if(d<0)return 'en cours';return 'dans '+fmtIn(d)};
  const one=first?`<div><p class="wl1">Prochaine tâche</p><b class="wbig" style="font-size:${first.h!=null?30:22}px;margin-top:6px;display:block">${first.h!=null?esc(lft(first.h)):'À faire'}</b></div><div><p style="font-weight:700;margin:0;font-size:15px;line-height:1.25">${esc(first.t.title)}</p><p class="wsub">${first.h!=null?fmtT(first.h):'Sans horaire'}</p></div>`:`<div><p class="wl1">Prochaine tâche</p></div><div><b class="wbig" style="font-size:24px">Tout est fait 🌿</b><p class="wsub">Rien d'autre aujourd'hui</p></div>`;
  const many=tk.slice(0,3).map(x=>`<div class="wtk"><time>${x.h!=null?fmtT(x.h):'·'}</time><span>${esc(x.t.title)}</span>${x.h!=null?`<em>${esc(lft(x.h))}</em>`:''}</div>`).join('')||`<div class="wtk"><span>Rien à faire pour le moment 🌿</span></div>`;
  return `<div class="wgs">
   <div class="widget"><div><p class="wl1">${SALN[nx.p]}</p><b class="wbig" style="margin-top:8px;display:block">${fmtT(nx.t)}</b></div><div><p class="wsub">dans ${fmtIn(nx.in)}</p></div></div>
   <div class="widget">${one}</div>
   <div class="widget wide"><p class="wl1">À venir aujourd'hui</p><div>${many}</div></div>
   <div class="widget"><p class="wl1" style="text-align:center">Ma journée</p><div class="wring" style="--p:${pct}"><b>${pct}%</b></div></div>
  </div>`;
}
'''
rep("function tick(){",fn+"function tick(){")
open('app.html','w',encoding='utf-8').write(s)
