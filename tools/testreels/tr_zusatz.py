# -*- coding: utf-8 -*-
# Zusätzliche Probe-Reels für Fr 25.12. und Sa 26.12.2026 (Kev 23.12., 14:21: „Go“ zu 0 Credits): Texte und Rezepte.
#   HITS   = ältere eigene Reels, die gut liefen, aber noch nie als Probe-Reel (letzter Lauf auf Instagram vor mindestens 14 Tagen); neu geschnitten, neuer Anfang, neue Texte.
#   SAMMEL = mehrere Gerichte in einem Reel (kurze Sätze aus vorhandenen Aufnahmen), Text mit allen Rezepten in Kurzform.
# Die dritten Schnitte (Fassung G) nutzen die Texte aus tr2512/tr2612.
# "sprecher" ist der wirklich gesprochene Text der alten Tonspur (Wort für Wort, für Untertitel und Ausrichtung).
# Die Kalorien müssen zur gesprochenen Zahl passen (SOLL). Gleiches Format und gleiche Prüfungen wie tr2612.py.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'weisse_schoko':(550,6,58,32)}.items(): NUT.setdefault(k,v)
R={}
# ---------------- Fr 25.12. ----------------
R['CheeseburgerKuchen']=dict(titel='Cheeseburger-Kuchen aus der Form',portion='pro Stück',anzahl=8,vs=650,menge='8 Stücke, Auflaufform 20 × 30 cm',
  zutaten=[Z('200 g','Dinkelmehl','','dinkelmehl',200),Z('125 g','Magerquark','','quark',125),Z('500 g','Rinderhack (mager)','','hack',500),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('1 EL','Tomatenmark','','tomatenmark',15),
           Z('2 Stück','Eier','','ei',st=2),Z('150 g','Skyr','','skyr',150),Z('1 EL','Senf','','senf',15),Z('4 Stück','Gewürzgurken','','gurken',120),Z('80 g','Reibekäse light','','reibekaese',80)],
  ex=['2 EL Öl, 1 TL Backpulver, 3 EL Wasser','Paprikapulver, Salz, Pfeffer'],exnut=[[144,0,0,16]],
  intro='Burger für alle auf einmal, ohne dass du am Herd stehst und Brötchen belegst: Hack, Gewürzgurken, Senf und Käse kommen auf einen Teig aus Mehl und Quark und backen in einer Form. Schmeckt auch kalt, zum Beispiel am nächsten Tag aus der Brotdose. {k} kcal und {p} g Eiweiß pro Stück statt 650 für einen Cheeseburger vom Drive-in!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Mehl, Quark, Öl, Backpulver, Wasser und eine Prise Salz verkneten und in eine Auflaufform (20 × 30 cm) mit Backpapier drücken, dabei einen kleinen Rand formen.',
            'Die Zwiebel würfeln und mit dem Hack in einer beschichteten Pfanne krümelig braten. Tomatenmark kurz mitrösten, kräftig würzen und auf dem Teig verteilen.',
            'Eier, Skyr und Senf verquirlen und darübergießen. Gurken in Scheiben schneiden, darauflegen und den Käse darüberstreuen.',
            '30–35 Minuten backen, bis der Guss fest und der Käse goldbraun ist. 10 Minuten ruhen lassen und in 8 Stücke schneiden.'],
  hook='Lust auf Burger? Ab in die Form 🍔',frage='Cheeseburger: mit Gurke oder ohne?',igtags='#cheeseburger #burgerkuchen #ofengericht #partyrezept #fitmitkev',
  sprecher='Cheeseburger als Kuchen. Schau dir dieses Stück an. Hack mit Zwiebeln drauf, dann ein Guss aus Ei, Skyr und Senf. Gurken und Käse obendrauf, ab in den Ofen. Nur {k} Kalorien pro Stück.')
