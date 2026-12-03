# -*- coding: utf-8 -*-
# G111 – Fr 4.12.: 16 süße + 4 herzhafte (Kuchen 6, Bowls 5, Plätzchen 5), Buch-Rezept Rinderrouladen 20:15 (Wohlfühlküche).
# Keine YouTube-Zeile unter den Rezepten (Kev 1.12.). Buch-Kommentar wortgleich aus dem Buch (Seite „Omas Klassiker · 19“).
import json, os, glob
import g111_data as G
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
MI=[('06:10','KaeseBaecker'),('06:50','ApfelstrudelBowl'),('07:35','Nussmakronen'),('08:20','Weckmann'),('09:00','BirneHeleneBowl'),
    ('09:40','NougatSterne'),('10:20','Traenenkuchen'),('11:00','KFFladen'),('11:40','MandarinBowl'),('12:20','Bauernfruehstueck'),('13:00','SpekSahnetorte'),
    ('13:40','SchokoKipferl'),('14:20','KipferlBowl'),('15:40','ApfelKaramell'),('16:20','HaselnussKugeln'),('17:00','HimbeerBowl'),
    ('18:15','ZimtPlaetzchen'),('19:15','SchinkenPilzPizza'),('20:45','LebkBrownies'),('21:30','HackPfannkuchen')]
ERSETZT={}
NAME={'KaeseBaecker':'Käsekuchen mit Mürbeteig wie vom Bäcker','Traenenkuchen':'Tränenkuchen mit Baiserhaube','SpekSahnetorte':'Spekulatius-Sahnetorte',
      'ApfelKaramell':'Apfel-Karamell-Käsekuchen','LebkBrownies':'Lebkuchen-Brownies','ApfelstrudelBowl':'Apfelstrudel-Bowl nur für dich',
      'BirneHeleneBowl':'Birne-Helene-Bowl nur für dich','MandarinBowl':'Mandarinen-Käsekuchen-Bowl nur für dich','KipferlBowl':'Vanillekipferl-Käsekuchen-Bowl nur für dich',
      'HimbeerBowl':'Himbeer-Käsekuchen-Bowl nur für dich','Nussmakronen':'Omas Nussmakronen','HaselnussKugeln':'Haselnuss-Waffel-Kugeln ohne Backen',
      'NougatSterne':'Nougat-Sterne','SchokoKipferl':'Schoko-Kipferl','ZimtPlaetzchen':'Zimtschnecken-Plätzchen','SchinkenPilzPizza':'Schinken-Pilz-Pizza vom Blech',
      'RouladenBuch':'Rinderrouladen in leicht'}
MENGE={'KaeseBaecker':'12 Stücke, Springform 26 cm','Traenenkuchen':'12 Stücke, Springform 26 cm','SpekSahnetorte':'12 Stücke, Springform 24 cm',
       'ApfelKaramell':'8 Stücke, Springform 20 cm','LebkBrownies':'12 Stück, Form 20 × 20 cm','ApfelstrudelBowl':'1 Bowl, Glasform 15 × 10 cm',
       'BirneHeleneBowl':'1 Bowl, Glasform 15 × 10 cm','MandarinBowl':'1 Bowl, Glasform 15 × 10 cm','KipferlBowl':'1 Bowl, Glasform 15 × 10 cm',
       'HimbeerBowl':'1 Bowl, Glasform 15 × 10 cm','Nussmakronen':'30 Stück','HaselnussKugeln':'20 Kugeln','NougatSterne':'15 Sterne',
       'SchokoKipferl':'40 Stück','ZimtPlaetzchen':'30 Stück','SchinkenPilzPizza':'8 Stücke, 1 Blech'}
EMO_NEU={'KaeseBaecker':'😍','Traenenkuchen':'🥰','SpekSahnetorte':'🤤','ApfelKaramell':'😋','LebkBrownies':'🤤','ApfelstrudelBowl':'🥰','BirneHeleneBowl':'😍',
         'MandarinBowl':'😋','KipferlBowl':'🤤','HimbeerBowl':'🥰','Nussmakronen':'🤗','HaselnussKugeln':'😍','NougatSterne':'🥰','SchokoKipferl':'😋',
         'ZimtPlaetzchen':'🤤','SchinkenPilzPizza':'😋','RouladenBuch':'😍'}
EMOS=['😍','🤤','🥰','😋','🤗']
def alt_post(key):
    best=None
    for f in glob.glob(f'{REPO}/tools/g*/*posts*.json'):
        if '/tools/g111/' in f: continue
        try: d=json.load(open(f))
        except Exception: continue
        if isinstance(d,dict): d=d.get('posts',[])
        for p in d if isinstance(d,list) else []:
            if isinstance(p,dict) and p.get('key')==key and p.get('text') and p.get('fc') and p.get('date') and (best is None or p['date']>best['date']): best=p
    return best
