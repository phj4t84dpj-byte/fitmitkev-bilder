# -*- coding: utf-8 -*-
# Test-Reels Mi 30.12.2026 (T141–T150, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte.
# Wie am So 27.12. bis Di 29.12. (Kev 23.12., 17:45): jedes Gericht nur EINMAL, 10 am Tag, 5 morgens und 5 abends; kurze Frage oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Kevs Wunsch vom 24.12., 12:16: „Nudelsalate können wir mal demnächst als Bild und Testreel testen / Geht immer mega für Weihnachten und silvester /
#   + silvester snacks wie die Käsepuffs, sowas wird als idee schnell gespeichert und an freunde geteilt“
#   → ein Nudelsalat (Gyros-Nudelsalat) und sechs Snacks für den Silvesterabend (Halloumi-Pommes, Tomate-Mozzarella-Spieße, gefüllte Champignons, Chicken Wings, Dattel-Curry-Dip, Popcorn),
#     dazu drei Klassiker (Strammer Max als Katerfrühstück für Neujahr, Bauernfrühstück, Wurstsalat).
# 14-Tage-Prüfung am Do 24.12. (tools/laeufe.py und alle testreels_*.json): keines der zehn Gerichte lief seit dem 16.12. als Bild oder Reel.
#   Nicht genommen, weil zu nah: gefüllte Eier, Blech-Frikadellen, Zwiebelringe (alle So 27.12.), Mozzarella-Sticks (26.12.), Berliner und Quarkbällchen (23./24.12.), Käseigel und Pizzaschnecken (Bilder 25./26.12.).
# In den Sprechertexten steht nirgends „Skyr“ (die Stimme spricht es wie „Skier“) und nicht „Erythrit“ (dafür „Süße“).
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g). Hähnchenflügel: Wert je 100 g Rohware MIT Knochen (essbarer Anteil rund 60 %).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'joghurt':(50,4,5,1.5),'pesto':(450,5,6,44),'wings':(120,11,0,8),'popcornmais':(375,12,63,4.5),'gefl_lyoner':(190,13,1,15)}.items(): NUT.setdefault(k,v)
R={}
R['StrammerMax']=dict(key='StrammerMax',titel='Strammer Max',portion='pro Brot',anzahl=4,vs=350,menge='4 Brote (2 Portionen)',
  zutaten=[Z('4 Scheiben','Vollkornbrot','','brot',160),Z('4 Stück','Eier','','ei',st=4),Z('120 g','Putenschinken','','putenschinken',120),Z('1 TL','Öl','','oel',5),Z('2 Stück','Gewürzgurken','','gurken',60)],
  ex=['1 EL Schnittlauch (in Röllchen)','Salz, Pfeffer'],exnut=[],
  intro='Der Stramme Max ist das vielleicht beste Frühstück nach einer langen Nacht: geröstetes Brot, Schinken und obendrauf ein Spiegelei mit weichem Eigelb. In zehn Minuten steht er auf dem Tisch, und du brauchst dafür nur eine Pfanne. Mit Putenschinken und einem Teelöffel Öl statt Butter und Speck: {k} kcal und {p} g Eiweiß pro Brot statt 350 für den Strammen Max aus der Kneipe!',
  schritte=['Die Brotscheiben toasten oder in einer Pfanne ohne Fett von beiden Seiten anrösten.',
            'Das Öl in einer beschichteten Pfanne erhitzen. Die Eier hineinschlagen und bei mittlerer Hitze 3–4 Minuten braten, bis das Eiweiß fest ist und das Eigelb noch weich.',
            'Die Brote mit dem Schinken belegen und je ein Spiegelei daraufsetzen.',
            'Mit Salz, Pfeffer und Schnittlauch bestreuen und mit den Gewürzgurken servieren.'],
  schluss='',hook='Katerfrühstück an Neujahr? Strammer Max 🍳',frage='Spiegelei: Eigelb weich oder durch?',igtags='#strammermax #katerfrühstück #neujahr #klassiker #fitmitkev',
  sprecher='Katerfrühstück an Neujahr? Strammer Max. Brot anrösten, Schinken drauf, Spiegelei drüber und Schnittlauch dazu, mehr braucht es nicht. Ein Brot hat nur {k} Kalorien.')
