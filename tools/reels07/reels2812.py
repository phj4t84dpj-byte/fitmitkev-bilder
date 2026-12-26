# -*- coding: utf-8 -*-
# Reels Mo 28.12.2026: 16:50 Hack-Muffins mit Käsekern · 19:00 Mini-Langos ohne Fritteuse (erstes der vier Reels mit 20–22 s).
#   Beide auf Facebook + Instagram (neue Muse-Videos, nicht als Probe-Reel gelaufen). Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“, Instagram ohne.
#   Das 07:00-Reel (Gewinner der Probe-Reels, nur Facebook) kommt nach dem Morgen-Check dazu.
# Rezepte und Texte aus tools/testreels/tr2812r.py. Erst nach Kevs eigenem Go einplanen. Aufruf: python3 reels2812.py → reels_2812.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz
W='/home/claude/ws/reels2812/senden'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnachtsmarkt','advent')
out=[]
X=json.load(open(T+'testreels/tr2812r_texte.json',encoding='utf-8'))
for key,fass,zeit,hinweis in (('HackMuffins','E','16:50','Anfang: Ofen-Zeitraffer, dann läuft der Käse; oben „Hackbraten als Muffin? / Mit flüssigem Käsekern!“ · 12,6 s'),
                              ('MiniLangos','D','19:00','Anfang: Fladen wird in der Pfanne gewendet; oben „Langos ohne Fritteuse? / Geht in der Pfanne!“ · 20,7 s (erstes längeres Reel)')):
    S=X[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key,date=f'2026-12-28T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig=f'reels2812/{key}_{fass}.mp4',fb=f'reels2812/{key}_{fass}_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],hinweis=hinweis))
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
    assert o['kcal']<=500
json.dump(out,open(T+'reels07/reels_2812.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Montag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mo 28.12. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o.get('ig',''))); print(o['text']); print()
