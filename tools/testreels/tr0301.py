# -*- coding: utf-8 -*-
# Test-Reels So 3.1.2027 (T181–T190, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte, jedes nur EINMAL.
# Kev So 27.12.2026 (Dialog): Käsespätzle-Waffeln, Käsestangen und Croissant-Waffeln „bitte alle 3 mit einplanen, aber zeitlich darfst du natürlich bestimmen. Spätzle zuerst“.
#   Wackelpudding fand er unnötig → keine Kinder-Nachspeisen aus der Packung, lieber schnelle Reste-Ideen und Klassiker in neuer Form. Liste an Kev So 27.12., 11:15 Uhr.
# Muster der Gewinner bis 27.12. (Reste-Frage, schnelles Frühstück, Klassiker in neuer Form): fünf Fragen „… übrig / von gestern / da?“ (Croissant, Eier, Kartoffeln, Thunfisch, Wraps, Zwieback),
#   zwei Neustart-Ideen (Wrap aus Hüttenkäse und Ei, Kohlrabi-Pommes), zwei Klassiker (Käsestangen aus Quark-Teig, Crème brûlée ohne Sahne).
# 14-Tage-Prüfung So 27.12. (pruef14.py ab 20.12.): keins der zehn Gerichte lief als Bild oder Reel; die Apfelstrudel-Bowl (Bild 20.12.) liegt genau 14 Tage zurück und ist ein anderes Rezept.
#   Nicht genommen, weil zu nah: Quarkkeulchen, Quark-Brötchen, Becherkuchen, gefüllte Paprika, Grießschnitten (Grießbrei-Kuchen läuft Mo 4.1.).
# Bau-Teil unverändert aus tr0201.py. In den Sprechertexten steht nirgends „Skyr“ und nicht „Erythrit“.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
# je 100 g (kcal, Eiweiß, Kohlenhydrate, Fett); Croissant = Buttercroissant vom Bäcker, Thunfisch = im eigenen Saft, abgetropft
for k,v in {'joghurt':(50,4,5,1.5),'croissant':(405,8,45,21),'thunfisch':(110,25,0,1),'passiert':(30,1.5,5,0.3),'kohlrabi':(25,2,3.7,0.2),'zwieback':(400,12,74,5),'baguette':(260,8.5,54,1.5),'zucker_braun':(395,0,98,0)}.items(): NUT.setdefault(k,v)
REIHE_ZAEHLT=False   # die Reihe „Klassiker in leicht“ ist am Sa 2.1. mit 10 von 10 fertig
R={}
R['CroissantWaffeln']=dict(key='CroissantWaffeln',titel='Croissant-Waffeln mit Vanillecreme und Beeren',portion='pro Waffel',anzahl=2,vs=520,menge='2 Waffeln',
  zutaten=[Z('2 Stück','Croissants vom Vortag (je ca. 60 g)','','croissant',120),Z('200 g','Skyr','','skyr',200),Z('150 g','gemischte Beeren (frisch oder aufgetaut)','','beeren',150),Z('1 EL','Erythrit','','erythrit',12)],
  ex=['1 TL Vanilleextrakt'],exnut=[],
  intro='Croissants vom Vortag sind weich und zäh? Dann ab ins Waffeleisen: Der Deckel drückt sie flach, die Butter im Teig bräunt von selbst, und nach drei Minuten sind sie außen richtig knusprig. Du brauchst dafür kein extra Fett. Dazu kommen eine schnelle Vanillecreme und Beeren: {k} kcal und {p} g Eiweiß pro Waffel statt 520 für ein Croissant mit Schokocreme und Sahne!',
  schritte=['Das Waffeleisen vorheizen. Einfetten ist nicht nötig, im Croissant steckt genug Butter.',
            'Skyr, Vanille und Süße glatt verrühren.',
            'Je ein Croissant in das heiße Waffeleisen legen, den Deckel fest zudrücken und 3–4 Minuten backen, bis es goldbraun und knusprig ist.',
            'Auf Teller legen, die Vanillecreme daraufgeben und mit den Beeren belegen.'],
  schluss='Herzhaft geht es genauso: mit Schinken und Käse statt Creme und Beeren.',hook='Croissant von gestern? Ab ins Waffeleisen 🥐',frage='Croissant: süß mit Beeren oder herzhaft mit Käse?',igtags='#croissant #waffeleisen #frühstück #resteessen #fitmitkev',
  oben=['Croissant von gestern?','Ab ins Waffeleisen!'],
  sprecher='Croissant von gestern? Ab ins Waffeleisen. Deckel zudrücken, drei Minuten backen, bis alles knusprig ist. Dazu Vanillecreme und Beeren. Eine Waffel hat nur {k} Kalorien.')
