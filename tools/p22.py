s=open('app.html').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
rep("const LTITLES=[[1,'Graine'],[3,'Pousse'],[6,'Jeune plant'],[10,'Rameau'],[15,'Arbre'],[20,'Palmier'],[30,'Olivier'],[40,'Jardin'],[50,'Noor']];",
"const LTITLES=[[1,'Niyya','L\\'intention'],[3,'Khatwa','Le premier pas'],[6,'Himma','L\\'élan'],[10,'Sabr','La patience'],[15,'Istiqama','La constance'],[20,'Khushu','Le recueillement'],[30,'Shukr','La gratitude'],[40,'Taqwa','La conscience d\\'Allah'],[50,'Ihsan','L\\'excellence']];\nconst lvMean=l=>{let t=LTITLES[0][2];LTITLES.forEach(x=>{if(l>=x[0])t=x[2]});return t};")
# niveau-up
i=s.index("function levelUp(lv)");j=s.index("\n",i)
f=s[i:j]
assert "<h3>${lvTitle(lv)}</h3>" in f
s=s[:i]+f.replace("<h3>${lvTitle(lv)}</h3>","<h3>${lvTitle(lv)}</h3><p style=\"margin:-6px 0 8px;opacity:.8\">${lvMean(lv)}</p>")+s[j:]
# hero niveau
rep('<p class="xh-t">${lvTitle(L.lv)}</p>','<p class="xh-t">${lvTitle(L.lv)}</p><p class="xh-m">${lvMean(L.lv)}</p>')
rep("`Prochain titre : ${nextT[1]}, niveau ${nextT[0]}`","`Prochain : ${nextT[1]} (${nextT[2].toLowerCase()}), niveau ${nextT[0]}`")
# parcours : sens sous le nom
rep('<div class="pth"><b>${t[1]}</b><span class="num">Niveau ${t[0]}</span></div>','<div class="pth"><b>${t[1]} <em class="pm">${t[2]}</em></b><span class="num">Niveau ${t[0]}</span></div>')
k=s.index("</style>");s=s[:k]+".xh-m{font-size:13px;opacity:.85;margin-top:1px}.pth b .pm{display:block;font-style:normal;font-weight:600;font-size:13px;color:var(--ink2);margin-top:1px}.pw:not(.done):not(.cur) .pm{color:var(--ink3)}\n"+s[k:]
open('app.html','w').write(s)
