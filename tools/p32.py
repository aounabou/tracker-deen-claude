p='app.html';s=open(p,encoding='utf8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,a[:50];s=s.replace(a,b)
rep("Pour que ta lecture compte, lance un minuteur, lis, puis déclare tes pages. Compte au moins ${MINPP} min par page : on ne peut pas déclarer plus que ce que le temps permet.",
"Choisis une durée, lance le minuteur et lis. Ensuite tu indiques combien de pages tu as lues. Une page compte pour ${MINPP} min de lecture : en 20 min, tu peux déclarer jusqu'à ${Math.floor(20/MINPP)} pages.")
rep("Il faut au moins ${MINPP} min pour valider une page. Reprends ta lecture, ou annule.","Une page compte pour ${MINPP} min de lecture, il t'en faut donc au moins ${MINPP}. Continue à lire, ou annule.")
open(p,'w',encoding='utf8').write(s)
