# -*- coding: utf-8 -*-
# Reels Fr 25.12.2026 (1. Feiertag, Thema Reste): 07:00 Arme Ritter aus Stollen · 14:00 Milchreiskuchen (Ofen-Anfang, vierter von fünf Tests) · 19:00 Braten-Burger. Alle drei auf Facebook + Instagram.
# Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“, Instagram ohne. Rezepte und Texte aus tools/testreels/tr2512.py.
# Erst nach Kevs Go einplanen. Aufruf: python3 reels2512.py → reels_2512.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'testreels']
import schutz
W='/home/claude/ws/reels2512'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor')
X=json.load(open(T+'testreels/tr2512_texte.json',encoding='utf-8')); out=[]
for key,zeit,hinweis in (('StollenRitter','07:00','Anfang: Stollen anschneiden, dann in die Pfanne'),('MilchreisKuchen','14:00','Ofen-Anfang als erste Szene, vierter von fünf Tests (Kev 21.12., 13:18)'),('BratenBurger','19:00','Anfang: Soße läuft über das Fleisch, Deckel drauf')):
    S=X[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key,date=f'2026-12-25T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig=f'testreels2512/{key}_A.mp4',fb=f'reels2512/{key}_A_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],hinweis=hinweis))
for o in out:
    low=(o['text']+o['fc']+o['ig']).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o['ig']), o['key']
    assert o['fc'].count('🔄 Tauschen:')==1,(o['key'],'Tauschen')
    assert len(o['ig'])<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
json.dump(out,open(T+'reels07/reels_2512.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Freitag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Fr 25.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o['ig'])); print(o['text']); print()
