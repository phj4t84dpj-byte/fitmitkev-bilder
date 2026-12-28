# -*- coding: utf-8 -*-
# Zusatz-Reels und Zusatz-Tests ab Mo 28.12.2026 (Kev Mo 28.12., 13:41: bis Di 5.1. je Tag zwei Reels und zwei Test-Reels mehr).
#   Aufbau wie tr0301.py: zwei kurze Zeilen oben, Stimme, Untertitel. Texte für Facebook (fb, fc), Instagram (ig) und YouTube (yt_titel, yt) in einem.
#   Im Sprechertext kein „Erythrit“ und kein „Skyr“. Nie einen Pinsel oder ein Messer zeigen.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'passiert':(30,1.5,5,0.3),'baguette':(260,8.5,54,1.5),'lachsschinken':(115,22,1,3),'mienudeln':(350,12,70,1.5),'thunfisch':(105,24,0,1),'blumenkohl':(25,2,3,0.3),'kohlrabi':(25,2,4,0.1)}.items(): NUT.setdefault(k,v)
R={}
R['KartoffelFladen']=dict(key='KartoffelFladen',titel='Kartoffel-Käse-Fladen aus der Pfanne',portion='pro Fladen',anzahl=4,vs=520,menge='4 Fladen',
  zutaten=[Z('600 g','Kartoffeln (mehligkochend)','','kartoffeln',600),Z('120 g','Dinkelmehl','','dinkelmehl',120),Z('1 Stück','Eigelb','','eigelb',st=1),Z('160 g','Mozzarella light (gerieben)','','mozzarella',160),Z('1 EL','Öl','','oel',12)],
  ex=['3 EL Schnittlauch (in Röllchen)','1 TL Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Außen goldbraun und knusprig, innen weicher Kartoffelteig, und beim Auseinanderziehen läuft der Käse. Der Teig besteht aus gekochten Kartoffeln, Mehl und einem Eigelb, er braucht keine Hefe und muss nicht gehen. Ein Esslöffel Öl reicht für alle vier Fladen: {k} kcal und {p} g Eiweiß pro Fladen statt 520 für einen gefüllten Käse-Fladen aus der Fritteuse!',
  schritte=['Die Kartoffeln schälen, weich kochen, abgießen und gut ausdampfen lassen. Fein zerdrücken und abkühlen lassen.',
            'Mehl, Eigelb, Salz, Pfeffer und Muskat unterkneten und den Teig in 4 Stücke teilen. Klebt er, etwas Mehl auf die Hände geben.',
            'Jedes Stück zu einem Kreis flach drücken, Mozzarella und Schnittlauch in die Mitte geben, den Rand darüberschlagen und gut verschließen. Vorsichtig zu einem etwa 2 cm dicken Fladen flach drücken.',
            'Das Öl in einer beschichteten Pfanne verteilen und die Fladen bei mittlerer Hitze 5–6 Minuten pro Seite goldbraun braten.'],
  schluss='Dazu passt ein Klecks Kräuterquark oder ein Salat.',hook='Käse-Fladen aus Kartoffeln 🧀 direkt aus der Pfanne:',frage='Käse-Fladen: mit Kräuterquark oder mit Salat dazu?',tags='#kartoffelfladen #kartoffeln #käse #abendessen #fitmitkev',
  oben=['Käse-Fladen?','Direkt aus der Pfanne!'],anfang='F',
  sprecher='Käse-Fladen aus Kartoffeln, direkt aus der Pfanne. Kartoffelbrei mit Mehl verkneten, Mozzarella einpacken, flach drücken und goldbraun braten. Ein Fladen hat nur {k} Kalorien.')
R['HackBroetchen']=dict(key='HackBroetchen',titel='Überbackene Hack-Brötchen',portion='pro Hälfte',anzahl=8,vs=320,menge='8 Hälften, Backblech',
  zutaten=[Z('4 Stück','Brötchen vom Vortag','','broetchen_st',st=4),Z('400 g','Rinderhack (mager)','','hack',400),Z('1 Stück','rote Paprika','','paprika_st',st=1),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('2 EL','Tomatenmark','','tomatenmark',40),Z('120 g','geriebener Käse light','','reibekaese',120)],
  ex=['1 TL Paprikapulver (edelsüß)','1 TL Salz, Pfeffer'],exnut=[],
  intro='Brötchen von gestern sind hart? Für diese Hack-Brötchen sind sie genau richtig: Das würzige Hack macht sie von oben saftig, der Boden wird im Ofen wieder knusprig, und obendrauf schmilzt der Käse. Ein Blech, wenig Arbeit, und alle werden satt: {k} kcal und {p} g Eiweiß pro Hälfte statt 320 mit gemischtem Hack, Butter und Gouda!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Paprika und Zwiebel fein würfeln. Mit Hack, Tomatenmark, Paprikapulver, Salz und Pfeffer gründlich vermengen.',
            'Die Brötchen halbieren und mit der Schnittfläche nach oben aufs Blech legen. Das Hack dünn bis zum Rand darauf verteilen, damit es gleichmäßig gart.',
            'Mit dem Käse bestreuen und 20–25 Minuten backen, bis das Hack durchgegart und der Käse goldbraun ist.'],
  schluss='',hook='Brötchen von gestern? Hack drauf und ab in den Ofen 🧀',frage='Hack-Brötchen: mit Paprika oder lieber mit Champignons?',tags='#hackbrötchen #resteverwertung #abendessen #familienessen #fitmitkev',
  oben=['Brötchen von gestern?','Hack drauf und backen!'],anfang='D',
  sprecher='Brötchen von gestern? Ab in den Ofen. Hack mit Paprika und Zwiebel mischen, auf die Hälften streichen, Käse darüber, backen. Eine Hälfte hat nur {k} Kalorien.')
