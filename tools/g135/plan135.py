# -*- coding: utf-8 -*-
# G135 – Fr 25.12.2026 (1. Weihnachtsfeiertag): 18 Boards + Buch 19:45 im Raster mit 20 Bildern (16:50 = MW32 „Reste-Tricks“, tools/mw/mw32_board.py).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft: 07:40 Frühstücks-Auflauf, 11:55 Pizza-Schnecken, 12:35 Pfirsich-Hähnchen, 18:15 Cheeseburger-Lasagne, 19:45 Buch Schnitzel. 11:10 TEST Heiße-Liebe-Kuchen, 13:20 TEST Engelskuchen.
# Wiederholte Treffer mit neuem Foto: Zimtschnecken-Oats, Yogurette-Bowl, Pizza-Schnecken, Grießbrei-Bowl, Glühweinkuchen.
# 19:45 Buch Schnitzel mit Kartoffelsalat (Wohlfühlküche in leicht; bundle.txt Z. 4470–4510: 455 kcal · 44 g Eiweiß).
import json, os, re, sys
sys.dont_write_bytecode=True
import g135_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-25'
FR=[('06:00','ZimtschneckenOats'),('07:40','FruehstuecksAuflauf'),('08:25','Maulwurfkuchen'),('09:05','Schneekuchen'),('09:50','SchokoSalami'),('10:30','YoguretteBowl'),('11:10','HeisseLiebe'),
    ('11:55','PizzaSchnecken'),('12:35','PfirsichHaehnchen'),('13:20','Engelskuchen'),('14:45','DaimTorte'),('15:25','Butterkekskuchen'),('16:10','Karamellpudding'),
    ('17:35','GriessBowl'),('18:15','CheeseburgerLasagne'),('20:30','AfterEightKuchen'),('21:15','Mandelkuchen'),('22:00','Gluehweinkuchen')]
def kopf(k,lab,emo,frage,tags): return f"{k} kcal {lab} {emo}\n\n{frage}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}"
def build(key):
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,G.macros4)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=kopf(k,lab,G.EMO[key],r['frage'],r['tags']),fc=fc,alt=G.NAME[key],kcal=k,suess=bool(r.get('suess')))
posts=[dict(tag='Fr',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G135-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))
# Buch 19:45: wortgleich aus „Wohlfühlküche in leicht“ (bundle.txt Z. 4470–4510), ohne Tauschen-Zeile
BK='SchnitzelBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(455,44),(k,p)
FC_BUCH="""Schnitzel mit Kartoffelsalat

Knusprig aus dem Ofen statt aus der Pfanne, der Kartoffelsalat mit Skyr statt Mayo.

Zutaten (4 Portionen, 12–15 Min. bei 220 °C Umluft):
• 4 Putenschnitzel (à 125 g)
• 2 Eier
• 30 g Dinkelmehl
• 800 g festkochende Kartoffeln
• 4 Gewürzgurken (ca. 150 g)
• 150 g Skyr
• 1 rote Zwiebel
• 1 EL Senf
• 60 g Semmelbrösel
• 2 TL Öl
• 100 ml Gurkenwasser
• 1 Zitrone
• Salz, Pfeffer

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 455 kcal | 44 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Für den Weihnachtsbesuch fehlt noch eine Kleinigkeit? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Fr',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G135-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO[BK],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
GR=frage_test.anwenden(posts,TAG); frage_test.pruefen(posts,TAG)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!=BK: assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'mit')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
posts.sort(key=lambda p:p['date'])
assert len(posts)==19 and len({p['date'] for p in posts})==19 and not any(p['date'].endswith('T16:50:00') for p in posts)
json.dump(posts,open(f"{D}/out/g135_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Fr.txt","w") as fh:
    for p in posts: fh.write(f"===== Fr 25.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
