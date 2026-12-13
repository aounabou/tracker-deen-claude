s=open('app.html').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80]); s=s.replace(a,b)
# récupérer le bloc compte existant (inchangé) depuis l'ancien vXp
i=s.index("function vXp(){");j=s.index("const VIEWS=")
old=s[i:j]
a0=old.index('   <div class="chk-r ${PI.logged?\'ok\':\'\'}">');a1=old.index('  <p class="muted small">Action vérifiée')
acct_html=old[a0:a1]
note_end=old.index('</p></div>',a1)+len('</p></div>')
note_html=old[a1:note_end-len('</div>')]
# --- nouveau vXp
new=r"""const XTABS=[['up','Progrès'],['ach','Succès'],['shop','Boutique']];
function vXp(){
  const k=today(),xt=xpTot(),L=lvInfo(xt),PI=ptsInfo(),pts=PI.avail,xd=xpParts(k),C=2*Math.PI*54,tab=UI.xpt||'up';
  const dayN=diffDays(S.installDate,k)+1,phase=dayN<=21?'Démarrage':dayN<=66?'Ancrage':'Maîtrise',nextT=LTITLES.find(x=>x[0]>L.lv);
  const days=[13,12,11,10,9,8,7,6,5,4,3,2,1,0].map(i=>addDays(k,-i)),vals=days.map(xpDayV),mx=Math.max(60,...vals),avg14=Math.round(vals.reduce((a,b)=>a+b,0)/14);
  const bars=days.map((kk,i)=>`<div class="wk-c ${i===13?'today':''}"><div class="wk-t" title="${vals[i]} XP"><i style="height:${vals[i]?Math.max(8,vals[i]/mx*100):0}%"></i></div><span>${parseK(kk)[2]}</span></div>`).join('');
  const earn=[['moon','Prière à l\'heure · photo du tapis',XPS.ontime,'la'],['moon','Prière en retard / qaza · sans points',XPS.late+' / '+XPS.qaza,'mi'],['book','Quran · minuteur + pages',XP_Q,'bu'],['sun','Adhkar matin / soir · compteur app',XP_A,'pe'],['zap','Dhikr · compteur ou photo','1 / 50','la'],['check','Habitude · XP seulement',XP_H,'sk'],['list','Tâche · XP seulement',XP_T[1]+' → '+XP_T[4],'co'],['star','5 prières à l\'heure',XP_ALL5,'la'],['star','Succès débloqué (une fois)','10 → 250','sk'],['flame','Journée complète',XP_FULL,'pe']]
   .map(e=>`<div class="erow"><span class="bub t-${e[3]}">${ic(e[0])}</span><b>${e[1]}</b><span class="tag num">+${e[2]}</span></div>`).join('');
  const cur=TIERS.filter(t=>L.lv>=t[0]).pop(),nxt=TIERS.find(t=>L.lv<t[0]);
  const tiers=TIERS.map(t=>`<div class="tier ${L.lv>=t[0]?'on':''}"><b>${t[1]}</b><span class="num">Niv. ${t[0]}</span><em>−${t[2]} %</em></div>`).join('');
  const avgV=days.reduce((a,kk)=>a+xpParts(kk).ver,0)/14;
  const shop=SHOP.map(p=>{const pc=Math.min(100,pts/p[3]*100);return `<div class="prod"><span class="pe">${p[0]}</span><div class="grow"><b>${p[1]}</b><small>${p[2]}${avgV>0?` · ≈ ${Math.ceil(p[3]/avgV)} j à ton rythme`:''}</small><div class="pb"><i style="width:${pc}%"></i></div></div><div class="pr"><b class="num">${nf(p[3])} pts</b><small>−${p[4]} %</small></div></div>`}).join('');
  const hist=(S.spent||[]).slice().reverse().slice(0,8).map(x=>`<div class="erow"><b>${esc(x.label)}</b><span class="tag num">−${nf(x.pts)}</span></div>`).join('');
  const rail=LTITLES.map((t,i)=>{const nx=LTITLES[i+1],st=L.lv>=t[0]&&(!nx||L.lv<nx[0])?'cur':L.lv>=t[0]?'done':'';return `<div class="rn ${st}"><span class="rd">${st==='done'?ic('check'):st==='cur'?'<em></em>':ic('lock')}</span><b>${t[1]}</b><small>Niv. ${t[0]}</small><small class="num">${nf(lvAt(t[0]))} XP</small></div>`}).join('');
  const seg=`<div class="seg" role="tablist">${XTABS.map(t=>`<button class="${tab===t[0]?'on':''}" data-act="xpt" data-t="${t[0]}" role="tab">${t[1]}</button>`).join('')}</div>`;
  let body='';
  if(tab==='up'){
    body=`<section class="hero xh"><div class="xh-top"><span class="xh-chip">Jour ${dayN}</span><span class="xh-chip alt">${phase}</span></div>
      <div class="hero-main"><div class="rb"><svg viewBox="0 0 128 128" aria-hidden="true"><circle class="t" cx="64" cy="64" r="54"/><circle class="f" cx="64" cy="64" r="54" stroke-dasharray="${C}" stroke-dashoffset="${C*(1-Math.max(.02,L.pct))}"/></svg><div class="c"><b class="num">${L.lv}</b><span>NIVEAU</span></div></div>
      <div class="xh-txt"><p class="xh-t">${lvTitle(L.lv)}</p><p class="xh-xp num">${nf(xt)}<small> XP</small></p><p class="xh-s">${nextT?`Prochain titre : ${nextT[1]}, niveau ${nextT[0]}`:'Titre maximal atteint'}</p></div></div>
      <div class="xh-bar"><i style="width:${Math.max(2,L.pct*100)}%"></i></div><div class="xh-bl"><span>Niv. ${L.lv}</span><span class="num">${nf(L.cur)} / ${nf(L.span)} XP</span><span>Niv. ${L.lv+1}</span></div></section>
    <div class="xs card"><div><small>Aujourd'hui</small><b class="num">+${nf(xd.tot)}</b><em>XP</em></div><div><small>Série</small><b class="num">${streakFor('all')}</b><em>jours · record ${bestStreak(predFor('all'))}</em></div><div><small>Points</small><b class="num">${nf(pts)}</b><em>${PI.unl?'disponibles':'verrouillés'}</em></div></div>
    <div class="sec-h"><h3>Ton parcours</h3><span class="tiny">${lvTitle(L.lv)}</span></div><div class="rail">${rail}</div>
    <div class="sec-h"><h3>XP des 14 derniers jours</h3><span class="tiny num">moy. ${avg14} / jour</span></div><div class="card wk"><div class="wk-bars xp14">${bars}</div></div>
    ${ancrageUI()}
    <details class="card pad xe"><summary><b>Comment gagner de l'XP</b><span class="tag">10 sources</span></summary><div style="margin-top:8px">${earn}<p class="tiny muted" style="margin-top:10px">1 XP vérifié = 1 point. Seules les actions avec preuve (photo, minuteur, compteur) rapportent des points pour la boutique. Les habitudes et tâches déclarées font monter ton niveau, jusqu'à ${XP_TCAP} XP de tâches par jour. Décocher retire l'XP.</p></div></details>`;
  }else if(tab==='ach'){
    const A=ACHL(),got=S.ach||{},un=A.filter(a=>got[a.id]),pc=un.length/A.length,C2=2*Math.PI*30,tn=[1,2,3,4,5].map(t=>[t,A.filter(a=>a.tier===t&&got[a.id]).length,A.filter(a=>a.tier===t).length]),xa=un.reduce((a,x)=>a+x.xp,0);
    const TN=['','Bronze','Argent','Or','Turquoise','Améthyste'];
    body=`<section class="card pad xa"><div class="xa-r"><svg viewBox="0 0 72 72" aria-hidden="true"><circle cx="36" cy="36" r="30" class="t"/><circle cx="36" cy="36" r="30" class="f" stroke-dasharray="${C2}" stroke-dashoffset="${C2*(1-pc)}"/></svg><b class="num">${Math.round(pc*100)}<small>%</small></b></div>
      <div class="grow"><p class="xa-n num">${un.length} <small>/ ${A.length} succès</small></p><p class="tiny muted">+${nf(xa)} XP gagnés grâce à eux</p><div class="xa-t">${tn.map(t=>`<span class="bdg-t" data-t="${t[0]}" title="${TN[t[0]]}"><i></i>${t[1]}<small>/${t[2]}</small></span>`).join('')}</div></div></section>
      ${achUI(true)}`;
  }else{
    const run=Math.min(VERN,PI.unl?VERN:PI.run);
    body=`<section class="card pad pc"><div class="pc-top"><div><small>Points disponibles</small><b class="num">${nf(pts)}</b></div><span class="tag ${PI.unl?'ok':''}">${PI.unl?'Débloqués':'Verrouillés'}</span></div>
      <div class="dots" aria-label="${run} jours sur ${VERN}">${Array.from({length:VERN},(_,i)=>`<i class="${i<run?'on':''}"></i>`).join('')}</div>
      <p class="tiny muted" style="margin-top:8px">${PI.unl?'30 jours validés. Tes points sont utilisables.':`${run} / ${VERN} jours d'actions vérifiées${PI.logged?'':' · connexion requise'}. ${nf(PI.pend)} points en attente.`}</p></section>
    <div class="sec-h"><h3>Débloquer mes points</h3></div>
    <div class="card pad stack" style="gap:14px">
"""+acct_html+"""
"""+note_html.replace('<p class="muted small">','<p class="muted small">')+"""</div>
    <div class="sec-h"><h3>Avantages par niveau</h3></div><div class="card pad"><div class="tiers">${tiers}</div><p class="muted small" style="margin-top:12px">${cur?`Palier actuel : <b>${cur[1]}</b> (−${cur[2]} %).`:'Premier palier au niveau 5.'} ${nxt?`Prochain : ${nxt[1]} au niveau ${nxt[0]}, encore ${nf(lvAt(nxt[0])-xt)} XP.`:'Palier maximum atteint.'}</p></div>
    <div class="sec-h"><h3>Catalogue</h3><span class="tag">Aperçu · bientôt</span></div>
    <div class="card pad stack" style="gap:6px"><p class="muted small">Bientôt, tes points se transformeront en réductions sur des produits physiques, après ${VERN} jours d'actions vérifiées. Tes points s'accumulent déjà.</p>${shop}</div>
    <div class="sec-h"><h3>Historique des points</h3></div><div class="card pad">${hist||'<p class="muted small">Rien de dépensé pour l\\'instant. Tous tes points sont disponibles.</p>'}</div>`;
  }
  return `${header('Niveau','Ta progression, tes points, tes succès')}<div class="stack">${seg}${body}</div>`;
}
"""
s=s[:i]+new+s[j:]
# achUI(head) : sans en-tête quand utilisé dans l'onglet
rep("function achUI(){","function achUI(inTab){")
rep("""  return `<div class="sec-h"><h3>Succès</h3><span class="tiny num">${un.length} / ${A.length}</span></div>
  ${last.length?""","""  return `${inTab?'':`<div class="sec-h"><h3>Succès</h3><span class="tiny num">${un.length} / ${A.length}</span></div>`}
  ${last.length?""")
