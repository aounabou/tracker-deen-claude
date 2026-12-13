s=open('app.html').read()
a="const ph=it.kind==='prayer'?50:Math.min(150,Math.max(50,Math.round(it.dur*1.05)));\n  const live=nowM!=null"
assert s.count(a)==1
s=s.replace(a,"const ph=50;\n  const live=nowM!=null")
open('app.html','w').write(s)
