# -*- coding: utf-8 -*-
# Reels Mi 16.12.2026 (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
# 14:00 = TEST „Fakt-Einstieg“ Nr. 2 nach @ernahrungskueche (Kev 12.12., 13:17: „das video ist super kannst du ein weiteres aus der liste erstellen ?“).
#   Regeln aus Reel 1 (claude/reel-learnings.md, oberster Abschnitt): Fakt als erster Satz, kein „Na, Hunger?“, kein „Bleib satt“ (auch nicht im Kommentar),
#   Musik leiser (reel_ton.py mit "musik_pegel": 0.10), Untertitel, keine Hände, Frage „Team … oder Team …?“, Quelle zum Fakt im 1. Kommentar.
# 07:00 Fanta-Kuchen (g105, lief zuletzt 28.11.) und 19:00 Eierschecke (g91/g107, zuletzt 30.11.), gebaut beim Morgen-Check Di 15.12.
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
VP_OMELETT=("Vertical 9:16 handheld smartphone food video filmed in a real home kitchen, bright natural daylight from a window, light wooden countertop, close-up shots, fresh vibrant colors, realistic, appetizing, authentic unpolished look, smooth slow camera moves. "
 "No people visible; kitchen tools enter from the edge of the frame, at most the tip of one hand at the very edge of the frame, short natural unpolished fingernails, no rings. "
 "0-5s HOOK: a golden folded potato and egg omelette lies on a white plate, already cut in half, steam rising; a metal spatula enters from the right edge of the frame and slowly lifts the front half, long strings of melted orange cheddar cheese stretch between the two halves, inside are thin golden potato slices, soft yellow egg and red cherry tomato halves, close-up at 45 degrees. "
 "5-6.5s: extreme close-up, top-down view into a dark non-stick frying pan, thin round potato slices sizzle in a little oil and turn golden brown, light steam, nothing else in frame. "
 "6.5-7.5s: same pan from above, beaten yellow egg with a few red chili flakes is poured over the golden potato slices in a thin stream from a small glass jug at the top edge of the frame, the hand stays outside the frame. "
 "7.5-9s: same pan from above, the egg is almost set; grated orange cheddar cheese rains down onto one half, then halved red cherry tomatoes and chopped green parsley fall onto the cheese from above the top edge of the frame. "
 "9-10.5s: a wooden spatula whose handle leaves the frame at the bottom edge folds the empty half of the omelette over the filled half, the hand stays outside the frame. "
 "10.5-15s: the finished golden folded omelette on a white plate on the wooden countertop, melted cheddar oozing out at the edge, steam rising, slow push-in; the plate fills only the lower half of the frame, the top third of the frame is plain softly blurred kitchen background. "
 "No text, no logos, no packaging, no brand names, no labels, no meat, no bacon, no ham, no sausage, no sauce, no ketchup, no bread, no side salad, no extra toppings.")
R=[dict(key='KartoffelEiOmelettReel',date='2026-12-16T14:00:00',mod='t1',rk='KartoffelEiOmelett',titel='Kartoffel-Ei-Omelett',menge='1 Portion, Pfanne 24 cm',
        fakt=True,yt_titel='Kartoffel-Ei-Omelett – 33 g Eiweiß für rund 2 Euro #shorts',yt_tags='#omelett #kartoffeln #eiweißreich',hook='Kartoffel und Ei ergänzen sich beim Eiweiß besser als fast jede andere Kombination 🍳',frage='Team Omelett oder Team Rührei?',
        quelle='Zum Fakt: Ei und Kartoffeln zusammen erreichen in den Tabellen zur biologischen Wertigkeit den höchsten Wert (136, Hühnerei allein 100). Quelle: Gesundheitsportal gesundheit.gv.at.',
        tags='#omelett #kartoffeln #eiweißreich #rezept #fitmitkev',igtags='#omelett #kartoffeln #eiweißreich #schnellerezepte #rezeptideen #fitmitkev',
        video_job='2dc163e5-c155-4d11-a424-5a6f15f90290',voice_job='f103b6f4-e573-4f03-8d9b-ff8c387aade2',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; kurzer Text, Fassung 3 von 3 (0,844 / 0,873 / 0,884), 12,67 s, Tempo 1,0 (langer Text: c6a708c9, 0,899, 14,68 s, verworfen)',
        schnitt='umschnitt.py (Commit 7bebd29), erkannte Schnitte 5,67 / 6,67 / 8,29 / 12,0; teile [[0,S1,null],[S1,S2,null],[S2,7.89,null],[S3,9.4,null],[10.0,S4,null],[S4,E,4.04]]: Guss um 0,4 s und Tomaten-Szene um 0,6 s gekürzt, Schlussbild von 3,04 auf 4,04 s gedehnt, damit Bild und Sprechertext zusammenpassen. Keine Hand im ganzen Video, kein Ausschnitt nötig.',
        medien=dict(roh='reels1612/KartoffelEiOmelett.mp4',schnitt='reels1612/KartoffelEiOmelett2.mp4',ig='reels1612/KartoffelEiOmelett2_untertitel.mp4',fb='reels1612/folgen/KartoffelEiOmelett2_folgen.mp4'),
        video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',
        video_prompt=VP_OMELETT,
        # Erste Fassung endete mit „485 Kalorien, 33 Gramm Eiweiß, rund zwei Euro.“: 14,68 s, lief bis ans Videoende (Tempo 1,03) → gekürzt auf den Aufbau von Reel 1 (Fakt, Schritte, Kalorien).
        sprecher='Kartoffel und Ei ergänzen sich beim Eiweiß besser als fast jede andere Kombination. Kartoffelscheiben braten, Ei drüber, Cheddar und Tomaten drauf, zusammenklappen. Das Omelett hat 485 Kalorien.')]

