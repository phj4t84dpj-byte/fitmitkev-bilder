# -*- coding: utf-8 -*-
# Test-Reels So 27.12.2026 (T111–T120, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene Gerichte.
# Neu seit Kevs Go vom 23.12., 17:45: jedes Gericht läuft nur EINMAL (keine zweite Fassung), 10 Test-Reels am Tag, 5 morgens und 5 abends.
# Aufbau wie am 25./26.12.: kurze Frage oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'blumenkohl':(25,2,3,0.3)}.items(): NUT.setdefault(k,v)
R={}
R['BrotChips']=dict(key='BrotChips',titel='Brot-Chips aus dem Ofen mit Kräuter-Dip',portion='pro Portion',anzahl=4,vs=400,menge='4 Portionen',
  zutaten=[Z('200 g','Brot oder Baguette vom Vortag','','brot',200),Z('1 EL','Olivenöl','','oel',12),Z('200 g','Skyr','','skyr',200),Z('50 g','Frischkäse light','','frischkaese',50)],
  ex=['1 Knoblauchzehe','1 TL Paprikapulver','½ TL Salz','½ Bund Schnittlauch'],exnut=[],
  intro='Das Brot von vorgestern ist hart, aber zum Wegwerfen viel zu schade? Hauchdünn geschnitten und mit etwas Öl und Paprika gebacken wird es zu knusprigen Chips. Dazu ein Kräuter-Dip aus Skyr, und der Snack für den Silvesterabend steht: {k} kcal und {p} g Eiweiß pro Portion mit Dip statt 400 für Kartoffelchips mit Sour-Cream-Dip!',
  schritte=['Den Ofen auf 180 °C Umluft vorheizen. Das Brot mit einem scharfen Brotmesser in sehr dünne Scheiben schneiden: je dünner, desto knuspriger.',
            'Das Öl mit gepresstem Knoblauch, Paprikapulver und Salz verrühren. Die Scheiben nebeneinander auf ein Blech mit Backpapier legen und dünn damit bepinseln.',
            '8–10 Minuten backen, bis die Ränder goldbraun sind. Zum Schluss gut aufpassen, sie werden schnell dunkel. Auf dem Blech abkühlen lassen, dabei werden sie richtig hart.',
            'Skyr, Frischkäse und Schnittlauch verrühren, mit Salz und Pfeffer würzen und zu den Chips servieren.'],
  schluss='',hook='Brot zu hart? Mach Chips daraus 😍',frage='Was machst du mit altem Brot?',igtags='#brotchips #altesbrot #resteverwertung #silvestersnack #fitmitkev',
  sprecher='Brot zu hart? Mach Chips draus. Hauchdünn schneiden, mit Öl und Paprika bepinseln, im Ofen knusprig backen. Dazu Kräuter-Dip. Eine Portion hat nur {k} Kalorien.')
