s=open('app.html').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
# --- achUI : liste lisible avec filtres
i=s.index("function achUI(inTab){");j=s.index("const STG=")
s=s[:i]+r"""const TNAME=['','Bronze','Argent','Or','Turquoise','Améthyste'];
function achUI(){
  _S=stats();const A=ACHL(),got=S.ach||{},cat=UI.ac||'all',st=UI.as||'todo',lim=UI.an||20;
  const prog=a=>got[a.id]?1:Math.min(1,a.v()/a.t);
  let l=A.filter(a=>(cat==='all'||a.cat===cat)&&(st==='done'?!!got[a.id]:!got[a.id]));
  if(st==='done')l.sort((x,y)=>(got[y.id]>got[x.id]?1:got[y.id]<got[x.id]?-1:y.tier-x.tier));else l.sort((x,y)=>prog(y)-prog(x)||x.tier-y.tier);
  const nDone=A.filter(a=>(cat==='all'||a.cat===cat)&&got[a.id]).length,nAll=A.filter(a=>cat==='all'||a.cat===cat).length;
  const row=a=>{const ok=!!got[a.id],v=Math.min(a.t,a.v()),pc=Math.round(prog(a)*100);
    return `<div class="ar ${ok?'on':''}" data-t="${a.tier}"><span class="ai">${ic(ok?a.ic:'lock')}</span><div class="ab"><div class="ah"><b>${esc(a.name)}</b><span class="ax">+${a.xp} XP</span></div><p>${esc(a.d)}</p>${ok?`<small class="adn">${ic('check')} Débloqué le ${got[a.id].split('-').reverse().join('/')} · ${TNAME[a.tier]}</small>`:`<div class="ap"><i style="width:${Math.max(3,pc)}%"></i></div><small class="apn"><span class="num">${nf(v)} / ${nf(a.t)}</span><span>${TNAME[a.tier]}</span></small>`}</div></div>`};
  const chips=[['all','Tous','star']].concat(ACATS.map(c=>[c[0],c[1],c[2]])).map(c=>`<button class="chip ${cat===c[0]?'on':''}" data-act="acat" data-c="${c[0]}">${c[1]}</button>`).join('');
  return `<div class="chips ach-ch">${chips}</div>
  <div class="seg ach-sg" role="tablist"><button class="${st==='todo'?'on':''}" data-act="ast" data-s="todo">À débloquer</button><button class="${st==='done'?'on':''}" data-act="ast" data-s="done">Débloqués <span class="num">${nDone}</span></button></div>
  <p class="tiny muted" style="margin:2px 4px 0">${st==='todo'?'Les plus proches en premier.':'Les plus récents en premier.'} ${nDone} / ${nAll} dans cette catégorie.</p>
  <div class="alist">${l.length?l.slice(0,lim).map(row).join(''):`<div class="card pad" style="text-align:center"><p class="muted">${st==='todo'?'Tout est débloqué ici. Macha\'Allah.':'Rien de débloqué ici pour l\'instant. Chaque petit pas compte.'}</p></div>`}</div>
  ${l.length>lim?`<button class="btn soft block" data-act="amore">Voir ${Math.min(20,l.length-lim)} de plus <span class="muted">(${l.length-lim} restants)</span></button>`:''}
  <p class="tiny muted" style="margin-top:4px">Chaque succès donne de l'XP une seule fois (10 à 250). Cet XP fait monter ton niveau, mais ne donne pas de points pour la boutique : seules les actions vérifiées en donnent.</p>`}
"""+s[j:]
rep("${achUI(true)}`;","${achUI()}`;")
# --- parcours vertical
rep("""const rail=LTITLES.map((t,i)=>{const nx=LTITLES[i+1],st=L.lv>=t[0]&&(!nx||L.lv<nx[0])?'cur':L.lv>=t[0]?'done':'';return `<div class="rn ${st}"><span class="rd">${st==='done'?ic('check'):st==='cur'?'<em></em>':ic('lock')}</span><b>${t[1]}</b><small>Niv. ${t[0]}</small><small class="num">${nf(lvAt(t[0]))} XP</small></div>`}).join('');""","""const rail=LTITLES.map((t,i)=>{const nx=LTITLES[i+1],st=L.lv>=t[0]&&(!nx||L.lv<nx[0])?'cur':L.lv>=t[0]?'done':'';return `<div class="pw ${st}"><span class="pn">${st==='done'?ic('check'):st==='cur'?'<em></em>':ic('lock')}</span><div class="pt"><div class="pth"><b>${t[1]}</b><span class="num">Niveau ${t[0]}</span></div><small>${st==='cur'?`Tu es ici : niveau ${L.lv}, ${nf(xt)} XP`:st==='done'?`Atteint · ${nf(lvAt(t[0]))} XP`:`Encore ${nf(lvAt(t[0])-xt)} XP · ${nf(lvAt(t[0]))} XP au total`}</small>${st==='cur'?`<div class="pbar" style="margin-top:8px"><i style="width:${Math.max(3,L.pct*100)}%"></i></div><small style="margin-top:6px">${nf(L.need)} XP avant le niveau ${L.lv+1}</small>`:''}</div></div>`}).join('');""")
rep('<div class="rail">${rail}</div>','<div class="card pad path">${rail}</div>')
rep('<div class="sec-h"><h3>Ton parcours</h3><span class="tiny">${lvTitle(L.lv)}</span></div>','<div class="sec-h"><h3>Ton parcours</h3><span class="tiny">${LTITLES.filter(x=>L.lv>=x[0]).length} / ${LTITLES.length} titres</span></div>')
# actes
rep("  case 'xpt':","  case 'acat':UI.ac=D.c;UI.an=20;render();break;\n  case 'ast':UI.as=D.s;UI.an=20;render();break;\n  case 'amore':UI.an=(UI.an||20)+20;render();break;\n  case 'xpt':")
css="""
/* ---- Parcours vertical + liste de succès ---- */
.path{padding:14px 16px}
.pw{position:relative;display:flex;gap:14px;padding:0 0 18px}.pw:last-child{padding-bottom:0}
.pw::before{content:"";position:absolute;left:19px;top:40px;bottom:0;width:3px;border-radius:3px;background:var(--line)}.pw:last-child::before{display:none}.pw.done::before{background:var(--accent)}
.pn{position:relative;flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--surface2);color:var(--ink3);border:2px solid var(--line)}
.pw.done .pn{background:var(--accent);color:var(--accentInk);border-color:var(--accent)}
.pw.cur .pn{background:var(--surface);border-color:var(--accent);box-shadow:0 0 0 5px color-mix(in srgb,var(--accent) 22%,transparent)}.pw.cur .pn em{width:14px;height:14px;border-radius:50%;background:var(--accent)}
.pt{flex:1;min-width:0;padding-top:1px}.pth{display:flex;align-items:baseline;justify-content:space-between;gap:10px}
.pth b{font-size:17px;font-weight:800;letter-spacing:-.01em}.pth span{font-size:13px;font-weight:700;color:var(--ink2)}
.pt small{display:block;font-size:13px;line-height:1.35;color:var(--ink2);margin-top:2px}
.pw:not(.done):not(.cur) .pth b,.pw:not(.done):not(.cur) .pth span{color:var(--ink3)}
.pw.cur{background:color-mix(in srgb,var(--accent) 9%,transparent);margin:0 -8px 18px;padding:12px 8px;border-radius:18px}.pw.cur::before{left:27px;top:52px;bottom:-18px}
.ach-ch{margin:2px 0 0;padding-bottom:2px}
.ach-sg button{font-size:14.5px}.ach-sg .num{display:inline-block;margin-left:4px;padding:1px 7px;border-radius:99px;background:rgba(0,0,0,.08);font-size:12px}
.alist{display:flex;flex-direction:column;gap:10px}
.ar{--tc:#B87A44;display:flex;gap:14px;padding:14px;border-radius:22px;background:var(--surface);border:1px solid var(--line);box-shadow:var(--shadow)}
.ar[data-t="2"]{--tc:#8E9AA6}.ar[data-t="3"]{--tc:#D4A63A}.ar[data-t="4"]{--tc:#4FB6A0}.ar[data-t="5"]{--tc:#8E6FE0}
.ar .ai{flex:none;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:var(--surface2);color:var(--ink3);border:2.5px solid color-mix(in srgb,var(--tc) 45%,var(--line))}
.ar.on .ai{background:var(--tc);color:#fff;border-color:var(--tc)}
.ar .ab{flex:1;min-width:0}.ar .ah{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
.ar .ah b{font-size:15.5px;font-weight:800;line-height:1.25}.ar .ax{flex:none;font-size:12.5px;font-weight:800;padding:3px 9px;border-radius:99px;background:var(--surface2);color:var(--ink2)}.ar.on .ax{background:color-mix(in srgb,var(--tc) 20%,transparent);color:var(--ink)}
.ar p{margin:3px 0 0;font-size:13.5px;line-height:1.4;color:var(--ink2)}
.ar .ap{height:7px;border-radius:7px;background:var(--line);overflow:hidden;margin-top:10px}.ar .ap i{display:block;height:100%;border-radius:7px;background:var(--tc)}
.ar .apn{display:flex;justify-content:space-between;margin-top:6px;font-size:12.5px;font-weight:700;color:var(--ink2)}.ar .apn span:last-child{color:var(--ink3);font-weight:600}
.ar .adn{display:flex;align-items:center;gap:6px;margin-top:8px;font-size:12.5px;font-weight:700;color:var(--ink2)}.ar .adn svg.i{width:14px;height:14px;color:var(--tc)}
"""
k=s.index("</style>");s=s[:k]+css+s[k:]
open('app.html','w').write(s)
# + renommage classes ar/ai/ab/ah... → acr/aci/acb/acrh (conflit .ar arabe)
