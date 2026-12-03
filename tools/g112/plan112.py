# -*- coding: utf-8 -*-
# G112 – Sa 5.12.: 20 süße Rezepte (10 Kuchen, 3 Gebäck, 5 Plätzchen, 2 komplett neue Test-Rezepte um 11:00 und 13:00), nichts Herzhaftes, keine Bowls (Kev 3.12., 19:01 und 20:21).
# Nicht am Sa: Honigkuchen und Eierlikör-Streuselkuchen (Boards G112-Honigkuchen / G112-EierlikoerStreusel bleiben als Reserve für So/Mo, liefen noch nie).
# 17:45 Mehrwert MW13 Nikolausteller-Check, 20:15 Buch-Rezept Bratapfel-Kuchen vom Blech (Weihnachtsbäckerei, Seite „Kuchen & Stollen · 25“).
# Keine YouTube-Zeile unter den Rezepten (Kev 1.12.). Buch-Kommentar wortgleich aus dem Buch.
import json, os
import g112_data as G
import suesse
D=os.path.dirname(os.path.abspath(__file__)); REPO='/home/claude/fitmitkev-bilder'
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
MI=[('06:10','KaeseRosinen'),('06:50','MandarinStreusel'),('07:35','StollenSkyr'),('08:20','Vanillekipferl'),('09:00','Schulkuchen'),
    ('09:40','Lebkuchenherzen'),('10:20','SpekBlech'),('11:00','Schwimmbadtorte'),('11:40','BratapfelSosse'),('12:20','Franzbroetchen'),('13:00','Milchschnitten'),
    ('13:40','Stollenkonfekt'),('14:20','Bienenstich'),('15:40','Spiegeleikuchen'),('16:20','LebkCookies'),('17:00','Gluehkirsch'),
    ('18:15','Rosinenschnecken'),('19:15','Cremeschnitten'),('20:45','SpekMandel'),('21:30','ApfelZimtMuffins')]
NAME={'KaeseRosinen':'Omas Käsekuchen mit Rosinen','MandarinStreusel':'Mandarinen-Pudding-Streuselkuchen vom Blech','SpekBlech':'Spekulatius-Kuchen vom Blech',
      'Schulkuchen':'Schokokuchen vom Blech wie in der Schule','StollenSkyr':'Stollen-Skyr-Kuchen','Honigkuchen':'Honigkuchen vom Blech',
      'EierlikoerStreusel':'Eierlikör-Streuselkuchen vom Blech','Bienenstich':'Bienenstich in leicht','Spiegeleikuchen':'Spiegeleikuchen vom Blech',
      'Gluehkirsch':'Glühkirsch-Skyr-Kuchen mit Spekulatius-Boden','Cremeschnitten':'Cremeschnitten in leicht','ApfelZimtMuffins':'Apfel-Zimt-Muffins',
      'BratapfelSosse':'Bratapfel mit Vanillesoße','Franzbroetchen':'Franzbrötchen aus Skyr-Teig','Rosinenschnecken':'Rosinenschnecken mit Pudding',
      'Vanillekipferl':'Vanillekipferl wie bei Oma','Lebkuchenherzen':'Lebkuchenherzen mit Aprikosenfüllung','Stollenkonfekt':'Stollenkonfekt',
      'LebkCookies':'Weiche Lebkuchen-Cookies','SpekMandel':'Spekulatius mit Mandeln, selbst gebacken','BratapfelBuch':'Bratapfel-Kuchen vom Blech',
      'Schwimmbadtorte':'Schwimmbadtorte in leicht','Milchschnitten':'Milchschnitten selbst gemacht'}
