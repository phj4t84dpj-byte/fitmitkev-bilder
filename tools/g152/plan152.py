# -*- coding: utf-8 -*-
# G152 – Sa 9.1.2027 (Tag 6 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster; 14:00 = M3 (Buch-Bild Heißhunger am Abend).
# 19:35 = Lasagne aus der „Wohlfühlküche in leicht“ mit Bundle-Zeile (EIN Link /plan/). K11 = Kürbis-Hähnchen-Blech 18:35 (Abendessen Tag 6).
import json, os, re, sys
sys.dont_write_bytecode=True
import g152_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards152/{}.jpg"
TAG='2027-01-09'
SO=[('06:00','BienenstichBowl'),('06:30','Zimtschnecken'),('07:35','KaeseSchinkenWaffeln'),('08:10','Schulkuchen'),('08:45','BlaubeerMuffins'),('09:20','ZimtstreuselSkyr'),('09:55','MandelhoernchenBuch'),('10:30','MilchschnitteBowl'),('11:05','KartoffelHackAuflauf'),('11:40','PizzaSchnitzel'),('12:32','Reisauflauf'),('13:00','Himbeertraum'),('13:30','Kartoffelsalat'),('14:35','BountyRiegel'),('15:10','Mandelkuchen'),('15:45','PuddingStreusel'),('16:20','SnickersBowl'),('17:20','ToastHawaiiAuflauf'),('17:45','KaeseLauchNudeln'),('19:35','Lasagne'),('20:10','SchwarzwaelderSkyr'),('20:45','MarmorBlech')]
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
posts=[dict(tag='Sa',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G152-{key}-ohneBox'),**build(key)) for zeit,key in SO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

BK='Lasagne'
BUNDLE="📖 36 herzhafte Klassiker wie Lasagne, Gulasch und Käsespätzle findest du in meinem Buch „Wohlfühlküche in leicht“.\n👉 Alle 3 Rezeptbücher gibt es zusammen mit meinem neuen 30-Tage-Plan „Satt durch den Januar“ hier: https://fitmitkev.de/plan/\nEinmalig, kein Abo, sofort als PDF."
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
    assert p['text'].count('\n\n')==3, p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
for p in posts:
    if p['key']==BK: p['fc']+='\n\n'+BUNDLE

# K11: aus „Satt durch den Januar“ S. 79–81 (Abendessen Tag 6), Gedanke von S. 76 im Beitragstext.
def buch(key,zeit,tausch_,tipp,gedanke,zeile):
    r=G.ALLE[key]; k,p_,c,f=G.macros4(r); lab=r['portion']
    fc=(f"{r['name']}\n\n{r['intro'].format(k=k,p=p_)}\n\nZutaten ({r['menge']}):\n"+"\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
        +f"\n\n🔄 Tauschen: {tausch_}\n\nSo geht's:\n"+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+f"\n\nMein Tipp: {tipp}\n\nNährwerte {lab}: ca. {k} kcal | {p_} g Eiweiß\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}\n\n{zeile}")
    t=f"{k} kcal {lab} {r['emo']}\n\n{gedanke}\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    B=dict(tag='Sa',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G152-{key}-ohneBox'),alt=r['name'],kcal=k,suess=False,text=schutz.beitrag(t),fc=schutz.kommentar(fc).replace('3O-Tage-Plan','30-Tage-Plan'))
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan','',B['text']+B['fc']),key
    assert schutz.NAME in B['fc'] and schutz.SPEICHERN in B['fc'],key
    for w in VERBOTEN: assert w not in (B['text']+B['fc']).lower(),(key,w)
    posts.append(B)
buch('KuerbisBlech','18:35','Statt Feta geht Hirtenkäse light, statt Hähnchen geht Pute (jeweils gleiche Menge).','Hokkaido musst du nicht schälen, die Schale wird im Ofen weich. Verteil alles in einer Lage, damit das Gemüse röstet und nicht dünstet.',
 'Heute zählt nur, dass dein Abend einen Plan hat.','📖 Dieses Rezept ist Tag 6 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: https://fitmitkev.de/plan/')
posts.sort(key=lambda p:p['date'])
assert len(posts)==23 and len({p['date'] for p in posts})==23 and not any(p['date'][11:16] in ('14:00','12:15','16:50','18:05','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g152_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Sa.txt","w") as fh:
    for p in posts: fh.write(f"===== Sa 9.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
