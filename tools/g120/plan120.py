# -*- coding: utf-8 -*-
# G120 – Sa 12.12.: 11 Rezepte + Buch-Rezept 20:15. Meta-Regeln (Frage im Text, 4–5 Hashtags) und Schutz gegen Rezept-Apps (Kev 9.12., 22:32: 0 → O, Namens- und Speicherzeile).
import json, os, re, sys
import g120_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz
D=os.path.dirname(os.path.abspath(__file__))
URL="https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/boards/{}.jpg"
TAG='2026-12-12'
DO=[('06:00','HanutaBowl'),('08:00','DoenerKuchen'),('09:00','Quarkbaellchen'),('10:00','NusseckenBowl'),('11:00','Puddingschnecken'),
    ('12:00','CurrywurstNudel'),('13:00','Schuettkuchen'),('16:00','EierlikoerSkyrKuchen'),('18:00','KinderBuenoBowl'),('21:00','Schneewittchen'),('22:00','Ofenkartoffel')]
ART={'HanutaBowl':'Bowl · Wiederholer (zuletzt 22.11.), neues Foto','DoenerKuchen':'herzhaft · Variante zum Treffer Döner-Kartoffeln (Do 64.578), Wiederholer (22.11.), neues Foto',
     'Quarkbaellchen':'Top 2 der Einnahmen (60 Tage), Wiederholer (zuletzt 24.11.), neues Foto','NusseckenBowl':'Bowl · Nussecken = Top 3 der Einnahmen (60 Tage), Wiederholer (zuletzt 19.11.), neues Foto',
     'Puddingschnecken':'TEST 11:00 · neu (Bäcker-Klassiker)','CurrywurstNudel':'herzhaft · neu, Variante zum Currywurst-Auflauf (Einnahmen 7 Tage Platz 1)',
     'Schuettkuchen':'TEST 13:00 (USA-Trend „Dump Cake“) · neu','EierlikoerSkyrKuchen':'Skyr-Kuchen-Familie · Wiederholer (zuletzt 25.11.), neues Foto',
     'Ofenkartoffel':'herzhaft · Weihnachtsmarkt, Wiederholer (zuletzt 28.11.), neues Foto','Schneewittchen':'Klassiker · Wiederholer (zuletzt 26.11.), neues Foto',
     'KinderBuenoBowl':'Bowl · Wiederholer (zuletzt 28.11.), neues Foto'}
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
posts=[dict(tag='Sa',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G120-{key}-ohneBox'),**build(key)) for zeit,key in DO]
r=G.ALLE['WindbeutelBuch']; k,p,c,f=G.macros4(r); assert (k,p)==(150,6)
FC_BUCH="""Windbeutel mit Kirschen und Vanillecreme

Knuspriger Brandteig, Vanillecreme und Kirschen. Die Creme ist zum großen Teil aus Skyr.

Zutaten (10 Windbeutel):
• 40 g Butter
• 80 g Dinkelmehl
• 2 Eier
• 300 g Skyr
• 100 ml Sahne (30 %)
• 30 g Erythrit
• 1 Glas Sauerkirschen (350 g Abtropfgewicht)
• 1 EL Speisestärke
• 125 ml Wasser
• 1 Prise Salz
• 1 TL Vanilleextrakt

So geht's:
1. 125 ml Wasser mit Butter und einer Prise Salz aufkochen. Mehl auf einmal hineingeben und bei mittlerer Hitze rühren, bis sich ein Kloß bildet (ca. 1 Minute). Kurz abkühlen lassen, dann die Eier einzeln unterrühren.
2. Mit zwei Löffeln 10 Häufchen auf ein Blech mit Backpapier setzen. Bei 200 °C Ober-/Unterhitze 25 Minuten backen – die Ofentür in der Zeit nicht öffnen! Auskühlen lassen und aufschneiden.
3. Kirschen mit Saft aufkochen, Stärke mit 2 EL kaltem Wasser anrühren, einrühren und 1 Minute köcheln lassen. Abkühlen lassen.
4. Sahne steif schlagen, Skyr mit Erythrit und Vanille glatt rühren und die Sahne unterheben. Creme und Kirschen in die Windbeutel füllen und den Deckel aufsetzen.

Nährwerte pro Windbeutel: ca. 150 kcal | 6 g Eiweiß

Schmeckt nach Sünde, zählt wie Salat 😉
Bleib satt! 💪

"""+r['frage']+"""

📖 Das ist 1 von 37 Rezepten aus meinem Buch „Festtagsküche in leicht“: https://fitmitkev.de/rezeptbuecher?v=2
🎁 Noch ein Geschenk gesucht? Das Buch kommt sofort als PDF aufs Handy oder Tablet."""
posts.append(dict(tag='Sa',key='WindbeutelBuch',date=f'{TAG}T20:00:00',media=URL.format('G120-WindbeutelBuch-ohneBox'),alt=G.NAME['WindbeutelBuch'],
  kcal=k,suess=True,text=kopf(k,r['portion'],G.EMO['WindbeutelBuch'],r['frage'],r['tags']),fc=FC_BUCH))
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(p['fc'])
    assert '0' not in re.sub(r'https?://\S+|#\w+','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
for p in posts:
    low=(p['text']+p['fc']).lower()
    for w in ('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','gta','xylit'): assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika', p['text']+p['fc']), (p['key'],'USA im Text')
    if p['key']!='WindbeutelBuch': assert 'http' not in low and '📖' not in low, p['key']
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    t=p['date'][11:16]; assert t[3:]=='00' and t not in ('07:00','14:00','19:00'), (p['key'],t)
assert len({p['date'] for p in posts})==len(posts)==12
posts.sort(key=lambda p:p['date'])
for n,p in enumerate(posts,1): p['n']=n
os.makedirs(f"{D}/out",exist_ok=True)
json.dump(posts,open(f"{D}/out/g120_posts.json","w"),ensure_ascii=False,indent=1)
FEST={'07:00':'Reel NEU Milchschnitte-Bowl (FB + IG, mit Untertiteln, im Bau)','14:00':'Reel NEU Kalter Hund wie früher (FB + IG, mit Untertiteln, im Bau)',
      '15:00':'YouTube-Hinweis Überbackene Klöße (schon eingeplant)','17:00':'Mehrwert MW19 Weihnachtsmarkt-Check (neu, im Bau)',
      '19:00':'Reel NEU Käse-Sahne-Torte ohne Sahne (FB + IG, ohne Untertitel, im Bau)','19:00 ':'Short Kokosmakronen (YouTube, schon eingeplant)'}
with open(f"{D}/out/Posting-Plan-Sa.txt","w") as fh:
    fh.write("SAMSTAG 12.12. – STUNDEN-RASTER (Kev 10.12.): jede volle Stunde 06–22 Uhr, Reels 07/14/19. 11 Rezepte (3 Bowls, 3 herzhafte, 2 Tests), Mehrwert 17:00, YouTube 15:00, Buch 20:00. Schutz gegen Rezept-Apps aktiv. Jedes Bild ist neu.\n")
    alle=[(p['date'][11:16], f"Buch-Rezept Windbeutel mit Kirschen · {p['kcal']} kcal · Buch-Link im 1. Kommentar (aus „Festtagsküche in leicht“)" if p['key']=='WindbeutelBuch'
           else f"{p['alt']} · {p['kcal']} kcal · {ART[p['key']]}") for p in posts]+list(FEST.items())
    for t,x in sorted(alle): fh.write(f"{t} · {x}\n")
with open(f"{D}/out/Texte-Sa.txt","w") as fh:
    for p in posts: fh.write(f"===== Sa {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
print(open(f"{D}/out/Posting-Plan-Sa.txt").read())