R['BrokkoliTaler']=dict(key='BrokkoliTaler',titel='Brokkoli-Käse-Taler aus dem Ofen',portion='pro Taler',anzahl=12,vs=160,menge='12 Taler mit Dip, Backblech',
  zutaten=[Z('500 g','Brokkoli','','brokkoli',500),Z('2 Stück','Eier','','ei',st=2),Z('80 g','zarte Haferflocken','','haferflocken',80),Z('100 g','geriebener Käse light','','reibekaese',100),Z('150 g','Skyr (für den Dip)','','skyr',150)],
  ex=['1 Zehe Knoblauch','2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Brokkoli kommt bei euch nicht gut an? Dann versteck ihn in Käse-Talern: Er wird roh fein gehackt, mit Eiern, Haferflocken und Käse vermengt und auf dem Blech gebacken, bis die Ränder knusprig sind. Ganz ohne Fett in der Pfanne, mit einem schnellen Schnittlauch-Dip: {k} kcal pro Taler statt 160 für einen Kartoffelpuffer aus der Pfanne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Den Brokkoli waschen, trocken tupfen und samt dem zarten Teil vom Stiel fein hacken. Den Knoblauch pressen.',
            'Brokkoli, Knoblauch, Eier, Haferflocken und Käse vermengen, mit Salz, Pfeffer und Muskat würzen und 10 Minuten quellen lassen.',
            '12 Häufchen aufs Blech setzen, flach drücken und 20–25 Minuten goldbraun backen, nach der Hälfte wenden.',
            'Den Skyr mit Schnittlauch, Salz und Pfeffer verrühren und dazu servieren.'],
  schluss='',hook='Brokkoli mag keiner? Mach Käse-Taler daraus 🥦',frage='Brokkoli: liebst du ihn oder versteckst du ihn?',tags='#brokkoli #gemüsetaler #ofenrezept #familienessen #fitmitkev',
  oben=['Brokkoli mag keiner?','Mach Käse-Taler daraus!'],anfang='D',
  sprecher='Brokkoli mag keiner? Mach Käse-Taler daraus. Fein hacken, mit Eiern, Haferflocken und Käse mischen, Häufchen aufs Blech, goldbraun backen. Ein Taler hat nur {k} Kalorien.')
R['KartoffelTuermchen']=dict(key='KartoffelTuermchen',titel='Kartoffel-Türmchen aus dem Muffinblech',portion='pro Stück',anzahl=12,vs=190,menge='12 Stück, Muffinblech',
  zutaten=[Z('1 kg','Kartoffeln (vorwiegend festkochend)','','kartoffeln',1000),Z('120 g','geriebener Käse light','','reibekaese',120),Z('1 EL','Öl','','oel',12)],
  ex=['2 TL Thymian (frisch oder getrocknet)','1 Zehe Knoblauch','1 TL Salz, Pfeffer'],exnut=[],
  intro='Kartoffelgratin zum Aus-der-Hand-Essen: hauchdünne Kartoffelscheiben, mit Käse und Thymian in ein Muffinblech gestapelt. Die Ränder werden knusprig wie Chips, in der Mitte bleibt alles weich und cremig, und du brauchst dafür keinen Tropfen Sahne: {k} kcal pro Türmchen statt 190 für die gleiche Menge Gratin mit Sahne!',
  schritte=['Den Ofen auf 190 °C Ober-/Unterhitze vorheizen und ein Muffinblech dünn einfetten.',
            'Die Kartoffeln gründlich waschen und mit Schale in etwa 2 mm dünne Scheiben hobeln (wer mag, schält sie vorher). Den Knoblauch pressen.',
            'Kartoffelscheiben, Öl, Knoblauch, Thymian, Salz, Pfeffer und zwei Drittel vom Käse gut vermischen.',
            'Die Scheiben in die 12 Mulden stapeln, leicht andrücken (sie fallen beim Backen zusammen) und mit dem restlichen Käse bestreuen.',
            '45–50 Minuten backen, bis die Ränder goldbraun sind. 5 Minuten ruhen lassen und mit einem Löffel herausheben.'],
  schluss='',hook='Kartoffeln ins Muffinblech? Probier das mal 🥔',frage='Kartoffel-Türmchen: als Beilage oder einfach so mit Dip?',tags='#kartoffeln #muffinblech #beilage #ofenkartoffeln #fitmitkev',
  oben=['Kartoffeln','ins Muffinblech?'],anfang='D',
  sprecher='Kartoffeln ins Muffinblech? Probier das mal. Dünn hobeln, mit Käse und Thymian mischen, in die Mulden stapeln, goldbraun backen. Ein Türmchen hat nur {k} Kalorien.')
R['ZupfkuchenBlech']=dict(key='ZupfkuchenBlech',titel='Zupfkuchen vom Blech',portion='pro Stück',anzahl=20,vs=340,menge='20 Stücke, Backblech 30 × 40 cm',
  zutaten=[Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('40 g','Backkakao','','kakao',40),Z('100 g','Butter (kalt)','','butter',100),Z('4 Stück','Eier','','ei',st=4),Z('750 g','Magerquark','','quark',750),Z('250 g','Skyr','','skyr',250),
           Z('2 Päckchen','Vanillepudding-Pulver','','puddingpulver',74),Z('200 g','Erythrit','','erythrit',200)],
  ex=['2 TL Backpulver','2 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Zupfkuchen kennt fast jeder aus der Kindheit, meistens rund und ziemlich mächtig. Vom Blech geht er schneller, wird flacher und reicht für die ganze Familie: unten Schokoteig, in der Mitte eine cremige Quarkmasse, obendrauf die gezupften Schokoflocken. {k} kcal und {p} g Eiweiß pro Stück statt 340 für das Stück mit viel Butter!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und ein Blech (30 × 40 cm) mit Backpapier auslegen.',
            'Mehl, Kakao, Backpulver, Salz, 80 g der Süße, Butter und 1 Ei zu Streuseln kneten. Zwei Drittel als Boden auf das Blech drücken.',
            'Quark, Skyr, 3 Eier, Puddingpulver, Vanille und die restliche Süße glatt rühren und auf den Boden gießen.',
            'Den restlichen Teig in Flocken darüberzupfen und 35–40 Minuten backen. Ganz auskühlen lassen und in 20 Stücke schneiden.'],
  schluss='',hook='Zupfkuchen, aber vom Blech 😍',frage='Zupfkuchen: lieber die Schokoflocken oder die Quarkmasse?',tags='#zupfkuchen #blechkuchen #käsekuchen #backen #fitmitkev',
  oben=['Zupfkuchen vom Blech?','{k} statt 340 kcal!'],anfang='D',
  sprecher='Der Zupfkuchen von früher, jetzt vom Blech. Schokoteig aufs Blech, cremige Quarkmasse darauf, den Rest in Flocken darüber zupfen, backen. Ein Stück hat nur {k} Kalorien.')
