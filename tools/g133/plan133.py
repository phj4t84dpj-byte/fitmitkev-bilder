# -*- coding: utf-8 -*-
# G133 – Mi 23.12.2026: 18 Boards + Buch 19:45 im 20er-Raster (16:50 = MW30 „Tausch-Tricks 5: Raclette“, tools/mw/mw30_board.py).
# Freigabe A (Kev 22.12., 00:51): 3–4 Rezepte mit früherem Treffer → 11:55 Lasagne, 15:25 Eiersalat, 18:15 Pizza-Kartoffeln, 22:45 Gebratener Reis.
# Herzhaft: 11:10 TEST Weihnachtssalat, 11:55 Lasagne, 13:20 Toast-Hawaii-Auflauf, 15:25 Eiersalat, 18:15 Pizza-Kartoffeln, 19:45 Buch Schweinefilet, 22:45 Gebratener Reis.
# 19:45 Buch Schweinefilet im Speckmantel mit Pfeffer-Rahmsoße (Festtagsküche in leicht; bundle.txt Z. 676–722: 395 kcal · 50 g Eiweiß).
import json, os, re, sys
sys.dont_write_bytecode=True
import g133_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-23'
FR=[('06:00','MohnkuchenBowl'),('07:40','Milchbroetchen'),('08:25','ColaKuchen'),('09:05','LastMinutePlaetzchen'),('09:50','LPGKuchen'),('11:10','Weihnachtssalat'),
    ('11:55','Lasagne'),('12:35','LotusTiramisu'),('13:20','ToastHawaiiAuflauf'),('14:45','SpekulatiusMousse'),('15:25','Eiersalat'),('16:10','Baumstamm'),
    ('17:35','Herrencreme'),('18:15','PizzaKartoffeln'),('20:30','ApfelCrumble'),('21:15','Eierlikoerkuchen'),('22:00','TwixBowl'),('22:45','GebratenerReis')]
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
posts=[dict(tag='Mi',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G133-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (bundle.txt Z. 676–722)
BK='SchweinefiletBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(395,50),(k,p)
FC_BUCH="""Schweinefilet im Speckmantel mit Pfeffer-Rahmsoße

Zartes Schweinefilet im knusprigen Speckmantel, dazu grüne Bohnen und eine Pfeffer-Rahmsoße mit Kochcreme.

Zutaten (4 Portionen, 15–18 Min. bei 180 °C):
• 800 g Schweinefilet (2 Stück)
• 8 Scheiben Frühstücksspeck (ca. 80 g)
• 600 g grüne Bohnen (frisch oder TK)
• 1 Zwiebel
• 200 ml Kochcreme (7 % Fett)
• 200 ml Gemüsebrühe
• 1 EL grüner Pfeffer (eingelegt)
• 1 TL Senf
• 1 TL Speisestärke
• 1 TL Öl
• Salz, Pfeffer

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 395 kcal | 50 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Mi',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G133-{BK}-ohneBox'),alt=G.NAME[BK],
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
json.dump(posts,open(f"{D}/out/g133_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mi.txt","w") as fh:
    for p in posts: fh.write(f"===== Mi 23.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