R['Apfelringe']=dict(key='Apfelringe',titel='Apfelringe im Pfannkuchenteig',portion='pro Ring',anzahl=12,vs=140,menge='12 Ringe',
  zutaten=[Z('3 Stück','Äpfel (säuerlich)','','apfel',st=3),Z('100 g','Dinkelmehl','','dinkelmehl',100),Z('150 ml','Milch (1,5 %)','','milch',150),Z('2 Stück','Eier','','ei',st=2),Z('10 g','Butter','','butter',10),Z('20 g','Erythrit','','erythrit',20)],
  ex=['1 TL Zimt','1 Prise Salz'],exnut=[],
  intro='Apfelringe im Teig gab es auf jeder Kirmes und bei Oma am Sonntagnachmittag. Die Äpfel dürfen dafür ruhig schon etwas schrumpelig sein: in Ringe schneiden, durch einen Pfannkuchenteig ziehen und in wenig Butter goldbraun backen. Mit Zimt bestreut schmecken sie warm am besten: {k} kcal und {p} g Eiweiß pro Ring statt 140 für einen Apfelring aus der Fritteuse!',
  schritte=['Mehl, Milch, Eier und Salz zu einem glatten, dickflüssigen Teig verrühren und 10 Minuten quellen lassen.',
            'Die Äpfel schälen, das Kerngehäuse ausstechen und jeden Apfel in 4 dicke Ringe schneiden.',
            'Etwas Butter in einer beschichteten Pfanne schmelzen. Die Ringe mit einer Gabel durch den Teig ziehen und bei mittlerer Hitze von jeder Seite 2–3 Minuten goldbraun backen.',
            'Erythrit und Zimt mischen und über die warmen Apfelringe streuen.'],
  schluss='',hook='Äpfel übrig? Ab in den Teig damit 🍎',frage='Apfelringe: mit Zimt oder mit Vanillesoße?',igtags='#apfelringe #apfelküchle #omasrezepte #äpfel #fitmitkev',
  sprecher='Äpfel übrig? Ab in den Teig. In dicke Ringe schneiden, durch Pfannkuchenteig ziehen, in wenig Butter goldbraun backen. Zimt drüber. Ein Ring hat nur {k} Kalorien.')
R['QuetschKartoffeln']=dict(key='QuetschKartoffeln',titel='Quetschkartoffeln mit Käse aus dem Ofen',portion='pro Portion',anzahl=4,vs=450,menge='4 Portionen',
  zutaten=[Z('800 g','Kleine gekochte Kartoffeln (vom Vortag)','','kartoffeln',800),Z('1 EL','Olivenöl','','oel',12),Z('60 g','Reibekäse light','','reibekaese',60),Z('250 g','Magerquark','','quark',250)],
  ex=['1 Knoblauchzehe','2 EL gehackte Kräuter (Petersilie, Schnittlauch)','2 EL Milch','Salz, Pfeffer'],exnut=[[14,1,1.5,0.5]],
  intro='Vom Festessen sind Kartoffeln übrig? Dann drück sie einfach platt: Mit dem Boden eines Glases werden aus gekochten Kartoffeln flache Taler, die im Ofen rundherum knusprig werden. Kräuteröl und etwas Käse darüber, dazu ein kühler Kräuterquark: {k} kcal und {p} g Eiweiß pro Portion statt 450 für Bratkartoffeln mit Speck!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen. Die gekochten Kartoffeln mit Schale auf ein Blech mit Backpapier setzen und mit dem Boden eines Glases flach drücken.',
            'Das Öl mit gepresstem Knoblauch, der Hälfte der Kräuter, Salz und Pfeffer verrühren und die Kartoffeln damit bepinseln. Den Käse darüberstreuen.',
            '20–25 Minuten backen, bis der Käse geschmolzen ist und die Ränder knusprig und goldbraun sind.',
            'Den Quark mit Milch und den restlichen Kräutern glatt rühren, mit Salz und Pfeffer würzen und dazu servieren.'],
  schluss='',hook='Kartoffeln übrig? Einfach platt drücken 🥔',frage='Kartoffeln vom Vortag: braten oder platt drücken?',igtags='#quetschkartoffeln #kartoffeln #resteessen #ofengericht #fitmitkev',
  sprecher='Kartoffeln übrig? Einfach platt drücken. Kräuteröl drauf, Käse drüber, im Ofen knusprig backen. Dazu ein Klecks Kräuterquark. Eine Portion hat nur {k} Kalorien.')
