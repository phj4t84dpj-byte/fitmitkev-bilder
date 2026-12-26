# -*- coding: utf-8 -*-
# Test-Reels Sa 2.1.2027 (T171–T180, Instagram fitmitkevclips): Rezepte und Texte für 10 verschiedene neue Gerichte.
# Wie an den Tagen davor: jedes Gericht nur EINMAL, 10 am Tag; zwei kurze Zeilen oben, Stimme, Untertitel; je Gericht EIN Muse-Rohvideo (15 s).
# Mischung nach dem Reel-Plan vom Sa 26.12. (Kevs „Ja go“ 16:44) und „ab 2.1. Neustart-Themen“:
#   Drei Reste-Fragen: Hähnchen (Knusper-Wrap, Kevs Idee 9), Berliner (Auflauf), Schokolade (Crossies).
#   Drei Klassiker in neuer Form: Churros und Frühlingsrollen ohne Fritteuse, Würstchen im Schlafrock aus Quark-Teig.
#   Zwei Klassiker in leicht als Abschluss der Reihe: „9 von 10“ Nudeln mit Tomatensoße und Jagdwurst, „10 von 10“ Spinat mit Ei und Kartoffeln (Kev Sa 26.12., 20:16: Reihe bis 10).
#   Dazu Lauch-Schinken-Rollen (leicht und warm, Neustart) und Wackelpudding mit Vanillesoße (Nachtisch aus der Kindheit).
# 14-Tage-Prüfung am Sa 26.12. (tools/laeufe.py, alle testreels_*.json, tools/reels07/reels_*.json): keins der zehn Gerichte lief in den 14 Tagen vor dem 2.1. als Bild oder Reel.
#   Nah, aber andere Rezepte: Wrap-Auflauf (Bild 29.12.) und Wrap-Röllchen (T153) · Berliner-Bowl (Bild 28.12.) · Käse-Lauch-Auflauf mit Hack (Bild 27.12.) · Spinat-Feta-Puffs (T151).
#   Nicht genommen, weil zu nah oder schon getestet: gebratener Reis (Bild 23.12.), gefüllte Brötchen (Bilder 25. und 29.12.), Brokkoli-Käse-Taler (dritter „Taler“, Gratin-Test 28.12.),
#   Apfelküchle (Test Apfelringe 27.12.), Rote Grütze (Test 29.12.), Pellkartoffeln mit Quark (Bild Ofenkartoffel mit Kräuterquark 26.12.), Hähnchen süß-sauer (zwei Asia-Gerichte an einem Tag).
# Zeile oben: Die zwei Klassiker tragen „Klassiker in leicht“ + „n von 10: Gericht“. Zeilen dürfen hier bis 26 Zeichen haben (text_hook.py setzt die Schrift dann etwas kleiner).
# In den Sprechertexten steht nirgends „Skyr“ (die Stimme spricht es wie „Skier“) und nicht „Erythrit“ (dafür „Süße“). „wie früher“ nur zusammen mit „nur in leicht“.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu fünf Lebensmittel nur hier (je 100 g) und der Berliner als Stück (70 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'joghurt':(50,4,5,1.5),'haehnchen_gegart':(165,31,0,3.6),'jagdwurst_gefl':(150,15,1.5,9),'glasnudeln':(350,0.5,86,0.1),'goetterspeise':(340,84,1,0)}.items(): NUT.setdefault(k,v)
PIECE.setdefault('berliner',(70,(245,4.5,33,10)))
REIHE_ZAEHLT=True   # Kev Sa 26.12.2026, 20:16: Reihe weiterzählen, im Format „n von 10“ bis 10
R={}
R['HaehnchenWrap']=dict(key='HaehnchenWrap',titel='Knusper-Wrap mit Hähnchen aus der Pfanne',portion='pro Wrap',anzahl=2,vs=680,menge='2 Wraps',
  zutaten=[Z('2 Stück','Weizen-Tortillas (je ca. 60 g)','','tortilla',120),Z('200 g','gegartes Hähnchen (Reste, gezupft)','','haehnchen_gegart',200),Z('50 g','geriebener Käse light','','reibekaese',50),
           Z('1 Stück','rote Paprika','','paprika_st',st=1),Z('60 g','Joghurt (1,5 %)','','joghurt',60),Z('1 EL','Ketchup','','ketchup',15),Z('1 TL','Öl','','oel',5)],
  ex=['½ TL Paprikapulver (edelsüß)','Salz, Pfeffer'],exnut=[],
  intro='Vom Brathähnchen ist noch Fleisch übrig? Dann wird daraus in zehn Minuten ein Knusper-Wrap: Hähnchen zupfen, mit Käse, Paprika und einer schnellen Soße in den Wrap packen, zum Päckchen falten und in der Pfanne von beiden Seiten knusprig braten. Innen schmilzt der Käse, außen kracht es: {k} kcal und {p} g Eiweiß pro Wrap statt 680 für den Wrap vom Imbiss mit Mayo!',
  schritte=['Das Hähnchen zupfen oder klein schneiden, die Paprika in feine Streifen schneiden. Joghurt, Ketchup und Paprikapulver verrühren und mit Salz und Pfeffer abschmecken.',
            'Jeden Wrap in der Mitte mit der Soße bestreichen, Hähnchen, Paprika und Käse daraufgeben. Die Ränder rundherum zur Mitte falten, sodass ein festes Päckchen entsteht.',
            'Das Öl in einer beschichteten Pfanne erhitzen und die Wraps mit der Naht nach unten hineinlegen. Bei mittlerer Hitze 2–3 Minuten braten, bis die Unterseite goldbraun und knusprig ist.',
            'Wenden und die zweite Seite 2 Minuten braten. Halbieren und sofort servieren.'],
  schluss='',hook='Hähnchen übrig? Mach Knusper-Wraps daraus 🌯',frage='Knusper-Wrap: mit Hähnchen oder mit Hack?',igtags='#wrap #hähnchen #resteessen #pfannengericht #fitmitkev',
  oben=['Hähnchen übrig?','Mach Knusper-Wraps!'],
  sprecher='Hähnchen übrig? Mach Knusper-Wraps daraus. Fleisch zupfen, mit Käse und Soße in den Wrap, falten und knusprig braten. Ein Wrap hat nur {k} Kalorien.')
