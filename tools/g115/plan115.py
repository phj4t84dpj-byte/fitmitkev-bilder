# -*- coding: utf-8 -*-
# G115 – Di 8.12.: Test-Tag mit 10 Rezepten (8 hier + 13:00 Samtkuchen + 19:15 Zimtschnecken-Skyr-Kuchen, beide schon eingeplant), Mehrwert 17:45, Buch-Rezept 20:15.
import json, os, re
import g115_data as G
import suesse
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-08'
MI=[('06:50','Milchreis'),('08:20','BratapfelKaese'),('09:40','Gluehweinkuchen'),('11:00','Prasselkuchen'),('12:20','RacletteBrot'),
    ('14:20','ApfelOhneMehl'),('15:40','SchokoMousse'),('17:00','MarmorBlech')]
ART={'Milchreis':'Rezept aus dem Archiv (zuletzt 21.11.), neues Foto','BratapfelKaese':'Variante vom Käsekuchen ohne Boden',
     'Gluehweinkuchen':'Variante vom Rotweinkuchen (zweimal Tagesbester)','Prasselkuchen':'TEST 11:00 · komplett neues Rezept',
     'RacletteBrot':'herzhaft · Weihnachtsmarkt-Klassiker · neu','ApfelOhneMehl':'Variante vom Zitronenkuchen ohne Mehl und Butter',
     'SchokoMousse':'Rezept aus dem Archiv (zuletzt 24.11., 12-fach), neues Foto, jetzt in Schälchen','MarmorBlech':'Variante vom Marmorkuchen (als Reel 517.000 Aufrufe)'}
def build(key):
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    text=f"{k} kcal {lab} {G.EMO[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    zus=suesse.zeile(r,G.macros4)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=text,fc=fc,alt=G.NAME[key],kcal=k,suess=bool(r.get('suess')))
posts=[]
for zeit,key in MI:
    posts.append(dict(tag='Di',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G115-{key}-ohneBox'),**build(key)))
MWT=open(f"{REPO}/mehrwert/MW16-Tauschtricks-Text.txt").read()
posts.append(dict(tag='Di',key='MW16',date=f'{TAG}T17:45:00',alt='Tausch-Tricks für Plätzchenteig: 4 Tausche mit ca. kcal',
  media="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/mehrwert/MW16-Tauschtricks.jpg",suess=True,kcal=None,
  text=MWT.split('BEITRAGSTEXT ====================')[1].split('====================')[0].strip(),
  fc=MWT.split('1. KOMMENTAR ====================')[1].strip()))
r=G.NEU['ButterplaetzchenBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(50,1)
FC_BUCH="""Butterplätzchen zum Ausstechen

Sterne, Herzen, Tannenbäume: der Klassiker zum Backen mit der ganzen Familie, mit Skyr im Teig und Zitronenguss.

Zutaten (40 Kekse):
• 300 g Dinkelmehl
• 100 g Butter (kalt)
• 100 g Skyr
• 80 g Erythrit (60 g Teig, 20 g Guss)
• 1 Ei
• 1 TL Vanilleextrakt
• 1 Zitrone (Saft für den Guss)

So geht's:
1. Mehl, kalte Butter, Skyr, 60 g Erythrit, Ei und Vanille zügig zu einem glatten Teig kneten und 30 Minuten kalt stellen.
2. Teig 4 mm dick ausrollen, 40 Plätzchen ausstechen und bei 170 °C Ober-/Unterhitze 10–12 Minuten backen.
3. 20 g Erythrit fein mahlen, mit 1–2 TL Zitronensaft zu einem dicken Guss rühren und die abgekühlten Plätzchen damit bepinseln.

Nährwerte pro Keks: ca. 50 kcal | 1 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Weihnachtsbäckerei in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Di',key='ButterplaetzchenBuch',date=f'{TAG}T20:15:00',media=URL.format('G115-ButterplaetzchenBuch-ohneBox'),alt=G.NAME['ButterplaetzchenBuch'],
  kcal=k,suess=True,text=f"{k} kcal {r['portion']} {G.EMO['ButterplaetzchenBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','gta','xylit'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='ButterplaetzchenBuch': assert 'http' not in low and '📖' not in low, p['key']
    if p['key']!='MW16': assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
assert len({p['date'] for p in posts})==len(posts)==10
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g115_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'13:00':'TEST 13:00 · Weißer Samtkuchen · schon eingeplant','15:00':'YouTube-Hinweis (schon eingeplant)',
      '18:00':'Reel Omas Gewürzkuchen (schon eingeplant)','19:00':'Short (YouTube, schon eingeplant)',
      '19:15':'Zimtschnecken-Skyr-Kuchen · schon eingeplant (von So 19:15 verschoben)'}
with open(f"{D}/out/Posting-Plan-Di.txt","w") as fh:
    fh.write("DIENSTAG 8.12. – Test-Tag mit 10 Rezepten (Plan: die stärksten Familien in neuer Variante), Mehrwert 17:45, Buch-Rezept 20:15. Jedes Bild ist neu.\n")
    alle=[]
    for p in posts:
        t=p['date'][11:16]
        if p['key']=='MW16': alle.append((t,'Mehrwert · Tausch-Tricks für Plätzchenteig (NEU)'))
        elif p['key']=='ButterplaetzchenBuch': alle.append((t,f"Buch-Rezept Butterplätzchen zum Ausstechen · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Weihnachtsbäckerei in leicht“)"))
        else: alle.append((t,f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}"))
    alle+=[(t,x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Di.txt","w") as fh:
    for p in posts: fh.write(f"===== Di {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Di.txt").read())
