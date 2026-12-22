# -*- coding: utf-8 -*-
# Reels Do 24.12.2026: 07:00 Bratapfel mit Vanillesoße (nur Facebook) · 14:00 Spekulatius-Käsekuchen nur für dich (Facebook + Instagram, Ofen-Anfang) ·
#   19:00 Kloß-Waffeln (nur Facebook). 07:00 und 19:00 sind die Videos der Probe-Reels vom 22.12. in Fassung B (Hitze zuerst) mit Schlusskarte „Rezept im 1. Kommentar“.
# Neu ab heute: Zeile „Tauschen“ im 1. Kommentar. Erst nach Kevs Go einplanen. Aufruf: python3 reels2412.py → reels_2412.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'testreels',T+'g112']
import schutz, suesse, tausch, tr2212 as T22
from g112_data import macros4
W='/home/claude/ws/reels2412'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor')
def rezept(r):
    k,p,c,f=macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte'])); zus=suesse.zeile(r,macros4)
    return k,p,c,f,lab,zut,steps,zus
out=[]
for key,date,tags,datei in (('Bratapfel','2026-12-24T07:00:00','#bratapfel #vanillesoße #wiebeioma #heiligabend #fitmitkev','Bratapfel_B'),
                            ('KlossWaffeln','2026-12-24T19:00:00','#resteessen #klöße #waffeln #weihnachtsessen #fitmitkev','KlossWaffeln_B')):
    r=dict(T22.R[key]); A={key:r}; suesse.wahl(A); r=A[key]; k,p,c,f,lab,zut,steps,zus=rezept(r)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    text=schutz.beitrag(f"{r['hook']} {k} kcal {lab} statt {r['vs']}.\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}")
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    out.append(dict(key=key+'FB',date=date,titel=r['titel'],kcal=k,netze=['facebook'],medien=dict(fb=f'reels2412/{datei}_folgen.mp4'),text=text,fc=fc,sprecher=r['sprecher'].format(k=k),hinweis='Probe-Reel vom 22.12., Fassung B (Hitze zuerst); läuft auf Instagram schon als Probe-Reel'))
S=json.load(open(T+'testreels/tr2412_texte.json',encoding='utf-8'))['SpekKaeseReel']
text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n#spekulatius #käsekuchen #nurfürdich #weihnachtskuchen #fitmitkev")
out.append(dict(key='SpekKaeseReel',date='2026-12-24T14:00:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig='testreels2412/SpekKaeseReel_A.mp4',fb='reels2412/SpekKaeseReel_A_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],
    sprecher=S['sprecher'],hinweis='Ofen-Anfang als erste Szene, dritter von fünf Tests (Kev 21.12., 13:18)'))
out.sort(key=lambda o:o['date'])
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert o['fc'].count('🔄 Tauschen:')==1,(o['key'],'Tauschen fehlt')
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
json.dump(out,open(T+'reels07/reels_2412.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Donnerstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Do 24.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o.get('ig','')))
