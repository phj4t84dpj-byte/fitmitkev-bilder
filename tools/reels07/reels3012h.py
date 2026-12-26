# -*- coding: utf-8 -*-
# Reel Mi 30.12.2026, 19:00: Mini-Schinken-Käse-Hörnchen aus Quark-Teig (Silvester-Buffet), Facebook + Instagram.
#   Neues Muse-Video (zwei Rohvideos), nicht als Probe-Reel gelaufen. Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“, Instagram ohne.
#   Am selben Tag schon geplant: 07:00 Quarkbällchen (Gewinner, nur Facebook) · 16:50 Buch-Reel Burger mit Käsefüllung (reels3012.py → reels_3012.json).
# Rezept und Texte aus tools/testreels/tr3012h.py. Erst nach Kevs eigenem Go einplanen. Aufruf: python3 reels3012h.py → reels_3012h.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz
W='/home/claude/ws/reelplan2612/senden'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnachtsmarkt','advent')
out=[]
X=json.load(open(T+'testreels/tr3012h_texte.json',encoding='utf-8'))
for key,fass,zeit,hinweis in (('MiniHoernchen','D','19:00','Anfang: Ofen-Zeitraffer, dann der Anschnitt; oben „Silvester-Buffet? / Die sind zuerst weg!“ · rund 14,6 s'),):
    S=X[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key,date=f'2026-12-30T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig=f'reels3012/{key}_{fass}.mp4',fb=f'reels3012/{key}_{fass}_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],hinweis=hinweis))
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
    assert len(o['text'])<200,(o['key'],len(o['text']))
    assert o['kcal']<=500
json.dump(out,open(T+'reels07/reels_3012h.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reel-Hoernchen-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mi 30.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o['text']),len(o.get('ig',''))); print(o['text']); print()
