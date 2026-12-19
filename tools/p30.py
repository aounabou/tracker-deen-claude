p='app.html';s=open(p,encoding='utf8').read()
a="setSalah(D.k,D.p,cur||'ontime',ev);break}"
assert s.count(a)==1
b="setSalah(D.k,D.p,cur||(canOntime(D.k,D.p)?'ontime':(D.k===k0?'late':'qaza')),ev);break}"
s=s.replace(a,b);open(p,'w',encoding='utf8').write(s)