R['Eierwolken']=dict(key='Eierwolken',titel='Eierwolken mit Käse und Schinken',portion='pro Stück',anzahl=4,vs=240,menge='4 Stück',
  zutaten=[Z('4 Stück','Eier','','ei',st=4),Z('40 g','geriebener Käse light','','reibekaese',40),Z('50 g','magerer Kochschinken','','kochschinken',50)],
  ex=['2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer'],exnut=[],
  intro='Von den Feiertagen sind noch Eier übrig? Dann werden daraus Eierwolken: Das Eiweiß wird steif geschlagen und mit Käse und Schinken luftig gebacken, das Eigelb kommt in die Mitte und bleibt schön cremig. Sieht nach viel Arbeit aus, ist aber in einer Viertelstunde fertig: {k} kcal und {p} g Eiweiß pro Stück statt 240 für ein Spiegelei mit Speck und Butter!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen. Den Schinken fein würfeln.',
            'Die Eier trennen. Jedes Eigelb einzeln in ein Schälchen geben, damit es heil bleibt.',
            'Das Eiweiß mit einer Prise Salz steif schlagen. Käse, Schinken und die Hälfte vom Schnittlauch vorsichtig unterheben.',
            '4 Häufchen aufs Blech setzen, in jede Mitte eine Mulde drücken und 3 Minuten backen.',
            'Je ein Eigelb in die Mulde geben und weitere 4–5 Minuten backen, bis die Wolken goldbraun sind. Mit Pfeffer und restlichem Schnittlauch bestreuen.'],
  schluss='Wer das Eigelb lieber fest mag, lässt die Wolken 3 Minuten länger im Ofen.',hook='Eier übrig? Mach Wolken daraus ☁️',frage='Frühstücksei: lieber cremig oder fest?',igtags='#eierwolken #cloudeggs #frühstück #eier #fitmitkev',
  oben=['Eier übrig?','Mach Wolken daraus!'],
  sprecher='Eier übrig? Mach Wolken daraus. Eiweiß steif schlagen, Käse und Schinken unterheben, Häufchen aufs Blech, Eigelb in die Mitte, backen. Eine Wolke hat nur {k} Kalorien.')
