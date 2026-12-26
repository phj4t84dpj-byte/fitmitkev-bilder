# -*- coding: utf-8 -*-
# Gewinner der Probe-Reels auf Facebook um 07:00, Mo 28.12. bis Do 31.12.2026.
# Dauerregel (Kev Sa 26.12.2026, 01:25 „Ja kannst du“; 00:22 „Ja gern alles was gut läuft direkt vorziehen“):
#   Gewinner der Probe-Reels plane ich ohne Nachfrage ein (Facebook 07:00, Short 19:00, so früh wie möglich) und gebe Kev nur Bescheid.
#   Mo 28.12. Glücksschweinchen (Probe-Reel vom 23.12., Fassung A) · Di 29.12. Käsefondue im Brot (25.12., Fassung D)
#   · Mi 30.12. Quarkbällchen aus dem Ofen (24.12., Fassung B) · Do 31.12. Cordon-Bleu-Auflauf (24.12., Fassung D; das Bild lief am 16.12., also 15 Tage Abstand)
# Nur Facebook: Die Videos liefen auf Instagram schon als Probe-Reel. Facebook-Fassung mit Schlusskarte „Rezept im 1. Kommentar“ (gewinner2612/<Name>_folgen.mp4).
# Reihenfolge: Was zu Silvester gehört, kommt zuerst (zum Einkaufen und Vorbereiten), der Auflauf für den Neujahrstag am Silvestermorgen.
# Aufruf: python3 gewinner2612.py → gewinner_2612.json und Texte im Arbeitsordner.
import sys, os, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'testreels',T+'g112']
import schutz, suesse, tausch, tr2312 as T23
from g112_data import macros4
W='/home/claude/ws/gewinner2612'; os.makedirs(W,exist_ok=True)
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','höflich','gta','im glas','weihnachtsmarkt','advent')
TAG={'2026-12-28':'Mo 28.12.','2026-12-29':'Di 29.12.','2026-12-30':'Mi 30.12.','2026-12-31':'Do 31.12.'}
out=[]
# --- Glücksschweinchen: Rezept aus tr2312.py (wie Käse-Puffs am 27.12.)
r=dict(T23.R['Gluecksschweinchen']); A={'Gluecksschweinchen':r}; suesse.wahl(A); r=A['Gluecksschweinchen']; k,p,c,f=macros4(r); lab=r['portion']; zus=suesse.zeile(r,macros4)
zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
out.append(dict(key='GluecksschweinchenFB',date='2026-12-28T07:00:00',titel=r['titel'],kcal=k,netze=['facebook'],medien=dict(fb='gewinner2612/Gluecksschweinchen_A_folgen.mp4'),
    text=schutz.beitrag(f"{r['hook']} {k} kcal {lab} statt {r['vs']}.\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{r['igtags']}"),
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")),
    sprecher=r['sprecher'].format(k=k),hinweis='Probe-Reel vom 23.12., Fassung A (Basteln zuerst, ohne Text oben); lief auf Instagram schon als Probe-Reel'))
# --- die drei anderen: fertige Texte aus den Probe-Reel-Dateien
for key,quelle,fass,datum,hinweis in (
    ('FondueBrot','tr2512_texte.json','D','2026-12-29','Probe-Reel vom 25.12., Fassung D (Ofen-Zeitraffer zuerst, oben „Fondue ohne Topf? / Ab ins Brot!“); neu geschnitten mit plan2512_fondue.py: Rühr-Szene rechts um 8 % beschnitten (Fingerkuppe am Rand)'),
    ('Quarkbaellchen','tr2412_texte.json','B','2026-12-30','Probe-Reel vom 24.12., Fassung B (Ofen zuerst, Stimme)'),
    ('CordonBleuAuflauf','tr2412_texte.json','D','2026-12-31','Probe-Reel vom 24.12., Fassung D (Soße gießen zuerst, oben „Cordon bleu ohne / Fettspritzer am Herd“)')):
    S=json.load(open(T+'testreels/'+quelle,encoding='utf-8'))[key]
    text=schutz.beitrag(f"{S['hook']} {S['kcal']} kcal {S['portion']} statt {S['vs']}.\n\n{S['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{S['igtags']}")
    out.append(dict(key=key+'FB',date=f'{datum}T07:00:00',titel=S['titel'],kcal=int(S['kcal']),netze=['facebook'],medien=dict(fb=f'gewinner2612/{key}_{fass}_folgen.mp4'),
        text=text,fc=S['fc'],sprecher=S['sprecher'],hinweis=hinweis+'; lief auf Instagram schon als Probe-Reel'))
for o in out:
    low=(o['text']+o['fc']).lower()
    for w in VERBOTEN: assert w not in low,(o['key'],w)
    assert not re.search(r'\busa\b',low), o['key']
    assert '0' not in re.sub(r'https?://\S+|#\w+','',o['text']+o['fc']), o['key']
    assert o['fc'].count('🔄 Tauschen:')<=1,(o['key'],'Tauschen')
    assert 4<=len(o['text'].split('\n')[-1].split())<=5,(o['key'],'Hashtags')
    assert 'wie früher' not in low and ('wie bei oma' not in low or 'in leicht' in low), o['key']
    assert o['kcal']<=500 and str(o['kcal']).replace('0','O') in o['text'], o['key']
    assert 'Rezept von Fitmitkev 💪' in o['fc'] and '📌 Speicher dir' in o['fc'], o['key']
    assert ('Erythrit' not in o['fc']) or re.search(r'g Erythrit oder \d+O? g Zucker',o['fc']), (o['key'],'Süße-Zeile')
json.dump(out,open(T+'reels07/gewinner_2612.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Gewinner-Reels-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {TAG[o['date'][:10]]} {o['date'][11:16]} · Facebook-Reel · {o['titel']}\n\nSPRECHER (im Video):\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\n\n")
for o in out: print(o['date'][:16],o['key'],o['kcal'],o['netze'],o['medien']['fb']); print(o['text']); print()