R['Bauernfruehstueck']=dict(key='Bauernfruehstueck',titel='Bauernfrühstück in leicht',portion='pro Portion',anzahl=2,vs=750,menge='2 Portionen',
  zutaten=[Z('500 g','Kartoffeln (gekocht, vom Vortag)','','kartoffeln',500),Z('4 Stück','Eier','','ei',st=4),Z('100 g','Kochschinken (gewürfelt)','','kochschinken',100),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('1 TL','Öl','','oel',5),Z('2 EL','Milch (1,5 %)','','milch',30),Z('2 Stück','Gewürzgurken','','gurken',60)],
  ex=['2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, Paprikapulver'],exnut=[],
  intro='Bauernfrühstück ist das klassische Reste-Essen: Kartoffeln vom Vortag werden in der Pfanne goldbraun und knusprig, dazu kommen Zwiebeln und Schinken, und zum Schluss stocken die Eier darüber. Alles in einer Pfanne, in einer Viertelstunde fertig, und satt macht es bis zum Abend. Mit einem Teelöffel Öl statt Speck und Butter: {k} kcal und {p} g Eiweiß pro Portion statt 750 für das Bauernfrühstück aus dem Gasthaus!',
  schritte=['Die Kartoffeln in Scheiben schneiden. Das Öl in einer großen beschichteten Pfanne erhitzen und die Kartoffeln darin bei mittlerer bis hoher Hitze 8–10 Minuten goldbraun braten, dabei nur selten wenden.',
            'Die Zwiebel und den Schinken würfeln, dazugeben und 3 Minuten mitbraten. Mit Salz, Pfeffer und Paprikapulver würzen.',
            'Die Eier mit der Milch verquirlen, leicht salzen und über die Kartoffeln gießen. Bei kleiner Hitze 4–5 Minuten stocken lassen, am besten mit Deckel.',
            'Mit Schnittlauch bestreuen und mit den Gewürzgurken servieren.'],
  schluss='',hook='Bauernfrühstück in leicht? Alles aus einer Pfanne 🥔',frage='Bauernfrühstück: mit Gewürzgurke oder ohne?',igtags='#bauernfrühstück #hausmannskost #klassiker #resteessen #fitmitkev',
  sprecher='Bauernfrühstück in leicht? Alles aus einer Pfanne. Kartoffeln knusprig braten, Schinken und Zwiebeln dazu, Eier drüber und stocken lassen. Eine Portion hat nur {k} Kalorien.')