R['Gewuerzkuchen']=dict(titel='Omas Gewürzkuchen vom Blech',portion='pro Stück',anzahl=16,vs=300,menge='16 Stücke, Blech 30 × 40 cm',
  zutaten=[Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('200 g','Skyr','','skyr',200),Z('3 Stück','Eier','','ei',st=3),Z('100 g','Erythrit','','erythrit',100),Z('100 g','Apfelmus','','apfelmus',100),Z('20 g','Backkakao','','kakao',20),
           Z('3 TL','Lebkuchengewürz','','lebkuchengewuerz',8),Z('80 g','Zartbitterschokolade','','schokolade',80)],
  ex=['1 Päckchen Backpulver','1 Prise Salz'],exnut=[],
  intro='Die angebrochene Tüte Lebkuchengewürz muss nicht bis zum nächsten Winter im Schrank liegen: In Omas Gewürzkuchen ist sie genau richtig. Apfelmus und Skyr machen ihn saftig, obendrauf kommt eine dünne Schicht Schokolade. {k} kcal und {p} g Eiweiß pro Stück statt 300 für den Gewürzkuchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Eier mit dem Erythrit schaumig schlagen, dann Skyr und Apfelmus unterrühren.',
            'Mehl, Kakao, Lebkuchengewürz, Backpulver und Salz mischen und unterheben.',
            'Auf ein Blech (30 × 40 cm) mit Backpapier streichen, 20–25 Minuten backen und auskühlen lassen.',
            'Die Schokolade schmelzen, darüberstreichen, fest werden lassen und in 16 Stücke schneiden.'],
  hook='Lebkuchengewürz übrig? Ab in den Kuchen 😍',frage='Gewürzkuchen: mit Schokolade oder mit Zuckerguss?',igtags='#gewürzkuchen #blechkuchen #lebkuchengewürz #resteverwertung #fitmitkev',
  sprecher='Omas Gewürzkuchen vom Blech, saftig durch Apfelmus und Skyr. Eier schaumig schlagen, Skyr und Apfelmus rein, dann Mehl, Kakao und Lebkuchengewürz. Aufs Blech und 20 Minuten backen. Schokolade drüber. Ein Stück hat nur {k} Kalorien.')
R['PuddingStreusel']=dict(titel='Pudding-Streuselkuchen vom Blech',portion='pro Stück',anzahl=12,vs=420,menge='12 Stücke, Blech 25 × 35 cm',
  zutaten=[Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('650 g','Skyr','','skyr',650),Z('1 Stück','Ei','','ei',st=1),Z('90 g','Erythrit','','erythrit',90),Z('500 ml','Milch (1,5 %)','','milch',500),Z('2 Päckchen','Vanillepudding-Pulver','','puddingpulver',74)],
  ex=['1 TL Backpulver'],exnut=[],
  intro='Unten ein dünner Boden, in der Mitte eine dicke Schicht Vanillepudding und obendrauf goldene Streusel: So kennt man Streuselkuchen vom Bäcker. Meiner kommt ohne Hefe aus, und den Pudding strecke ich mit Skyr, das macht ihn frisch und leicht. {k} kcal und {p} g Eiweiß pro Stück statt 420!',
  schritte=['Aus Puddingpulver, Milch und 30 g Erythrit einen Pudding kochen, etwas abkühlen lassen und 450 g Skyr unterrühren.',
            '150 g Mehl, 150 g Skyr, Ei, 30 g Erythrit und Backpulver verkneten, auf einem kleinen Blech (25 × 35 cm) mit Backpapier ausrollen und den Pudding daraufstreichen.',
            '100 g Mehl, 30 g Erythrit und 50 g Skyr mit den Fingern zu Streuseln verreiben und darüberstreuen.',
            'Bei 180 °C Ober-/Unterhitze 35–40 Minuten goldbraun backen und komplett auskühlen lassen, dann wird er schnittfest.'],
  hook='Lust auf Streuselkuchen? Ab aufs Blech 😍',frage='Streuselkuchen: mit Pudding oder lieber mit Obst?',igtags='#streuselkuchen #puddingkuchen #blechkuchen #backen #fitmitkev',
  sprecher='Pudding-Streuselkuchen vom Blech. Nur {k} Kalorien pro Stück. Der Pudding ist mit Skyr gestreckt.')
