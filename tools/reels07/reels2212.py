# Reels Di 22.12.: 07:00 Kaiserschmarrn-Bowl aus dem Ofen · 19:00 Germknödel mit Vanillesoße (Hütten-Klassiker; 14:00 Quark-Brötchen liegt schon).
# Alle drei mit Muse Video 2.0 (Meta, 15 Credits je Video): erst das Video, dann der Sprechertext (claude/reel-learnings.md, am 20.12. frisch gelesen).
# Rezepte g109 (2.12.) und g104 (27.11.), beide länger als 14 Tage her, kein Bild am selben Tag. Erst nach Kevs Go einplanen.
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
R=[dict(key='KaiserschmarrnBowlReel',date='2026-12-22T07:00:00',mod='g109',rk='KaiserschmarrnBowl',titel='Kaiserschmarrn-Bowl aus dem Ofen',menge='1 Portion, kleine Auflaufform 15 × 10 cm',
        hook='Kaiserschmarrn wie auf der Hütte, nur aus dem Ofen und nur für dich 😍',frage='Kaiserschmarrn: mit Pflaumenmus oder mit Apfelmus?',
        tags='#kaiserschmarrn #bowl #nurfürdich #hüttenzauber #fitmitkev',igtags='#kaiserschmarrn #bowl #nurfürdich #kalorienarm #fitmitkev',
        yt_titel='Kaiserschmarrn-Bowl aus dem Ofen – nur 460 kcal #shorts',yt_tags='#kaiserschmarrn #bowl #ofen',
        video_job='e98bb235-45a2-4ca2-8b9f-ca304b044816',voice_job='1fb16898-84ff-4037-9e84-2b7e39fec9a5',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,897 / 0,900 / 0,901)',
        video_einstellung='muse_video_2_0, 9:16, 15 s; kein Umschnitt (keine Hand im 20er-Bogen)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2212/KaiserschmarrnBowl.mp4',ig='reels2212/KaiserschmarrnBowl_untertitel.mp4',fb='reels2212/KaiserschmarrnBowl_untertitel_folgen.mp4'),
        sprecher='Kaiserschmarrn wie auf der Hütte, nur aus dem Ofen. Eischnee schlagen, unter den Teig heben, Rosinen drauf und backen. Dann zerzupfen. Die ganze Bowl hat nur 460 Kalorien.'),
   dict(key='GermknoedelReel',date='2026-12-22T19:00:00',mod='g104',rk='Germknoedel',titel='Germknödel mit Vanillesoße',menge='4 Knödel',
        hook='Germknödel wie auf der Skihütte, mit Pflaumenmus, Mohn und warmer Vanillesoße 😍',frage='Germknödel: mit Vanillesoße oder nur mit Butter und Mohn?',
        tags='#germknödel #vanillesoße #hüttenzauber #omasrezepte #fitmitkev',igtags='#germknödel #vanillesoße #hüttenzauber #kalorienarm #fitmitkev',
        yt_titel='Germknödel mit Vanillesoße – nur 425 kcal #shorts',yt_tags='#germknödel #vanillesoße #hüttenzauber',
        video_job='8f4050d1-7d07-480a-962e-d5b51c4d703f',voice_job='a7334403-9c8a-4cf2-a65d-a242e4591d8d',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,918 / 0,926 / 0,917)',
        video_einstellung='muse_video_2_0, 9:16, 15 s; kein Umschnitt (keine Hand im 20er-Bogen)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels2212/Germknoedel.mp4',ig='reels2212/Germknoedel_untertitel.mp4',fb='reels2212/Germknoedel_untertitel_folgen.mp4'),
        sprecher='Germknödel wie auf der Hütte. Pflaumenmus in den Hefeteig, Knödel formen und dämpfen. Dazu warme Vanillesoße und Mohn. Ein Knödel mit Soße hat nur 425 Kalorien.')]
W='/home/claude/ws/reels2212'
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker',''); r['schritte']=[s.replace('Glasform','Auflaufform') for s in r['schritte']]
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
json.dump(out,open(f'{W}/reels_2212.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Dienstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n"+(f"YOUTUBE SHORT (Titel: {o['yt_titel']}):\n{o['yt']}\n\n" if o.get('yt') else '')+"\n")
print(open(f'{W}/Reels-Dienstag-Texte.txt').read()[:4500])
