# -*- coding: utf-8 -*-
# G114 – Mo 7.12.: 22 Beiträge wie am Samstag = 20 Rezepte (19 süß + 12:20 herzhafter Weihnachtsmarkt-Klassiker), Mehrwert 17:45, Buch-Rezept 20:15.
# Schon eingeplant (nicht in g114_posts.json): 13:00 Apfel-Zimt-Kuchen nach Amish-Art (tools/us1).
# Keine YouTube-Zeile unter den Rezepten (Kev 1.12.). Buch-Kommentar wortgleich aus dem Buch. Eingeplant wird erst nach Kevs Go.
import json, os, re
import g114_data as G
import suesse
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-07'
MI=[('06:10','SpekKaese'),('06:50','KokosWoelkchen'),('07:35','KalterHundSpek'),('08:20','Nussecken'),('09:00','RocherKuchen'),('09:40','SchokoZimtsterne'),
    ('10:20','SchokoOhneMehl'),('11:00','Rotkaeppchen'),('11:40','Spritzkuchen'),('12:20','HandbrotChampignon'),('13:40','Selterskuchen'),('14:20','Buttermilchkuchen'),
    ('15:40','NougatSpitzbuben'),('16:20','GewuerzZimtguss'),('17:00','Zupfkuchen'),('18:15','Magenbrot'),('19:15','Puddingbrezel'),('20:45','Rumkugeln'),('21:30','Spritzgebaeck')]
ART={'SpekKaese':'Variante vom Käsekuchen ohne Boden','KalterHundSpek':'Variante vom Kalten Hund mit Skyr','RocherKuchen':'Variante vom Bounty-Kuchen',
     'SchokoZimtsterne':'Variante von den Zimtsternen aus Haferflocken','SchokoOhneMehl':'Variante vom Zitronenkuchen ohne Mehl und Butter',
     'Rotkaeppchen':'TEST 11:00 · komplett neues Rezept','Spritzkuchen':'Variante von den Mutzen ohne Fritteuse',
     'HandbrotChampignon':'herzhaft · Weihnachtsmarkt-Klassiker · Variante vom Handbrot','Selterskuchen':'Variante vom Fanta-Kuchen',
     'Buttermilchkuchen':'komplett neues Rezept','NougatSpitzbuben':'Variante von den Spitzbuben mit Marmelade','GewuerzZimtguss':'Variante von Omas Gewürzkuchen vom Blech',
     'Magenbrot':'komplett neues Rezept','Puddingbrezel':'komplett neues Rezept',
     'KokosWoelkchen':'Rezept aus dem Archiv (zuletzt 23.11.), neues Foto','Nussecken':'Rezept aus dem Archiv (zuletzt 23.11.), neues Foto',
     'Rumkugeln':'Rezept aus dem Archiv (zuletzt 23.11.), neues Foto','Zupfkuchen':'Rezept aus dem Archiv (zuletzt 18.11.), neues Foto',
     'Spritzgebaeck':'Rezept aus dem Archiv (zuletzt 23.11.), neues Foto'}
def rezept(key):
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    return r,k,p,c,f,lab,zut,steps
def build(key):
    r,k,p,c,f,lab,zut,steps=rezept(key)
    text=f"{k} kcal {lab} {G.EMO[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    zus=suesse.zeile(r,G.macros4)   # „Lieber mit Zucker? …“ mit den Nährwerten der Zucker-Variante (Kev 4.12., 00:10)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=text,fc=fc,alt=G.NAME[key],kcal=k,suess=bool(r.get('suess')),neu=not r.get('rep'),rep=r.get('rep'))