R['KeksKuchen']=dict(key='KeksKuchen',titel='Keks-Pudding-Kuchen ohne Backen',portion='pro Stück',anzahl=12,vs=330,menge='12 Stücke, Form 20 × 30 cm',
  zutaten=[Z('250 g','Butterkekse','','butterkekse',250),Z('900 ml','Milch (1,5 %)','','milch',900),Z('2 Päckchen','Schokopudding-Pulver','','puddingpulver',74),Z('15 g','Backkakao','','kakao',15),Z('80 g','Erythrit','','erythrit',80),Z('20 g','Zartbitterschokolade','','schokolade',20)],
  ex=['1 Prise Salz'],exnut=[],
  intro='Zwei Hauptzutaten, kein Ofen, kein Kokosfett: Butterkekse und warmer Schokopudding, Schicht für Schicht in eine Form. Über Nacht werden die Kekse weich, und am nächsten Tag lässt sich der Kuchen in saubere Stücke schneiden. {k} kcal pro Stück statt 330 für Kalten Hund mit Kokosfett!',
  schritte=['Puddingpulver, Kakao, Süße und Salz mit 100 ml kalter Milch glatt rühren.',
            'Die restliche Milch aufkochen, das angerührte Pulver einrühren und 1 Minute unter Rühren köcheln lassen.',
            'Eine Form (20 × 30 cm) mit Butterkeksen auslegen, eine Schicht warmen Pudding darauf verteilen und weiter abwechselnd schichten. Mit Pudding abschließen.',
            'Die Schokolade darüberraspeln, abkühlen lassen und über Nacht kalt stellen. In 12 Stücke schneiden.'],
  schluss='',hook='Kuchen ohne Backen? Nur Kekse und Pudding 🍫',frage='Kuchen ohne Backen: lieber mit Schoko oder mit Vanille?',tags='#kuchenohnebacken #butterkekse #schokopudding #dessert #fitmitkev',
  oben=['Kuchen ohne Backen?','Nur Kekse und Pudding!'],anfang='D',
  sprecher='Kuchen ohne Backen? Nur Kekse und Pudding. Butterkekse in die Form, warmen Schokopudding darüber, Schicht für Schicht, über Nacht kühlen. Ein Stück hat nur {k} Kalorien.')
R['Apfeltaschen']=dict(key='Apfeltaschen',titel='Apfeltaschen aus Quark-Teig',portion='pro Stück',anzahl=8,vs=340,menge='8 Stück, Backblech',
  zutaten=[Z('260 g','Dinkelmehl','','dinkelmehl',260),Z('150 g','Magerquark','','quark',150),Z('3 EL','Öl','','oel',30),Z('3 EL','Milch (1,5 %)','','milch',45),Z('3 Stück','Äpfel','','apfel',st=3),Z('60 g','Erythrit','','erythrit',60)],
  ex=['1 Päckchen Backpulver','1 TL Zimt','1 EL Zitronensaft','1 Prise Salz'],exnut=[],
  intro='Apfeltaschen wie vom Bäcker, nur ohne Blätterteig und ohne Butter: Der schnelle Quark-Teig muss nicht gehen, bleibt innen weich und wird außen goldbraun. Drin stecken warme Apfelstücke mit Zimt, obendrauf kommt ein dünner Guss. {k} kcal pro Stück statt 340 für die Apfeltasche vom Bäcker!',
  schritte=['Die Äpfel schälen, klein würfeln und mit Zimt, der Hälfte vom Zitronensaft und 2 EL Wasser 5 Minuten weich dünsten. Abkühlen lassen.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen. Quark, Öl, Milch, 40 g der Süße und Salz verrühren, Mehl und Backpulver unterkneten.',
            'Den Teig ausrollen und 8 Kreise (etwa 13 cm) ausstechen. Die Äpfel in die Mitte geben, zuklappen und den Rand mit einer Gabel fest andrücken.',
            '18–20 Minuten goldbraun backen. Die restliche Süße fein mahlen, mit dem übrigen Zitronensaft verrühren und über die warmen Taschen träufeln.'],
  schluss='',hook='Apfeltaschen wie vom Bäcker, nur ohne Blätterteig 🍎',frage='Apfeltaschen: mit Guss oder nur mit Zimt?',tags='#apfeltaschen #quarkteig #ohnehefe #backen #fitmitkev',
  oben=['Apfeltaschen','ohne Blätterteig?'],anfang='F',
  sprecher='Apfeltaschen wie vom Bäcker, nur ohne Blätterteig. Äpfel mit Zimt weich dünsten, auf Quark-Teig geben, zuklappen, andrücken und goldbraun backen. Eine Tasche hat nur {k} Kalorien.')
R['KartoffelSchiffchen']=dict(key='KartoffelSchiffchen',titel='Gefüllte Kartoffel-Schiffchen',portion='pro Hälfte',anzahl=8,vs=290,menge='8 Hälften, Backblech',
  zutaten=[Z('4 Stück','große Pell- oder Ofenkartoffeln vom Vortag (je ca. 250 g)','','kartoffeln',1000),Z('100 g','Frischkäse light','','frischkaese',100),Z('100 g','magerer Kochschinken','','kochschinken',100),Z('100 g','geriebener Käse light','','reibekaese',100)],
  ex=['3 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Kartoffeln vom Vortag müssen nicht immer in die Pfanne: Halbieren, aushöhlen, das Innere mit Frischkäse, Schinken und Schnittlauch cremig rühren und alles wieder einfüllen. Im Ofen wird die Schale knusprig und der Käse goldbraun, innen bleibt es weich. {k} kcal und {p} g Eiweiß pro Hälfte statt 290 mit Sauerrahm, Speck und Gouda!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Die gekochten Kartoffeln mit Schale längs halbieren und mit einem Löffel aushöhlen, dabei rundherum einen kleinen Rand stehen lassen.',
            'Das Innere zerdrücken. Den Schinken klein würfeln und mit Frischkäse, Schnittlauch, Salz, Pfeffer und Muskat unterrühren.',
            'Die Masse in die Hälften füllen, mit dem Käse bestreuen und 20 Minuten goldbraun überbacken.'],
  schluss='Mit frischen Kartoffeln geht es auch: vorher 60 Minuten bei 200 °C im Ofen garen.',hook='Kartoffeln übrig? Mach Schiffchen daraus 🥔',frage='Kartoffel-Schiffchen: mit Schinken oder mit Brokkoli?',tags='#ofenkartoffeln #resteverwertung #überbacken #abendessen #fitmitkev',
  oben=['Kartoffeln übrig?','Mach Schiffchen daraus!'],anfang='D',
  sprecher='Kartoffeln übrig? Mach Schiffchen daraus. Aushöhlen, das Innere mit Frischkäse, Schinken und Schnittlauch mischen, einfüllen, Käse darüber, backen. Eine Hälfte hat nur {k} Kalorien.')
