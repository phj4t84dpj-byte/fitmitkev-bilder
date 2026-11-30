# -*- coding: utf-8 -*-
# G108 – Mo 30.11. Tausch 13:00/15:40/17:00 + Di 1.12. (14 süße + 4 herzhafte Foodporn-Klassiker; Kev 30.11. 00:40–00:52).
import json, os, glob
import g108_data as G
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
YT="▶️ Noch mehr Rezepte als Video gibt's auf meinem YouTube-Kanal: https://www.youtube.com/@fitmitkev"
MO=[('2026-11-30','13:00','WeihnachtsMarmor',446240260,'Apfelpfannkuchen'),('2026-11-30','15:40','SchokoOrange',446240503,'Eierschecke'),
    ('2026-11-30','17:00','BratapfelBowl',446240637,'Snickers-Bowl')]
DI=[('06:10','LebkuchenBlech'),('06:50','NougatBowl'),('07:35','Pfeffernuesse'),('08:20','Marzipan'),('09:00','ApfelkuchenBowl'),('09:40','Dominosteine'),
    ('10:20','HimbeerSkyr'),('11:00','SmashWrap'),('11:40','LebkuchenBowl'),('12:20','GyrosLasagne'),('13:00','MohnkuchenBlech'),('13:40','Haselnussmakronen'),
    ('14:20','BiscoffBowl'),('15:40','ApfelStreusel'),('16:20','KokosSchneebaelle'),('17:00','KirschStreuselBowl'),('19:15','MacCheese'),('21:30','Pide')]
NAME={'WeihnachtsMarmor':'Weihnachts-Marmorkuchen','SchokoOrange':'Schoko-Orangen-Kuchen','BratapfelBowl':'Bratapfel-Bowl nur für dich',
      'MohnkuchenBlech':'Mohnkuchen mit Skyr vom Blech','LebkuchenBowl':'Lebkuchen-Bowl nur für dich','Pfeffernuesse':'Pfeffernüsse in leicht',
      'Haselnussmakronen':'Haselnussmakronen wie bei Oma','KokosSchneebaelle':'Kokos-Schneebälle ohne Backen'}
MENGE={'WeihnachtsMarmor':'12 Scheiben, Kastenform 25 cm','SchokoOrange':'12 Stücke, Springform 24 cm','BratapfelBowl':'1 Bowl, Glasform 15 × 10 cm',
       'MohnkuchenBlech':'20 Stücke, Backblech 30 × 40 cm','LebkuchenBowl':'1 Bowl, Glasform 15 × 10 cm','Pfeffernuesse':'30 Stück',
       'Haselnussmakronen':'30 Stück','KokosSchneebaelle':'25 Stück'}
EMO_NEU={'WeihnachtsMarmor':'😍','SchokoOrange':'🤤','BratapfelBowl':'🥰','MohnkuchenBlech':'😍','LebkuchenBowl':'🤤','Pfeffernuesse':'🥰',
         'Haselnussmakronen':'😋','KokosSchneebaelle':'😍'}
EMOS=['😍','🤤','🥰','😋','🤗']
def alt_post(key):
    best=None
    for f in glob.glob(f'{REPO}/tools/g*/*posts*.json'):
        if '/tools/g108/' in f: continue
        try: d=json.load(open(f))
        except Exception: continue
        if isinstance(d,dict): d=d.get('posts',[])
        for p in d if isinstance(d,list) else []:
            if isinstance(p,dict) and p.get('key')==key and p.get('text') and p.get('fc') and p.get('date') and (best is None or p['date']>best['date']): best=p
    return best
def build(key):
    if key in G.NEU:
        r=G.NEU[key]; k,p,c,f=G.macros4(r); lab=r['portion']
        zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
        if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
        steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
        text=f"{k} kcal {lab} {EMO_NEU[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
        fc=f"{NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett\n\n"
        if r['suess']: fc+="Schmeckt nach Sünde, zählt wie Salat 😉\n"
        fc+=f"Bleib satt! 💪\n\n{r['frage']}"
        return dict(text=text,fc=fc,alt=NAME[key],kcal=k,suess=r['suess'],neu=True,zuletzt=None)
    q=alt_post(key); assert q, key
    old=q['text'].split(' Rezept im')[0].split()[-1]
    new=[e for e in EMOS if e!=old][sum(map(ord,key))%4]
    text=q['text'].replace(old,new,1); fc=q['fc']
    if '\n\n▶️' in fc: fc=fc.split('\n\n▶️')[0]
    if '\n\n📖' in fc: fc=fc.split('\n\n📖')[0]
    return dict(text=text,fc=fc,alt=q.get('alt') or key,kcal=q.get('kcal'),suess=G.ALLE[key].get('suess',True),neu=False,zuletzt=q['date'][:10])
posts=[]
for tag,zeit,key,alt_id,alt_name in MO:
    b=build(key); posts.append(dict(tag='Mo',key=key,date=f'{tag}T{zeit}:00',media=URL.format(f'G108-{key}-ohneBox'),ersetzt=alt_id,ersetzt_name=alt_name,**b))
for n,(zeit,key) in enumerate(DI,1):
    b=build(key)
    if n%2==0: b['fc']+=f"\n\n{YT}"
    posts.append(dict(tag='Di',n=n,key=key,date=f'2026-12-01T{zeit}:00',media=URL.format(f'G108-{key}-ohneBox'),**b))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','📖'): assert w not in low,(p['key'],w)
    assert ('http' not in low) or ('youtube.com/@fitmitkev' in low), p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
json.dump(posts,open(f"{D}/out/g108_posts.json","w"),ensure_ascii=False,indent=1)
FEST_DI={'15:00':'YouTube-Reihe: Spekulatius-Cheesecake (schon eingeplant)','16:45':'Reel Skyr-Kuchen mit Spekulatius (schon eingeplant)',
         '17:45':'Mehrwert MW11 „Weihnachtsbacken in leicht: 4 Tausch-Tricks“ (NEU)','18:15':'Protein-Rezept Spekulatius-Tiramisu im Glas (schon eingeplant)',
         '20:15':'Buch F5 „Meine 3 Rezeptbücher“ (NEU, Link https://fitmitkev.de/rezeptbuecher?v=2)','20:45':'Protein-Rezept Erdbeer-Cheesecake im Glas (schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Mo-Di.txt","w") as fh:
    fh.write("MONTAG 30.11. – Tausch ab 13 Uhr (Weihnachten)\n")
    for p in posts[:3]: fh.write(f"{p['date'][11:16]} · {p['alt']} · {p['kcal']} kcal · NEU · ersetzt {p['ersetzt_name']}\n")
    fh.write("14:20 Schneeflöckchen bleibt.\n\nDIENSTAG 1.12. – 14 süße Weihnachtsrezepte + 4 herzhafte Klassiker (jedes Bild neu)\n")
    alle=[(p['date'][11:16],f"{'süß ' if p['suess'] else 'herz'} · {p['alt']} · {p['kcal']} kcal · "+('NEU' if p['neu'] else f"Wiederholer mit NEUEM Foto, zuletzt {p['zuletzt']}")+(' · YouTube-Zeile' if p['n']%2==0 else '')) for p in posts[3:]]+[(t,'fest · '+x) for t,x in FEST_DI.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Mo-Di.txt","w") as fh:
    for p in posts: fh.write(f"===== {p['tag']} {p['date'][11:16]} · {p['alt']}{'  ·  NEU' if p['neu'] else '  ·  Wiederholer, neues Foto'}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Mo-Di.txt").read())
