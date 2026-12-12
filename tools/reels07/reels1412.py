# -*- coding: utf-8 -*-
# Reels Mo 14.12.2026 (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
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
R=[dict(key='KartoffelEiAuflaufReel',date='2026-12-14T14:00:00',mod='t1',rk='KartoffelEiAuflauf',titel='Kartoffel-Ei-Auflauf',menge='3 Portionen, Springform 24 cm',
        fakt=True,hook='Gekochte Kartoffeln machen satter als Nudeln oder Reis 🥔',frage='Team Kartoffel oder Team Nudeln?',
        quelle='Zum Fakt: In einer Sättigungs-Studie (Holt u. a., 1995) lagen gekochte Kartoffeln bei gleicher Kalorienmenge auf Platz 1 von 38 Lebensmitteln, weit vor Nudeln und Reis.',
        tags='#kartoffelauflauf #kartoffeln #auflauf #rezept #fitmitkev',igtags='#kartoffelauflauf #kartoffeln #auflauf #eiweißreich #rezeptideen #fitmitkev',
        video_job='540bdc0a-1935-43d8-bbc9-5120eb962363',voice_job=None,untertitel=True,
        sprecher='Na, Hunger? Gekochte Kartoffeln machen satter als Nudeln oder Reis. Flach drücken, Gemüse und Ei drauf, Käse drüber und ab in den Ofen. Eine Portion hat rund 390 Kalorien. Bleib satt.')]
W='/home/claude/ws/reels1412'
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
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
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\n{x['quelle']}\n\nBleib satt! 💪\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\n{x['quelle']}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
    else:
        vgl=f"{k} kcal {lab} statt {r['vs']}."
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open(f'{W}/reels_1412.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Montag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mo {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Montag-Texte.txt').read()[:4500])