R['MiniMarmor']=dict(titel='Mini-Marmorkuchen nur für dich',portion='pro Kuchen',anzahl=1,vs=650,menge='1 Kuchen, Glasform 15 × 10 cm',
  zutaten=[Z('40 g','Zarte Haferflocken','','haferflocken',40),Z('100 g','Skyr','','skyr',100),Z('1 Stück','Ei','','ei',st=1),Z('15 g','Erythrit','','erythrit',15),Z('8 g','Backkakao','','kakao',8)],
  ex=['½ TL Backpulver','1 TL Vanilleextrakt'],exnut=[],
  intro='Ein ganzer Marmorkuchen steht drei Tage herum und ruft ständig nach dir? Dann back nur einen kleinen: hell und dunkel marmoriert wie bei Oma, saftig aus Haferflocken und Skyr und in 5 Minuten gerührt. {k} kcal und {p} g Eiweiß für den ganzen Kuchen statt 650 für zwei Stück Marmorkuchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, Skyr, Ei, Erythrit, Backpulver und Vanille verrühren.',
            'Die Hälfte in eine gefettete Glasform (15 × 10 cm) füllen. Den Rest mit dem Kakao verrühren, daraufgeben und mit einem Stäbchen spiralförmig durchziehen.',
            '20–22 Minuten backen, 10 Minuten abkühlen lassen, aus der Form lösen und lauwarm oder kalt genießen.'],
  hook='Ganzer Kuchen zu viel? Back nur einen kleinen 🤤',frage='Marmorkuchen: lieber das helle oder das dunkle Stück?',igtags='#marmorkuchen #minikuchen #nurfürdich #backen #fitmitkev',
  sprecher='Marmorkuchen wie bei Oma, nur für dich. Haferflocken, Skyr, Ei und Vanille verrühren. Die Hälfte in die Form, den Rest mit Kakao drauf. Einmal durchziehen, 20 Minuten backen. Der ganze Kuchen nur {k} Kalorien.')
R['PinguiBowl']=dict(titel='Pingui-Bowl nur für dich',portion='für die ganze Bowl',anzahl=1,vs=560,menge='1 Bowl, Form 15 × 10 cm',
  zutaten=[Z('1 Stück','Ei','','ei',st=1),Z('20 g','Dinkelmehl','','dinkelmehl',20),Z('10 g','Backkakao','','kakao',10),Z('25 g','Erythrit','','erythrit',25),Z('200 g','Skyr','','skyr',200),Z('15 g','Zartbitterschokolade','','schokolade',15)],
  ex=['½ TL Backpulver','1 TL Vanilleextrakt'],exnut=[],
  intro='Außen Schokolade, innen Milchcreme und Biskuit: Pingui lag bei vielen früher im Kühlschrank ganz vorne. Als Bowl hast du alle drei Schichten auf dem Löffel, und die Schokoschicht knackt beim ersten Stich. Kalt am besten: {k} kcal und {p} g Eiweiß für die ganze Bowl statt 560 für 4 Pingui!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Kakao, 15 g Erythrit, 50 g Skyr und Backpulver glatt rühren, in eine gefettete Form (15 × 10 cm) geben und 12 Minuten backen. Abkühlen lassen.',
            '150 g Skyr mit Vanille und 10 g Erythrit glatt rühren und dick auf den Biskuit streichen.',
            'Die Schokolade schmelzen, dünn über die Creme gießen und 30 Minuten kalt stellen, bis sie fest ist.'],
  hook='Lust auf Pingui? Ab in die Bowl 😍',frage='Pingui: Wer hat sie früher auch direkt aus dem Kühlschrank gegessen?',igtags='#pingui #bowl #nurfürdich #dessert #fitmitkev',
  sprecher='Pingui als Bowl, nur für dich. Unten Schoko-Biskuit, dann dicke Milchcreme aus Skyr und obendrauf eine knackige Schokoschicht. Die ganze Bowl hat nur {k} Kalorien.')
