# -*- coding: utf-8 -*-
# G109 – Mi 2.12.: 16 süße + 4 herzhafte (Kuchen, Bowls, Plätzchen gleich oft), MW12 Plätzchen-Check 17:45, Buch-Rezept Mandelhörnchen 20:15.
# Ab Mi 2.12. KEINE YouTube-Zeile mehr unter den Rezepten (Kev 1.12.).
import json, os, glob
import g109_data as G
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
MI=[('06:10','KaesekuchenOhneBoden'),('06:50','KaiserschmarrnBowl'),('07:35','Heidesand'),('08:20','Nusskuchen'),('09:00','SchwarzwaelderBowl'),
    ('09:40','Baerentatzen'),('10:20','LinzerTorte'),('11:00','Handbrot'),('11:40','ZimtsternBowl'),('12:20','Maultaschen'),('13:00','TiramisuSkyrKuchen'),
    ('13:40','SchwarzWeiss'),('14:20','EierlikoerBowl'),('15:40','Kirschmichel'),('16:20','Nusstaler'),('17:00','BienenstichBowl'),
    ('18:15','Zimtwaffeln'),('19:15','CurrywurstAuflauf'),('20:45','Marzipankartoffeln'),('21:30','Schupfnudeln')]
ERSETZT={'Zimtwaffeln':(445394339,'-4283847961578682303','Zimt-Grießbrei'),'Marzipankartoffeln':(445394450,'-8967319797484728701','Schoko-Eis aus Hüttenkäse')}
NAME={'KaesekuchenOhneBoden':'Käsekuchen ohne Boden wie bei Oma','LinzerTorte':'Linzer Torte vom Blech','Kirschmichel':'Kirschmichel wie bei Oma',
      'Nusskuchen':'Nusskuchen vom Blech','ZimtsternBowl':'Zimtstern-Bowl nur für dich','SchwarzwaelderBowl':'Schwarzwälder-Kirsch-Bowl nur für dich',
      'KaiserschmarrnBowl':'Kaiserschmarrn-Bowl aus dem Ofen','EierlikoerBowl':'Eierlikör-Bowl nur für dich','Heidesand':'Heidesand mit brauner Butter',
      'Nusstaler':'Nusstaler mit Schokolade','Baerentatzen':'Bärentatzen wie früher','SchwarzWeiss':'Schwarz-Weiß-Gebäck aus einem Teig',
      'Zimtwaffeln':'Zimtwaffeln aus dem Waffeleisen','Marzipankartoffeln':'Marzipankartoffeln ohne Backen','MandelhoernchenBuch':'Mandelhörnchen wie vom Bäcker'}
MENGE={'KaesekuchenOhneBoden':'12 Stücke, Springform 26 cm','LinzerTorte':'20 Stücke, Blech 30 × 25 cm','Kirschmichel':'4 Portionen, Auflaufform 20 × 30 cm',
       'Nusskuchen':'20 Stücke, Blech 30 × 25 cm','ZimtsternBowl':'1 Bowl, Glasform 15 × 10 cm','SchwarzwaelderBowl':'1 Bowl, Glasform 15 × 10 cm',
       'KaiserschmarrnBowl':'1 Bowl, Glasform 15 × 10 cm','EierlikoerBowl':'1 Bowl, Glasform 15 × 10 cm','Heidesand':'30 Stück','Nusstaler':'30 Stück',
       'Baerentatzen':'25 Stück','SchwarzWeiss':'40 Stück','Zimtwaffeln':'30 Stück','Marzipankartoffeln':'30 Stück','MandelhoernchenBuch':'12 Stück'}
EMO_NEU={'KaesekuchenOhneBoden':'😍','LinzerTorte':'🥰','Kirschmichel':'🤤','Nusskuchen':'😋','ZimtsternBowl':'🥰','SchwarzwaelderBowl':'🤤',
         'KaiserschmarrnBowl':'😍','EierlikoerBowl':'😋','Heidesand':'🥰','Nusstaler':'😍','Baerentatzen':'🤗','SchwarzWeiss':'😋','Zimtwaffeln':'🥰',
         'Marzipankartoffeln':'🤗','MandelhoernchenBuch':'😍'}
