# G146 – Di 29.12.2026 bis So 3.1.2027: 22 Zusatz-Bilder in den Lücken des Rasters (Fr und So um 12:00 Kevs persönlicher Beitrag, deshalb dort 10:50 statt 11:32)
import json,os,sys
sys.dont_write_bytecode=True
import g146_data as G, suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
SO=[('2026-12-29T06:30','QuarkGugelhupf'),('2026-12-29T11:32','Enchiladas'),('2026-12-29T17:12','KinderBuenoBowl'),('2026-12-29T18:38','Kaesespaetzle'),
 ('2026-12-30T06:30','Amerikaner'),('2026-12-30T11:32','CurrywurstPommes'),('2026-12-30T17:12','GewuerzKaesekuchen'),('2026-12-30T18:38','Pastitsio'),
 ('2026-12-31T06:30','Windbeutel'),('2026-12-31T11:32','PizzaWrap'),('2026-12-31T17:12','EierlikoerSkyrKuchen'),
 ('2027-01-01T06:30','Fruehstuecksbroetchen'),('2027-01-01T10:50','Poffertjes'),('2027-01-01T17:12','RaffaelloTorte'),('2027-01-01T18:38','LasagneSuppe'),
 ('2027-01-02T06:30','Hefezopf'),('2027-01-02T11:32','GefuellteZucchini'),('2027-01-02T17:12','PrinzenrolleBowl'),
 ('2027-01-03T06:30','Eiweissbroetchen'),('2027-01-03T10:50','Schuettkuchen'),('2027-01-03T17:12','BiscoffBowl'),('2027-01-03T18:38','Cevapcici')]
WT={'29':'Di','30':'Mi','31':'Do','01':'Fr','02':'Sa','03':'So'}
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards145/G146-{}-ohneBox.jpg"
posts=[]
for zeit,key in SO:
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte'])); zus=suesse.zeile(r,G.macros4)
    fc=f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"
    posts.append(dict(tag=WT[zeit[8:10]],key=key,date=f'{zeit}:00',media=URL.format(key),text=schutz.beitrag(f"{k} kcal {lab} {G.EMO[key]}\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{r['tags']}"),fc=schutz.kommentar(tausch.einsetzen(fc)),alt=G.NAME[key],kcal=k,suess=bool(r.get('suess'))))
low=json.dumps(posts,ensure_ascii=False).lower()
for w in ('abnehm','ohne zucker','zuckerfrei','weihnacht','advent','konditor','kommentiere','im glas','glasform'): assert w not in low,w
os.makedirs('/home/claude/ws/g146/out',exist_ok=True); json.dump(posts,open('/home/claude/ws/g146/out/g146_posts.json','w'),ensure_ascii=False,indent=1)
for p in posts: print('#####',p['date'],p['alt'],'\n'+p['text']+'\n---\n'+p['fc'])
