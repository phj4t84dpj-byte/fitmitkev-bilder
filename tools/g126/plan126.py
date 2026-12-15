# -*- coding: utf-8 -*-
# G126 – Mi 16.12.2026: 19 Boards im 20er-Raster (16:50 = Mehrwert MW23 extra). 11:10 TEST Spaghettieis-Kuchen, 13:20 USA-TEST Lebkuchen-Käsekuchen-Schnitten, 19:45 Buch Butter Chicken (Wohlfühlküche S. 35).
import json, os, re, sys
import g126_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-16'
DO=[('06:00','LebkuchenBowl'),('07:40','Apfeltaschen'),('08:25','Butterstollen'),('09:05','BienenstichBowl'),('09:50','Kirschmichel'),('11:10','Spaghettieis'),
    ('11:55','GyrosLasagne'),('12:35','Lahmacun'),('13:20','LebkuchenKaesekuchen'),('14:45','Nusskuchen'),('15:25','LinzerTorte'),('16:10','Dominosteine'),
    ('17:35','SchwarzwaelderBowl'),('18:15','CordonBleuAuflauf'),('20:30','WeihnachtsMarmor'),('21:15','KokosSchneebaelle'),('22:00','SchwarzWeiss'),('22:45','Marzipankartoffeln')]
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
posts=[dict(tag='Mi',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G126-{key}-ohneBox'),**build(key)) for zeit,key in DO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Wohlfühlküche in leicht“, Schnell aus der Pfanne · 35 (buch.txt ~Z. 4877–4905)
r=G.ALLE['ButterChickenBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(445,48),(k,p)
FC_BUCH="""Butter Chicken mit Reis

Mit einem Zehntel der Butter: Skyr und leichte Kochcreme machen die Soße cremig, die Gewürze bleiben gleich.

Zutaten (3 Portionen):
• 500 g Hähnchenbrust
• 150 g Skyr
• 400 g passierte Tomaten
• 100 ml Kochcreme (7 % Fett)
• 1 Zwiebel
• 3 Zehen Knoblauch
• 2 TL Currypulver
• 10 g Butter
• 1 TL Paprikapulver, ½ TL Kreuzkümmel, Salz, Pfeffer, etwas Ingwer
• 100 g Reis (roh)

So geht's:
1. Reis nach Packung kochen. Hähnchen würfeln, mit Curry, Paprika, Kreuzkümmel, Salz und Pfeffer mischen und in der Butter scharf anbraten, herausnehmen.
2. Zwiebel, Knoblauch und Ingwer in derselben Pfanne anschwitzen, passierte Tomaten zugeben und 5 Minuten köcheln.
3. Kochcreme und Skyr einrühren, Hähnchen zurück in die Soße geben und 5 Minuten ziehen lassen. Mit dem Reis servieren.

Nährwerte pro Portion: ca. 445 kcal | 48 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Mi',key='ButterChickenBuch',date=f'{TAG}T19:45:00',media=URL.format('G126-ButterChickenBuch-ohneBox'),alt=G.NAME['ButterChickenBuch'],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO['ButterChickenBuch'],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='ButterChickenBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g126_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mi.txt","w") as fh:
    for p in posts: fh.write(f"===== Mi {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
