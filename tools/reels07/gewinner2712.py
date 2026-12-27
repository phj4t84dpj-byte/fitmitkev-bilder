# -*- coding: utf-8 -*-
# Gewinner der Probe-Reels auf Facebook um 07:00, Fr 1.1. bis So 3.1.2027.
# Dauerregel (Kev Sa 26.12.2026, 01:25 „Ja kannst du“; 00:22 „Ja gern alles was gut läuft direkt vorziehen“):
#   Gewinner der Probe-Reels plane ich ohne Nachfrage ein (Facebook 07:00, Short 19:00, so früh wie möglich) und gebe Kev nur Bescheid.
#   Fr 1.1. Bananen-Pancakes (Probe-Reel vom 26.12., Fassung D) · Sa 2.1. Toast-Muffins (26.12., Fassung F) · So 3.1. Spaghetti-Pizza (25.12., Fassung D)
# Reihenfolge: das Stärkste zuerst; Pancakes als Frühstück am Neujahrsmorgen.
# Alle drei für Facebook und Short neu geschnitten (tools/testreels/plan2712_gewinner.py: Kelle, Finger am Rand, Schinken-Szene; Ton unverändert).
# Nur Facebook: Die Videos liefen auf Instagram schon als Probe-Reel. Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“ (gewinner2712/<Name>_folgen.mp4).
# Aufruf: python3 gewinner2712.py → gewinner_2712.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz
W='/home/claude/ws/gewinner2712'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnacht','advent','festtag','feiertag')
TAG={'2027-01-01':'Fr 1.1.','2027-01-02':'Sa 2.1.','2027-01-03':'So 3.1.'}
out=[]
for key,quelle,fass,datum,tags,hinweis in (
    ('BananenPancakes','tr2612_texte.json','D','2027-01-01','#bananenpancakes #pancakes #3zutaten #frühstück','Probe-Reel T093 vom 26.12., Fassung D (Wenden in der Pfanne zuerst, oben „Bananen zu braun? / Ab in die Pfanne!“)'),
    ('ToastMuffins','tr2612_texte.json','F','2027-01-02','#toastmuffins #brunch #frühstück #fingerfood','Probe-Reel T092 vom 26.12., Fassung F (Anschnitt mit laufendem Eigelb zuerst, oben „Toast übrig? / Ab ins Muffinblech!“)'),
    ('NudelPizza','tr2512_texte.json','D','2027-01-03','#nudelpizza #spaghetti #resteessen #pfannengericht','Probe-Reel T083 vom 25.12., Fassung D (Käse schmilzt zuerst, oben „Nudeln übrig? / Mach Pizza draus!“)')):
    S=json.load(open(T+'testreels/'+quelle,encoding='utf-8'))[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}")
    out.append(dict(key=key+'FB',date=f'{datum}T07:00:00',titel=S['titel'],kcal=int(S['kcal']),netze=['facebook'],medien=dict(fb=f'gewinner2712/{key}_{fass}_folgen.mp4'),
        text=text,fc=S['fc'],sprecher=S['sprecher'],hinweis=hinweis+'; lief auf Instagram schon als Probe-Reel'))
for o in out:
    low=(o['text']+o['fc']).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert len(o['text'].split('\n')[-1].split())==4,(o['key'],'Hashtags')
    assert len(o['text'])<200,(o['key'],'Facebook-Text zu lang',len(o['text']))
    assert 'wie früher' not in low and ('wie bei oma' not in low or 'in leicht' in low), o['key']
    assert o['kcal']<=500 and str(o['kcal']).replace('0','O') in o['text'], o['key']
    assert 'Rezept von Fitmitkev 💪' in o['fc'] and '📌 Speicher dir' in o['fc'], o['key']
    assert ('Erythrit' not in o['fc']) or re.search(r'g Erythrit oder \d+O? g Zucker',o['fc']), (o['key'],'Süße-Zeile')
json.dump(out,open(T+'reels07/gewinner_2712.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Gewinner-Reels-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {TAG[o['date'][:10]]} {o['date'][11:16]} · Facebook-Reel · {o['titel']}\n\nSPRECHER (im Video):\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n\n")
for o in out: print(o['date'][:16],o['key'],o['kcal'],o['netze'],o['medien']['fb'],'| Text',len(o['text']),'| fc',len(o['fc'])); print(o['text']); print()