MENGE={'KaeseRosinen':'12 Stücke, Springform 26 cm','MandarinStreusel':'20 Stücke, 1 Blech','SpekBlech':'16 Stücke, Blech 30 × 40 cm',
       'Schulkuchen':'20 Stücke, Blech 30 × 40 cm','StollenSkyr':'8 Stücke, Springform 20 cm','Honigkuchen':'24 Stücke, 1 Blech',
       'EierlikoerStreusel':'20 Stücke, 1 Blech','Bienenstich':'12 Stücke, Springform 26 cm','Spiegeleikuchen':'12 Stücke, Blech 20 × 30 cm',
       'Gluehkirsch':'8 Stücke, Springform 20 cm','Cremeschnitten':'12 Stücke, Form 20 × 30 cm','ApfelZimtMuffins':'12 Stück',
       'BratapfelSosse':'4 Portionen','Franzbroetchen':'12 Stück','Rosinenschnecken':'10 Schnecken','Vanillekipferl':'35 Stück',
       'Lebkuchenherzen':'20 Herzen','Stollenkonfekt':'30 Stück','LebkCookies':'16 Cookies','SpekMandel':'30 Kekse',
       'Schwimmbadtorte':'12 Stücke, Springform 26 cm','Milchschnitten':'12 Stück, Blech 30 × 40 cm'}
EMO_NEU={'KaeseRosinen':'😍','MandarinStreusel':'🤤','StollenSkyr':'🥰','Vanillekipferl':'🤗','Schulkuchen':'😋','Lebkuchenherzen':'😍','SpekBlech':'🤤',
         'Honigkuchen':'🥰','BratapfelSosse':'😍','Franzbroetchen':'😋','EierlikoerStreusel':'🤗','Stollenkonfekt':'🥰','Bienenstich':'😍',
         'Spiegeleikuchen':'🤗','LebkCookies':'🤤','Gluehkirsch':'😋','Rosinenschnecken':'🥰','Cremeschnitten':'😍','SpekMandel':'🤗',
         'ApfelZimtMuffins':'😋','BratapfelBuch':'🤤','Schwimmbadtorte':'🥰','Milchschnitten':'🤗'}