R['BlumenkohlWings']=dict(key='BlumenkohlWings',titel='Blumenkohl-Wings aus dem Ofen',portion='pro Portion',anzahl=4,vs=450,menge='4 Portionen',
  zutaten=[Z('1 Stück','Blumenkohl (ca. 800 g Röschen)','','blumenkohl',800),Z('80 g','Dinkelmehl','','dinkelmehl',80),Z('120 ml','Milch (1,5 %)','','milch',120),Z('60 g','Ketchup','','ketchup',60),Z('1 EL','Honig','','honig',15),Z('1 EL','Sojasoße','','sojasauce',15),Z('200 g','Skyr','','skyr',200)],
  ex=['2 TL Paprikapulver (geräuchert)','1 TL Knoblauchpulver','½ Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Blumenkohl kennst du gekocht mit heller Soße? Dann probier ihn mal so: in Röschen geteilt, in einem würzigen Teig gewendet und im Ofen gebacken, bis er außen knusprig ist. Zum Schluss kommt eine klebrige Honig-Glasur darüber, dazu ein kühler Schnittlauch-Dip. Ein Snack für Silvester, bei dem keiner an Gemüse denkt: {k} kcal und {p} g Eiweiß pro Portion statt 450 für Chicken Wings mit Dip!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Mehl, Milch, Paprikapulver, Knoblauchpulver, Salz und Pfeffer zu einem dickflüssigen Teig verrühren.',
            'Den Blumenkohl in mundgerechte Röschen teilen, im Teig wenden und mit Abstand auf ein Blech mit Backpapier setzen. 20 Minuten backen.',
            'Ketchup, Honig und Sojasoße verrühren, die Röschen damit bepinseln und weitere 10 Minuten backen, bis die Glasur klebrig ist.',
            'Den Skyr mit Schnittlauch, Salz und Pfeffer verrühren und als Dip dazu servieren.'],
  schluss='',hook='Blumenkohl langweilig? Mach Wings daraus 😍',frage='Blumenkohl: als Wings oder klassisch mit Soße?',igtags='#blumenkohlwings #blumenkohl #silvestersnack #vegetarisch #fitmitkev',
  sprecher='Blumenkohl langweilig? Mach Wings draus. Röschen im Würzteig wenden, im Ofen knusprig backen, mit Honig-Glasur bepinseln. Dazu Schnittlauch-Dip. Eine Portion hat nur {k} Kalorien.')
R['RotkohlFlammkuchen']=dict(key='RotkohlFlammkuchen',titel='Rotkohl-Flammkuchen mit Feta',portion='pro Flammkuchen',anzahl=2,vs=680,menge='2 Flammkuchen',
  zutaten=[Z('2 Stück','Weizen-Tortillas (à 60 g)','','tortilla',120),Z('100 g','Schmand light','','schmand_light',100),Z('200 g','Rotkohl (vom Vortag, abgetropft)','','rotkohl',200),Z('60 g','Feta light','','feta',60),Z('1 Stück','Rote Zwiebel','','zwiebel',st=1),Z('1 TL','Honig','','honig',7)],
  ex=['1 TL Thymian','Salz, Pfeffer'],exnut=[],
  intro='Vom Festessen ist noch Rotkohl da, aber Braten mag keiner mehr sehen? Dann kommt er auf den Flammkuchen: Schmand auf einen Wrap streichen, Rotkohl, Zwiebelringe und Feta darauf, und nach zehn Minuten im Ofen ist der Boden knusprig. Süß, salzig und cremig zugleich: {k} kcal und {p} g Eiweiß pro Flammkuchen statt 680 für einen Flammkuchen mit Speck!',
  schritte=['Den Ofen mit einem Blech auf 220 °C Ober-/Unterhitze vorheizen. Den Rotkohl gut abtropfen lassen, die Zwiebel in feine Ringe schneiden.',
            'Die Tortillas auf Backpapier legen und mit Schmand bestreichen, dabei einen kleinen Rand lassen. Mit Salz und Pfeffer würzen.',
            'Rotkohl und Zwiebelringe darauf verteilen, den Feta darüberbröseln und mit Thymian bestreuen.',
            'Mit dem Backpapier auf das heiße Blech ziehen und 8–10 Minuten backen, bis der Rand knusprig ist. Mit dem Honig beträufeln.'],
  schluss='',hook='Rotkohl übrig? Ab auf den Flammkuchen 😍',frage='Rotkohl am nächsten Tag: aufwärmen oder Flammkuchen?',igtags='#flammkuchen #rotkohl #resteessen #feta #fitmitkev',
  sprecher='Rotkohl übrig? Ab auf den Flammkuchen. Schmand auf einen Wrap, Rotkohl, Zwiebeln und Feta drauf, zehn Minuten in den Ofen. Ein Flammkuchen hat nur {k} Kalorien.')
