s=open('app.html',encoding='utf-8').read()
L=s.split('\n')
i=next(k for k,l in enumerate(L) if '<div class="chk-r ${PI.logged' in l)
row1=L[i];row2=L[i+1]
assert row2.strip().startswith('${PI.logged?`<button')
fn="function acctBlock(PI){return `"+row1.strip()+"\n"+row2.strip()+"`}\n"
# replace in shop with call
L[i]="   ${acctBlock(PI)}";del L[i+1]
s='\n'.join(L)
def rep(o,n):
    global s
    assert s.count(o)==1,(s.count(o),o[:70]);s=s.replace(o,n)
rep("function acctMsg(t,err){",fn+"function acctMsg(t,err){")
rep("  ${premCard()}\n","  <div class=\"card pad stack\" style=\"gap:12px\"><b style=\"font-family:var(--fd);font-size:18px\">Compte</b><p class=\"muted small\">Connecte-toi pour valider tes prières avec une photo et sauvegarder tes actions.</p>${acctBlock(ptsInfo())}</div>\n  ${premCard()}\n")
open('app.html','w',encoding='utf-8').write(s)
