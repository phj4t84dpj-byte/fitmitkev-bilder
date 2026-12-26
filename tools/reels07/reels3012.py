# -*- coding: utf-8 -*-
# Reels Mi 30.12.2026: 16:50 Buch-Reel K2 „Burger mit Käsefüllung“ (Satt durch den Januar, Tag 13, Seite 145; drittes der vier längeren Reels, rund 21 s).
#   Facebook + Instagram. Statt der Folgen-Karte liegt in den letzten rund 5 Sekunden das Buch-Ende über dem Schlussbild (tools/video/buch_ende.py):
#   Facebook „Rezept + Link im 1. Kommentar“, Instagram „Link zum Plan im Profil“. Kev 23./24.12.: Buch nur in den letzten 5 Sekunden.
#   Das 07:00-Reel (Quarkbällchen, Gewinner der Probe-Reels, nur Facebook) ist schon eingeplant (486455065). Das 19:00-Reel kommt noch dazu.
# Texte aus tools/testreels/tr3012r.py (Rezept wortgleich aus dem Buch, Buch-Zeile mit echten Nullen am Ende des 1. Kommentars).
# Erst einplanen nach Kevs eigenem Go UND wenn der Link zur Verkaufsseite bestätigt ist. Aufruf: python3 reels3012.py → reels_3012.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
W='/home/claude/ws/reels3012/senden'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnachtsmarkt','advent',
          '€','euro','kilo','verboten','sündigen','durchhalten','brav','wie bei oma','in 30 tagen')
out=[]
X=json.load(open(T+'testreels/tr3012r_texte.json',encoding='utf-8'))
for key,fass,zeit,hinweis in (('KaeseBurger','D','16:50','Anfang: halbierter Burger, der Käse läuft aus dem Patty; oben „Käse im Burger-Patty? / 410 statt 900 kcal!“ · rund 21 s (drittes längeres Reel) · letzte rund 5 s: Buch-Ende mit Buchseite 145, Kevs Foto und „Tag 13 von 30“'),):
    S=X[key]; zeile_fb=f"\n\n📖 Dieses Rezept ist Tag {S['buch']['tag']} in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: {S['buch']['link']}"
    assert S['fc'].endswith(zeile_fb) and S['ig'].count('30-Tage-Plan')==1 and 'http' not in S['ig'] and 'http' not in S['fbtext']
    out.append(dict(key=key,date=f'2026-12-30T{zeit}:00',titel=S['titel'],kcal=S['kcal'],netze=['facebook','instagram'],
                    medien=dict(ig=f'reels3012/{key}_{fass}_buchIG.mp4',fb=f'reels3012/{key}_{fass}_buchFB.mp4',ohne_buch=f'reels3012/{key}_{fass}.mp4'),
                    text=S['fbtext'],fc=S['fc'],ig=S['ig'],sprecher=S['sprecher'],hinweis=hinweis,buch=S['buch']))
for o in out:
    low=(o['text']+o['fc']+o['ig']).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    ohne=lambda t: re.sub(r'📖[^\n]*','',t)           # die Buch-Zeile behält echte Nullen („30-Tage-Plan“)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+ohne(o['fc'])+ohne(o['ig'])), o['key']
    assert o['fc'].count('🔄 Tauschen:')==1 and o['fc'].count('📖')==1 and o['ig'].count('📖')==1 and '📖' not in o['text']
    assert 'statt' not in o['text'].lower() and 'eiweiß' not in o['text'].lower() and len(o['text'])<200,(o['key'],len(o['text']))
    assert len(o['ig'])<=2200,(o['key'],len(o['ig'])); assert 4<=len(o['text'].split('\n')[-1].split())<=5
    assert o['kcal']<=500
json.dump(out,open(T+'reels07/reels_3012.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Buch-Reel-Burger-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mi 30.12. {o['date'][11:16]} · Buch-Reel {o['titel']} ({' + '.join(o['netze'])})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n")
for o in out: print(o['date'][11:16],o['key'],o['kcal'],o['netze'],'FB-Text',len(o['text']),'IG',len(o['ig'])); print(o['text']); print()