R['Schokobroetchen']=dict(key='Schokobroetchen',titel='Schokobrötchen aus Quark-Teig',portion='pro Stück',anzahl=8,vs=330,menge='8 Stück, Backblech',
  zutaten=[Z('300 g','Dinkelmehl','','dinkelmehl',300),Z('200 g','Magerquark','','quark',200),Z('1 Stück','Ei','','ei',st=1),Z('4 EL','Milch (1,5 %)','','milch',60),Z('20 g','Butter (weich)','','butter',20),Z('40 g','Erythrit','','erythrit',40),Z('60 g','Schokotropfen (zartbitter)','','schokodrops',60)],
  ex=['1 Päckchen Backpulver','1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Weich, warm und voller Schokostückchen, so wie man sie früher vom Bäcker mitgebracht bekam. Der Teig besteht aus Quark und Dinkelmehl, braucht keine Hefe und muss nicht gehen: kneten, formen, backen. {k} kcal und {p} g Eiweiß pro Brötchen statt 330 für das Schokobrötchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Quark, Ei, 3 EL Milch, Butter, Süße, Vanille und Salz verrühren. Mehl und Backpulver dazugeben und zu einem glatten Teig kneten.',
            'Die Schokotropfen kurz unterkneten, den Teig in 8 Stücke teilen und zu länglichen Brötchen formen.',
            'Mit der restlichen Milch bestreichen und 18–20 Minuten goldbraun backen.'],
  schluss='Am besten schmecken sie lauwarm. Vom Vortag kurz auftoasten.',hook='Schokobrötchen wie vom Bäcker, nur ohne Hefe 🍫',frage='Schokobrötchen: pur oder mit Butter?',tags='#schokobrötchen #ohnehefe #quarkteig #frühstück #fitmitkev',
  oben=['Schokobrötchen','ganz ohne Hefe?'],anfang='F',
  sprecher='Schokobrötchen wie vom Bäcker, nur ohne Hefe. Quark-Teig mit Schokotropfen verkneten, acht Brötchen formen, aufs Blech setzen, goldbraun backen. Ein Brötchen hat nur {k} Kalorien.')
R['Apfelmuskuchen']=dict(key='Apfelmuskuchen',titel='Apfelmus-Kuchen mit Zimt-Creme',portion='pro Stück',anzahl=16,vs=290,menge='16 Stücke, Backblech 30 × 40 cm',
  zutaten=[Z('3 Stück','Eier','','ei',st=3),Z('150 g','Dinkelmehl','','dinkelmehl',150),Z('3 EL','Öl','','oel',30),Z('80 ml','Milch (1,5 %)','','milch',80),Z('500 g','Apfelmus (ungesüßt)','','apfelmus',500),Z('1 Päckchen','Vanillepudding-Pulver','','puddingpulver',37),
           Z('300 g','Skyr','','skyr',300),Z('150 g','Frischkäse light','','frischkaese',150)],
  ex=['110 g Erythrit','2 TL Backpulver','1 TL Vanilleextrakt','1 TL Zimt zum Bestäuben'],exnut=[],
  intro='Im Schrank steht noch Apfelmus? Daraus wird ein saftiger Kuchen in Schichten: lockerer Boden, dicke Apfelmus-Schicht, noch ein Boden und obendrauf eine kühle Vanillecreme mit Zimt. Die Creme kommt ohne Sahne aus: {k} kcal pro Stück statt 290 für Apfelmus-Kuchen mit Schmand und Sahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Blech (30 × 40 cm) mit Backpapier auslegen.',
            'Eier und 60 g Erythrit schaumig schlagen, Öl und Milch unterrühren, Mehl und Backpulver unterheben. Auf das Blech streichen, 12–15 Minuten goldgelb backen und abkühlen lassen.',
            'Das Puddingpulver mit 4 EL Apfelmus glatt rühren. Das restliche Apfelmus aufkochen, das Pulver einrühren, 1 Minute köcheln und etwas abkühlen lassen.',
            'Den Boden quer halbieren. Das Apfelmus auf die eine Hälfte geben und die andere Hälfte darauflegen.',
            'Skyr, Frischkäse, Vanille und 50 g Erythrit verrühren, daraufstreichen, 2 Stunden kalt stellen und mit Zimt bestäuben.'],
  schluss='',hook='Apfelmus im Schrank? Mach Kuchen daraus 🍎',frage='Apfelmus: im Kuchen oder zu Kartoffelpuffern?',tags='#apfelmuskuchen #apfelmus #blechkuchen #backen #fitmitkev',
  oben=['Apfelmus im Schrank?','Mach Kuchen daraus!'],anfang='D',
  sprecher='Apfelmus im Schrank? Mach Kuchen daraus. Dick auf den Boden gießen, zweiten Boden darauf, Vanillecreme darüber und mit Zimt bestäuben. Ein Stück hat nur {k} Kalorien.')
