# -*- coding: utf-8 -*-
# G131 – Mo 21.12.2026: 18 Boards + Buch 19:45 im 20er-Raster (16:50 = MW27 „3 Tage, 3 Frühstücke“ 474412079, schon eingeplant).
# Herzhaft: 11:10 TEST Zucchini-Hüttenkäse-Auflauf, 11:55 Kartoffel-Hack-Auflauf, 15:25 Maultaschen-Auflauf, 18:15 Königsberger Klopse, 19:45 Buch Paprika-Rahmhähnchen, 21:15 Fladenbrot aus 2 Zutaten.
# 19:45 Buch Paprika-Rahmhähnchen mit Reis (Wohlfühlküche in leicht, Schnell aus der Pfanne · 35; bundle.txt ~Z. 4904–4940: 430 kcal · 40 g Eiweiß statt 700).
import json, os, re, sys
sys.dont_write_bytecode=True
import g131_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-21'
FR=[('06:00','BakedOats'),('07:40','KaesekuchenOhneBoden'),('08:25','Donuts'),('09:05','Nussecken'),('09:50','Puddingbrezel'),('11:10','ZucchiniAuflauf'),
    ('11:55','KartoffelHackAuflauf'),('12:35','BlitzKaesekuchen'),('13:20','FrenchToast'),('14:45','RocherKuchen'),('15:25','Maultaschen'),('16:10','ApfelZimtMuffins'),
    ('17:35','KokosMandelTiramisu'),('18:15','KoenigsbergerKlopse'),('20:30','Spritzkuchen'),('21:15','KFFladen'),('22:00','LebkBrownies'),('22:45','Rumkugeln')]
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
posts=[dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G131-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Wohlfühlküche in leicht“, Schnell aus der Pfanne · 35 (bundle.txt ~Z. 4904–4940)
BK='PaprikaRahmBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(430,40),(k,p)
FC_BUCH="""Paprika-Rahmhähnchen mit Reis

Skyr und etwas Kochcreme machen die Paprikasoße cremig, dazu Reis.

Zutaten (4 Portionen, ca. 30 Min.):
• 500 g Hähnchenbrust
• 2 Paprika (rot und gelb)
• 1 Zwiebel
• 200 g Skyr
• 100 ml Kochcreme (7 % Fett)
• 200 ml Hühnerbrühe
• 2 TL Paprikapulver (edelsüß)
• 240 g Reis (roh)
• Salz, Pfeffer, 1 TL Speisestärke

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

So geht's auch: Senf-Rahmhähnchen – Paprika und Paprikapulver weglassen, dafür 2 EL mittelscharfen Senf und 1 TL Honig in die Soße rühren (ca. 420 kcal pro Portion).

Nährwerte pro Portion: ca. 430 kcal | 40 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Mo',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G131-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO[BK],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!=BK: assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==3 and '?' in p['text'].split('\n\n')[1], p['key']      # Frage auch im Beitragstext
posts.sort(key=lambda p:p['date'])
assert len(posts)==19 and len({p['date'] for p in posts})==19 and not any(p['date'].endswith('T16:50:00') for p in posts)
json.dump(posts,open(f"{D}/out/g131_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mo.txt","w") as fh:
    for p in posts: fh.write(f"===== Mo 21.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
