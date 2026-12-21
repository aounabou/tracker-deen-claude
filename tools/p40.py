s=open('app.html',encoding='utf-8').read()
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
rep("const FREE_HABITS=5;",r'''const FREE_HABITS=5;
let OFFER=null,OFFER_T=0;
async function offerLoad(force){
  if(!force&&Date.now()-OFFER_T<60000)return;OFFER_T=Date.now();
  try{const r=await fetch(SB_URL+'/functions/v1/offer-status',{headers:{apikey:SB_KEY}});if(!r.ok)throw 0;const j=await r.json();if(typeof j.left!=='number')throw 0;
    const ch=!OFFER||OFFER.left!==j.left;OFFER=j;
    if(ch){if(SHEET&&SHEET.type==='prem')renderSheet();else if(UI.ob&&UI.ob.step===13&&!S.onboarded)obGo(13)}}
  catch(e){/* pas de réseau ou compteur indisponible : l'offre à vie reste cachée, jamais de faux chiffre */}
}
function planList(){
  const l=PLANS.find(p=>p.id==='l'),out=PLANS.filter(p=>p.id!=='l');
  if(OFFER&&OFFER.total>0){const left=OFFER.left,gone=left<=0;
    out.push(Object.assign({},l,gone?{gone:true,tag:'Épuisé',sub:'Les '+OFFER.total+' places sont parties. Prochain drop bientôt.'}:{tag:'Édition limitée',sub:'Plus que '+left+' place'+(left>1?'s':'')+' sur '+OFFER.total,bar:Math.round((OFFER.total-left)/OFFER.total*100)}))}
  return out}''')
rep("function openPrem(why){UI.plan=UI.plan||'y';openSheet({type:'prem',why:why||''})}","function openPrem(why){UI.plan=UI.plan||'y';openSheet({type:'prem',why:why||''});offerLoad(true)}")
rep("function premBody(){const id=UI.plan||'y';\n  return `<div class=\"pw-plans\">${PLANS.map(p=>`<button class=\"pw-plan ${id===p.id?'on':''}\" data-act=\"plan\" data-id=\"${p.id}\">${p.tag?`<i>${p.tag}</i>`:''}<span><b>${p.n}</b><small>${p.sub}</small></span><strong>${p.p}<small>${p.per}</small></strong></button>`).join('')}</div>",
"function premBody(){let id=UI.plan||'y';const pl=planList();if(!pl.find(p=>p.id===id&&!p.gone))id=UI.plan='y';\n  return `<div class=\"pw-plans\">${pl.map(p=>p.gone?`<div class=\"pw-plan gone\" aria-disabled=\"true\"><i>${p.tag}</i><span><b>${p.n}</b><small>${p.sub}</small></span><strong>${p.p}</strong></div>`:`<button class=\"pw-plan ${id===p.id?'on':''}\" data-act=\"plan\" data-id=\"${p.id}\">${p.tag?`<i>${p.tag}</i>`:''}<span><b>${p.n}</b><small>${p.sub}</small>${p.bar!=null?`<em class=\"pwbar\"><u style=\"width:${p.bar}%\"></u></em>`:''}</span><strong>${p.p}<small>${p.per}</small></strong></button>`).join('')}</div>")
rep(".pwfine{font-size:11.5px",".pw-plan.gone{opacity:.5;filter:grayscale(1);cursor:default}.pw-plan.gone i{background:#8a8f8c;color:#fff}.pw-plan.gone strong{text-decoration:line-through}\n.pwbar{display:block;height:5px;border-radius:5px;background:rgba(127,127,127,.25);margin-top:7px;overflow:hidden}.pwbar u{display:block;height:100%;background:var(--lime);border-radius:5px;text-decoration:none}\n.pwfine{font-size:11.5px")
rep("function obGo(n){","function obGo(n){if(n===13)offerLoad();")
rep("if(!S.onboarded)showOnb();","if(!S.onboarded)showOnb();offerLoad();")
open('app.html','w',encoding='utf-8').write(s)
