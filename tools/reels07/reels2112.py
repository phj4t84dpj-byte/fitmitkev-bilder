# Reels Mo 21.12.: 07:00 Omas Quarkauflauf mit Kirschen · 14:00 „Wusstest du“ Bolognese mit roten Linsen (zweites Reel im neuen Format) · 19:00 Birne-Helene-Kuchen vom Blech.
# Alle drei mit Muse Video 2.0 (Meta, 15 Credits je Video): erst das Video, dann der Sprechertext (claude/reel-learnings.md, am 20.12. frisch gelesen).
# Rezepte tools/r7/r7_data.py (neu, nicht in den letzten 14 Tagen gelaufen, auch nicht als Variante eines Treffers). Erst nach Kevs Go einplanen.
# -*- coding: utf-8 -*-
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
R=[dict(key='QuarkauflaufReel',date='2026-12-21T07:00:00',mod='r7',rk='QuarkauflaufKirsch',titel='Omas Quarkauflauf mit Kirschen',menge='4 Portionen, Auflaufform 20 × 30 cm',
        hook='Omas Quarkauflauf mit Kirschen: außen goldbraun, innen cremig 🍒',frage='Quarkauflauf: warm aus dem Ofen oder kalt am nächsten Tag?',
        tags='#quarkauflauf #kirschen #omasrezepte #frühstück #fitmitkev',igtags='#quarkauflauf #kirschen #omasrezepte #kalorienarm #fitmitkev',
        yt_titel='Omas Quarkauflauf mit Kirschen – nur 315 kcal pro Portion #shorts',yt_tags='#quarkauflauf #kirschen #omasrezepte',
        video_job='c140f8f9-0ccd-4648-a070-677eef549566',voice_job='2eb4224a-d757-4d82-adc2-697dea56337e',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,890 / 0,877 / 0,893)',
        video_einstellung='muse_video_2_0, 9:16, 15 s; kein Umschnitt (keine Hand im 20er-Bogen)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2112/QuarkauflaufKirsch.mp4',ig='reels2112/QuarkauflaufKirsch_untertitel.mp4',fb='reels2112/QuarkauflaufKirsch_untertitel_folgen.mp4'),
        sprecher='Omas Quarkauflauf mit Kirschen. Quark, Eigelb, Grieß und Milch verrühren, Eischnee unterheben, Kirschen darauf und ab in den Ofen. Eine Portion hat nur 315 Kalorien.'),
   dict(key='LinsenBologneseWusstestReel',date='2026-12-21T14:00:00',mod='r7',rk='LinsenBolognese',titel='Spaghetti Bolognese mit roten Linsen',menge='4 Teller',fakt=True,
        hook='Wusstest du, dass rote Linsen in der Bolognese das halbe Hack ersetzen? 🤯',frage='Hättest du gemerkt, dass da Linsen drin sind? 😄',
        quelle='Tipp: Die Linsen vorher im Sieb abspülen, dann schäumen sie beim Kochen nicht.',
        tags='#bolognese #spaghetti #rotelinsen #familienessen #fitmitkev',igtags='#bolognese #rotelinsen #pastaliebe #kalorienarm #fitmitkev',
        yt_titel='Bolognese mit roten Linsen – nur 490 kcal pro Teller #shorts',yt_tags='#bolognese #rotelinsen #spaghetti',
        video_job='193f1e2f-7f11-48f4-9e1c-2816b20a5e99',voice_job='56de394b-cb71-4ecc-91f1-fbc2baf676e2',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,854 / 0,867 / 0,876)',
        video_einstellung='muse_video_2_0, 9:16, 15 s; Umschnitt: Pfannen-Szene 2,5–5,0 s mit rand_schnitt [0.12,0.22,0.88,1.0] beschnitten (Fingerspitze am oberen Rand beim Rühren)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2112/LinsenBolognese.mp4',schnitt='reels2112/LinsenBolognese3.mp4',ig='reels2112/LinsenBolognese3_untertitel.mp4',fb='reels2112/LinsenBolognese3_untertitel_folgen.mp4'),
        sprecher='Wusstest du, dass rote Linsen in der Bolognese das halbe Hack ersetzen? Sie zerfallen in der Soße, keiner merkt es. Ein Teller hat nur 490 Kalorien.'),
   dict(key='BirneHeleneReel',date='2026-12-21T19:00:00',mod='r7',rk='BirneHeleneBlech',titel='Birne-Helene-Kuchen vom Blech',menge='20 Stücke, Blech 30 × 40 cm',
        hook='Birne-Helene-Kuchen vom Blech: Schokoteig, Pudding und Birnen 🍐',frage='Birne Helene: als Kuchen oder als Dessert mit Eis?',
        tags='#birnehelene #blechkuchen #schokokuchen #backen #fitmitkev',igtags='#birnehelene #blechkuchen #schokokuchen #kalorienarm #fitmitkev',
        yt_titel='Birne-Helene-Kuchen vom Blech – nur 145 kcal pro Stück #shorts',yt_tags='#birnehelene #blechkuchen #backen',
        video_job='221b54d0-6e83-4afd-97de-a7f74de7c520',voice_job='806389c7-dcbe-4805-91a5-e4f79442a52a',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,876 / 0,876 / 0,883)',
        video_einstellung='muse_video_2_0, 9:16, 15 s; umschnitt (Bild folgt dem Sprecher): Rühr-Szene 3,54–4,60, Streich-Szene 6,29–7,30, Pudding 8,83–10,70, Schoko 11,42–13,42, Schlussbild 1,33-fach auf 2,1 s, danach das Einstiegs-Stück 0,3–3,54 s noch einmal (Folgen-Karte); Länge 14,8 s',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2112/BirneHeleneBlech.mp4',schnitt='reels2112/BirneHeleneC.mp4',ig='reels2112/BirneHeleneC_untertitel.mp4',fb='reels2112/BirneHeleneC_untertitel_folgen.mp4'),
        sprecher='Saftiger Birne-Helene-Kuchen vom Blech. Schokoteig aufs Blech streichen, Vanillepudding und Birnen darauf, backen und Schokostreifen darüber. Ein Stück hat nur 145 Kalorien.'),
   # Di 22.12. 14:00 – Vorrats-Reel (Idee „Supermarkt 3 Tage zu“, Kev 9.12. „Ja“; Entwurf vorrat_2212_entwurf.json). Kein „statt“-Vergleich → Fakt-Zweig (ohne „Bleib satt“).
   dict(key='VorratBroetchenReel',date='2026-12-22T14:00:00',mod='r7',rk='QuarkBroetchen',titel='Quark-Brötchen ohne Hefe',menge='6 Stück',fakt=True,
        hook='Die Läden sind zu? Diese Brötchen backst du aus dem Vorrat 😍',frage='Brötchen an den Feiertagen: selbst gebacken oder vom Vortag aufgebacken?',
        quelle='Tipp: Die Brötchen lassen sich gut einfrieren und in 10 Minuten bei 180 °C wieder aufbacken.',
        tags='#brötchen #ohnehefe #frühstück #vorrat #fitmitkev',igtags='#brötchen #ohnehefe #frühstück #proteinreich #fitmitkev',
        yt_titel='Quark-Brötchen ohne Hefe – aus dem Vorrat in 30 Minuten #shorts',yt_tags='#brötchen #ohnehefe #frühstück',
        video_job='6c88f099-c05c-4f35-b0c6-60d2b0280f19',voice_job='bfde6673-9b8b-4567-b15b-c4eeed3cbaa8',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 3 (0,885 / 0,884 / 0,871)',
        video_einstellung='muse_video_2_0, 9:16, 15 s; umschnitt: Rühr-Szene (2,96–5,96 s) und Schneide-Szene (5,96–8,5 s) mit Ausschnitt [0.1,0.2,0.9,1.0] (Fingerspitzen am oberen Rand)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2212/QuarkBroetchen.mp4',schnitt='reels2212/QuarkBroetchenB.mp4',ig='reels2212/QuarkBroetchenB_untertitel.mp4',fb='reels2212/QuarkBroetchenB_untertitel_folgen.mp4'),
        sprecher='Über die Feiertage sind die Läden zu. Diese Brötchen backst du aus dem Vorrat: Quark, Mehl, Ei und Backpulver verkneten, formen, backen. 185 Kalorien pro Stück.')]
W='/home/claude/ws/reels2112'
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
json.dump(out,open(f'{W}/reels_2112.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Montag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n"+(f"YOUTUBE SHORT (Titel: {o['yt_titel']}):\n{o['yt']}\n\n" if o.get('yt') else '')+"\n")
print(open(f'{W}/Reels-Montag-Texte.txt').read()[:4500])