R['HuettenkaeseWrap']=dict(key='HuettenkaeseWrap',titel='Wrap aus Hüttenkäse und Ei',portion='pro Wrap',anzahl=2,vs=480,menge='2 Wraps',
  zutaten=[Z('200 g','körniger Frischkäse (Hüttenkäse)','','huettenkaese',200),Z('2 Stück','Eier','','ei',st=2),Z('80 g','magerer Kochschinken','','kochschinken',80),
           Z('40 g','Frischkäse light','','frischkaese',40),Z('1 Stück','Tomate','','tomate',80),Z('30 g','Salatblätter','','eisbergsalat',30)],
  ex=['½ TL Paprikapulver (edelsüß)','Salz, Pfeffer'],exnut=[],
  intro='Dieser Wrap kommt ganz ohne Mehl aus. Der Teig besteht nur aus zwei Zutaten: Hüttenkäse und Ei. Beides wird glatt püriert, dünn aufs Blech gestrichen und gebacken. Danach lässt sich die Platte belegen und aufrollen wie ein normaler Wrap. Durch Hüttenkäse, Ei und Schinken macht er lange satt: {k} kcal und {p} g Eiweiß pro Wrap statt 480 für den gefüllten Wrap vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Hüttenkäse, Eier, Paprikapulver, Salz und Pfeffer glatt pürieren.',
            'Die Masse dünn zu einem Rechteck (etwa 25 × 30 cm) auf das Backpapier streichen und 25–30 Minuten backen, bis die Oberfläche goldbraun und trocken ist.',
            'Kurz abkühlen lassen, vorsichtig vom Papier lösen und halbieren. Mit Frischkäse bestreichen, mit Schinken, Tomate und Salat belegen und fest aufrollen.'],
  schluss='',hook='Wrap ohne Mehl? Nur 2 Zutaten 🌯',frage='Wrap: mit Schinken oder mit Lachs?',igtags='#hüttenkäse #wrap #highprotein #ohnemehl #fitmitkev',
  oben=['Wrap ohne Mehl?','Nur 2 Zutaten!'],
  sprecher='Wrap ohne Mehl? Geht aus nur zwei Zutaten. Hüttenkäse und Ei pürieren, dünn aufs Blech streichen, goldbraun backen, belegen, aufrollen. Ein Wrap hat nur {k} Kalorien.')
R['RoestiEi']=dict(key='RoestiEi',titel='Rösti mit Spiegelei',portion='pro Portion',anzahl=2,vs=580,menge='2 Portionen',
  zutaten=[Z('500 g','gekochte Kartoffeln vom Vortag (festkochend)','','kartoffeln',500),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('2 Stück','Eier','','ei',st=2),Z('1 EL','Öl','','oel',12)],
  ex=['2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Kartoffeln vom Vortag sind für Rösti sogar besser als frische: Sie sind fest, lassen sich gut reiben und halten in der Pfanne von selbst zusammen. Einmal flach drücken, goldbraun braten, wenden, Spiegelei darauf: {k} kcal pro Portion statt 580 für Rösti mit Speck und viel Butterschmalz!',
  schritte=['Die Kartoffeln pellen und grob reiben. Die Zwiebel fein würfeln und mit Salz, Pfeffer und Muskat unter die Kartoffeln mischen.',
            '2 TL Öl in einer großen beschichteten Pfanne erhitzen. Die Masse in zwei Portionen hineingeben, zu Rösti (je ca. 14 cm) flach drücken und bei mittlerer Hitze 8–10 Minuten braten, bis die Unterseite goldbraun und knusprig ist.',
            'Vorsichtig wenden und die zweite Seite 6–8 Minuten braten.',
            'In einer zweiten Pfanne im restlichen Öl zwei Spiegeleier braten. Auf jede Rösti ein Spiegelei legen und mit Schnittlauch bestreuen.'],
  schluss='',hook='Kartoffeln von gestern? Mach Rösti daraus 🥔',frage='Rösti: mit Spiegelei oder mit Apfelmus?',igtags='#rösti #kartoffeln #resteessen #spiegelei #fitmitkev',
  oben=['Kartoffeln von gestern?','Mach Rösti daraus!'],
  sprecher='Kartoffeln von gestern? Mach Rösti daraus. Grob reiben, Zwiebel dazu, in der Pfanne flach drücken, goldbraun braten, Spiegelei darauf. Eine Portion hat nur {k} Kalorien.')
R['ThunfischPizza']=dict(key='ThunfischPizza',titel='Thunfisch-Pizza ohne Mehl',portion='pro Pizza',anzahl=2,vs=850,menge='2 Pizzen, je ca. 22 cm',
  zutaten=[Z('2 Dosen','Thunfisch im eigenen Saft (je ca. 140 g Abtropfgewicht)','','thunfisch',280),Z('2 Stück','Eier','','ei',st=2),Z('120 g','passierte Tomaten','','passiert',120),
           Z('100 g','Mozzarella light','','mozzarella',100),Z('1 Stück','rote Zwiebel','','zwiebel',st=1),Z('½ Stück','rote Paprika','','paprika',75)],
  ex=['1 TL Oregano','Salz, Pfeffer'],exnut=[],
  intro='Hier ist der Thunfisch nicht der Belag, sondern der Boden: Mit Ei verrührt und flach gedrückt wird er im Ofen fest und lässt sich in Stücke schneiden wie eine normale Pizza. Darauf kommen Tomatensoße, Paprika, Zwiebeln und Mozzarella. Satt macht sie trotzdem richtig: {k} kcal und {p} g Eiweiß für die ganze Pizza statt 850 für die Pizza Tonno vom Italiener!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen. Den Thunfisch sehr gut abtropfen lassen und ausdrücken.',
            'Thunfisch, Eier, Salz und Pfeffer verrühren. Zwei Fladen (je ca. 22 cm) aufs Backpapier drücken und 15 Minuten vorbacken.',
            'Die passierten Tomaten mit Oregano, Salz und Pfeffer verrühren und auf den Böden verteilen. Mit Paprika, Zwiebelringen und zerzupftem Mozzarella belegen.',
            'Weitere 10–12 Minuten backen, bis der Käse geschmolzen und leicht gebräunt ist.'],
  schluss='',hook='Dose Thunfisch da? Mach Pizza daraus 🍕',frage='Pizza: mit Thunfisch oder mit Salami?',igtags='#thunfisch #pizza #ohnemehl #highprotein #fitmitkev',
  oben=['Dose Thunfisch da?','Mach Pizza daraus!'],
  sprecher='Dose Thunfisch im Schrank? Mach Pizzaboden daraus. Mit Ei verrühren, flach drücken, vorbacken, Tomatensoße und Käse darauf, überbacken. Eine Pizza hat nur {k} Kalorien.')
