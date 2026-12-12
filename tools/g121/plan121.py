# -*- coding: utf-8 -*-
# G121 – So 13.12. (3. Advent): 11 Rezepte + Buch-Rezept 20:00. Meta-Regeln (Frage im Text, 4–5 Hashtags) und Schutz gegen Rezept-Apps (Kev 9.12., 22:32: 0 → O, Namens- und Speicherzeile).
import json, os, re, sys
import g121_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-13'
DO=[('06:00','ToffifeeBowl'),('08:00','PizzaHawaii'),('09:00','Gewuerzkuchen'),('10:00','BrownieBowl'),('11:00','GedeckterApfel'),
    ('12:00','GefuellteChampignons'),('13:00','AnanasGestuerzt'),('16:00','MandarinenSchmand'),('18:00','CheeseburgerAuflauf'),('21:00','Mutzen'),('22:00','MaulwurfBowl')]
ART={'ToffifeeBowl':'Bowl · Wiederholer (zuletzt 27.11.), neues Foto','PizzaHawaii':'herzhaft · Variante zum Treffer Pizza-Schnecken (Fr 46.355), Wiederholer (21.11.), neues Foto',
     'Gewuerzkuchen':'verlässlicher Treffer · Wiederholer (zuletzt 27.11.), neues Foto','BrownieBowl':'Bowl · Wiederholer (zuletzt 24.11.), neues Foto',
     'GedeckterApfel':'TEST 11:00 · neu (Klassiker wie bei Oma)','GefuellteChampignons':'herzhaft · neu, Variante zum Treffer Champignons (Fr 26.714)',
     'AnanasGestuerzt':'TEST 13:00 (USA-Trend „Pineapple Upside-Down Cake“) · neu','MandarinenSchmand':'Blechkuchen · Wiederholer (zuletzt 26.11.), neues Foto',
     'CheeseburgerAuflauf':'herzhaft · Wiederholer (zuletzt 23.11.), neues Foto','Mutzen':'verlässlicher Treffer · Wiederholer (zuletzt 28.11.), neues Foto',
     'MaulwurfBowl':'Bowl · Wiederholer (zuletzt 19.11.), neues Foto'}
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
posts=[dict(tag='So',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G121-{key}-ohneBox'),**build(key)) for zeit,key in DO]
r=G.ALLE['KaesespaetzleBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(405,28)
FC_BUCH="""Käsespätzle in leicht

Wie auf der Hütte, mit halb so viel Fett: Reibekäse light, Hüttenkäse und Skyr statt Bergkäse und Sahne, dazu Röstzwiebeln aus dem Ofen.

Zutaten (4 Portionen):
• 500 g Spätzle (Kühlregal)
• 2 Zwiebeln
• 150 g Reibekäse light
• 150 g Skyr
• 100 ml Milch (1,5 %)
• 150 g Hüttenkäse
• 1 EL Öl
• 2 EL Schnittlauch
• Salz, Pfeffer, Muskat

So geht's:
1. Zwiebeln in Ringe schneiden, mit Öl und Salz mischen und bei 200 °C Ober-/Unterhitze 15 Minuten im Ofen rösten.
2. Spätzle nach Packung erhitzen. Skyr, Milch, Hüttenkäse und die Hälfte des Reibekäses verrühren, unter die heißen Spätzle heben und mit Salz, Pfeffer und Muskat würzen.
3. In eine Auflaufform geben, restlichen Käse darüberstreuen und bei 200 °C 10 Minuten überbacken. Mit Röstzwiebeln und Schnittlauch servieren.

Nährwerte pro Portion: ca. 405 kcal | 28 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Wohlfühlküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='So',key='KaesespaetzleBuch',date=f'{TAG}T20:00:00',media=URL.format('G121-KaesespaetzleBuch-ohneBox'),alt=G.NAME['KaesespaetzleBuch'],
  kcal=k,suess=False,text=kopf(k,r['portion'],G.EMO['KaesespaetzleBuch'],r['frage'],r['tags']),fc=FC_BUCH))
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='KaesespaetzleBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    t=p['date'][11:16]; assert t[3:]=='00' and t not in ('07:00','14:00','19:00'), (p['key'],t)
assert len({p['date'] for p in posts})==len(posts)==12
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g121_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel NEU Bienenstich in leicht (FB + IG, ohne Untertitel)','14:00':'Reel NEU Tiramisu-Skyr-Kuchen (FB + IG, ohne Untertitel)',
      '15:00':'YouTube-Hinweis Frosta-Test (schon eingeplant, letzter der Reihe)','17:00':'Mehrwert MW20 Plätzchen-Check (neu)',
      '19:00':'Reel NEU Skyr-Kuchen mit Spekulatius (FB + IG, ohne Untertitel)','19:00 ':'Short Kalter Hund mit Skyr (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-So.txt","w") as fh:
    fh.write("SONNTAG 13.12. (3. ADVENT) – STUNDEN-RASTER (Kev 10.12.): jede volle Stunde 06–22 Uhr, Reels 07/14/19. 11 Rezepte (3 Bowls, 3 herzhafte, 2 Tests), Mehrwert 17:00, YouTube 15:00, Buch 20:00. Schutz gegen Rezept-Apps aktiv. Jedes Bild ist neu.\n")
    alle=[(p['date'][11:16], f"Buch-Rezept Käsespätzle in leicht · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Wohlfühlküche in leicht“)" if p['key']=='KaesespaetzleBuch'
           else f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}") for p in posts]+list(FEST.items())
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-So.txt","w") as fh:
    for p in posts: fh.write(f"===== So {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-So.txt").read())
