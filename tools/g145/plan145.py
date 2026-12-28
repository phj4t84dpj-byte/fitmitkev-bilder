# G145 – Mo 28.12.2026: vier Zusatz-Bilder am Abend
import json,os,sys
sys.dont_write_bytecode=True
import g145_data as G, suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
TAG='2026-12-28'
SO=[('17:10','BratwurstPfanne'),('18:40','Bolognese'),('19:25','CroqueMonsieur'),('20:45','BrownieBowl')]
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards145/G145-{}-ohneBox.jpg"
posts=[]
for zeit,key in SO:
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte'])); zus=suesse.zeile(r,G.macros4)
    fc=f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"
    posts.append(dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(key),text=schutz.beitrag(f"{k} kcal {lab} {G.EMO[key]}\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}"),fc=schutz.kommentar(tausch.einsetzen(fc)),alt=G.NAME[key],kcal=k,suess=bool(r.get('suess'))))
low=json.dumps(posts,ensure_ascii=False).lower()
for w in ('abnehm','ohne zucker','zuckerfrei','weihnacht','advent','konditor','kommentiere','im glas','glasform'): assert w not in low,w
os.makedirs('/home/claude/ws/g145/out',exist_ok=True); json.dump(posts,open('/home/claude/ws/g145/out/g145_posts.json','w'),ensure_ascii=False,indent=1)
for p in posts: print('#####',p['date'],p['alt'],'\n'+p['text']+'\n---\n'+p['fc'])
