# -*- coding: utf-8 -*-
# G144 – So 3.1.2027 (Vorkoch-Sonntag, Tag 0 im 30-Tage-Plan): 18 Boards im Raster mit 19 Bildern
# (11:55 bleibt frei wegen Kevs persönlichem Beitrag P3 um 12:00; 14:00 = Mehrwert MW37 „So lange hält es im Kühlschrank“; 07:00, 16:50 und 19:00 = Reels).
# 19:45 Toast Hawaii = Buch-Rezept K5 (Ersatz für Bienenstich) aus „Satt durch den Januar“, Tag 20, S. 211–213, mit Plan-Zeile im 1. Kommentar.
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.). Fotos: GPT Image über Higgsfield, Boards über tools/board_job.py.
import json, os, re, sys
sys.dont_write_bytecode=True
import g144_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards144/{}.jpg"
TAG='2027-01-03'
SO=[('06:00','MaulwurfBowl'),('07:40','Kaesebroetchen'),('08:25','Orangenkuchen'),('09:05','KaeseSahne'),('09:50','Buttermilchkuchen'),('10:30','MilkyWayBowl'),
    ('11:10','KFKaesenudeln'),('12:35','DoenerNudelauflauf'),('13:20','HaehnchenHaube'),('14:45','ZimtschneckenSkyrKuchen'),('15:25','SchinkenPilzPizza'),('16:10','ErdbeerQuark'),
    ('17:35','SmashWrap'),('18:15','SuessSauer'),('20:30','Spaghettieis'),('21:15','NYCheesecake'),('22:00','OfenTacos')]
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
posts=[dict(tag='So',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G144-{key}-ohneBox'),**build(key)) for zeit,key in SO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

# K5 um 19:45: wortgleich aus „Satt durch den Januar“ (Tag 20, S. 211–213)
BK='ToastHawaiiBuch'
r=G.ALLE[BK]; k,p,c,f=G.macros4(r); assert (k,p)==(410,28) and len(r['schritte'])==4
FC_BUCH=f"""Toast Hawaii mit Salat

{r['intro'].format(k=k,p=p)}

Zutaten (2 Portionen):
"""+"\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+"\n"+"\n".join(f"• {e}" for e in r['ex'])+"""

🔄 Tauschen: Statt Putenschinken geht magerer Kochschinken (gleiche Menge).

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+f"""

Nährwerte pro Portion: ca. 410 kcal | 28 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

{r['frage']}

📖 Dieses Rezept ist Tag 20 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: https://fitmitkev.de/plan/"""
B=dict(tag='So',key=BK,date=f'{TAG}T19:45:00',media=URL.format(f'G144-{BK}-ohneBox'),alt=G.NAME[BK],kcal=k,suess=False,
  text=f"410 kcal pro Portion 🍍\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']).replace('3O-Tage-Plan','30-Tage-Plan').replace('ist Tag 2O in','ist Tag 20 in'); posts.append(B)

OB=[p for p in posts if p['key']!=BK]; GR=frage_test.anwenden(OB,TAG); frage_test.pruefen(OB,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen','silvester')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan|ist Tag 20 in','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in VERBOTEN: assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    for m in re.finditer(r'wie früher|wie bei oma|wie sie früher',low): assert 'in leicht' in low[m.start():m.start()+120], (p['key'],'wie früher ohne „in leicht“')
    assert p['key']==BK or ('http' not in low and '📖' not in low), p['key']
    assert 'Eiweiß' not in p['text'], (p['key'],'Eiweiß-Zahl im Beitragstext')
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'ohne')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
posts.sort(key=lambda p:p['date'])
assert len(posts)==18 and len({p['date'] for p in posts})==18 and not any(p['date'][11:16] in ('11:55','14:00','16:50','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g144_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-So.txt","w") as fh:
    for p in posts: fh.write(f"===== So 3.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