R['BerlinerAuflauf']=dict(key='BerlinerAuflauf',titel='Berliner-Auflauf',portion='pro Portion',anzahl=4,vs=600,menge='4 Portionen, Auflaufform 20 × 20 cm',
  zutaten=[Z('3 Stück','Berliner vom Vortag (mit Marmelade)','','berliner',st=3),Z('2 Stück','Eier','','ei',st=2),Z('250 ml','Milch (1,5 %)','','milch',250),Z('150 g','Magerquark','','quark',150),
           Z('½ Päckchen','Vanillepudding-Pulver','','puddingpulver',18),Z('20 g','Erythrit','','erythrit',20),Z('150 g','Himbeeren (TK)','','himbeeren',150),Z('1 TL','Öl (für die Form)','','oel',5)],
  ex=['1 TL Vanilleextrakt','1 Prise Zimt','1 TL Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Von Silvester sind noch Berliner übrig, und sie werden langsam trocken? Dann ab in den Ofen damit: In Scheiben geschnitten und mit Vanille-Eiermilch übergossen wird daraus ein warmer Auflauf, außen goldbraun, innen weich wie Ofenschlupfer. Die Marmelade steckt schon drin, dazu kommen ein paar Himbeeren: {k} kcal und {p} g Eiweiß pro Portion statt 600 für den Auflauf mit Sahne und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 20 cm) dünn mit dem Öl ausstreichen.',
            'Die Berliner in fingerdicke Scheiben schneiden und dachziegelartig in die Form schichten.',
            'Eier, Milch, Quark, Puddingpulver, Süße, Vanille und Zimt glatt verrühren, über die Berliner gießen und 5 Minuten einziehen lassen. Die Himbeeren gefroren darauf verteilen.',
            'Etwa 30 Minuten backen, bis die Masse gestockt und die Oberfläche goldbraun ist. Kurz ruhen lassen und mit Puder-Erythrit bestäuben.'],
  schluss='',hook='Berliner übrig? Mach Auflauf daraus 😍',frage='Berliner: mit Marmelade oder mit Eierlikör?',igtags='#berliner #krapfen #auflauf #resteverwertung #fitmitkev',
  oben=['Berliner übrig?','Mach Auflauf daraus!'],
  sprecher='Berliner übrig? Mach Auflauf daraus. Berliner in Scheiben schneiden, in die Form schichten, Eiermilch und Himbeeren darüber und goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['Churros']=dict(key='Churros',titel='Churros ohne Fritteuse',portion='pro Stück',anzahl=16,vs=140,menge='16 Stück mit Schokosoße',
  zutaten=[Z('250 ml','Wasser','','wasser',250),Z('40 g','Butter','','butter',40),Z('150 g','Dinkelmehl','','dinkelmehl',150),Z('2 Stück','Eier','','ei',st=2),
           Z('45 g','Erythrit','','erythrit',45),Z('50 g','Zartbitterschokolade','','schokolade',50),Z('75 ml','Milch (1,5 %)','','milch',75)],
  ex=['2 TL Zimt','1 Prise Salz'],exnut=[],
  intro='Churros wie vom Jahrmarkt, nur aus dem Ofen: außen knusprig, innen weich, rundherum in Zimt und Süße gewälzt. Der Teig ist ein einfacher Brandteig, er wird mit der Sterntülle aufs Blech gespritzt und gebacken statt in Fett ausgebacken. Dazu gibt es eine schnelle Schokosoße zum Dippen: {k} kcal pro Stück mit Soße statt 140 für die frittierten mit Zucker!',
  schritte=['Wasser, Butter, Salz und 1 TL von der Süße aufkochen. Das Mehl auf einmal dazugeben und rühren, bis sich der Teig als Kloß vom Topfboden löst. 5 Minuten abkühlen lassen, dann die Eier einzeln unterrühren.',
            'Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Teig in einen Spritzbeutel mit Sterntülle füllen und 16 Streifen (je 10 cm) auf ein Blech mit Backpapier spritzen.',
            '20 Minuten goldbraun backen, dann im ausgeschalteten Ofen 5 Minuten trocknen lassen.',
            'Die heißen Churros dünn mit 1 EL Milch bestreichen und in der Mischung aus Zimt und restlicher Süße wälzen. Für die Soße die Schokolade in der restlichen heißen Milch schmelzen.'],
  schluss='',hook='Churros ohne Fritteuse: einfach aus dem Ofen 😍',frage='Churros: mit Schokosoße oder pur mit Zimt?',igtags='#churros #ohnefritteuse #jahrmarkt #backen #fitmitkev',
  oben=['Lust auf Churros?','Ohne Fritteuse!'],
  sprecher='Churros ohne Fritteuse. Brandteig in Streifen aufs Blech spritzen, goldbraun backen, in Zimt und Süße wälzen, dazu Schokosoße. Ein Stück hat nur {k} Kalorien.')
