# -*- coding: utf-8 -*-
# X2 – Texte zu den drei Entwürfen vom Do 17.12.2026 (vidIQ-Ideen, Kev 15:06). Aufbau und Prüfungen wie plan128.py.
# Kev im Dialog 17.12., 16:53: „plan sie bitte Freitag samstag und sonntag ein, das sind die besten Tage“ → Fr 18.12. 10:30 (Zusatzplatz, der Freitag war schon voll),
# Sa 19.12. 12:35 und So 20.12. 09:05 (Plätze im 20er-Raster; beim Tagesbau für Sa und So frei lassen).
import json, os, re, sys
import x2_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
PLAN=[('2026-12-18T10:30:00','SpekTiramisuHimbeer'),('2026-12-19T12:35:00','GluehkirschKaesekuchen'),('2026-12-20T09:05:00','KokosmakronenBlech')]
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
TAGE={'2026-12-18':'Fr','2026-12-19':'Sa','2026-12-20':'So'}
posts=[dict(tag=TAGE[d[:10]],key=key,date=d,media=URL.format(f'X2-{key}-ohneBox'),**build(key)) for d,key in PLAN]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas','lotus','biscoff'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
json.dump(posts,open(f"{D}/out/x2_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-X2.txt","w") as fh:
    for p in posts: fh.write(f"===== {p['tag']} {p['date'][5:10]} {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['tag'], p['date'], p['key'], p['kcal'], p['media'].split('/')[-1])
