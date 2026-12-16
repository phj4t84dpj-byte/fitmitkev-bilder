# -*- coding: utf-8 -*-
# R5 – Rezepte für Reels, gebaut im Morgen-Check Mi 16.12.2026:
#   Do 17.12. 07:00 Prinzregententorte in leicht (neu, Schichten im Anschnitt = Trend-Format) · Do 17.12. 19:00 Schoko-Kirsch-Kuchen vom Blech (neu)
#   Fr 18.12. 14:00 TEST „Fakt-Einstieg“ Nr. 5 Haferflocken-Ei-Omelett. Fakt: Sättigungs-Index (Holt u. a. 1995, Weißbrot = 100): Haferbrei 209, Müsli 100
#   (https://en.wikipedia.org/wiki/Satiety_value, geprüft 12.12.). Nicht verwenden: „hält 4 Stunden länger satt“.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g111_data import NUT, PIECE, nut, Z
from g111_data import macros4
R=[
 dict(key='Prinzregententorte', suess=True, hook='Wie aus München:', titel=['PRINZREGENTEN-','TORTE'], portion='pro Stück', anzahl=16, vs=380,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('100 g','Erythrit','erythrit','erythrit',100), Z('100 g','Dinkelmehl','dinkelmehl','dinkelmehl',100),
           Z('500 g','Skyr','skyr','skyr',500), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('300 ml','Milch (1,5 %)','milch','milch',300),
           Z('30 g','Backkakao','backkakao','kakao',30), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80)],
  ex=['½ TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Prinzregententorte wie aus München: sechs hauchdünne Biskuitschichten, dazwischen eine Schoko-Creme, obendrauf eine glänzende Schokoladendecke. Bei mir als lange Schnitte vom Blech, mit einer Creme aus Schoko-Pudding und Skyr statt Buttercreme: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück vom Konditor!',
  schritte=['Für die Creme das Puddingpulver mit 20 g Kakao, 40 g Erythrit und etwas Milch glatt rühren, die restliche Milch aufkochen, einrühren und 1 Minute köcheln lassen. Mit Frischhaltefolie direkt auf der Oberfläche abkühlen lassen.',
            'Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Eier mit 60 g Erythrit 5 Minuten dick schaumig schlagen, Mehl, restlichen Kakao (10 g), Backpulver und Salz vorsichtig unterheben. Den Teig auf zwei Blechen mit Backpapier (je 30 × 40 cm) dünn verstreichen und je 6–7 Minuten backen.',
            'Den kalten Pudding glatt rühren und den Skyr unterziehen. Jede Biskuitplatte längs in 3 Streifen (10 × 40 cm) schneiden.',
            'Die 6 Streifen mit der Creme aufeinanderschichten, die oberste Lage frei lassen. Die Schokolade schmelzen, über die Torte streichen, 3 Stunden kalt stellen und in 16 Stücke schneiden.'],
  frage='Prinzregententorte: schon mal probiert oder ganz neu für dich?', tags='#prinzregententorte #torte #schokolade #backen #fitmitkev'),
 dict(key='SchokoKirschBlech', suess=True, hook='Wie bei Oma vom Blech:', titel=['SCHOKO-KIRSCH-','KUCHEN'], portion='pro Stück', anzahl=20, vs=320,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('120 g','Erythrit','erythrit','erythrit',120), Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),
           Z('30 g','Backkakao','backkakao','kakao',30), Z('250 g','Skyr','skyr','skyr',250), Z('50 ml','Neutrales Öl','oel','oel',50),
           Z('350 g','Sauerkirschen (Glas, abgetropft)','sauerkirschen','sauerkirschen_glas',350), Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60)],
  ex=['1 Päckchen Backpulver, 100 ml Kirschsaft aus dem Glas'], exnut=[(25,0,6,0)],
  intro='Saftiger Schoko-Kirsch-Kuchen vom Blech wie bei Oma: ein lockerer Kakaoteig voller Sauerkirschen, obendrauf feine Schokoladenstreifen. Mit Skyr statt Butter im Teig: {k} kcal und {p} g Eiweiß pro Stück statt 320 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen, ein Blech (30 × 40 cm) mit Backpapier auslegen. Die Kirschen gut abtropfen lassen, 100 ml Saft auffangen.',
            'Eier mit Erythrit 3 Minuten schaumig schlagen, Skyr, Öl und Kirschsaft unterrühren. Mehl, Kakao und Backpulver kurz unterheben.',
            'Den Teig auf das Blech streichen, die Kirschen gleichmäßig darauf verteilen und leicht eindrücken. 20–25 Minuten backen (Stäbchenprobe).',
            'Die Schokolade schmelzen und in feinen Streifen über den abgekühlten Kuchen ziehen. In 20 Stücke schneiden.'],
  frage='Schoko-Kirsch: warm mit einem Klecks Skyr oder kalt zum Kaffee?', tags='#kirschkuchen #schokokuchen #blechkuchen #backen #fitmitkev'),
 dict(key='HaferEiOmelett', suess=False, portion='pro Portion', anzahl=1, vs=None,
  zutaten=[Z('30 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',30), Z('2 Stück','Eier','eier','ei',st=2), Z('80 g','Hüttenkäse','huettenkaese','huettenkaese',80),
           Z('1 Stück','Tomate','frische_tomaten','tomate',100), Z('30 g','Babyspinat','blattspinat','spinat',30), Z('50 ml','Milch (1,5 %)','milch','milch',50),
           Z('1 TL','Öl','oel','oel',5)],
  ex=['Salz, Pfeffer, 1 Prise Chiliflocken'], exnut=[],
  intro='Haferflocken-Ei-Omelett: Haferflocken, Eier und ein Schuss Milch werden zu einem Teig verrührt und wie ein Omelett gebraten. Gefüllt mit Hüttenkäse, Tomate und Spinat. {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Haferflocken, Eier, Milch, Salz, Pfeffer und Chiliflocken verrühren und 5 Minuten quellen lassen.',
            'Das Öl in einer beschichteten Pfanne (24 cm) erhitzen, die Masse hineingeben, glatt streichen und bei mittlerer Hitze 3–4 Minuten stocken lassen.',
            'Eine Hälfte mit Hüttenkäse, Tomatenscheiben und Spinat belegen, die andere Hälfte darüberklappen und noch 1 Minute ziehen lassen.'],
  frage='Team herzhaft oder Team süß zum Frühstück?', tags='#haferflocken #omelett #frühstück #rezept #fitmitkev'),
 dict(key='KalterHundKirsch', suess=True, hook='Ohne Backen:', titel=['KALTER HUND','MIT KIRSCHEN'], portion='pro Scheibe', anzahl=14, vs=340,
  zutaten=[Z('36 Stück','Löffelbiskuits','loeffelbiskuit','loeffelbiskuit',st=36), Z('250 g','Skyr','skyr','skyr',250), Z('40 g','Backkakao','backkakao','kakao',40),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100), Z('50 ml','Milch (1,5 %)','milch','milch',50),
           Z('200 g','Sauerkirschen (Glas, abgetropft)','sauerkirschen','sauerkirschen_glas',200)],
  ex=[], exnut=[],
  intro='Kalter Hund wie vom Kindergeburtstag, diesmal mit Sauerkirschen wie bei der Schwarzwälder: Löffelbiskuits, eine Schokocreme aus Skyr, Kakao und Zartbitterschokolade und dazwischen Kirschen, Schicht für Schicht in der Kastenform. Ohne Backen und ohne Kokosfett: {k} kcal und {p} g Eiweiß pro Scheibe statt 340 für eine Scheibe Kalter Hund mit Kirschen nach Originalrezept!',
  schritte=['Die Kirschen in einem Sieb sehr gut abtropfen lassen und mit Küchenpapier trocken tupfen. Die Schokolade mit der Milch über dem Wasserbad schmelzen und kurz abkühlen lassen. Skyr, Kakao und Erythrit glatt rühren und die Schokolade zügig unterrühren.',
            'Eine Kastenform (25 cm) mit Frischhaltefolie auslegen. Abwechselnd eine dünne Schicht Schokocreme, eine Lage Löffelbiskuits (quer gelegt) und eine Reihe Kirschen einfüllen, mit Creme beginnen und mit Creme abschließen.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen, stürzen und in 14 Scheiben schneiden.'],
  frage='Kalter Hund: klassisch oder mit Kirschen?', tags='#kalterhund #kirschen #ohnebacken #dessert #fitmitkev'),
 dict(key='Zimtwaffeln', suess=True, hook='Aus dem Waffeleisen:', titel=['ZIMT-','WAFFELN'], portion='pro Stück', anzahl=30, vs=60,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('50 g','Butter (weich)','butter','butter',50), Z('2 Stück','Eier','eier','ei',st=2),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('2 TL','Zimt','zimt','zimt_',0), Z('10 g','Puder-Erythrit','puderzucker','puderery',10)],
  ex=['1 Prise Salz, 2 Zimtstangen zum Anrichten'], exnut=[],
  intro='Zimtwaffeln wie bei Oma, knusprig und dünn aus dem Waffeleisen: einen Teig mit viel Zimt rühren, löffelweise ins heiße Eisen geben, nach einer Minute sind sie fertig. {k} kcal pro Stück statt 60 für eine Zimtwaffel aus der Tüte!',
  schritte=['Butter, Erythrit und Eier schaumig rühren. Milch, Mehl, Zimt und Salz unterrühren, bis ein dickflüssiger Teig entsteht.',
            'Das Waffeleisen aufheizen und leicht fetten. Je 1 Esslöffel Teig in die Mitte geben, Deckel schließen und rund 1 Minute goldbraun backen.',
            'Die Waffeln auf einem Gitter auskühlen lassen, dann werden sie knusprig. Mit Puder-Erythrit bestäuben.'],
  frage='Zimtwaffeln: kennst du sie aus Omas Küche?', tags='#zimtwaffeln #waffeln #weihnachtsbäckerei #backen #fitmitkev'),
]
if __name__=='__main__':
    for r in R: print(r['key'],macros4(r))