R['RaclettePizza']=dict(key='RaclettePizza',titel='Mini-Pizza aus dem Raclette-Pfännchen',portion='pro Pfännchen',anzahl=8,vs=250,menge='8 Pfännchen',
  zutaten=[Z('150 g','Dinkelmehl','','dinkelmehl',150),Z('150 g','Skyr','','skyr',150),Z('120 g','Passierte Tomaten','','tomaten',120),Z('80 g','Kochschinken','','kochschinken',80),Z('120 g','Reibekäse light','','reibekaese',120),Z('1 TL','Öl für die Pfännchen','','oel',4)],
  ex=['1 TL Backpulver','1 TL Oregano','Salz'],exnut=[],
  intro='Nach dem dritten Pfännchen mit Käse und Kartoffeln will am Tisch jeder mal etwas anderes. Dann kommt Pizza ins Pfännchen: Ein schneller Teig aus Mehl und Skyr, ganz ohne Hefe und Wartezeit, wird dünn platt gedrückt, mit Tomate, Schinken und Käse belegt und unter dem Grill goldbraun. Die Idee für Silvester: {k} kcal und {p} g Eiweiß pro Pfännchen statt 250 für ein Pfännchen mit Raclettekäse und Speck!',
  schritte=['Mehl, Skyr, Backpulver und eine Prise Salz zu einem glatten Teig verrühren und verkneten. In 8 Kugeln teilen.',
            'Jede Kugel auf einem bemehlten Brett sehr dünn platt drücken, zum Beispiel mit dem Boden eines Glases, und in ein dünn geöltes Pfännchen legen.',
            'Mit passierten Tomaten bestreichen, mit Oregano und Salz würzen und mit Schinkenwürfeln und Käse belegen.',
            '8–10 Minuten unter den Raclette-Grill schieben, bis der Käse goldbraun ist und der Teig durchgebacken ist.'],
  schluss='',hook='Raclette mal anders: Pizza aus dem Pfännchen 🍕',frage='Raclette: klassisch mit Kartoffeln oder mal mit Pizza?',igtags='#raclette #silvester #minipizza #racletteideen #fitmitkev',
  sprecher='Raclette mal anders? Pizza ins Pfännchen. Skyr-Teig platt drücken, Tomate, Schinken und Käse drauf, ab unter den Grill. Ein Pfännchen hat nur {k} Kalorien.')
R['GefuellteEier']=dict(key='GefuellteEier',titel='Gefüllte Eier ohne Mayo',portion='pro Hälfte',anzahl=12,vs=110,menge='12 Hälften',
  zutaten=[Z('6 Stück','Eier (Größe M)','','ei',st=6),Z('80 g','Frischkäse light','','frischkaese',80),Z('50 g','Skyr','','skyr',50),Z('1 TL','Senf (mittelscharf)','','senf',5)],
  ex=['½ Bund Schnittlauch','Paprikapulver','Salz, Pfeffer'],exnut=[],
  intro='Gefüllte Eier standen in den Siebzigern und Achtzigern auf jedem Partybuffet, gleich neben dem Käseigel. Für Silvester hole ich sie zurück: Das Eigelb wird mit Frischkäse, Skyr und Senf zu einer lockeren Creme und kommt mit dem Spritzbeutel zurück in die Hälften. Ganz ohne Mayonnaise: {k} kcal und {p} g Eiweiß pro Hälfte statt 110 mit Mayo-Füllung!',
  schritte=['Die Eier 10 Minuten hart kochen, abschrecken, pellen und längs halbieren.',
            'Die Eigelbe herauslösen und mit einer Gabel fein zerdrücken. Mit Frischkäse, Skyr und Senf glatt rühren und mit Salz und Pfeffer würzen.',
            'Die Creme in einen Spritzbeutel mit Sterntülle füllen und in die Eihälften spritzen. Ohne Spritzbeutel geht es auch mit zwei Teelöffeln.',
            'Mit Paprikapulver bestäuben und mit Schnittlauch bestreuen. Bis zum Servieren kalt stellen.'],
  schluss='',hook='Gefüllte Eier für das Silvester-Buffet, ganz ohne Mayo 🥚',frage='Was darf auf eurem Silvester-Buffet nicht fehlen?',igtags='#gefüllteeier #silvester #partybuffet #fingerfood #fitmitkev',
  sprecher='Snack für Silvester? Gefüllte Eier. Eigelb mit Frischkäse und Senf cremig rühren, in die Hälften spritzen. Paprika und Schnittlauch drauf. Eine Hälfte hat nur {k} Kalorien.')