posts=[]
for zeit,key in MI:
    posts.append(dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G114-{key}-ohneBox'),**build(key)))
# MW15 17:45 – Mehrwert Lebkuchen-Check
MWT=open(f"{REPO}/mehrwert/MW15-Lebkuchen-Text.txt").read()
posts.append(dict(tag='Mo',key='MW15',date=f'{TAG}T17:45:00',alt='Der Lebkuchen-Check: 8 Lebkuchen-Sorten mit ca. kcal pro Stück',
  media="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/mehrwert/MW15-Lebkuchen.jpg",neu=True,suess=True,kcal=None,rep=None,
  text=MWT.split('BEITRAGSTEXT ====================')[1].split('====================')[0].strip(),
  fc=MWT.split('1. KOMMENTAR ====================')[1].strip()))
# Buch-Rezept 20:15 – Hackbraten mit Käsekern (1 von 36 aus „Wohlfühlküche in leicht“, Seite „Omas Klassiker · 21“), Kommentar wortgleich aus dem Buch
r=G.NEU['HackbratenBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(415,51),(k,p)
FC_BUCH="""Hackbraten mit Käsekern

Saftiger Hackbraten mit cremigem Käsekern, aus magerem Rinderhack und Käse light. Anschneiden und staunen: 415 kcal und 51 g Eiweiß pro Portion statt 650! Dazu passt ein grüner Salat (nicht eingerechnet).

Zutaten (4 Portionen, Kastenform 25 cm):
• 700 g Rinderhack (5 % Fett)
• 1 Ei
• 40 g zarte Haferflocken
• 1 Zwiebel
• 1 EL Senf
• 150 g Käse light in Scheiben (ca. 8 Scheiben)
• 2 EL Tomatenmark
• 1 TL Paprikapulver
• Salz, Pfeffer

So geht's:
1. Zwiebel fein würfeln. Hack, Ei, Haferflocken, Zwiebel, Senf, Paprikapulver, Salz und Pfeffer gut verkneten.
2. Die Hälfte der Masse in eine mit Backpapier ausgelegte Kastenform (25 cm) drücken und in der Mitte eine Rinne formen.
3. Käsescheiben übereinanderlegen, fest aufrollen und als Strang in die Rinne legen. Mit der restlichen Hackmasse rundum gut verschließen.
4. Tomatenmark mit 2 EL Wasser verrühren und darüberstreichen.
5. Bei 180 °C Ober-/Unterhitze 55–60 Minuten backen (Garprobe: Beim Einstechen tritt klarer Saft aus). 10 Minuten ruhen lassen und in Scheiben schneiden.

Nährwerte pro Portion: ca. 415 kcal | 51 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Mo',key='HackbratenBuch',date=f'{TAG}T20:15:00',media=URL.format('G114-HackbratenBuch-ohneBox'),alt=G.NAME['HackbratenBuch'],
  kcal=k,suess=False,neu=True,rep=None,
  text=f"{k} kcal {r['portion']} {G.EMO['HackbratenBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','gta'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='HackbratenBuch': assert 'http' not in low and '📖' not in low, p['key']
    if p['key']!='MW15': assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
assert len({p['date'] for p in posts})==len(posts)==21, len(posts)
assert not {p['date'][11:16] for p in posts}&{'13:00'}
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g114_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Lebkuchen vom Blech (schon eingeplant)','13:00':'TEST 13:00 · Apfel-Zimt-Kuchen nach Amish-Art · schon eingeplant',
      '15:00':'YouTube-Hinweis (schon eingeplant)','19:00':'Short (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Mo.txt","w") as fh:
    fh.write("MONTAG 7.12. – 20 Rezepte (19 süß + 12:20 herzhafter Weihnachtsmarkt-Klassiker), Mehrwert 17:45, Buch-Rezept 20:15. Jedes Bild ist neu.\n")
    alle=[]
    for p in posts:
        t=p['date'][11:16]
        if p['key']=='MW15': alle.append((t,'Mehrwert · Lebkuchen-Check (NEU)'))
        elif p['key']=='HackbratenBuch': alle.append((t,f"Buch-Rezept Hackbraten mit Käsekern · {p['kcal']} kcal · Buch-Link im 1. Kommentar (NEU, aus „Wohlfühlküche in leicht“, herzhaft)"))
        else: alle.append((t,f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}"))
    alle+=[(t,x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Mo.txt","w") as fh:
    for p in posts: fh.write(f"===== Mo {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Mo.txt").read())
