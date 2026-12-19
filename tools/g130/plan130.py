# -*- coding: utf-8 -*-
# G130 – So 20.12.2026 (4. Advent): 18 Boards im 20er-Raster (09:05 Kokosmakronen 473082350 und 10:30 Geschenk-Beitrag 473661950 sind belegt; 16:50 = Mehrwert MW28 extra, tools/mw/mw28_posts.json).
# 4 herzhafte (07:40 Käsenudeln mit körnigem Frischkäse, 11:55 Gnocchi-Auflauf, 15:25 Hähnchen-Brokkoli-Auflauf, 18:15 Schinken-Pilz-Pizza) + 19:45 Buch Rindergulasch, 2 Bowls, Wiederholer früherer Treffer.
# 11:10 Test-Platz und 13:20 USA-Platz heute mit bewährten Rezepten (Skyr-Kuchen mit Spekulatius „Zum 4. Advent“, Lebkuchen vom Blech).
# 19:45 Buch Rindergulasch mit Spätzle (Wohlfühlküche in leicht, Omas Klassiker · 20; bundle.txt ~Z. 4345–4392: 460 kcal · 42 g Eiweiß statt 950).
import json, os, re, sys
sys.dont_write_bytecode=True
import g130_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-20'
FR=[('06:00','EierlikoerBowl'),('07:40','KFKaesenudeln'),('08:25','Orangenkuchen'),('09:50','Milchschnitten'),('11:10','SpekSkyrNeu'),
    ('11:55','GnocchiAuflauf'),('12:35','KaeseSahne'),('13:20','LebkuchenBlech'),('14:45','ZimtschneckenSkyrKuchen'),('15:25','HaehnchenBrokkoliAuflauf'),
    ('16:10','StollenSkyr'),('17:35','ApfelstrudelBowl'),('18:15','SchinkenPilzPizza'),('20:30','EinTeig'),('21:15','Haferplaetzchen'),('22:00','Florentiner'),('22:45','Nussmakronen')]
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
posts=[dict(tag='So',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G130-{key}-ohneBox'),**build(key)) for zeit,key in FR]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Buch 19:45: wortgleich aus „Wohlfühlküche in leicht“, Omas Klassiker · 20 (bundle.txt ~Z. 4357–4390)
BK='GulaschBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(460,42),(k,p)
FC_BUCH="""Rindergulasch mit Spätzle

Zartes Rindergulasch mit viel Paprika und Spätzle. Ohne Sahne, mit magerem Rind.

Zutaten (4 Portionen, ca. 2 Std. schmoren, einfrierbar):
• 600 g Rindergulasch (mager, aus der Keule)
• 3 Zwiebeln
• 2 rote Paprika
• 2 EL Tomatenmark
• 2 EL Paprikapulver (edelsüß)
• 600 ml Rinderbrühe
• 200 g Spätzle (getrocknet)
• 100 g Skyr (zum Servieren)
• 1 TL Öl
• 1 EL Speisestärke
• Salz, Pfeffer, Kümmel
• etwas Petersilie

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+"""

Nährwerte pro Portion: ca. 460 kcal | 42 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
B=dict(tag='So',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G130-{BK}-ohneBox'),alt=G.NAME[BK],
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
assert len(posts)==18 and len({p['date'] for p in posts})==18 and not any(p['date'].endswith(t) for t in ('T09:05:00','T10:30:00','T16:50:00') for p in posts)
json.dump(posts,open(f"{D}/out/g130_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-So.txt","w") as fh:
    for p in posts: fh.write(f"===== So 20.12. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
