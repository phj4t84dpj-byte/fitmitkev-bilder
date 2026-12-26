# -*- coding: utf-8 -*-
# Reel Fr 1.1.2027, 16:50: Mandarinen-Quarkauflauf in leicht, Facebook + Instagram.
#   Neues Muse-Video (ein Rohvideo), nicht als Probe-Reel gelaufen. Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“, Instagram ohne.
#   Aus dem Reel-Plan bis Di 5.1. (claude/reel-plan-2026-12-27-bis-01-05.md, Kev Sa 26.12.2026, 16:44 „Ja go“). Am selben Tag: 07:00 Spaghetti-Pizza (Gewinner, nur Facebook),
#   19:00 noch offen (bester Test vom Mittwoch); YouTube-Short 19:00 Milchreiskuchen (schon geplant).
# Rezept und Texte aus tools/testreels/tr0101r.py. Erst nach Kevs eigenem Go einplanen. Aufruf: python3 reels0101.py → reels_0101.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz
W='/home/claude/ws/testreels0101/senden'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','kommentiere','konditor','höflich','im glas','weihnacht','advent','wie früher','wie bei oma')
out=[]
X=json.load(open(T+'testreels/tr0101r_texte.json',encoding='utf-8'))
for key,fass,zeit,hinweis in (('MandarinenQuarkauflauf','D','16:50','Anfang: Ofen-Zeitraffer, dann der Anschnitt; oben „Lust auf Quarkauflauf? / Mit Mandarinen, 315 kcal“'),):
    S=X[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key,date=f'2027-01-01T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],medien=dict(ig=f'reels0101/{key}_{fass}.mp4',fb=f'reels0101/{key}_{fass}_folgen.mp4'),text=text,fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],oben=S['oben'],hinweis=hinweis))
for o in out:
    low=(o['text']+o['fc']+o.get('ig','')).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    for w in ('usa','esn','gta'): assert not re.search(r'\b'+w+r'\b',low),(o['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']+o.get('ig','')), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert len(o.get('ig',''))<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
    assert len(o['text'])<200,(o['key'],len(o['text']))
    assert o['kcal']<=500
json.dump(out,open(T+'reels07/reels_0101.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reel-Quarkauflauf-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Fr 1.1. {o['date'][11:16]} · Reel {o['titel']} ({' + '.join(o['netze'])})\n\nOBEN IM VIDEO:\n{o['oben'][0]}\n{o['oben'][1]}\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n"+(f"INSTAGRAM:\n{o['ig']}\n\n" if o.get('ig') else '')+"\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],len(o['text']),len(o.get('ig',''))); print(o['text']); print()
