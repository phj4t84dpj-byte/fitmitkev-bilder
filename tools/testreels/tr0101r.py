# -*- coding: utf-8 -*-
# Öffentliches Reel Fr 1.1.2027, 16:50 (Facebook + Instagram): Mandarinen-Quarkauflauf in leicht (rund 13–15 s, ein Muse-Rohvideo).
#   Aus dem Reel-Plan bis Di 5.1. (claude/reel-plan-2026-12-27-bis-01-05.md; Kev Sa 26.12.2026, 16:44 „Ja go“). Kev sieht das Reel vor dem Einplanen.
#   Grundrezept wie „Omas Quarkauflauf mit Kirschen“ (Reel Mo 21.12., tools/reels07/reels_2112.json), hier mit Mandarinen statt Kirschen:
#   eine Variante nach der 10-Tage-Regel (11 Tage Abstand). Vergleichswert vorsichtig gerechnet (Auflauf mit Quark 20 %, Butter und Zucker: rund 470–520 kcal).
# Aufbau wie die Test-Reels (kurze Frage oben, Stimme, Untertitel), Ofen-Zeitraffer zuerst. Nährwerte über die gemeinsame Tabelle (NUT). WOERTER: 22–26 Wörter.
# „wie früher“ steht nur zusammen mit „nur in leicht“; im Sprechertext kein „Erythrit“ (die Stimme sagt „Süße“) – hier kommt die Süße im Sprechertext gar nicht vor.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
WOERTER={'MandarinenQuarkauflauf':(22,26)}
R={}
R['MandarinenQuarkauflauf']=dict(key='MandarinenQuarkauflauf',titel='Mandarinen-Quarkauflauf in leicht',portion='pro Portion',anzahl=4,vs=480,menge='4 Portionen, Auflaufform 20 × 30 cm',
  zutaten=[Z('500 g','Magerquark','','quark',500),Z('3 Stück','Eier','','ei',st=3),Z('60 g','Weichweizengrieß','','griess',60),
           Z('1 Päckchen','Vanillepudding-Pulver','','puddingpulver',37),Z('60 g','Erythrit','','erythrit',60),
           Z('350 g','Mandarinen (2 kleine Dosen, abgetropft)','','mandarinen',350),Z('100 ml','Milch (1,5 %)','','milch',100),Z('1 TL','Öl (für die Form)','','oel',5)],
  ex=['1 TL Backpulver','1 TL Zitronenabrieb','1 Prise Salz','1 TL Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Quarkauflauf mit Mandarinen, so wie er früher mittags auf den Tisch kam, nur in leicht: außen goldbraun, innen cremig wie Käsekuchen, dazwischen saftige Mandarinen. Alles verrühren, in die Form füllen und ab in den Ofen. Ohne Butter und ohne Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 480 für den Auflauf mit Butter und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) dünn mit dem Öl ausstreichen.',
            'Die Eier trennen. Quark, Eigelb, Grieß, Puddingpulver, Süße, Milch, Backpulver und Zitronenabrieb glatt verrühren.',
            'Das Eiweiß mit 1 Prise Salz steif schlagen und locker unterheben. Die Masse in die Form füllen und die Mandarinen darauf verteilen.',
            'Etwa 40 Minuten backen, bis die Oberfläche goldbraun ist. Kurz ruhen lassen, mit Puder-Erythrit bestäuben und warm oder kalt servieren.'],
  schluss='',hook='Mandarinen-Quarkauflauf in leicht 🍊',frage='Mit Mandarinen oder mit Kirschen?',igtags='#quarkauflauf #mandarinen #klassiker #fitmitkev',
  oben=['Lust auf Quarkauflauf?','Mit Mandarinen, {k} kcal'],
  sprecher='Quarkauflauf mit Mandarinen wie früher, nur in leicht. Quark, Eigelb, Grieß und Puddingpulver verrühren, Mandarinen darauf und goldbraun backen. Eine Portion hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p); oben=[z.format(k=k) for z in r['oben']]
    lo,hi=WOERTER[key]; assert '!' not in sp and lo<=len(sp.split())<=hi, (key,len(sp.split()))
    assert 'skyr' not in sp.lower() and 'erythrit' not in sp.lower(), key
    assert ('wie früher' not in sp.lower()) or ('in leicht' in sp.lower()), key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','kommentiere','konditor','im glas','wie früher','wie bei oma','höflich','weihnacht','advent'): assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(r'\b'+w+r'\b',low), (key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k and k<=500, key
    assert all(len(z)<=24 for z in oben), (key,oben)
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'],oben=oben)
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr0101r_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'],'|',v['oben'])
