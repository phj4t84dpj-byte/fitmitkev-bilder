# -*- coding: utf-8 -*-
# G134 – Do 24.12.2026 (Heiligabend): 18 Boards + Buch 19:45 im neuen Raster (20 Bilder; 16:50 = MW31 „Tausch-Tricks 6: Torten und Cremes“, tools/mw/mw31_board.py).
# Neu ab heute: Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft: 11:55 Döner-Kartoffeln, 12:35 Entenbrust mit Rotkohl, 15:25 Schaschlik, 18:15 Zwiebel-Sahne-Hähnchen, 19:45 Buch Würzfleisch. 11:10 TEST Sachertorte, 13:20 USA-TEST Äpfel im Schlafrock.
# Wiederholte Treffer mit neuem Foto: Pudding-Streusel, Marmorkuchen-Bowl, Döner-Kartoffeln, Zwiebel-Sahne-Hähnchen.
# 19:45 Buch Würzfleisch überbacken (Festtagsküche in leicht; bundle.txt Z. 452–494: 290 kcal · 44 g Eiweiß).
import json, os, re, sys
sys.dont_write_bytecode=True
import g134_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-24'
FR=[('06:00','MaxiKingBowl'),('07:40','SkyrBrot'),('08:25','Himbeertraum'),('09:05','PuddingStreusel'),('09:50','Becherkuchen'),('10:30','MarmorBowl'),('11:10','Sachertorte'),
    ('11:55','DoenerKartoffeln'),('12:35','EntenbrustRotkohl'),('13:20','ApfelSchlafrock'),('14:45','Rehruecken'),('15:25','Schaschlik'),('16:10','CappuccinoKuchen'),
    ('17:35','ZupfkuchenBowl'),('18:15','ZwiebelSahne'),('20:30','Rosenkuchen'),('21:15','Nusstorte'),('22:00','Moehrenkuchen')]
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
posts=[dict(tag='Do',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G134-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (bundle.txt Z. 452–494), ohne Tauschen-Zeile
BK='WuerzfleischBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(290,44),(k,p)
FC_BUCH="""Würzfleisch überbacken

Zartes Hähnchen in cremiger Soße, mit Käse überbacken und mit einem Spritzer Zitrone. Mit Kochcreme statt Sahne.

Zutaten (4 Förmchen, 8–10 Min. bei 220 °C):
• 600 g Hähnchenbrust
• 250 g Champignons
• 1 Zwiebel
• 250 ml Gemüsebrühe
• 200 ml Kochcreme (7 % Fett)
• 1 EL Speisestärke
• 1 Zitrone
• 80 g Reibekäse light
• 1 TL Öl
• Salz, Pfeffer, Paprikapulver
• 1 EL Worcestersauce

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 290 kcal | 44 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk für die Feiertage gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Do',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G134-{BK}-ohneBox'),alt=G.NAME[BK],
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
json.dump(posts,open(f"{D}/out/g134_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Do.txt","w") as fh:
    for p in posts: fh.write(f"===== Do 24.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
