# -*- coding: utf-8 -*-
# Öffentliches Reel Sa 2.1.2027, 19:00 (Facebook + Instagram): Germknödel als Kuchen (rund 13–15 s, ein Muse-Rohvideo).
#   Aus dem Reel-Plan bis Di 5.1. (claude/reel-plan-2026-12-27-bis-01-05.md; Kev Sa 26.12.2026, 16:44 „Ja go“). Kev sieht das Reel vor dem Einplanen.
#   Variante des Reels „Germknödel mit Vanillesoße“ (Di 22.12., tools/reels07/reels_2212.json) nach der 10-Tage-Regel (11 Tage Abstand):
#   derselbe Hefeteig mit Pflaumenmus, Mohn und Vanillesoße, aber als Kuchen aus der Springform statt als gedämpfter Knödel.
#   Vergleichswert vorsichtig gerechnet (derselbe Kuchen mit 80 g Butter und 80 g Zucker im Teig, Mohnbutter, Puderzucker und Sahne-Vanillesoße: rund 320–340 kcal je Stück).
# Aufbau wie die Test-Reels (kurze Frage oben, Stimme, Untertitel), Ofen-Zeitraffer zuerst. Nährwerte über die gemeinsame Tabelle (NUT). WOERTER: 22–26 Wörter.
# Im Sprechertext kein „Erythrit“ und kein „Skyr“. Im Video nie einen Pinsel zeigen (Butter-Glanz nur als fertiges Bild).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
WOERTER={'GermknoedelKuchen':(22,26)}
R={}
R['GermknoedelKuchen']=dict(key='GermknoedelKuchen',titel='Germknödel als Kuchen',portion='pro Stück',anzahl=12,vs=330,menge='12 Stücke, Springform 26 cm',
  zutaten=[Z('400 g','Dinkelmehl','','dinkelmehl',400),Z('½ Würfel','frische Hefe (21 g)','','hefe',21),Z('600 ml','Milch (1,5 %)','','milch',600),Z('1 Stück','Ei','','ei',st=1),
           Z('60 g','Erythrit','','erythrit',60),Z('40 g','Butter','','butter',40),Z('200 g','Pflaumenmus','','pflaumenmus',200),Z('20 g','gemahlener Mohn','','mohn',20),
           Z('½ Päckchen','Vanillepudding-Pulver','','puddingpulver',18)],
  ex=['1 Prise Salz','1 EL Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Germknödel kennst du von der Skihütte: fluffiger Hefeteig, Pflaumenmus im Kern, obendrauf Mohn und warme Vanillesoße. Als Kuchen geht das viel einfacher, denn niemand muss Knödel formen und dämpfen: Der Teig kommt in die Springform, das Pflaumenmus in die Mitte, und der Ofen macht den Rest. Zum Anschneiden für alle: {k} kcal und {p} g Eiweiß pro Stück mit Vanillesoße statt 330 mit Butter, Zucker und Sahnesoße!',
  schritte=['200 ml Milch lauwarm erwärmen und die Hefe darin auflösen. Mit Mehl, Ei, zwei Dritteln der Süße, 30 g weicher Butter und Salz 5 Minuten zu einem glatten Teig kneten und zugedeckt 45 Minuten gehen lassen.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Hälfte des Teigs in eine Springform (26 cm) mit Backpapier drücken, das Pflaumenmus darauf verstreichen und dabei 2 cm Rand frei lassen. Die zweite Teighälfte rund ausrollen, als Deckel auflegen und den Rand andrücken.',
            'Die restliche Butter schmelzen, den Deckel damit bestreichen und den Kuchen 30 Minuten goldbraun backen. Mit Mohn und Puder-Erythrit bestreuen.',
            'Für die Soße 350 ml Milch aufkochen. Das Puddingpulver mit der restlichen Süße und 50 ml kalter Milch glatt rühren, einrühren und 1 Minute köcheln lassen. Warm zum Kuchen servieren.'],
  schluss='',hook='Germknödel als Kuchen? Ja, das geht 😍',frage='Germknödel: mit Vanillesoße oder mit Butter und Mohn?',igtags='#germknödel #hefekuchen #vanillesoße #hüttenzauber #fitmitkev',
  oben=['Lust auf Germknödel?','Als Kuchen, {k} kcal'],
  sprecher='Germknödel als Kuchen. Hefeteig in die Form, Pflaumenmus darauf, Teigdeckel drüber und goldbraun backen. Dazu Mohn und warme Vanillesoße. Ein Stück hat nur {k} Kalorien.')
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
    json.dump(out,open(T+'testreels/tr0201r_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'],'|',v['oben'])