R['HaehnchenReis']=dict(key='HaehnchenReis',titel='Hähnchen und Reis aus einer Form',portion='pro Portion',anzahl=4,vs=680,menge='4 Portionen, Auflaufform',
  zutaten=[Z('250 g','Langkornreis (roh)','','reis',250),Z('4 Stück','Hähnchenbrustfilets (zusammen 600 g)','','haehnchen',600),Z('1 Stück','rote Paprika','','paprika_st',st=1),Z('150 g','Erbsen (TK)','','erbsen',150),Z('1 EL','Öl','','oel',12)],
  ex=['650 ml heiße Hühnerbrühe','2 TL Paprikapulver (edelsüß)','½ TL Kurkuma','1 Zehe Knoblauch','Salz, Pfeffer'],exnut=[],
  intro='Eine Form, kein Topf, kein Vorkochen: Der Reis kommt roh in die Form und gart in der Brühe, während das Hähnchen obendrauf saftig wird. So zieht der ganze Geschmack in den Reis, und du hast kaum Abwasch. {k} kcal und {p} g Eiweiß pro Portion statt 680 für Hähnchen mit Haut, Butterreis und Sahnesoße!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Paprika klein würfeln, Knoblauch pressen.',
            'Reis, Paprika, Erbsen, Knoblauch und Kurkuma in einer Auflaufform (20 × 30 cm) mischen und mit der heißen Brühe übergießen.',
            'Das Hähnchen mit Öl, Paprikapulver, Salz und Pfeffer einreiben und auf den Reis legen.',
            'Mit Alufolie abdecken und 25 Minuten garen. Die Folie entfernen und 15 Minuten weiterbacken, bis der Reis weich und das Hähnchen durchgegart ist.'],
  schluss='Ist der Reis noch zu fest, einen Schluck heiße Brühe dazugeben und 5 Minuten weitergaren.',hook='Reis roh in die Form? Ja, das geht 🍗',frage='Hähnchen und Reis: mit Paprika oder mit Brokkoli?',tags='#hähnchen #reis #ofengericht #familienessen #fitmitkev',
  oben=['Reis roh in die Form?','Ja, das geht!'],anfang='D',
  sprecher='Reis roh in die Form? Ja, das geht. Paprika und Erbsen dazu, Brühe darüber, Hähnchen darauf, ab in den Ofen. Eine Portion hat nur {k} Kalorien.')
R['Zwiebelkuchen']=dict(key='Zwiebelkuchen',titel='Zwiebelkuchen vom Blech ohne Hefe',portion='pro Stück',anzahl=12,vs=330,menge='12 Stücke, Backblech 30 × 40 cm',
  zutaten=[Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('150 g','Magerquark','','quark',150),Z('3 EL','Öl','','oel',30),Z('4 EL','Milch (1,5 %)','','milch',60),Z('1 kg','Zwiebeln','','zwiebeln',1000),Z('150 g','magerer Kochschinken','','kochschinken',150),Z('3 Stück','Eier','','ei',st=3),Z('250 g','Skyr','','skyr',250)],
  ex=['2 TL Backpulver','2 TL Salz, Pfeffer','1 Prise Muskat, ½ TL Kümmel'],exnut=[],
  intro='Zwiebelkuchen gehört eigentlich in den Herbst, schmeckt aber das ganze Jahr. Hier liegt er auf einem schnellen Quark-Teig, der nicht gehen muss, und die Creme kommt mit Skyr statt Schmand aus. Mit magerem Schinken statt Speck: {k} kcal und {p} g Eiweiß pro Stück statt 330 für den klassischen Zwiebelkuchen!',
  schritte=['Die Zwiebeln in feine Streifen schneiden und in 1 EL Öl mit etwas Salz 15 Minuten weich dünsten. Abkühlen lassen.',
            'Den Ofen auf 190 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Quark, 2 EL Öl, Milch und 1 TL Salz verrühren, Mehl und Backpulver unterkneten. Auf dem Blech ausrollen und einen kleinen Rand hochdrücken.',
            'Den Schinken würfeln und mit den Zwiebeln auf dem Teig verteilen. Eier, Skyr, Pfeffer, Muskat und Kümmel verrühren und darübergießen.',
            '30–35 Minuten goldbraun backen und lauwarm in 12 Stücke schneiden.'],
  schluss='',hook='Zwiebelkuchen vom Blech, ganz ohne Hefe 🧅',frage='Zwiebelkuchen: mit Kümmel oder bloß nicht?',tags='#zwiebelkuchen #ohnehefe #herzhaftbacken #blechkuchen #fitmitkev',
  oben=['Zwiebelkuchen','ganz ohne Hefe?'],anfang='D',
  sprecher='Zwiebelkuchen vom Blech, ganz ohne Hefe. Zwiebeln weich dünsten, mit Schinken auf den Quark-Teig geben, Eier-Creme darüber gießen, goldbraun backen. Ein Stück hat nur {k} Kalorien.')
R['Kartoffelrolle']=dict(key='Kartoffelrolle',titel='Kartoffelrolle mit Hack und Spinat',portion='pro Scheibe',anzahl=6,vs=480,menge='6 Scheiben, Backblech',
  zutaten=[Z('800 g','Kartoffeln (vorwiegend festkochend)','','kartoffeln',800),Z('120 g','geriebener Käse light','','reibekaese',120),Z('400 g','Rinderhack (mager)','','hack',400),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('150 g','Frischkäse light','','frischkaese',150),Z('100 g','frischer Blattspinat','','spinat',100)],
  ex=['1 Zehe Knoblauch','1 TL Paprikapulver (edelsüß)','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Kartoffeln, Hack und Käse in einer Rolle, die beim Aufschneiden aussieht wie vom Profi. Der Trick: Dünne Kartoffelscheiben liegen wie Dachziegel auf dem Blech, der Käse verbindet sie beim Backen zu einer Platte. Dann füllen, aufrollen, noch einmal in den Ofen. {k} kcal und {p} g Eiweiß pro Scheibe statt 480 mit gemischtem Hack, Schmand und Gouda!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen. Die Kartoffeln schälen und in etwa 2 mm dünne Scheiben hobeln.',
            'Die Scheiben wie Dachziegel zu einem Rechteck (etwa 30 × 35 cm) legen, salzen, mit dem Käse bestreuen und 25–30 Minuten goldbraun backen.',
            'Hack, gewürfelte Zwiebel und Knoblauch ohne extra Fett krümelig und gar braten, mit Paprikapulver, Salz und Pfeffer würzen.',
            'Die Kartoffelplatte 5 Minuten abkühlen lassen, mit Frischkäse und Muskat bestreichen, Hack und Spinat darauf verteilen.',
            'Mit Hilfe des Backpapiers fest aufrollen, 10–15 Minuten weiterbacken, kurz ruhen lassen und in 6 Scheiben schneiden.'],
  schluss='',hook='Kartoffeln mal ganz anders: als gefüllte Rolle 🥔',frage='Kartoffelrolle: mit Hack oder mit Lachs?',tags='#kartoffelrolle #hackfleisch #ofengericht #familienessen #fitmitkev',
  oben=['Kartoffeln mal anders?','Als gefüllte Rolle!'],anfang='F',
  sprecher='Kartoffeln mal ganz anders, als gefüllte Rolle. Scheiben mit Käse backen, Frischkäse, Hack und Spinat darauf, aufrollen, noch mal backen. Eine Scheibe hat nur {k} Kalorien.')
