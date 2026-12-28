# -*- coding: utf-8 -*-
# Gewinner der Probe-Reels vom So 27.12.2026 auf Facebook um 07:00 (Dauerregel Kev Sa 26.12., 01:25 „Ja kannst du“; er bekommt nur Bescheid).
#   Di 5.1. Blumenkohl-Wings F (T114) · Do 7.1. Apfelringe F (T112) · Di 12.1. Frikadellen vom Blech D (T118; vorher gesperrt, weil am Di 29.12. das Bild „Mini-Frikadellen vom Blech“ läuft).
# Texte ohne Silvester (ERSATZ). Videos unverändert aus dem Probe-Reel, dazu die Schlusskarte „Rezept im 1. Kommentar“ (gewinner2812/<Name>_folgen.mp4).
# Aufruf: python3 gewinner2812.py → gewinner_2812.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz
W='/home/claude/ws/gewinner2812'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnacht','advent','festtag','feiertag','silvester')
TAG={'2027-01-05':'Di 5.1.','2027-01-07':'Do 7.1.','2027-01-12':'Di 12.1.'}
ERSATZ=[('Für das Silvester-Buffet stehst du nicht eine Stunde am Herd und wendest Frikadellen:','Für eine große Runde musst du keine Stunde am Herd stehen und Frikadellen wenden:'),('Ein Snack für Silvester, bei dem keiner an Gemüse denkt:','Ein Snack, bei dem keiner an Gemüse denkt:')]
def neu(t):
    for a,b in ERSATZ: t=t.replace(a,b)
    return t
out=[]
for key,quelle,fass,datum,tags,hinweis in (
    ('BlumenkohlWings','tr2712_texte.json','F','2027-01-05','#blumenkohlwings #blumenkohl #snack #ofen','Probe-Reel T114 vom 27.12., Fassung F'),
    ('Apfelringe','tr2712_texte.json','F','2027-01-07','#apfelringe #apfelküchle #omasrezepte #äpfel','Probe-Reel T112 vom 27.12., Fassung F'),
    ('BlechFrikadellen','tr2712_texte.json','D','2027-01-12','#frikadellen #ofengericht #hackfleisch #party','Probe-Reel T118 vom 27.12., Fassung D')):
    S=json.load(open(T+'testreels/'+quelle,encoding='utf-8'))[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}")
    out.append(dict(key=key+'FB',date=f'{datum}T07:00:00',titel=S['titel'],kcal=int(S['kcal']),netze=['facebook'],medien=dict(fb=f'gewinner2812/{key}_{fass}_folgen.mp4'),
        text=text,fc=neu(S['fc']),sprecher=S['sprecher'],hinweis=hinweis+'; lief auf Instagram schon als Probe-Reel'))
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
json.dump(out,open(T+'reels07/gewinner_2812.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Gewinner-Reels-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {TAG[o['date'][:10]]} {o['date'][11:16]} · Facebook-Reel · {o['titel']}\n\nSPRECHER (im Video):\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n\n")
for o in out: print(o['date'][:16],o['key'],o['kcal'],o['netze'],o['medien']['fb'],'| Text',len(o['text']),'| fc',len(o['fc'])); print(o['text']); print()
