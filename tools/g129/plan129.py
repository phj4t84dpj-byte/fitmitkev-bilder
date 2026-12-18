# -*- coding: utf-8 -*-
# G129 – Sa 19.12.2026: 18 Boards im 20er-Raster (12:35 ist mit dem Glühkirsch-Käsekuchen belegt, ID 473082093; 16:50 = Mehrwert MW26 extra, tools/mw/mw26_posts.json).
# 4 herzhafte Klassiker (07:40 Käse-Laugenstangen, 11:55 Jägerschnitzel-Auflauf, 15:25 Gebratene Nudeln mit Hack, 18:15 Party-Pizzabrötchen), 3 Bowls, 4 Plätzchen.
# 11:10 TEST Fürst-Pückler-Schnitten, 13:20 Brownie-Pudding aus dem Ofen; Varianten von Treffern: Pingui-Kokos-Bowl und Party-Pizzabrötchen (beide Treffer vom 9.12., frühestens 10 Tage danach).
# 19:45 Buch Cremiger Hähnchen-Nudelauflauf (Wohlfühlküche in leicht, Lasagne & Aufläufe · 8).
import json, os, re, sys
sys.dont_write_bytecode=True
import g129_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-19'
FR=[('06:00','HimbeerBowl'),('07:40','LaugenStangen'),('08:25','MohnkuchenBlech'),('09:05','PinguiKokosBowl'),('09:50','Zimtsterne'),('11:10','FuerstPueckler'),
    ('11:55','JaegerAuflauf'),('13:20','BrowniePudding'),('14:45','SchwarzwaelderSkyr'),('15:25','HackNudeln'),('16:10','Schulkuchen'),
    ('17:35','MandarinBowl'),('18:15','PartyPizzabroetchen'),('20:30','Spiegeleikuchen'),('21:15','Stollenkonfekt'),('22:00','SchokoWoelkchen'),('22:45','Schneefloeckchen')]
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
posts=[dict(tag='Sa',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G129-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Wohlfühlküche in leicht“, Lasagne & Aufläufe · 8 (bundle.txt ~Z. 3936–3964)
BK='HaehnchenNudelauflaufBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(470,49),(k,p)
FC_BUCH="""Cremiger Hähnchen-Nudelauflauf

Nudeln, Hähnchen und Brokkoli in einer cremigen Soße aus Skyr, Milch und Frischkäse, mit Käse überbacken.

Zutaten (4 Portionen, Auflaufform 20 × 30 cm):
• 200 g Nudeln (roh)
• 400 g Hähnchenbrust
• 300 g Brokkoli (TK)
• 250 g Skyr
• 150 ml Milch (1,5 %)
• 100 g Frischkäse light
• 100 g Reibekäse light
• 1 Zwiebel
• Salz, Pfeffer, Paprikapulver, Knoblauch

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 470 kcal | 49 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='Sa',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G129-{BK}-ohneBox'),alt=G.NAME[BK],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO[BK],r['frage'],r['tags']),fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']); posts.append(B)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!=BK: assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==3 and '?' in p['text'].split('\n\n')[1], p['key']      # Frage auch im Beitragstext
posts.sort(key=lambda p:p['date'])
assert len(posts)==18 and len({p['date'] for p in posts})==18 and not any(p['date'].endswith('T12:35:00') or p['date'].endswith('T16:50:00') for p in posts)
json.dump(posts,open(f"{D}/out/g129_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Sa.txt","w") as fh:
    for p in posts: fh.write(f"===== Sa {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