R+=[dict(key='FantaReel',date='2026-12-16T07:00:00',mod='g105',rk='FantaKuchen',titel='Fanta-Kuchen vom Blech in leicht',menge='20 Stücke, Blech 30 × 40 cm',
        hook='Fanta-Kuchen vom Kindergeburtstag, aber leicht 🍊',frage='Fanta-Kuchen: kennst du ihn noch vom Kindergeburtstag?',
        tags='#fantakuchen #blechkuchen #mandarinen #backen #fitmitkev',igtags='#fantakuchen #blechkuchen #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='c9611554-56bc-4b88-b7bf-91343528726a',voice_job='b01c365e-c0a0-49ea-a419-aac50bad17aa',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 3 (0,919 / 0,917 / 0,891)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1612/Fanta.mp4',ig='reels1612/Fanta_untertitel.mp4',fb='reels1612/folgen/Fanta_untertitel_folgen.mp4'),
        sprecher='Fanta-Kuchen vom Kindergeburtstag, aber leicht. Lockerer Boden mit Orangenlimo Zero, dicke Skyr-Creme und Mandarinen obendrauf. Ein Stück hat nur 125 Kalorien.'),
   dict(key='EierscheckeReel',date='2026-12-16T19:00:00',mod='g91',rk='Eierschecke',titel='Eierschecke in leicht',menge='12 Stücke, Springform 26 cm',
        hook='Eierschecke wie aus Sachsen, mit allen drei Schichten 😍',frage='Eierschecke: kennst du sie noch von Omas Kaffeetafel?',
        tags='#eierschecke #käsekuchen #omasrezepte #backen #fitmitkev',igtags='#eierschecke #käsekuchen #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='57ecf52d-410d-4280-919e-0eb565c3791f',voice_job='cc934f4f-9453-4b08-8973-c767b0e5f8ad',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,899 / 0,903 / 0,890)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1612/Eierschecke.mp4',ig='reels1612/Eierschecke_untertitel.mp4',fb='reels1612/folgen/Eierschecke_untertitel_folgen.mp4'),
        sprecher='Eierschecke wie aus Sachsen, mit allen drei Schichten. Dünner Mürbeteigboden, Skyr-Schicht mit Rosinen und die goldene Pudding-Schecke obendrauf. Ein Stück hat nur 200 Kalorien.')]
W='/home/claude/ws/reels1612'
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
    k,p,c,f=macros4(r); lab=r['portion']
    assert str(k) in x['sprecher'], (x['key'],k)
    if 'Gramm Eiweiß' in x['sprecher']: assert f'{p} Gramm Eiweiß' in x['sprecher'], (x['key'],p)
    assert len(x['sprecher'].split())<=31 and '!' not in x['sprecher'], x['key']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,macros4); menge=x['menge'] or (f"{r['anzahl']} {'Scheiben' if 'Scheibe' in lab else 'Stücke'}")
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({menge}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
          f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ""))
    if x.get('fakt'):
        assert k<=500, (x['key'],k)
        vgl=f"{x['titel']} mit {k} kcal und {p} g Eiweiß {lab}."
        # Kev 12.12., 13:07 („ja lass das bleib satt weg“): bei den Test-Reels auch im 1. Kommentar und im Instagram-Text kein „Bleib satt! 💪“.
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\n{x['quelle']}\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\n{x['quelle']}\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
        yt=(f"{x['hook']} {vgl}\n\n{kern}\n\n{x['quelle']}\n\n{x['frage']}\n\n"
            f"👉 Mehr Rezepte zum Abnehmen ohne Verzicht: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
        assert len(x['yt_titel'])<=100 and x['yt_titel'].endswith('#shorts'), x['yt_titel']
        x=dict(x,yt=yt)
        for w in ('bleib satt','na, hunger'): assert w not in (x['sprecher']+fc+ig+yt).lower(),(x['key'],w)
    else:
        vgl=f"{k} kcal {lab} statt {r['vs']}."
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open(f'{W}/reels_1612.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Mittwoch-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mi {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Mittwoch-Texte.txt').read()[:4500])
