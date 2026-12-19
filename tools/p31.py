p='app.html';s=open(p,encoding='utf8').read()
a="setSalah(k0,D.p,cur||'ontime',ev);break}"
assert s.count(a)==1
s=s.replace(a,"setSalah(k0,D.p,cur||(canOntime(k0,D.p)?'ontime':'late'),ev);break}");open(p,'w',encoding='utf8').write(s)
