s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70])
    s=s.replace(a,b)

# 1) grille horaire
grid='''const GHP=60;
function vGrid(k){
  const isT=k===today(),n=nowIn(S.loc.tz),nowM=Math.round(n.h*60),items=dayItems(k);
  const mn=items.length?Math.min(...items.map(i=>i.start)):360,mx=items.length?Math.max(...items.map(i=>i.start+i.dur)):1320;
  const H0=Math.max(0,Math.floor(Math.min(mn,360,isT?nowM:1e9)/60)),H1=Math.min(24,Math.max(Math.ceil(Math.max(mx,1320,isT?nowM+30:0)/60),H0+8)),tot=(H1-H0)*GHP;
  const Y=m=>(m-H0*60)/60*GHP;
  let hl='';for(let h=H0;h<=H1;h++)hl+=`<div class="gl" style="top:${(h-H0)*GHP}px"><span>${h<24?pad(h)+':00':''}</span></div>`;
  const pr=items.filter(i=>i.kind==='prayer'),tk=items.filter(i=>i.kind!=='prayer');
  // colonnes pour les tâches qui se chevauchent
  const cols=[];let cl=[],clEnd=0;
  tk.forEach(it=>{if(cl.length&&it.start>=clEnd){cols.push(cl);cl=[];clEnd=0}cl.push(it);clEnd=Math.max(clEnd,it.start+it.dur)});if(cl.length)cols.push(cl);
  let blocks='';
  pr.forEach(it=>{const p=it.p,tn=HT[p],h=Math.max(26,it.dur/60*GHP-2);
    blocks+=`<button class="gb pr ${it.done?'done':''}" style="top:${Y(it.start)}px;height:${h}px;--pbg:var(--${tn}-bg);--pfg:var(--${tn}-fg)" data-act="shk" data-p="${p}" data-k="${k}"><b>${it.done?'✓ ':''}${SALN[p]}<span class="kufi">${ARN[p]}</span><em class="num">${fmtT(it.start/60)}</em></b></button>`});
  cols.forEach(g=>{const lanes=[];g.forEach(it=>{let l=lanes.findIndex(e=>e<=it.start);if(l<0){l=lanes.length;lanes.push(0)}lanes[l]=it.start+it.dur;it._l=l});
    const nl=lanes.length;
    g.forEach(it=>{const x=it.t,c=catOf(x.proj),tone=TONE[x.proj]||'la',h=Math.max(30,it.dur/60*GHP-2),w=100/nl,end=it.start+it.dur;
      blocks+=`<button class="gb tk ${it.done?'done':''} pr${x.prio}" style="top:${Y(it.start)}px;height:${h}px;left:calc(${it._l*w}% + ${it._l?2:0}px);width:calc(${w}% - ${nl>1?3:0}px);--pbg:var(--${tone}-bg);--pfg:var(--${tone}-fg)" data-act="edittask" data-id="${x.id}"><b><span class="te">${c.e}</span>${esc(x.title)}</b>${h>=46?`<small class="num">${minT(it.start)}–${minT(end)}${x.rec?' · ↻':''}</small>`:''}</button>`})});
  const now=isT?`<div class="gnow" style="top:${Y(nowM)}px"><span class="num">${minT(nowM)}</span><i></i></div>`:'';
  return `<div class="gr"><div class="gin" style="height:${tot}px" data-act="gridadd" data-k="${k}" data-h0="${H0}">${hl}${blocks}${now}</div></div>`;
}
'''
rep('function vTimeline(k){',grid+'function vTimeline(k){')

