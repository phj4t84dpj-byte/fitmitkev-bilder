# -*- coding: utf-8 -*-
# G116 – Mi 9.12.: Test-Tag mit 10 Rezepten (davon 13:00 USA-Test), Mehrwert MW17 17:45, Buch-Rezept 20:15.
import json, os, re
import g116_data as G
import suesse
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-09'
MI=[('06:50','Hefezopf'),('08:20','Berliner'),('09:40','OrangenWoelkchen'),('11:00','Zuckerkuchen'),('11:40','BenjaminBowl'),('12:20','Reibekuchen'),
    ('13:00','GewuerzKaesekuchen'),('14:20','PinguiBowl'),('15:40','KalterHundNougat'),('16:40','Bethmaennchen')]
ART={'Hefezopf':'Wiederholer (zuletzt 22.11.), neues Foto','Berliner':'neu · Bäcker-/Kirmes-Klassiker','OrangenWoelkchen':'Variante der Wölkchen (Winter-Wölkchen 187.000)',
     'Zuckerkuchen':'TEST 11:00 · komplett neues Rezept (Nostalgie)','BenjaminBowl':'Wiederholer (zuletzt 24.11., 283.000), neues Foto',
     'Reibekuchen':'herzhaft · Weihnachtsmarkt-Klassiker · Wiederholer (zuletzt 21.11.), neues Foto','GewuerzKaesekuchen':'TEST 13:00 (USA-Trend) · neu',
     'PinguiBowl':'neu · Kinder-Süßigkeit-Bowl','KalterHundNougat':'Variante vom Kalter Hund (Mo 5,6-fach Tagesbester)','Bethmaennchen':'neu · kleine Zahl pro Stück'}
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
    posts.append(dict(tag='Mi',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G116-{key}-ohneBox'),**build(key)))
MWT=open(f"{REPO}/mehrwert/MW17-Heiligabend-Text.txt").read()
posts.append(dict(tag='Mi',key='MW17',date=f'{TAG}T17:45:00',alt='Heiligabend-Check: 4 Tausche fürs Festessen mit ca. kcal',
  media="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/mehrwert/MW17-Heiligabend.jpg",suess=False,kcal=None,
  text=MWT.split('BEITRAGSTEXT ====================')[1].split('====================')[0].strip(),
  fc=MWT.split('1. KOMMENTAR ====================')[1].strip()))
r=G.NEU['GermknoedelBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(395,21)
FC_BUCH="""Germknödel ohne Hefe

Fluffige Knödel aus Quarkteig mit Pflaumenmus, Mohn und Vanillesoße.

Zutaten (4 Knödel):
• 250 g Magerquark
• 250 g Dinkelmehl
• 1 Ei
• 50 g Erythrit (20 g Teig, 10 g Mohn, 20 g Soße)
• 80 g Pflaumenmus
• 20 g gemahlener Mohn
• 400 ml Milch (1,5 %)
• 15 g Vanillepudding-Pulver
• 1 Päckchen Backpulver
• 1 Prise Salz

So geht's:
1. Quark, Ei, 20 g Erythrit und eine Prise Salz verrühren. Mehl und Backpulver unterkneten.
2. Teig in 4 Stücke teilen, flach drücken, je 20 g Pflaumenmus in die Mitte geben, gut verschließen und zu Kugeln formen.
3. In einem Dämpfeinsatz über leicht kochendem Wasser zugedeckt 20 Minuten dämpfen (Deckel nicht öffnen).
4. Für die Soße Milch mit Puddingpulver und 20 g Erythrit unter Rühren aufkochen.
5. Mohn mit 10 g fein gemahlenem Erythrit mischen. Knödel mit Vanillesoße begießen und mit Mohn bestreuen.

Nährwerte pro Knödel: ca. 395 kcal | 21 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Mi',key='GermknoedelBuch',date=f'{TAG}T20:15:00',media=URL.format('G116-GermknoedelBuch-ohneBox'),alt=G.NAME['GermknoedelBuch'],
  kcal=k,suess=True,text=f"{k} kcal {r['portion']} {G.EMO['GermknoedelBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='GermknoedelBuch': assert 'http' not in low and '📖' not in low, p['key']
    if p['key']!='MW17': assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
assert len({p['date'] for p in posts})==len(posts)==12
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g116_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Zitronenkuchen (FB + IG, mit Untertiteln, schon eingeplant)','15:00':'YouTube-Hinweis Pide & Paprika (schon eingeplant)',
      '18:00':'Reel Käsekuchen ohne Boden (FB + IG, mit Untertiteln, schon eingeplant)','19:00':'Short Spekulatius-Käsekuchen (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Mi.txt","w") as fh:
    fh.write("MITTWOCH 9.12. – Test-Tag mit 10 Rezepten (Plan aus der 50-Tage-Analyse: süße Treffer-Kandidaten auf 11–13 und 15–17 Uhr), Mehrwert 17:45, Buch-Rezept 20:15. Jedes Bild ist neu.\n")
    alle=[]
    for p in posts:
        t=p['date'][11:16]
        if p['key']=='MW17': alle.append((t,'Mehrwert · Heiligabend-Check: 4 Tausche fürs Festessen (NEU)'))
        elif p['key']=='GermknoedelBuch': alle.append((t,f"Buch-Rezept Germknödel ohne Hefe · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Festtagsküche in leicht“)"))
        else: alle.append((t,f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}"))
    alle+=[(t,x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Mi.txt","w") as fh:
    for p in posts: fh.write(f"===== Mi {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Mi.txt").read())
