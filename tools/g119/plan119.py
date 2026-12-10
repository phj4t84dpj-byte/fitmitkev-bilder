# -*- coding: utf-8 -*-
# G119 – Fr 11.12.: 10 Rezepte + Buch-Rezept 20:15. Meta-Regeln (Frage im Text, 4–5 Hashtags) und Schutz gegen Rezept-Apps (Kev 9.12., 22:32: 0 → O, Namens- und Speicherzeile).
import json, os, re, sys
import g119_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-11'
DO=[('06:00','ZimtschneckenOats'),('08:00','PizzaSchnecken'),('09:00','WinterWoelkchen'),('10:00','YoguretteBowl'),('11:00','LebkuchenSkyr'),
    ('12:00','Champignons'),('13:00','CranberrySchnitten'),('16:00','RaffaelloBowl'),('18:00','GyrosAuflauf'),('21:00','Engelsaugen'),('22:00','GriessBowl')]
ART={'ZimtschneckenOats':'Bowl · Wiederholer Top 20 (zuletzt 19.11.), neues Foto','PizzaSchnecken':'herzhaft · Variante zum Treffer Pizzabrötchen (zuletzt 15.11.), neues Foto',
     'WinterWoelkchen':'Wiederholer Top 20 (zuletzt 25.11.), neues Foto','LebkuchenSkyr':'TEST 11:00 · neu (Skyr-Kuchen-Familie)',
     'YoguretteBowl':'Bowl · neu, Variante zum Treffer Pingui-Bowl','Champignons':'herzhaft · Weihnachtsmarkt (zuletzt 13.11.), neues Foto',
     'CranberrySchnitten':'TEST 13:00 (USA-Trend) · neu','RaffaelloBowl':'Bowl · neu, Variante zur Raffaello-Torte',
     'GyrosAuflauf':'herzhaft · Wiederholer (zuletzt 26.11.), neues Foto','Engelsaugen':'Wiederholer (zuletzt 26.11.), neues Foto','GriessBowl':'Bowl · neu (Abend-Platz)'}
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
posts=[dict(tag='Fr',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G119-{key}-ohneBox'),**build(key)) for zeit,key in DO]
r=G.ALLE['CrossiesBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(50,1)
FC_BUCH="""Zimt-Schoko-Crossies

Schoko-Crossies wie früher, diesmal mit Zimt und Mandeln – ganz ohne Backen und ohne Kokosfett. In 15 Minuten fertig: 50 kcal pro Crossie!

Zutaten (ca. 20 Stück):
• 80 g Cornflakes
• 100 g Zartbitterschokolade
• 20 g Mandelblättchen
• 1 TL Zimt
• Prise Salz

So geht's:
1. Mandelblättchen in einer Pfanne ohne Fett goldbraun rösten und abkühlen lassen.
2. Schokolade über dem Wasserbad schmelzen und Zimt und eine Prise Salz einrühren.
3. Cornflakes und Mandeln in eine Schüssel geben, Schokolade darübergießen und vorsichtig vermengen, bis alles überzogen ist.
4. Mit zwei Teelöffeln 20 kleine Häufchen auf Backpapier setzen.
5. Im Kühlschrank 30 Minuten fest werden lassen und kühl aufbewahren.

Nährwerte pro Crossie: ca. 50 kcal | 1 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Weihnachtsbäckerei in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Fr',key='CrossiesBuch',date=f'{TAG}T20:00:00',media=URL.format('G119-CrossiesBuch-ohneBox'),alt=G.NAME['CrossiesBuch'],
  kcal=k,suess=True,text=kopf(k,r['portion'],G.EMO['CrossiesBuch'],r['frage'],r['tags']),fc=FC_BUCH))
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='CrossiesBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    t=p['date'][11:16]; assert t[3:]=='00' and t not in ('07:00','14:00','19:00'), (p['key'],t)
assert len({p['date'] for p in posts})==len(posts)==12
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g119_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Herzhafte Käse-Sterne (FB + IG, schon eingeplant)','14:00':'Reel NEU (FB + IG, im Bau)','15:00':'YouTube-Hinweis Lángos (schon eingeplant)',
      '17:00':'Mehrwert MW18 Schoko-Check (schon eingeplant, von 17:15 vorgezogen)','19:00':'Reel Spekulatius-Skyr-Kuchen mit Zimtstern-Boden (FB + IG, schon eingeplant, von 18:00 verschoben)',
      '19:00 ':'Short Nussecken (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Fr.txt","w") as fh:
    fh.write("FREITAG 11.12. – NEUES RASTER (Kev 10.12.): jede volle Stunde 06–22 Uhr, Reels 07/14/19. 11 Rezepte (4 Bowls, 3 herzhafte), Mehrwert 17:00, YouTube 15:00, Buch 20:00. Neu: Schutz gegen Rezept-Apps (0 → O, Namens- und Speicherzeile). Jedes Bild ist neu. \n")
    alle=[(p['date'][11:16], f"Buch-Rezept Zimt-Schoko-Crossies · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Weihnachtsbäckerei in leicht“)" if p['key']=='CrossiesBuch'
           else f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}") for p in posts]+list(FEST.items())
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Fr.txt","w") as fh:
    for p in posts: fh.write(f"===== Fr {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Fr.txt").read())