R['Fruehlingsrollen']=dict(key='Fruehlingsrollen',titel='Frühlingsrollen ohne Fritteuse',portion='pro Stück',anzahl=8,vs=210,menge='8 Stück',
  zutaten=[Z('8 Blätter','Filoteig (ca. 200 g)','','filoteig',200),Z('200 g','Spitzkohl oder Weißkohl (in feinen Streifen)','','weisskohl',200),Z('2 Stück','Karotten (grob geraspelt, ca. 160 g)','','karotten',160),
           Z('1 Stange','Lauch (in feinen Ringen, ca. 150 g)','','lauch',150),Z('50 g','Glasnudeln','','glasnudeln',50),Z('2 EL','Sojasoße','','sojasauce',30),Z('1 EL','Öl (1 TL für die Pfanne, 2 TL für die Rollen)','','oel',15)],
  ex=['1 Knoblauchzehe','1 TL geriebener Ingwer','Pfeffer','dazu: süß-saure Chilisoße'],exnut=[],
  intro='Frühlingsrollen wie vom Asia-Imbiss, nur aus dem Ofen statt aus der Fritteuse: Filoteig wird hauchdünn und richtig knusprig, innen steckt Gemüse mit Glasnudeln. Die Füllung ist in fünf Minuten angebraten, und das Rollen geht schneller, als man denkt. Mit süß-saurer Soße zum Dippen: {k} kcal pro Rolle statt 210 für die frittierte!',
  schritte=['Die Glasnudeln nach Packungsangabe einweichen, abgießen und mit der Schere klein schneiden. 1 TL Öl in einer großen Pfanne erhitzen, Kohl, Karotten und Lauch darin 3–4 Minuten scharf anbraten.',
            'Knoblauch, Ingwer, Sojasoße und Glasnudeln unterrühren, pfeffern und abkühlen lassen. Den Ofen auf 200 °C Umluft vorheizen.',
            'Je ein Filoblatt einmal zusammenklappen, 2 EL Füllung auf das untere Drittel geben, die Seiten einschlagen und fest aufrollen. Mit der Naht nach unten auf ein Blech mit Backpapier legen.',
            'Die Rollen rundherum dünn mit dem restlichen Öl bestreichen und 15–18 Minuten backen, nach der Hälfte wenden. Sie sind fertig, wenn sie goldbraun und knusprig sind.'],
  schluss='',hook='Frühlingsrollen ohne Fritteuse: knusprig aus dem Ofen 🥢',frage='Frühlingsrollen: mit Gemüse oder mit Hähnchen?',igtags='#frühlingsrollen #ohnefritteuse #asiaimbiss #ofenrezept #fitmitkev',
  oben=['Frühlingsrollen?','Knusprig aus dem Ofen!'],
  sprecher='Frühlingsrollen ohne Fritteuse. Gemüse kurz anbraten, in Filoteig rollen, dünn einölen und im Ofen knusprig backen. Eine Rolle hat nur {k} Kalorien.')
