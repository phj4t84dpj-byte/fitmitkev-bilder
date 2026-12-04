# -*- coding: utf-8 -*-
# G114 – Mo 7.12.2026: 20 Rezeptbeiträge = 19 süß + 1 herzhafter Weihnachtsmarkt-Klassiker um 12:20, dazu Mehrwert 17:45 und Buch-Rezept 20:15.
# Schon eingeplant und NICHT hier: 13:00 Apfel-Zimt-Kuchen nach Amish-Art (tools/us1).
#
# Varianten der Treffer (Kev 4.12., 11:14: „wenn wir Dinge haben die funktionieren, probier verschiedene Varianten aus …“):
#   Spekulatius-Käsekuchen ohne Boden   <- Käsekuchen ohne Boden wie bei Oma (g109) + Skyr-Kuchen mit Spekulatius
#   Schokokuchen ohne Mehl & Butter     <- Zitronenkuchen ohne Mehl und Butter (g94)
#   Selterskuchen vom Blech             <- Fanta-Kuchen (g105), Cola-Kuchen (g113)
#   Rocher-Kuchen vom Blech             <- Bounty-Kuchen vom Blech (g107)
#   Kalter Hund mit Spekulatius         <- Kalter Hund mit Skyr (g93)
#   Gewürzkuchen mit Zimtguss           <- Omas Gewürzkuchen vom Blech (g89)
#   Spritzkuchen aus dem Ofen           <- Mutzen ohne Fritteuse (g89), Schmalzkuchen (g113)
#   Nougat-Spitzbuben                   <- Spitzbuben mit Marmelade (g106)
#   Schoko-Zimtsterne aus Haferflocken  <- Zimtsterne aus Haferflocken (g89)
#   Handbrot mit Champignons & Käse (12:20, herzhaft) <- Handbrot wie vom Weihnachtsmarkt (g93)
# Komplett neu: Rotkäppchenkuchen (Test 11:00, Klassiker von früher), Buttermilchkuchen mit Kokos, Magenbrot, Puddingbrezeln.
# Wiederholer (zuletzt am oder vor dem 23.11., also 14 Tage Abstand; Auswahl nach Reichweite ÷ Tagesmitte, Zahlen nicht im Repo):
#   Kokos-Wölkchen (g100), Nussecken in leicht (g94), Rumkugeln (g92), Russischer Zupfkuchen (g102), Spritzgebäck mit Schokolade (g93).
#   Rezept unverändert, Foto und Schriftzug neu; Intros ohne die alte Formulierung zur Süße.
# Buch-Rezept 20:15: Hackbraten mit Käsekern (1 von 36 aus „Wohlfühlküche in leicht“, Seite „Omas Klassiker · 21“), Rezept und Werte wortgleich.
# Vergleichswerte der Plätzchen: gleich großes Stück nach klassischem Rezept (z. B. Zimtstern 15 g = knapp 70 kcal, Magenbrot 343 kcal je 100 g).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G114'
for _k,_v in {'nussnougat':(540,6,57,31),'buttermilch':(37,3.3,4,0.5)}.items(): NUT.setdefault(_k,_v)
def _rep(mod,key,hook,prompt,**kw):
    """Rezept unverändert aus einem früheren Tagesbau holen; Schriftzug und Foto neu, auf Wunsch auch Intro/Tags (kw)."""
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    r=dict([x for x in m.R if x['key']==key and not x.get('rep')][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
NEU=dict(
 # ---------------- KUCHEN: VARIANTEN DER TREFFER ----------------
 SpekKaese=dict(key='SpekKaese', suess=True, hook='Cremig & ohne Boden:', titel=['SPEKULATIUS-','KÄSEKUCHEN'], portion='pro Stück', anzahl=12, vs=320,
  zutaten=[Z('750 g','Magerquark','magerquark','quark',750), Z('250 g','Skyr','skyr','skyr',250), Z('4 Stück','Eier','eier','ei',st=4),
           Z('2 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',74), Z('110 g','Erythrit','erythrit','erythrit',110),
           Z('2 TL','Spekulatiusgewürz','spekulatiusgewuerz','zimt',0), Z('10 Stück','Spekulatius','spekulatius','spekulatius',st=10)],
  ex=['1 TL Backpulver'], exnut=[],
  intro='Mein Käsekuchen ohne Boden war letzte Woche einer eurer Lieblinge, jetzt kommt die Advents-Version: hoch, cremig, mit Spekulatiusgewürz in der Quarkmasse und knusprigen Spekulatius-Bröseln obendrauf. Kein Boden, kein Ausrollen, alles in eine Schüssel: {k} kcal und {p} g Eiweiß pro Stück statt 320 für ein Stück Spekulatius-Käsekuchen vom Bäcker!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen.',
            'Quark, Skyr, Eier, Puddingpulver, Erythrit, Backpulver und Spekulatiusgewürz mit dem Schneebesen glatt rühren und in die Form füllen.',
            '55–60 Minuten backen, im Ofen bei leicht geöffneter Tür 30 Minuten abkühlen lassen und mindestens 3 Stunden kalt stellen.',
            'Vor dem Servieren 8 Spekulatius grob zerbröseln und über den Kuchen streuen, die übrigen 2 halbieren und obenauf setzen. In 12 Stücke schneiden.'],
  frage='Spekulatius: im Kuchen oder lieber pur zum Kaffee?', tags='#käsekuchen #spekulatius #ohneboden #advent #fitmitkev',
  prompt="A tall round German baked cheesecake without crust on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, a smooth golden brown baked top generously sprinkled with coarse light brown speculoos cookie crumbs and decorated with four halves of thin flat rectangular speculoos cookies with a relief pattern, one tall slice cut out and lying on a small white plate in front showing a thick creamy pale beige filling with tiny brown spice specks all the way down, no crust, no base layer."+P_END),
 SchokoOhneMehl=dict(key='SchokoOhneMehl', suess=True, hook='Saftig wie ein Brownie:', titel=['SCHOKOKUCHEN','OHNE MEHL & BUTTER'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('120 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',120), Z('3 Stück','Eier','eier','ei',st=3), Z('250 g','Skyr','skyr','skyr',250),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('30 g','Backkakao','backkakao','kakao',30),
           Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40), Z('1 TL','Backpulver','backpulver','backpulver',0)],
  ex=['2 EL Milch (1,5 %)','1 EL Mandelblättchen zum Bestreuen','Prise Salz'], exnut=[(14,1,1.5,0.5),(60,2.1,0.5,5.3)],   # Milch 30 ml, Mandelblättchen 10 g (liegen im Foto auf dem Guss)
  intro='Nach dem Zitronenkuchen ohne Mehl und Butter kommt jetzt die Schoko-Version: gemahlene Mandeln, Eier, Skyr und Backkakao, obendrauf ein Guss aus Zartbitterschokolade und ein paar Mandelblättchen. Saftig wie ein Brownie, alles in einer Schüssel gerührt: {k} kcal und {p} g Eiweiß pro Stück statt 380 für das Stück Schokokuchen vom Bäcker!',
  schritte=['Eier und Erythrit 3 Minuten schaumig schlagen, dann den Skyr unterrühren.',
            'Gemahlene Mandeln, Kakao, Backpulver und eine Prise Salz mischen und unterheben.',
            'In eine Springform (20 cm) mit Backpapier füllen und bei 170 °C Ober-/Unterhitze 30–35 Minuten backen (Stäbchenprobe). Auskühlen lassen.',
            'Die Schokolade mit 2 EL Milch schmelzen, über den Kuchen streichen und mit den Mandelblättchen bestreuen.'],
  frage='Schokokuchen: mit Guss oder nur mit Kakao bestäubt?', tags='#schokokuchen #ohnemehl #backen #advent #fitmitkev',
  prompt="A round dark brown chocolate almond cake about 5 cm tall on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top covered with a glossy dark chocolate glaze running slightly over the edge and sprinkled with a few flaked almonds, one slice cut out and lying on a small white plate in front showing the moist dark brown crumb from the side, three small pieces of dark chocolate beside the plate."+P_END),
 Selterskuchen=dict(key='Selterskuchen', suess=True, hook='Fluffig wie früher:', titel=['SELTERSKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=250,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('150 g','Erythrit','erythrit','erythrit',150), Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300),
           Z('150 g','Skyr','skyr','skyr',150), Z('200 ml','Mineralwasser (Sprudel)','wasser','wasser',200), Z('60 ml','Öl','oel','oel',55),
           Z('1 Stück','Bio-Zitrone','zitrone','zitrone',0), Z('40 g','Puder-Erythrit','puderzucker','puderery',40)],
  ex=['1 Päckchen Backpulver, Prise Salz','1 TL bunte Zuckerstreusel'], exnut=[(20,0,4.8,0.1)],
  intro='Nach Fanta-Kuchen und Cola-Kuchen kommt der Dritte im Bunde: der Selterskuchen. Das Mineralwasser macht den Teig so fluffig, dass er auf dem Blech richtig hoch wird, obendrauf Zitronenguss und bunte Streusel wie früher. Mit Skyr im Teig und wenig Öl: {k} kcal pro Stück statt 250 für ein Stück nach Omas Tassenrezept!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen. Die Zitronenschale abreiben, den Saft auspressen.',
            'Eier und Erythrit 4 Minuten sehr schaumig schlagen. Öl, Skyr und Zitronenabrieb unterrühren.',
            'Mehl, Backpulver und eine Prise Salz kurz unterheben, zum Schluss das Mineralwasser unterrühren. Sofort auf das Blech streichen und 20–25 Minuten goldgelb backen. Auskühlen lassen.',
            'Puder-Erythrit mit 2–3 EL Zitronensaft zu einem Guss verrühren, auf dem Kuchen verstreichen und mit den Streuseln bestreuen. In 20 Stücke schneiden.'],
  frage='Selterskuchen: Kennst du ihn noch von früher?', tags='#selterskuchen #blechkuchen #wiefrüher #backen #fitmitkev',
  prompt="A rectangular fluffy pale golden yellow sponge sheet cake on a light wooden board"+HOLZ+"cut into squares, covered with a thin white lemon icing glaze and a few colorful sugar sprinkles, one square piece on a small white plate in front clearly showing the tall fluffy pale yellow crumb from the side, half a lemon and a small plain glass of sparkling water beside the board."+P_END),
 RocherKuchen=dict(key='RocherKuchen', suess=True, hook='Nuss, Nougat, Schokolade:', titel=['ROCHER-','KUCHEN'], portion='pro Stück', anzahl=20, vs=350,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('110 g','Erythrit','erythrit','erythrit',110), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200),
           Z('250 ml','Milch (1,5 %)','milch','milch',250), Z('500 g','Skyr','skyr','skyr',500), Z('80 g','Nuss-Nougat-Creme','nuss_nougat_creme','nussnougat',80),
           Z('60 g','Haselnüsse (gehackt)','haselnuesse','haselnuesse',60), Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40)],
  ex=['30 g Backkakao, 50 ml neutrales Öl, 1 Päckchen Backpulver','1 Päckchen Sofort-Gelatine'], exnut=[(105,6.6,3,6),(450,0,0,50)],
  intro='Nach dem Bounty-Kuchen kommt die nächste Praline als Blechkuchen: unten ein saftiger Schokoboden, darauf eine Nougat-Creme aus Skyr, obendrauf geröstete Haselnüsse und Zartbitterschokolade. Schmeckt wie die goldene Kugel, nur leichter: {k} kcal und {p} g Eiweiß pro Stück statt 350 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen. Eier mit 80 g Erythrit schaumig schlagen, Milch und Öl unterrühren, Mehl, Kakao und Backpulver unterheben. Auf dem Blech verstreichen und 15 Minuten backen, dann abkühlen lassen.',
            'Die Haselnüsse in einer Pfanne ohne Fett goldbraun rösten.',
            'Skyr, Nuss-Nougat-Creme und restliches Erythrit glatt rühren, die Sofort-Gelatine einrühren und die Creme auf den kalten Boden streichen.',
            'Mit den Haselnüssen bestreuen, die Schokolade schmelzen und in dünnen Streifen darüberziehen. 2 Stunden kalt stellen und in 20 Stücke schneiden.'],
  frage='Rocher oder Raffaello: Welche Kugel ist deine?', tags='#rocherkuchen #blechkuchen #nougat #haselnuss #fitmitkev',
  prompt=BLECH+"a chocolate hazelnut sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, a dark chocolate sponge base, a thick light brown nougat cream layer on top, sprinkled with chopped roasted hazelnuts and thin glossy dark chocolate stripes, cut into neat squares, two squares on a small white plate in front clearly showing the dark sponge and the thick light brown cream layer from the side, a few whole hazelnuts beside the plate, no wrapped pralines, no gold foil."+P_END),
 KalterHundSpek=dict(key='KalterHundSpek', suess=True, hook='Ohne Backen:', titel=['KALTER HUND','MIT SPEKULATIUS'], portion='pro Scheibe', anzahl=14, vs=320,
  zutaten=[Z('25 Stück','Spekulatius (ca. 200 g)','spekulatius','spekulatius',st=25), Z('250 g','Skyr','skyr','skyr',250), Z('40 g','Backkakao','backkakao','kakao',40),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100), Z('50 ml','Milch (1,5 %)','milch','milch',50)],
  ex=['1 TL Zimt'], exnut=[],
  intro='Kalter Hund war im November euer absoluter Liebling, jetzt kommt die Advents-Version: Spekulatius statt Butterkekse, dazu die Schokocreme aus Skyr, Kakao und Zartbitterschokolade, Schicht für Schicht in der Kastenform. Ohne Backen und ohne Kokosfett: {k} kcal und {p} g Eiweiß pro Scheibe statt 320 für eine Scheibe vom Original!',
  schritte=['Die Schokolade mit der Milch über dem Wasserbad schmelzen und kurz abkühlen lassen. Skyr, Kakao, Erythrit und Zimt glatt rühren und die Schokolade zügig unterrühren.',
            'Eine Kastenform (25 cm) mit Frischhaltefolie auslegen. Abwechselnd eine dünne Schicht Schokocreme und eine Lage Spekulatius einfüllen, mit Creme beginnen und mit Creme abschließen.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen, stürzen und in 14 Scheiben schneiden.'],
  frage='Kalter Hund: klassisch mit Butterkeks oder mit Spekulatius?', tags='#kalterhund #spekulatius #ohnebacken #advent #fitmitkev',
  prompt="A loaf-shaped no-bake chocolate biscuit cake (German Kalter Hund) on a light wooden board"+HOLZ+"several slices cut in front clearly showing many thin horizontal layers alternating thin light brown speculoos biscuits and dark chocolate cream from the side, one slice lying flat on a small white plate, three thin flat rectangular speculoos cookies with a relief pattern lying beside the board."+P_END),
 GewuerzZimtguss=dict(key='GewuerzZimtguss', suess=True, hook='Omas Rezept, neuer Guss:', titel=['GEWÜRZKUCHEN','MIT ZIMTGUSS'], portion='pro Stück', anzahl=16, vs=300,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('200 g','Skyr','skyr','skyr',200), Z('3 Stück','Eier','eier','ei',st=3),
           Z('100 g','Erythrit','erythrit','erythrit',100), Z('100 g','Apfelmus','apfelmus','apfelmus',100), Z('3 TL','Lebkuchengewürz','lebkuchengewuerz','zimt',0),
           Z('40 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',40), Z('40 g','Puder-Erythrit','puderzucker','puderery',40)],
  ex=['20 g Backkakao, 1 Päckchen Backpulver','1 TL Zimt und 2 EL Milch für den Guss, Prise Salz'], exnut=[(70,4.4,2,4),(14,1,1.5,0.5)],
  intro='Omas Gewürzkuchen vom Blech war im November einer eurer absoluten Lieblinge, jetzt kommt er mit weißem Zimtguss und gerösteten Mandeln statt Schokoglasur. Saftig durch Apfelmus und Skyr, duftet nach Lebkuchen, ohne Butter im Teig. 16 Stücke in 35 Minuten: {k} kcal und {p} g Eiweiß pro Stück statt 300 für den Gewürzkuchen vom Bäcker!',
  schritte=['Eier mit Erythrit schaumig schlagen, Skyr und Apfelmus unterrühren, dann Mehl, Kakao, Lebkuchengewürz, Backpulver und eine Prise Salz unterheben.',
            'Auf ein Blech (30 × 40 cm) mit Backpapier streichen, bei 180 °C Ober-/Unterhitze 20–25 Minuten backen und auskühlen lassen.',
            'Die Mandelblättchen in einer Pfanne ohne Fett goldbraun rösten.',
            'Puder-Erythrit mit Zimt und 2 EL Milch zu einem dickflüssigen Guss verrühren, auf dem Kuchen verstreichen, mit den Mandeln bestreuen und in 16 Stücke schneiden.'],
  frage='Gewürzkuchen: mit Zimtguss oder mit Schokolade?', tags='#gewürzkuchen #blechkuchen #advent #wiebeioma #fitmitkev',
  prompt="A rectangular dark brown spice sheet cake on a light wooden board"+HOLZ+"covered with a white icing glaze and sprinkled with toasted golden flaked almonds, cut into squares, one square piece on a small white plate in front showing the moist dark brown crumb and the white glaze from the side, two cinnamon sticks beside the board."+P_END),
 # ---------------- KUCHEN: KOMPLETT NEU ----------------
 Buttermilchkuchen=dict(key='Buttermilchkuchen', suess=True, hook='Omas Tassenkuchen:', titel=['BUTTERMILCHKUCHEN','MIT KOKOS'], portion='pro Stück', anzahl=20, vs=280,
  zutaten=[Z('350 g','Dinkelmehl','dinkelmehl','dinkelmehl',350), Z('400 ml','Buttermilch','milch','buttermilch',400), Z('3 Stück','Eier','eier','ei',st=3),
           Z('120 g','Erythrit','erythrit','erythrit',120), Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('80 g','Kokosraspel','kokosraspel','kokosraspel',80),
           Z('100 ml','Kochsahne (15 %)','kochsahne','kochsahne',100)],
  ex=['1 TL Vanilleextrakt','Prise Salz'], exnut=[],
  intro='Omas Buttermilchkuchen vom Blech, früher mit der Tasse abgemessen: ein lockerer Teig mit Buttermilch, obendrauf eine goldbraune Kokoskruste, und direkt nach dem Backen kommt Sahne darüber, die den Kuchen so saftig macht. Bei mir mit Kochsahne und ohne Butter: {k} kcal pro Stück statt 280 für ein Stück nach Omas Rezept!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Eier mit 80 g Erythrit schaumig schlagen, Buttermilch und Vanille unterrühren. Mehl, Backpulver und eine Prise Salz kurz unterheben und den Teig auf das Blech streichen.',
            'Kokosraspel mit 40 g Erythrit mischen, gleichmäßig auf dem Teig verteilen und 20–25 Minuten backen, bis die Kokoskruste goldbraun ist.',
            'Den heißen Kuchen sofort löffelweise mit der Kochsahne beträufeln. Abkühlen lassen und in 20 Stücke schneiden.'],
  frage='Buttermilchkuchen: Hat deine Oma ihn auch mit der Tasse abgemessen?', tags='#buttermilchkuchen #blechkuchen #wiebeioma #kokos #fitmitkev',
  prompt=BLECH+"a German buttermilk sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, a golden brown toasted shredded coconut crust on top, cut into squares, two pieces on a small white plate in front clearly showing the fluffy pale yellow crumb and the golden coconut crust from the side, a small bowl of white shredded coconut beside the tray."+P_END),
 # ---------------- 11:00 TEST: KLASSIKER VON FRÜHER, KOMPLETT NEU ----------------
 Rotkaeppchen=dict(key='Rotkaeppchen', suess=True, hook='Der Klassiker von früher:', titel=['ROTKÄPPCHEN-','KUCHEN'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('2 Stück','Eier','eier','ei',st=2), Z('100 g','Erythrit','erythrit','erythrit',100),
           Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('1 EL','Backkakao','backkakao','kakao',10),
           Z('1 Glas','Sauerkirschen (350 g abgetropft)','sauerkirschen','sauerkirschen_glas',350), Z('500 g','Magerquark','magerquark','quark',500),
           Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200)],
  ex=['2 EL Öl, 1 TL Backpulver','1 Päckchen Sofort-Gelatine','1 Päckchen roter Tortenguss, 250 ml Kirschsaft (aus dem Glas)'], exnut=[(180,0,0,20),(170,0.5,41,0)],
  intro='Rotkäppchenkuchen kennt im Osten jedes Kind: unten heller und dunkler Teig mit Kirschen, darauf eine dicke weiße Quarkcreme und obendrauf das rote Käppchen aus Kirschguss. Bei mir mit Magerquark und Frischkäse statt Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück nach dem Original!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen. Die Kirschen abtropfen lassen, den Saft auffangen.',
            'Eier mit 60 g Erythrit schaumig schlagen, Öl und 70 ml Milch unterrühren, Mehl und Backpulver unterheben. Zwei Drittel des Teigs in die Form streichen. Unter den Rest Kakao und 2 EL Milch rühren und in Klecksen darauf verteilen. Die Kirschen darübergeben und 25–30 Minuten backen. Auskühlen lassen.',
            'Quark, Frischkäse und 40 g Erythrit glatt rühren, die Sofort-Gelatine einrühren und die Creme auf den Kuchen streichen. 30 Minuten kalt stellen.',
            'Den Tortenguss mit 250 ml Kirschsaft nach Packungsanleitung kochen, kurz abkühlen lassen und vorsichtig über einen Löffel auf der Creme verteilen. Mindestens 2 Stunden kalt stellen und in 12 Stücke schneiden.'],
  frage='Rotkäppchenkuchen: Gab es den bei euch auch zu jedem Geburtstag?', tags='#rotkäppchenkuchen #kirschkuchen #wiefrüher #backen #fitmitkev',
  prompt="A round cake on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top covered with a smooth glossy bright red jelly glaze, one slice cut out and lying on a small white plate in front clearly showing the layers from the side: a marbled light and dark sponge base with dark red sour cherries in it, a thick white quark cream layer and a thin glossy red jelly layer on top, a small bowl of dark red sour cherries beside the plate."+P_END),
 # ---------------- GEBÄCK ----------------
 Spritzkuchen=dict(key='Spritzkuchen', suess=True, hook='Knusprig aus dem Ofen:', titel=['SPRITZKUCHEN','OHNE FRITTEUSE'], portion='pro Stück', anzahl=8, vs=250,
  zutaten=[Z('200 ml','Wasser','wasser','wasser',200), Z('30 g','Butter','butter','butter',30), Z('120 g','Dinkelmehl','dinkelmehl','dinkelmehl',120),
           Z('3 Stück','Eier','eier','ei',st=3), Z('40 g','Puder-Erythrit','puderzucker','puderery',40), Z('1 Stück','Bio-Zitrone (Saft)','zitrone','zitrone',0)],
  ex=['Prise Salz'], exnut=[],
  intro='Spritzkuchen kennt jeder vom Bäcker und vom Jahrmarkt: goldbraune Kringel aus Brandteig mit Zuckerguss, klassisch in Fett ausgebacken. Meine kommen aus dem Ofen, außen knusprig, innen luftig, mit Zitronenguss: {k} kcal pro Stück statt 250 für den frittierten vom Bäcker!',
  schritte=['Wasser, Butter und eine Prise Salz aufkochen. Das Mehl auf einmal hineinschütten und so lange rühren, bis sich der Teig als Kloß vom Topfboden löst. In eine Schüssel geben und 5 Minuten abkühlen lassen.',
            'Die Eier einzeln unterrühren, bis der Teig glatt ist und glänzt. In einen Spritzbeutel mit großer Sterntülle füllen.',
            'Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. 8 Ringe (ca. 8 cm) auf ein Blech mit Backpapier spritzen und 22–25 Minuten goldbraun backen. Die Ofentür in den ersten 15 Minuten nicht öffnen.',
            'Puder-Erythrit mit 1–2 EL Zitronensaft zu einem Guss verrühren und die noch warmen Spritzkuchen damit bestreichen.'],
  frage='Spritzkuchen: mit Zuckerguss oder mit Schokolade?', tags='#spritzkuchen #brandteig #ohnefritteuse #backen #fitmitkev',
  prompt="Eight golden brown ring-shaped choux pastry crullers (German Spritzkuchen) with a clearly visible ridged star-nozzle pattern, the tops covered with a thin translucent white sugar glaze, on a white plate"+PLATTE+"one ring lying on the table in front torn open showing a light airy hollow inside, half a lemon beside the plate."+P_END),
 Puddingbrezel=dict(key='Puddingbrezel', suess=True, hook='Wie vom Bäcker:', titel=['PUDDING-','BREZELN'], portion='pro Stück', anzahl=6, vs=430,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('125 g','Magerquark','magerquark','quark',125), Z('300 ml','Milch (1,5 %)','milch','milch',300),
           Z('2 EL','Öl','oel','oel',20), Z('60 g','Erythrit','erythrit','erythrit',60), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('½ Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',18.5), Z('30 g','Puder-Erythrit','puderzucker','puderery',30)],
  ex=['Prise Salz'], exnut=[],
  intro='Puddingbrezeln vom Bäcker waren früher das Größte: weicher Teig, in den Schlaufen cremiger Vanillepudding, obendrauf Zuckerguss. Bei mir aus Quark-Öl-Teig ohne Hefe und ohne Wartezeit: {k} kcal und {p} g Eiweiß pro Brezel statt 430 für die vom Bäcker!',
  schritte=['250 ml Milch mit dem Puddingpulver und 20 g Erythrit nach Packungsanleitung zu einem festen Pudding kochen und abkühlen lassen, dabei ab und zu umrühren.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Mehl, Backpulver, Quark, 50 ml Milch, Öl, 40 g Erythrit und eine Prise Salz zu einem glatten Teig kneten und in 6 Stücke teilen.',
            'Jedes Stück zu einem 50 cm langen Strang rollen, zu einer Brezel schlingen und auf ein Blech mit Backpapier legen. Den Pudding mit einem Löffel in die drei Öffnungen füllen.',
            '18–20 Minuten goldbraun backen. Puder-Erythrit mit 1 EL Wasser verrühren und die noch warmen Brezeln damit bestreichen.'],
  frage='Puddingbrezel: Hast du sie dir früher auch immer beim Bäcker geholt?', tags='#puddingbrezel #wievombäcker #backen #pudding #fitmitkev',
  prompt="Six golden brown soft sweet pretzel-shaped pastries (German Puddingbrezeln), the three openings of each pretzel filled with thick smooth yellow vanilla custard, brushed with a thin white sugar glaze, on a light wooden board"+HOLZ+"one pretzel in front torn open showing the soft white crumb and the yellow custard."+P_END),
 # ---------------- PLÄTZCHEN ----------------
 NougatSpitzbuben=dict(key='NougatSpitzbuben', suess=True, hook='Mit Nougat gefüllt:', titel=['NOUGAT-','SPITZBUBEN'], portion='pro Stück', anzahl=30, vs=95,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('80 g','Butter (kalt)','butter','butter',80), Z('100 g','Skyr','skyr','skyr',100),
           Z('70 g','Erythrit','erythrit','erythrit',70), Z('50 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',50),
           Z('1 Stück','Eigelb','eigelb','eigelb',st=1), Z('100 g','Nuss-Nougat-Creme','nuss_nougat_creme','nussnougat',100)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz','20 g Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Eure Spitzbuben mit Marmelade bekommen Gesellschaft: dieselben zarten Mürbeteig-Plätzchen, diesmal mit Haselnüssen im Teig und Nuss-Nougat-Creme in der Mitte, die durch den Stern leuchtet. Mit halb so viel Butter und Skyr im Teig: {k} kcal pro Stück statt rund 95 für einen klassischen Nougat-Spitzbuben!',
  schritte=['Mehl, Haselnüsse, Erythrit, Vanille und Salz mischen. Kalte Butter in Stücken, Skyr und Eigelb zugeben und schnell zu einem glatten Teig kneten. 30 Minuten kalt stellen.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Den Teig 3 mm dünn ausrollen, 60 runde Plätzchen (5 cm) ausstechen und bei der Hälfte in der Mitte einen kleinen Stern ausstechen.',
            'Auf Bleche mit Backpapier legen und 8–10 Minuten hell backen. Auskühlen lassen.',
            'Die Plätzchen mit Stern mit Puder-Erythrit bestäuben. Die anderen mit Nuss-Nougat-Creme bestreichen und die Stern-Plätzchen daraufsetzen.'],
  frage='Spitzbuben: mit Nougat oder mit Marmelade?', tags='#spitzbuben #nougat #plätzchen #weihnachtsbäckerei #fitmitkev',
  prompt="A white plate with round German sandwich Christmas cookies"+PLATTE+"light golden shortbread sandwich cookies dusted with white powdered sugar, each with a small star-shaped cutout in the middle showing smooth brown hazelnut nougat cream, three cookies lying on the table in front, one of them broken in half showing the brown nougat filling, a few whole hazelnuts beside the plate, no jam."+P_END),
 Magenbrot=dict(key='Magenbrot', suess=True, hook='Der Duft vom Weihnachtsmarkt:', titel=['MAGENBROT','SELBST GEMACHT'], portion='pro Stück', anzahl=40, vs=50,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('60 g','Honig','honig','honig',60), Z('60 g','Erythrit','erythrit','erythrit',60),
           Z('20 g','Backkakao','backkakao','kakao',20), Z('2 TL','Lebkuchengewürz','lebkuchengewuerz','zimt',0), Z('120 ml','Milch (1,5 %)','milch','milch',120),
           Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50), Z('30 g','Puder-Erythrit','puderzucker','puderery',30)],
  ex=['1 Päckchen Backpulver, Prise Salz'], exnut=[],
  intro='Magenbrot gehört zum Weihnachtsmarkt wie gebrannte Mandeln: kleine weiche Lebkuchen-Stücke mit glänzendem Schokoguss, direkt aus der Tüte. Selbst gemacht ist es in 30 Minuten fertig und braucht keine Butter: {k} kcal pro Stück statt rund 50 für das Magenbrot vom Stand!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Mehl, Kakao, Lebkuchengewürz, Backpulver, Erythrit und eine Prise Salz mischen. Honig in der lauwarmen Milch auflösen, dazugeben und alles zu einem weichen Teig kneten.',
            'Den Teig zu 4 flachen Strängen (ca. 30 cm lang, 4 cm breit) formen, auf ein Blech mit Backpapier legen und 15–18 Minuten backen.',
            'Die noch warmen Stränge schräg in etwa 2 cm breite Stücke schneiden (ergibt ca. 40 Stück).',
            'Schokolade mit Puder-Erythrit und 3 EL Wasser unter Rühren schmelzen. Die Stücke in einer großen Schüssel mit dem Guss mischen, bis alle überzogen sind, und auf einem Gitter trocknen lassen.'],
  frage='Magenbrot oder gebrannte Mandeln: Was landet bei dir in der Tüte?', tags='#magenbrot #weihnachtsmarkt #lebkuchen #backen #fitmitkev',
  prompt="A white plate piled high with small diamond-shaped pieces of soft dark brown gingerbread (German Magenbrot) completely coated in a thin glossy dark cocoa sugar glaze,"+PLATTE+"a few pieces lying on the table in front, one broken in half showing a soft dark brown crumb inside, two cinnamon sticks beside the plate."+P_END),
 SchokoZimtsterne=dict(key='SchokoZimtsterne', suess=True, hook='Ohne Mandeln, mit Kakao:', titel=['SCHOKO-ZIMTSTERNE','AUS HAFERFLOCKEN'], portion='pro Stück', anzahl=30, vs=65,
  zutaten=[Z('250 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',250), Z('2 Stück','Eiweiß','eiweiss','eiweiss',70), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('20 g','Backkakao','backkakao','kakao',20), Z('2 TL','Zimt','zimt','zimt',0), Z('60 g','Skyr','skyr','skyr',60)],
  ex=[], exnut=[],
  intro='Meine Zimtsterne aus Haferflocken waren im November einer eurer Lieblinge, jetzt kommt die Schoko-Version: gemahlene Haferflocken statt teurer Mandeln, dazu Backkakao und viel Zimt, obendrauf der weiße Eiweiß-Guss wie vom Weihnachtsteller. {k} kcal und {p} g Eiweiß pro Stern statt rund 65 für einen gleich großen klassischen Zimtstern!',
  schritte=['Haferflocken im Mixer fein mahlen. Mit Kakao, 1 Eiweiß, 100 g Erythrit, Zimt und Skyr zu einem festen Teig kneten und 30 Minuten kalt stellen.',
            'Teig zwischen Backpapier 7 mm dick ausrollen, 30 Sterne ausstechen und auf ein Backblech mit Backpapier legen.',
            '1 Eiweiß steif schlagen, 20 g fein gemahlenes Erythrit unterrühren, die Sterne damit bestreichen und bei 150 °C Ober-/Unterhitze 15 Minuten backen.'],
  frage='Zimtsterne: klassisch oder mit Schokolade?', tags='#zimtsterne #haferflocken #plätzchen #weihnachtsbäckerei #fitmitkev',
  prompt="Homemade chocolate cinnamon star cookies: dark brown six-pointed star-shaped cookies, each covered with a smooth white icing glaze on top, arranged on a white plate"+PLATTE+"a few stars lying on the table in front, one of them broken in half showing a dark brown inside, a small heap of rolled oats and two cinnamon sticks beside the plate."+P_END),
 # ---------------- 12:20 HERZHAFTER WEIHNACHTSMARKT-KLASSIKER ----------------
 HandbrotChampignon=dict(key='HandbrotChampignon', suess=False, hook='Wie vom Weihnachtsmarkt:', titel=['HANDBROT MIT','CHAMPIGNONS & KÄSE'], portion='pro Stück', anzahl=6, vs=520,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('300 g','Skyr','skyr','skyr',300), Z('2 TL','Backpulver','backpulver','backpulver',0),
           Z('250 g','Champignons','champignons','champignons',250), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('120 g','Reibekäse light','reibekaese_light','reibekaese',120), Z('80 g','Schmand light','schmand_light','schmand_light',80),
           Z('½ Bund','Schnittlauch','schnittlauch','schnittlauch',0)],
  ex=['1 TL Salz, Pfeffer','1 TL Öl zum Braten'], exnut=[(45,0,0,5)],
  intro='Das Handbrot vom Weihnachtsmarkt kam bei euch richtig gut an, deshalb gibt es jetzt die zweite Sorte, die es an jedem Stand gibt: Champignons und Käse. Außen knusprig, innen geschmolzener Käse und gebratene Pilze, obendrauf ein Klecks Schmand mit Schnittlauch. Aus Skyr-Teig, ohne Hefe und ohne Wartezeit: {k} kcal und {p} g Eiweiß pro Stück statt 520 für ein Handbrot vom Stand!',
  schritte=['Champignons in Scheiben schneiden, die Zwiebel fein würfeln. Beides in einer Pfanne mit 1 TL Öl 5 Minuten kräftig anbraten, bis die Flüssigkeit verdampft ist, mit Salz und Pfeffer würzen und abkühlen lassen.',
            'Mehl, Skyr, Backpulver und 1 TL Salz zu einem glatten Teig kneten, in 6 Stücke teilen und jedes zu einem Rechteck (ca. 12 × 15 cm) ausrollen.',
            'Käse und Pilze in die Mitte geben, den Teig darüber zusammenklappen und die Ränder fest andrücken. Mit der Naht nach unten auf ein Backblech mit Backpapier legen und oben zweimal einschneiden.',
            'Bei 200 °C Ober-/Unterhitze 20–22 Minuten goldbraun backen und mit einem Klecks Schmand und Schnittlauch servieren.'],
  frage='Handbrot: Team Champignons oder Team Schinken?', tags='#handbrot #weihnachtsmarkt #champignons #ohnehefe #fitmitkev',
  prompt="Rustic oblong hand-sized stuffed bread rolls (German Handbrot from the Christmas market) on a light wooden board"+HOLZ+"golden brown crust lightly dusted with flour, one bread torn open in front showing lots of melted stretchy golden cheese and browned sliced mushrooms inside, each bread topped with a small spoonful of white sour cream and chopped green chives, no ham."+P_END),
 # ---------------- 20:15 BUCH-REZEPT (wortgleich aus „Wohlfühlküche in leicht“, Werte fest wie gedruckt) ----------------
 HackbratenBuch=dict(key='HackbratenBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['HACKBRATEN','MIT KÄSEKERN'], portion='pro Portion', anzahl=4, vs=650, fix=(415,51,None,None),
  zutaten=[Z('700 g','Rinderhack (5 % Fett)','rinderhack','hack',700), Z('1 Stück','Ei','ei','ei',st=1), Z('40 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',40),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('1 EL','Senf','senf','senf',15), Z('150 g','Käse light in Scheiben','kaese_light','kaesescheiben',150),
           Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',30), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='', schritte=[], frage='Hackbraten: mit Käsekern oder klassisch mit Ei in der Mitte?', tags='#hackbraten #wiebeioma #sonntagsessen #rezeptbuch #fitmitkev',
  prompt="A golden brown baked meatloaf on a light wooden board"+HOLZ+"the top glazed with a thin reddish-brown tomato crust, three thick slices cut in front clearly showing a core of melted pale yellow cheese in the middle of each slice, the cheese slightly oozing out, plain and simple."+P_END),
)
# ---------------- WIEDERHOLER: Rezept unverändert, Schriftzug und Foto neu ----------------
REP=dict(
 KokosWoelkchen=_rep('g100','KokosWoelkchen','Zergehen auf der Zunge:',
  "Many small round snow-white coconut cookies, each a soft slightly domed mound with a rough surface of fine white shredded coconut, lightly dusted with white powdered sugar, arranged on a light wooden board"+HOLZ+"three cookies lying on the table in front, one of them broken in half showing the soft moist white crumb, a small bowl of white shredded coconut beside the board, no chocolate."),
 Nussecken=_rep('g94','Nussecken','Knusprig & nussig:',
  "Triangular German nut corner pastries (Nussecken) arranged on a white plate"+PLATTE+"each with a thin shortcrust base, a thin layer of apricot jam and a thick golden brown caramelized chopped hazelnut topping, two corners of each triangle dipped in glossy dark chocolate, one triangle lying on the table in front showing the layers from the side, a few whole hazelnuts beside the plate.",
  intro='Nussecken wie vom Bäcker: Mürbeteig, Aprikosen-Fruchtaufstrich, knusprige Haselnusskruste und Schokospitzen. Skyr ersetzt den größten Teil der Butter: {k} kcal und {p} g Eiweiß pro Nussecke statt 300 für die vom Bäcker!',
  tags='#nussecken #wievombäcker #backen #fitmitkev'),
 Rumkugeln=_rep('g92','Rumkugeln','In 20 Minuten gerollt:',
  "Many small round homemade chocolate rum balls rolled in white desiccated coconut, arranged in a small pyramid on a white plate"+PLATTE+"three balls on the table in front, one of them cut in half showing a dark brown moist inside, a small bowl of desiccated coconut beside the plate.",
  intro='Rumkugeln wie früher, nur ohne Kuchenreste: Datteln, Haferflocken, Haselnüsse und Kakao, dazu ein Schuss Rum-Aroma. Die Süße kommt allein aus den Datteln. Ohne Backen und in 20 Minuten gerollt: {k} kcal pro Kugel statt 80 für eine Rumkugel vom Bäcker!',
  tags='#rumkugeln #ohnebacken #weihnachten #fitmitkev'),
 Zupfkuchen=_rep('g102','Zupfkuchen','Zwei Kuchen in einem:',
  "A whole round Russian Zupfkuchen cake on a round white cake plate seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top showing a pale yellow baked cheesecake surface with many irregular dark chocolate dough patches scattered over it and a dark chocolate rim, one slice cut out and lying on a small white plate in front showing the thick creamy white cheesecake filling on a dark chocolate base from the side.",
  intro='Russischer Zupfkuchen wie vom Bäcker: dunkler Schokoboden, cremige helle Käsefüllung, obendrauf die typischen Schoko-Zupfen. Mit Skyr statt Quark und nur wenig Butter. 12 Stücke: {k} kcal und {p} g Eiweiß pro Stück statt 450 für den Zupfkuchen vom Bäcker!',
  tags='#zupfkuchen #käsekuchen #backen #fitmitkev'),
 Spritzgebaeck=_rep('g93','Spritzgebaeck','Mürbe & buttrig:',
  "German piped butter cookies (Spritzgebäck) in S-shapes and short straight sticks with a clearly visible ridged star-nozzle pattern, pale golden, one end of each cookie dipped in glossy dark chocolate, lying in rows on a light wooden board"+HOLZ+"three cookies on the table in front, a small white bowl of melted dark chocolate beside the board.",
  intro='Spritzgebäck wie aus Omas Keksdose: mürbe, buttrig und die Enden in Zartbitterschokolade getaucht. Ein Teil der Butter wird durch Magerquark ersetzt: {k} kcal pro Stück statt 110 für ein Stück vom Bäcker!',
  tags='#spritzgebäck #plätzchen #weihnachtsbäckerei #fitmitkev'),
)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
ALLE={**NEU,**REP}
import suesse; suesse.wahl(ALLE)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar (Kev 4.12., 00:10 „Ok“); das Buch-Rezept (fix) bleibt wortgleich wie im Buch
R=list(ALLE.values())
PLURAL={'Spritzkuchen','NougatSpitzbuben','SchokoZimtsterne','Puddingbrezel','KokosWoelkchen','Nussecken','Rumkugeln'}
NAME={'SpekKaese':'Spekulatius-Käsekuchen ohne Boden','SchokoOhneMehl':'Schokokuchen ohne Mehl und Butter','Selterskuchen':'Selterskuchen vom Blech',
      'RocherKuchen':'Rocher-Kuchen vom Blech','KalterHundSpek':'Kalter Hund mit Spekulatius','GewuerzZimtguss':'Gewürzkuchen mit Zimtguss vom Blech',
      'Buttermilchkuchen':'Buttermilchkuchen mit Kokos vom Blech','Rotkaeppchen':'Rotkäppchenkuchen','Spritzkuchen':'Spritzkuchen ohne Fritteuse',
      'Puddingbrezel':'Puddingbrezeln wie vom Bäcker','NougatSpitzbuben':'Nougat-Spitzbuben','Magenbrot':'Magenbrot wie vom Weihnachtsmarkt',
      'SchokoZimtsterne':'Schoko-Zimtsterne aus Haferflocken','HandbrotChampignon':'Handbrot mit Champignons und Käse','HackbratenBuch':'Hackbraten mit Käsekern',
      'KokosWoelkchen':'Kokos-Wölkchen aus 5 Zutaten','Nussecken':'Nussecken in leicht','Rumkugeln':'Rumkugeln ohne Backen','Zupfkuchen':'Russischer Zupfkuchen',
      'Spritzgebaeck':'Spritzgebäck mit Schokolade'}
