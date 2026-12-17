# -*- coding: utf-8 -*-
# Nährwerte für das Longform-Dokument (17.12.2026): Raclette-Pfännchen (neu) und KH/Fett für vier Archiv-Rezepte (g79).
import io, contextlib, json
with contextlib.redirect_stdout(io.StringIO()):
    import g128_data as g
N=dict(g.NUT); P=dict(g.PIECE)
# Ergänzungen (übliche Tabellenwerte je 100 g), nur für dieses Dokument:
N.update(walnuesse=(654,15,7,65), garnelen=(85,18,0.5,1), banane_g=(92,1.1,21,0.3), raclette_light=N['kaesescheiben'], oliveoel=(900,0,0,100))
def s(*teile):
    k=p=c=f=0
    for item,gr in teile:
        if item in P and isinstance(gr,str):   # 'x2' = Stück
            gg,(a,b,cc,d)=P[item]; n=float(gr[1:]); k+=a*n; p+=b*n; c+=cc*n; f+=d*n
        else:
            a,b,cc,d=N[item]; k+=a*gr/100; p+=b*gr/100; c+=cc*gr/100; f+=d*gr/100
    return k,p,c,f
def r5(x): return int(round(x/5.0)*5)
def zeig(name,t,teiler=1):
    k,p,c,f=[v/teiler for v in t]
    print(f"{name:44s} {k:6.1f} → {r5(k):4d} kcal | {p:5.1f} → {round(p):3d} P | {c:5.1f} → {round(c):3d} KH | {f:5.1f} → {round(f):3d} F")
    return dict(k=r5(k),p=round(p),c=round(c),f=round(f))
out={}
print('--- Raclette-Pfännchen (je 1 Pfännchen)')
PF=[('1 Klassiker Kartoffel-Schinken',[('kartoffeln',60),('kochschinken',20),('raclette_light',25)]),
    ('2 Hawaii',[('kochschinken',20),('ananas',40),('raclette_light',25)]),
    ('3 Hähnchen-Paprika-Mais',[('haehnchen',40),('paprika',30),('mais',15),('raclette_light',25)]),
    ('4 Champignon-Zwiebel-Frischkäse',[('champignons',50),('zwiebeln',10),('frischkaese',15),('raclette_light',20)]),
    ('5 Birne-Walnuss',[('birne',40),('walnuesse',5),('raclette_light',25),('preiselbeeren',8)]),
    ('6 Pizza',[('tomaten',30),('salami',10),('paprika',20),('mozzarella',25)]),
    ('7 Garnelen-Zucchini-Knoblauch',[('garnelen',50),('zucchini',30),('raclette_light',20)]),
    ('8 Banane-Schoko (süß)',[('banane_g',50),('schokolade',8)])]
for n,t in PF: out[n]=zeig(n,s(*t))
out['Dip']=zeig('Skyr-Kräuter-Dip (4 Portionen)',s(('skyr',250)),4)
out['Pellkartoffeln 150 g']=zeig('Pellkartoffeln 150 g',s(('kartoffeln',150)))
ab=[out[k]['k'] for k in ('1 Klassiker Kartoffel-Schinken','3 Hähnchen-Paprika-Mais','4 Champignon-Zwiebel-Frischkäse','8 Banane-Schoko (süß)')]
print('Abend-Beispiel 4 Pfännchen + Dip:',sum(ab)+out['Dip']['k'],'kcal; Eiweiß',sum(out[k]['p'] for k in ('1 Klassiker Kartoffel-Schinken','3 Hähnchen-Paprika-Mais','4 Champignon-Zwiebel-Frischkäse','8 Banane-Schoko (süß)'))+out['Dip']['p'])
print('alle 8 Pfännchen:',sum(v['k'] for k,v in out.items() if k[0].isdigit()),'kcal')
print('--- Archiv g79 (Kontrolle gegen veröffentlichte kcal/Eiweiß)')
out['Taschen']=zeig('Käse-Schinken-Taschen /8 (Archiv 205/15)',s(('dinkelmehl',300),('skyr',300),('putenschinken',100),('reibekaese',100),('ei','x1')),8)
out['Wings']=zeig('Blumenkohl-Wings /4 (Archiv 140/11)',s(('blumenkohl',600),('ei','x1'),('cornflakes',60),('skyr',150)),4)
out['Apfeltaschen']=zeig('Apfeltaschen /8 (Archiv 160/7)',s(('dinkelmehl',250),('skyr',200),('ei','x1'),('apfel','x2'),('rosinen',20)),8)
out['Pommes']=zeig('Airfryer-Pommes /4 (Archiv 195/10)',s(('kartoffeln',800),('oliveoel',10),('skyr',200)),4)
json.dump(out,open('rechnen.json','w'),ensure_ascii=False,indent=1)