# ---------------- Sa 26.12. ----------------
R['DoenerBlech']=dict(titel='Döner-Kartoffeln vom Blech',portion='pro Portion',anzahl=4,vs=900,menge='4 Portionen, 1 Backblech',
  zutaten=[Z('800 g','Kartoffeln','','kartoffeln',800),Z('500 g','Hähnchenbrust','','haehnchen',500),Z('200 g','Skyr','','skyr',200),Z('150 g','Eisbergsalat','','eisbergsalat',150),Z('2 Stück','Tomaten','','tomate',200),Z('1 Stück','Rote Zwiebel','','zwiebel',st=1)],
  ex=['2 EL Döner- oder Gyrosgewürz','1 EL Öl, 1 TL Paprikapulver','1 Zehe Knoblauch','Salz, Pfeffer'],exnut=[[90,0,0,10]],
  intro='Alles, was in einen Döner gehört, nur auf knusprigen Ofenkartoffeln statt im Brot: gewürztes Hähnchen, Salat, Tomate, Zwiebel und eine Knoblauchsoße aus Skyr. Kartoffeln und Fleisch backen auf einem Blech, in der Zeit schneidest du den Rest. {k} kcal und {p} g Eiweiß pro Portion statt 900 für den Dönerteller mit Pommes!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Die Kartoffeln in 2 cm große Würfel schneiden, mit der Hälfte vom Öl, Paprikapulver und Salz mischen und auf einem Blech mit Backpapier 15 Minuten backen.',
            'Die Hähnchenbrust in dünne Streifen schneiden, mit dem Gewürz und dem restlichen Öl mischen, dazugeben und alles weitere 15 Minuten backen, bis die Kartoffeln goldbraun sind.',
            'Den Skyr mit gepresstem Knoblauch, Salz, Pfeffer und 2–3 EL Wasser glatt rühren. Salat, Tomaten und Zwiebel klein schneiden.',
            'Alles auf dem heißen Blech verteilen und die Soße darübergeben.'],
  hook='Lust auf Döner? Ab aufs Blech 🤗',frage='Döner: mit Knoblauchsoße, Kräutersoße oder scharf?',igtags='#döner #blechgericht #kartoffeln #ofengericht #fitmitkev',
  sprecher='Döner vom Blech, ganz ohne Brot. Kartoffeln würfeln, würzen, aufs Blech. Hähnchen mit Dönergewürz dazu und ab in den Ofen. Skyr mit Knoblauch wird zur Soße. Salat, Tomate, Zwiebel drauf, nur {k} Kalorien.')
R['Mutzen']=dict(titel='Mutzen aus dem Ofen',portion='pro Stück',anzahl=20,vs=120,menge='20 Stück, 1 Backblech',
  zutaten=[Z('250 g','Magerquark','','quark',250),Z('2 Stück','Eier','','ei',st=2),Z('250 g','Dinkelmehl','','dinkelmehl',250),Z('70 g','Erythrit','','erythrit',70)],
  ex=['2 TL Backpulver','1 TL Zimt','1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Zu Silvester gehören bei vielen frisch gebackene Mutzen auf den Tisch. Meine kommen aus dem Ofen statt aus dem heißen Fett: fluffig durch Magerquark und noch warm in Zimt gewälzt. Der Teig ist in 5 Minuten gerührt. {k} kcal und {p} g Eiweiß pro Stück statt 120 für die frittierten vom Stand!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Quark, Eier, 50 g Erythrit, Vanille und Salz glatt rühren, dann Mehl und Backpulver unterrühren.',
            'Mit zwei Teelöffeln 20 kleine Häufchen auf ein Blech mit Backpapier setzen und 12–14 Minuten goldbraun backen (im Airfryer 8–10 Minuten).',
            '20 g Erythrit fein mahlen, mit dem Zimt mischen und die warmen Mutzen darin wälzen.'],
  hook='Lust auf Mutzen? Ab in den Ofen 🥰',frage='Mutzen oder Quarkbällchen: Was gibt es bei dir zu Silvester?',igtags='#mutzen #ohnefritteuse #silvester #quarkteig #fitmitkev',
  sprecher='Mutzen wie von der Kirmes, aber ohne Fritteuse. Quark, Eier und Vanille verrühren, Mehl und Backpulver dazu. Kleine Häufchen aufs Blech und ab in den Ofen. Noch warm in Zimt wälzen. Nur {k} Kalorien pro Stück.')
