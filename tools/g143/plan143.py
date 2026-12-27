# -*- coding: utf-8 -*-
# G143 – Sa 2.1.2027 (erster Tag „Neustart“): 18 Boards im Raster mit 20 Bildern
# (08:25 = Buch-Bild B4 „Deine erste Woche: 7 Abendessen“, 14:00 = Mehrwert MW36 „Kaffee-Check“; 07:00, 16:50 und 19:00 = Reels).
# Zeile „Tauschen“ im 1. Kommentar (tausch.py) und Frage-Test im Beitragstext (frage_test.py, 24.12.–6.1.).
# Herzhaft (8 + Bagels): 07:40 Skyr-Bagels, 11:10 Big-Mac-Salat (TEST), 11:55 Jägerschnitzel-Auflauf, 12:35 Bifteki, 13:20 Hähnchen-Parmigiana (USA-TEST),
#   15:25 Moussaka, 17:35 Pizzabrötchen („Für den Samstagabend“), 18:15 Hack-Püree-Auflauf, 22:00 Paprika-Hack-Reis-Pfanne (nie zwei Auflaufformen direkt nacheinander).
# Bilder: Fotos über Hugging Face (Z-Image), Boards über tools/board_job.py → Links zeigen auf den Datensatz.
import json, os, re, sys
sys.dont_write_bytecode=True
import g143_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards143/{}.jpg"
TAG='2027-01-02'
SA=[('06:00','MandarinBowl'),('07:40','SkyrBagels'),('09:05','MohnkuchenBlech'),('09:50','Haferkekse'),('10:30','KinderCountryBowl'),
    ('11:10','BigMacSalat'),('11:55','JaegerAuflauf'),('12:35','Bifteki'),('13:20','Parmigiana'),
    ('14:45','BirnenSchmand'),('15:25','Moussaka'),('16:10','DanySahne'),('17:35','PizzaBroetchen'),('18:15','PuereeAuflauf'),
    ('19:45','Biskuitrolle'),('20:30','PfirsichMelba'),('21:15','KaesekuchenOats'),('22:00','Reispfanne')]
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
posts=[dict(tag='Sa',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G143-{key}-ohneBox'),**build(key)) for zeit,key in SA]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

OB=posts; GR=frage_test.anwenden(OB,TAG); frage_test.pruefen(OB,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen','silvester')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in VERBOTEN: assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    for m in re.finditer(r'wie früher|wie bei oma|wie sie früher',low): assert 'in leicht' in low[m.start():m.start()+120], (p['key'],'wie früher ohne „in leicht“')
    assert 'http' not in low and '📖' not in low, p['key']
    assert 'Eiweiß' not in p['text'], (p['key'],'Eiweiß-Zahl im Beitragstext')
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'ohne')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
# Kev So 27.12., 17:02: ab und zu ein Rezept aus dem 3er-Bundle mit beiden Links. Moussaka steht auch in der „Wohlfühlküche in leicht“ (S. 13), dort mit 385 kcal; darum nicht „dieses Rezept ist aus“.
BUNDLE="📖 36 herzhafte Klassiker wie Moussaka, Käsespätzle und Gulasch findest du in meinem Buch „Wohlfühlküche in leicht“.\n👉 Alle 3 Rezeptbücher im Bundle: https://fitmitkev.de/rezeptbuecher?v=2\n👉 Mein neuer 30-Tage-Plan „Satt durch den Januar“: https://fitmitkev.de/plan/\nBeides einmalig, kein Abo, sofort als PDF."
for p in posts:
    if p['key']=='Moussaka': p['fc']+="\n\n"+BUNDLE
posts.sort(key=lambda p:p['date'])
assert len(posts)==18 and len({p['date'] for p in posts})==18 and not any(p['date'][11:16] in ('08:25','14:00','16:50','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g143_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Sa.txt","w") as fh:
    for p in posts: fh.write(f"===== Sa 2.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
