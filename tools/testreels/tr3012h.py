# -*- coding: utf-8 -*-
# Öffentliches Reel Mi 30.12.2026, 19:00 (Facebook + Instagram): Mini-Schinken-Käse-Hörnchen aus Quark-Teig für das Silvester-Buffet (rund 13–15 s, ein Muse-Rohvideo).
#   Aus dem Reel-Plan bis Di 5.1. (claude/reel-plan-2026-12-27-bis-01-05.md; Kev Sa 26.12.2026, 16:44 „Ja go“). Kev sieht das Reel vor dem Einplanen.
#   Rezept wie das Bild vom 14.11. (tools/g92, „Hoernchen“), hier als 16 kleine Stücke fürs Buffet, Kochschinken statt Putenschinken, Magerquark statt Skyr
#   (die Stimme spricht „Skyr“ schlecht aus). In den letzten 14 Tagen lief das Gericht nicht (Bild zuletzt 14.11.; Pizza-Schnecken 25.12. sind ein anderes Rezept).
# Aufbau wie die Test-Reels (kurze Frage oben, Stimme, Untertitel), Ofen-Zeitraffer zuerst. Nährwerte über die gemeinsame Tabelle (NUT). WOERTER: 22–26 Wörter.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
WOERTER={'MiniHoernchen':(22,26)}
R={}
R['MiniHoernchen']=dict(key='MiniHoernchen',titel='Mini-Schinken-Käse-Hörnchen aus Quark-Teig',portion='pro Stück',anzahl=16,vs=190,menge='16 kleine Hörnchen',
  zutaten=[Z('300 g','Dinkelmehl','','dinkelmehl',300),Z('300 g','Magerquark','','quark',300),Z('2 TL','Backpulver','','backpulver',0),
           Z('20 g','Butter (weich)','','butter',20),Z('120 g','Kochschinken (8 Scheiben)','','kochschinken',120),
           Z('80 g','Käse light in Scheiben','','kaesescheiben',80),Z('1 Stück','Ei (zum Bestreichen)','','ei',st=1)],
  ex=['1 TL Salz'],exnut=[],
  intro='Auf dem Silvester-Buffet sind sie als Erstes weg: kleine Schinken-Käse-Hörnchen aus Quark-Teig, ganz ohne Hefe und ohne Blätterteig. Teig verkneten, ausrollen, aufrollen und goldbraun backen. Sie schmecken warm und kalt: {k} kcal und {p} g Eiweiß pro Hörnchen statt 190 für ein Mini-Croissant mit Schinken und Käse!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Mehl, Quark, weiche Butter, Backpulver und 1 TL Salz zu einem glatten Teig kneten.',
            'Den Teig halbieren und jede Hälfte auf wenig Mehl zu einem Kreis (ca. 28 cm) ausrollen. Jeden Kreis wie eine Pizza in 8 Dreiecke schneiden.',
            'Schinken und Käse in 16 Stücke teilen. Jedes Dreieck an der breiten Seite mit Schinken und Käse belegen, zur Spitze hin aufrollen und leicht zum Hörnchen biegen.',
            'Auf das Blech legen, mit verquirltem Ei bestreichen und 15–18 Minuten goldbraun backen.'],
  schluss='',hook='Auf dem Silvester-Buffet zuerst weg: Mini-Hörnchen mit Schinken und Käse 🥐',frage='Hörnchen: mit Schinken oder mit Salami?',igtags='#hörnchen #silvester #fingerfood #fitmitkev',
  oben=['Silvester-Buffet?','Die sind zuerst weg!'],
  sprecher='Schinken-Käse-Hörnchen fürs Silvester-Buffet, ohne Hefe und ohne Blätterteig. Teig ausrollen, in Dreiecke schneiden, mit Schinken und Käse aufrollen, goldbraun backen. Ein Hörnchen hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    lo,hi=WOERTER[key]; assert '!' not in sp and lo<=len(sp.split())<=hi, (key,len(sp.split()))
    assert 'skyr' not in sp.lower() and 'erythrit' not in sp.lower(), key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','im glas','wie früher','höflich','gta','weihnachtsmarkt','advent'): assert w not in low,(key,w)
    assert not re.search(r'\busa\b',low), key
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k and k<=500, key
    assert all(len(z)<=24 for z in r['oben']), key
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'],oben=r['oben'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr3012h_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
