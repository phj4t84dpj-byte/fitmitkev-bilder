# -*- coding: utf-8 -*-
# G107 – Montag 30.11.2026: 15 neue Rezepte + 2 Wiederholer mit NEUEM Foto (Zitronenkuchen, Eierschecke); 9 süße Plätze mit neuem Bild.
# Fest: 15:00 YouTube-Reihe (444545485), 16:45 Mutzen-Reel, 18:15 Zimtschnecken-Oats (445393909), 20:45 Schokopudding (445393975); 17:45 Mehrwert, 20:15 Buch (getrennt gebaut).
import json, os
import g107_data as G
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
YT="▶️ Noch mehr Rezepte als Video gibt's auf meinem YouTube-Kanal: https://www.youtube.com/@fitmitkev"
PLAN=[('06:10','Bananenbrot'),('06:50','Pfannkuchen'),('07:35','Zitronenkuchen'),('08:20','Kuerbissuppe'),('09:00','BountyKuchen'),('09:40','BratwurstPfanne'),
      ('10:20','BakedOats'),('11:00','Bolognese'),('11:40','DuploBowl'),('12:20','Linsensuppe'),('13:00','Apfelpfannkuchen'),('13:40','GnocchiPfanne'),
      ('14:20','Schneefloeckchen'),('15:40','Eierschecke'),('16:20','KartoffelHackAuflauf'),('17:00','SnickersBowl'),('19:15','ToastHawaii')]
NAME={'Bananenbrot':'Bananenbrot ohne Zucker','BountyKuchen':'Bounty-Kuchen vom Blech','BakedOats':'Schoko-Baked-Oats','DuploBowl':'Duplo-Bowl nur für dich',
      'Apfelpfannkuchen':'Apfelpfannkuchen aus dem Ofen','Schneefloeckchen':'Schneeflöckchen','SnickersBowl':'Snickers-Bowl nur für dich',
      'Pfannkuchen':'Herzhafte Pfannkuchen mit Schinken und Käse','Kuerbissuppe':'Kürbissuppe ohne Sahne','BratwurstPfanne':'Bratwurst-Kartoffel-Pfanne',
      'Bolognese':'Spaghetti Bolognese in leicht','Linsensuppe':'Linsensuppe mit Würstchen','GnocchiPfanne':'Gnocchi-Pfanne mit Hähnchen und Spinat',
      'KartoffelHackAuflauf':'Kartoffel-Hack-Auflauf','ToastHawaii':'Toast Hawaii in leicht'}
MENGE={'Bananenbrot':'1 Kastenform, 12 Scheiben','BountyKuchen':'20 Stücke, 1 Backblech 30 × 40 cm','BakedOats':'1 kleine Ofenform','DuploBowl':'1 Bowl, Glasform 15 × 10 cm',
       'Apfelpfannkuchen':'4 Portionen, Auflaufform 20 × 30 cm','Schneefloeckchen':'ca. 40 Stück','SnickersBowl':'1 Bowl, Glasform 15 × 10 cm',
       'Pfannkuchen':'4 Portionen à 2 Stück','Kuerbissuppe':'4 Teller','BratwurstPfanne':'4 Portionen','Bolognese':'4 Portionen','Linsensuppe':'4 Teller',
       'GnocchiPfanne':'4 Portionen','KartoffelHackAuflauf':'4 Portionen, Auflaufform 20 × 30 cm','ToastHawaii':'4 Stück'}
EMO={'Bananenbrot':'😍','BountyKuchen':'🤤','BakedOats':'😋','DuploBowl':'🤤','Apfelpfannkuchen':'🥰','Schneefloeckchen':'😍','SnickersBowl':'🤤',
     'Pfannkuchen':'😋','Kuerbissuppe':'🤗','BratwurstPfanne':'😋','Bolognese':'🤤','Linsensuppe':'🤗','GnocchiPfanne':'😍','KartoffelHackAuflauf':'🤤','ToastHawaii':'😋',
     'Zitronenkuchen':'🤤','Eierschecke':'😍'}   # Wiederholer: anderes Emoji als zuletzt (Zitronenkuchen 😍, Eierschecke 🥰)
