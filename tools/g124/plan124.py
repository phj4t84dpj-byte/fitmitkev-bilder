# -*- coding: utf-8 -*-
# G124 – Mo 14.12.: Aufstockung auf 20 Bildbeiträge (Kev, Dialog „Alle gleichmäßig neu“). 5 neue Boards + Eiweißbrot aus G122.
import json, os, re, sys
import g124_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-14'
DO=[('12:35','Frikadellen'),('15:25','Eierschecke'),('17:35','Stracciatella'),('20:30','Zwetschgenkuchen'),('22:45','Quarkkeulchen')]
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
posts=[dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G124-{key}-ohneBox'),**build(key)) for zeit,key in DO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
# Eiweißbrot: Text aus G122 (Schutz schon drin), nur neue Zeit
E=[x for x in json.load(open('/home/claude/ws/g122/out/g122_posts.json')) if x['key']=='Eiweissbrot'][0]
E=dict(E,tag='Mo',date=f'{TAG}T07:40:00'); posts.append(E)
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    assert 'http' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g124_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mo-Zusatz.txt","w") as fh:
    for p in posts: fh.write(f"===== Mo {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], p['media'].split('/')[-1])
