# -*- coding: utf-8 -*-
# G139 – Di 29.12.2026: 18 Boards + Buch 19:45 im Raster mit 20 Bildern
# (14:00 = B2, Buch-Bild zum 30-Tage-Plan, kommt aus dem Buch-Start-Ordner und wartet auf den Link; 07:00/16:50/19:00 = Reels).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft (7 + Buch): 11:10 Mini-Frikadellen (TEST: Silvester-Snack), 11:55 Salami-Pizza, 12:35 Döner, 13:20 Wrap-Auflauf (USA-TEST),
#   15:25 Hawaii-Nudelsalat (Kevs Wunsch: Nudelsalate testen), 17:35 Flammkuchen-Kartoffeln, 18:15 Schinken-Käse-Partybrötchen, 19:45 Buch Raclette.
# Silvester: 09:05 Schoko-Lasagne, 11:10 Mini-Frikadellen, 14:45 Schwarzwälder-Kirsch-Schnitten, 15:25 Hawaii-Nudelsalat, 16:10 Papageienkuchen,
#   18:15 Partybrötchen, 19:45 Raclette.
# 19:45 Buch: Raclette in leicht (Festtagsküche in leicht, S. 25: 485 kcal · 50 g Eiweiß pro Portion), wortgleich aus dem Buch, ohne Tauschen-Zeile.
import json, os, re, sys
sys.dont_write_bytecode=True
import g139_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-29'
FR=[('06:00','FruchtzwergeBowl'),('07:40','Rosinenbroetchen'),('08:25','Rotweinkuchen'),('09:05','SchokoLasagne'),('09:50','AnanasGestuerzt'),('10:30','SpaghettieisBowl'),
    ('11:10','MiniFrikadellen'),('11:55','SalamiPizza'),('12:35','Doener'),('13:20','WrapAuflauf'),
    ('14:45','SchwarzwaelderSchnitten'),('15:25','HawaiiNudelsalat'),('16:10','Papageienkuchen'),('17:35','FlammkuchenKartoffeln'),('18:15','Partybroetchen'),
    ('20:30','GedeckterApfel'),('21:15','TresLeches'),('22:00','Quarkkeulchen')]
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
posts=[dict(tag='Di',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G139-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

# Buch 19:45: wortgleich aus „Festtagsküche in leicht“ (S. 25), ohne Tauschen-Zeile
BK='RacletteBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(485,50),(k,p)
FC_BUCH="""Raclette in leicht

Alles, was du für einen leichten Raclette-Abend brauchst: Pute statt Speck, viel Gemüse und Käse light, der trotzdem schön schmilzt.

Zutaten (4 Personen):
• 720 g kleine festkochende Kartoffeln
• 240 g Käse light in Scheiben (z. B. Raclette light)
• 400 g Putenbrust
• 400 g Champignons
• 2 Paprika (rot & gelb)
• 1 rote Zwiebel
• 200 g Ananas (Dose, im eigenen Saft, abgetropft)
• 4 Gewürzgurken
• 1 TL Öl (für die Grillplatte)
• Paprikapulver, Salz, Pfeffer

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Mein Tipp: Pro Person 60 g Käse reichen völlig, wenn du jede Scheibe halbierst – so wird jedes Pfännchen schön überbacken.

Nährwerte pro Portion: ca. 485 kcal | 50 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🥂 Fingerfood und Fondue für Silvester sind auch drin. Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
assert len(r['schritte'])==4
B=dict(tag='Di',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G139-{BK}-ohneBox'),alt=G.NAME[BK],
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
json.dump(posts,open(f"{D}/out/g139_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Di.txt","w") as fh:
    for p in posts: fh.write(f"===== Di 29.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