R['LeberkaeseBlech']=dict(key='LeberkaeseBlech',titel='Frikadellen vom Blech mit Käsekruste',portion='pro Stück',anzahl=12,vs=330,menge='12 Stücke, Backblech 20 × 30 cm',
  zutaten=[Z('800 g','Rinderhack (mager)','','hack',800),Z('1 Stück','rote Paprika','','paprika_st',st=1),Z('1 Stück','gelbe Paprika','','paprika_st',st=1),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('2 Stück','Eier','','ei',st=2),Z('60 g','Semmelbrösel','','semmelbroesel',60),Z('150 g','geriebener Käse light','','reibekaese',150)],
  ex=['1 EL Senf','2 TL Paprikapulver (edelsüß)','2 TL Salz, Pfeffer'],exnut=[],
  intro='Frikadellen einzeln formen und portionsweise braten kostet Zeit und viel Öl. Hier kommt die ganze Masse auf einmal aufs Blech, gart im Ofen und bekommt obendrauf eine goldbraune Käsekruste. Paprika und Zwiebel halten das Hack saftig: {k} kcal und {p} g Eiweiß pro Stück statt 330 für die Frikadelle aus gemischtem Hack mit Käse!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein kleines Blech oder eine große Form mit Backpapier auslegen.',
            'Paprika und Zwiebel fein würfeln. Mit Hack, Eiern, Semmelbröseln, Senf, Paprikapulver, Salz und Pfeffer gründlich verkneten.',
            'Die Masse gleichmäßig aufs Blech drücken und 15 Minuten backen.',
            'Den Käse darüberstreuen und 10–15 Minuten weiterbacken, bis das Hack durchgegart und der Käse goldbraun ist. In 12 Stücke schneiden.'],
  schluss='Schmeckt auch kalt aufs Brot.',hook='Frikadellen formen? Brauchst du nicht 🧀',frage='Frikadellen: warm mit Kartoffeln oder kalt aufs Brot?',tags='#frikadellen #hackfleisch #ofengericht #abendessen #fitmitkev',
  oben=['Frikadellen formen?','Einfach ab aufs Blech!'],anfang='D',
  sprecher='Frikadellen formen? Brauchst du nicht. Hack mit Ei, Paprika und Zwiebel mischen, aufs Blech drücken, Käse darüber, goldbraun backen. Ein Stück hat nur {k} Kalorien.')
R['FetaHaeppchen']=dict(key='FetaHaeppchen',titel='Feta-Häppchen im Schinkenmantel',portion='pro Stück',anzahl=24,vs=80,menge='24 Stück, Backblech',
  zutaten=[Z('400 g','Feta light','','feta',400),Z('24 Scheiben','Lachsschinken (dünn, zusammen ca. 200 g)','','lachsschinken',200),Z('1 EL','Honig','','honig',20)],
  ex=['Pfeffer'],exnut=[],
  intro='Drei Zutaten, ein Blech, und die Platte ist schneller leer, als du nachlegen kannst. Der Feta wird im Ofen weich, der Schinken außen knusprig, und der Honig macht das Salzige rund. Mit Lachsschinken und Feta light: {k} kcal und {p} g Eiweiß pro Stück statt 80 mit Bacon und normalem Feta!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Den Feta trocken tupfen und in 24 Würfel schneiden.',
            'Jeden Würfel fest in eine Scheibe Schinken wickeln und mit der Naht nach unten aufs Blech setzen.',
            '12–15 Minuten backen, bis der Schinken knusprig ist. Mit Honig beträufeln, pfeffern und warm servieren.'],
  schluss='',hook='Drei Zutaten, und die Platte ist sofort leer 🧀',frage='Feta-Häppchen: mit Honig oder ohne?',tags='#feta #fingerfood #snack #schnellerezepte #fitmitkev',
  oben=['Nur 3 Zutaten?','Die sind sofort weg!'],anfang='D',
  sprecher='Nur drei Zutaten, und die Platte ist sofort leer. Feta würfeln, in Schinken wickeln, knusprig backen, etwas Honig darüber. Ein Häppchen hat nur {k} Kalorien.')
R['GebrateneNudeln']=dict(key='GebrateneNudeln',titel='Gebratene Nudeln mit Ofen-Backhähnchen',portion='pro Portion',anzahl=4,vs=850,menge='4 Portionen',
  zutaten=[Z('480 g','Hähnchenbrustfilet','','haehnchen',480),Z('3 Stück','Eier','','ei',st=3),Z('50 g','Semmelbrösel','','semmelbroesel',50),Z('200 g','Mie-Nudeln','','mienudeln',200),Z('2 Stück','Karotten','','karotten',200),Z('200 g','Weißkohl','','weisskohl',200),Z('5 EL','Sojasoße','','sojasauce',75),Z('1 EL','Öl','','oel',12)],
  ex=['4 Frühlingszwiebeln','1 Zehe Knoblauch','1 TL Paprikapulver, Salz, Pfeffer'],exnut=[],
  intro='Gebratene Nudeln mit Backhähnchen, wie du sie vom Asia-Imbiss kennst. Der Unterschied: Das Hähnchen wird im Ofen knusprig statt in der Fritteuse, und für die Nudeln reicht ein Esslöffel Öl. Dazu viel Gemüse und Ei: {k} kcal und {p} g Eiweiß pro Portion statt 850 aus der Box!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Das Hähnchen flach drücken, würzen, in 1 verquirltem Ei und dann in den Semmelbröseln wenden. Auf Backpapier 20–25 Minuten knusprig und durch backen.',
            'Die Nudeln nach Packung garen und abgießen. Karotten und Weißkohl in feine Streifen schneiden, Frühlingszwiebeln in Ringe.',
            'Das Öl in einer großen Pfanne oder im Wok erhitzen, Gemüse und Knoblauch 4 Minuten scharf anbraten. Zur Seite schieben, 2 Eier hineinschlagen und stocken lassen.',
            'Nudeln und Sojasoße dazugeben und 2 Minuten kräftig braten. Das Hähnchen in Streifen schneiden und darauflegen.'],
  schluss='',hook='Gebratene Nudeln wie vom Asia-Imbiss 🍜',frage='Gebratene Nudeln: mit Hähnchen oder nur mit Gemüse?',tags='#gebratenenudeln #asiatisch #hähnchen #schnellerezepte #fitmitkev',
  oben=['Asia-Nudeln','lieber selber machen?'],anfang='F',
  sprecher='Gebratene Nudeln wie vom Asia-Imbiss. Hähnchen im Ofen knusprig backen, Gemüse und Ei scharf anbraten, Nudeln und Sojasoße dazu. Eine Portion hat nur {k} Kalorien.')