R['Wurstsalat']=dict(key='Wurstsalat',titel='Wurstsalat in leicht',portion='pro Portion',anzahl=4,vs=520,menge='4 Portionen',
  zutaten=[Z('300 g','Geflügel-Fleischwurst (Lyoner)','','gefl_lyoner',300),Z('100 g','Käse in Scheiben (light)','','kaesescheiben',100),Z('150 g','Gewürzgurken','','gurken',150),Z('1 Stück','Rote Zwiebel','','zwiebel',st=1),Z('1 EL','Öl','','oel',12),Z('1 TL','Senf','','senf',5)],
  ex=['4 EL Weißweinessig','4 EL Gurkenwasser','1 Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Wurstsalat gehört in den Biergarten, auf die Brotzeitplatte und auf jedes Party-Buffet. Fleischwurst, Käse, Gewürzgurken und rote Zwiebeln in feinen Streifen, darüber ein kräftiges Dressing aus Essig, Gurkenwasser und Senf. Mit Geflügel-Fleischwurst, leichtem Käse und nur einem Löffel Öl wird daraus ein Abendessen, das satt macht: {k} kcal und {p} g Eiweiß pro Portion statt 520 für den Wurstsalat aus dem Wirtshaus!',
  schritte=['Die Fleischwurst häuten und in feine Streifen schneiden. Den Käse ebenfalls in Streifen schneiden.',
            'Die Gewürzgurken in Scheiben und die Zwiebel in dünne Ringe schneiden.',
            'Essig, Gurkenwasser, Öl und Senf verrühren und mit Salz und Pfeffer kräftig abschmecken.',
            'Alles in einer Schüssel mischen und mindestens 30 Minuten im Kühlschrank durchziehen lassen. Mit Schnittlauch bestreuen und mit einer Scheibe Brot servieren.'],
  schluss='',hook='Wurstsalat wie im Biergarten? Geht auch in leicht 🥗',frage='Wurstsalat: mit Käse oder ohne?',igtags='#wurstsalat #brotzeit #partysalat #klassiker #fitmitkev',
  sprecher='Wurstsalat wie im Biergarten? Geht auch in leicht. Fleischwurst, Käse, Gewürzgurken und Zwiebeln in Streifen schneiden, Essig-Öl-Dressing drüber, durchziehen lassen. Eine Portion hat nur {k} Kalorien.')
R['GyrosNudelsalat']=dict(key='GyrosNudelsalat',titel='Gyros-Nudelsalat',portion='pro Portion',anzahl=6,vs=620,menge='6 Portionen',
  zutaten=[Z('300 g','Nudeln (Spirelli)','','nudeln',300),Z('500 g','Hähnchenbrustfilet','','haehnchen',500),Z('1 Stück','Rote Paprika','','paprika_st',st=1),Z('½ Stück','Salatgurke','','gurke_fr',200),Z('1 Stück','Rote Zwiebel','','zwiebel',st=1),Z('100 g','Feta light','','feta',100),Z('300 g','Joghurt (1,5 %)','','joghurt',300),Z('1 EL','Öl','','oel',12)],
  ex=['2 EL Gyrosgewürz','1 Knoblauchzehe','1 EL Zitronensaft','etwas Petersilie','Salz, Pfeffer'],exnut=[],
  intro='Nudelsalat steht an Silvester auf jedem Buffet, und dieser hier ist als Erstes leer: Spirelli, kräftig gebratenes Hähnchen mit Gyrosgewürz, Paprika, Gurke und rote Zwiebel, dazu ein Dressing wie Zaziki aus Joghurt und Knoblauch. Er lässt sich am Vortag vorbereiten und schmeckt durchgezogen noch besser. Mit Hähnchen statt Schweinenacken und Joghurt statt Mayonnaise: {k} kcal und {p} g Eiweiß pro Portion statt 620 für Gyros-Nudelsalat mit Mayo!',
  schritte=['Die Nudeln nach Packungsangabe kochen, abgießen, kalt abschrecken und abkühlen lassen.',
            'Das Hähnchen in dünne Streifen schneiden und mit dem Gyrosgewürz mischen. Das Öl in einer Pfanne erhitzen und das Fleisch darin 5–6 Minuten kräftig anbraten.',
            'Paprika und Gurke würfeln, die Zwiebel in feine Ringe schneiden und den Feta zerbröseln. Für das Dressing Joghurt, gepressten Knoblauch und Zitronensaft verrühren und mit Salz und Pfeffer abschmecken.',
            'Nudeln, Fleisch, Gemüse und Feta mit dem Dressing mischen und im Kühlschrank durchziehen lassen. Vor dem Servieren mit Petersilie bestreuen.'],
  schluss='',hook='Nudelsalat mit Gyros? Schmeckt wie beim Griechen 🥙',frage='Gyros: mit Zaziki oder ohne?',igtags='#nudelsalat #gyrosnudelsalat #silvester #partysalat #fitmitkev',
  sprecher='Nudelsalat mit Gyros? Schmeckt wie beim Griechen. Hähnchen mit Gyrosgewürz anbraten, Nudeln, Paprika und Gurke dazu, Zaziki-Dressing drüber. Eine Portion hat nur {k} Kalorien.')
R['GefuellteChampignons']=dict(key='GefuellteChampignons',titel='Gefüllte Champignons aus dem Ofen',portion='pro Stück',anzahl=16,vs=70,menge='16 Stück',
  zutaten=[Z('16 Stück','Große Champignons (ca. 500 g)','','champignons',500),Z('150 g','Frischkäse light','','frischkaese',150),Z('80 g','Kochschinken (fein gewürfelt)','','kochschinken',80),Z('60 g','Reibekäse light','','reibekaese',60)],
  ex=['½ Bund Schnittlauch','1 Knoblauchzehe','Salz, Pfeffer, Paprikapulver'],exnut=[],
  intro='Gefüllte Champignons sind das Fingerfood, das auf jedem Buffet zuerst verschwindet: außen saftiger Pilz, innen eine cremige Füllung aus Frischkäse, Schinken und Schnittlauch, obendrauf goldbraun überbackener Käse. Sie sind in zehn Minuten vorbereitet, den Rest erledigt der Ofen, und sie schmecken heiß genauso gut wie lauwarm: {k} kcal und {p} g Eiweiß pro Stück statt 70 für Champignons mit Speck und Doppelrahm-Frischkäse!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Champignons trocken abreiben und die Stiele vorsichtig herausdrehen.',
            'Die Stiele fein hacken und mit Frischkäse, Schinken, gepresstem Knoblauch und zwei Dritteln vom Schnittlauch verrühren. Mit Salz, Pfeffer und Paprikapulver würzen.',
            'Die Champignons mit der Öffnung nach oben in eine Auflaufform setzen, die Creme einfüllen und den Käse darüberstreuen.',
            '15–18 Minuten backen, bis der Käse goldbraun ist. Mit dem restlichen Schnittlauch bestreuen.'],
  schluss='',hook='Champignons mal anders? Gefüllt und überbacken 🍄',frage='Gefüllte Champignons: mit Schinken oder vegetarisch?',igtags='#gefülltechampignons #fingerfood #silvester #partysnack #fitmitkev',
  sprecher='Champignons mal anders? Gefüllt und überbacken. Stiele herausdrehen, Frischkäse mit Schinken und Schnittlauch einfüllen, Käse drüber und goldbraun backen. Ein Stück hat nur {k} Kalorien.')
