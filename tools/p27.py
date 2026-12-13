s=open('app.html').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60])
    s=s.replace(a,b)
# remove np from hero
i=s.index('  <button class="np" data-act="go" data-v="track" data-sub="salah">')
j=s.index('</section>`;',i)
s=s[:i]+s[j:]
# add separate prayer card after hero
rep("const bento=`<div class=\"bento\">",
"""const ni=SAL.indexOf(nx.p),aft=ni<SAL.length-1?{p:SAL[ni+1],t:ptimes(nx.day)[SAL[ni+1]]}:{p:SAL[0],t:ptimes(addDays(nx.day,1))[SAL[0]]};
  const prayers=`<div class="pn2"><button class="pc now" data-act="go" data-v="track" data-sub="salah"><small>Prochaine · <span id="nxc">dans ${fmtIn(nx.in)}</span></small><b>${SALN[nx.p]}<span class="kufi">${ARN[nx.p]}</span></b><em class="num">${fmtT(nx.t)}</em></button><button class="pc" data-act="go" data-v="track" data-sub="salah"><small>Ensuite</small><b>${SALN[aft.p]}<span class="kufi">${ARN[aft.p]}</span></b><em class="num">${fmtT(aft.t)}</em></button></div>`;
  const bento=`<div class="bento">""")
rep("return `${greet}${hero}${bento}","return `${greet}${hero}${prayers}${bento}")
css='''
/* v27 : prières séparées du niveau */
.pn2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
.pn2 .pc{display:flex;flex-direction:column;gap:3px;align-items:flex-start;padding:11px 14px 12px;border-radius:20px;background:var(--card);border:1px solid var(--line);text-align:left;min-width:0;transition:transform .15s}
.pn2 .pc:active{transform:scale(.98)}
.pn2 .pc.now{background:var(--accent);color:var(--accentInk);border-color:transparent}
.pn2 .pc small{font-size:11px;font-weight:700;opacity:.75;white-space:nowrap}
.pn2 .pc b{display:flex;align-items:baseline;gap:7px;font-size:16px;font-weight:800;letter-spacing:-.01em;line-height:1.15}
.pn2 .pc b .kufi{font-size:15px;font-weight:500;opacity:.7}
.pn2 .pc em{font-style:normal;font-size:22px;font-weight:800;letter-spacing:-.02em;line-height:1.1}
'''
rep('/* Tuiles pastel */',css+'\n/* Tuiles pastel */')
open('app.html','w').write(s)