R['KohlrabiPommes']=dict(key='KohlrabiPommes',titel='Kohlrabi-Pommes mit Kräuterquark',portion='pro Portion',anzahl=2,vs=520,menge='2 Portionen',
  zutaten=[Z('2 Stück','Kohlrabi (geschält ca. 600 g)','','kohlrabi',600),Z('1 EL','Öl','','oel',12),Z('1 EL','Speisestärke','','speisestaerke',10),Z('150 g','Magerquark','','quark',150)],
  ex=['2 TL Paprikapulver (edelsüß)','2 EL gehackte Kräuter','3 EL Mineralwasser','Salz, Pfeffer'],exnut=[],
  intro='Kohlrabi kennt jeder roh oder in heller Soße. In Stifte geschnitten und heiß gebacken wird daraus aber etwas ganz anderes: außen würzig und gebräunt, innen zart. Ein Esslöffel Stärke hilft, dass die Pommes Farbe bekommen. Dazu ein großer Klecks Kräuterquark: {k} kcal pro Portion statt 520 für Pommes mit Mayo!',
  schritte=['Den Ofen auf 220 °C Umluft vorheizen und ein Blech mit Backpapier auslegen.',
            'Den Kohlrabi schälen, in fingerdicke Stifte schneiden und mit Küchenpapier gut trocken tupfen.',
            'Mit Öl, Stärke und Paprikapulver mischen. Einzeln nebeneinander aufs Blech legen und 25–30 Minuten backen, nach der Hälfte einmal wenden. Erst danach salzen.',
            'Den Quark mit Mineralwasser, Kräutern, Salz und Pfeffer cremig rühren und zu den Pommes servieren.'],
  schluss='',hook='Lust auf Pommes? Nimm Kohlrabi 🍟',frage='Pommes: mit Quark oder mit Ketchup?',igtags='#kohlrabi #pommes #ofengemüse #lowcarb #fitmitkev',
  oben=['Lust auf Pommes?','Nimm Kohlrabi!'],
  sprecher='Lust auf Pommes? Nimm Kohlrabi. In Stifte schneiden, mit Paprika und etwas Öl mischen, im Ofen goldbraun backen, dazu Kräuterquark. Eine Portion hat nur {k} Kalorien.')