R['BlechFrikadellen']=dict(key='BlechFrikadellen',titel='Party-Frikadellen vom Blech',portion='pro Stück',anzahl=16,vs=150,menge='16 Stück',
  zutaten=[Z('500 g','Rinderhack (5 % Fett)','','hack',500),Z('250 g','Magerquark','','quark',250),Z('60 g','Zarte Haferflocken','','haferflocken',60),Z('1 Stück','Ei','','ei',st=1),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('1 EL','Senf (mittelscharf)','','senf',15)],
  ex=['2 TL Paprikapulver','1 TL Salz','Pfeffer','½ Bund Petersilie'],exnut=[],
  intro='Für das Silvester-Buffet stehst du nicht eine Stunde am Herd und wendest Frikadellen: Alle 16 kommen auf einmal aufs Blech und werden im Ofen rundherum braun, ganz ohne Fettspritzer. Magerquark macht sie saftig, Haferflocken ersetzen das Brötchen. Warm und kalt gut: {k} kcal und {p} g Eiweiß pro Stück statt 150 für eine Frikadelle aus der Pfanne!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen. Die Zwiebel sehr fein würfeln, die Petersilie hacken.',
            'Hack, Quark, Haferflocken, Ei, Zwiebel, Senf, die Hälfte der Petersilie und die Gewürze in einer Schüssel gründlich verrühren und 10 Minuten quellen lassen.',
            'Mit einem Eisportionierer oder zwei Löffeln 16 Kugeln auf ein Blech mit Backpapier setzen und leicht flach drücken.',
            '20–25 Minuten backen, bis sie rundherum gebräunt sind. Mit der restlichen Petersilie bestreuen und mit Senf servieren.'],
  schluss='',hook='Frikadellen für alle? Ab aufs Blech 😋',frage='Frikadellen: warm aus dem Ofen oder kalt mit Senf?',igtags='#frikadellen #silvester #partyrezepte #buffet #fitmitkev',
  sprecher='Frikadellen für alle? Ab aufs Blech. Hack, Quark und Haferflocken verrühren, Kugeln aufs Blech setzen, im Ofen braun backen. Eine Frikadelle hat nur {k} Kalorien.')