R['LotusTiramisu']=dict(titel='Lotus-Tiramisu aus der Form',portion='pro Stück',anzahl=12,vs=450,menge='12 Stücke, Form 16 × 24 cm',
  zutaten=[Z('29 Stück','Karamellkekse (Lotus)','','karamellkeks',st=29),Z('500 g','Magerquark','','quark',500),Z('500 g','Skyr','','skyr',500),Z('100 g','Karamellkeks-Creme (Lotus)','','karamellkekscreme',100),Z('60 g','Erythrit','','erythrit',60)],
  ex=['150 ml kalter Kaffee','2 EL Milch (für den Guss)'],exnut=[[14,1,1.5,0.5]],
  intro='Für das Silvester-Dessert muss niemand am Herd stehen: Karamellkekse kurz in Kaffee tauchen, mit dicker Creme schichten und einen Guss aus Lotus-Creme darübergießen. Am besten schon am Tag vorher machen, dann ist es richtig durchgezogen. Mit Quark und Skyr statt Mascarpone und Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 450!',
  schritte=['Quark, Skyr, 50 g Karamellkeks-Creme und Erythrit glatt rühren.',
            '12 Kekse kurz in den Kaffee tauchen und in eine Form (16 × 24 cm) legen. Die Hälfte der Creme daraufstreichen. Noch einmal 12 getauchte Kekse und die restliche Creme daraufgeben.',
            '50 g Karamellkeks-Creme mit der Milch kurz erwärmen, darübergießen und die Form schwenken, bis die Oberfläche glatt ist.',
            'Mit 3 ganzen und 2 zerbröselten Keksen belegen. Mindestens 4 Stunden kalt stellen und in 12 Stücke teilen.'],
  hook='Dessert für Silvester? Einfach schichten 😍',frage='Tiramisu: mit Lotus-Keksen oder klassisch mit Löffelbiskuits?',igtags='#lotustiramisu #tiramisu #silvester #ohnebacken #fitmitkev',
  sprecher='Lotus-Tiramisu aus der Form, cremig und ohne Backen. Kekse kurz in Kaffee tauchen, Creme aus Quark und Skyr darauf, noch eine Schicht. Obendrauf warme Lotus-Creme. Ein Stück hat nur {k} Kalorien.')
R['KaesekuchenOhneBoden']=dict(titel='Käsekuchen ohne Boden wie bei Oma',portion='pro Stück',anzahl=12,vs=290,menge='12 Stücke, Springform 26 cm',
  zutaten=[Z('750 g','Magerquark','','quark',750),Z('250 g','Skyr','','skyr',250),Z('4 Stück','Eier','','ei',st=4),Z('2 Päckchen','Vanillepudding-Pulver','','puddingpulver',74),Z('120 g','Erythrit','','erythrit',120)],
  ex=['1 Bio-Zitrone (Abrieb)','1 TL Backpulver'],exnut=[],
  intro='Kein Boden, kein Ausrollen, kein Vorbacken: Alles kommt in eine Schüssel, wird glatt gerührt und wandert in die Form. Heraus kommt ein hoher, cremiger Käsekuchen mit goldbrauner Oberfläche und einem Hauch Zitrone, so wie Oma ihn gebacken hat. {k} kcal und {p} g Eiweiß pro Stück statt 290 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen.',
            'Quark, Skyr, Eier, Puddingpulver, Erythrit, Backpulver und Zitronenabrieb glatt rühren und in die Form füllen.',
            '55–60 Minuten backen, bei leicht geöffneter Ofentür 30 Minuten abkühlen lassen und mindestens 3 Stunden kalt stellen. In 12 Stücke schneiden.'],
  hook='Käsekuchen ohne Boden? Alles in eine Schüssel 😍',frage='Käsekuchen: mit Boden oder ohne?',igtags='#käsekuchen #käsekuchenohneboden #wiebeioma #backen #fitmitkev',
  sprecher='Käsekuchen ohne Boden, so wie bei Oma. Quark, Skyr, Eier und Vanillepudding glatt rühren, in die Form und ab in den Ofen. Ein Stück hat nur {k} Kalorien statt 290.')
R['MilchschnitteBowl']=dict(titel='Milchschnitte-Bowl nur für dich',portion='für die ganze Bowl',anzahl=1,vs=470,menge='1 Bowl, Form 15 × 10 cm',
  zutaten=[Z('1 Stück','Ei','','ei',st=1),Z('10 g','Backkakao','','kakao',10),Z('15 g','Dinkelmehl','','dinkelmehl',15),Z('10 g','Erythrit','','erythrit',10),Z('130 g','Skyr','','skyr',130),Z('30 g','Frischkäse light','','frischkaese',30),Z('10 g','Honig','','honig',10)],
  ex=['½ TL Backpulver','etwas Vanille'],exnut=[],
  intro='Wie Milchschnitte aus dem Kühlregal, nur mit dem Löffel: unten saftiger Schoko-Biskuit, oben kühle Milchcreme mit einem Hauch Honig. Der Biskuit backt nur 12 Minuten, danach kurz kalt stellen und genießen. {k} kcal und {p} g Eiweiß für die ganze Bowl statt 470 für vier Milchschnitten!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Kakao, Mehl, Erythrit, 30 g Skyr und Backpulver glatt rühren, in eine gefettete Form (15 × 10 cm) füllen und 12 Minuten backen.',
            'Den Biskuit vollständig abkühlen lassen.',
            '100 g Skyr mit Frischkäse, Honig und Vanille cremig rühren, daraufstreichen, mit etwas Kakao bestäuben und 30 Minuten kalt stellen.'],
  hook='Lust auf Milchschnitte? Ab in die Bowl 😍',frage='Milchschnitte: Kennst du sie noch aus der Brotdose?',igtags='#milchschnitte #bowl #nurfürdich #dessert #fitmitkev',
  sprecher='Milchschnitte als Bowl, nur für dich. Unten saftiger Schoko-Biskuit, oben kühle Milchcreme aus Skyr mit einem Hauch Honig. Die ganze Bowl hat nur {k} Kalorien.')
