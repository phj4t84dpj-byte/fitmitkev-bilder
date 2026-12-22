# -*- coding: utf-8 -*-
# Reels Mi 23.12.2026: 07:00 Käsespätzle im Raclette-Pfännchen (nur Facebook) · 14:00 Tausch-Duell Kartoffelsalat (Facebook + Instagram, USA-Format, Kev 18.12.) ·
#   19:00 Schokoküchlein mit flüssigem Kern (nur Facebook). 07:00 und 19:00 sind die Videos der Probe-Reels vom 22.12. in Fassung B (Hitze zuerst) mit Folgen-Karte.
# Tausch-Duell: Werte je Portion. Gleich auf beiden Tellern: Kartoffeln 250 g = 188, Gurken 6, Zwiebel ca. 8 → rund 200.
#   Leicht (Rezept g92, 340 kcal): Skyr 62,5 g = 40, Geflügelwürstchen 50 g = 95. Normal (750 kcal, wie im Beitrag vom 22.12., 11:10): Mayonnaise 80 % 54 g = 400, Wiener 50 g = 145.
# Erst nach Kevs Go einplanen. Aufruf: python3 reels2312.py → reels_2312.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'testreels',T+'g112']
import schutz, suesse, tr2212 as T22
from g112_data import macros4
W='/home/claude/ws/reels2312'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor')
def rezept(r):
    k,p,c,f=macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte'])); zus=suesse.zeile(r,macros4)
    return k,p,c,f,lab,zut,steps,zus
out=[]
# --- 07:00 und 19:00: nur Facebook ---
for key,date,tags,datei in (('KaesespaetzlePfaennchen','2026-12-23T07:00:00','#raclette #käsespätzle #racletteideen #heiligabend #fitmitkev','KaesespaetzlePfaennchen_B'),
                            ('SchokoKuechlein','2026-12-23T19:00:00','#schokoküchlein #lavacake #weihnachtsdessert #dessert #fitmitkev','SchokoKuechlein_B')):
    r=dict(T22.R[key]); A={key:r}; suesse.wahl(A); r=A[key]; k,p,c,f,lab,zut,steps,zus=rezept(r)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    text=schutz.beitrag(f"{r['hook']} {k} kcal {lab} statt {r['vs']}.\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}")
    fc=schutz.kommentar(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    out.append(dict(key=key+'FB',date=date,titel=r['titel'],kcal=k,netze=['facebook'],medien=dict(fb=f'reels2312/{datei}_folgen.mp4'),text=text,fc=fc,sprecher=r['sprecher'].format(k=k),hinweis='Probe-Reel vom 22.12., Fassung B (Hitze zuerst); läuft auf Instagram schon als Probe-Reel'))
# --- 14:00: Tausch-Duell ---
r=T22.get('g92','Kartoffelsalat'); A={'Kartoffelsalat':r}; suesse.wahl(A); k,p,c,f,lab,zut,steps,zus=rezept(r); assert k==340,k
tit='Kartoffelsalat mit Würstchen: normal gegen leicht'
vergl=("Auf beiden Tellern liegen die gleichen Kartoffeln, Gewürzgurken und Zwiebeln (rund 200 kcal). Den Unterschied machen nur zwei Zutaten:\n"
       "• 3 EL Mayonnaise (rund 400 kcal) → 3 EL Skyr (rund 40 kcal)\n• Wiener (rund 145 kcal) → Geflügelwürstchen (rund 95 kcal)\nZusammen sind das rund 750 kcal gegen 340 kcal pro Portion.")
kern=f"{vergl}\n\nZutaten für die leichte Version (4 Portionen):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"
hook='Zweimal Kartoffelsalat mit Würstchen, aber ein Teller hat rund 400 Kalorien weniger 🥔'; frage='Hättest du den Unterschied gesehen?'
text=schutz.beitrag(f"{hook}\n\n{frage}\n\nRezept im 1. Kommentar ⤵️\n\n#kartoffelsalat #würstchen #heiligabend #weihnachtsessen #fitmitkev")
fc=schutz.kommentar(f"{tit}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{frage}")
ig=schutz.beitrag(f"{hook}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{frage}")[0:]+"\n\n#kartoffelsalat #würstchen #heiligabend #kalorienarm #fitmitkev"
out.append(dict(key='TauschDuellReel',date='2026-12-23T14:00:00',titel='Tausch-Duell Kartoffelsalat',kcal=k,netze=['facebook','instagram'],medien=dict(ig='reels2312/TauschDuell_duell.mp4',fb='reels2312/TauschDuell_duell_folgen.mp4'),text=text,fc=fc,ig=ig,
    sprecher='Welcher Teller hat 400 Kalorien weniger? Oben kommt Mayo dran, unten Skyr. Oben Wiener, unten Geflügelwürstchen. Macht 750 gegen 340 Kalorien.',hinweis='USA-Format Tausch-Duell (erster Test)'))
out.sort(key=lambda o:o['date'])
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
json.dump(out,open(T+'reels07/reels_2312.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Mittwoch-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mi 23.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o.get('ig','')))