R['MandarinenQuark']=dict(key='MandarinenQuark',titel='Mandarinen-Quarkspeise ohne Sahne',portion='pro Portion',anzahl=4,vs=280,menge='4 Portionen',
  zutaten=[Z('500 g','Magerquark','','quark',500),Z('1 Dose','Mandarinen (175 g abgetropft)','','mandarinen',175),Z('30 g','Erythrit','','erythrit',30),Z('100 ml','Mineralwasser mit viel Kohlensäure','','wasser',100)],
  ex=['1 TL Vanilleextrakt','1 Spritzer Zitronensaft'],exnut=[],
  intro='Diese Quarkspeise stand bei Oma nach dem Sonntagsessen in der großen Schüssel auf dem Tisch. Ihr Trick war keine Sahne, sondern ein Schuss Sprudelwasser: Die Kohlensäure macht den Magerquark beim Aufschlagen so locker und cremig, dass niemand die Sahne vermisst. Mandarinen unterheben, fertig: {k} kcal und {p} g Eiweiß pro Portion statt 280 für Quarkspeise mit Sahne und Zucker!',
  schritte=['Den Quark mit Erythrit, Vanilleextrakt und Zitronensaft in eine Schüssel geben.',
            'Das Mineralwasser dazugießen und alles 2 Minuten mit dem Schneebesen kräftig aufschlagen, bis der Quark locker und cremig ist.',
            'Die Mandarinen gut abtropfen lassen. Ein paar zum Verzieren beiseitelegen, den Rest vorsichtig unterheben.',
            'In eine Schüssel füllen, mit den restlichen Mandarinen belegen und bis zum Servieren kalt stellen.'],
  schluss='',hook='Quarkspeise ohne Sahne? Nimm Sprudel 😍',frage='Quarkspeise: mit Mandarinen oder mit Kirschen?',igtags='#quarkspeise #mandarinen #omasrezepte #nachtisch #fitmitkev',
  sprecher='Quarkspeise ohne Sahne? Nimm Sprudel. Ein Schuss Mineralwasser in den Quark, kräftig aufschlagen, bis er cremig ist. Mandarinen unterheben. Eine Portion hat nur {k} Kalorien.')
R['Zwiebelringe']=dict(key='Zwiebelringe',titel='Zwiebelringe aus dem Ofen',portion='pro Portion',anzahl=4,vs=480,menge='4 Portionen',
  zutaten=[Z('2 Stück','Große Gemüsezwiebeln (ca. 400 g)','','zwiebeln',400),Z('2 Stück','Eier','','ei',st=2),Z('40 g','Dinkelmehl','','dinkelmehl',40),Z('80 g','Cornflakes (ungesüßt)','','cornflakes',80),Z('200 g','Skyr','','skyr',200),Z('1 TL','Öl','','oel',4)],
  ex=['1 TL Paprikapulver','½ Bund Schnittlauch','1 kleine Knoblauchzehe','Salz, Pfeffer'],exnut=[],
  intro='Zwiebelringe vom Imbiss schwimmen im Fett. Diese hier kommen aus dem Ofen und knuspern trotzdem laut: Die Panade aus zerdrückten Cornflakes wird goldbraun, ganz ohne Fritteuse. Dazu ein Kräuter-Dip aus Skyr. Perfekt zum Knabbern am Silvesterabend: {k} kcal und {p} g Eiweiß pro Portion mit Dip statt 480 für frittierte Zwiebelringe mit Mayo-Dip!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen. Die Zwiebeln schälen, in 1 cm dicke Scheiben schneiden und die Ringe auseinanderdrücken.',
            'Die Cornflakes fein zerdrücken und mit Paprikapulver und Salz mischen. Die Eier verquirlen.',
            'Die Ringe erst in Mehl, dann in Ei und zum Schluss in den Cornflakes wenden. Auf ein Blech mit Backpapier legen und dünn mit Öl besprühen.',
            '12–15 Minuten goldbraun backen. Den Skyr mit Schnittlauch, gepresstem Knoblauch, Salz und Pfeffer verrühren und dazu servieren.'],
  schluss='',hook='Zwiebelringe ohne Fritteuse 😍',frage='Zwiebelringe: mit Kräuter-Dip oder mit Ketchup?',igtags='#zwiebelringe #ohnefritteuse #silvestersnack #fingerfood #fitmitkev',
  sprecher='Zwiebelringe ohne Fritteuse? Ab in den Ofen. Dicke Ringe schneiden, erst in Ei, dann in Cornflakes wenden, goldbraun backen. Eine Portion hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 20<=len(sp.split())<=31, (key,len(sp.split()))
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor','im glas','wie früher'): assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2712_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
