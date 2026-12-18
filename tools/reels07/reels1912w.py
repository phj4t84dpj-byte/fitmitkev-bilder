# Zusatz-Reel Sa 19.12. – USA-Format „Wusstest du …?“-Zutatentrick (claude/usa-formate-2026-12-18.md).
# Kev 18.12., 14:56 (wörtlich): „Das wusstest du bitte direkt für morgen hochladen“. Test-Reel: kein „Bleib satt“, kein Keyword-CTA.
# Video: muse_video_2_0, 9:16, 15 s (mit Originalton). Stimme elevenlabs_v4 (Kevs Stimme, 3 Fassungen).
# -*- coding: utf-8 -*-
import sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g111_data import Z, macros4
W='/home/claude/ws/reels1912w'
r=dict(key='BrokkoliKaese',anzahl=4,portion='pro Teller',
       zutaten=[Z('800 g','Brokkoli (frisch oder TK)','brokkoli','brokkoli',800),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
                Z('150 g','Kartoffeln','kartoffeln','kartoffeln',150),Z('1 Stück','Möhre','karotten','karotten',100),Z('800 ml','Gemüsebrühe','bruehe','bruehe',0),
                Z('400 g','körniger Frischkäse','huettenkaese','huettenkaese',400),Z('80 g','Reibekäse light','reibekaese','reibekaese',80)],
       ex=['1 Knoblauchzehe','Salz, Pfeffer, Muskat'],exnut=[])
k,p,c,f=macros4(r)
x=dict(key='BrokkoliKaeseWusstestReel',date='2026-12-19T??',titel='Cremige Brokkoli-Käse-Suppe ohne Sahne',menge='4 Teller',
       hook='Wusstest du, dass körniger Frischkäse in heißer Brühe zu Sahne wird? 🤯',
       frage='Kanntest du den Trick schon? 😄',
       tags='#brokkolisuppe #suppe #körnigerfrischkäse #proteinreich #fitmitkev',
       igtags='#brokkolisuppe #körnigerfrischkäse #suppenliebe #kalorienarm #fitmitkev',
       yt_titel=f'Brokkoli-Käse-Suppe ohne Sahne – nur {k} kcal pro Teller #shorts',yt_tags='#brokkolisuppe #suppe #proteinreich',
       video_job='dd6b7a56-a37f-45ea-b996-3f49736e326c',voice_job='7731991a-1068-459f-a1a6-312fd836a35d',untertitel=True,
       stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 3 (0,904 / 0,893 / 0,869); 11,73 s, Tempo 1,0',
       video_einstellung='muse_video_2_0, 9:16, 15 s; kein Umschnitt (keine Hand im 40er-Bogen); im Topf Möhrenstücke -> Möhre ins Rezept, Kartoffeln auf 150 g (bleibt 250 kcal)',
       musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1912w/BrokkoliWusstest.mp4',ig='reels1912w/BrokkoliWusstest_untertitel.mp4',fb='reels1912w/BrokkoliWusstest_untertitel_folgen.mp4'),
       sprecher=f'Wusstest du, dass körniger Frischkäse in heißer Brühe zu Sahne wird? Brokkoli kochen, Frischkäse und Käse rein, pürieren. Kein Tropfen Sahne. Ein Teller hat nur {k} Kalorien.')
intro=(f'Der Trick: Körniger Frischkäse schmilzt in der heißen Brühe und wird beim Pürieren cremig wie Sahne. Dazu Brokkoli, eine Kartoffel für die Bindung '
       f'und etwas Käse – kein Tropfen Sahne: {k} kcal und {p} g Eiweiß pro Teller statt 450 für Brokkolisuppe mit Sahne!')
schritte=['Zwiebel und Knoblauch würfeln und in einem großen Topf in etwas Brühe glasig dünsten. Kartoffeln und Möhre schälen und klein würfeln.',
          'Brokkoli in Röschen teilen, mit Kartoffeln, Möhre und Gemüsebrühe in den Topf geben und 12–15 Minuten köcheln, bis alles weich ist.',
          'Den körnigen Frischkäse in die heiße Brühe geben, Reibekäse darüberstreuen und alles mit dem Stabmixer ganz glatt pürieren.',
          'Mit Salz, Pfeffer und Muskat abschmecken. Mit ein paar Brokkoli-Röschen und etwas Käse servieren.']
assert len(x['sprecher'].split())<=31 and '!' not in x['sprecher'] and str(k) in x['sprecher']
zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+"\n"+"\n".join(f"• {e}" for e in r['ex'])
steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(schritte))
kern=f"{intro}\n\nZutaten ({x['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte pro Teller: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"
vgl=f"{k} kcal pro Teller statt 450."
fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\n{x['frage']}")
ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\n{x['frage']}")+f"\n\n{x['igtags']}"
yt=(f"{x['hook']} {vgl}\n\n{kern}\n\n{x['frage']}\n\n👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
low=(text+fc+ig+yt+x['yt_titel']).lower()
for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','esn','kommentiere','usa','bleib satt','na, hunger'): assert w not in low,w
assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc)
out=dict(x,kcal=k,eiweiss=p,text=text,fc=fc,ig=ig,yt=yt)
os.makedirs(W,exist_ok=True)
json.dump([out],open(f'{W}/reels_1912w.json','w'),ensure_ascii=False,indent=1)
open(f'{W}/Reel-Wusstest-du-Brokkoli-Texte.txt','w').write(f"===== Sa 19.12. · Reel {x['titel']} (TEST „Wusstest du“-Format, mit Untertitel)\n\nSPRECHER:\n{x['sprecher']}\n\nFACEBOOK BEITRAG:\n{text}\n\nFACEBOOK 1. KOMMENTAR:\n{fc}\n\nINSTAGRAM:\n{ig}\n\nYOUTUBE SHORT (Titel: {x['yt_titel']}):\n{yt}\n")
print(open(f'{W}/Reel-Wusstest-du-Brokkoli-Texte.txt').read())
