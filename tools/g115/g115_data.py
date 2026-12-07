# -*- coding: utf-8 -*-
# G115 – Di 8.12.2026, Test-Tag mit 10 Rezepten (Plan: „die stärksten Familien in neuer Variante“), dazu Mehrwert 17:45 und Buch-Rezept 20:15.
# Schon eingeplant und NICHT hier: 13:00 Weißer Samtkuchen (tools/us1, USA-Test), 19:15 Zimtschnecken-Skyr-Kuchen (von So 19:15 verschoben, Kev 6.12., 19:13).
# Auswahl nach Reichweite ÷ Tagesmitte (Metricool, 14.–24.11. und die letzten Tage; Zahlen nicht im Repo):
#   Glühweinkuchen            <- Rotweinkuchen (zweimal Tagesbester)
#   Marmorkuchen vom Blech    <- Marmorkuchen wie bei Oma (als Reel 517.000 Aufrufe); Apfel-Quarkbällchen verworfen (liefen am 1.12.)
#   Apfelkuchen ohne Mehl     <- Zitronen-/Orangen-/Schokokuchen ohne Mehl und Butter
#   Bratapfel-Käsekuchen      <- Käsekuchen ohne Boden (Spekulatius-Variante lief Mo)
#   Raclette-Brot (12:20)     herzhafter Weihnachtsmarkt-Klassiker, neu
#   Prasselkuchen (11:00)     TEST, komplett neu (Bäcker-Klassiker aus dem Osten)
# Wiederholer (zuletzt 21.11. bzw. 24.11., Rezept gleich, neues Foto, Text ohne die alte Formulierung zur Süße):
#   Schokomousse aus 4 Zutaten (g90/g101; jetzt in Schälchen statt Gläsern, Kev: kein Dessert im Glas), Milchreis mit Zimt (g91/g98)
# Buch-Rezept 20:15: Butterplätzchen zum Ausstechen (1 von 36 aus „Weihnachtsbäckerei in leicht“, Seite „Plätzchen & Lebkuchen · 10“), Werte fest (fix).
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G115'
NUT.setdefault('raclette_light',(255,30,0,15))
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
NEU=dict(
 Gluehweinkuchen=dict(key='Gluehweinkuchen', suess=True, hook='Duftet nach Weihnachtsmarkt:', titel=['GLÜHWEIN-','KUCHEN'], portion='pro Stück', anzahl=12, vs=350,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('200 g','Skyr','skyr','skyr',200), Z('3 Stück','Eier','eier','ei',st=3),
           Z('100 g','Erythrit','erythrit','erythrit',100), Z('150 ml','Glühwein','rotwein','gluehwein',150), Z('20 g','Backkakao','backkakao','kakao',20),
           Z('2 TL','Lebkuchengewürz','lebkuchengewuerz','zimt',0), Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50)],
  ex=['1 Päckchen Backpulver, Prise Salz','30 g Puder-Erythrit für den Guss'], exnut=[],
  intro='Mein Rotweinkuchen war zweimal der beliebteste Beitrag des Tages, jetzt kommt die Weihnachtsmarkt-Version: mit Glühwein und Lebkuchengewürz im Teig, gehackter Schokolade und einem Glühwein-Guss obendrauf. Mit Skyr statt Butter: {k} kcal und {p} g Eiweiß pro Stück statt 350 für ein Stück Glühweinkuchen vom Bäcker!',
  schritte=['Eier mit Erythrit 3 Minuten schaumig schlagen, Skyr und 125 ml Glühwein unterrühren.',
            'Mehl, Kakao, Lebkuchengewürz, Backpulver und eine Prise Salz mischen und unterheben. Die Schokolade grob hacken und unterrühren.',
            'In eine Kastenform (25 cm) mit Backpapier füllen und bei 175 °C Ober-/Unterhitze 45–50 Minuten backen (Stäbchenprobe). Auskühlen lassen.',
            'Puder-Erythrit mit 1–2 EL vom restlichen Glühwein zu einem dicken Guss rühren und über den Kuchen ziehen. In 12 Stücke schneiden.'],
  frage='Glühwein: lieber im Becher oder im Kuchen?', tags='#glühweinkuchen #kastenkuchen #weihnachtsmarkt #advent #fitmitkev',
  prompt="A dark chocolate loaf cake (German mulled wine cake) on a light wooden board"+HOLZ+"the top covered with a thin white icing glaze drizzled in lines, several slices cut in front showing the moist dark brown crumb with small dark chocolate pieces, one slice on a small white plate in front, one star anise, a cinnamon stick and a slice of orange beside the board, no glasses, no mugs."+P_END),
 MarmorBlech=dict(key='MarmorBlech', suess=True, hook='Wie bei Oma, nur vom Blech:', titel=['MARMORKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=280,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('120 g','Erythrit','erythrit','erythrit',120), Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300),
           Z('250 g','Skyr','skyr','skyr',250), Z('150 ml','Milch (1,5 %)','milch','milch',150), Z('60 ml','Öl','oel','oel',55),
           Z('25 g','Backkakao','backkakao','kakao',25), Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60)],
  ex=['1 Päckchen Backpulver, Prise Salz','1 TL Vanilleextrakt'], exnut=[],
  intro='Mein Marmorkuchen wie bei Oma war als Video der Renner, jetzt gibt es ihn vom Blech für die ganze Familie: heller und dunkler Teig ineinander gezogen, obendrauf ein dünner Schokoguss. Mit Skyr statt Butter: {k} kcal und {p} g Eiweiß pro Stück statt 280 für ein Stück Marmorkuchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Eier und Erythrit 4 Minuten schaumig schlagen. Skyr, 120 ml Milch, Öl und Vanille unterrühren, Mehl, Backpulver und eine Prise Salz unterheben.',
            'Die Hälfte des Teigs auf das Blech streichen. Unter den Rest Kakao und die übrige Milch rühren, in Klecksen darauf verteilen und mit einer Gabel spiralförmig durchziehen. 20–25 Minuten backen und auskühlen lassen.',
            'Die Schokolade schmelzen, dünn über den Kuchen streichen, fest werden lassen und in 20 Stücke schneiden.'],
  frage='Marmorkuchen: aus der Kastenform oder vom Blech?', tags='#marmorkuchen #blechkuchen #wiebeioma #backen #fitmitkev',
  prompt=BLECH+"a German marble sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, covered with a thin glossy dark chocolate glaze, cut into neat squares, two squares on a small white plate in front clearly showing the swirled light vanilla and dark chocolate marble crumb from the side, a few pieces of dark chocolate beside the plate."+P_END),
 ApfelOhneMehl=dict(key='ApfelOhneMehl', suess=True, hook='Saftig & nussig:', titel=['APFELKUCHEN','OHNE MEHL & BUTTER'], portion='pro Stück', anzahl=10, vs=330,
  zutaten=[Z('150 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',150), Z('3 Stück','Eier','eier','ei',st=3), Z('250 g','Skyr','skyr','skyr',250),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('2 Stück','Äpfel','aepfel','apfel',st=2), Z('1 TL','Backpulver','backpulver','backpulver',0),
           Z('1 TL','Zimt','zimt','zimt',0), Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20)],
  ex=['Prise Salz'], exnut=[],
  intro='Zitronenkuchen, Orangenkuchen, Schokokuchen: Eure Kuchen ohne Mehl und Butter laufen richtig gut, jetzt kommt der Klassiker dazu. Gemahlene Mandeln, Eier und Skyr als Teig, obendrauf Apfelspalten mit Zimt und Mandelblättchen. Alles in einer Schüssel gerührt: {k} kcal und {p} g Eiweiß pro Stück statt 330 für ein Stück Apfelkuchen vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (24 cm) mit Backpapier auslegen. Die Äpfel schälen, entkernen und in dünne Spalten schneiden.',
            'Eier und Erythrit 3 Minuten schaumig schlagen, den Skyr unterrühren. Gemahlene Mandeln, Backpulver, ½ TL Zimt und eine Prise Salz unterheben.',
            'Den Teig in die Form streichen, die Apfelspalten im Kreis darauflegen, mit dem restlichen Zimt und den Mandelblättchen bestreuen.',
            '40–45 Minuten backen (Stäbchenprobe), in der Form auskühlen lassen und in 10 Stücke schneiden.'],
  frage='Apfelkuchen: warm aus dem Ofen oder kalt am nächsten Tag?', tags='#apfelkuchen #ohnemehl #mandeln #backen #fitmitkev',
  prompt="A round golden almond apple cake about 4 cm tall on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top covered with thin apple slices arranged in a circle, dusted with cinnamon and sprinkled with golden flaked almonds, one slice cut out and lying on a small white plate in front showing the moist golden crumb from the side, one red apple beside the plate."+P_END),
 BratapfelKaese=dict(key='BratapfelKaese', suess=True, hook='Bratapfel trifft Käsekuchen:', titel=['BRATAPFEL-','KÄSEKUCHEN'], portion='pro Stück', anzahl=12, vs=340,
  zutaten=[Z('750 g','Magerquark','magerquark','quark',750), Z('250 g','Skyr','skyr','skyr',250), Z('4 Stück','Eier','eier','ei',st=4),
           Z('2 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',74), Z('110 g','Erythrit','erythrit','erythrit',110),
           Z('2 Stück','Äpfel','aepfel','apfel',st=2), Z('30 g','Rosinen','rosinen','rosinen',30), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=['1 TL Backpulver','20 g Mandelblättchen'], exnut=[(120,4.2,1,11)],
  intro='Mein Käsekuchen ohne Boden gehört zu euren Lieblingen, und Bratapfel geht im Advent immer. Also beides zusammen: cremige Quarkmasse, darauf Zimtäpfel mit Rosinen und Mandeln wie im Bratapfel. Kein Boden, alles in eine Schüssel: {k} kcal und {p} g Eiweiß pro Stück statt 340 für ein Stück Apfel-Käsekuchen vom Bäcker!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Die Äpfel schälen, würfeln und mit 1 TL Zimt, 10 g Erythrit und den Rosinen mischen.',
            'Quark, Skyr, Eier, Puddingpulver, das restliche Erythrit, Backpulver und 1 TL Zimt mit dem Schneebesen glatt rühren und in die Form füllen.',
            'Die Zimtäpfel mit den Rosinen darauf verteilen und mit den Mandelblättchen bestreuen. 55–60 Minuten backen.',
            'Im Ofen bei leicht geöffneter Tür 30 Minuten abkühlen lassen, mindestens 3 Stunden kalt stellen und in 12 Stücke schneiden.'],
  frage='Bratapfel: klassisch aus dem Ofen oder als Käsekuchen?', tags='#käsekuchen #bratapfel #ohneboden #advent #fitmitkev',
  prompt="A tall round German baked cheesecake without crust on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the golden top covered with soft cinnamon apple cubes, a few dark raisins and golden flaked almonds, one tall slice cut out and lying on a small white plate in front showing a thick creamy pale yellow filling all the way down with the apple layer on top, no crust, no base layer, one red apple and a cinnamon stick beside the plate."+P_END),
 RacletteBrot=dict(key='RacletteBrot', suess=False, hook='Wie vom Weihnachtsmarkt:', titel=['RACLETTE-BROT','AUS DEM OFEN'], portion='pro Stück', anzahl=4, vs=650,
  zutaten=[Z('4 Scheiben','Vollkornbrot (à 60 g)','vollkornbrot','brot_vk',240), Z('160 g','Raclettekäse light','kaesescheiben','raclette_light',160),
           Z('100 g','Kochschinken','kochschinken','kochschinken',100), Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1),
           Z('4 Stück','Gewürzgurken','gewuerzgurken','gurken',120), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['Pfeffer','etwas Schnittlauch'], exnut=[],
  intro='Raclette-Brot gehört zum Weihnachtsmarkt wie Glühwein: ein dickes Stück Brot, darauf geschmolzener Raclettekäse, der direkt vom Laib geschabt wird. Zu Hause geht das im Ofen: Vollkornbrot, Schinken, Raclettekäse light, rote Zwiebeln und Gewürzgurken. In 15 Minuten fertig: {k} kcal und {p} g Eiweiß pro Stück statt 650 für ein Raclette-Brot vom Stand!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Die Brotscheiben auf ein Blech mit Backpapier legen und 4 Minuten anrösten.',
            'Die Zwiebel in dünne Ringe schneiden, die Gurken in Scheiben. Den Schinken auf den Broten verteilen und mit dem Käse belegen.',
            'Mit Paprikapulver und Pfeffer bestreuen und 6–8 Minuten überbacken, bis der Käse geschmolzen ist und Blasen wirft.',
            'Mit Zwiebelringen, Gurkenscheiben und Schnittlauch belegen und sofort essen.'],
  frage='Raclette-Brot oder Flammkuchen: Was holst du dir auf dem Weihnachtsmarkt?', tags='#raclette #weihnachtsmarkt #käse #ofenrezept #fitmitkev',
  prompt="Two thick slices of dark wholegrain bread topped with ham and generously covered with bubbling melted golden raclette cheese running over the edges, topped with thin red onion rings, sliced gherkins and a little chopped chives, on a light wooden board"+HOLZ+"one slice cut in half in front clearly showing the bread, ham and melted cheese from the side, two small gherkins beside the board."+P_END),
 Prasselkuchen=dict(key='Prasselkuchen', suess=True, hook='Wie heißt er bei euch?', titel=['PRASSELKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=12, vs=360,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('100 g','Skyr','skyr','skyr',100), Z('80 g','Butter (kalt)','butter','butter',80),
           Z('1 Stück','Ei','ei','ei',st=1), Z('80 g','Erythrit','erythrit','erythrit',80), Z('80 g','Aprikosen-Fruchtaufstrich','aprikosen_fruchtaufstrich','fruchtaufstrich',80),
           Z('40 g','Puder-Erythrit','puderzucker','puderery',40), Z('1 Stück','Bio-Zitrone (Saft)','zitrone','zitrone',0)],
  ex=['1 TL Backpulver, Prise Salz'], exnut=[],
  intro='Prasselkuchen vom Bäcker kennt im Osten jeder: ein mürber Boden, dicke Butterstreusel, dazwischen ein Hauch Aprikose und obendrauf Zuckerguss. Bei mir aus einem einzigen Skyr-Teig für Boden und Streusel und mit viel weniger Butter: {k} kcal und {p} g Eiweiß pro Stück statt rund 360 für ein Stück vom Bäcker!',
  schritte=['Mehl, Backpulver, Salz, Erythrit, kalte Butter in Stücken, Skyr und Ei zügig zu einem krümeligen Teig verkneten. Ein Drittel davon als Streusel beiseitelegen.',
            'Den Rest auf einem Blech mit Backpapier zu einer Platte von ca. 25 × 30 cm ausrollen und dünn mit dem Fruchtaufstrich bestreichen.',
            'Die Streusel mit den Fingern darüber zerbröseln und bei 180 °C Ober-/Unterhitze 25–30 Minuten goldbraun backen. Abkühlen lassen.',
            'Puder-Erythrit mit 1–2 EL Zitronensaft zu einem dünnen Guss verrühren, in Streifen über den Kuchen ziehen und in 12 Stücke schneiden.'],
  frage='Prasselkuchen: Kennst du ihn noch vom Bäcker, oder heißt er bei euch anders?', tags='#prasselkuchen #streuselkuchen #wievombäcker #ddrrezepte #fitmitkev',
  prompt=BLECH+"a German Prasselkuchen sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, a thin golden shortcrust base covered with big crunchy golden butter crumbles and white sugar icing drizzled in thin lines over the top, a little apricot jam visible between the crumbles, cut into rectangles, two pieces on a small white plate in front clearly showing the thin base, the thin apricot layer and the thick crumble layer from the side."+P_END),
 SchokoMousse=dict(key='SchokoMousse', suess=True, hook='In 5 Minuten fertig:', titel=['SCHOKOMOUSSE','AUS 4 ZUTATEN'], portion='pro Schälchen', anzahl=4, vs=380,
  zutaten=[Z('500 g','Skyr','skyr','skyr',500), Z('25 g','Backkakao','backkakao','kakao',25), Z('40 g','Erythrit','erythrit','erythrit',40),
           Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40)],
  ex=[], exnut=[],
  intro='Schokomousse ohne Sahne und ohne Ei: Skyr, Kakao, Erythrit und etwas geschmolzene Zartbitterschokolade, 2 Minuten luftig aufgeschlagen. In 5 Minuten fertig, 4 Schälchen: {k} kcal und {p} g Eiweiß pro Schälchen statt 380 für Mousse au Chocolat mit Sahne!',
  schritte=['Schokolade schmelzen und kurz abkühlen lassen.',
            'Skyr, Kakao und Erythrit mit dem Mixer 2 Minuten luftig aufschlagen, die flüssige Schokolade unterrühren.',
            'In 4 Schälchen füllen und 1 Stunde kalt stellen.'],
  frage='Schokomousse: pur oder mit Früchten?', tags='#schokomousse #dessert #schokolade #skyr #fitmitkev',
  prompt="Two small round white ceramic bowls filled with thick airy dark chocolate mousse with a smooth swirled top and a few dark chocolate shavings, seen from above at a 45 degree angle, both bowls fully visible with empty table space left and right of them, a teaspoon has taken one scoop out of the front bowl showing the airy mousse, a few squares of dark chocolate beside the bowls, no glasses, no jars."+P_END),
 Milchreis=dict(key='Milchreis', suess=True, hook='Wie bei Oma:', titel=['MILCHREIS','MIT ZIMT'], portion='pro Portion', anzahl=3, vs=450,
  zutaten=[Z('125 g','Milchreis','milchreis','reis',125), Z('750 ml','Milch (1,5 %)','milch','milch',750), Z('150 g','Skyr','skyr','skyr',150),
           Z('30 g','Erythrit','erythrit','erythrit',30), Z('2 TL','Zimt','zimt','zimt',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0),
           Z('200 g','Sauerkirschen (Glas)','sauerkirschen','kirschen',200)],
  ex=['Prise Salz'], exnut=[],
  intro='Milchreis wie bei Oma, cremig und warm, mit Zimt und Kirschen. Der Trick: zum Schluss Skyr unterrühren, das macht ihn extra cremig und satt: {k} kcal und {p} g Eiweiß pro Portion statt 450 für Omas Milchreis mit Vollmilch!',
  schritte=['Milch mit Milchreis, Vanille und einer Prise Salz aufkochen und bei kleinster Hitze 30 Minuten quellen lassen, dabei öfter umrühren.',
            'Vom Herd nehmen, Skyr und 20 g Erythrit unterrühren.',
            'In 3 Schalen füllen, 10 g Erythrit mit dem Zimt mischen, darüber streuen und mit den Kirschen servieren.'],
  frage='Milchreis: warm oder kalt aus dem Kühlschrank?', tags='#milchreis #wiebeioma #zimt #dessert #fitmitkev',
  prompt="A wide white ceramic bowl of creamy German rice pudding (Milchreis) dusted with cinnamon sugar, topped with a spoonful of dark red sour cherries, seen from above at a 45 degree angle, the whole bowl fully visible with empty table space left and right of it, a spoon resting in the bowl showing the creamy rice, a small bowl of sour cherries and a cinnamon stick beside it, no glasses."+P_END),
 # ---------------- 20:15 BUCH-REZEPT (wortgleich, Werte fest) ----------------
 ButterplaetzchenBuch=dict(key='ButterplaetzchenBuch', suess=True, hook='1 von 36 aus meinem Buch:', titel=['BUTTERPLÄTZCHEN','ZUM AUSSTECHEN'], portion='pro Keks', anzahl=40, vs=95, fix=(50,1,None,None),
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('100 g','Butter (kalt)','butter','butter',100), Z('100 g','Skyr','skyr','skyr',100),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('1 Stück','Ei','ei','ei',st=1), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0),
           Z('1 Stück','Zitrone (Saft für den Guss)','zitrone','zitrone',0)],
  ex=[], exnut=[],
  intro='', schritte=[], frage='Butterplätzchen: Sterne, Herzen oder Tannenbäume?', tags='#butterplätzchen #plätzchen #weihnachtsbäckerei #rezeptbuch #fitmitkev',
  prompt="Many pale golden German butter cookies cut out as stars, hearts and small Christmas trees, brushed with a thin shiny white lemon glaze, lying on a light wooden board"+HOLZ+"three cookies on the table in front, one star broken in half showing the tender pale crumb, a small cookie cutter star and half a lemon beside the board, no sprinkles, no chocolate."+P_END),
)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar (Kev 4.12., 00:10 „Ok“); das Buch-Rezept (fix) bleibt wortgleich wie im Buch
R=list(ALLE.values())
PLURAL={'ButterplaetzchenBuch'}
NAME={'Gluehweinkuchen':'Glühweinkuchen','MarmorBlech':'Marmorkuchen vom Blech','ApfelOhneMehl':'Apfelkuchen ohne Mehl und Butter',
      'BratapfelKaese':'Bratapfel-Käsekuchen ohne Boden','RacletteBrot':'Raclette-Brot wie vom Weihnachtsmarkt','Prasselkuchen':'Prasselkuchen vom Blech',
      'SchokoMousse':'Schokomousse aus 4 Zutaten','Milchreis':'Milchreis mit Zimt wie bei Oma','ButterplaetzchenBuch':'Butterplätzchen zum Ausstechen'}
