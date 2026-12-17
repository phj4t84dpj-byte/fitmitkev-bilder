# -*- coding: utf-8 -*-
# G125 – Mo 14.12.: Aufstockung auf 20 Bildbeiträge (Kev, Dialog „Alle gleichmäßig neu“). 5 neue Boards + Eiweißbrot aus G122.
import json, os, re, sys
import g125_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-15'
DO=[('07:40','Laugenbroetchen'),('08:25','SpekOats'),('09:05','SpekSkyr'),('09:50','KalterHundBowl'),('11:10','Ameisenkuchen'),('11:55','SalamiPizza'),
    ('12:35','Rotweinkuchen'),('13:20','TresLeches'),('14:45','JapanKaesekuchen'),('15:25','Doener'),('16:10','Zimtschnecken'),('17:35','BratapfelSkyrKuchen'),
    ('18:15','ChiliKartoffeln'),('20:30','ApfelkuchenBlech'),('21:15','Amerikaner'),('22:00','SchokoKaesekuchen'),('22:45','Kaiserschmarrn')]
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
posts=[dict(tag='Di',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G125-{key}-ohneBox'),**build(key)) for zeit,key in DO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“, Fingerfood fürs Buffet · 39 (bundle.txt ~Z. 1384–1430)
r=G.ALLE['HackSchneckenBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(160,13)
FC_BUCH="""Hackfleisch-Schnecken aus Skyr-Teig

Herzhafte Schnecken mit Hackfleisch, Paprika und Käse. Lassen sich gut vorbereiten und einfrieren.

Zutaten (12 Schnecken):
• 300 g Dinkelmehl
• 300 g Skyr
• 2 TL Backpulver
• 300 g Rinderhack (5 % Fett)
• 1 Zwiebel
• 150 g passierte Tomaten
• 1 rote Paprika
• 80 g Reibekäse light
• 1 TL Paprikapulver
• Salz, Pfeffer
• 1 TL Salz

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Schnecke: ca. 160 kcal | 13 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Di',key='HackSchneckenBuch',date=f'{TAG}T19:45:00',media=URL.format('G125-HackSchneckenBuch-ohneBox'),alt=G.NAME['HackSchneckenBuch'],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO['HackSchneckenBuch'],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='HackSchneckenBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g125_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Di.txt","w") as fh:
    for p in posts: fh.write(f"===== Di {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
