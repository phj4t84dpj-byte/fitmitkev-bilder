# -*- coding: utf-8 -*-
# Reels Sa 26.12.2026 (2. Feiertag): 07:00 Zimtschnecken ohne Hefe (nur Facebook, Gewinner der Probe-Reels vom 22.12., Fassung A) · 14:00 Kartoffelsalat-Auflauf mit Würstchen (Ofen-Anfang, fünfter von fünf Tests)
#   · 19:00 Plätzchen-Crumble mit heißen Beeren. 14:00 und 19:00 auf Facebook + Instagram. Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“, Instagram ohne.
# Rezepte und Texte aus tools/testreels/tr2212.py und tr2612.py. Erst nach Kevs Go einplanen. Aufruf: python3 reels2612.py → reels_2612.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'testreels',T+'g112']
import schutz, suesse, tausch, tr2212 as T22
from g112_data import macros4
W='/home/claude/ws/reels2612'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor')
out=[]
r=dict(T22.R['Zimtschnecken']); A={'Zimtschnecken':r}; suesse.wahl(A); r=A['Zimtschnecken']; k,p,c,f=macros4(r); lab=r['portion']; zus=suesse.zeile(r,macros4)
zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
out.append(dict(key='ZimtschneckenFB',date='2026-12-26T07:00:00',titel=r['titel'],kcal=k,netze=['facebook'],medien=dict(fb='reels2612/ZimtschneckenNeu_A_folgen.mp4'),
    text=schutz.beitrag(f"Zimtschnecken ohne Hefe 😍 Nur {k} kcal {lab} statt {r['vs']}.\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n#zimtschnecken #ohnehefe #feiertagsfrühstück #backen #fitmitkev"),
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")),
    sprecher=r['sprecher'].format(k=k),hinweis='Probe-Reel vom 22.12., Fassung A (fertige Schnecke zuerst); lief auf Instagram schon als Probe-Reel'))
X=json.load(open(T+'testreels/tr2612_texte.json',encoding='utf-8'))
for key,zeit,hinweis in (('KartoffelsalatAuflauf','14:00','Ofen-Anfang als erste Szene, fünfter von fünf Tests (Kev 21.12., 13:18)'),('PlaetzchenCrumble','19:00','Anfang: Plätzchen werden zerbröselt')):
    S=X[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key,date=f'2026-12-26T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig=f'testreels2612/{key}_A.mp4',fb=f'reels2612/{key}_A_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],hinweis=hinweis))
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert o['fc'].count('🔄 Tauschen:')==1,(o['key'],'Tauschen')
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
json.dump(out,open(T+'reels07/reels_2612.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Samstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Sa 26.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o.get('ig',''))); print(o['text']); print()
