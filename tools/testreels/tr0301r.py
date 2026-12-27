# -*- coding: utf-8 -*-
# Zwei öffentliche Reels So 3.1.2027 (Facebook + Instagram), je ein Muse-Rohvideo: 16:50 Bienenstich ohne Hefe · 19:00 Pizza-Baguettes.
#   Aus dem Reel-Plan bis Di 5.1. (claude/reel-plan-2026-12-27-bis-01-05.md; Kev Sa 26.12.2026, 16:44 „Ja go“). Kev sieht beide vor dem Einplanen.
#   16:50: statt „Reife Bananen? Ab in den Kuchen“ (frühestens Mo 11.1., Varianten-Regel). Bienenstich = Klassiker aus der Kindheit in neuer Form (auf Facebook die stärkste Gruppe), 14-Tage-Prüfung So 27.12.: nirgends gelaufen.
#   19:00: „Baguette übrig?“ (Idee 7 aus Kevs 7-Tage-Analyse). Pizza-Baguettes liefen in den letzten 14 Tagen nicht.
#   Vergleichswerte vorsichtig: Bienenstich vom Bäcker (rund 130 g, Hefeteig mit Butter und Zucker, Sahnecreme) 380 · Pizza-Baguette mit 15 g Kräuterbutter, 30 g Salami und 40 g Gouda je Stück 520.
# Aufbau wie die Test-Reels (zwei kurze Zeilen oben, Stimme, Untertitel). Im Sprechertext kein „Erythrit“ und kein „Skyr“. Nie einen Pinsel oder ein Messer zeigen.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'passiert':(30,1.5,5,0.3),'baguette':(260,8.5,54,1.5)}.items(): NUT.setdefault(k,v)
WOERTER={'Bienenstich':(22,26),'PizzaBaguettes':(22,26)}
R={}
R['Bienenstich']=dict(key='Bienenstich',titel='Bienenstich ohne Hefe',portion='pro Stück',anzahl=12,vs=380,menge='12 Stücke, Backform 20 × 30 cm',
  zutaten=[Z('200 g','Dinkelmehl','','dinkelmehl',200),Z('150 g','Magerquark','','quark',150),Z('1 Stück','Ei','','ei',st=1),Z('3 EL','Öl','','oel',30),Z('60 g','Mandelblättchen','','mandelblaettchen',60),
           Z('20 g','Butter','','butter',20),Z('1 EL','Honig','','honig',20),Z('400 ml','Milch (1,5 %)','','milch',400),Z('1 Päckchen','Vanillepudding-Pulver','','puddingpulver',37),
           Z('250 g','Skyr','','skyr',250),Z('80 g','Erythrit','','erythrit',80)],
  ex=['1 Päckchen Backpulver','1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Bienenstich gehört für viele zum Sonntagskaffee, aber der Hefeteig schreckt ab. Hier ersetzt ihn ein schneller Quark-Teig: Er muss nicht gehen und bleibt trotzdem saftig. Oben knuspern Mandeln mit Honig, in der Mitte steckt eine Vanillecreme aus Pudding und Skyr statt Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 380 für den Bienenstich vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Backform (20 × 30 cm) mit Backpapier auslegen.',
            'Für die Creme 350 ml Milch aufkochen. Das Puddingpulver mit der Hälfte der Süße und 50 ml kalter Milch glatt rühren, einrühren und 1 Minute köcheln lassen. Abkühlen lassen und den Skyr unterrühren.',
            'Quark, Ei, Öl, restliche Süße, Vanille und Salz verrühren. Mehl und Backpulver unterkneten und den Teig in die Form drücken.',
            'Butter und Honig schmelzen, die Mandelblättchen unterrühren und auf dem Teig verteilen. 20–25 Minuten goldbraun backen und ganz abkühlen lassen.',
            'Den Kuchen waagerecht durchschneiden, die Creme daraufstreichen, den Mandeldeckel auflegen und den Kuchen 1 Stunde kalt stellen.'],
  schluss='',hook='Bienenstich ohne Hefe 🐝 und trotzdem saftig:',frage='Bienenstich: mit Vanillecreme oder lieber ohne Füllung?',igtags='#bienenstich #ohnehefe #blechkuchen #sonntagskaffee #fitmitkev',
  oben=['Bienenstich ohne Hefe?','{k} statt 380 kcal!'],
  sprecher='Bienenstich ohne Hefe. Quark-Teig in die Form, Mandeln mit Honig darauf, goldbraun backen, durchschneiden und mit Vanillecreme füllen. Ein Stück hat nur {k} Kalorien.')
R['PizzaBaguettes']=dict(key='PizzaBaguettes',titel='Pizza-Baguettes',portion='pro Stück',anzahl=4,vs=520,menge='4 Stück',
  zutaten=[Z('1 Stück','Baguette vom Vortag (250 g)','','baguette',250),Z('150 g','passierte Tomaten','','passiert',150),Z('100 g','magerer Kochschinken','','kochschinken',100),
           Z('1 Stück','rote Paprika','','paprika_st',st=1),Z('100 g','Champignons','','champignons',100),Z('120 g','geriebener Käse light','','reibekaese',120)],
  ex=['1 TL Oregano','Salz, Pfeffer','ein paar Blätter Basilikum'],exnut=[],
  intro='Vom Raclette oder Fondue ist noch Baguette übrig, und es wird langsam hart? Genau richtig für Pizza-Baguettes: Das Brot wird im Ofen wieder knusprig, die Tomatensoße macht es innen saftig, obendrauf blubbert der Käse. Ein schnelles Abendessen aus Resten, das auch Kindern schmeckt: {k} kcal und {p} g Eiweiß pro Stück statt 520 mit Kräuterbutter, Salami und Gouda!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Das Baguette halbieren und die Hälften längs aufschneiden, sodass 4 Stücke entstehen.',
            'Die passierten Tomaten mit Oregano, Salz und Pfeffer verrühren und auf die Schnittflächen streichen. Schinken, Paprika und Champignons klein schneiden und darauf verteilen.',
            'Mit dem Käse bestreuen und 12–15 Minuten überbacken, bis er geschmolzen und goldbraun ist. Mit Basilikum bestreuen.'],
  schluss='',hook='Baguette übrig? Mach Pizza-Baguettes daraus 🍕',frage='Pizza-Baguette: mit Schinken oder mit Salami?',igtags='#pizzabaguette #resteverwertung #abendessen #schnellerezepte #fitmitkev',
  oben=['Baguette übrig?','Mach Pizza daraus!'],
  sprecher='Baguette übrig? Mach Pizza-Baguettes daraus. Längs halbieren, Tomatensoße darauf, Schinken, Paprika und Käse, dann überbacken, bis alles blubbert. Ein Stück hat nur {k} Kalorien.')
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
    json.dump(out,open(T+'testreels/tr0301r_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'],'|',v['oben'])
