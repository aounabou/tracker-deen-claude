import re
s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
# hero compact
i=s.index('  const hero=`<section class="hero">')
j=s.index("const bento=`")
new='''  const hasOpen=S.habits.some(h=>habActive(h,k)&&!d.habits[h.id]);
  const hero=`<section class="hero hc"><div class="hc-row"><button class="rb" data-act="go" data-v="xp" aria-label="Voir mon niveau"><svg viewBox="0 0 128 128" aria-hidden="true"><circle class="t" cx="64" cy="64" r="54"/><circle class="f" cx="64" cy="64" r="54" stroke-dasharray="${C}" stroke-dashoffset="${UI.cu&&!reduce?C:offL}" data-off="${offL}"/></svg><span class="c"><b class="num">${L.lv}</b></span></button>
  <div class="hc-t"><p class="hc-l">Niveau ${L.lv} · ${lvTitle(L.lv)}</p><div class="hc-bar"><i style="width:${Math.max(3,Math.round(L.pct*100))}%"></i></div><p class="hc-s num">${nf(L.need)} XP pour le niveau ${L.lv+1}</p></div>${hasOpen?`<button class="hc-ck" data-act="checkall" aria-label="Cocher mes habitudes">${ic('check')}</button>`:''}</div>
  <button class="np" data-act="go" data-v="track" data-sub="salah"><span class="kufi">${ARN[nx.p]}</span><span><b>${SALN[nx.p]}</b><small id="nxc">dans ${fmtIn(nx.in)}</small></span><span class="tm num">${fmtT(nx.t)}</span></button></section>`;
  '''
s=s[:i]+new+s[j:]
# bento compact: drop icons
s=re.sub(r'<span class="ib">\$\{ic\([^<]*?\)\}</span>(<b class="num">)',r'\1',s[s.index('const bento=`'):s.index('const plan=hourPlan')]) .join(['',''])  if False else s
b0=s.index('const bento=`');b1=s.index('const plan=hourPlan')
blk=s[b0:b1]
blk=re.sub(r'<span class="ib">.*?</span>(?=<b class="num">)','',blk)
s=s[:b0]+blk+s[b1:]
css='''
/* v25 : Jour allégé */
.hero.hc{border-radius:24px;padding:12px 14px;box-shadow:0 14px 30px -22px rgba(8,50,34,.7)}
.hero.hc::after{width:90px;height:90px;right:-18px;top:-18px}
.hc-row{display:flex;align-items:center;gap:12px}
.hero.hc .rb{width:46px;height:46px;flex:none;padding:0}
.hero.hc .rb circle{stroke-width:14}
.hero.hc .rb .c b{font-size:17px;letter-spacing:-.03em}
.hc-t{flex:1;min-width:0}
.hc-l{font-size:14px;font-weight:800;letter-spacing:-.01em;line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hc-bar{height:5px;border-radius:9px;background:rgba(255,255,255,.16);margin:6px 0 4px;overflow:hidden}
.hc-bar i{display:block;height:100%;border-radius:9px;background:var(--lime)}
.hc-s{font-size:11.5px;opacity:.75;font-weight:600}
.hc-ck{flex:none;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--lime);color:#121A06}
.hc-ck svg.i{width:19px;height:19px;stroke-width:2.6}
.hero.hc .np{margin-top:10px;padding:7px 12px;border-radius:16px;gap:10px}
.hero.hc .np .kufi{font-size:20px;min-width:40px}
.hero.hc .np b{font-size:14px}.hero.hc .np small{font-size:11px}
.hero.hc .np .tm{font-size:16px}
.bento{gap:6px;margin-top:8px}
.bento .tile{flex-direction:column;align-items:center;gap:2px;padding:8px 4px 7px;border-radius:16px;text-align:center}
.bento .tile b{font-size:16px}.bento .tile b small{font-size:10px}
.bento .tile span.l{font-size:10px;font-weight:700;letter-spacing:.01em}
'''
rep('/* Tuiles pastel */',css+'\n/* Tuiles pastel */')
open('app.html','w').write(s)
