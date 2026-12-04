# -*- coding: utf-8 -*-
# G113 – So 6.12. (2. Advent, Nikolaus): 22 Beiträge wie am Samstag = 20 Rezepte (19 süß + 12:20 herzhafter Weihnachtsmarkt-Klassiker), Mehrwert 17:45, Buch-Rezept 20:15.
# Schon eingeplant (nicht in g113_posts.json): 09:00 Glühwein-Skyr-Käsekuchen (tools/x1), 13:00 Löffel-Cookie (tools/us1).
# Aus dem Samstagsbau übernommen (Board und Text unverändert, liefen noch nie): Honigkuchen 17:00, Eierlikör-Streuselkuchen 21:30 (tools/g112/g112_reserve.json).
# Keine YouTube-Zeile unter den Rezepten (Kev 1.12.). Buch-Kommentar wortgleich aus dem Buch. Eingeplant wird erst nach Kevs Go.
import json, os, re
import g113_data as G
import suesse
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-06'
MI=[('06:10','Eiweissbroetchen'),('06:50','BlitzKaesekuchen'),('07:35','Kokosmakronen'),('08:20','MohnKirsch'),('09:40','EinTeig'),('10:20','Orangenkuchen'),
    ('11:00','RaffaelloTorte'),('11:40','Schmalzkuchen'),('12:20','FlammLangos'),('13:40','Donuts'),('14:20','ColaKuchen'),('15:40','LebkSchnitten'),
    ('16:20','Crossies'),('18:15','Florentiner'),('19:15','ZimtschneckenSkyrKuchen'),('20:45','Haferplaetzchen')]
RESERVE=[('17:00','Honigkuchen'),('21:30','EierlikoerStreusel')]
ART={'Eiweissbroetchen':'Variante vom Eiweißbrot aus Frischkäse (Brot, nicht süß)','MohnKirsch':'Variante vom Mohnkuchen mit Skyr','Orangenkuchen':'Variante vom Zitronenkuchen ohne Mehl und Butter',
     'RaffaelloTorte':'TEST 11:00 · komplett neues Rezept','Schmalzkuchen':'Variante von den Mutzen ohne Fritteuse','FlammLangos':'herzhaft · Weihnachtsmarkt-Klassiker · Variante vom Langos',
     'ColaKuchen':'Variante vom Fanta-Kuchen','LebkSchnitten':'Variante vom Lebkuchen vom Blech','Florentiner':'komplett neues Rezept','Haferplaetzchen':'komplett neues Rezept',
     'BlitzKaesekuchen':'Rezept aus dem Archiv (zuletzt 18.11.), neues Foto','Kokosmakronen':'Rezept aus dem Archiv (zuletzt 20.11.), neues Foto','EinTeig':'Rezept aus dem Archiv (zuletzt 22.11.), neues Foto',
     'Donuts':'Rezept aus dem Archiv (zuletzt 19.11.), neues Foto','Crossies':'Rezept aus dem Archiv (zuletzt 21.11.), neues Foto','ZimtschneckenSkyrKuchen':'Rezept aus dem Archiv (zuletzt 18.11.), neues Foto',
     'Honigkuchen':'fertig aus dem Samstagsbau, lief noch nie','EierlikoerStreusel':'fertig aus dem Samstagsbau, lief noch nie'}
def rezept(key):
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    return r,k,p,c,f,lab,zut,steps
def build(key):
    r,k,p,c,f,lab,zut,steps=rezept(key)
    text=f"{k} kcal {lab} {G.EMO[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    zus=suesse.zeile(r,G.macros4)   # „Lieber mit Zucker? …“ mit den Nährwerten der Zucker-Variante (Kev 4.12., 00:10)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=text,fc=fc,alt=G.NAME[key],kcal=k,suess=bool(r.get('suess')),neu=not r.get('rep'),rep=r.get('rep'))