R['WeisserKalterHund']=dict(titel='Weißer Kalter Hund mit Beeren',portion='pro Scheibe',anzahl=14,vs=330,menge='14 Scheiben, Kastenform 25 cm',
  zutaten=[Z('40 Stück','Butterkekse (ca. 220 g)','','butterkeks',st=40),Z('250 g','Skyr','','skyr',250),Z('150 g','Frischkäse light','','frischkaese',150),Z('80 g','Weiße Schokolade','','weisse_schoko',80),Z('40 g','Erythrit','','erythrit',40),
           Z('150 g','Himbeeren (frisch oder TK)','','himbeeren',150),Z('50 ml','Milch (1,5 %)','','milch',50)],
  ex=[],exnut=[],
  intro='Kalter Hund mal ganz in Weiß: Butterkekse, eine Creme aus Skyr, Frischkäse und weißer Schokolade und dazwischen Himbeeren. Ohne Backen und ohne Kokosfett, einfach schichten und über Nacht kalt stellen. Das macht ihn zum perfekten Kuchen für Gäste. {k} kcal und {p} g Eiweiß pro Scheibe statt 330 für eine Scheibe vom Original!',
  schritte=['Die weiße Schokolade mit der Milch über dem Wasserbad schmelzen. Skyr, Frischkäse und Erythrit glatt rühren und die Schokomilch zügig unterrühren.',
            'Eine Kastenform (25 cm) mit Frischhaltefolie auslegen. Abwechselnd Butterkekse, eine dünne Schicht Creme und Himbeeren einschichten, mit Creme abschließen und ein paar Himbeeren obenauf setzen.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen, stürzen und in 14 Scheiben schneiden.'],
  hook='Kalter Hund in Weiß? Mit Beeren noch besser 😍',frage='Kalter Hund: klassisch mit Schoko oder ganz in Weiß?',igtags='#kalterhund #ohnebacken #himbeeren #kekskuchen #fitmitkev',
  sprecher='Weißer Kalter Hund mit Beeren. Butterkekse, eine Creme aus Skyr und weißer Schokolade und Himbeeren schichten. Über Nacht kalt stellen. Nur {k} Kalorien pro Scheibe.')
