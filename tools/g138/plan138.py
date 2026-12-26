# -*- coding: utf-8 -*-
# G138 – Mo 28.12.2026: 17 Boards + K1 (18:15, Rezept aus dem 30-Tage-Plan) + Buch 19:45 im Raster mit 20 Bildern
# (14:00 = B1, Buch-Bild zum 30-Tage-Plan, kommt aus dem Buch-Start-Ordner; 16:50 = Reel).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft (6 + Buch): 11:10 Gefüllte Eier (TEST), 11:55 Cheeseburger-Auflauf, 12:35 Hähnchen-Käse-Taschen, 15:25 Gyros-Kartoffel-Auflauf,
#   17:35 Hot-Dog-Auflauf, 18:15 K1 Pizza-Nudelauflauf, 19:45 Buch Laugenkonfekt, 21:15 Herzhafte Pfannkuchen (TEST: herzhaft am späten Abend).
# Silvester: 09:05 Fanta-Kuchen, 10:30 Berliner-Bowl, 11:10 Gefüllte Eier, 12:35 Hähnchen-Käse-Taschen, 14:45 Schmalzkuchen, 19:45 Laugenkonfekt.
# 13:20 USA-TEST: Skyr-Käsekuchen aus 4 Zutaten.
# K1 18:15: wortgleich aus „Satt durch den Januar“ (Tag 17, S. 193–195: 410 kcal · 32 g Eiweiß), Buch-Zeile am Ende des 1. Kommentars.
#   Der Link kommt erst hinein, wenn die Verkaufsseite online und geprüft ist (LINK_PLAN).
# 19:45 Buch: Laugenkonfekt mit Käse (Festtagsküche in leicht, S. 37: 45 kcal · 3 g Eiweiß pro Stück).
import json, os, re, sys
sys.dont_write_bytecode=True
import g138_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-28'
LINK_PLAN='https://fitmitkev.de/plan/'
FR=[('06:00','PinguiBowl'),('07:40','Eiweissbrot'),('08:25','Zitronenkuchen'),('09:05','FantaKuchen'),('09:50','BountyKuchen'),('10:30','BerlinerBowl'),
    ('11:10','GefuellteEier'),('11:55','CheeseburgerAuflauf'),('12:35','HaehnchenTaschen'),('13:20','SkyrKaesekuchen'),
    ('14:45','Schmalzkuchen'),('15:25','GyrosAuflauf'),('16:10','KalterHund'),('17:35','HotDogAuflauf'),
    ('20:30','Stracciatella'),('21:15','Pfannkuchen'),('22:00','Rotkaeppchen')]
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
posts=[dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G138-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

# K1 18:15: Pizza-Nudelauflauf, wortgleich aus „Satt durch den Januar“ (Tag 17, S. 193–195). Normales Rezeptbild, Buch-Zeile am Ende.
K1='PizzaNudelauflauf'
r=G.ALLE[K1]; k,p,c,f=G.macros4(r); assert (k,p)==(410,32),(k,p)
FC_K1="""Pizza-Nudelauflauf

Vollkornnudeln mit Schinken, Champignons und Paprika in Tomatensoße, mit Käse überbacken.

Zutaten (2 Portionen):
• 125 g Vollkorn-Nudeln
• 100 g Putenschinken
• 100 g Champignons
• 1 kleine Paprika
• 250 g passierte Tomaten
• 75 g Skyr
• 50 g geriebener Käse light
• Salz, Pfeffer, Oregano, Knoblauchpulver

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Mein Tipp: Koch die Nudeln nicht ganz gar. Sie ziehen im Ofen Soße und werden dort fertig. Sonst sind sie am Ende zu weich.

Nährwerte pro Portion: ca. 410 kcal | 32 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']
# Buch-Zeile: der Name des Plans bleibt mit echten Nullen (wie in allen Buch-Beiträgen), deshalb erst nach schutz.kommentar anhängen
ZEILE_K1=f"\n\n📖 Dieses Rezept ist Tag 17 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: {LINK_PLAN}"
assert len(r['schritte'])==4
A=dict(tag='Mo',key=K1,date=f'{TAG}T18:15:00',media=URL.format(f'G138-{K1}-ohneBox'),alt=G.NAME[K1],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO[K1],r['frage'],r['tags']),fc=FC_K1)
A['text']=schutz.beitrag(A['text']); A['fc']=schutz.kommentar(tausch.einsetzen(A['fc']))+ZEILE_K1; posts.append(A)

# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (S. 37), ohne Tauschen-Zeile
BK='LaugenkonfektBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(45,3),(k,p)
FC_BUCH="""Laugenkonfekt mit Käse

Kleine Laugenhappen mit Käse, aus Skyr-Teig ohne Hefe. Eine ganze Handvoll hat weniger Kalorien als eine Brezel.

Zutaten (32 Stück):
• 300 g Dinkelmehl
• 300 g Skyr
• 2 TL Backpulver
• 1 TL Salz + grobes Salz
• 3 EL Natron (für die Lauge)
• 60 g Reibekäse light

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Stück: ca. 45 kcal | 3 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🥂 Fingerfood und Raclette für Silvester sind auch drin. Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
assert len(r['schritte'])==4
B=dict(tag='Mo',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G138-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO[BK],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)

GR=frage_test.anwenden(posts,TAG); frage_test.pruefen(posts,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc'].replace(ZEILE_K1,'')), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in VERBOTEN: assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    for m in re.finditer(r'wie früher|wie bei oma|wie sie früher',low): assert 'in leicht' in low[m.start():m.start()+120], (p['key'],'wie früher ohne „in leicht“')
    if p['key'] not in (BK,K1): assert 'http' not in low and '📖' not in low, p['key']
    assert 'http' not in p['text'].lower() and '📖' not in p['text'], p['key']          # Buch-Link nur im 1. Kommentar
    assert 'Eiweiß' not in p['text'], (p['key'],'Eiweiß-Zahl im Beitragstext')
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'mit')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
# Buch-Regeln für K1 (30-Tage-Plan): kein Preis, kein Kilo-Versprechen, keine Verbots-Wörter
lowk=(A['text']+A['fc']).lower()
for w in ('€','euro','kilo','verboten','sündigen','durchhalten','brav','statt 8'): assert w not in lowk,(K1,w)
assert A['fc'].rstrip().endswith(LINK_PLAN) and A['fc'].count('📖')==1
posts.sort(key=lambda p:p['date'])
assert len(posts)==19 and len({p['date'] for p in posts})==19 and not any(p['date'][11:16] in ('14:00','16:50') for p in posts)
json.dump(posts,open(f"{D}/out/g138_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mo.txt","w") as fh:
    for p in posts: fh.write(f"===== Mo 28.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
