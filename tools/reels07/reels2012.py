# Reels So 20.12.: 19:00 Schmalzkuchen ohne Fritteuse – ERSTES REEL MIT MUSE VIDEO 2.0 (Meta, Higgsfield-Modell muse_video_2_0, 15 Credits statt 105).
# Kev 16.12., 23:35 „Bei higgsfield gibt es jetzt muse video 2 … Kann das was ???“ → Test mit dem Schmalzkuchen-Prompt; 23:50 „Ja bau und teste in den kommenden Tagen Muse Video 2
# finde heraus für was wir es am besten nutzen können“. Rezept = G113 (lief als Bild am So 6.12.), frei ab So 20.12. Die übrigen Sonntags-Reels kommen beim Tagesbau in dieselbe Liste R.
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
R=[dict(key='SchmalzkuchenReel',date='2026-12-20T19:00:00',mod='g113',rk='Schmalzkuchen',titel='Schmalzkuchen ohne Fritteuse',menge='ca. 40 Stück',
        hook='Schmalzkuchen wie vom Weihnachtsmarkt, nur aus dem Ofen 😍',frage='Schmalzkuchen oder Mutzen: Was holst du dir auf dem Weihnachtsmarkt?',
        tags='#schmalzkuchen #weihnachtsmarkt #ohnefritteuse #backen #fitmitkev',igtags='#schmalzkuchen #weihnachtsmarkt #ohnefritteuse #kalorienarm #fitmitkev',
        yt_titel='Schmalzkuchen ohne Fritteuse – nur 30 kcal pro Stück #shorts',yt_tags='#schmalzkuchen #weihnachtsmarkt #ohnefritteuse',
        video_job='351b3d8f-089c-456a-92f2-23c186151fa0',voice_job='a7472936-4b04-4dad-8900-478dc3f40e58',untertitel=True,
        # Muse zeigt im Schlussbild erst die fallenden Schmalzkuchen (10,2–12,3 s) und bestäubt ab 12,55 s. Deshalb steht der Kalorien-Satz VOR „Dick bestäuben.“
        # (Text ans Bild angepasst, Bild in Originalgeschwindigkeit). Erste Reihenfolge („Dick bestäuben. Ein Stück hat nur 30 Kalorien.“, Stimme e892a993, 0,912) verworfen:
        # der Satz kam 2,5 s vor dem Bild. Dateien reels2012/SchmalzkuchenMuse_voiceover/_untertitel.* und SchmalzkuchenMuse2b_* nicht verwenden.
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,901 / 0,903 / 0,903), 12,67 s, Tempo 1,0 (b gleich ähnlich, aber 0,26 s länger)',video_einstellung='muse_video_2_0 (Meta), 9:16, 720p, 15 s, mit Originalton (15 Credits); umschnitt: Schneide-Szene S3–S4 (6,92–8,75 s) oben beschnitten [0.06,0.12,0.94,1.0] wegen Fingerspitzen am oberen Rand',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='musetest/Schmalzkuchen_muse.mp4',schnitt='reels2012/SchmalzkuchenMuse.mp4',ig='reels2012/SchmalzkuchenMuse2c_untertitel.mp4',fb='reels2012/SchmalzkuchenMuse2c_untertitel_folgen.mp4'),
        sprecher='Schmalzkuchen wie vom Weihnachtsmarkt, nur aus dem Ofen statt aus dem Fett. Quark-Teig verrühren, ausrollen, kleine Rauten schneiden und goldbraun backen. Ein Stück hat nur 30 Kalorien. Dick bestäuben.'),
   # So 20.12. 14:00 – Idee aus der vidIQ-Recherche vom 17.12. (Kev im Dialog 15:06: bauen). Rezept tools/r6/r6_data.py, Schichtung nach dem Video (zwei Lagen Spekulatius).
   # Seedance zeigte die Kekse beim Einlegen mit einem Marken-Schriftzug → diese Szene ist herausgeschnitten (Regel: keine Logos). Untertitel-Text mit Gedankenstrichen,
   # damit der lange Name in drei Stücken erscheint: „Himbeer- – Spekulatius- – Tiramisu – ohne Backen. …“
   dict(key='SpekTiramisuReel',date='2026-12-20T14:00:00',mod='r6',rk='SpekTiramisuHimbeer',titel='Himbeer-Spekulatius-Tiramisu ohne Backen',menge='12 Portionen, Auflaufform 20 × 30 cm',
        hook='Himbeer-Spekulatius-Tiramisu ohne Backen, am Vortag fertig 🎄',frage='Tiramisu an Weihnachten: klassisch mit Kaffee oder fruchtig mit Himbeeren?',
        tags='#spekulatiustiramisu #tiramisu #weihnachtsdessert #ohnebacken #fitmitkev',igtags='#spekulatiustiramisu #tiramisu #weihnachtsdessert #kalorienarm #fitmitkev',
        yt_titel='Himbeer-Spekulatius-Tiramisu ohne Backen – nur 200 kcal pro Portion #shorts',yt_tags='#tiramisu #spekulatius #weihnachtsdessert',
        video_job='0a972682-4557-4d1a-aa06-55b4bbd120d4',voice_job='565a2eb5-ce14-4dfe-b22f-3055813ff97d',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 3 (0,895 / 0,875 / 0,880), 11,55 s, Tempo 1,0',
        video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits); umschnitt Fassung 3 (Bild folgt dem Sprecher auf etwa 0,5 s genau): Einstieg 0,5–4,96 s auf 3,8 s gestrafft, Keks-Szene 4,96–7,67 s entfernt (Schriftzug auf den Keksen), Creme-Szene 7,67–8,5 s oben beschnitten [0.05,0.10,0.95,1.0] (Fingerspitzen) und auf 1,2 s gedehnt, Himbeeren 8,54–10,08 s und Creme 10,42–11,79 s im Originaltempo, Brösel 11,83–13,33 s auf 1,8 s, danach noch einmal die herausgehobene Portion (3,4–4,96 s) zum Satz mit der Kalorienzahl, Schlussbild 13,42 s bis Ende auf 3,69 s gedehnt',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2012/SpekTiramisu.mp4',schnitt='reels2012/SpekTiramisu3.mp4',ig='reels2012/SpekTiramisu3_untertitel.mp4',fb='reels2012/SpekTiramisu3_untertitel_folgen.mp4'),
        sprecher='Himbeer-Spekulatius-Tiramisu ohne Backen. Creme auf die Spekulatius streichen, Himbeeren darauf, wieder Creme, wieder Himbeeren, Brösel drüber. Eine Portion hat nur 200 Kalorien.'),
   # So 20.12. 07:00 – Glühkirsch-Käsekuchen (vidIQ-Recherche 17.12.; Kev 16:53: Entwürfe auf Fr/Sa/So → letzter freier Reel-Platz am Wochenende). Bild läuft Sa 19.12. 12:35.
   # Muse: erst das Video, dann der Sprechertext. Rohvideo ohne Mängel (keine Hand, keine Schrift, alle sechs Einstellungen in der verlangten Reihenfolge, fast auf die Sekunde).
   # Umschnitt nur am Ende, damit das Stück zum Satz mit der Kalorienzahl im Bild ist. Untertitel-Text: „Glühkirsch- – Käsekuchen – ohne Backen. …“ (langer Name in zwei Stücken).
   dict(key='GluehkirschReel',date='2026-12-20T07:00:00',mod='r6',rk='GluehkirschKaesekuchen',titel='Glühkirsch-Käsekuchen ohne Backen',menge='12 Stücke, Springform 24 cm',
        hook='Glühkirsch-Käsekuchen mit Spekulatiusboden, ganz ohne Backen 🍒',frage='Mit Kirschen oder mit Mandarinen: Welcher Käsekuchen kommt bei dir an Weihnachten auf den Tisch?',
        tags='#käsekuchen #glühkirschen #weihnachtskuchen #ohnebacken #fitmitkev',igtags='#käsekuchen #glühkirschen #weihnachtskuchen #kalorienarm #fitmitkev',
        yt_titel='Glühkirsch-Käsekuchen ohne Backen – nur 205 kcal pro Stück #shorts',yt_tags='#käsekuchen #glühkirschen #ohnebacken',
        video_job='eee83858-7b99-459d-9d59-7b694252df73',voice_job='e2e88fb4-13da-46ba-a2c0-f3f3923392c2',untertitel=True,ig_ohne_intro=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,889 / 0,892 / 0,895), 12,83 s, Tempo 1,0 (die kürzeste der drei gleich ähnlichen)',
        video_einstellung='muse_video_2_0 (Meta), 9:16, 720p, 15 s (15 Credits); umschnitt: bis zum Ende der Topf-Szene unverändert, Kellen-Szene nach rund 1,25 s geschnitten (bei 10,95 s), danach noch einmal das herausgehobene Stück aus dem Einstieg (1,5 s bis zum ersten Schnitt) zum Satz mit der Kalorienzahl, Schlussbild von 2,5 auf 3,2 s gedehnt; Teile [[0,"S4",null],["S4",10.95,null],[1.5,"S1",null],["S5","E",3.2]]',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2012/GluehkirschMuse.mp4',schnitt='reels2012/GluehkirschMuseB.mp4',ig='reels2012/GluehkirschMuseB_untertitel.mp4',fb='reels2012/GluehkirschMuseB_untertitel_folgen.mp4'),
        sprecher='Glühkirsch-Käsekuchen ohne Backen. Spekulatius-Brösel andrücken, Quark-Creme daraufgießen, kalt stellen. Kirschen mit Zimt und Orange aufkochen und darauf verteilen. Ein Stück hat nur 205 Kalorien.')]
W='/home/claude/ws/reels2012'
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
json.dump(out,open(f'{W}/reels_2012.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Sonntag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n"+(f"YOUTUBE SHORT (Titel: {o['yt_titel']}):\n{o['yt']}\n\n" if o.get('yt') else '')+"\n")
print(open(f'{W}/Reels-Sonntag-Texte.txt').read()[:4500])