R['LauchSchinkenRollen']=dict(key='LauchSchinkenRollen',titel='Lauch-Schinken-Rollen mit Käse überbacken',portion='pro Portion',anzahl=2,vs=620,menge='2 Portionen (8 Rollen)',
  zutaten=[Z('4 Stangen','Lauch (nur das Weiße und Hellgrüne, ca. 500 g)','','lauch',500),Z('8 Scheiben','Kochschinken (ca. 160 g)','','kochschinken',160),Z('200 ml','Milch (1,5 %)','','milch',200),
           Z('100 g','Frischkäse light','','frischkaese',100),Z('60 g','geriebener Käse light','','reibekaese',60),Z('1 TL','Speisestärke','','speisestaerke',5),Z('1 TL','Senf','','senf',5)],
  ex=['Salz, Pfeffer, Muskat'],exnut=[],
  intro='Im Januar soll es leichter werden, aber bitte warm und mit Käse? Dann sind Lauch-Schinken-Rollen genau richtig: zarter Lauch im Schinkenmantel, darüber eine cremige Käsesoße ganz ohne Mehlschwitze, goldbraun überbacken. Das Gericht hat kaum Kohlenhydrate und macht trotzdem richtig satt: {k} kcal und {p} g Eiweiß pro Portion statt 620 mit Béchamel und Sahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Lauch putzen, gründlich waschen und jede Stange in 2 Stücke von etwa 12 cm schneiden. In Salzwasser 5 Minuten vorkochen und sehr gut abtropfen lassen.',
            'Jedes Lauchstück in eine Scheibe Schinken wickeln und die Rollen mit der Naht nach unten nebeneinander in eine Auflaufform legen.',
            'Die Milch mit der Stärke kalt verrühren und unter Rühren aufkochen. Frischkäse und Senf einrühren, mit Salz, Pfeffer und Muskat würzen und über die Rollen gießen.',
            'Den Käse darüberstreuen und 20 Minuten überbacken, bis er goldbraun ist.'],
  schluss='',hook='Lauch-Schinken-Rollen mit Käse überbacken: leicht und macht satt 🧀',frage='Lauch im Schinkenmantel: Wer kennt das noch von zu Hause?',igtags='#lauch #schinkenrollen #auflauf #wenigkohlenhydrate #fitmitkev',
  oben=['Neustart im Januar?','Lauch-Schinken-Rollen!'],
  sprecher='Lauch-Schinken-Rollen mit Käse überbacken. Lauch vorkochen, in Schinken wickeln, Käsesoße darüber und im Ofen goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['WuerstchenSchlafrock']=dict(key='WuerstchenSchlafrock',titel='Würstchen im Schlafrock aus Quark-Teig',portion='pro Stück',anzahl=8,vs=300,menge='8 Stück',
  zutaten=[Z('8 Stück','Geflügel-Wiener (je ca. 50 g)','','gefl_wiener',400),Z('200 g','Dinkelmehl','','dinkelmehl',200),Z('150 g','Magerquark','','quark',150),Z('2 EL','Öl','','oel',20),
           Z('3 EL','Milch (2 EL für den Teig, 1 EL zum Bestreichen)','','milch',45),Z('1 TL','Sesam','','sesam',5)],
  ex=['2 TL Backpulver','½ TL Salz','dazu: Senf oder Ketchup'],exnut=[],
  intro='Würstchen im Schlafrock standen früher auf jedem Kindergeburtstag und auf jedem Buffet. Hier sind sie in leicht: Statt Blätterteig gibt es einen schnellen Quark-Teig ohne Hefe, der im Ofen goldbraun und weich wird. Der Teig ist in fünf Minuten geknetet und muss nicht gehen: {k} kcal und {p} g Eiweiß pro Stück statt 300 im Blätterteig!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Mehl, Backpulver und Salz mischen, Quark, Öl und 2 EL Milch dazugeben und zu einem glatten Teig verkneten.',
            'Den Teig auf wenig Mehl zu einem Rechteck von etwa 24 × 32 cm ausrollen und in 8 lange Streifen schneiden.',
            'Jedes Würstchen spiralförmig in einen Teigstreifen wickeln, die Enden schauen heraus. Mit der Naht nach unten auf ein Blech mit Backpapier legen.',
            'Mit der restlichen Milch bestreichen, mit Sesam bestreuen und 15–18 Minuten goldbraun backen. Dazu passt Senf oder Ketchup.'],
  schluss='',hook='Würstchen im Schlafrock wie früher, nur in leicht 🌭',frage='Würstchen im Schlafrock: mit Senf oder mit Ketchup?',igtags='#würstchenimschlafrock #quarkteig #partysnack #klassiker #fitmitkev',
  oben=['Würstchen im Schlafrock?','Mit Quark-Teig!'],
  sprecher='Würstchen im Schlafrock wie früher, nur in leicht. Quark-Teig ausrollen, Würstchen einwickeln und im Ofen goldbraun backen. Ein Stück hat nur {k} Kalorien.')