R['HalloumiPommes']=dict(key='HalloumiPommes',titel='Halloumi-Pommes aus dem Airfryer',portion='pro Portion',anzahl=4,vs=520,menge='4 Portionen',
  zutaten=[Z('400 g','Halloumi light (2 Packungen)','','halloumi',400),Z('1 EL','Speisestärke','','speisestaerke',10),Z('1 TL','Öl','','oel',5),Z('200 g','Joghurt (1,5 %)','','joghurt',200)],
  ex=['1 TL Paprikapulver','1 Knoblauchzehe','1 EL Zitronensaft','etwas Petersilie','Salz, Pfeffer'],exnut=[],
  intro='Pommes aus Käse klingt verrückt, schmeckt aber großartig: Halloumi wird im Airfryer außen goldbraun und knusprig und bleibt innen weich, ohne zu zerlaufen. In Stifte schneiden, würzen, acht Minuten backen, und fertig ist ein Snack, der an Silvester schneller weg ist als jede Tüte Chips. Dazu passt ein frischer Joghurt-Dip mit Knoblauch und Zitrone: {k} kcal und {p} g Eiweiß pro Portion mit Dip statt 520 für frittierte Halloumi-Pommes mit Mayo!',
  schritte=['Den Halloumi trocken tupfen und in fingerdicke Stifte schneiden. Mit Speisestärke, Paprikapulver und Öl in einer Schüssel mischen.',
            'Die Stifte nebeneinander in den Korb vom Airfryer legen und bei 200 °C 8–10 Minuten backen, nach der Hälfte der Zeit einmal wenden. Im Ofen dauert es bei 220 °C Umluft etwa 12–15 Minuten.',
            'Für den Dip den Joghurt mit gepresstem Knoblauch, Zitronensaft und gehackter Petersilie verrühren und mit Salz und Pfeffer abschmecken.',
            'Die Pommes sofort servieren, solange sie heiß und knusprig sind.'],
  schluss='',hook='Pommes aus Käse? Nimm Halloumi 🍟',frage='Halloumi: schon probiert oder noch nie?',igtags='#halloumi #halloumipommes #airfryer #silvestersnack #fitmitkev',
  sprecher='Pommes aus Käse? Nimm Halloumi. In Stifte schneiden, mit Paprika würzen und im Airfryer goldbraun backen, dazu ein Joghurt-Dip. Eine Portion hat nur {k} Kalorien.')
