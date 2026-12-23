# -*- coding: utf-8 -*-
# G136 – Sa 26.12.2026 (2. Weihnachtsfeiertag): 18 Boards + Buch 19:45 im Raster mit 20 Bildern (16:50 = MW33 „Raclette-Ideen“, tools/mw/mw33_board.py).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhafte Hauptgerichte (Go B vom 22.12.): 11:55 Currywurst-Nudelauflauf, 12:35 Ofenkartoffel, 13:20 Kroketten-Auflauf (USA-TEST), 17:35 Gyros-Bowl, 18:15 Raclette vom Blech, 19:45 Buch Spätzle.
# Silvester: 07:40 Käse-Schinken-Waffeln, 09:05 Eisbombe, 09:50 Schoko-Bananen-Pfännchen, 11:10 Käseigel (TEST), 15:25 Nudelsalat, 16:10 Schoko-Fondue, 16:50 MW33, 18:15 Raclette vom Blech.
# 19:45 Buch Skyr-Spätzle mit Champignon-Rahmsoße (Festtagsküche in leicht; bundle.txt Z. 758–790: 385 kcal · 25 g Eiweiß).
import json, os, re, sys
sys.dont_write_bytecode=True
import g136_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-26'
FR=[('06:00','MilchschnitteBowl'),('07:40','KaeseSchinkenWaffeln'),('08:25','PfannkuchenTorte'),('09:05','Eisbombe'),('09:50','SchokoBananen'),('10:30','TiramisuBowl'),('11:10','Kaeseigel'),
    ('11:55','CurrywurstNudel'),('12:35','Ofenkartoffel'),('13:20','KrokettenAuflauf'),('14:45','WindbeutelTorte'),('15:25','NudelsalatNacht'),('16:10','Schokofondue'),
    ('17:35','GyrosBowl'),('18:15','RacletteBlech'),('20:30','Bananenschnitten'),('21:15','Obstboden'),('22:00','Nusszopf')]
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
posts=[dict(tag='Sa',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G136-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (bundle.txt Z. 758–790), ohne Tauschen-Zeile
BK='SpaetzleBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(385,25),(k,p)
FC_BUCH="""Skyr-Spätzle mit Champignon-Rahmsoße

Selbst gemachte Spätzle mit Skyr im Teig, dazu eine cremige Champignon-Rahmsoße ganz ohne Sahne.

Zutaten (4 Portionen):
• 300 g Dinkelmehl
• 350 g Skyr (200 g Teig, 150 g Soße)
• 2 Eier
• 50 ml Milch (1,5 %)
• 400 g Champignons
• 1 Zwiebel
• 200 ml Gemüsebrühe
• 1 Bund Petersilie
• Salz, Pfeffer
• 1 TL Öl

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 385 kcal | 25 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🥂 Raclette, Fondue und Fingerfood für Silvester sind auch drin. Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Sa',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G136-{BK}-ohneBox'),alt=G.NAME[BK],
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
json.dump(posts,open(f"{D}/out/g136_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Sa.txt","w") as fh:
    for p in posts: fh.write(f"===== Sa 26.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