R['WrapStrudel']=dict(key='WrapStrudel',titel='Apfelstrudel aus dem Wrap',portion='pro Strudel',anzahl=2,vs=550,menge='2 Strudel',
  zutaten=[Z('2 Stück','Weizen-Tortillas (je ca. 60 g)','','tortilla',120),Z('2 Stück','Äpfel','','apfel',st=2),Z('100 g','Magerquark','','quark',100),Z('10 g','Mandelblättchen','','mandelblaettchen',10),
           Z('1 TL','Butter','','butter',5),Z('2 EL','Erythrit','','erythrit',24)],
  ex=['1 TL Zimt','1 TL Zitronensaft','1 TL Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='In der Packung sind noch zwei Wraps übrig? Dann gibt es heute Apfelstrudel, ganz ohne Teig ausrollen: Der Wrap wird dünn mit Butter bestrichen und im Ofen so knusprig wie Strudelteig. Innen stecken warme Zimtäpfel und eine Schicht Quark: {k} kcal und {p} g Eiweiß pro Strudel statt 550 für ein großes Stück Apfelstrudel mit Vanillesoße!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Die Äpfel klein würfeln und mit Zimt, Zitronensaft und der Hälfte der Süße in einer beschichteten Pfanne 5 Minuten dünsten. Kurz abkühlen lassen.',
            'Den Quark mit der restlichen Süße verrühren und auf die Wraps streichen. Die Äpfel darauf verteilen, die Seiten einklappen und fest aufrollen.',
            'Mit der Naht nach unten aufs Blech legen, mit der geschmolzenen Butter bestreichen und mit den Mandelblättchen bestreuen. 12–15 Minuten goldbraun backen und mit Puder-Erythrit bestäuben.'],
  schluss='',hook='Wraps übrig? Mach Apfelstrudel daraus 🍎',frage='Apfelstrudel: mit Vanillesoße oder pur?',igtags='#apfelstrudel #wraps #resteverwertung #schnellerezepte #fitmitkev',
  oben=['Wraps übrig?','Mach Strudel daraus!'],
  sprecher='Wraps übrig? Mach Apfelstrudel daraus. Äpfel mit Zimt kurz dünsten, mit Quark in den Wrap rollen und goldbraun backen. Ein Strudel hat nur {k} Kalorien.')
R['ZwiebackKuchen']=dict(key='ZwiebackKuchen',titel='Zwieback-Kuchen ohne Backen',portion='pro Stück',anzahl=9,vs=340,menge='9 Stücke, Form 20 × 20 cm',
  zutaten=[Z('150 g','Zwieback (ca. 15 Stück)','','zwieback',150),Z('700 ml','Milch (1,5 %)','','milch',700),Z('2 Päckchen','Vanillepudding-Pulver','','puddingpulver',74),Z('250 g','Magerquark','','quark',250),
           Z('60 g','Erythrit','','erythrit',60),Z('300 g','gemischte Beeren (TK)','','beeren',300)],
  ex=['1 TL Vanilleextrakt'],exnut=[],
  intro='Zwieback steht bei vielen nur für den Notfall im Schrank. Dabei wird daraus ein richtig guter Kuchen, ganz ohne Ofen: Zwieback und warmer Vanillepudding kommen abwechselnd in die Form, der Zwieback zieht durch und wird weich wie Biskuit. Obendrauf liegen Beeren: {k} kcal und {p} g Eiweiß pro Stück statt 340 mit Sahne und Butterkeks!',
  schritte=['100 ml Milch mit dem Puddingpulver und der Süße glatt rühren. Die restliche Milch aufkochen, das angerührte Pulver einrühren und 1 Minute köcheln lassen.',
            'Vom Herd nehmen, 10 Minuten abkühlen lassen, dann Quark und Vanille glatt unterrühren.',
            'Den Boden der Form (20 × 20 cm) mit der Hälfte vom Zwieback auslegen, Lücken mit Bruchstücken füllen. Die Hälfte der Creme darauf verteilen. Einmal wiederholen und mit Creme abschließen.',
            'Die aufgetauten, gut abgetropften Beeren darauf verteilen und den Kuchen kalt stellen, bis er schnittfest ist (mindestens 4 Stunden).'],
  schluss='',hook='Zwieback im Schrank? Mach Kuchen daraus 🍓',frage='Zwieback: früher mit Milch oder mit Butter?',igtags='#zwieback #ohnebacken #kuchen #kindheit #fitmitkev',
  oben=['Zwieback im Schrank?','Mach Kuchen daraus!'],
  sprecher='Zwieback im Schrank? Mach Kuchen daraus. Zwieback und Vanillepudding in die Form schichten, Beeren darauf, kalt stellen. Ein Stück hat nur {k} Kalorien.')
