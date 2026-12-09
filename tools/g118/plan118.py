# -*- coding: utf-8 -*-
# G118 – Do 10.12.: 10 Rezepte + Buch-Rezept 20:15. Texte nach den Meta-Regeln vom 9.12. (Frage im Beitragstext, 4–5 Hashtags).
import json, os, re, sys
import g118_data as G
import suesse
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-10'
DO=[('06:10','MilchschnitteBowl'),('08:20','DoenerKartoffeln'),('09:40','PuddingStreusel'),('11:00','Schokomakronen'),('11:40','SpekKaeseBowl'),
    ('12:20','LaugenBrezeln'),('13:00','SchokoKnusper'),('14:20','MarmorBowl'),('15:40','Flammkuchen'),('16:40','Baumkuchen')]
ART={'MilchschnitteBowl':'Bowl · Wiederholer (zuletzt 18.11.), neues Foto','DoenerKartoffeln':'herzhaft · Wiederholer (zuletzt 25.11.), neues Foto',
     'PuddingStreusel':'Wiederholer (zuletzt 22.11.), neues Foto','Schokomakronen':'TEST 11:00 · neu, kleine Zahl pro Stück',
     'SpekKaeseBowl':'Bowl · Wiederholer (zuletzt 19.11.), neues Foto','LaugenBrezeln':'herzhaft · Wiederholer (zuletzt 26.11.), neues Foto',
     'SchokoKnusper':'TEST 13:00 (USA-Trend) · neu','MarmorBowl':'Bowl · Wiederholer (zuletzt 21.11.), neues Foto',
     'Flammkuchen':'herzhaft · Wiederholer (zuletzt 25.11.), neues Foto','Baumkuchen':'aus dem Archiv, neues Foto'}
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
posts=[dict(tag='Do',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G118-{key}-ohneBox'),**build(key)) for zeit,key in DO]
r=G.ALLE['PaprikaBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(365,38)
FC_BUCH="""Gefüllte Paprika mit Hack und Reis

Gefüllte Paprika wie bei Oma: Hack, Reis, Tomatensoße, nur mit magerem Hack und Skyr in der Soße statt Sahne. 365 kcal pro Portion statt 650, und 38 g Eiweiß!

Zutaten (4 Portionen):
• 4 Paprika
• 500 g Rinderhack (5 %)
• 100 g Reis (roh)
• 1 Zwiebel
• 500 g passierte Tomaten
• 100 g Skyr
• 60 g geriebener Käse light
• 1 Bund Petersilie
• Salz, Pfeffer, 1 TL Paprikapulver, 1 TL Erythrit

So geht's:
1. Reis nach Packung kochen. Zwiebel würfeln und mit dem Hack krümelig anbraten, mit Salz, Pfeffer und Paprikapulver würzen. Reis und gehackte Petersilie untermischen.
2. Paprika oben einen Deckel abschneiden, Kerne entfernen und mit der Hackmasse füllen.
3. Passierte Tomaten mit Skyr, Salz, Pfeffer und 1 TL Erythrit verrühren und in eine Auflaufform gießen. Paprika hineinsetzen, Käse darauf streuen.
4. Abgedeckt bei 180 °C Ober-/Unterhitze 40 Minuten backen, dann 10 Minuten ohne Deckel, bis der Käse goldbraun ist.

Nährwerte pro Portion: ca. 365 kcal | 38 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Do',key='PaprikaBuch',date=f'{TAG}T20:15:00',media=URL.format('G118-PaprikaBuch-ohneBox'),alt=G.NAME['PaprikaBuch'],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO['PaprikaBuch'],r['frage'],r['tags']),fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='PaprikaBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    t=p['date'][11:16]; assert not ('06:20'<=t<='07:40' or '17:20'<=t<='18:40'), (p['key'],t)
assert len({p['date'] for p in posts})==len(posts)==11
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g118_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Quarkbällchen mit Schokokern (FB + IG, schon eingeplant)','15:00':'YouTube-Hinweis Orange Chicken (schon eingeplant)',
      '18:00':'Reel 1 Teig – 3 Sorten Plätzchen (FB + IG, schon eingeplant)','19:00':'Short Zimtschnecken-Bowl (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Do.txt","w") as fh:
    fh.write("DONNERSTAG 10.12. – 10 Rezepte (3 Bowls nur für dich, 3 herzhafte), Buch-Rezept 20:15. Jedes Bild ist neu. Kein Bildbeitrag 06:20–07:40 und 17:20–18:40.\n")
    alle=[(p['date'][11:16], f"Buch-Rezept Gefüllte Paprika · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Wohlfühlküche in leicht“)" if p['key']=='PaprikaBuch'
           else f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}") for p in posts]+list(FEST.items())
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Do.txt","w") as fh:
    for p in posts: fh.write(f"===== Do {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Do.txt").read())