EMOS=['😍','🤤','🥰','😋','🤗']
def alt_post(key):
    best=None
    for f in glob.glob(f'{REPO}/tools/g*/*posts*.json'):
        if '/tools/g109/' in f: continue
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
    posts.append(dict(tag='Mi',n=n,key=key,date=f'2026-12-02T{zeit}:00',media=URL.format(f'G109-{key}-ohneBox'),
                      ersetzt=e[0] if e else None,ersetzt_uuid=e[1] if e else None,ersetzt_name=e[2] if e else None,**b))
# MW12 17:45 – Mehrwert
posts.append(dict(tag='Mi',key='MW12',date='2026-12-02T17:45:00',alt='Der Plätzchen-Check: 4 Klassiker und meine leichte Version mit ca. kcal pro Stück',
  media="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/mehrwert/MW12-Plaetzchen-Check.jpg",neu=True,suess=True,kcal=None,
  text="Der Plätzchen-Check 🍪\n\nWie viel hat eigentlich 1 Plätzchen? Ich hab 4 Klassiker mit meiner leichten Version verglichen, ca. kcal pro Stück:\n\n"
       "Heidesand: 70 → 45 kcal\nNusstaler: 85 → 60 kcal\nBärentatzen: 95 → 70 kcal\nSchwarz-Weiß-Gebäck: 60 → 40 kcal\n\n"
       "Mein Trick: halbe Butter, Skyr dazu, Erythrit statt Zucker. Mürbe und lecker wie immer.\n\n"
       "Alle 4 Rezepte gibt's heute bei mir auf der Seite.\n\nAlle Werte sind ungefähre Angaben, je nach Größe und Rezept.\n\n"
       "Welches Plätzchen darf bei dir nie fehlen?\n\n#plätzchen #weihnachtsbäckerei #fitmitkev",
  fc="Bleib satt! 💪\nKev"))
# Buch-Rezept 20:15 – Mandelhörnchen (1 von 36 aus „Weihnachtsbäckerei in leicht“)
r,k,p,c,f,lab,zut,steps=rezept('MandelhoernchenBuch')
posts.append(dict(tag='Mi',key='MandelhoernchenBuch',date='2026-12-02T20:15:00',media=URL.format('G109-MandelhoernchenBuch-ohneBox'),alt=NAME['MandelhoernchenBuch'],
  kcal=k,suess=True,neu=True,zuletzt=None,
  text=f"{k} kcal {lab} {EMO_NEU['MandelhoernchenBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",
  fc=f"{NAME['MandelhoernchenBuch']}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({MENGE['MandelhoernchenBuch']}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
     f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}\n\n"
     "📖 Das ist 1 von 36 Rezepten aus meinem Buch „Weihnachtsbäckerei in leicht“: https://fitmitkev.de/rezeptbuecher?v=2"))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube'): assert w not in low,(p['key'],w)
    if p['key']!='MandelhoernchenBuch': assert 'http' not in low and '📖' not in low, p['key']
    if p['key']!='MW12': assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g109_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'15:00':'YouTube-Reihe: Cheeseburger-Taschen (schon eingeplant)','16:45':'Reel Pudding-Streuselkuchen mit Folgen-Ende (schon eingeplant)',
      '18:45':'Reel Spekulatius-Käsekuchen-Bowl mit Folgen-Ende (schon eingeplant)','19:00':'Short Pudding-Streuselkuchen (schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Mi.txt","w") as fh:
    fh.write("MITTWOCH 2.12. – 16 süße + 4 herzhafte Rezepte, Plätzchen-Check, Buch-Rezept (jedes Bild neu, keine YouTube-Zeile)\n")
    alle=[(p['date'][11:16],(('süß ' if p['suess'] else 'herz')+f" · {p['alt']} · {p['kcal']} kcal · "+('NEU' if p['neu'] else f"Wiederholer mit NEUEM Foto, zuletzt {p['zuletzt']}")
           +(f" · ersetzt {p['ersetzt_name']}" if p.get('ersetzt_name') else '')) if p['key'] not in ('MW12','MandelhoernchenBuch') else
           ('Mehrwert MW12 „Der Plätzchen-Check“ (NEU)' if p['key']=='MW12' else f"Buch-Rezept Mandelhörnchen · {p['kcal']} kcal · Buch-Link im 1. Kommentar (NEU)")) for p in posts]
    alle+=[(t,'fest · '+x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Mi.txt","w") as fh:
    for p in posts: fh.write(f"===== Mi {p['date'][11:16]} · {p['alt']}{'  ·  NEU' if p['neu'] else '  ·  Wiederholer, neues Foto'}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Mi.txt").read())
