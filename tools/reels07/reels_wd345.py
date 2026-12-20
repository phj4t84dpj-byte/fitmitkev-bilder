# Reels „Wusstest du“ Nr. 3–5 (nach der Felixgesund-Analyse 20.12.2026; Kev 18:28 „Mach das so wie du denkst“): Di 29.12. Hähnchen in Milch · Sa 2.1. Kartoffelsuppe mit Blumenkohl · Mo 4.1. Apfel-Hafer-Taler.\n# Muse Video 2.0, erst Video, dann Sprecher. Rezepte tools/r8/r8_data.py. Erst nach Kevs Go einplanen.\n# -*- coding: utf-8 -*-
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
Q='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
M='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10'
ST='elevenlabs_v4, stability 0.75, similarity 0.85'
R=[dict(key='HaehnchenMilchWusstestReel',date='2026-12-29T14:00:00',mod='r8',rk='HaehnchenMilch',titel='Hähnchen in Milch geschmort',menge='4 Portionen, Bräter oder ofenfester Topf',fakt=True,
        hook='Wusstest du, dass Milch beim Schmoren zur goldenen Soße wird? 🤯',frage='Hättest du gedacht, dass aus Milch so eine Soße wird? 😄',
        quelle='Tipp: Die Milch flockt beim Schmoren aus, das gehört so. Wer die Soße glatter mag, püriert sie kurz mit dem Stabmixer.',
        tags='#hähnchen #schmorgericht #familienessen #sonntagsessen #fitmitkev',igtags='#hähnchen #schmorgericht #familienessen #proteinreich #fitmitkev',
        yt_titel='Hähnchen in Milch geschmort – der Trick aus Italien #shorts',yt_tags='#hähnchen #schmorgericht #kochtrick',
        video_job='b7a4953f-f02a-41bf-8587-87bc8b50f0c4',voice_job='',untertitel=True,stimme=ST,
        video_einstellung='muse_video_2_0, 9:16, 15 s; kein Umschnitt (keine Hand im 20er-Bogen)',musik=M,
        medien=dict(roh='reels_wd345/HaehnchenMilch.mp4',ig='reels_wd345/HaehnchenMilch_untertitel.mp4',fb='reels_wd345/HaehnchenMilch_untertitel_folgen.mp4'),
        sprecher='Wusstest du, dass Milch beim Schmoren zur goldenen Soße wird? Hähnchen anbraten, Knoblauch, Salbei und Milch dazu, ab in den Ofen. Eine Portion hat nur 470 Kalorien.'),
   dict(key='KartoffelsuppeWusstestReel',date='2027-01-02T14:00:00',mod='r8',rk='KartoffelsuppeBK',titel='Kartoffelsuppe mit Blumenkohl',menge='4 Teller',fakt=True,
        hook='Wusstest du, dass in der Kartoffelsuppe keiner den Blumenkohl merkt? 🤯',frage='Hättest du gemerkt, dass da Blumenkohl drin ist? 😄',
        quelle='Tipp: Die Suppe lässt sich gut vorkochen und schmeckt am nächsten Tag noch besser.',
        tags='#kartoffelsuppe #blumenkohl #suppe #omasrezepte #fitmitkev',igtags='#kartoffelsuppe #blumenkohl #suppe #kalorienarm #fitmitkev',
        yt_titel='Kartoffelsuppe mit Blumenkohl – nur 275 kcal pro Teller #shorts',yt_tags='#kartoffelsuppe #blumenkohl #suppe',
        video_job='61b232f7-fdba-4727-b77c-a35a89d5677b',voice_job='',untertitel=True,stimme=ST,
        video_einstellung='muse_video_2_0, 9:16, 15 s; kein Umschnitt (keine Hand im 20er-Bogen)',musik=M,
        medien=dict(roh='reels_wd345/KartoffelsuppeBK.mp4',ig='reels_wd345/KartoffelsuppeBK_untertitel.mp4',fb='reels_wd345/KartoffelsuppeBK_untertitel_folgen.mp4'),
        sprecher='Wusstest du, dass in der Kartoffelsuppe keiner den Blumenkohl merkt? Die Hälfte der Kartoffeln tauschen, mitkochen und pürieren, genauso cremig. Ein Teller hat nur 275 Kalorien.'),
   dict(key='ApfelHaferWusstestReel',date='2027-01-04T14:00:00',mod='r8',rk='ApfelHaferTaler',titel='Apfel-Hafer-Taler aus 4 Zutaten',menge='12 Taler',fakt=True,
        hook='Wusstest du, dass du für Kekse nur Äpfel, Eier, Haferflocken und Zimt brauchst? 🤯',frage='Apfel und Zimt: zum Frühstück oder als Snack am Nachmittag?',
        quelle='Tipp: Luftdicht im Kühlschrank halten sie 3 Tage, sie lassen sich auch gut einfrieren.',
        tags='#apfeltaler #haferkekse #apfelzimt #backen #fitmitkev',igtags='#apfeltaler #haferkekse #apfelzimt #gesundbacken #fitmitkev',
        yt_titel='Apfel-Hafer-Taler aus 4 Zutaten – nur 65 kcal pro Stück #shorts',yt_tags='#apfeltaler #haferkekse #backen',
        video_job='13cd86eb-c46e-40c8-96f6-4379657e93a1',voice_job='',untertitel=True,stimme=ST,
        video_einstellung='muse_video_2_0, 9:16, 15 s; Löffel-Szene um 12,0 s mit rand_schnitt [0.08,0.16,0.92,1.0] beschnitten (Fingerspitze am oberen Rand)',musik=M,
        medien=dict(roh='reels_wd345/ApfelHaferTaler.mp4',schnitt='reels_wd345/ApfelHaferTaler2.mp4',ig='reels_wd345/ApfelHaferTaler2_untertitel.mp4',fb='reels_wd345/ApfelHaferTaler2_untertitel_folgen.mp4'),
        sprecher='Wusstest du, dass du für Kekse nur Äpfel, Eier, Haferflocken und Zimt brauchst? Verrühren, Häufchen aufs Blech, zwanzig Minuten backen. Ein Taler hat nur 65 Kalorien.')]
W='/home/claude/ws/reels_wd345'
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
        # Instagram nimmt höchstens 2.200 Zeichen. Bei langen Rezepten (ig_ohne_intro=True) fällt dort der Einleitungsabsatz weg; die erste Zeile mit dem Kalorien-Vergleich bleibt.
        kern_ig=("\n"+kern.split('\n\n',1)[1]) if x.get('ig_ohne_intro') else kern
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern_ig}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
        if x.get('yt_titel'):   # YouTube-Short: ohne Zeichenschutz (Regel: nicht in YouTube-Texten), Aufbau wie tools/ytshorts/zimtsterne_short.json
            yt=(f"{x['hook']} {vgl}\n\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}\n\n"
                f"👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
            assert len(x['yt_titel'])<=100 and x['yt_titel'].endswith('#shorts'), x['yt_titel']
            for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa'): assert w not in (yt+x['yt_titel']).lower(),(x['key'],w)
            x=dict(x,yt=yt)
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    assert len(ig)<=2200, (x['key'],'Instagram-Text zu lang',len(ig))
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open(f'{W}/reels_wd345.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Wusstest-du-3-5-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n"+(f"YOUTUBE SHORT (Titel: {o['yt_titel']}):\n{o['yt']}\n\n" if o.get('yt') else '')+"\n")
print(open(f'{W}/Reels-Wusstest-du-3-5-Texte.txt').read()[:4500])