R['JagdwurstNudeln']=dict(key='JagdwurstNudeln',titel='Nudeln mit Tomatensoße und Jagdwurst in leicht',portion='pro Portion',anzahl=3,vs=700,menge='3 Portionen',
  zutaten=[Z('210 g','Nudeln (Makkaroni oder Spirelli)','','nudeln',210),Z('240 g','Geflügel-Jagdwurst (am Stück)','','jagdwurst_gefl',240),Z('400 g','passierte Tomaten','','tomaten',400),
           Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('2 EL','Ketchup','','ketchup',30),Z('1 EL','Tomatenmark','','tomatenmark',15),Z('1 TL','Öl','','oel',5)],
  ex=['1 TL Paprikapulver (edelsüß)','Salz, Pfeffer','etwas Petersilie'],exnut=[],
  intro='Nudeln mit Tomatensoße und Jagdwurst gab es in der Schulküche und zu Hause, wenn es schnell gehen musste. In leicht bleibt alles, was dazugehört: knusprig gebratene Wurstwürfel, eine leicht süße Tomatensoße und Makkaroni. Nur die Mehlschwitze mit Butter fällt weg, und die Jagdwurst ist aus Geflügel: {k} kcal und {p} g Eiweiß pro Portion statt 700 wie damals!',
  schritte=['Die Nudeln nach Packungsangabe bissfest kochen und abgießen.',
            'Die Jagdwurst in 1 cm große Würfel schneiden, die Zwiebel fein würfeln. Die Wurst im Öl rundherum knusprig anbraten und herausnehmen.',
            'Die Zwiebel im Bratfett glasig dünsten, das Tomatenmark kurz mitrösten. Passierte Tomaten, Ketchup und Paprikapulver dazugeben, 5 Minuten köcheln lassen und mit Salz und Pfeffer abschmecken.',
            'Nudeln und Wurst unter die Soße heben und mit Petersilie bestreuen.'],
  schluss='',hook='Nudeln mit Tomatensoße und Jagdwurst wie früher, nur in leicht 🍝',hook_reihe='Klassiker in leicht, Teil 9 von 10: Nudeln mit Tomatensoße und Jagdwurst 🍝',frage='Nudeln mit Jagdwurst: Wer kennt sie noch aus der Schulküche?',igtags='#jagdwurst #nudelnmittomatensoße #schulküche #klassiker #fitmitkev',
  oben=['Nudeln mit Jagdwurst?','Nur in leicht!'],oben_reihe=['Klassiker in leicht','9 von 10: Jagdwurst-Nudeln'],
  sprecher='Nudeln mit Tomatensoße und Jagdwurst wie früher, nur in leicht. Wurst würfeln und anbraten, Tomatensoße dazu, Nudeln unterheben. Eine Portion hat nur {k} Kalorien.')
