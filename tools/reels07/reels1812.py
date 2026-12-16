# Reels Fr 18.12. 07:00 Zimtwaffeln (Kev Dialog 16.12.: statt Gebrannte Mandeln, 14-Tage-Regel) und 19:00 Kalter Hund Teil 3 mit Kirschen
# (Idee Metas KI 16.12., Kev Dialog „Kirsch“; gleicher Einstieg wie das 1,2-Mio.-Reel vom 4.12.). Gebaut Mi 16.12.
# -*- coding: utf-8 -*-
# Reels Do 17.12. (07/19) und Fr 18.12. 14:00 Fakt-Test 5, gebaut Mi 16.12.; (Kopf aus reels1612.py) (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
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
R=[dict(key='ZimtwaffelnReel',date='2026-12-18T07:00:00',mod='r5',rk='Zimtwaffeln',titel='Zimtwaffeln wie bei Oma',menge='ca. 30 Stück',
        hook='Zimtwaffeln wie bei Oma, frisch aus dem Waffeleisen 😍',frage='Zimtwaffeln: kennst du sie aus Omas Küche?',
        tags='#zimtwaffeln #waffeln #weihnachtsbäckerei #backen #fitmitkev',igtags='#zimtwaffeln #waffeln #weihnachtsbäckerei #kalorienarm #fitmitkev',
        video_job='de0c1655-8050-43d5-be3d-e55714af8102',voice_job='eb88b178-7909-4a5a-a5f5-b71db2c49c58',untertitel=True,
        stimme='elevenlabs_v4, Fassung b (0,898; erste Fassung mit „Kugeln“ verworfen)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits); umschnitt: Rühr-Szene S1–S2 ausgeschnitten [0,0.25,0.75,1] (Fingerspitze oben rechts)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1812/Zimtwaffeln.mp4',schnitt='reels1812/Zimtwaffeln2.mp4',ig='reels1812/Zimtwaffeln2_untertitel.mp4',fb='reels1812/Zimtwaffeln2_untertitel_folgen.mp4'),
        sprecher='Zimtwaffeln wie bei Oma, frisch aus dem Waffeleisen. Teig mit Zimt rühren, löffelweise ins heiße Eisen, eine Minute backen, fertig. Eine Waffel hat nur 35 Kalorien.'),
   dict(key='KalterHundKirschReel',date='2026-12-18T19:00:00',mod='r5',rk='KalterHundKirsch',titel='Kalter Hund mit Kirschen',menge='14 Scheiben, Kastenform 25 cm',
        hook='Kalter Hund wie früher, nur mit Skyr und Kirschen 🍒',frage='Kalter Hund: klassisch oder mit Kirschen?',
        tags='#kalterhund #kirschen #ohnebacken #dessert #fitmitkev',igtags='#kalterhund #kirschen #ohnebacken #kalorienarm #fitmitkev',
        video_job='0d7551b0-7e45-4193-bf83-061230ce3017',voice_job='debdd848-bec5-40d7-8fc0-07bb7c3ad3dc',untertitel=True,
        stimme='elevenlabs_v4, Fassung a (0,916; erste Fassung mit „Butterkekse“ verworfen)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits); keine Hand im Bogen',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1812/KalterHundKirsch.mp4',ig='reels1812/KalterHundKirsch_untertitel.mp4',fb='reels1812/KalterHundKirsch_untertitel_folgen.mp4'),
        sprecher='Kalter Hund wie früher, nur mit Skyr und Kirschen. Löffelbiskuits, Schokocreme aus Skyr und Sauerkirschen, Schicht für Schicht in der Form. Ohne Backen. Eine Scheibe hat nur 120 Kalorien.')]
W='/home/claude/ws/reels1812'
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
            f"👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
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
json.dump(out,open(f'{W}/reels_1812.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Freitag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Freitag-Texte.txt').read()[:4500])