R['GriessKuchen']=dict(key='GriessKuchen',titel='Grießbrei-Kuchen mit heißen Kirschen',portion='pro Stück',anzahl=12,vs=320,menge='12 Stücke, Form 20 × 30 cm',
  zutaten=[Z('1 Liter','Milch (1,5 %)','','milch',1000),Z('150 g','Weichweizengrieß','','griess',150),Z('250 g','Magerquark','','quark',250),Z('3 Stück','Eier','','ei',st=3),Z('1 Glas','Sauerkirschen (350 g Abtropfgewicht)','','sauerkirschen_glas',350),Z('20 g','Speisestärke','','speisestaerke',20)],
  ex=['100 g Erythrit','2 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Warmer Grießbrei mit Kirschen, so kennen ihn viele aus der Kindheit. Hier wird er im Ofen zum Kuchen: innen weich und cremig, oben leicht goldbraun, und die heißen Kirschen laufen an den Seiten herunter. Er braucht keinen Boden und keine Butter: {k} kcal pro Stück statt 320 für Grießkuchen mit Butter und Sahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Form (20 × 30 cm) leicht fetten.',
            'Die Milch mit Süße, Vanille und Salz aufkochen. Den Grieß einrieseln lassen, 2 Minuten unter Rühren köcheln und 10 Minuten abkühlen lassen.',
            'Quark und Eier glatt unterrühren, in die Form gießen und 35–40 Minuten goldbraun backen. Abkühlen lassen, dann wird er schnittfest.',
            'Die Kirschen mit 150 ml Saft aufkochen. Die Stärke mit 3 EL Saft glatt rühren, einrühren, kurz köcheln und heiß über den Kuchen geben.'],
  schluss='',hook='Grießbrei von früher, jetzt als Kuchen 🍒',frage='Grießbrei: mit Kirschen oder mit Zimt?',tags='#grießbrei #grießkuchen #kirschen #backen #fitmitkev',
  oben=['Grießbrei von früher?','Jetzt als Kuchen!'],anfang='F',
  sprecher='Grießbrei von früher, jetzt als Kuchen. Grießbrei kochen, Quark und Eier unterrühren, in die Form gießen, backen, heiße Kirschen darüber. Ein Stück hat nur {k} Kalorien.')