# 2) dayBody : sans carte résumé, sans doublon habitudes
i=s.index("  const sum=`<div class=\"card pad row-flex between\">")
j=s.index("\n",i)
s=s[:i]+s[j+1:]
rep('''  return `${sum}<div><div class="sec-h" style="margin-top:6px"><h3>Programme</h3><span class="tiny">${esc(S.loc.n)}</span></div>${vTimeline(k)}</div>
  ${un?`<div><div class="sec-h" style="margin-top:6px"><h3>Sans horaire</h3></div><div class="list">${un}</div></div>`:''}
  ${(ib||hb)?`<div><div class="sec-h" style="margin-top:6px"><h3>Habitudes & ibadah</h3></div><div class="list">${ib}${hb}</div></div>`:''}`;''',
'''  return `${vGrid(k)}
  ${un?`<div><div class="sec-h" style="margin-top:6px"><h3>Sans horaire</h3><span class="tiny muted">${T.filter(x=>!x.time&&!tDone(x,k)).length} à planifier</span></div><div class="list">${un}</div></div>`:''}`;''')

# 3) action: toucher un créneau vide
rep("  case 'newtask':","  case 'gridadd':{const r=el.getBoundingClientRect(),m=Math.round(((ev.clientY-r.top)/GHP*60)/15)*15+(+D.h0)*60,mm=Math.max(0,Math.min(23*60+45,m));UI.arm=null;UI.nt=newT(D.k,minT(mm));openSheet({type:'task'});break}\n  case 'newtask':")

css='''
/* v28 : Agenda en grille horaire */
.gr{background:var(--card);border:1px solid var(--line);border-radius:24px;padding:14px 12px 14px 0;overflow:hidden}
.gin{position:relative;margin-left:52px;touch-action:manipulation}
.gl{position:absolute;left:-52px;right:0;height:0;border-top:1px solid var(--line);pointer-events:none}
.gl span{position:absolute;left:0;top:-8px;width:44px;text-align:right;font-size:11px;font-weight:600;color:var(--ink3);font-variant-numeric:tabular-nums;background:var(--card);padding-right:2px;line-height:16px}
.gb{position:absolute;left:0;right:0;text-align:left;border-radius:10px;padding:4px 8px;overflow:hidden;background:var(--pbg);color:var(--ink);border-left:3px solid var(--pfg);display:block;min-width:0}
.gb b{display:flex;align-items:baseline;gap:6px;font-size:13.5px;font-weight:700;line-height:1.25;letter-spacing:-.005em;min-width:0}
.gb small{display:block;font-size:11.5px;color:var(--ink2);margin-top:1px;font-weight:500}
.gb .te{font-size:13px;flex:none}
.gb.pr{z-index:1;background:color-mix(in srgb,var(--pbg) 55%,transparent);border-left-color:color-mix(in srgb,var(--pfg) 70%,transparent);padding:3px 8px;display:flex;align-items:center}
.gb.pr b{width:100%;font-size:12.5px;font-weight:700;color:var(--ink2)}
.gb.pr b .kufi{font-size:13px;font-weight:500;color:var(--ink3)}
.gb.pr b em{margin-left:auto;font-style:normal;font-size:11.5px;font-weight:600;color:var(--ink3)}
.gb.tk{z-index:2;box-shadow:0 1px 2px rgba(0,0,0,.08)}
.gb.tk b{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.gb.done{opacity:.5}.gb.done b{text-decoration:line-through;text-decoration-color:var(--ink3)}
.gb:active{filter:brightness(.97)}
.gnow{position:absolute;left:-52px;right:0;height:0;z-index:3;pointer-events:none}
.gnow i{position:absolute;left:0;right:0;top:-1px;height:2px;background:var(--lime);border-radius:2px}
.gnow span{position:absolute;left:0;top:-9px;width:44px;text-align:right;font-size:11px;font-weight:800;color:var(--accent);background:var(--card);line-height:18px;padding-right:2px;z-index:1}
:root:not([data-theme="light"]) .gnow span{color:var(--lime)}
@media (prefers-color-scheme:light){:root:not([data-theme="dark"]) .gnow span{color:var(--accent)}}
'''
rep('/* Tuiles pastel */',css+'\n/* Tuiles pastel */')
open('app.html','w').write(s)
s=open('app.html').read().replace('var(--card)','var(--surface)');open('app.html','w').write(s)

s=open('app.html').read().replace('.gb .te{font-size:13px;flex:none}','.gb .te{font-size:13px;margin-right:5px}');open('app.html','w').write(s)
