# -*- coding: utf-8 -*-
# G137 – So 27.12.2026: 17 Boards + Buch 19:45 im Raster mit 19 Bildern (11:55 bleibt frei: Kevs persönlicher Beitrag zum Buch-Start um 12:00; 14:00 = MW34 „5 Airfryer-Fehler“, tools/mw/mw34_board.py; 16:50 = Reel).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft: 11:10 Back-Camembert aus dem Raclette-Pfännchen (TEST), 12:35 Pizza Hawaii, 13:20 Gefüllte-Paprika-Auflauf (USA-TEST), 15:25 Döner-Kuchen, 17:35 Champignons mit Knoblauchsoße, 18:15 Käse-Lauch-Auflauf, 19:45 Buch Fondue.
# Silvester: 09:50 Sektkuchen, 11:10 Raclette-Pfännchen, 14:45 Mutzen, 16:10 Zitronencreme, 17:35 Champignons, 19:45 Fondue, 21:15 Philadelphia-Torte.
# 19:45 Buch Brühe-Fondue mit 3 Skyr-Dips (Festtagsküche in leicht; bundle.txt Z. 965–1013: 480 kcal · 68 g Eiweiß).
import json, os, re, sys
sys.dont_write_bytecode=True
import g137_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-27'
FR=[('06:00','MonteBowl'),('07:40','Franzbroetchen'),('08:25','Gewuerzkuchen'),('09:05','BunterTeller'),('09:50','Sektkuchen'),('10:30','RaffaelloBowl'),('11:10','CamembertPfaennchen'),
    ('12:35','PizzaHawaii'),('13:20','PaprikaAuflauf'),('14:45','Mutzen'),('15:25','DoenerKuchen'),('16:10','Zitronencreme'),
    ('17:35','Champignons'),('18:15','KaeseLauchAuflauf'),('20:30','Schneewittchen'),('21:15','PhiladelphiaTorte'),('22:00','ApfelOhneMehl')]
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
posts=[dict(tag='So',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G137-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (bundle.txt Z. 965–1013), ohne Tauschen-Zeile
BK='FondueBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(480,68),(k,p)
FC_BUCH="""Brühe-Fondue mit 3 Skyr-Dips

Fleisch und Gemüse in heißer Brühe garen, dazu drei Skyr-Dips. Am Ende hast du noch eine leckere Suppe.

Zutaten (4 Portionen):
• 400 g Rinderhüfte
• 400 g Putenbrust
• 300 g Brokkoli
• 250 g Champignons
• 1 Paprika
• 1,5 l Gemüsebrühe
• 450 g Skyr (für die Dips)
• 2 EL Ketchup light
• 1 TL Honig
• 160 g Baguette
• 1 TL Currypulver
• 1 Bund Schnittlauch & Petersilie, 1 Zehe Knoblauch
• Salz, Pfeffer

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Mein Tipp: Brühe statt Öl spart pro Person locker 300 kcal – und am Ende hast du noch eine leckere Suppe.

Nährwerte pro Portion: ca. 480 kcal | 68 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🥂 Raclette und Fingerfood für Silvester sind auch drin. Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='So',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G137-{BK}-ohneBox'),alt=G.NAME[BK],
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
assert len(posts)==18 and len({p['date'] for p in posts})==18 and not any(p['date'][11:16] in ('11:55','14:00','16:50') for p in posts)
json.dump(posts,open(f"{D}/out/g137_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-So.txt","w") as fh:
    for p in posts: fh.write(f"===== So 27.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