ALT={p['key']:p for f in ('g100/montag_posts.json','g91/freitag_posts.json') for p in json.load(open(f'{REPO}/tools/{f}')) if p.get('key') in ('Zitronenkuchen','Eierschecke')}
posts=[]; yt_n=0
for n,(zeit,key) in enumerate(PLAN,1):
    if key in G.NEU:
        r=G.NEU[key]; k,p,c,f=G.macros4(r); lab=r['portion']
        zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
        if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
        steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
        naehr=f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"
        text=f"{k} kcal {lab} {EMO[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
        fc=f"{NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n{naehr}\n\n"
        if r['suess']: fc+="Schmeckt nach Sünde, zählt wie Salat 😉\n"
        fc+=f"Bleib satt! 💪\n\n{r['frage']}"
        alt=NAME[key]; suess=r['suess']; neu=(key!='ToastHawaii'); zul=('26.11.' if key=='ToastHawaii' else None)
    else:
        q=ALT[key]; k=q['kcal']; suess=True; neu=False; alt=q['alt']
        old=q['text'].split(' Rezept im')[0].split()[-1]
        assert old!=EMO[key], (key,old)
        text=q['text'].replace(old,EMO[key],1); fc=q['fc']
        if '\n\n📖' in fc: fc=fc.split('\n\n📖')[0]
        zul={'Zitronenkuchen':'23.11.','Eierschecke':'13.11.'}[key]
    # YouTube-Zeile unter jedem 2. Rezept (ab Mo 30.11.), am Ende des 1. Kommentars
    if n%2==0: fc+=f"\n\n{YT}"; yt_n+=1
    low=(text+fc).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','📖'): assert w not in low,(key,w)
    assert ('http' not in low) or (YT.lower() in low), key
    tg=[w for w in text.split() if w.startswith('#')]; assert tg[-1]=='#fitmitkev' and 2<=len(tg)<=5, key
    assert 'Rezept im 1. Kommentar' in text and k<=500
    posts.append(dict(n=n,key=key,date=f'2026-11-30T{zeit}:00',text=text,fc=fc,media=URL.format(f'G107-{key}-ohneBox'),alt=alt,board=f'G107-{key}-ohneBox',
                      kcal=k,suess=bool(suess),neu=neu,zuletzt=zul,hashtags=len(tg)))
FEST={'15:00':('YouTube-Reihe: Ofenblech mit Hähnchen und Kürbis (schon eingeplant, Id 444545485)',None),'16:45':('Reel Mutzen ohne Fritteuse (FB 444911985, IG 444912097)',True),
      '17:45':('Mehrwert-Beitrag (NEU, wird getrennt gebaut)',None),'18:15':('Protein-Rezept Zimtschnecken-Oats, süß (Id 445393909)',True),
      '20:15':('Buch-Beitrag Festtagsküche (NEU, wird getrennt gebaut)',None),'20:45':('Protein-Rezept Dunkler Schokopudding, süß (Id 445393975)',True)}
seq=sorted([(p['date'][11:16],p['suess']) for p in posts]+[(t,s) for t,(x,s) in FEST.items() if t!='16:45'])
for a,b in zip(seq,seq[1:]): assert not (a[1] and b[1]), ('zwei süße hintereinander',a,b)
assert sum(p['suess'] for p in posts)==9 and len(posts)==17
json.dump(posts,open(f"{D}/out/montag_posts.json","w"),ensure_ascii=False,indent=1)
alle=[(p['date'][11:16],f"{p['n']:02d} · {'süß ' if p['suess'] else 'herz'} · {p['alt']} · {p['kcal']} kcal · "+('NEU' if p['neu'] else 'Wiederholer mit NEUEM Foto, zuletzt '+p['zuletzt'])+(' · YouTube-Zeile' if p['n']%2==0 else '')) for p in posts]+[(t,'–– · fest · '+x) for t,(x,s) in FEST.items()]
with open(f"{D}/out/posting-plan-montag.txt","w") as fh:
    fh.write("Posting-Plan Montag 30.11.2026 – 17 Rezepte (14 neu, 3 Wiederholer mit neuem Foto), 9 süße Plätze alle mit neuem Bild.\n")
    fh.write("Dazu fest: 15:00 YouTube-Reihe, 16:45 Mutzen-Reel, 17:45 Mehrwert, 18:15 und 20:45 Protein-Rezepte, 20:15 Buch-Beitrag.\nYouTube-Zeile am Ende des 1. Kommentars unter jedem 2. Rezept.\n\n")
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/texte-montag.txt","w") as fh:
    for p in posts: fh.write(f"===== {p['n']:02d} · {p['date'][11:16]} · {p['alt']}{'  ·  NEU' if p['neu'] else '  ·  Wiederholer, neues Foto'}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\nBILD: {p['media']}\n\n\n")
print(open(f"{D}/out/posting-plan-montag.txt").read())