R['Kaesestangen']=dict(key='Kaesestangen',titel='Käsestangen aus Quark-Teig',portion='pro Stück',anzahl=8,vs=340,menge='8 Stück',
  zutaten=[Z('200 g','Magerquark','','quark',200),Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('1 Stück','Ei','','ei',st=1),Z('2 EL','Öl','','oel',20),Z('120 g','geriebener Käse light','','reibekaese',120),Z('1 EL','Sesam','','sesam',10)],
  ex=['1 Päckchen Backpulver','1 TL Paprikapulver (edelsüß)','1 TL Salz'],exnut=[],
  intro='Käsestangen wie vom Bäcker, aber aus einem schnellen Quark-Teig statt aus Blätterteig. Der Teig braucht keine Hefe und muss nicht gehen: ausrollen, Käse darauf, in Streifen schneiden, verdrehen und ab in den Ofen. Außen knusprig mit geschmolzenem Käse, innen weich: {k} kcal und {p} g Eiweiß pro Stück statt 340 für die Käsestange vom Bäcker!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Quark, Ei, Öl und Salz verrühren. Mehl und Backpulver dazugeben und zu einem glatten Teig kneten.',
            'Den Teig auf wenig Mehl zu einem Rechteck (etwa 30 × 25 cm) ausrollen. Mit zwei Dritteln vom Käse und dem Paprikapulver bestreuen und den Käse leicht andrücken.',
            'In 8 Streifen schneiden, jeden Streifen verdrehen und aufs Blech legen. Mit restlichem Käse und Sesam bestreuen und 15–18 Minuten goldbraun backen.'],
  schluss='',hook='Käsestangen wie vom Bäcker, nur aus Quark-Teig 🧀',frage='Käsestange: warm aus dem Ofen oder kalt für unterwegs?',igtags='#käsestangen #quarkteig #ohnehefe #snack #fitmitkev',
  oben=['Käsestangen vom Bäcker?','Nimm Quark-Teig!'],
  sprecher='Käsestangen wie vom Bäcker, nur aus Quark-Teig. Teig ausrollen, Käse darauf, in Streifen schneiden, verdrehen und im Ofen goldbraun backen. Eine Stange hat nur {k} Kalorien.')
