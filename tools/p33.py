p='app.html';s=open(p,encoding='utf8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]);s=s.replace(a,b)
# constants
rep("const MINSEC=120,BSM=","const PACES={deb:{n:'Débutant',s:120,d:'Je lis lentement ou je débute'},mid:{n:'Intermédiaire',s:60,d:'Je lis à un rythme régulier'},pro:{n:'Avancé',s:30,d:'Je lis couramment'}};\nconst paceKey=()=>(S.settings&&PACES[S.settings.pace])?S.settings.pace:'deb',paceSec=()=>PACES[paceKey()].s,paceL=(x)=>{x=x||paceSec();return x>=60?(x/60)+' min':x+' s'};\nconst BSM=")
rep("Math.ceil(q.goal/(MINSEC/60))","Math.ceil(q.goal*60/paceSec())")
rep("Math.max(0,MINSEC-(rs[r.page]||0))","Math.max(0,paceSec()-(rs[r.page]||0))")
rep("if(q.rs[pg]>=MINSEC)pageCounted","if(q.rs[pg]>=paceSec())pageCounted")
# timer credit
rep("function qtCredit(){","function qtSecs(){const q=S.qt;if(!q)return 0;return Math.max(0,Math.min(q.min*60,Math.floor(((q.fin||Date.now())-q.start)/1000)))}\nconst qtMax=()=>Math.floor(qtSecs()/paceSec());\nfunction qtCredit(){")
rep("const cr=qtCredit(),mx=Math.floor(cr/MINPP),pg=","const cr=qtCredit(),mx=qtMax(),pg=")
rep("const mx=Math.floor(qtCredit()/MINPP),cur=","const mx=qtMax(),cur=")
rep("const cr=qtCredit(),mx=Math.floor(cr/MINPP);if(mx<1)break;","const cr=qtCredit(),mx=qtMax();if(mx<1)break;")
# texts
rep("Une page compte pour ${MINPP} min de lecture : en 20 min, tu peux déclarer jusqu'à ${Math.floor(20/MINPP)} pages.","Ton rythme : une page compte pour ${paceL()} de lecture (niveau ${PACES[paceKey()].n.toLowerCase()}). En 20 min, tu peux déclarer jusqu'à ${Math.floor(1200/paceSec())} pages. Tu peux changer ton rythme dans l'onglet Coran.")
rep("Une page compte pour ${MINPP} min de lecture, il t'en faut donc au moins ${MINPP}. Continue à lire, ou annule.","Une page compte pour ${paceL()} de lecture à ton rythme. Continue à lire, ou annule.")
rep("Dans l'app, chaque page compte après ${MINSEC/60} min de lecture. Avec le minuteur, tes pages sont plafonnées à 1 page toutes les ${MINPP} min.</p>","Une page compte après ${paceL()} de lecture, selon ton rythme (dans l'app comme avec le minuteur).</p>\n  <div class=\"card pad stack\" style=\"gap:10px\"><div><p class=\"eyebrow\">Mon rythme de lecture</p><p class=\"muted small\">Choisis ce qui te ressemble. Tu peux le changer à tout moment.</p></div><div class=\"seg\">${Object.keys(PACES).map(x=>`<button class=\"${paceKey()===x?'on':''}\" data-act=\"qpace\" data-p=\"${x}\">${PACES[x].n}</button>`).join('')}</div><p class=\"muted small\">${PACES[paceKey()].d} · ${paceL(PACES[paceKey()].s)} par page.</p></div>")
# actions
rep("  case 'qunit':","  case 'qpace':if(PACES[D.p])commit(()=>{S.settings.pace=D.p});break;\n  case 'obpace':if(PACES[D.p]){UI.ob.pace=D.p;document.querySelectorAll('.onb [data-act=\"obpace\"]').forEach(b=>b.classList.toggle('on',b.dataset.p===D.p));const t=document.getElementById('obpd');if(t)t.textContent=PACES[D.p].d+' · '+paceL(PACES[D.p].s)+' par page.'}break;\n  case 'qunit':")
# onboarding
rep("UI.ob={name:'',city:Math.max(0,CITIES.findIndex(c=>c.n===S.loc.n)),pre:[]};","UI.ob={name:'',city:Math.max(0,CITIES.findIndex(c=>c.n===S.loc.n)),pre:[],pace:'deb'};")
rep("  <button class=\"btn gold big\" data-act=\"obgo\">Commencer</button>","  <div><label class=\"f\">Ton rythme de lecture du Coran</label><div class=\"chips\">${Object.keys(PACES).map(x=>`<button class=\"chip ${x==='deb'?'on':''}\" data-act=\"obpace\" data-p=\"${x}\">${PACES[x].n}</button>`).join('')}</div><p class=\"tiny\" id=\"obpd\" style=\"margin:8px 0 0;opacity:.8\">${PACES.deb.d} · ${paceL(PACES.deb.s)} par page.</p><p class=\"tiny\" style=\"margin:4px 0 0;opacity:.7\">Une page de lecture compte après ce temps. Plus tu lis vite, plus le temps demandé est court.</p></div>\n  <button class=\"btn gold big\" data-act=\"obgo\">Commencer</button>")
rep("S.onboarded=true;S.installDate=today();","S.settings.pace=(UI.ob&&PACES[UI.ob.pace])?UI.ob.pace:'deb';S.onboarded=true;S.installDate=today();")
open(p,'w',encoding='utf8').write(s)
