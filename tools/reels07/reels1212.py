# -*- coding: utf-8 -*-
# Reels Sa 12.12.2026 (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
R=[dict(key='MilchschnitteBowlReel',date='2026-12-12T07:00:00',mod='g102',rk='MilchschnitteBowl',titel='Milchschnitte-Bowl nur für dich',menge='1 Bowl, Form 15 × 10 cm',
        hook='Milchschnitte als Bowl nur für dich 😍',frage='Milchschnitte: Kennst du sie noch aus der Brotdose?',
        tags='#milchschnitte #bowl #nurfürdich #dessert #fitmitkev',igtags='#milchschnitte #bowl #nurfürdich #dessert #kalorienarm #rezeptideen #fitmitkev',
        video_job='d7ee8283-6d72-4b5f-856a-9f7136f7f551',voice_job='8fa97951-7599-4596-9e59-d2816e5aa426',untertitel=True,
        sprecher='Milchschnitte als Bowl, nur für dich. Unten saftiger Schoko-Biskuit, oben kühle Milchcreme aus Skyr mit einem Hauch Honig. Die ganze Bowl hat nur 335 Kalorien.'),
   dict(key='KalterHundReel',date='2026-12-12T14:00:00',mod='g93',rk='KalterHund',titel='Kalter Hund wie früher',menge=None,
        hook='Kalter Hund wie früher, nur mit Skyr 🤤',frage='Kalter Hund: gab es den bei dir früher auch auf jedem Geburtstag?',
        tags='#kalterhund #ohnebacken #kekskuchen #dessert #fitmitkev',igtags='#kalterhund #ohnebacken #kekskuchen #dessert #kalorienarm #rezeptideen #fitmitkev',
        video_job='b01c9eb3-a123-4d84-86d9-440c071f2b93',voice_job='3acc4b39-7719-4a17-93f0-064b2efcb4ac',untertitel=True,
        sprecher='Kalter Hund wie früher, nur ohne Kokosfett. Butterkekse und Schokocreme aus Skyr, Schicht für Schicht in der Form. Ohne Backen. Eine Scheibe hat nur 125 Kalorien.'),
   dict(key='KaeseSahneReel',date='2026-12-12T19:00:00',mod='g93',rk='KaeseSahne',titel='Käse-Sahne-Torte ohne Sahne',menge=None,
        hook='Käse-Sahne-Torte wie vom Konditor, nur ohne Sahne 😍',frage='Käse-Sahne-Torte: mit Mandarinen oder lieber pur?',
        tags='#käsesahnetorte #torte #konditor #backen #fitmitkev',igtags='#käsesahnetorte #torte #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='2e9faac0-21f0-4a82-b3c2-77bb1b3a29bd',voice_job='e2180a90-9034-4848-8c86-69d354496c7e',untertitel=False,
        sprecher='Käse-Sahne-Torte wie vom Konditor, nur ganz ohne Sahne. Lockerer Biskuit, dazwischen eine dicke Quarkcreme mit Mandarinen. Ein Stück hat nur 125 Kalorien.')]
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
    if x['rk']=='MilchschnitteBowl': r['schritte']=[s.replace('Glasform','Auflaufform') for s in r['schritte']]
    k,p,c,f=macros4(r); lab=r['portion']
    assert str(k) in x['sprecher'], (x['key'],k)
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,macros4); menge=x['menge'] or (f"{r['anzahl']} {'Scheiben' if 'Scheibe' in lab else 'Stücke'}")
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({menge}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
          f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ""))
    fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{x['frage']}")
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open('/home/claude/ws/reels1212/reels_1212.json','w'),ensure_ascii=False,indent=1)
with open('/home/claude/ws/reels1212/Reels-Samstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Sa {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel)\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open('/home/claude/ws/reels1212/Reels-Samstag-Texte.txt').read()[:3500])