R['CremeBrulee']=dict(key='CremeBrulee',titel='Crème brûlée ohne Sahne',portion='pro Förmchen',anzahl=4,vs=380,menge='4 Förmchen',
  zutaten=[Z('300 ml','Milch (1,5 %)','','milch',300),Z('100 g','Frischkäse light','','frischkaese',100),Z('3 Stück','Eigelb','','eigelb',st=3),Z('½ Päckchen','Vanillepudding-Pulver','','puddingpulver',18),
           Z('30 g','Erythrit','','erythrit',30),Z('4 TL','brauner Zucker (für die Kruste)','','zucker_braun',20)],
  ex=['1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Crème brûlée besteht normalerweise fast nur aus Sahne und Eigelb. In leicht übernehmen Milch und Frischkäse, das Puddingpulver sorgt dafür, dass die Creme sicher fest wird. Nur bei der Kruste bleibt es beim echten Zucker, denn nur der knackt so schön: {k} kcal pro Förmchen statt 380!',
  schritte=['Den Ofen auf 150 °C Ober-/Unterhitze vorheizen. 4 flache, ofenfeste Förmchen in eine große Auflaufform stellen.',
            'Eigelbe, Frischkäse, Süße, Puddingpulver, Salz und Vanille glatt rühren. Die Milch erwärmen (nicht kochen) und langsam unterrühren.',
            'Die Creme in die Förmchen gießen. So viel heißes Wasser in die Auflaufform geben, dass die Förmchen zur Hälfte darin stehen, und 35 Minuten stocken lassen.',
            'Abkühlen lassen und mindestens 2 Stunden kalt stellen. Je 1 TL Zucker daraufstreuen und mit dem Gasbrenner oder unter dem heißen Grill goldbraun karamellisieren.'],
  schluss='',hook='Crème brûlée ohne Sahne? Nimm Frischkäse 🍮',frage='Crème brûlée: Kruste knacken oder langsam löffeln?',igtags='#cremebrulee #dessert #ohnesahne #vanille #fitmitkev',
  oben=['Crème brûlée ohne Sahne?','Nimm Frischkäse!'],
  sprecher='Crème brûlée ohne Sahne? Geht mit Milch und Frischkäse. Im Ofen stocken lassen, Zucker darauf, karamellisieren und aufknacken. Ein Förmchen hat nur {k} Kalorien.')
# Nummern und Anfang (D = Handlung oder Hitze zuerst, F = fertiges Gericht zuerst)
NR={'CroissantWaffeln':('T181','D'),'Eierwolken':('T182','F'),'HuettenkaeseWrap':('T183','F'),'RoestiEi':('T184','D'),'ThunfischPizza':('T185','D'),
    'KohlrabiPommes':('T186','F'),'WrapStrudel':('T187','D'),'ZwiebackKuchen':('T188','F'),'Kaesestangen':('T189','D'),'CremeBrulee':('T190','F')}
REIHE=()
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','höfliche menschen','weihnacht','advent','skyr','erythrit')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)                # die Stimme spricht beide Wörter schlecht
    reihe=REIHE_ZAEHLT and key in REIHE
    oben=r['oben_reihe'] if reihe else r['oben']; hook=r.get('hook_reihe',r['hook']) if reihe else r['hook']
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{hook} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc+' '+r['titel']+' '+sp+' '+' '.join(r['oben']+r.get('oben_reihe',[]))+' '+r.get('hook_reihe','')).lower()
    for w in VERBOTEN[:-2]: assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(rf'\b{w}\b',low),(key,w)    # als ganzes Wort
    assert not re.search(r'wie früher(?!(, nur in leicht|\? nur in leicht))',low),(key,'„wie früher“ nur mit „in leicht“')
    assert not re.search(r'wie bei oma(?!, nur in leicht)',low),(key,'„wie bei Oma“ nur mit „in leicht“')
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    assert 4<=len(r['igtags'].split())<=5 and '#abnehmen' not in r['igtags']
    for o in (r['oben'],r.get('oben_reihe',r['oben'])): assert len(o)==2 and all(len(z)<=26 for z in o), (key,[len(z) for z in o])
    out[key]=dict(nr=NR[key][0],anfang=NR[key][1],reihe=reihe,titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=hook,frage=r['frage'],igtags=r['igtags'],oben=oben)
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr0301_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(v['nr'],k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
