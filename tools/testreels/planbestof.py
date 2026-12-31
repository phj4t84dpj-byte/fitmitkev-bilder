# Best-of-2026-Reels (Kev Do 31.12.2026, 12:31: „Erstell diese Reels und Plane sie noch heute bei Facebook wo es reinpasst“). 0 Video-Credits: nur Rohvideos der eigenen Hits.
# Pad Thai (8.1.) und Mini Pizza Toasties (5.2.) liegen nicht als Datei vor → Reserve aus Kevs Vorlage: Hack-Muffins und Glücksschweinchen.
# Aufruf: python3 planbestof.py → plan_bestof.json (Stimmen kommen beim Schnitt über env STIMMEN)
import json, os, re
D=os.path.dirname(os.path.abspath(__file__)); B="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
T1="Das waren eure Kuchen-Lieblinge 2026, und den ersten kennt ihr alle von Oma. Marmorkuchen als Mini-Kuchen nur für dich, der ganze Kuchen hat 330 Kalorien. Quarkbällchen wie von der Kirmes, nur aus dem Ofen statt aus dem Fett, 65 Kalorien pro Bällchen. Spekulatius-Käsekuchen als Bowl, die ganze Bowl hat 450 Kalorien. Kalter Hund wie früher, nur in leicht, 125 Kalorien pro Scheibe. Und zum Schluss Omas Quarkauflauf mit Kirschen, außen goldbraun, innen cremig, 315 Kalorien pro Portion. Alle fünf Rezepte stehen im ersten Kommentar. Welcher war euer Favorit: Marmorkuchen oder Quarkbällchen?"
T2="Knusprige Tortellini statt Chips, das war euer meistgesehenes herzhaftes Rezept 2026, 240 Kalorien pro Portion. Stollen übrig? Ab in die Pfanne damit, 320 Kalorien pro Scheibe. Reis vom Vortag wird zu Talern mit Käse, 420 Kalorien pro Portion. Hackbraten gibt es auch als Muffin, mit einem Kern aus Käse, 105 Kalorien pro Stück. Und zum Jahreswechsel: Glücksschweinchen ganz ohne Hefe, 150 Kalorien pro Schweinchen. Alle fünf Rezepte stehen im ersten Kommentar. Was nehmt ihr lieber: Knusper-Tortellini oder Hack-Muffins?"
def bau(name,text,roh,szenen,hook,gelb,tafeln):
    W=[x for x in text.split() if re.search(r'\w',x)]; pos=[0]
    def wort(w,n=1):          # Nummer des n-ten Vorkommens
        k=[i for i,x in enumerate(W) if x.strip('.,:?')==w]; assert len(k)>=n,(w,k); return k[n-1]
    X={k:15.0*i for i,(k,_) in enumerate(roh)}; teile=[]
    for v,a,b,bis,*r in szenen:
        p=dict(q=[round(X[v]+a,2),round(X[v]+b,2)],bis=bis if bis=='ende' else wort(*bis) if isinstance(bis,tuple) else wort(bis))
        if r: p.update(r[0])
        teile.append(p)
    n=[p['bis'] for p in teile[:-1]]; assert n==sorted(set(n)),n
    t=[]
    for i,(txt,g,w) in enumerate(tafeln):
        t.append(dict(text=txt,gelb=g,von=wort(*w) if isinstance(w,tuple) else wort(w)))
        if i: t[-2]['bis']=t[-1]['von']
    t[-1]['bis']=wort('Welcher' if 'Welcher' in text else 'Was')      # danach liegt oben die Folgen-Karte
    return dict(name=name,roh=[B+u for _,u in roh],text=text,ziel='bestof2026',fassungen={'D':dict(art='Best of 2026 · Stimme + Text',hook=hook,hook_gelb=gelb,hook_dauer=4.6,teile=teile,tafeln=t)})