# acte onglet + rail centré après rendu
rep("  case 'sub':UI.sub=D.sub;","  case 'xpt':UI.xpt=D.t;render();window.scrollTo(0,0);break;\n  case 'sub':UI.sub=D.sub;")
rep("if(v==='read'&&!UI.mfail)mushafFit(rd().page)}","if(v==='read'&&!UI.mfail)mushafFit(rd().page);if(v==='xp'){const c=document.querySelector('.rn.cur');if(c&&c.parentElement)c.parentElement.scrollLeft=Math.max(0,c.offsetLeft-c.parentElement.clientWidth/2+c.offsetWidth/2)}}")
# CSS
css="""
/* ---- Niveau (refonte) ---- */
.xh{padding:16px 18px 16px}
.xh-top{display:flex;gap:8px;margin-bottom:12px}
.xh-chip{font-size:12px;font-weight:800;padding:5px 11px;border-radius:99px;background:rgba(255,255,255,.14);color:#F4F7EC}.xh-chip.alt{background:rgba(208,242,76,.2);color:#E4F7A0}
.xh-txt{flex:1;min-width:0}.xh-t{font-size:14px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#E4F7A0}
.xh-xp{font-size:38px;font-weight:800;letter-spacing:-.04em;line-height:1.05;margin-top:2px}.xh-xp small{font-size:15px;font-weight:700;opacity:.7;letter-spacing:0}
.xh-s{font-size:12.5px;opacity:.78;margin-top:6px;line-height:1.3}
.xh-bar{height:8px;border-radius:9px;background:rgba(255,255,255,.14);overflow:hidden;margin-top:16px}.xh-bar i{display:block;height:100%;border-radius:9px;background:var(--lime);box-shadow:0 0 10px rgba(208,242,76,.55)}
.xh-bl{display:flex;justify-content:space-between;font-size:11.5px;font-weight:700;opacity:.75;margin-top:7px}
.xs{display:grid;grid-template-columns:repeat(3,1fr);padding:6px}.xs>div{padding:12px 8px;text-align:center;display:flex;flex-direction:column;gap:2px}.xs>div+div{border-left:1px solid var(--line)}
.xs small{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--ink3)}.xs b{font-size:28px;font-weight:800;letter-spacing:-.04em;line-height:1.1}.xs em{font-style:normal;font-size:11.5px;color:var(--ink3);font-weight:600}
.rail{display:flex;gap:0;overflow-x:auto;padding:6px 2px 12px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch;scrollbar-width:none}.rail::-webkit-scrollbar{display:none}
.rn{position:relative;flex:none;width:92px;display:flex;flex-direction:column;align-items:center;gap:2px;text-align:center;scroll-snap-align:center;padding-top:2px}
.rn::before{content:"";position:absolute;top:19px;left:-50%;width:100%;height:3px;background:var(--line);z-index:0}.rn:first-child::before{display:none}.rn.done::before,.rn.cur::before{background:var(--accent)}
.rn .rd{position:relative;z-index:1;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--surface2);color:var(--ink3);border:2px solid var(--line);margin-bottom:6px}
.rn.done .rd{background:var(--accent);color:var(--accentInk);border-color:var(--accent)}
.rn.cur .rd{background:var(--surface);border-color:var(--accent);box-shadow:0 0 0 5px color-mix(in srgb,var(--accent) 22%,transparent)}.rn.cur .rd em{width:14px;height:14px;border-radius:50%;background:var(--accent)}
.rn b{font-size:13px}.rn small{font-size:11px;color:var(--ink3);font-weight:600}.rn:not(.done):not(.cur){opacity:.6}
.xe summary{display:flex;align-items:center;justify-content:space-between;gap:10px;cursor:pointer;list-style:none}.xe summary::-webkit-details-marker{display:none}.xe summary b{font-size:16px}
.xa{display:flex;align-items:center;gap:16px}.xa-r{position:relative;width:76px;height:76px;flex:none}.xa-r svg{width:100%;height:100%;transform:rotate(-90deg)}.xa-r circle{fill:none;stroke-width:7}.xa-r .t{stroke:var(--line)}.xa-r .f{stroke:var(--accent);stroke-linecap:round}
.xa-r b{position:absolute;inset:0;display:grid;place-items:center;font-size:20px;font-weight:800}.xa-r b small{font-size:11px;margin-left:1px;align-self:center}
.xa-n{font-size:26px;font-weight:800;letter-spacing:-.03em;line-height:1.1}.xa-n small{font-size:13px;font-weight:700;color:var(--ink3);letter-spacing:0}
.xa-t{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}.bdg-t{--tc:#B87A44;display:inline-flex;align-items:center;gap:5px;font-size:12.5px;font-weight:800;padding:4px 9px;border-radius:99px;background:var(--surface2)}.bdg-t i{width:10px;height:10px;border-radius:50%;background:var(--tc)}.bdg-t small{font-weight:600;color:var(--ink3);font-size:11px;margin-left:-3px}
.bdg-t[data-t="2"]{--tc:#8E9AA6}.bdg-t[data-t="3"]{--tc:#D4A63A}.bdg-t[data-t="4"]{--tc:#4FB6A0}.bdg-t[data-t="5"]{--tc:#8E6FE0}
.pc-top{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:14px}.pc-top small{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--ink3)}.pc-top b{display:block;font-size:44px;font-weight:800;letter-spacing:-.04em;line-height:1.05}
.tag.ok{background:var(--accent);color:var(--accentInk)}
.dots{display:grid;grid-template-columns:repeat(15,1fr);gap:5px}.dots i{aspect-ratio:1;border-radius:50%;background:var(--surface2);border:1.5px solid var(--line)}.dots i.on{background:var(--accent);border-color:var(--accent)}
"""
rep("/* ---- Niveau","/* ---- Niveau",0) if False else None
k=s.index("</style>");s=s[:k]+css+s[k:]
open('app.html','w').write(s)
# + input password style, .card .pb (manuel)
# + xa-r flex (manuel)
