# -*- coding: utf-8 -*-
# G128 – Fr 18.12.2026: 19 Boards im 20er-Raster (16:50 = Mehrwert MW25 „Tausch-Tricks 2“ extra, tools/mw/mw25_posts.json).
# Erster Tag nach Kevs Entscheidungen vom 16.12.: 4 herzhafte Imbiss-Klassiker (07:40 Handbrot, 11:55 Langos, 15:25 Würstchen im Schlafrock, 18:15 Smash-Burger-Wrap), ein Plätzchen-Beitrag weniger.
# 11:10 TEST Yes-Törtchen, 13:20 USA-Platz New York Cheesecake, 16:10 Nougat-Mousse (Variante der Schokomousse vom 8.12., frühestens 10 Tage danach),
# 19:45 Buch Käse-Tannenbaum zum Zupfen (Festtagsküche in leicht, Fingerfood fürs Buffet · 35).
import json, os, re, sys
import g128_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-18'
FR=[('06:00','KipferlBowl'),('07:40','Handbrot'),('08:25','Apfelpfannkuchen'),('09:05','ZitronenBowl'),('09:50','Churros'),('11:10','YesToertchen'),
    ('11:55','Langos'),('12:35','HimbeerSkyr'),('13:20','NYCheesecake'),('14:45','Zebrakuchen'),('15:25','Schlafrock'),('16:10','NougatMousse'),
    ('17:35','BaumkuchenBowl'),('18:15','SmashWrap'),('20:30','QuarkWoelkchen'),('21:15','Haselnussmakronen'),('22:00','Tannenbaum'),('22:45','SchokoKipferl')]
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
posts=[dict(tag='Fr',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G128-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Festtagsküche in leicht“, Fingerfood fürs Buffet · 35 (bundle.txt ~Z. 1198–1245)
r=G.ALLE['KaeseTannenbaumBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(205,11),(k,p)
FC_BUCH="""Käse-Tannenbaum zum Zupfen

26 Teigbällchen mit Mozzarella-Kern, zum Tannenbaum gestapelt und mit Kräuterbutter bestrichen. Warm zupfen, der Käse zieht Fäden.

Zutaten (8 Portionen):
• 300 g Dinkelmehl
• 300 g Skyr
• 2 TL Backpulver
• 125 g Mozzarella light
• 30 g Butter (geschmolzen)
• 2 Zehen Knoblauch
• 1 Bund Petersilie
• 1 TL Salz
• 1 Scheibe Käse light (für den Stern)

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 205 kcal | 11 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Fr',key='KaeseTannenbaumBuch',date=f'{TAG}T19:45:00',media=URL.format('G128-KaeseTannenbaumBuch-ohneBox'),alt=G.NAME['KaeseTannenbaumBuch'],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO['KaeseTannenbaumBuch'],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='KaeseTannenbaumBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g128_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Fr.txt","w") as fh:
    for p in posts: fh.write(f"===== Fr {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