R['SpinatEi']=dict(key='SpinatEi',titel='Spinat mit Ei und Kartoffeln in leicht',portion='pro Portion',anzahl=2,vs=650,menge='2 Portionen',
  zutaten=[Z('400 g','Kartoffeln (festkochend)','','kartoffeln',400),Z('450 g','Blattspinat (TK, gehackt)','','spinat',450),Z('4 Stück','Eier','','ei',st=4),Z('60 g','Frischkäse light','','frischkaese',60),
           Z('1 Stück','kleine Zwiebel','','zwiebel',st=1),Z('2 TL','Öl','','oel',10)],
  ex=['1 Knoblauchzehe','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Spinat mit Spiegelei und Kartoffeln: Mehr braucht es nicht für ein Mittagessen, das fast jeder aus der Kindheit kennt. In leicht wird der Spinat mit etwas Frischkäse cremig statt mit Sahne, und die Eier braten in wenig Öl. Auf dem Teller sieht es aus wie immer und macht genauso satt: {k} kcal und {p} g Eiweiß pro Portion statt 650 mit Rahmspinat und Butter!',
  schritte=['Die Kartoffeln schälen, in Stücke schneiden und in Salzwasser etwa 20 Minuten gar kochen.',
            'Zwiebel und Knoblauch fein würfeln und in 1 TL Öl glasig dünsten. Den Spinat dazugeben und bei mittlerer Hitze auftauen lassen, dann 5 Minuten köcheln.',
            'Den Frischkäse einrühren und mit Salz, Pfeffer und Muskat abschmecken.',
            'Die Eier im restlichen Öl als Spiegeleier braten. Kartoffeln, Spinat und je 2 Spiegeleier auf Tellern anrichten.'],
  schluss='',hook='Spinat mit Ei und Kartoffeln wie früher, nur in leicht 🍳',hook_reihe='Klassiker in leicht, Teil 10 von 10: Spinat mit Ei und Kartoffeln 🍳',frage='Spinat mit Ei: Spiegelei oder gekochtes Ei?',igtags='#spinatmitei #kartoffeln #kindheitsessen #klassiker #fitmitkev',
  oben=['Spinat mit Ei wie früher?','Nur in leicht!'],oben_reihe=['Klassiker in leicht','10 von 10: Spinat mit Ei'],
  sprecher='Spinat mit Ei und Kartoffeln wie früher, nur in leicht. Spinat cremig rühren, Kartoffeln kochen, Spiegeleier braten und alles anrichten. Eine Portion hat nur {k} Kalorien.')
R['SchokoCrossies']=dict(key='SchokoCrossies',titel='Schoko-Crossies aus Schoko-Resten',portion='pro Stück',anzahl=20,vs=70,menge='20 Stück',
  zutaten=[Z('100 g','Schokolade (Reste, gern gemischt)','','schokolade',100),Z('80 g','Cornflakes (ungesüßt)','','cornflakes',80),Z('20 g','Mandelblättchen','','mandelblaettchen',20)],
  ex=['1 Prise Salz'],exnut=[],
  intro='Nach den Feiertagen liegt überall noch Schokolade herum? Daraus werden in zehn Minuten Schoko-Crossies: schmelzen, Cornflakes und geröstete Mandeln unterheben, Häufchen setzen, fertig. Welche Sorte, ist egal, gemischt schmeckt es am besten. Mit doppelt so vielen Cornflakes wie üblich knuspert es mehr: {k} kcal pro Stück statt 70!',
  schritte=['Die Schokolade grob hacken und über dem Wasserbad schmelzen (oder in der Mikrowelle in Schritten von 30 Sekunden).',
            'Die Mandelblättchen in einer Pfanne ohne Fett goldbraun rösten.',
            'Cornflakes, Mandeln und Salz unter die Schokolade heben, bis alles überzogen ist.',
            'Mit zwei Teelöffeln 20 Häufchen auf Backpapier setzen und 30 Minuten kalt stellen, bis sie fest sind.'],
  schluss='',hook='Schokolade übrig? Mach Crossies daraus 🍫',frage='Schoko-Crossies: mit Vollmilch oder mit Zartbitter?',igtags='#schokocrossies #schokoreste #resteverwertung #ohnebacken #fitmitkev',
  oben=['Schokolade übrig?','Mach Crossies daraus!'],
  sprecher='Schokolade übrig? Mach Crossies daraus. Schokolade schmelzen, Cornflakes und Mandeln unterheben, kleine Häufchen setzen und fest werden lassen. Ein Stück hat nur {k} Kalorien.')
R['Wackelpudding']=dict(key='Wackelpudding',titel='Wackelpudding mit Vanillesoße in leicht',portion='pro Portion',anzahl=4,vs=200,menge='4 Portionen',
  zutaten=[Z('1 Beutel','Götterspeise Waldmeister (Pulver zum Selbersüßen, für 500 ml)','','goetterspeise',12),Z('45 g','Erythrit','','erythrit',45),
           Z('300 ml','Milch (1,5 %)','','milch',300),Z('½ Päckchen','Vanillepudding-Pulver','','puddingpulver',18)],
  ex=['500 ml Wasser','1 TL Vanilleextrakt'],exnut=[],
  intro='Grüner Wackelpudding mit Vanillesoße: Den gab es früher zum Nachtisch, und alle haben erst einmal am Teller gewackelt. In leicht wird die Götterspeise selbst gesüßt, und die Vanillesoße ist aus Milch und Puddingpulver statt aus Sahne. Gestürzt auf den Teller, Soße darüber, fertig: {k} kcal pro Portion statt 200!',
  schritte=['Das Götterspeise-Pulver mit zwei Dritteln der Süße mischen, mit 500 ml Wasser nach Packungsangabe anrühren und erhitzen, aber nicht kochen.',
            'In 4 kalt ausgespülte Förmchen füllen und mindestens 4 Stunden kalt stellen, bis die Götterspeise fest ist.',
            'Für die Soße 250 ml Milch aufkochen. Das Puddingpulver mit der restlichen Süße und 50 ml kalter Milch glatt rühren, in die heiße Milch rühren und 1 Minute köcheln lassen. Vanille einrühren und abkühlen lassen, dabei ab und zu rühren.',
            'Die Förmchen kurz in heißes Wasser tauchen, auf Teller stürzen und die Vanillesoße darübergießen.'],
  schluss='',hook='Wackelpudding mit Vanillesoße wie früher, nur in leicht 💚',frage='Wackelpudding: Waldmeister oder Kirsche?',igtags='#wackelpudding #götterspeise #vanillesoße #kindheit #fitmitkev',
  oben=['Wackelpudding wie früher?','Nur in leicht!'],
  sprecher='Wackelpudding mit Vanillesoße wie früher, nur in leicht. Götterspeise anrühren, kalt stellen, stürzen und Vanillesoße darüber gießen. Eine Portion hat nur {k} Kalorien.')
# Nummern und Anfang (D = Handlung oder Hitze zuerst, F = fertiges Gericht zuerst); REIHE = Klassiker, die bei fortgesetzter Zählung oben „Klassiker in leicht“ tragen
NR={'HaehnchenWrap':('T171','D'),'BerlinerAuflauf':('T172','D'),'Churros':('T173','D'),'Fruehlingsrollen':('T174','D'),'LauchSchinkenRollen':('T175','D'),
    'WuerstchenSchlafrock':('T176','F'),'JagdwurstNudeln':('T177','F'),'SpinatEi':('T178','F'),'SchokoCrossies':('T179','F'),'Wackelpudding':('T180','F')}
REIHE=('JagdwurstNudeln','SpinatEi')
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
    json.dump(out,open(T+'testreels/tr0201_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(v['nr'],k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