posts=[]
for zeit,key in MI:
    posts.append(dict(tag='So',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G113-{key}-ohneBox'),**build(key)))
res={p['key']:p for p in json.load(open(f'{REPO}/tools/g112/g112_reserve.json'))}
for zeit,key in RESERVE:
    p=res[key]; posts.append(dict(tag='So',key=key,date=f'{TAG}T{zeit}:00',media=p['media'],text=p['text'],fc=p['fc'],alt=p['alt'],kcal=p['kcal'],suess=True,neu=True,rep=None))
# MW14 17:45 – Mehrwert Glühwein- und Punsch-Check
MWT=open(f"{REPO}/mehrwert/MW14-Gluehwein-Text.txt").read()
posts.append(dict(tag='So',key='MW14',date=f'{TAG}T17:45:00',alt='Der Glühwein- und Punsch-Check: 8 Heißgetränke vom Weihnachtsmarkt mit ca. kcal pro Becher',
  media="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/mehrwert/MW14-Gluehwein.jpg",neu=True,suess=True,kcal=None,rep=None,
  text=MWT.split('BEITRAGSTEXT ====================')[1].split('====================')[0].strip(),
  fc=MWT.split('1. KOMMENTAR ====================')[1].strip()))
# Buch-Rezept 20:15 – Dampfnudeln mit Vanillesoße (1 von 37 aus „Festtagsküche in leicht“, Seite „Festtags-Desserts · 53“), Kommentar wortgleich aus dem Buch
r=G.NEU['DampfnudelnBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(245,10),(k,p)
FC_BUCH="""Dampfnudeln mit Vanillesoße

Dampfnudeln wie bei Oma, mit Skyr im Teig und Vanillesoße ohne Sahne. Oben fluffig, unten knusprig: 245 kcal und 10 g Eiweiß pro Portion statt 450!

Zutaten (8 Dampfnudeln):
• 400 g Dinkelmehl
• ½ Würfel frische Hefe
• 450 ml Milch 1,5 % (150 ml Teig, 300 ml Soße)
• 100 g Skyr
• 1 Ei
• 60 g Erythrit (40 g Teig, 20 g Soße)
• 15 g Butter
• 1 Päckchen Vanillepudding-Pulver
• 150 ml Wasser
• 1 Prise Salz

So geht's:
1. Hefe in 150 ml lauwarmer Milch mit 1 TL Erythrit auflösen. Mit Mehl, Skyr, Ei, restlichem Erythrit (für den Teig) und einer Prise Salz 5 Minuten kneten. Abgedeckt 1 Stunde gehen lassen.
2. Teig in 8 Kugeln teilen und nochmal 20 Minuten gehen lassen.
3. Butter in einer großen Pfanne mit Deckel schmelzen, 150 ml Wasser mit einer Prise Salz dazugeben. Dampfnudeln hineinsetzen, Deckel drauf und bei mittlerer Hitze 20 Minuten garen – Deckel NICHT öffnen, bis es knistert.
4. Für die Soße 300 ml Milch mit Puddingpulver und 20 g Erythrit aufkochen und 1 Minute rühren, mit mehr Milch flüssiger machen. Über die Dampfnudeln geben.

Nährwerte pro Portion: ca. 245 kcal | 10 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='So',key='DampfnudelnBuch',date=f'{TAG}T20:15:00',media=URL.format('G113-DampfnudelnBuch-ohneBox'),alt=G.NAME['DampfnudelnBuch'],
  kcal=k,suess=True,neu=True,rep=None,
  text=f"{k} kcal {r['portion']} {G.EMO['DampfnudelnBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','gta'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='DampfnudelnBuch': assert 'http' not in low and '📖' not in low, p['key']
    if p['key']!='MW14': assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
assert len({p['date'] for p in posts})==len(posts)==20, len(posts)
assert not {p['date'][11:16] for p in posts}&{'09:00','13:00'}
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g113_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Gewürzkuchen (schon eingeplant)','09:00':'süß · Glühwein-Skyr-Käsekuchen mit Spekulatius-Boden · schon eingeplant (dein Wunsch vom 4.12.)',
      '13:00':'TEST 13:00 · Löffel-Cookie aus der Form · schon eingeplant','15:00':'YouTube-Hinweis (schon eingeplant)',
      '18:00':'Reel Nussecken (schon eingeplant)','19:00':'Short (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-So.txt","w") as fh:
    fh.write("SONNTAG 6.12. (2. Advent, Nikolaus) – 20 Rezepte (19 süß + 12:20 herzhafter Weihnachtsmarkt-Klassiker), Mehrwert 17:45, Buch-Rezept 20:15. Jedes Bild ist neu.\n")
    alle=[]
    for p in posts:
        t=p['date'][11:16]
        if p['key']=='MW14': alle.append((t,'Mehrwert · Glühwein- und Punsch-Check (NEU)'))
        elif p['key']=='DampfnudelnBuch': alle.append((t,f"Buch-Rezept Dampfnudeln mit Vanillesoße · {p['kcal']} kcal · Buch-Link im 1. Kommentar (NEU, aus „Festtagsküche in leicht“)"))
        else: alle.append((t,f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}"))
    alle+=[(t,x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-So.txt","w") as fh:
    for p in posts: fh.write(f"===== So {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-So.txt").read())
