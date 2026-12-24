# -*- coding: utf-8 -*-
# Reels So 27.12.2026: 07:00 Käse-Puffs aus 4 Zutaten (nur Facebook, Gewinner der Probe-Reels vom 23.12., Fassung C; Kevs Go vom 24.12., 08:28)
#   · 16:50 Käse-Reis-Taler aus der Pfanne · 19:00 Omas Kirschenmichel in leicht. 16:50 und 19:00 auf Facebook + Instagram (neue Videos, nicht als Probe-Reel gelaufen).
#   Ab So 27.12. laufen die Reels um 07:00 · 16:50 · 19:00. Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“, Instagram ohne.
# Rezepte und Texte aus tools/testreels/tr2312.py und tr2712r.py. 16:50 und 19:00 erst nach Kevs eigenem Go einplanen. Aufruf: python3 reels2712.py → reels_2712.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'testreels',T+'g112']
import schutz, suesse, tausch, tr2312 as T23
from g112_data import macros4
W='/home/claude/ws/reels2712'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas')
out=[]
r=dict(T23.R['KaesePuffs']); A={'KaesePuffs':r}; suesse.wahl(A); r=A['KaesePuffs']; k,p,c,f=macros4(r); lab=r['portion']; zus=suesse.zeile(r,macros4)
zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
out.append(dict(key='KaesePuffsFB',date='2026-12-27T07:00:00',titel=r['titel'],kcal=k,netze=['facebook'],medien=dict(fb='reels2712/KaesePuffs_C_folgen.mp4'),
    text=schutz.beitrag(f"Käse-Puffs aus 4 Zutaten 🧀 Nur {k} kcal {lab} statt {r['vs']}.\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n#käsepuffs #fingerfood #silvester #partysnack #fitmitkev"),
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")),
    sprecher=r['sprecher'].format(k=k),hinweis='Probe-Reel vom 23.12., Fassung C (Ofen zuerst, oben „Auf jeder Party / als Erstes weg“); lief auf Instagram schon als Probe-Reel'))
X=json.load(open(T+'testreels/tr2712r_texte.json',encoding='utf-8'))
for key,fass,zeit,hinweis in (('KaeseReisTaler','D','16:50','Anfang: Taler wird in der Pfanne gewendet; oben „Reis übrig? / Mach Taler draus!“'),('Kirschenmichel','E','19:00','Anfang: Ofen-Zeitraffer; oben „Brötchen von gestern? / Ab in den Ofen!“')):
    S=X[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key,date=f'2026-12-27T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig=f'reels2712/{key}_{fass}.mp4',fb=f'reels2712/{key}_{fass}_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],hinweis=hinweis))
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
    assert o['kcal']<=500
json.dump(out,open(T+'reels07/reels_2712.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Sonntag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== So 27.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o.get('ig',''))); print(o['text']); print()
