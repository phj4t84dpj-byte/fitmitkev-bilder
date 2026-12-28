# -*- coding: utf-8 -*-
# G148 – Di 5.1.2027 (Tag 2 im 30-Tage-Plan): 22 Rezeptbilder im 24er-Raster; 06:00 = B5 (Buch), 14:00 = MW38.
# 19:35 = Rezept aus der „Wohlfühlküche in leicht“ mit Bundle-Zeile. Frage-Test bis 6.1., Zeile „Tauschen“.
import json, os, re, sys
sys.dont_write_bytecode=True
import g148_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards148/{}.jpg"
TAG='2027-01-05'
SO=[('06:00', 'KokosWoelkchen'), ('06:30', 'Quarkbroetchen'), ('07:35', 'BlitzKaesekuchen'), ('08:10', 'ApfelstrudelBowl'), ('08:45', 'LaugenBrezeln'), ('09:20', 'Milchreis'), ('09:55', 'KFFladen'), ('10:30', 'Butterkuchen'), ('11:05', 'Schichtsalat'), ('11:40', 'CurrywurstAuflauf'), ('12:32', 'Waffeln'), ('13:00', 'Bananenkuchen'), ('13:30', 'Flammkuchen'), ('14:35', 'Selterskuchen'), ('15:10', 'Milchschnitten'), ('16:20', 'Traenenkuchen'), ('17:20', 'GnocchiAuflauf'), ('17:45', 'Nusskuchen'), ('18:35', 'CheeseburgerBrot'), ('19:35', 'KoenigsbergerKlopse'), ('20:10', 'SchokokussTorte'), ('20:45', 'RocherKuchen')]
def kopf(k,lab,emo,frage,tags): return f"{k} kcal {lab} {emo}\n\n{frage}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}"
def build(key):
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,G.macros4)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß"+(f" | {c} g Kohlenhydrate | {f} g Fett" if c is not None else "")+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=kopf(k,lab,G.EMO[key],r['frage'],r['tags']),fc=fc,alt=G.NAME[key],kcal=k,suess=bool(r.get('suess')))
posts=[dict(tag='Di',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G148-{key}-ohneBox'),**build(key)) for zeit,key in SO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

BK='KoenigsbergerKlopse'
BUNDLE="📖 36 herzhafte Klassiker wie Königsberger Klopse, Käsespätzle und Gulasch findest du in meinem Buch „Wohlfühlküche in leicht“.\n👉 Alle 3 Rezeptbücher im Bundle: https://fitmitkev.de/rezeptbuecher?v=2\n👉 Mein neuer 30-Tage-Plan „Satt durch den Januar“: https://fitmitkev.de/plan/\nBeides einmalig, kein Abo, sofort als PDF."
OB=posts; GR=frage_test.anwenden(OB,TAG); frage_test.pruefen(OB,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen','silvester')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan|ist Tag 20 in','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in VERBOTEN: assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    for m in re.finditer(r'wie früher|wie bei oma|wie sie früher',low): assert 'in leicht' in low[m.start():m.start()+120], (p['key'],'wie früher ohne „in leicht“')
    assert ('http' not in low and '📖' not in low), p['key']
    assert 'Eiweiß' not in p['text'], (p['key'],'Eiweiß-Zahl im Beitragstext')
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'ohne')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
for p in posts:
    if p['key']==BK: p['fc']+='\n\n'+BUNDLE

# K6 um 15:45: wortgleich aus „Satt durch den Januar“ (Kuchen der Woche 3, S. 161–163, gebacken an Tag 14); Gedanke von Tag 2 („Der Kuchen-Anker“) im Beitragstext
r=G.ALLE['SchokokuchenBuch']; k,p_,c,f=G.macros4(r); assert (k,p_)==(115,6) and len(r['schritte'])==4
FC=f"""Schokokuchen vom Blech

{r['intro'].format(k=k,p=p_)}

Zutaten ({r['menge']}):
"""+"\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+"\n"+"\n".join(f"• {e}" for e in r['ex'])+"""

🔄 Tauschen: Statt Skyr geht Magerquark, statt Dinkelmehl geht Weizenmehl Type 405 (jeweils gleiche Menge).

So geht's:
"""+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+f"""

Mein Tipp: Heb das Mehl nur kurz unter, bis nichts Trockenes mehr zu sehen ist. Rührst du zu lange, wird der Kuchen fest.

Nährwerte pro Stück: ca. 115 kcal | 6 g Eiweiß
Lieber mit Zucker? Dann 113 g statt 150 g nehmen: ca. 140 kcal pro Stück.

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

{r['frage']}

📖 Dieses Rezept ist Tag 14 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: https://fitmitkev.de/plan/"""
B=dict(tag='Di',key='SchokokuchenBuch',date=f'{TAG}T15:45:00',media=URL.format('G148-SchokokuchenBuch-ohneBox'),alt='Schokokuchen vom Blech',kcal=k,suess=True,
  text=f"115 kcal pro Stück 🍫\n\nHeute zählt nur, dass du dein Stück Kuchen im Sitzen isst.\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC)
B['text']=schutz.beitrag(B['text']); B['fc']=schutz.kommentar(B['fc']).replace('3O-Tage-Plan','30-Tage-Plan')
assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan','',B['text']+B['fc']) and schutz.NAME in B['fc'] and schutz.SPEICHERN in B['fc']
for w in VERBOTEN: assert w not in (B['text']+B['fc']).lower(),w
posts.append(B)
posts.sort(key=lambda p:p['date'])
assert len(posts)==23 and len({p['date'] for p in posts})==23 and not any(p['date'][11:16] in ('14:00','12:15','16:50','18:05','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g148_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Di.txt","w") as fh:
    for p in posts: fh.write(f"===== Di 5.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
