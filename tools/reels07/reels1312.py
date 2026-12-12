# -*- coding: utf-8 -*-
# Reels So 13.12.2026 (3. Advent) (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
R=[dict(key='BienenstichReel',date='2026-12-13T07:00:00',mod='g112',rk='Bienenstich',titel='Bienenstich in leicht',menge='12 Stücke, Springform 26 cm',
        hook='Bienenstich wie vom Bäcker, nur ohne Hefe 😍',frage='Bienenstich: mit Pudding- oder mit Sahnecreme?',
        tags='#bienenstich #kuchen #bäcker #backen #fitmitkev',igtags='#bienenstich #kuchen #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='40c6509b-0e83-4399-8cac-5f343c2630e7',voice_job='624b44e5-1d57-4b0e-b4a9-6cca6cce17ff',untertitel=False,
        sprecher='Bienenstich wie vom Bäcker, nur ohne Hefe und ohne Buttercreme. Unten Skyr-Teig, in der Mitte Puddingcreme, obendrauf goldene Mandeln. Ein Stück hat nur 175 Kalorien.'),
   dict(key='TiramisuKuchenReel',date='2026-12-13T14:00:00',mod='g90',rk='TiramisuSkyrKuchen',titel='Tiramisu-Skyr-Kuchen',menge='8 Stücke, Springform 20 cm',
        hook='Tiramisu als Kuchen, ganz ohne Mascarpone 🤤',frage='Tiramisu: lieber als Kuchen oder klassisch aus der Form?',
        tags='#tiramisu #skyrkuchen #käsekuchen #backen #fitmitkev',igtags='#tiramisu #skyrkuchen #käsekuchen #kalorienarm #rezeptideen #fitmitkev',
        video_job='b8672eea-2856-4071-8315-c441bdc41596',voice_job='5d706524-f470-45ce-a547-556e5c8c5598',untertitel=False,
        sprecher='Tiramisu als Kuchen aus der Form. Unten Löffelbiskuits mit Espresso, darauf eine cremige Vanille-Skyr-Schicht und dick Kakao. Ganz ohne Mascarpone. Ein Stück hat nur 135 Kalorien.'),
   dict(key='SpekSkyrReel',date='2026-12-13T19:00:00',mod='g93',rk='SpekSkyr',titel='Skyr-Kuchen mit Spekulatius',menge='8 Stücke, Springform 20 cm',
        hook='Mein beliebtester Kuchen: Skyr-Kuchen mit Spekulatius 😍',frage='Spekulatius: im Kuchen oder lieber pur zum Kaffee?',
        tags='#spekulatius #skyrkuchen #käsekuchen #backen #fitmitkev',igtags='#spekulatius #skyrkuchen #käsekuchen #kalorienarm #rezeptideen #fitmitkev',
        video_job='7edf92a6-e2e5-4c65-ad5a-09ece9649413',voice_job='58c196ab-95dd-41cc-88f4-1cb30615619d',untertitel=False,
        sprecher='Mein beliebtester Kuchen: Skyr-Kuchen mit Spekulatius-Boden und Zimt. Nur fünf Zutaten, zehn Minuten Arbeit, den Rest macht der Ofen. Ein Stück hat nur 130 Kalorien.')]
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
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
json.dump(out,open('/home/claude/ws/reels1312/reels_1312.json','w'),ensure_ascii=False,indent=1)
with open('/home/claude/ws/reels1312/Reels-Sonntag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== So {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel)\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open('/home/claude/ws/reels1312/Reels-Sonntag-Texte.txt').read()[:3500])