R['CapreseSpiesse']=dict(key='CapreseSpiesse',titel='Tomate-Mozzarella-Spieße',portion='pro Spieß',anzahl=20,vs=55,menge='20 Spieße',
  zutaten=[Z('20 Stück','Kirschtomaten (ca. 250 g)','','tomate',250),Z('250 g','Mini-Mozzarella light','','mozzarella',250),Z('2 EL','Basilikum-Pesto','','pesto',30)],
  ex=['20 Blätter Basilikum','1 EL heller Balsamico-Essig','20 kleine Holzspieße','Salz, Pfeffer'],exnut=[],
  intro='Diese Spieße sind in zehn Minuten fertig, brauchen keinen Ofen und sehen auf jeder Platte gut aus: Kirschtomate, Basilikum und Mini-Mozzarella, darüber ein wenig Pesto. Du kannst sie schon mittags stecken und abgedeckt kalt stellen, das Pesto kommt erst kurz vor dem Servieren darüber. Perfekt für das Silvester-Buffet oder als Mitbringsel: {k} kcal und {p} g Eiweiß pro Spieß statt 55 für Spieße mit normalem Mozzarella und viel Öl!',
  schritte=['Die Tomaten waschen und trocken tupfen. Den Mozzarella abtropfen lassen.',
            'Auf jeden Spieß eine Tomate, ein Blatt Basilikum und eine Kugel Mozzarella stecken.',
            'Das Pesto mit dem Essig und 1 EL Wasser glatt rühren.',
            'Die Spieße auf einer Platte anrichten, leicht salzen und pfeffern und das Pesto darüberträufeln.'],
  schluss='',hook='Fingerfood ohne Backen? Tomate-Mozzarella-Spieße 🍅',frage='Spieße: mit Pesto oder mit Balsamico?',igtags='#fingerfood #tomatemozzarella #silvester #partysnack #fitmitkev',
  sprecher='Fingerfood ohne Backen? Tomate-Mozzarella-Spieße. Kirschtomate, Basilikum und Mini-Mozzarella aufstecken, etwas Pesto drüber und schon fertig. Ein Spieß hat nur {k} Kalorien.')
