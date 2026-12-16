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
        sprecher='Schmalzkuchen wie vom Weihnachtsmarkt, nur aus dem Ofen statt aus dem Fett. Quark-Teig verrühren, ausrollen, kleine Rauten schneiden und goldbraun backen. Ein Stück hat nur 30 Kalorien. Dick bestäuben.')]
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
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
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
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open(f'{W}/reels_2012.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Sonntag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n"+(f"YOUTUBE SHORT (Titel: {o['yt_titel']}):\n{o['yt']}\n\n" if o.get('yt') else '')+"\n")
print(open(f'{W}/Reels-Sonntag-Texte.txt').read()[:4500])
