# -*- coding: utf-8 -*-
# US1 – USA-Tests: fertige Beitragsdaten (Text, 1. Kommentar, Bild-Link) ohne festes Datum.
# „vorschlag“ = vorgeschlagener Termin auf dem USA-Platz (13:00, einer der zwei täglichen Test-Plätze). Eingeplant wird erst nach Kevs Go.
# Die Tagesbauten (plan113.py …) übernehmen den Beitrag von hier (Bild liegt unter boards/US1-<Key>-ohneBox.jpg) und rendern ihn NICHT neu.
import json, os
import us1_data as G
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
VORSCHLAG={'LoeffelCookie':('So 6.12.','2026-12-06T13:00:00'),'ApfelZimtAmish':('Mo 7.12.','2026-12-07T13:00:00'),'Samtkuchen':('Di 8.12.','2026-12-08T13:00:00')}
def build(key):
    r=G.NEU[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    text=f"{k} kcal {lab} {G.EMO[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    import suesse; zus=suesse.zeile(r,G.macros4)   # „Lieber mit Zucker? …“ mit den Nährwerten der Zucker-Variante (Kev 4.12., 00:10)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=text,fc=fc,alt=G.NAME[key],kcal=k,suess=True,neu=True,zuletzt=None)
posts=[dict(key=k,test='USA',us_name=G.USNAME[k],tag=VORSCHLAG[k][0],vorschlag=VORSCHLAG[k][1],media=URL.format(f'US1-{k}-ohneBox'),**build(k)) for k in G.NEU]
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','http','📖'): assert w not in low,(p['key'],w)
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    import re; assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')   # Kev 4.12., 00:54: auch im 1. Kommentar kein Hinweis auf die USA
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/us1_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-USA-Tests.txt","w") as fh:
    for p in posts: fh.write(f"===== USA-TEST · Vorschlag {p['tag']} {p['vorschlag'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Texte-USA-Tests.txt").read())