R1=[('A','reels2112/QuarkauflaufKirsch.mp4'),('M','fmkreels/MarmorkuchenBowl.mp4'),('Q','topreels/Quarkbaellchen.mp4'),('S','topreels/SpekKaeseBowl.mp4'),('K','reels1212/KalterHund_voiceover.mp4')]
S1=[('M',11.3,13.4,'2026'),('M',2.2,3.5,'und'),('M',3.75,5.65,'von'),('M',5.8,6.6,'Marmorkuchen'),('M',6.8,9.5,'dich'),('M',9.75,11.05,('hat',1)),('M',11.3,13.5,'Quarkbällchen'),
    ('Q',12.3,14.4,('nur',2)),('Q',7.6,9.45,'65'),('Q',10.0,12.1,'Spekulatius-Käsekuchen'),
    ('S',9.0,11.15,('die',1)),('S',0.05,3.4,'Kalter'),
    ('K',9.8,12.5,('nur',3)),('K',1.1,4.35,'Und'),
    ('A',0.02,2.95,'außen'),('A',8.3,10.45,'315'),('A',12.7,14.98,'Alle'),
    ('S',12.75,14.1,'stehen'),('K',12.7,14.95,'Welcher'),('M',11.3,13.5,'oder'),('Q',12.1,14.7,'ende')]
V1=[('Marmorkuchen|330 kcal','330','Marmorkuchen'),('Quarkbällchen|65 kcal','65','Quarkbällchen'),('Spekulatius-Käsekuchen|450 kcal','450','Spekulatius-Käsekuchen'),('Kalter Hund|125 kcal','125','Kalter'),('Omas Quarkauflauf|315 kcal','315',('Und',1)),('Alle 5 Rezepte|im 1. Kommentar','5','Alle')]
R2=[('T','reels2912/roh/KnusperTortellini.mp4'),('S','testreels2512/roh/StollenRitter.mp4'),('R','reels2712/roh/KaeseReisTaler.mp4'),('H','reels2812/roh/HackMuffins.mp4'),('G','testreels2312/roh/Gluecksschweinchen.mp4')]
S2=[('T',0.05,2.6,'das'),('T',5.2,7.2,'Rezept'),('T',7.35,9.55,'240'),('T',12.6,14.98,'Stollen'),
    ('S',3.0,4.8,'Ab'),('S',0.1,2.65,('Kalorien',2)),('S',10.4,12.5,'Reis'),
    ('R',5.2,7.3,('mit',1)),('R',0.4,2.65,('Kalorien',3)),('R',12.1,13.9,'Hackbraten'),
    ('H',0.4,2.65,('mit',2)),('H',5.4,7.2,'105'),('H',12.7,14.95,'Und'),
    ('G',0.1,2.65,'ganz'),('G',10.4,12.4,('Kalorien',5)),('G',12.75,14.95,'Alle'),
    ('R',9.8,11.7,'stehen'),('S',12.7,14.8,'Was'),('T',12.6,14.95,'oder'),('H',10.4,12.55,'ende')]
V2=[('Knusper-Tortellini|240 kcal','240','2026'),('Stollen aus der Pfanne|320 kcal','320','Stollen'),('Reis-Taler mit Käse|420 kcal','420','Reis'),('Hack-Muffins|105 kcal','105','Hackbraten'),('Glücksschweinchen|150 kcal','150',('Und',1)),('Alle 5 Rezepte|im 1. Kommentar','5','Alle')]
P=[bau('BestofKuchen',T1,R1,S1,'Eure 5 Kuchen-|Lieblinge 2026','5',V1),bau('BestofSattmacher',T2,R2,S2,'Eure 5|Sattmacher 2026','5',V2)]
json.dump(P,open(f'{D}/plan_bestof.json','w'),ensure_ascii=False,indent=1)
for p in P: print(p['name'],[t['bis'] for t in p['fassungen']['D']['teile']],[ (t['text'],t['von'],t.get('bis')) for t in p['fassungen']['D']['tafeln']])