MENGE={'Gluehweinkuchen':'12 Stücke, Kastenform 25 cm','MarmorBlech':'20 Stücke, Blech 30 × 40 cm','ApfelOhneMehl':'10 Stücke, Springform 24 cm',
       'BratapfelKaese':'12 Stücke, Springform 26 cm','RacletteBrot':'4 Stück','Prasselkuchen':'12 Stücke, Backblech','SchokoMousse':'4 Schälchen',
       'Milchreis':'3 Portionen','ButterplaetzchenBuch':'40 Kekse'}
EMO={'Gluehweinkuchen':'🍷','MarmorBlech':'🤤','ApfelOhneMehl':'🍎','BratapfelKaese':'😍','RacletteBrot':'🧀','Prasselkuchen':'🥰',
     'SchokoMousse':'🍫','Milchreis':'🥰','ButterplaetzchenBuch':'⭐'}
ORDER={'MarmorBlech':[0,5,2,3,4,1,6,7],'Gluehweinkuchen':[0,1,6,3,4,5,2,7],'Prasselkuchen':[0,1,2,6,4,5,3,7],'SchokoMousse':[0,3,2,1],'Milchreis':[0,1,2,3,5,4,6],'ButterplaetzchenBuch':[0,1,2,3,5,4,6]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    import re
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich'): assert w not in txt.lower(), (r['key'],w)
        assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