def rezept(key):
    r=G.NEU[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    return r,k,p,c,f,lab,zut,steps
def build(key):
    r,k,p,c,f,lab,zut,steps=rezept(key)
    text=f"{k} kcal {lab} {EMO_NEU[key]} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}"
    zus=suesse.zeile(r,G.macros4)   # „Lieber mit Zucker? …“ mit den Nährwerten der Zucker-Variante (Kev 4.12., 00:10)
    fc=(f"{NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=text,fc=fc,alt=NAME[key],kcal=k,suess=True,neu=True,zuletzt=None)
TEST={'Schwimmbadtorte','Milchschnitten'}   # komplett neue Rezepte (liefen noch nie)
posts=[]
for n,(zeit,key) in enumerate(MI,1):
    posts.append(dict(tag='Sa',n=n,key=key,date=f'2026-12-05T{zeit}:00',media=URL.format(f'G112-{key}-ohneBox'),**build(key)))
# MW13 17:45 – Mehrwert Nikolausteller-Check
MWT=open(f"{REPO}/mehrwert/MW13-Nikolausteller-Text.txt").read()
posts.append(dict(tag='Sa',key='MW13',date='2026-12-05T17:45:00',alt='Der Nikolausteller-Check: Obst, Nüsse und Süßes mit ca. kcal',
  media="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/mehrwert/MW13-Nikolausteller.jpg",neu=True,suess=True,kcal=None,
  text=MWT.split('BEITRAGSTEXT ====================')[1].split('====================')[0].strip(),
  fc=MWT.split('1. KOMMENTAR ====================')[1].strip()))
# Buch-Rezept 20:15 – Bratapfel-Kuchen vom Blech (1 von 36 aus „Weihnachtsbäckerei in leicht“), Kommentar wortgleich aus dem Buch
r=G.NEU['BratapfelBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(115,5),(k,p)
FC_BUCH="""Bratapfel-Kuchen vom Blech

Für den Nikolaus-Kaffee am 2. Advent: saftige Zimtäpfel, Rosinen, Mandeln und ein Vanilleguss, der langsam herunterläuft. 115 kcal und 5 g Eiweiß pro Stück statt 350!

Zutaten (16 Stücke, Blech 30 × 40 cm):
• 250 g Dinkelmehl
• 250 g Skyr
• 3 Eier
• 160 g Erythrit
• 4 Äpfel
• 40 g Rosinen
• 30 g Mandelblättchen
• 2 TL Zimt
• 1 Päckchen Backpulver
• 1 Prise Salz
• 2 EL Milch
• etwas Vanilleextrakt

So geht's:
1. Äpfel schälen, würfeln und mit Zimt, Rosinen und 2 EL Wasser in einer Pfanne 5 Minuten dünsten.
2. Eier mit 100 g Erythrit schaumig schlagen, Skyr unterrühren. Mehl, 1 Päckchen Backpulver und eine Prise Salz unterheben.
3. Teig auf ein Blech (30 × 40 cm) mit Backpapier streichen, Bratäpfel darauf verteilen und mit Mandelblättchen bestreuen.
4. Bei 180 °C Ober-/Unterhitze 25 Minuten backen. Auskühlen lassen.
5. 60 g gemahlenes Erythrit mit 2 EL Milch und etwas Vanille verrühren und über den Kuchen träufeln. In 16 Stücke schneiden.

Nährwerte pro Stück: ca. 115 kcal | 5 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 36 Rezepten aus meinem Buch „Weihnachtsbäckerei in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎅 Noch ein Geschenk zum Nikolaus gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Sa',key='BratapfelBuch',date='2026-12-05T20:15:00',media=URL.format('G112-BratapfelBuch-ohneBox'),alt=NAME['BratapfelBuch'],
  kcal=k,suess=True,neu=True,zuletzt=None,
  text=f"{k} kcal {r['portion']} {EMO_NEU['BratapfelBuch']} Rezept im 1. Kommentar ⤵️\n\n{r['tags']}",fc=FC_BUCH))
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker'): assert w not in low,(p['key'],w)
    if p['key']!='BratapfelBuch': assert 'http' not in low and '📖' not in low, p['key']
    if p['key']!='MW13': assert 'Rezept im 1. Kommentar' in p['text'] and (p['kcal'] or 0)<=500, p['key']
assert len({p['date'] for p in posts})==len(posts)==22
posts.sort(key=lambda p:p['date'])
json.dump(posts,open(f"{D}/out/g112_posts.json","w"),ensure_ascii=False,indent=1)
# Reserve (fertige Boards + Texte, liefen noch nie): für So 6. / Mo 7.12. verwendbar
reserve=[dict(key=k,media=URL.format(f'G112-{k}-ohneBox'),**build(k)) for k in ('Honigkuchen','EierlikoerStreusel')]
json.dump(reserve,open(f"{D}/out/g112_reserve.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel Zimtsterne aus Haferflocken (FB) + Reel Top 10 Proteinquellen (IG), schon eingeplant','15:00':'YouTube-Hinweis 3 Airfryer-Rezepte (schon eingeplant)',
      '18:00':'Buch-Reel Quarkbällchen (FB) + Reel Quarkbällchen (IG), schon eingeplant','19:00':'Short Quarkbällchen (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Sa.txt","w") as fh:
    fh.write("SAMSTAG 5.12. – 20 süße Rezepte (10 Kuchen, 3 Gebäck, 5 Plätzchen, 2 komplett neue Test-Rezepte), Mehrwert 17:45, Buch-Rezept 20:15 (jedes Bild neu, keine YouTube-Zeile)\n")
    alle=[]
    for p in posts:
        t=p['date'][11:16]
        if p['key']=='MW13': alle.append((t,'Mehrwert · Nikolausteller-Check (NEU)'))
        elif p['key']=='BratapfelBuch': alle.append((t,f"Buch-Rezept Bratapfel-Kuchen vom Blech · {p['kcal']} kcal · Buch-Link im 1. Kommentar (NEU)"))
        elif p['key'] in TEST: alle.append((t,f"TEST · {p['alt']} · {p['kcal']} kcal · komplett neues Rezept"))
        else: alle.append((t,f"süß · {p['alt']} · {p['kcal']} kcal · Rezept aus dem Archiv, neues Foto"))
    alle+=[(t,'fest · '+x) for t,x in FEST.items()]
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Sa.txt","w") as fh:
    for p in posts: fh.write(f"===== Sa {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Sa.txt").read())
