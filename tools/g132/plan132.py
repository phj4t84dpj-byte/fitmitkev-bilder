# -*- coding: utf-8 -*-
# G132 – Di 22.12.2026: 18 Boards + Buch 19:45 im 20er-Raster (16:50 = MW29 „Tausch-Tricks 4: Nachtisch“, tools/mw/mw29_board.py).
# Neue Regel ab heute (Kev 20.12., 17:52): 22:00 Bowl „nur für dich“, 22:45 herzhafter Auflauf. 20:30 Waffeln statt Windbeutel (Windbeutel lief 12.12. als Buch-Rezept → 14-Tage-Regel).
# Herzhaft: 11:10 TEST Kartoffelsalat mit Würstchen, 11:55 Currywurst-Auflauf, 13:20 Ofen-Nachos, 18:15 Schichtsalat, 19:45 Buch Mini-Cheeseburger, 22:45 Gefüllte Pfannkuchen.
# 19:45 Buch Mini-Cheeseburger (Festtagsküche in leicht, Fingerfood fürs Buffet · 43; bundle.txt ~Z. 1505–1545: 185 kcal · 18 g Eiweiß).
import json, os, re, sys
sys.dont_write_bytecode=True
import g132_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-22'
FR=[('06:00','KirschStreuselBowl'),('07:40','SchokoMousse'),('08:25','Butterkuchen'),('09:05','KokosWoelkchen'),('09:50','Selterskuchen'),('11:10','Kartoffelsalat'),
    ('11:55','CurrywurstAuflauf'),('12:35','Schwimmbadtorte'),('13:20','OfenNachos'),('14:45','SpekSahnetorte'),('15:25','Traenenkuchen'),('16:10','SchokoOhneMehl'),
    ('17:35','Milchreis'),('18:15','Schichtsalat'),('20:30','Waffeln'),('21:15','FrankfurterKranz'),('22:00','BratapfelBowl'),('22:45','HackPfannkuchen')]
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
posts=[dict(tag='Di',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G132-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“, Fingerfood fürs Buffet · 43 (bundle.txt ~Z. 1505–1545)
BK='MiniCheeseburgerBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(185,18),(k,p)
FC_BUCH="""Mini-Cheeseburger (Sliders)

Krosse Mini-Patties, geschmolzener Käse und eine cremige Burgersoße aus Skyr.

Zutaten (6 Sliders, 15 Min.):
• 300 g Rinderhack (5 % Fett)
• 6 Mini-Burgerbrötchen
• 3 Scheiben Cheddar light
• 2 Gewürzgurken
• ½ rote Zwiebel
• 100 g Skyr (Soße & Dip)
• 1 EL Ketchup light
• 1 TL Senf
• Salz, Pfeffer

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Slider: ca. 185 kcal | 18 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Di',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G132-{BK}-ohneBox'),alt=G.NAME[BK],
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
json.dump(posts,open(f"{D}/out/g132_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Di.txt","w") as fh:
    for p in posts: fh.write(f"===== Di 22.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