R['ChickenWings']=dict(key='ChickenWings',titel='Chicken Wings aus dem Airfryer',portion='pro Portion',anzahl=4,vs=620,menge='4 Portionen',
  zutaten=[Z('1 kg','Hähnchenflügel','','wings',1000),Z('1 EL','Öl','','oel',12),Z('1 EL','Honig','','honig',20),Z('200 g','Joghurt (1,5 %)','','joghurt',200)],
  ex=['2 TL Paprikapulver (edelsüß)','1 TL Knoblauchpulver','1 TL Backpulver','½ Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Knusprige Chicken Wings brauchen keine Fritteuse. Der Trick ist ein Teelöffel Backpulver in der Würzmischung: Er entzieht der Haut Feuchtigkeit, und im Airfryer wird sie so kross wie aus dem Imbiss. Zum Schluss kommt ein Hauch Honig darüber, dazu gibt es einen kühlen Schnittlauch-Dip. Das Fingerfood für den Silvesterabend, wenn es herzhaft sein soll: {k} kcal und {p} g Eiweiß pro Portion mit Dip statt 620 für frittierte Wings mit BBQ-Soße!',
  schritte=['Die Hähnchenflügel trocken tupfen. Mit Öl, Paprikapulver, Knoblauchpulver, Backpulver, 1 TL Salz und Pfeffer in einer Schüssel gründlich mischen.',
            'Die Flügel nebeneinander in den Korb vom Airfryer legen und bei 190 °C 22–25 Minuten backen, nach der Hälfte der Zeit wenden. Im Ofen dauert es bei 220 °C Umluft auf dem Rost etwa 40 Minuten.',
            'Den Honig mit 1 TL Wasser verrühren, die Flügel damit bestreichen und weitere 2 Minuten backen.',
            'Den Joghurt mit Schnittlauch, Salz und Pfeffer verrühren und als Dip dazu reichen.'],
  schluss='',hook='Chicken Wings ohne Fritteuse? Ab in den Airfryer 🍗',frage='Wings: lieber scharf oder lieber mit Honig?',igtags='#chickenwings #airfryer #silvester #fingerfood #fitmitkev',
  sprecher='Chicken Wings ohne Fritteuse? Ab in den Airfryer. Flügel mit Paprika, Knoblauch und etwas Öl mischen und knusprig backen. Eine Portion hat nur {k} Kalorien.')
R['DattelDip']=dict(key='DattelDip',titel='Dattel-Curry-Dip',portion='pro Portion',anzahl=8,vs=190,menge='8 Portionen',
  zutaten=[Z('200 g','Frischkäse light','','frischkaese',200),Z('200 g','Joghurt (1,5 %)','','joghurt',200),Z('125 g','Datteln (ohne Stein)','','datteln',125)],
  ex=['2 TL Currypulver','1 Knoblauchzehe','1 Prise Chiliflocken','Salz, Pfeffer'],exnut=[],
  intro='Wer diesen Dip einmal auf einer Party probiert hat, fragt nach dem Rezept: süße Datteln, würziges Curry und ein Hauch Knoblauch in einer cremigen Basis. Er ist in fünf Minuten gerührt und schmeckt zu Baguette, Gemüse, Raclette und Fondue. Im Original stecken Schmand und Doppelrahm-Frischkäse, hier sorgen leichter Frischkäse und Joghurt für die Cremigkeit: {k} kcal und {p} g Eiweiß pro Portion statt 190 für den Dattel-Dip mit Schmand!',
  schritte=['Die Datteln in sehr kleine Würfel schneiden. Den Knoblauch schälen und pressen.',
            'Frischkäse und Joghurt glatt rühren. Datteln, Knoblauch, Currypulver und Chiliflocken unterrühren.',
            'Mit Salz und Pfeffer abschmecken und mindestens 1 Stunde im Kühlschrank durchziehen lassen, dann wird der Dip fester und aromatischer.',
            'Vor dem Servieren noch einmal umrühren und mit ein paar Dattelstücken und etwas Curry bestreuen. Dazu passen Baguette und Gemüsesticks.'],
  schluss='',hook='Der Dip für Silvester? Datteln mit Curry 😍',frage='Dip an Silvester: eher süß oder eher scharf?',igtags='#datteldip #dattelcurrydip #silvester #partydip #fitmitkev',
  sprecher='Der Dip für Silvester? Datteln mit Curry. Frischkäse und Joghurt verrühren, klein geschnittene Datteln, Curry und Knoblauch dazu. Eine Portion hat nur {k} Kalorien.')
R['Popcorn']=dict(key='Popcorn',titel='Süßes Popcorn wie im Kino',portion='pro Portion',anzahl=2,vs=420,menge='2 große Portionen',
  zutaten=[Z('60 g','Popcornmais','','popcornmais',60),Z('1 EL','Öl','','oel',10),Z('30 g','Puder-Erythrit','','puderery',30)],
  ex=['1 TL Zimt','1 Prise Salz'],exnut=[],
  intro='Popcorn aus dem Topf ist in fünf Minuten fertig und schmeckt besser als jede Tüte. Du brauchst nur Popcornmais, einen Löffel Öl und einen Topf mit Deckel. Sobald es nicht mehr knallt, kommt die Süße mit etwas Zimt darüber, einmal kräftig schütteln, und der Filmabend kann beginnen. Eine große Schüssel für zwei: {k} kcal und {p} g Eiweiß pro Portion statt 420 für eine kleine Tüte süßes Kino-Popcorn!',
  schritte=['Das Öl in einem großen Topf mit Deckel erhitzen. Drei Maiskörner hineingeben: Sobald sie aufpoppen, ist das Öl heiß genug.',
            'Den restlichen Mais dazugeben, den Deckel auflegen und den Topf bei mittlerer Hitze immer wieder leicht rütteln.',
            'Wenn zwischen dem Knallen mehr als zwei Sekunden vergehen, den Topf vom Herd ziehen.',
            'Das heiße Popcorn sofort mit Puder-Süße, Zimt und Salz bestäuben, den Deckel auflegen und kräftig schütteln.'],
  schluss='',hook='Popcorn wie im Kino? Geht im Topf 🍿',frage='Popcorn: süß oder salzig?',igtags='#popcorn #popcornselbermachen #silvester #filmabend #fitmitkev',
  sprecher='Popcorn wie im Kino? Geht im Topf. Mais in wenig Öl aufpoppen lassen, etwas Süße und Zimt drüber, fertig. Eine große Portion hat nur {k} Kalorien.')
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','wie früher','höfliche menschen','gta','skyr','erythrit')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 20<=len(sp.split())<=31, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)                # die Stimme spricht beide Wörter schlecht
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc+' '+r['titel']+' '+sp).lower()
    for w in VERBOTEN[:-2]: assert w not in low,(key,w)
    for w in ('usa','esn'): assert not re.search(rf'\b{w}\b',low),(key,w)          # als ganzes Wort („zusammen“ enthält „usa“ nur als Buchstabenfolge)
    assert not re.search(r'wie bei oma(?!, nur in leicht)',low),(key,'wie bei Oma nur mit „in leicht“')
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    assert 4<=len(r['igtags'].split())<=5 and '#abnehmen' not in r['igtags']
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr3012_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