def rezept(key):
    r=G.NEU[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    return r,k,p,c,f,lab,zut,steps
def build(key):
    if key in G.NEU:
        r,k,p,c,f,lab,zut,steps=rezept(key)
        text=f"{k} kcal {lab} {EMO_NEU[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
        fc=f"{NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett\n\n"
        if r['suess']: fc+="Schmeckt nach Sünde, zählt wie Salat 😉\n"
        fc+=f"Bleib satt! 💪\n\n{r['frage']}"
        return dict(text=text,fc=fc,alt=NAME[key],kcal=k,suess=r['suess'],neu=True,zuletzt=None)
    q=alt_post(key); assert q, key
    old=q['text'].split(' Rezept im')[0].split()[-1]
    new=[e for e in EMOS if e!=old][sum(map(ord,key))%4]
    text=q['text'].replace(old,new,1); fc=q['fc']
    for cut in ('\n\n▶️','\n\n📖'):
        if cut in fc: fc=fc.split(cut)[0]
    return dict(text=text,fc=fc,alt=q.get('alt') or key,kcal=q.get('kcal'),suess=G.ALLE[key].get('suess',True),neu=False,zuletzt=q['date'][:10])
posts=[]
for n,(zeit,key) in enumerate(MI,1):
    b=build(key); e=ERSETZT.get(key)
    posts.append(dict(tag='Fr',n=n,key=key,date=f'2026-12-04T{zeit}:00',media=URL.format(f'G111-{key}-ohneBox'),
                      ersetzt=e[0] if e else None,ersetzt_uuid=e[1] if e else None,ersetzt_name=e[2] if e else None,**b))
# Buch-Rezept 20:15 – Rinderrouladen (1 von 36 aus „Wohlfühlküche in leicht“), Kommentar wortgleich aus dem Buch
r=G.NEU['RouladenBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(460,42),(k,p)
FC_BUCH="""Rinderrouladen in leicht

Wie bei Oma am Sonntag: zart geschmort mit Senf, Gurke und dunkler Soße, dazu Rotkohl und Kartoffeln. Ohne Speck, mit Skyr in der Soße: 460 kcal und 42 g Eiweiß pro Portion statt 950!

Zutaten (4 Portionen):
• 4 Rinderrouladen (ca. 600 g, aus der Oberschale)
• 4 TL Senf (mittelscharf)
• 2 Gewürzgurken
• 2 Zwiebeln
• 500 ml Rinderbrühe
• 100 g Skyr
• 400 g Rotkohl (Glas)
• 600 g Kartoffeln
• 1 EL Tomatenmark
• 1 TL Öl
• Salz, Pfeffer
• Küchengarn

So geht's:
1. Rouladen flach klopfen, salzen, pfeffern und dünn mit Senf bestreichen. 1 Zwiebel in Streifen schneiden, die Gurken längs vierteln und beides auf die Rouladen legen, aufrollen und mit Küchengarn zubinden.
2. In einem Bräter mit 1 TL Öl rundum scharf anbraten. Herausnehmen. Die zweite Zwiebel würfeln, mit dem Tomatenmark im Bräter anrösten.
3. Mit Brühe ablöschen, Rouladen hineinlegen und zugedeckt 90 Minuten schmoren lassen, ab und zu wenden. In den letzten 20 Minuten die Kartoffeln schälen und in Salzwasser garen.
4. Rouladen herausnehmen. Soße pürieren, vom Herd nehmen und den Skyr einrühren. Rotkohl erwärmen und alles zusammen servieren.

Nährwerte pro Portion: ca. 460 kcal | 42 g Eiweiß

Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2"""
posts.append(dict(tag='Fr',key='RouladenBuch',date='2026-12-04T20:15:00',media=URL.format('G111-RouladenBuch-ohneBox'),alt=NAME['RouladenBuch'],
  kcal=k,suess=False,neu=True,zuletzt=None,
  text=f"{k} kcal {r['portion']} {EMO_NEU['RouladenBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube'): assert w not in low,(p['key'],w)
    if p['key']!='RouladenBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g111_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Kalter Hund (FB + IG, schon eingeplant)','15:00':'YouTube 3 Protein-Kuchen (schon eingeplant)','18:45':'geparkter Entwurf Eiweiß ab 50 (bleibt Entwurf)',
      '18:00':'Buch-Reel Eierlikör-Gugelhupf (FB) + Reel Lebkuchen vom Blech (IG), schon eingeplant','19:00':'Short Cheeseburger als Kuchen (schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Fr.txt","w") as fh:
    fh.write("FREITAG 4.12. – 16 süße + 4 herzhafte Rezepte, Buch-Rezept 20:15 (jedes Bild neu, keine YouTube-Zeile)\n")
    alle=[(p['date'][11:16],(('süß ' if p['suess'] else 'herz')+f" · {p['alt']} · {p['kcal']} kcal · "+('NEU' if p['neu'] else f"Wiederholer mit NEUEM Foto, zuletzt {p['zuletzt']}")
           +(f" · ersetzt {p['ersetzt_name']}" if p.get('ersetzt_name') else '')) if p['key'] not in ('RouladenBuch',) else
           (f"Buch-Rezept Rinderrouladen · {p['kcal']} kcal · Buch-Link im 1. Kommentar (NEU)")) for p in posts]
    alle+=[(t,'fest · '+x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Fr.txt","w") as fh:
    for p in posts: fh.write(f"===== Fr {p['date'][11:16]} · {p['alt']}{'  ·  NEU' if p['neu'] else '  ·  Wiederholer, neues Foto'}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Fr.txt").read())
