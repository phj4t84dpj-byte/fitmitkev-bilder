# -*- coding: utf-8 -*-
# Reel „Lotus-Tiramisu aus der Form“ (Kev 4.12.2026, 13:09 und 13:20) – neue Bauweise nach den drei Trend-Reels:
# 0–4 s Anbrechen und Querschnitt, 4–12 s Schichten und Guss, 12–15 s wieder die volle Form (Schleife). Handy-Optik statt Studio-Licht.
import json, re, copy
import g112_data as G, suesse
from vorrat_lotustiramisu import LOTUS_TIRAMISU, LT_NAME, LT_MENGE
import reel_untertitel as U
r=copy.deepcopy(LOTUS_TIRAMISU); suesse.wahl({'LotusTiramisu':r})
k,p,c,f=G.macros4(r); lab=r['portion']; assert (k,p)==(195,11),(k,p)
zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+"\n"+"\n".join(f"• {e}" for e in r['ex'])
steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
zus=suesse.zeile(r,G.macros4)
koerper=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({LT_MENGE}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
         f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett\n{zus}\n\n")
fc=f"{LT_NAME}\n\n{koerper}Schmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"
hook=f"Lotus-Tiramisu aus der Form 😍 {k} kcal pro Stück statt 450 für das klassische mit Mascarpone und Sahne."
text=hook+"\n\nRezept im 1. Kommentar ⤵️\n\n#lotustiramisu #weihnachtsdessert #fitmitkev"
tags_ig="#lotustiramisu #tiramisu #weihnachtsdessert #lotus #ohnebacken #kalorienarm #rezeptideen #fitmitkev"
ig=hook+"\n\n"+koerper+f"Bleib satt! 💪\n\n{r['frage']}\n\n"+tags_ig
yt=(hook+"\n\n"+koerper+f"Bleib satt! 💪\n\n{r['frage']}\n\n👉 Mehr Rezepte zum Abnehmen ohne Verzicht: https://www.youtube.com/@fitmitkev\n\n"
    "#shorts #rezept #lotustiramisu #tiramisu #weihnachtsdessert")
sprecher=("Lotus-Tiramisu aus der Form, cremig und ohne Backen. "
          "Kekse kurz in Kaffee tauchen, Creme aus Quark und Skyr darauf, noch eine Schicht. "
          "Obendrauf warme Lotus-Creme... Ein Stück hat nur hundertfünfundneunzig Kalorien.")
untertitel=sprecher.replace('hundertfünfundneunzig','195')
prompt=("Vertical 9:16 handheld smartphone food video filmed in a real home kitchen, bright natural daylight from a window, light wooden countertop, "
        "close-up shots, authentic unpolished look, realistic, appetizing. "
        "Only one person, never more than two hands in frame, short natural unpolished fingernails, no rings. "
        "0-4s HOOK: a white rectangular ceramic baking dish filled with a layered no-bake dessert, the top is a smooth glossy caramel-brown glaze with three plain "
        "rectangular caramel biscuits lying on it and a border of fine biscuit crumbs along the edges; a large spoon digs into one corner and lifts out a thick portion, "
        "the cut side shows clear layers of coffee-soaked brown biscuits and thick white cream under the glossy caramel top, the portion is held close to the camera. "
        "4-6s: a hand dips a rectangular caramel biscuit briefly into a small bowl of black coffee and lays it next to others in neat rows on the bottom of the empty white baking dish. "
        "6-8s: thick white cream is dolloped onto the biscuit layer and spread smooth with a small offset spatula. "
        "8-10s: a second layer of biscuits is laid on the cream and covered with more white cream, smoothed flat. "
        "10-12s: warm melted caramel-brown cookie butter is poured from a small white jug in a thick ribbon over the white cream, then the dish is tilted until the glossy surface is mirror-smooth. "
        "12-15s: the finished untouched dish as in the first shot, three biscuits and the crumb border on top, a large spoon slowly approaches one corner and stops just above the surface, hold. "
        "In the last 3 seconds the dish fills the lower two thirds of the frame and the top third is plain softly blurred bright kitchen background. "
        "No text, no logos, no packaging, no brand names, no labels, no jars with labels, biscuits with a plain smooth surface without any lettering or embossing, "
        "no cocoa powder, no chocolate, no fruit, no mint leaves, no drinking glasses.")
d=dict(key='LotusTiramisu', date='2026-12-07T18:00:00', fb=True, titel=LT_NAME, text=text, fc=fc, ig=ig, tags_ig=tags_ig,
       yt_titel=f'Lotus-Tiramisu aus der Form – Weihnachtsdessert ohne Backen, {k} kcal #shorts', yt=yt, sprecher=sprecher, untertitel=untertitel,
       untertitel_stil='Test ab Mo 7.12.: GROESSE 0.068, HOEHE 0.75, GELB kalorien (Poppins-Bold)',
       video_prompt=prompt, video_einstellung='seedance_2_5, 9:16, 720p, 15 s', musik='MiniMarmorkuchen_musik.mp4',
       bauweise='Trend-Format: 0–4 s Anbrechen und Querschnitt, 4–12 s Schichten und Guss, 12–15 s volle Form mit Löffel (Schleife), Handy-Optik',
       status='in Arbeit')
for feld in ('text','fc','ig','yt','sprecher','untertitel'):
    low=d[feld].lower()
    for w in ('ohne zucker','zuckerfrei','zugesetzter zucker','höflich','xylit','studie','im glas'): assert w not in low,(feld,w)
for feld in ('text','fc','ig'):
    assert 'abnehm' not in d[feld].lower(), feld
    assert not re.search(r'\bUSA\b|[Aa]merika', d[feld]), feld
assert '!' not in sprecher and 'Erythrit oder 45 g Zucker' in fc
json.dump(d,open('lotustiramisu_reel.json','w'),ensure_ascii=False,indent=1)
toks,teile=U.stuecke(untertitel); print(len(sprecher.split()),'Wörter;',len(prompt),'Zeichen Prompt')
print([' '.join(toks[i] for i in t) for t in teile]); print('gelb:',[toks[i] for i,g in enumerate(U.gelbe(toks,'kalorien')) if g])
print(); print(text); print('---'); print(fc)