SOLL={'CheeseburgerKuchen':265,'Gewuerzkuchen':110,'PuddingStreusel':155,'MiniMarmor':330,'PinguiBowl':400,'DoenerBlech':355,'Mutzen':60,'LotusTiramisu':195,'KaesekuchenOhneBoden':110,'MilchschnitteBowl':335,'WeisserKalterHund':135}
# ---------------- Sammel-Reels ----------------
RESTE='Wichtig bei Resten: Nimm nur, was durchgehend im Kühlschrank stand und höchstens 2 Tage alt ist, und mach es richtig heiß.'
SAMMEL={
 'ResteFest':dict(titel='5 Reste vom Fest, 5 neue Gerichte',kcal='120 bis 450',portion='pro Portion',
  sprecher='Wusstest du, dass übrige Klöße im Waffeleisen richtig knusprig werden? Braten übrig? Ab ins Brötchen. Püree übrig? Ab in die Pfanne. Nudeln übrig? Mach Pizza draus. Stollen übrig? Ab in die Pfanne.',
  text='''5 Reste vom Fest? 5 neue Gerichte 😍 Alle unter 500 kcal.

Rezept von Fitmitkev 💪

1️⃣ Kloß-Waffeln: 360 kcal pro Teller
2 Teller: 4 Klöße vom Vortag, 200 g Magerquark, 200 g Rotkohl, 1 TL Öl, Schnittlauch
Waffeleisen einölen, je 1 Kloß hinein, Deckel zu, 8 Minuten backen. Dazu Kräuterquark und warmer Rotkohl.

2️⃣ Braten-Burger: 450 kcal pro Stück
4 Stück: 4 Burgerbrötchen, 400 g Braten, 120 ml Bratensoße, 240 g Rotkohl, 160 g Skyr, 40 g Senf, 1 TL Honig
Braten zerzupfen und in der Soße heiß machen. Skyr, Senf und Honig verrühren, alles ins Brötchen schichten.

3️⃣ Püree-Taler: 120 kcal pro Stück
8 Stück: 500 g Püree, 1 Ei, 60 g Dinkelmehl, 100 g Mozzarella light, 2 TL Öl
Püree, Ei und Mehl verkneten und würzen. In jeden Taler 1 Würfel Mozzarella stecken, je Seite 4 Minuten braten.

4️⃣ Spaghetti-Pizza: 325 kcal pro Stück
4 Stück: 400 g gekochte Spaghetti, 2 Eier, 120 g Reibekäse light, 150 g passierte Tomaten, 80 g Kochschinken, 2 TL Öl
Nudeln, Eier und 50 g Käse mischen, 6 Minuten braten, wenden. Belegen und mit Deckel 5 Minuten weiterbraten.

5️⃣ Stollen aus der Pfanne: 320 kcal pro Scheibe mit Soße
4 Scheiben: 180 g Stollen, 3 Eier, 400 ml Milch, 10 g Butter, 15 g Vanillepudding-Pulver, 15 g Erythrit oder 10 g Zucker, Zimt
Scheiben in Eiern, 150 ml Milch und Zimt wenden und in Butter je Seite 3 Minuten braten. Aus dem Rest Vanillesoße kochen.

📌 Speicher dir die Rezepte hier gern ab, dann findest du sie jederzeit wieder.

'''+RESTE+'''

Bleib satt! 💪

Was ist bei euch übrig?''',igtags='#resteessen #resteverwertung #weihnachtsessen #schnellerezepte #fitmitkev'),
 'KuchenNurFuerDich':dict(titel='4 Kuchen nur für dich',kcal='335 bis 450',portion='für die ganze Bowl',
  sprecher='Spekulatius-Käsekuchen, nur für dich. Eine Zimtschnecke als Bowl, nur für dich. Milchschnitte als Bowl, nur für dich. Pingui als Bowl, nur für dich.',
  text='''Lust auf Kuchen? 4 Mal nur für dich 😍 Jeder unter 500 kcal.

Rezept von Fitmitkev 💪
Alle vier backst du in einer kleinen Form (15 × 10 cm) bei 180 °C Ober-/Unterhitze.

1️⃣ Spekulatius-Käsekuchen: 450 kcal
250 g Skyr, 1 Ei, 15 g Vanillepudding-Pulver, 20 g Erythrit oder 15 g Zucker, 4 Spekulatius
2 Spekulatius zerbröseln und in die Form drücken. Den Rest glatt rühren, darauf geben, 25 Minuten bei 170 °C backen. 1 Stunde kalt stellen, 2 Spekulatius darüberbröseln.

2️⃣ Zimtschnecke: 435 kcal
40 g zarte Haferflocken, 150 g Skyr, 1 Ei, 20 g Erythrit oder 15 g Zucker, ½ TL Backpulver, 2 TL Zimt, 8 g Butter, 30 g Frischkäse light
Haferflocken, 100 g Skyr, Ei, Backpulver und 15 g Erythrit verrühren. Butter, Zimt und 5 g Erythrit in Spiralen daraufgeben, 20 Minuten backen. Frischkäse und 50 g Skyr als Guss.

3️⃣ Milchschnitte: 335 kcal
1 Ei, 10 g Backkakao, 15 g Dinkelmehl, 10 g Erythrit oder 5 g Zucker, ½ TL Backpulver, 130 g Skyr, 30 g Frischkäse light, 10 g Honig
Ei, Kakao, Mehl, Erythrit, Backpulver und 30 g Skyr verrühren, 12 Minuten backen, abkühlen lassen. Den Rest als Creme daraufstreichen.

4️⃣ Pingui: 400 kcal
1 Ei, 20 g Dinkelmehl, 10 g Backkakao, 25 g Erythrit oder 20 g Zucker, ½ TL Backpulver, 200 g Skyr, 15 g Zartbitterschokolade
Biskuit wie bei Nummer 3 mit 50 g Skyr backen. 150 g Skyr mit 10 g Erythrit daraufstreichen, geschmolzene Schokolade darüber, kalt stellen.

📌 Speicher dir die Rezepte hier gern ab, dann findest du sie jederzeit wieder.

Bleib satt! 💪

Welchen machst du zuerst?''',igtags='#nurfürdich #minikuchen #bowl #milchschnitte #fitmitkev'),
 'ResteKueche':dict(titel='5 Reste aus der Küche, 5 neue Gerichte',kcal='105 bis 445',portion='pro Portion',
  sprecher='Kartoffelsalat übrig? Ab in den Ofen. Kloßteig übrig? Mach Gnocchi draus. Toast übrig? Ab ins Muffinblech. Bananen zu braun? Ab in die Pfanne. Plätzchen übrig? Ab auf die Beeren.',
  text='''Kühlschrank voller Reste? 5 neue Gerichte 😍 Alle unter 500 kcal.

Rezept von Fitmitkev 💪

1️⃣ Kartoffelsalat-Auflauf: 445 kcal pro Portion
4 Portionen: 800 g Kartoffelsalat ohne Mayo, 4 Geflügelwürstchen, 4 Eier, 150 g Skyr, 100 g Reibekäse light
Salat und Würstchen in eine Form geben, Eier und Skyr verquirlen, darüber, Käse drauf. 35 Minuten bei 180 °C.

2️⃣ Gnocchi aus Kloßteig: 435 kcal pro Portion
3 Portionen: 750 g Kloßteig, 30 g Dinkelmehl, 20 g Butter, 250 g Kirschtomaten, 40 g Parmesan
Teig und Mehl verkneten, Rollen formen, klein schneiden und in Butter goldbraun braten. Tomaten und Parmesan dazu.

3️⃣ Toast-Muffins: 210 kcal pro Stück
6 Stück: 6 Scheiben Toast, 6 Eier, 6 Scheiben Kochschinken, 50 g Reibekäse light, 1 TL Öl
Toast platt rollen und in ein geöltes Muffinblech drücken. Schinken und je 1 Ei hinein, Käse drauf. 15 Minuten bei 180 °C.

4️⃣ Bananen-Pancakes: 105 kcal pro Stück
8 Stück: 2 reife Bananen, 3 Eier, 50 g zarte Haferflocken, 1 TL Öl, dazu Himbeeren und Honig
Bananen zerdrücken, Eier und Haferflocken unterrühren, klein und dick ausbacken.

5️⃣ Plätzchen-Crumble: 315 kcal pro Portion mit Skyr
4 Portionen: 500 g TK-Beeren, 120 g Plätzchen, 40 g zarte Haferflocken, 15 g Butter, 10 g Speisestärke, 30 g Erythrit oder 20 g Zucker, 250 g Skyr
Beeren mit Stärke und Erythrit mischen. Plätzchen zerbröseln, mit Haferflocken und Butter daraufgeben. 25 Minuten bei 180 °C.

📌 Speicher dir die Rezepte hier gern ab, dann findest du sie jederzeit wieder.

'''+RESTE+'''

Bleib satt! 💪

Was bleibt bei dir am häufigsten übrig?''',igtags='#resteessen #resteverwertung #schnellerezepte #kochenmitresten #fitmitkev')}
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor','kein zucker','im glas ')
out={}
for key,r in R.items():
    r['key']=key; A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']; assert k==SOLL[key],(key,k,SOLL[key])
    sp=r['sprecher'].format(k=k,p=p); assert '!' not in sp, key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte'])); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
for key,s in SAMMEL.items():
    t=s['text']
    ig=schutz.beitrag(t)+f"\n\n{s['igtags']}"
    out[key]=dict(titel=s['titel'],kcal=s['kcal'],sprecher=s['sprecher'],ig=ig,fc='',vs=None,portion=s['portion'],hook=t.split('\n')[0],frage=t.rstrip().split('\n')[-1],igtags=s['igtags'])
for key,v in out.items():
    low=(v['ig']+v['fc']).lower()
    for w in VERBOTEN: assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',v['ig']+v['fc']), key
    assert len(v['ig'])<=2200,(key,len(v['ig']))
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr_zusatz_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v.get('eiweiss'),v.get('kh'),v.get('fett'),'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter')
