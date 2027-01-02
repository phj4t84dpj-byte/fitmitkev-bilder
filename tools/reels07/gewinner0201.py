# -*- coding: utf-8 -*-
# Gewinner der Probe-Reels (Auswertung Sa 2.1.2027) auf Facebook: Mo 4.1. 19:00 Käsenudeln, Mo 11.1. 07:00 Kartoffelbrötchen (Dauerregel Kev Sa 26.12.; nur Bescheid).
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz
W='/home/claude/ws/gewinner0201'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnacht','advent','festtag','feiertag','silvester','neujahr')
TAG={'2027-01-14':'Do 14.1.','2027-01-02':'Sa 2.1.','2026-12-30':'Mi 30.12.','2026-12-31':'Do 31.12.','2027-01-08':'Fr 8.1.','2027-01-04':'Mo 4.1.','2027-01-06':'Mi 6.1.','2027-01-05':'Di 5.1.','2027-01-07':'Do 7.1.','2027-01-12':'Di 12.1.','2027-01-09':'Sa 9.1.','2027-01-10':'So 10.1.','2027-01-11':'Mo 11.1.','2027-01-25':'Mo 25.1.'}
ERSATZ=[('Nudelsalat steht an Silvester auf jedem Buffet, und dieser hier ist als Erstes leer:','Diesen Nudelsalat bereitest du ganz bequem am Vorabend vor:'),('Er lässt sich am Vortag vorbereiten und schmeckt durchgezogen noch besser.','Durchgezogen schmeckt er noch besser.'),('Mehr braucht es nicht für die Vorspeise, um die sich an Silvester alle versammeln.','Mehr braucht es nicht für ein Abendessen, um das sich alle versammeln.'),('Als Snack für den Silvesterabend oder als schnelles Abendessen','Als Snack oder als schnelles Abendessen'),('Kartoffelpuffer wie vom Weihnachtsmarkt, nur ohne Fettbad','Kartoffelpuffer wie von der Kirmes, nur ohne Fettbad'),('Für das Silvester-Buffet stehst du nicht eine Stunde am Herd und wendest Frikadellen:','Für eine große Runde musst du keine Stunde am Herd stehen und Frikadellen wenden:'),('Ein Snack für Silvester, bei dem keiner an Gemüse denkt:','Ein Snack, bei dem keiner an Gemüse denkt:')]
ERSATZ.append(('Dann gibt es an Neujahr Käsenudeln:','Dann gibt es Käsenudeln:'))
ERSATZ.append(('Auf dem Silvester-Buffet schmecken sie warm und kalt:','Sie schmecken warm und kalt:'))
# neu geschnittene Gewinner: Hook und Sprecher ohne Saison-Wort
NEU={'SpinatFetaPuffs':{'hook':'Feta übrig? Mach Puffs daraus 🧀','sprecher':'Feta übrig? Mach Puffs daraus. Spinat, Feta, körnigen Frischkäse, Eier und etwas Mehl verrühren, ab ins Muffinblech und goldbraun backen. Ein Puff hat nur 95 Kalorien.'}}
def neu(t):
    for a,b in ERSATZ: t=t.replace(a,b)
    return t
out=[]
for key,quelle,fass,datum,tags,hinweis in (
    ('RacletteKaesenudeln','tr0101_texte.json','D','2027-01-04T19:00:00','#käsenudeln #raclettekäse #resteessen #fitmitkev','Probe-Reel T161 vom 1.1., Fassung D, neu geschnitten ohne Lichterkette (plan_gewinner0201.json)'),
    ('Kartoffelbroetchen','trextra_texte.json','D','2027-01-11T07:00:00','#kartoffelbrötchen #ohnehefe #brötchen #fitmitkev','Zusatz-Probe-Reel vom Fr 1.1. 17:20, Fassung D'),):
    S=json.load(open(T+'testreels/'+quelle,encoding='utf-8'))[key]
    if key in NEU: S.update(NEU[key])
    S['frage']=S['frage'].replace('mit Käse überbacken oder','mit Käse oder'); text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}")
    out.append(dict(key=key+'FB',date=datum,titel=S['titel'],kcal=int(S['kcal']),netze=['facebook'],medien=dict(fb=f'gewinner0201/{key}_{fass}_folgen.mp4'),
        text=text,fc=neu(S['fc']),sprecher=S['sprecher'],hinweis=hinweis+'; lief auf Instagram schon als Probe-Reel'))
for o in out:
    low=(o['text']+o['fc']).lower()
    for w in VERBOTEN: assert (not re.search(r'\bgta\b',low) if w=='gta' else w not in low) or (w=='silvester' and o['date']<'2027'),(o['key'],w)   # „gta“ nur als ganzes Wort (sonst trifft es „Blätterteigtasche“)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert len(o['text'].split('\n')[-1].split())==4,(o['key'],'Hashtags')
    assert len(o['text'])<200,(o['key'],'Facebook-Text zu lang',len(o['text']))
    assert 'wie früher' not in low and ('wie bei oma' not in low or 'in leicht' in low), o['key']
    assert o['kcal']<=500 and str(o['kcal']).replace('0','O') in o['text'], o['key']
    assert 'Rezept von Fitmitkev 💪' in o['fc'] and '📌 Speicher dir' in o['fc'], o['key']
    assert ('Erythrit' not in o['fc']) or re.search(r'g Erythrit oder \d+O? g Zucker',o['fc']), (o['key'],'Süße-Zeile')
json.dump(out,open(T+'reels07/gewinner_0201.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Gewinner-Reels-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {TAG[o['date'][:10]]} {o['date'][11:16]} · Facebook-Reel · {o['titel']}\n\nSPRECHER (im Video):\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n\n")
for o in out: print(o['date'][:16],o['key'],o['kcal'],o['netze'],o['medien']['fb'],'| Text',len(o['text']),'| fc',len(o['fc'])); print(o['text']); print()