R['KaeseRitter']=dict(key='KaeseRitter',titel='Arme Ritter mit Schinken und Käse',portion='pro Toast',anzahl=4,vs=560,menge='4 gefüllte Toasts',
  zutaten=[Z('8 Scheiben','Toastbrot','','toast',200),Z('4 Scheiben','magerer Kochschinken','','kochschinken',120),Z('4 Scheiben','Käse light','','kaesescheiben',100),Z('3 Stück','Eier','','ei',st=3),Z('100 ml','Milch (1,5 %)','','milch',100),Z('1 EL','Öl','','oel',12)],
  ex=['1 TL Senf','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Arme Ritter kennen die meisten süß mit Zimt. Herzhaft sind sie mindestens genauso gut: außen goldbraun, innen Schinken und Käse, der beim Auseinanderziehen lange Fäden zieht. Ideal, wenn der Toast schon etwas trocken ist: {k} kcal und {p} g Eiweiß pro gefülltem Toast statt 560 mit viel Butter und Gouda!',
  schritte=['4 Scheiben Toast dünn mit Senf bestreichen, mit Schinken und Käse belegen, die übrigen Scheiben daraufsetzen und fest andrücken. Diagonal halbieren.',
            'Eier, Milch, Salz, Pfeffer und Muskat in einem tiefen Teller verquirlen.',
            'Die Dreiecke von beiden Seiten durch die Eiermilch ziehen, bis sie sich vollgesogen haben.',
            'Das Öl in einer beschichteten Pfanne verteilen und die Toasts bei mittlerer Hitze 3–4 Minuten pro Seite goldbraun braten.'],
  schluss='Dazu passt ein grüner Salat.',hook='Toast übrig? Mach Arme Ritter mit Käse daraus 🧀',frage='Arme Ritter: herzhaft mit Käse oder süß mit Zimt?',tags='#armeritter #toast #resteverwertung #abendessen #fitmitkev',
  oben=['Toast übrig?','Mach das mit Käse!'],anfang='F',
  sprecher='Toast übrig? Mach Arme Ritter mit Käse daraus. Schinken und Käse darauf, zuklappen, durch die Eiermilch ziehen und goldbraun braten. Ein Toast hat nur {k} Kalorien.')
R['ThunfischNudelauflauf']=dict(key='ThunfischNudelauflauf',titel='Thunfisch-Nudelauflauf mit Mais und Erbsen',portion='pro Portion',anzahl=5,vs=690,menge='5 Portionen, Auflaufform',
  zutaten=[Z('250 g','Penne','','nudeln',250),Z('2 Dosen','Thunfisch im eigenen Saft (zusammen 280 g Abtropfgewicht)','','thunfisch',280),Z('1 Dose','Mais (140 g Abtropfgewicht)','','mais',140),Z('150 g','Erbsen (TK)','','erbsen',150),Z('400 ml','Milch (1,5 %)','','milch',400),Z('150 g','Frischkäse light','','frischkaese',150),Z('20 g','Speisestärke','','speisestaerke',20),Z('120 g','geriebener Käse light','','reibekaese',120)],
  ex=['1 TL Senf','1 TL Gemüsebrühe-Pulver','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Alles dafür steht oft schon im Vorratsschrank: Nudeln, Thunfisch, Mais und Erbsen. Dazu eine cremige Soße aus Milch und Frischkäse, Käse obendrauf und ab in den Ofen. Sie wird ohne Sahne richtig sämig: {k} kcal und {p} g Eiweiß pro Portion statt 690 mit Sahne und Thunfisch in Öl!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Penne 2 Minuten kürzer als auf der Packung kochen und abgießen.',
            'Thunfisch und Mais abtropfen lassen und mit den Nudeln und den Erbsen in einer Auflaufform mischen.',
            'Die Stärke in 4 EL kalter Milch glatt rühren. Restliche Milch mit Frischkäse, Senf und Brühe aufkochen, die Stärke einrühren, 1 Minute köcheln, würzen und darübergießen.',
            'Mit dem Käse bestreuen und 20–25 Minuten goldbraun backen.'],
  schluss='',hook='Thunfisch in der Dose? Ab in den Auflauf 🍝',frage='Nudelauflauf: mit Thunfisch oder mit Schinken?',tags='#thunfisch #nudelauflauf #auflauf #familienessen #fitmitkev',
  oben=['Thunfisch in der Dose?','Ab in den Auflauf!'],anfang='D',
  sprecher='Thunfisch in der Dose? Ab in den Auflauf. Mit Nudeln, Mais und Erbsen mischen, Soße und Käse darüber, goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['BlumenkohlGanz']=dict(key='BlumenkohlGanz',titel='Ganzer Blumenkohl mit Käse überbacken',portion='pro Portion',anzahl=4,vs=490,menge='4 Portionen, Auflaufform',
  zutaten=[Z('1 Stück','Blumenkohl (ca. 1 kg)','','blumenkohl',900),Z('400 ml','Milch (1,5 %)','','milch',400),Z('100 g','Frischkäse light','','frischkaese',100),Z('25 g','Speisestärke','','speisestaerke',25),Z('150 g','magerer Kochschinken','','kochschinken',150),Z('120 g','geriebener Käse light','','reibekaese',120)],
  ex=['1 TL Gemüsebrühe-Pulver','Salz, Pfeffer, 1 Prise Muskat'],exnut=[],
  intro='Ein ganzer Blumenkohl aus dem Ofen macht auf dem Tisch richtig etwas her und ist einfacher als gedacht: vorkochen, Soße darüber, Schinken und Käse darauf, fertig. Die Soße wird mit Milch, Frischkäse und Stärke cremig, ganz ohne Sahne und Mehlschwitze: {k} kcal und {p} g Eiweiß pro Portion statt 490 mit Sahnesoße und Gouda!',
  schritte=['Vom Blumenkohl die Blätter und den Strunk entfernen. Im Ganzen in Salzwasser 15 Minuten kochen und gut abtropfen lassen.',
            'Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und den Blumenkohl in eine Auflaufform setzen.',
            'Die Stärke in 4 EL kalter Milch glatt rühren. Restliche Milch mit Frischkäse und Brühe aufkochen, die Stärke einrühren, 1 Minute köcheln, würzen und über den Blumenkohl gießen.',
            'Den Schinken würfeln, mit dem Käse darüberstreuen und 25–30 Minuten goldbraun überbacken. Wie eine Torte aufschneiden.'],
  schluss='Dazu passen Kartoffeln.',hook='Blumenkohl im Ganzen? Ab in den Ofen damit 🧀',frage='Blumenkohl: mit Käse überbacken oder mit Semmelbröseln?',tags='#blumenkohl #überbacken #ofengericht #gemüse #fitmitkev',
  oben=['Blumenkohl im Ganzen?','Ab in den Ofen!'],anfang='D',
  sprecher='Blumenkohl im Ganzen? Ab in den Ofen. Vorkochen, cremige Soße darüber gießen, Käse und Schinken darauf, goldbraun überbacken. Eine Portion hat nur {k} Kalorien.')
sys.path.insert(0,T+'testreels'); import tr0301r
_p=dict(tr0301r.R['PizzaBaguettes']); _p.update(tags=_p['igtags'],anfang='D'); R['PizzaBaguettes']=_p   # Video fertig: HF reels0301/PizzaBaguettes_D.mp4
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','höfliche menschen','weihnacht','advent','plätzchen','silvester')
def klar(s): return s
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']; sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)
    oben=[z.format(k=k) for z in r['oben']]
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    t4=r['tags'].split(); tags4=' '.join(t4[:3]+t4[-1:])
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")+f"\n\n{r['tags']}"
    fb=schutz.beitrag(f"{r['hook']} {vgl}\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags4}")
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    yt_titel=f"{r['titel']} – nur {k} kcal {lab} #shorts"
    yt=f"{r['hook']} {vgl}\n\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}\n\n{r['tags']} #shorts"
    low=(ig+fc+fb+' '+yt+yt_titel+sp+' '.join(oben)).lower()
    for w in VERBOTEN: assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(rf'\b{w}\b',low),(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc+fb), key
    assert len(ig)<=2200,(key,len(ig)); assert len(yt_titel)<=100,(key,len(yt_titel)); assert r['vs']>k and k<=500, key
    assert all(len(z)<=26 for z in oben),(key,oben)
    out[key]=dict(anfang=r['anfang'],titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,vs=r['vs'],portion=lab,sprecher=sp,oben=oben,hook=r['hook'],frage=r['frage'],tags=r['tags'],fb=fb,fc=fc,ig=ig,yt_titel=yt_titel,yt=yt)
if __name__=='__main__':
    json.dump(out,open('/home/claude/ws/extra2812/repo_wartet/trextra_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| FB',len(v['fb']),'IG',len(v['ig']),'YT',len(v['yt_titel']),'|',len(v['sprecher'].split()),'W |',v['sprecher'])
