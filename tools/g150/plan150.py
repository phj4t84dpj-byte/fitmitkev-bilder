# -*- coding: utf-8 -*-
# G150 – Do 7.1.2027 (Tag 4 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster; 14:00 = MW41.
# 19:35 = Cheeseburger-Pfanne aus der „Wohlfühlküche in leicht“ mit Bundle-Zeile (EIN Link /plan/). K9 Cannelloni 18:35. Frage-Test ist zu Ende: alle mit Frage.
import json, os, re, sys
sys.dont_write_bytecode=True
import g150_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards150/{}.jpg"
TAG='2027-01-07'
SO=[('06:00', 'EierlikoerBowl'), ('06:30', 'KFPancakes'), ('07:35', 'SchokoOhneMehl'), ('08:10', 'LaugenStangen'), ('08:45', 'ApfelCrumble'), ('09:20', 'LPGKuchen'), ('09:55', 'Spritzkuchen'), ('10:30', 'SchwarzwaelderBowl'), ('11:05', 'HaehnchenBrokkoliAuflauf'), ('11:40', 'DoenerKartoffeln'), ('12:32', 'FrenchToast'), ('13:00', 'Schmandkuchen'), ('13:30', 'GebratenerReis'), ('14:35', 'KokosSchneebaelle'), ('15:10', 'Vanillepudding'), ('15:45', 'Marzipan'), ('16:20', 'PrinzenrolleBowl'), ('17:20', 'OfenNachos'), ('17:45', 'Partyschnitzel'), ('19:35', 'CheeseburgerPfanne'), ('20:10', 'Zwetschgenkuchen'), ('20:45', 'BrowniePudding')]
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
posts=[dict(tag='Do',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G150-{key}-ohneBox'),**build(key)) for zeit,key in SO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

BK='CheeseburgerPfanne'
BUNDLE="📖 36 herzhafte Klassiker wie Cheeseburger-Pfanne, Gulasch und Käsespätzle findest du in meinem Buch „Wohlfühlküche in leicht“.\n👉 Alle 3 Rezeptbücher gibt es zusammen mit meinem neuen 30-Tage-Plan „Satt durch den Januar“ hier: https://fitmitkev.de/plan/\nEinmalig, kein Abo, sofort als PDF."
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

# K9: aus „Satt durch den Januar“ S. 67–69 (Tag 4, für 4), Gedanke von Tag 4 im Beitragstext.
def buch(key,zeit,tausch_,tipp,gedanke,zeile):
    r=G.ALLE[key]; k,p_,c,f=G.macros4(r); lab=r['portion']
    fc=(f"{r['name']}\n\n{r['intro'].format(k=k,p=p_)}\n\nZutaten ({r['menge']}):\n"+"\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+"\n"+"\n".join(f"• {e}" for e in r['ex'])
        +f"\n\n🔄 Tauschen: {tausch_}\n\nSo geht's:\n"+"\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+f"\n\nMein Tipp: {tipp}\n\nNährwerte {lab}: ca. {k} kcal | {p_} g Eiweiß\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}\n\n{zeile}")
    t=f"{k} kcal {lab} {r['emo']}\n\n{gedanke}\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    B=dict(tag='Do',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G150-{key}-ohneBox'),alt=r['name'],kcal=k,suess=False,text=schutz.beitrag(t),fc=schutz.kommentar(fc).replace('3O-Tage-Plan','30-Tage-Plan'))
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan','',B['text']+B['fc']),key
    assert schutz.NAME in B['fc'] and schutz.SPEICHERN in B['fc'],key
    for w in VERBOTEN: assert w not in (B['text']+B['fc']).lower(),(key,w)
    posts.append(B)
buch('Cannelloni','18:35','Statt Skyr geht Magerquark (gleiche Menge). Nimm TK-Blattspinat ohne Rahm.','Leg die gekochten Platten einzeln nebeneinander, sonst kleben sie zusammen. Reißt eine, ist das nicht schlimm: Die Naht liegt unten in der Soße.',
 'Heute zählt nur, dass alle dasselbe essen.','📖 Dieses Rezept ist Tag 4 in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: https://fitmitkev.de/plan/')
posts.sort(key=lambda p:p['date'])
assert len(posts)==23 and len({p['date'] for p in posts})==23 and not any(p['date'][11:16] in ('14:00','12:15','16:50','18:05','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g150_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Do.txt","w") as fh:
    for p in posts: fh.write(f"===== Do 7.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
