# -*- coding: utf-8 -*-
# G110 – Do 3.12.: 16 süße + 4 herzhafte (Kuchen 6, Bowls 5, Plätzchen 5), Buch-Rezept Crème brûlée 20:15 (Festtagsküche).
# Ab Mi 2.12. KEINE YouTube-Zeile mehr unter den Rezepten (Kev 1.12.).
import json, os, glob
import g110_data as G
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
MI=[('06:10','ApfelPuddingStreusel'),('06:50','StollenBowl'),('07:35','Crinkles'),('08:20','ZimtstreuselSkyr'),('09:00','ZitronenBowl'),
    ('09:40','Tannenbaum'),('10:20','BrownieKaesekuchen'),('11:00','Langos'),('11:40','BaumkuchenBowl'),('12:20','KoenigsbergerKlopse'),('13:00','KaeseSahne'),
    ('13:40','Orangentaler'),('14:20','NusseckenBowl'),('15:40','Windbeutel'),('16:20','KokosKugeln'),('17:00','RotweinBowl'),
    ('18:15','ErdnussPlaetzchen'),('19:15','Pastitsio'),('20:45','SchwarzwaelderSkyr'),('21:30','Kaesespaetzle')]
ERSETZT={}
NAME={'ApfelPuddingStreusel':'Apfel-Pudding-Streuselkuchen vom Blech','StollenBowl':'Stollen-Bowl nur für dich','BaumkuchenBowl':'Baumkuchen-Bowl nur für dich',
      'RotweinBowl':'Rotweinkuchen-Bowl nur für dich','Crinkles':'Schoko-Crinkles','Orangentaler':'Orangen-Schoko-Taler','Tannenbaum':'Omas Tannenbaum-Plätzchen',
      'KokosKugeln':'Kokos-Mandel-Kugeln ohne Backen','ErdnussPlaetzchen':'Erdnuss-Plätzchen mit Schokotupfen','CremeBruleeBuch':'Crème brûlée ohne Sahne'}
MENGE={'ApfelPuddingStreusel':'12 Stücke, Blech 25 × 35 cm','StollenBowl':'1 Bowl, Glasform 15 × 10 cm','BaumkuchenBowl':'1 Bowl, Glasform 15 × 10 cm',
       'RotweinBowl':'1 Bowl, Glasform 15 × 10 cm','Crinkles':'24 Stück','Orangentaler':'35 Stück','Tannenbaum':'40 Stück','KokosKugeln':'20 Stück',
       'ErdnussPlaetzchen':'24 Stück','CremeBruleeBuch':'4 Förmchen'}
EMO_NEU={'ApfelPuddingStreusel':'😍','StollenBowl':'🥰','BaumkuchenBowl':'🤤','RotweinBowl':'😋','Crinkles':'🤤','Orangentaler':'🥰','Tannenbaum':'🤗',
         'KokosKugeln':'😍','ErdnussPlaetzchen':'😋','CremeBruleeBuch':'😍'}
EMOS=['😍','🤤','🥰','😋','🤗']
def alt_post(key):
    best=None
    for f in glob.glob(f'{REPO}/tools/g*/*posts*.json'):
        if '/tools/g110/' in f: continue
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
    posts.append(dict(tag='Do',n=n,key=key,date=f'2026-12-03T{zeit}:00',media=URL.format(f'G110-{key}-ohneBox'),
                      ersetzt=e[0] if e else None,ersetzt_uuid=e[1] if e else None,ersetzt_name=e[2] if e else None,**b))
# Buch-Rezept 20:15 – Crème brûlée (1 von 37 aus „Festtagsküche in leicht“)
r,k,p,c,f,lab,zut,steps=rezept('CremeBruleeBuch')
posts.append(dict(tag='Do',key='CremeBruleeBuch',date='2026-12-03T20:15:00',media=URL.format('G110-CremeBruleeBuch-ohneBox'),alt=NAME['CremeBruleeBuch'],
  kcal=k,suess=True,neu=True,zuletzt=None,
  text=f"{k} kcal {lab} {EMO_NEU['CremeBruleeBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",
  fc=f"{NAME['CremeBruleeBuch']}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({MENGE['CremeBruleeBuch']}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
     f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}\n\n"
     "📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2"))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube'): assert w not in low,(p['key'],w)
    if p['key']!='CremeBruleeBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g110_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Vanillekipferl (FB + IG, schon eingeplant)','15:00':'YouTube (schon eingeplant)',
      '18:00':'Reel Zimtschnecken-Bowl (FB + IG, schon eingeplant)','19:00':'Short Vanillekipferl (schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Do.txt","w") as fh:
    fh.write("DONNERSTAG 3.12. – 16 süße + 4 herzhafte Rezepte, Buch-Rezept 20:15 (jedes Bild neu, keine YouTube-Zeile)\n")
    alle=[(p['date'][11:16],(('süß ' if p['suess'] else 'herz')+f" · {p['alt']} · {p['kcal']} kcal · "+('NEU' if p['neu'] else f"Wiederholer mit NEUEM Foto, zuletzt {p['zuletzt']}")
           +(f" · ersetzt {p['ersetzt_name']}" if p.get('ersetzt_name') else '')) if p['key'] not in ('CremeBruleeBuch',) else
           (f"Buch-Rezept Crème brûlée · {p['kcal']} kcal · Buch-Link im 1. Kommentar (NEU)")) for p in posts]
    alle+=[(t,'fest · '+x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Do.txt","w") as fh:
    for p in posts: fh.write(f"===== Do {p['date'][11:16]} · {p['alt']}{'  ·  NEU' if p['neu'] else '  ·  Wiederholer, neues Foto'}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Do.txt").read())
