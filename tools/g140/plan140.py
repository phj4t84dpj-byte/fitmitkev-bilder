# -*- coding: utf-8 -*-
# G140 – Mi 30.12.2026: 18 Boards + Buch 19:45 im Raster mit 20 Bildern
# (14:00 = B3 „Eure Fragen“ zum 30-Tage-Plan, kommt aus dem Buch-Start-Ordner; 07:00/16:50/19:00 = Reels: Quarkbällchen, Pizza-Nudelauflauf mit Buch-Ende, Mini-Hörnchen).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft (7 + Buch): 11:10 Budapester Salat (TEST), 11:55 Butter Chicken, 12:35 Lahmacun, 13:20 Gewürzgurken-Dip (USA-TEST), 15:25 Bunter Reissalat,
#   17:35 Djuvec-Auflauf, 18:15 Tortellini-Auflauf (statt Tomate-Mozzarella-Hähnchen, seit Mo 28.12.), 19:45 Buch Pizza-Zupfbrot.
# Silvester: 09:05 Neujahrshörnchen, 11:10 Budapester Salat, 13:20 Gewürzgurken-Dip, 15:25 Reissalat, 16:10 Bayerische Creme, 19:45 Pizza-Zupfbrot.
# 19:45 Buch: Pizza-Zupfbrot (Festtagsküche in leicht, S. 36: 260 kcal · 15 g Eiweiß pro Stück), wortgleich aus dem Buch, ohne Tauschen-Zeile.
# Bilder: seit So 27.12. baut ein HF-Auftrag die Boards (tools/board_job.py) → Links zeigen auf den Datensatz.
import json, os, re, sys
sys.dont_write_bytecode=True
import g140_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards140/{}.jpg"
TAG='2026-12-30'
FR=[('06:00','KnoppersBowl'),('07:40','Laugenbroetchen'),('08:25','Streuseltaler'),('09:05','Eiserkuchen'),('09:50','Quarkstrudel'),('10:30','KaesekuchenBowl'),
    ('11:10','BudapesterSalat'),('11:55','ButterChicken'),('12:35','Lahmacun'),('13:20','GurkenDip'),
    ('14:45','Liebesknochen'),('15:25','Reissalat'),('16:10','BayerischeCreme'),('17:35','DjuvecAuflauf'),('18:15','TortelliniAuflauf'),
    ('20:30','JapanKaesekuchen'),('21:15','Cremeschnitten'),('22:00','Ameisenkuchen')]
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
posts=[dict(tag='Mi',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G140-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (S. 36), ohne Tauschen-Zeile
BK='PizzaZupfbrotBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(260,15),(k,p)
FC_BUCH="""Pizza-Zupfbrot

Schicht für Schicht Pizza zum Abreißen, mit Skyr-Teig ohne Hefe.

Zutaten (8 Stücke):
• 400 g Dinkelmehl
• 250 g Skyr
• 2 EL Olivenöl
• 1 Päckchen Backpulver
• ½ TL Salz
• 3 EL Tomatenmark
• 100 g Putenschinken
• 150 g Mozzarella light
• 2 Knoblauchzehen
• 1 TL Oregano

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Stück: ca. 260 kcal | 15 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🥂 Fingerfood und Fondue für Silvester sind auch drin. Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
assert len(r['schritte'])==4
B=dict(tag='Mi',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G140-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO[BK],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)

GR=frage_test.anwenden(posts,TAG); frage_test.pruefen(posts,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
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
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'mit')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
# Buch-Beitrag: Link genau einmal, nur im 1. Kommentar, keine Verbots-Wörter aus den Buch-Regeln
lowb=(B['text']+B['fc']).lower()
for w in ('€','euro','kilo','verboten','sündigen','durchhalten','brav'): assert w not in lowb,(BK,w)
assert B['fc'].count('📖')==1 and B['fc'].count('http')==1 and 'Tauschen' not in B['fc']
posts.sort(key=lambda p:p['date'])
assert len(posts)==19 and len({p['date'] for p in posts})==19 and not any(p['date'][11:16] in ('14:00','16:50','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g140_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mi.txt","w") as fh:
    for p in posts: fh.write(f"===== Mi 30.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
