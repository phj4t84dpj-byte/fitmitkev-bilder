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
R=[dict(key='PrinzregentReel',date='2026-12-17T07:00:00',mod='r5',rk='Prinzregententorte',titel='Prinzregententorte in leicht',menge='16 Stücke, 2 Bleche 30 × 40 cm',
        hook='Prinzregententorte wie aus München, mit sechs dünnen Schichten 😍',frage='Prinzregententorte: schon mal probiert oder ganz neu für dich?',
        tags='#prinzregententorte #torte #schokolade #backen #fitmitkev',igtags='#prinzregententorte #torte #backen #kalorienarm #fitmitkev',
        video_job='3892f3bb-5d9b-4690-8138-78b31b8fd6b2',voice_job='67c4a64c-c767-458d-9105-79ecf64c6eab',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,866 / 0,893 / 0,885)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1712/Prinzregent.mp4',ig='reels1712/Prinzregent_untertitel.mp4',fb='reels1712/Prinzregent_untertitel_folgen.mp4'),
        sprecher='Prinzregententorte wie aus München, nur leichter. Sechs dünne Biskuitschichten, dazwischen Schoko-Creme aus Pudding und Skyr, obendrauf Schokolade. Ein Stück hat nur 120 Kalorien.'),
   dict(key='SchokoKirschReel',date='2026-12-17T19:00:00',mod='r5',rk='SchokoKirschBlech',titel='Schoko-Kirsch-Kuchen vom Blech in leicht',menge='20 Stücke, Blech 30 × 40 cm',
        hook='Schoko-Kirsch-Kuchen vom Blech wie bei Oma 🍒',frage='Schoko-Kirsch: warm mit einem Klecks Skyr oder kalt zum Kaffee?',
        tags='#kirschkuchen #schokokuchen #blechkuchen #backen #fitmitkev',igtags='#kirschkuchen #schokokuchen #blechkuchen #kalorienarm #fitmitkev',
        video_job='d391a0c0-f005-4be6-b16b-6cbd0be05992',voice_job='4aaf66d7-9a96-4f4a-89d5-ecdedff0a8f7',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 3 (0,895 / 0,886 / 0,886)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1712/SchokoKirsch.mp4',ig='reels1712/SchokoKirsch_untertitel.mp4',fb='reels1712/SchokoKirsch_untertitel_folgen.mp4'),
        sprecher='Schoko-Kirsch-Kuchen vom Blech wie bei Oma. Saftiger Kakaoteig mit Skyr, viele Sauerkirschen und feine Schokostreifen obendrauf. Ein Stück hat nur 125 Kalorien.'),
   dict(key='HaferEiOmelettReel',date='2026-12-18T14:00:00',mod='r5',rk='HaferEiOmelett',titel='Haferflocken-Ei-Omelett',menge='1 Portion, Pfanne 24 cm',
        fakt=True,yt_titel='Haferflocken-Ei-Omelett – herzhaftes Frühstück mit 32 g Eiweiß #shorts',yt_tags='#haferflocken #omelett #frühstück',
        hook='In einer Sättigungs-Studie machte Haferbrei doppelt so satt wie Müsli 🥣',frage='Team herzhaft oder Team süß zum Frühstück?',
        quelle='Zum Fakt: Im Sättigungs-Index von Holt und Kollegen (1995, 38 Lebensmittel, Weißbrot = 100) kam Haferbrei auf 209, Müsli auf 100.',
        tags='#haferflocken #omelett #frühstück #eiweißreich #fitmitkev',igtags='#haferflocken #omelett #frühstück #eiweißreich #fitmitkev',
        video_job='a952a07d-cd7a-4099-a21f-20714a8c94db',voice_job='b1cef212-1798-4f1e-841c-e03761fb6aae',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung a von 2 (0,878 / 0,873; dritte Fassung am Limit abgelehnt)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1812/HaferEiOmelett.mp4',ig='reels1812/HaferEiOmelett_untertitel.mp4',fb='reels1812/HaferEiOmelett_untertitel_folgen.mp4'),
        sprecher='In einer Sättigungs-Studie machte Haferbrei doppelt so satt wie Müsli. Haferflocken mit Ei verrühren, braten, Hüttenkäse, Tomate und Spinat drauf, zusammenklappen. Das Omelett hat 460 Kalorien.')]
W='/home/claude/ws/reels1712b'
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
json.dump(out,open(f'{W}/reels_1712b.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Do-Fr-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Do-Fr-Texte.txt').read()[:4500])
