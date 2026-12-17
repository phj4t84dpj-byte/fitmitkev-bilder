# -*- coding: utf-8 -*-
# G123 – Mo 14.12.: 12 Rezepte + Buch-Rezept 20:00 im Stunden-Raster (06–22, Reels 07/14/19, MW 17:00). Schutz gegen Rezept-Apps aktiv.
import json, os, re, sys
import g123_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-14'
DO=[('06:00','SnickersBowl'),('08:00','Pfannkuchen'),('09:00','Zitronenkuchen'),('10:00','ZimtBowl'),('11:00','Puddingplaetzchen'),('12:00','CurrywurstPommes'),
    ('13:00','ApfelZimtAuflauf'),('15:00','BountyKuchen'),('16:00','Tassenkuchen'),('18:00','TortelliniAuflauf'),('21:00','Spitzbuben'),('22:00','PrinzenrolleBowl')]
ART={'SnickersBowl':'Bowl · Wiederholer, neues Foto','Pfannkuchen':'herzhaft · Wiederholer, neues Foto','Zitronenkuchen':'Treffer (30.11.) · Wiederholer, neues Foto',
     'ZimtBowl':'Bowl · Wiederholer, neues Foto','Puddingplaetzchen':'TEST 11:00 · neu (Klassiker, bei zwei Mitbewerbern am 12.12.)',
     'CurrywurstPommes':'herzhaft · neu, Variante zum Treffer Currywurst-Nudelauflauf (Sa 12.12.)','ApfelZimtAuflauf':'TEST 13:00 (USA-Trend „Overnight Apple Cinnamon Roll Casserole“) · neu',
     'BountyKuchen':'Blechkuchen · Wiederholer, neues Foto','Tassenkuchen':'Wiederholer, neues Foto','TortelliniAuflauf':'herzhaft · Wiederholer, neues Foto',
     'Spitzbuben':'Plätzchen · Wiederholer, neues Foto','PrinzenrolleBowl':'Bowl · Wiederholer, neues Foto'}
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
posts=[dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G123-{key}-ohneBox'),**build(key)) for zeit,key in DO]
r=G.ALLE['BiskuitrolleBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(130,7)
# Wortgleich aus „Weihnachtsbäckerei in leicht“, Kuchen & Stollen · 26 (bundle.txt ~Z. 2880–2912); nur der Seitenverweis „(selbst gemacht: S. 47)“ fällt weg.
FC_BUCH="""Spekulatius-Biskuitrolle

Die Biskuitrolle von Omas Kaffeetafel als Weihnachtsversion: luftiger Biskuit, Spekulatius-Creme und Keksbrösel.

Zutaten (12 Stücke):
• 4 Eier
• 120 g Erythrit (60 g Biskuit, 60 g Creme) + etwas zum Bestreuen
• 80 g Dinkelmehl
• 30 g Speisestärke
• 300 g Skyr
• 150 g Frischkäse light
• 6 Spekulatius
• 40 g Spekulatius-Creme
• ½ TL Backpulver
• 1 Prise Salz

So geht's:
1. Eier trennen. Eigelb mit 60 g Erythrit 5 Minuten hell und dick aufschlagen. Mehl, Stärke und ½ TL Backpulver unterheben. Eiweiß mit einer Prise Salz steif schlagen und unterheben.
2. Auf ein Blech (30 × 40 cm) mit Backpapier streichen und bei 200 °C Ober-/Unterhitze 10–12 Minuten backen. Sofort auf ein mit Erythrit bestreutes Küchentuch stürzen, Papier abziehen, mit dem Tuch aufrollen und auskühlen lassen.
3. Skyr, Frischkäse, 60 g gemahlenes Erythrit und Spekulatius-Creme glatt rühren. 4 Spekulatius fein zerbröseln und unterrühren.
4. Biskuit entrollen, mit der Creme bestreichen, wieder aufrollen und 2 Stunden kalt stellen. Die restlichen 2 Spekulatius zerbröseln, darüberstreuen und in 12 Stücke schneiden.

Nährwerte pro Stück: ca. 130 kcal | 7 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Weihnachtsbäckerei in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Mo',key='BiskuitrolleBuch',date=f'{TAG}T20:00:00',media=URL.format('G123-BiskuitrolleBuch-ohneBox'),alt=G.NAME['BiskuitrolleBuch'],
  kcal=k,suess=True,text=kopf(k,r['portion'],G.EMO['BiskuitrolleBuch'],r['frage'],r['tags']),fc=FC_BUCH))
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit','glasform','im glas'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='BiskuitrolleBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    t=p['date'][11:16]; assert t[3:]=='00' and t not in ('07:00','14:00','17:00','19:00'), (p['key'],t)
assert len({p['date'] for p in posts})==len(posts)==13
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g123_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel NEU (FB + IG) – Idee unten','14:00':'Reel TEST Kartoffel-Ei-Auflauf mit Fakt-Einstieg (FB + IG, schon eingeplant)',
      '17:00':'Mehrwert MW21 Stollen-Check (neu)','19:00':'Reel NEU (FB + IG) – Idee unten','19:00 ':'Short Zimtsterne (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Mo.txt","w") as fh:
    fh.write("MONTAG 14.12. – STUNDEN-RASTER: jede volle Stunde 06–22 Uhr, Reels 07/14/19. 12 Rezepte (3 Bowls, 3 herzhafte, 2 Tests), Mehrwert 17:00, Buch 20:00. Schutz gegen Rezept-Apps aktiv. Jedes Bild ist neu.\n")
    alle=[(p['date'][11:16], f"Buch-Rezept Spekulatius-Biskuitrolle · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Weihnachtsbäckerei in leicht“)" if p['key']=='BiskuitrolleBuch'
           else f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}") for p in posts]+list(FEST.items())
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Mo.txt","w") as fh:
    for p in posts: fh.write(f"===== Mo {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Mo.txt").read())
