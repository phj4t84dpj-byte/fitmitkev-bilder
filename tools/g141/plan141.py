# -*- coding: utf-8 -*-
# G141 – Do 31.12.2026 (Silvester): 18 Boards + Buch-Rezept K3 um 18:15 im Raster mit 20 Bildern
# (14:00 = M1 „5 Tausche hinter meinen Rezepten“, kommt aus /home/claude/ws/m1; 07:00 = Reel Cordon-Bleu-Auflauf; 16:50 und 19:00 bleiben am Silvesterabend frei).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft (9 + Buch): 11:10 Schinkenroellchen (TEST), 11:55 Hackbällchen Toskana, 12:35 Gyros-Lasagne, 13:20 Hähnchen-Käse-Dip (USA-TEST), 15:25 Käsestangen, 17:35 Rösti-Auflauf,
#   18:15 Crispy Chicken Burger (Buch „Satt durch den Januar“, Tag 27, S. 278–280: 405 kcal · 42 g, im Buch kein Vergleichswert → keiner auf dem Bild), 19:45 Carbonara, 22:00 Bami Goreng.
# Silvester: 08:25 Berliner-Muffins, 11:10 Schinkenroellchen, 13:20 Dip, 15:25 Käsestangen, 16:10 Sektcreme · für den Neujahrsmorgen: 21:15 Bircher Müsli.
# Bilder: Fotos über Hugging Face (Z-Image), Boards über tools/board_job.py → Links zeigen auf den Datensatz.
import json, os, re, sys
sys.dont_write_bytecode=True
import g141_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards141/{}.jpg"
TAG='2026-12-31'
FR=[('06:00','SchokokussBowl'),('07:40','Quarktaschen'),('08:25','BerlinerMuffins'),('09:05','Granatsplitter'),('09:50','SoleroKuchen'),('10:30','OreoBowl'),
    ('11:10','Schinkenroellchen'),('11:55','HackbaellchenToskana'),('12:35','GyrosLasagne'),('13:20','HaehnchenDip'),
    ('14:45','Himmelstorte'),('15:25','Kaesestangen'),('16:10','Sektcreme'),('17:35','RoestiAuflauf'),
    ('19:45','Carbonara'),('20:30','Dampfnudeln'),('21:15','BircherMuesli'),('22:00','BamiGoreng')]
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
posts=[dict(tag='Do',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G141-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

# K3 um 18:15: wortgleich aus „Satt durch den Januar“ (Tag 27, S. 278–280), Zeile zum 30-Tage-Plan im 1. Kommentar
BK='CrispyBurgerBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(405,42) and len(r['schritte'])==4
FC_BUCH=f"""Crispy Chicken Burger

{r['intro']}

Zutaten (2 Portionen):
• 2 Vollkorn-Burgerbrötchen
• 250 g Hähnchenbrust
• 1 Ei (Größe M)
• 30 g zarte Haferflocken
• 2 Blätter Salat
• 50 g Skyr
• ½ TL Senf
• 1 Tomate
• ½ Salatgurke
• ½ TL Paprikapulver, 1 Prise Knoblauchpulver, Salz, Pfeffer

🔄 Tauschen: Statt Skyr geht Magerquark (gleiche Menge).

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+f"""

Mein Tipp: {r['tipp']}

Nährwerte pro Portion: ca. 405 kcal | 42 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

{r['frage']}

📖 Dieses Rezept ist Tag 27 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: https://fitmitkev.de/plan/"""
B=dict(tag='Do',key=BK,date=f'{TAG}T18:15:00',media=URL.format(f'G141-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=f"405 kcal pro Burger 🍔\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']).replace('3O-Tage-Plan','30-Tage-Plan'); posts.append(B)

OB=[p for p in posts if p['key']!=BK]; GR=frage_test.anwenden(OB,TAG); frage_test.pruefen(OB,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen')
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
for p in posts:                                            # im Rezept steht die Zahl der Scheiben, auf der Kachel reicht das Gewicht
    if p['key']=='Schinkenroellchen': assert '2OO g Kochschinken (mager)' in p['fc']; p['fc']=p['fc'].replace('2OO g Kochschinken (mager)','2OO g Kochschinken (mager, 8 Scheiben)')
posts.sort(key=lambda p:p['date'])
assert len(posts)==19 and len({p['date'] for p in posts})==19 and not any(p['date'][11:16] in ('14:00','16:50','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g141_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Do.txt","w") as fh:
    for p in posts: fh.write(f"===== Do 31.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
