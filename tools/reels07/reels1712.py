# -*- coding: utf-8 -*-
# Reels Do 17.12.2026 (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
# 14:00 = TEST „Fakt-Einstieg“ Nr. 4 (Knoblauch, gebaut Di 15.12.) nach @ernahrungskueche (Kev 12.12., 13:17: „das video ist super kannst du ein weiteres aus der liste erstellen ?“).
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
R=[dict(key='KnoblauchReel',date='2026-12-17T14:00:00',mod='t3',rk='KnoblauchPfanne',titel='Knoblauch-Champignon-Pfanne mit Hähnchen',menge='4 Portionen',
        fakt=True,yt_titel='Knoblauch erst zerdrücken, dann 10 Minuten warten #shorts',yt_tags='#knoblauch #hähnchen #eiweißreich',
        hook='Knoblauch erst zerdrücken, dann 10 Minuten warten 🧄',frage='Team viel Knoblauch oder Team wenig Knoblauch?',
        quelle='Zum Fakt: Beim Zerdrücken bildet das Enzym Alliinase aus Alliin das Allicin. Hitze macht das Enzym kaputt. Lässt man zerdrückten Knoblauch vor dem Erhitzen 10 Minuten liegen, bleibt ein großer Teil der Wirkstoffe erhalten (Quelle: Song K, Milner JA, Journal of Nutrition 2001).',
        tags='#knoblauch #hähnchen #eiweißreich #rezept #fitmitkev',igtags='#knoblauch #hähnchen #eiweißreich #schnellerezepte #rezeptideen #fitmitkev',
        video_job='ede4e0f7-9d89-4e9b-acf9-7c3d7921e6d0',voice_job='9fef7ede-2e09-4241-902f-20dd0b56abd6',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,891 / 0,882 / 0,892)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1712/Knoblauch.mp4',ig='reels1712/Knoblauch_untertitel.mp4',fb='reels1712/folgen/Knoblauch_untertitel_folgen.mp4'),
        sprecher='Knoblauch erst zerdrücken, dann zehn Minuten warten. So bildet sich der Wirkstoff Allicin, bevor die Hitze das Enzym dafür zerstört. Eine Portion hat 475 Kalorien.')]
W='/home/claude/ws/reels1712'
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
json.dump(out,open(f'{W}/reels_1712.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Donnerstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Do {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Donnerstag-Texte.txt').read()[:4500])