MENGE={'SpekKaese':'12 Stücke, Springform 26 cm','SchokoOhneMehl':'8 Stücke, Springform 20 cm','Selterskuchen':'20 Stücke, Blech 30 × 40 cm',
       'RocherKuchen':'20 Stücke, Blech 30 × 40 cm','KalterHundSpek':'14 Scheiben, Kastenform 25 cm','GewuerzZimtguss':'16 Stücke, Blech 30 × 40 cm',
       'Buttermilchkuchen':'20 Stücke, Blech 30 × 40 cm','Rotkaeppchen':'12 Stücke, Springform 26 cm','Spritzkuchen':'8 Stück','Puddingbrezel':'6 Brezeln',
       'NougatSpitzbuben':'30 Stück','Magenbrot':'ca. 40 Stück','SchokoZimtsterne':'30 Sterne','HandbrotChampignon':'6 Stück','HackbratenBuch':'4 Portionen, Kastenform 25 cm',
       'KokosWoelkchen':'30 Stück','Nussecken':'16 Stück','Rumkugeln':'20 Kugeln','Zupfkuchen':'12 Stücke, Springform 26 cm','Spritzgebaeck':'30 Stück'}
EMO={'SpekKaese':'😍','SchokoOhneMehl':'🍫','Selterskuchen':'🥰','RocherKuchen':'🤤','KalterHundSpek':'😍','GewuerzZimtguss':'🤗','Buttermilchkuchen':'🥥',
     'Rotkaeppchen':'🍒','Spritzkuchen':'😋','Puddingbrezel':'🥨','NougatSpitzbuben':'🤤','Magenbrot':'🎄','SchokoZimtsterne':'⭐','HandbrotChampignon':'🤤',
     'HackbratenBuch':'😋','KokosWoelkchen':'☁️','Nussecken':'😍','Rumkugeln':'😋','Zupfkuchen':'🥰','Spritzgebaeck':'🤗'}
# Kachel-Reihenfolge nur fürs Board (Rezepttext bleibt in Zubereitungs-Reihenfolge): kurzes Etikett in die Pfeil-Zeile,
# lange Etiketten („Erythrit oder … g Zucker“) nicht auf Höhe des Titels (Prüfung „TITEL ZU NAH“ im Render-Skript).
ORDER={'SpekKaese':[0,1,5,3,4,2,6],'Selterskuchen':[0,2,3,4,1,6,5,7],'RocherKuchen':[0,1,2,3,6,5,4,7],'Puddingbrezel':[0,1,2,6,4,5,3,7],
       'Magenbrot':[0,3,4,5,2,6,1,7],'Nussecken':[0,1,2,6,4,5,3,7],'Spritzgebaeck':[0,1,2,6,3,5,4,7]}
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
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}"+(f"  [aus {r['rep']}]" if r.get('rep') else ''))
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
