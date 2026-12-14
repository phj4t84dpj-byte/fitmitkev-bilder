# -*- coding: utf-8 -*-
# Reels Di 15.12.2026 (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
# 14:00 = TEST „Fakt-Einstieg“ nach @ernahrungskueche (Kev 12.12., 12:11/12:24; claude/reel-learnings.md, oberster Abschnitt):
#   fakt=True → Einstieg ist ein belegter Fakt statt „X kcal statt Y“, Quelle im 1. Kommentar, mit Untertiteln, Frage „Team … oder Team …?“.
# Die Reels 07:00 und 19:00 kommen beim Morgen-Check So 13.12. in dieselbe Liste R (ohne fakt, wie in reels1312.py).
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
R=[dict(key='KiwiReel',date='2026-12-15T14:00:00',mod='t2',rk='KiwiHaehnchen',titel='Zartes Kiwi-Hähnchen',menge='4 Portionen',
        fakt=True,yt_titel='Kiwi macht Fleisch zart: Kiwi-Hähnchen mit Reis #shorts',yt_tags='#kiwi #hähnchen #eiweißreich',hook='Kiwi macht Fleisch zart 🥝',frage='Team Kiwi-Marinade oder Team klassisch?',
        quelle='Zum Fakt: Kiwis enthalten das Enzym Actinidin. Es spaltet Eiweiß auf und macht Fleisch dadurch zarter (Quelle u. a.: Studie zur Wirkung von Kiwi-Actinidin auf Hähnchenfleisch, Food Science and Technology). Nicht länger als 30 Minuten marinieren, sonst wird das Fleisch mehlig.',
        tags='#kiwi #hähnchen #rezept #eiweißreich #fitmitkev',igtags='#kiwi #hähnchen #marinade #eiweißreich #rezeptideen #fitmitkev',
        video_job='cbde8d0e-937b-4993-a3af-24a0d98674af',voice_job='5506b721-55ac-47e8-885c-746b2a3b117e',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,885 / 0,889 / 0,862)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1512/KiwiHaehnchen.mp4',ig='reels1512/KiwiHaehnchen_untertitel.mp4',fb='reels1512/folgen/KiwiHaehnchen_untertitel_folgen.mp4'),
        sprecher='Kiwi macht Fleisch zart. Ihr Enzym Actinidin spaltet das Eiweiß im Fleisch auf. Hähnchen kurz in zerdrückter Kiwi marinieren, dann scharf anbraten. Eine Portion hat 440 Kalorien.'),
   dict(key='MohnReel',date='2026-12-15T07:00:00',mod='g88',rk='MohnStreuselkuchen',titel='Mohn-Streuselkuchen vom Blech',menge='12 Stücke, Blech 25 × 35 cm',
        hook='Mohn-Streuselkuchen wie bei Oma vom Blech 😍',frage='Mohnkuchen: mit Streuseln oder mit Guss?',
        tags='#mohnkuchen #streuselkuchen #blechkuchen #backen #fitmitkev',igtags='#mohnkuchen #streuselkuchen #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='f86191b0-9ecb-4a49-a583-e93adbf9f519',voice_job='e67b494c-85b7-436b-90d7-20c46a305ae2',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b (0,891 / 0,884; dritte Fassung nicht erzeugt, Limit)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1512/MohnStreusel.mp4',ig='reels1512/MohnStreusel_untertitel.mp4',fb='reels1512/folgen/MohnStreusel_untertitel_folgen.mp4'),
        sprecher='Mohn-Streuselkuchen wie bei Oma vom Blech. Skyr-Boden, saftige Mohnfüllung mit Pudding und obendrauf Butterstreusel. Ein Stück hat nur 205 Kalorien.'),
   dict(key='KirschBowlReel',date='2026-12-15T19:00:00',mod='g88',rk='KirschStreuselBowl',titel='Kirsch-Streusel-Bowl nur für dich',menge='1 Bowl',
        hook='Kirschstreuselkuchen nur für dich, warm aus dem Ofen 😍',frage='Kirschstreusel: warm oder kalt am besten?',
        tags='#kirschstreusel #bowl #nurfürdich #backen #fitmitkev',igtags='#kirschstreusel #bowl #nurfürdich #kalorienarm #rezeptideen #fitmitkev',
        video_job='c8b97695-219f-49b7-b005-d91fa326e2cd',voice_job='a184463f-ec1f-458a-9d4f-c7f8944421c3',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 3 (0,912)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1512/KirschStreuselBowl2.mp4',ig='reels1512/KirschStreuselBowl2_untertitel.mp4',fb='reels1512/folgen/KirschStreuselBowl2_untertitel_folgen.mp4'),
        sprecher='Kirschstreuselkuchen nur für dich, warm aus dem Ofen. Haferflocken-Skyr-Boden, Sauerkirschen in Puddingcreme, knusprige Streusel obendrauf. Die ganze Bowl hat nur 470 Kalorien.')]
W='/home/claude/ws/reels1512'
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','').replace('Ohne Zucker, ohne fertige Mohnback-Mischung','Ohne fertige Mohnback-Mischung').replace('aus der Glasform','aus der kleinen Form')
    r['schritte']=[t.replace('Glasform','Auflaufform') for t in r['schritte']]
    k,p,c,f=macros4(r); lab=r['portion']
    assert str(k) in x['sprecher'], (x['key'],k)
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
json.dump(out,open(f'{W}/reels_1512.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Dienstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Di {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Dienstag-Texte.txt').read()[:4500])
