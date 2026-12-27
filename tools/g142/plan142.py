# -*- coding: utf-8 -*-
# G142 – Fr 1.1.2027 (Neujahr): 17 Boards + Buch-Rezept K4 um 09:05 im Raster mit 20 Bildern
# (09:50 = Mehrwert MW35 „Tausch-Tricks 7: Katerfrühstück“, 11:55 bleibt für Kevs persönlichen Beitrag P2 um 12:00 frei; 07:00, 16:50 und 19:00 = Reels).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft (8 + Buch): 09:05 Bauernfrühstück (Buch „Satt durch den Januar“, Tag 12, S. 139–141: 470 kcal · 33 g, im Buch kein Vergleichswert → keiner auf dem Bild), 11:10 Frühstücks-Pizza (TEST),
#   12:35 Raclette-Auflauf (Reste), 13:20 Gefüllte Muschelnudeln (USA-TEST), 15:25 Handbrot, 17:35 Schupfnudel-Auflauf mit Sauerkraut, 18:15 Hähnchen-Curry, 19:45 Blumenkohl-Hack-Auflauf (zwei Aufläufe mit Käsefäden nicht direkt nacheinander), 22:00 Gnocchi-Pfanne.
# Neujahr: 07:40 Glücksklee-Brötchen, 10:30 Mozartkugel-Bowl (Neujahrskonzert), 17:35 Sauerkraut bringt Glück, 21:15 Müsliriegel für die erste Arbeitswoche.
# Bilder: Fotos über Hugging Face (Z-Image), Boards über tools/board_job.py → Links zeigen auf den Datensatz.
import json, os, re, sys
sys.dont_write_bytecode=True
import g142_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards142/{}.jpg"
TAG='2027-01-01'
FR=[('06:00','ZitronenBowl'),('07:40','KleeBroetchen'),('08:25','HimbeerSkyr'),('10:30','MozartBowl'),
    ('11:10','FruehstuecksPizza'),('12:35','RacletteAuflauf'),('13:20','Muschelnudeln'),('14:00','SnickersKuchen'),
    ('14:45','StachelbeerBaiser'),('15:25','Handbrot'),('16:10','NougatMousse'),('17:35','SchupfnudelAuflauf'),('18:15','Curry'),
    ('19:45','BlumenkohlAuflauf'),('20:30','KirschVersunken'),('21:15','Muesliriegel'),('22:00','GnocchiPfanne')]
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
posts=[dict(tag='Fr',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G142-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

# K4 um 09:05: wortgleich aus „Satt durch den Januar“ (Tag 12, S. 139–141), Zeile zum 30-Tage-Plan im 1. Kommentar
BK='BauernfruehstueckBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(470,33) and len(r['schritte'])==4
FC_BUCH=f"""Bauernfrühstück

{r['intro']}

Zutaten (2 Portionen):
• 500 g gekochte Kartoffeln vom Vortag
• 5 Eier (Größe M)
• 100 g Putenschinken
• 1 Zwiebel
• 1 TL Öl
• ½ Bund Schnittlauch
• Salz, Pfeffer

🔄 Tauschen: Statt Putenschinken geht magerer Kochschinken (gleiche Menge).

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+f"""

Mein Tipp: {r['tipp']}

Nährwerte pro Portion: ca. 470 kcal | 33 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

{r['frage']}

📖 Dieses Rezept ist Tag 12 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: https://fitmitkev.de/plan/"""
B=dict(tag='Fr',key=BK,date=f'{TAG}T09:05:00',media=URL.format(f'G142-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=f"470 kcal pro Portion 🍳\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']).replace('3O-Tage-Plan','30-Tage-Plan'); posts.append(B)

OB=[p for p in posts if p['key']!=BK]; GR=frage_test.anwenden(OB,TAG); frage_test.pruefen(OB,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen','silvester')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in VERBOTEN: assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    for m in re.finditer(r'wie früher|wie bei oma|wie sie früher',low): assert 'in leicht' in low[m.start():m.start()+120], (p['key'],'wie früher ohne „in leicht“')
    if p['key']!=BK: assert 'http' not in low and '📖' not in low, p['key']
    assert 'http' not in p['text'].lower() and '📖' not in p['text'], p['key']          # Buch-Link nur im 1. Kommentar
    assert 'Eiweiß' not in p['text'], (p['key'],'Eiweiß-Zahl im Beitragstext')
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'ohne')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
# Buch-Beitrag: Link genau einmal, nur im 1. Kommentar, keine Verbots-Wörter aus den Buch-Regeln
lowb=(B['text']+B['fc']).lower()
for w in ('€','euro','kilo','verboten','sündigen','durchhalten','brav','statt 4','statt 5','statt 6','statt 7','statt 8','statt 9'): assert w not in lowb,(BK,w)
assert B['fc'].count('📖')==1 and B['fc'].count('http')==1 and B['fc'].rstrip().endswith('https://fitmitkev.de/plan/')
posts.sort(key=lambda p:p['date'])
assert len(posts)==18 and len({p['date'] for p in posts})==18 and not any(p['date'][11:16] in ('09:50','11:55','16:50','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g142_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Fr.txt","w") as fh:
    for p in posts: fh.write(f"===== Fr 1.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
