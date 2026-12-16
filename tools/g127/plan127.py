# -*- coding: utf-8 -*-
# G127 – Do 17.12.2026: 19 Boards im 20er-Raster (16:50 = Mehrwert MW24 extra). 11:10 TEST Hähnchen-Tenders, 13:20 USA-Platz Bananenkuchen, 19:45 Buch Crêpes mit Zimt (Weihnachtsbäckerei S. 34).
import json, os, re, sys
import g127_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-17'
DO=[('06:00','DuploBowl'),('07:40','Pide'),('08:25','ZimtstreuselSkyr'),('09:05','StollenBowl'),('09:50','Crinkles'),('11:10','Tenders'),
    ('11:55','KartoffelBaellchen'),('12:35','ApfelPuddingStreusel'),('13:20','Bananenkuchen'),('14:45','BrownieKaesekuchen'),('15:25','Orangentaler'),('16:10','GebrannteMandeln'),
    ('17:35','ZimtsternBowl'),('18:15','SchokoOrange'),('20:30','Marzipan'),('21:15','Heidesand'),('22:00','ErdnussPlaetzchen'),('22:45','Elisenlebkuchen')]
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
posts=[dict(tag='Do',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G127-{key}-ohneBox'),**build(key)) for zeit,key in DO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Weihnachtsbäckerei in leicht“, Wie vom Weihnachtsmarkt · 34 (buch.txt ~Z. 3186–3218)
r=G.ALLE['CrepesBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(130,7),(k,p)
FC_BUCH="""Crêpes mit Zimt

Hauchdünn und warm, mit Zimt und Erythrit statt Zucker. Mit Skyr im Teig.

Zutaten (8 Crêpes):
• 150 g Dinkelmehl
• 300 ml Milch (1,5 %)
• 3 Eier
• 100 g Skyr
• 50 g Erythrit (30 g Teig, 20 g zum Bestreuen)
• 2 TL Zimt
• 10 g Butter (für die Pfanne)
• 1 TL Vanilleextrakt
• 1 Prise Salz

So geht's:
1. Mehl, Milch, Eier, Skyr, 30 g Erythrit, Vanille und eine Prise Salz zu einem dünnflüssigen Teig rühren. 20 Minuten ruhen lassen.
2. Eine beschichtete Pfanne (24–26 cm) mit ganz wenig Butter erhitzen, eine kleine Kelle Teig hineingeben und durch Schwenken hauchdünn verteilen.
3. Je 1–2 Minuten pro Seite backen, bis die Crêpes goldbraune Stellen haben.
4. 20 g gemahlenes Erythrit mit Zimt mischen, die warmen Crêpes damit bestreuen und zu Dreiecken falten.

Nährwerte pro Crêpe: ca. 130 kcal | 7 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Weihnachtsbäckerei in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Do',key='CrepesBuch',date=f'{TAG}T19:45:00',media=URL.format('G127-CrepesBuch-ohneBox'),alt=G.NAME['CrepesBuch'],
  kcal=k,suess=True,text=kopf(k,r['portion'],G.EMO['CrepesBuch'],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='CrepesBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g127_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Do.txt","w") as fh:
    for p in posts: fh.write(f"===== Do {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
