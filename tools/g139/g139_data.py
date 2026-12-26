# -*- coding: utf-8 -*-
# G139 – Di 29.12.2026, Hauptseite: 19 Rezept-Boards im Raster mit 20 Bildern (14:00 = Buch-Bild B2, 07:00/16:50/19:00 = Reels).
# Herzhaft (sechs Hauptgerichte): Salami-Pizza, Döner, Wrap-Auflauf (USA-TEST 13:20), Hawaii-Nudelsalat (Kevs Wunsch 24.12.: Nudelsalate testen),
#   Flammkuchen-Kartoffeln vom Blech (Imbiss auf Kartoffeln lief zweimal stark), Raclette in leicht (Buch-Platz 19:45, Festtagsküche S. 25);
#   dazu die Silvester-Snacks Mini-Frikadellen (TEST 11:10) und Schinken-Käse-Partybrötchen (18:15).
# Silvester: Schoko-Lasagne, Mini-Frikadellen, Schwarzwälder-Kirsch-Schnitten, Hawaii-Nudelsalat, Papageienkuchen, Partybrötchen, Raclette.
# Bewährte Treffer mit neuem Foto (alle zuletzt am oder vor dem 15.12.): Rotweinkuchen, Salami-Pizza, Döner, Tres Leches (g125),
#   Gestürzter Ananaskuchen, Gedeckter Apfelkuchen (g121), Quarkkeulchen (g124).
# Neu: Fruchtzwerge-Bowl, Rosinenbrötchen ohne Hefe, Schoko-Lasagne, Spaghettieis-Bowl, Mini-Frikadellen, Wrap-Auflauf,
#   Schwarzwälder-Kirsch-Schnitten, Hawaii-Nudelsalat, Papageienkuchen, Flammkuchen-Kartoffeln, Partybrötchen, Raclette (Buch).
# Regeln: kein Plätzchen-Beitrag, lange Zeiten nie hervorheben, kein Dessert im Glas, „wie früher/wie bei Oma“ nur mit „in leicht“,
#   nicht die Test-Gerichte von Di (T131–T140), nichts aus den letzten 14 Tagen (auch Reels).
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G139'
NUT.setdefault('camembert_light',(215,23,0.5,13)); NUT.setdefault('lebkuchen',(390,6,68,10)); NUT.setdefault('sekt',(75,0.2,1.5,0)); NUT.setdefault('raclette',(345,24,0.5,27.5))
NUT.setdefault('rinderhuefte',(115,22,0,3))
NUT.setdefault('schinkenwuerfel',(125,21,1,4))      # magere Schinkenwürfel
PIECE.setdefault('goetterspeise_beutel',(12,(40,9,0.5,0)))
_META={}
def _rep(mod,key,hook=None,prompt=None,datei=None,**kw):
    f=datei or f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep_{key}',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else (m.R if hasattr(m,'R') else list(m.NEU.values()))
    if datei and hasattr(m,'NEU'): src=list(m.NEU.values())+list(src)
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    for z in r['zutaten']: z.pop('_wahl',None)
    if hook: r['hook']=hook
    r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n','hinweis'): r.pop(x,None)
    _META[key]={a:(getattr(m,a,{}) or {}).get(key) for a in ('NAME','MENGE','EMO')}
    for a,b in (('name','NAME'),('menge','MENGE'),('emo','EMO')):
        if r.get(a): _META[key][b]=r[a]
    return r
FORM=" seen from above at a 45 degree angle, the whole dish fully visible, standing slightly right of the center with empty table space on the left and on the right, "
_BOWL="A single portion in a small rectangular white ceramic baking dish with two small handles, seen from above at a 45 degree angle, the whole dish with both handles fully visible, standing slightly right of the center with empty table space on the left and on the right, "
NEU=dict(
 FruchtzwergeBowl=dict(key='FruchtzwergeBowl', suess=True, hook='Einer war nie genug:', titel=['FRUCHTZWERGE-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=480,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('30 ml','Milch (1,5 %)','milch','milch',30), Z('20 g','Erythrit','erythrit','erythrit',20),
           Z('150 g','Magerquark','magerquark','quark',150), Z('50 g','Skyr','skyr','skyr',50), Z('100 g','Erdbeeren (TK)','erdbeeren','erdbeeren',100), Z('15 g','Erdbeer-Fruchtaufstrich','erdbeer_fruchtaufstrich','fruchtaufstrich',15)],
  ex=['½ TL Backpulver, 1 TL Vanilleextrakt'], exnut=[],
  intro='Früher gab es sie in winzigen Bechern, und einer war nie genug. Hier kommt die rosa Erdbeer-Quark-Creme als ganze Bowl nur für dich: unten ein warmer Vanilleboden aus dem Ofen, darauf dick die kühle Creme mit Erdbeerstückchen. Eine kleine Form, ein Löffel, und du musst mit niemandem teilen: {k} kcal und {p} g Eiweiß die ganze Bowl statt 480 für ein Stück Erdbeer-Sahne-Torte!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Milch, 10 g Erythrit, Backpulver und Vanille direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und 5 Minuten abkühlen lassen.',
            'Die aufgetauten Erdbeeren mit einer Gabel zerdrücken. Die Hälfte davon mit Quark, Skyr, Fruchtaufstrich und dem restlichen Erythrit glatt rühren.',
            'Die rosa Creme dick auf den Boden streichen und die restlichen Erdbeeren darauf verteilen.'],
  frage='Fruchtzwerge: Wie viele Becher hast du früher hintereinander gelöffelt?', tags='#fruchtzwerge #bowl #nurfürdich #erdbeeren #fitmitkev', name='Fruchtzwerge-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🍓',
  prompt=_BOWL+"filled with a light golden vanilla sponge layer at the bottom and a very thick smooth pastel pink strawberry quark cream layer on top, a few small pieces of red strawberry on the pink cream, a plain teaspoon has taken one scoop out of the front corner and rests inside the dish, the opening clearly showing the golden sponge and the thick pink cream layer, the white ceramic dish is completely intact with a clean unbroken rim all around, no whole strawberries, no mint leaves, no second spoon."),
 Rosinenbroetchen=dict(key='Rosinenbroetchen', suess=True, hook='Ohne Hefe, ohne Warten:', titel=['ROSINENBRÖTCHEN','OHNE HEFE'], portion='pro Stück', anzahl=8, vs=290,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('200 g','Magerquark','magerquark','quark',200), Z('60 ml','Milch (1,5 %)','milch','milch',60), Z('2 EL','Öl','oel','oel',20),
           Z('50 g','Erythrit','erythrit','erythrit',50), Z('1 Stück','Ei','ei','ei',st=1), Z('80 g','Rosinen','rosinen','rosinen',80), Z('1 Päckchen','Backpulver','backpulver','backpulver',0)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Rosinenbrötchen wie vom Bäcker, nur ohne Hefe und ohne Gehzeit: Der Teig aus Quark und wenig Öl ist in fünf Minuten geknetet, und die Brötchen kommen weich und goldglänzend aus dem Ofen. Am besten noch lauwarm zum Frühstück: {k} kcal und {p} g Eiweiß pro Stück statt 290 für ein Rosinenbrötchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Das Ei trennen.',
            'Mehl, Backpulver, Quark, 50 ml Milch, Öl, Erythrit, Eiweiß und Salz zu einem glatten Teig kneten, dann die Rosinen unterkneten.',
            'Den Teig in 8 Stücke teilen, zu runden Brötchen formen und auf das Blech setzen. Das Eigelb mit der restlichen Milch verquirlen und die Brötchen damit bestreichen.',
            '18–20 Minuten goldbraun backen.'],
  frage='Rosinenbrötchen: mit Butter, mit Marmelade oder pur?', tags='#rosinenbrötchen #ohnehefe #frühstück #backen #fitmitkev', name='Rosinenbrötchen ohne Hefe', menge='8 Stück', emo='😍',
  prompt="Eight round golden brown glossy German raisin buns (Rosinenbrötchen) with dark raisins visible in the crust lying close together on a light wooden board"+FORM.replace('dish','board')+"one bun in front torn in half clearly showing the soft fluffy light crumb with raisins, no butter, no knife, no jam, no cup."),
 Rotweinkuchen=_rep('g125','Rotweinkuchen',
  intro='Rotweinkuchen wie früher bei Oma, nur in leicht: schokoladig, saftig, mit Zimt und gehackter Schokolade. Mit Skyr statt Butter, der Alkohol verfliegt beim Backen. Passt auch gut auf den Silvestertisch: {k} kcal und {p} g Eiweiß pro Stück statt 350 für ein Stück Rotweinkuchen vom Bäcker!',
  prompt="A dark brown German red wine loaf cake (Rotweinkuchen) on a light wooden board"+FORM.replace('dish','board')+"the top lightly dusted with white powdered sweetener, three thick slices cut and leaning against each other in front of the loaf clearly showing the moist dark chocolate crumb with small dark chocolate pieces, no wine, no bottle, no berries, no cream."),
 SchokoLasagne=dict(key='SchokoLasagne', suess=True, hook='Für die Silvester-Party:', titel=['SCHOKO-LASAGNE','OHNE BACKEN'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('150 g','Butterkekse','butterkekse','butterkekse',150), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('500 g','Skyr','skyr','skyr',500), Z('80 g','Erythrit','erythrit','erythrit',80),
           Z('500 ml','Milch (1,5 %)','milch','milch',500), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('25 g','Backkakao','backkakao','kakao',25), Z('30 g','Zartbitterschokolade','zartbitterschokolade','schokolade',30)],
  ex=[], exnut=[],
  intro='Vier Schichten und kein Ofen: unten Butterkekse, darauf eine helle Creme, dann dicker Schokopudding und obendrauf Skyr mit Schokoraspeln. Im Kühlschrank werden die Kekse weich wie ein Kuchenboden, und am Silvesterabend stellst du nur noch die Form auf den Tisch: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück mit Sahne und Schokokeksen!',
  schritte=['Den Boden einer Auflaufform (20 × 30 cm) dicht mit den Butterkeksen auslegen.',
            'Frischkäse, 300 g Skyr und 40 g Erythrit glatt rühren und auf den Keksen verstreichen.',
            'Puddingpulver, Kakao und das restliche Erythrit mit 6 EL Milch anrühren. Die übrige Milch aufkochen, das angerührte Pulver einrühren und 1 Minute unter Rühren kochen. 10 Minuten abkühlen lassen, dabei öfter umrühren, dann auf der hellen Creme verstreichen.',
            'Mindestens 4 Stunden kalt stellen. Vor dem Servieren den restlichen Skyr daraufstreichen und die Schokolade darüberraspeln.'],
  frage='Schoko-Lasagne: Kennt ihr die schon, oder ist sie neu für euch?', tags='#schokolasagne #ohnebacken #silvester #dessert #fitmitkev', name='Schoko-Lasagne ohne Backen', menge='12 Stücke, Auflaufform 20 × 30 cm', emo='🍫',
  prompt="A rectangular white ceramic baking dish with a no-bake layered chocolate dessert"+FORM+"the top covered with a smooth white cream layer sprinkled with fine dark chocolate shavings, one square piece cut out and lying on a small white plate in front clearly showing four neat layers from the side: a light biscuit layer at the bottom, a white cream layer, a thick dark brown chocolate pudding layer and a white cream layer on top, a plain cake fork beside the plate, no whipped cream rosettes, no cookies on top, no berries."),
 AnanasGestuerzt=_rep('g121','AnanasGestuerzt', tags='#ananaskuchen #kuchenvonfrüher #rührkuchen #backen #fitmitkev', name='Gestürzter Ananaskuchen wie früher, nur in leicht',
  intro='Der gestürzte Ananaskuchen wie früher, nur in leicht: Ananasringe mit einer Kirsche in der Mitte liegen unten in einer Karamellschicht, darauf kommt ein saftiger Rührteig aus Skyr. Nach dem Backen wird er gestürzt, und die Ananas glänzt obendrauf. 12 Stücke: {k} kcal und {p} g Eiweiß pro Stück statt 320 für den Klassiker!',
  prompt="One slice of pineapple upside-down cake lying on a small white plate in the front, clearly showing a glossy caramelized pineapple ring with a dark red cherry on top and the moist golden yellow sponge from the side, behind it the rest of the round cake covered with golden caramelized pineapple rings each with one dark red cherry in the center standing on a round white cake plate"+FORM.replace('dish','cake plate')+"a plain cake fork beside the small plate, no cream, no powdered sugar, no nuts, no pineapple chunks."),
 SpaghettieisBowl=dict(key='SpaghettieisBowl', suess=True, hook='Ohne Eismaschine:', titel=['SPAGHETTIEIS-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=520,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('30 ml','Milch (1,5 %)','milch','milch',30), Z('20 g','Erythrit','erythrit','erythrit',20),
           Z('150 g','Skyr','skyr','skyr',150), Z('40 g','Frischkäse light','frischkaese_light','frischkaese',40), Z('80 g','Erdbeeren (TK)','erdbeeren','erdbeeren',80), Z('5 g','Kokosraspel','kokosraspel','kokosraspel',5)],
  ex=['½ TL Backpulver, 1 TL Vanilleextrakt'], exnut=[],
  intro='Spaghettieis war in der Eisdiele immer das Größte. Hier kommt es als Bowl nur für dich, ganz ohne Eismaschine: unten ein heller Boden, darauf kalte Vanillecreme, die wie Spaghetti aufgespritzt wird, dazu Erdbeersoße und Kokosraspel als „Parmesan“: {k} kcal und {p} g Eiweiß die ganze Bowl statt 520 für einen Becher aus der Eisdiele!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Milch, 10 g Erythrit und Backpulver direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und ganz auskühlen lassen.',
            'Skyr, Frischkäse, das restliche Erythrit und Vanille glatt rühren, in einen Gefrierbeutel füllen, eine kleine Ecke abschneiden und die Creme als dünne „Spaghetti“ auf den Boden spritzen.',
            'Die aufgetauten Erdbeeren pürieren, über die Creme geben und mit Kokosraspeln bestreuen.'],
  frage='Spaghettieis: Was war deine Sorte in der Eisdiele?', tags='#spaghettieis #bowl #nurfürdich #eisdiele #fitmitkev', name='Spaghettieis-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🍝',
  prompt=_BOWL+"the dish completely covered with thin white vanilla cream strands piped like a nest of spaghetti noodles, in the middle a generous pool of bright red strawberry sauce, sprinkled with fine white shredded coconut like grated parmesan, a plain teaspoon has taken one scoop out of the front corner and rests inside the dish, the opening showing a light golden sponge base under the white cream strands, the white ceramic dish is completely intact with a clean unbroken rim all around, no ice cream scoops, no wafers, no whole strawberries, no second spoon."),
 MiniFrikadellen=dict(key='MiniFrikadellen', suess=False, hook='Fürs Silvester-Buffet:', titel=['MINI-','FRIKADELLEN'], portion='pro Stück', anzahl=24, vs=70,
  zutaten=[Z('500 g','Rinderhack (mager)','rinderhack','hack',500), Z('100 g','Magerquark','magerquark','quark',100), Z('1 Stück','Ei','ei','ei',st=1), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('40 g','Semmelbrösel','semmelbroesel','semmelbroesel',40), Z('1 EL','Senf','senf','senf',15), Z('2 TL','Paprikapulver','paprikapulver','paprikapulver',0), Z('½ Bund','Petersilie','petersilie','petersilie',0)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Auf keinem Buffet sind sie so schnell weg wie die kleinen Frikadellen. Hier kommen alle 24 auf einmal aus dem Ofen: kein Fett in der Pfanne, kein Wenden im Minutentakt, und der Quark im Teig hält sie auch kalt noch saftig. Am Vortag gebacken, an Silvester nur noch hinstellen: {k} kcal und {p} g Eiweiß pro Stück statt 70 für eine aus der Pfanne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Die Zwiebel sehr fein würfeln, die Petersilie hacken.',
            'Hack, Quark, Ei, Zwiebel, Semmelbrösel, Senf, Paprikapulver und Petersilie verkneten und kräftig mit Salz und Pfeffer würzen.',
            'Mit feuchten Händen 24 kleine Frikadellen formen und auf das Blech setzen.',
            '15–18 Minuten backen und nach der Hälfte der Zeit einmal wenden. Schmecken warm und kalt.'],
  frage='Frikadellen: lieber warm oder kalt mit Senf?', tags='#frikadellen #silvester #fingerfood #buffet #fitmitkev', name='Mini-Frikadellen vom Blech', menge='24 Stück', emo='🎉',
  prompt="Many small round golden brown German meatballs (Mini-Frikadellen) piled on a white oval serving platter"+FORM.replace('dish','platter')+"each about the size of a walnut with a browned crust and small green parsley flecks, garnished with a little chopped fresh green parsley, one meatball in front cut in half showing the juicy inside, no toothpicks, no flags, no bread, no salad, no sauce, no dip."),
 SalamiPizza=_rep('g125','SalamiPizza',
  prompt="A round homemade salami pizza on a round light wooden pizza board"+FORM.replace('dish','board')+"a golden crispy thin crust, tomato sauce, bubbling melted grated cheese with golden brown spots, many round red salami slices and thin red bell pepper strips, sprinkled with dried oregano, cut into eight slices, one slice pulled slightly out of the pizza with long stretchy cheese strings, no other food, no bottles, no pizza box, no pizza cutter."),
 Doener=_rep('g125','Doener',
  prompt="A homemade German doner kebab in a round fluffy golden flatbread pocket lying in front on a white plate, cut open and generously filled with thin slices of seasoned grilled chicken, shredded iceberg lettuce, tomato slices, cucumber slices, red onion rings and white garlic yogurt sauce"+FORM.replace('dish','plate')+"a second filled flatbread half lying behind it on the same plate, no paper wrap, no fries, no drinks, no packaging."),
 WrapAuflauf=dict(key='WrapAuflauf', suess=False, hook='Wraps mal anders:', titel=['WRAP-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=800,
  zutaten=[Z('3 Stück','Tortilla-Wraps','tortilla','tortilla',180), Z('400 g','Rinderhack (mager)','rinderhack','hack',400), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400),
           Z('150 g','Mais (Dose)','mais','mais',150), Z('1 Stück','Paprika','paprika','paprika_st',st=1), Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100), Z('100 g','Schmand light','schmand_light','schmand_light',100)],
  ex=['2 TL Paprikapulver, 1 TL Kreuzkümmel','Salz, Pfeffer, 1 TL Öl'], exnut=[],
  intro='Wraps rollen kann jeder. Hier werden sie geschichtet wie eine Lasagne: außen ein knuspriger Rand, innen würziges Hack mit Mais und Paprika, dazwischen geschmolzener Käse. Eine Form für alle, und am Tisch wird geschnitten wie bei einem Kuchen: {k} kcal und {p} g Eiweiß pro Portion statt 800 für die gleiche Portion vom Mexikaner!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Zwiebel und Paprika würfeln. Das Hack mit der Zwiebel im Öl krümelig braten, Paprika, Mais und passierte Tomaten dazugeben, würzen und 5 Minuten köcheln lassen.',
            'Eine Auflaufform (20 × 30 cm) mit 2 Wraps auslegen, sodass sie am Rand überstehen. Die Hälfte der Hackmischung einfüllen und die Hälfte vom Käse darüberstreuen.',
            'Den dritten Wrap darauflegen, die restliche Hackmischung und den Schmand in Klecksen daraufgeben, die überstehenden Ränder nach innen klappen und mit dem restlichen Käse bestreuen.',
            '20 Minuten backen, bis der Käse goldbraun ist und die Ränder knusprig sind.'],
  frage='Wraps: lieber gerollt oder geschichtet aus dem Ofen?', tags='#wrap #auflauf #hackfleisch #familienessen #fitmitkev', name='Wrap-Auflauf mit Hack und Käse', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🌯',
  prompt="A rectangular white ceramic baking dish with a baked layered tortilla casserole"+FORM+"golden brown crispy folded tortilla edges all around, the middle covered with bubbling golden melted cheese, visible ground beef with yellow corn kernels and small red bell pepper cubes and a few white dollops of sour cream, one square portion cut out and lying on a white plate in front clearly showing layers of tortilla, ground beef filling and melted cheese, a plain fork beside the plate, no nachos, no guacamole, no lime, no beans."),
 SchwarzwaelderSchnitten=dict(key='SchwarzwaelderSchnitten', suess=True, hook='Die Torte vom Blech:', titel=['SCHWARZWÄLDER','KIRSCH-SCHNITTEN'], portion='pro Stück', anzahl=20, vs=380,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('140 g','Erythrit','erythrit','erythrit',140), Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('30 g','Backkakao','backkakao','kakao',30),
           Z('350 g','Sauerkirschen (Glas)','sauerkirschen','sauerkirschen_glas',350), Z('500 g','Skyr','skyr','skyr',500), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('30 g','Zartbitterschokolade','zartbitterschokolade','schokolade',30)],
  ex=['100 ml Milch (1,5 %), 1 Päckchen Backpulver','1 TL Vanilleextrakt'], exnut=[],
  intro='Schwarzwälder Kirsch, nur ohne Tortenring und ohne Stress: ein lockerer Schokoboden vom Blech mit eingebackenen Sauerkirschen, darauf eine dicke helle Creme aus Skyr und Frischkäse statt Sahne, obendrauf Schokoraspel. 20 Stücke für die Silvesterrunde: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück Schwarzwälder Kirschtorte!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen. Die Eier mit 100 g Erythrit 4 Minuten schaumig schlagen, Milch unterrühren, Mehl, Kakao und Backpulver unterheben.',
            'Den Teig auf dem Blech verstreichen, die abgetropften Kirschen darauf verteilen und 18 Minuten backen. Ganz auskühlen lassen.',
            'Skyr, Frischkäse, das restliche Erythrit und Vanille cremig rühren und auf dem Boden verstreichen.',
            'Die Schokolade darüberraspeln, 2 Stunden kalt stellen und in 20 Stücke schneiden.'],
  frage='Schwarzwälder Kirsch: als Torte oder lieber vom Blech?', tags='#schwarzwälderkirsch #blechkuchen #kirschen #silvester #fitmitkev', name='Schwarzwälder-Kirsch-Schnitten vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='🍒',
  prompt="Six squares of a German Black Forest sheet cake arranged in two rows on a white rectangular serving platter"+FORM.replace('dish','platter')+"each square with a dark chocolate sponge base with dark red sour cherries baked into it, a thick smooth white cream layer on top and fine dark chocolate shavings, one square lying on its side on a small white plate in front clearly showing the dark sponge with cherries and the thick white cream layer, a plain cake fork beside the small plate, no whipped cream rosettes, no whole cherries with stems, no candles."),
 HawaiiNudelsalat=dict(key='HawaiiNudelsalat', suess=False, hook='Der Party-Klassiker:', titel=['HAWAII-','NUDELSALAT'], portion='pro Portion', anzahl=4, vs=700,
  zutaten=[Z('250 g','Spirelli','spirelli','nudeln',250), Z('150 g','Kochschinken','kochschinken','kochschinken',150), Z('200 g','Ananas (Dose)','ananas','ananas',200), Z('100 g','Käse light (am Stück)','kaese_light','kaesescheiben',100),
           Z('150 g','Erbsen (TK)','erbsen','erbsen',150), Z('250 g','Skyr','skyr','skyr',250), Z('2 TL','Senf','senf','senf',10), Z('1 TL','Currypulver','currypulver','curry',0)],
  ex=['5 EL Ananassaft aus der Dose, 1 EL Essig','Salz, Pfeffer'], exnut=[],
  intro='Schinken, Ananas und Käse: Was auf dem Toast Hawaii schmeckt, gehört auch in den Nudelsalat. Die Soße ist bei mir aus Skyr, Senf und einem Schuss Ananassaft statt aus Mayonnaise, dazu ein Hauch Curry. Eine große Schüssel für das Silvester-Buffet, am Vortag gemacht: {k} kcal und {p} g Eiweiß pro Portion statt 700 für die gleiche Portion mit Mayo!',
  schritte=['Die Nudeln nach Packungsangabe bissfest kochen, in der letzten Minute die Erbsen mitkochen. Abgießen und kalt abschrecken.',
            'Schinken und Käse in kleine Würfel, die Ananas in Stücke schneiden.',
            'Den Skyr mit Senf, Ananassaft, Essig, Curry, Salz und Pfeffer glatt rühren.',
            'Alles mischen und mindestens 1 Stunde durchziehen lassen. Vor dem Servieren noch einmal abschmecken.'],
  frage='Ananas im Nudelsalat: ja oder nein?', tags='#nudelsalat #hawaii #silvester #partysalat #fitmitkev', name='Hawaii-Nudelsalat', menge='4 Portionen', emo='🍍',
  prompt="A large white ceramic bowl filled to the top with German pasta salad"+FORM.replace('dish','bowl')+"spiral pasta mixed with a light creamy pale yellow dressing, small pink ham cubes, yellow pineapple chunks, small light yellow cheese cubes and green peas, one plain wooden serving spoon stuck in the salad, no eggs, no lettuce, no tomatoes, no jar."),
 Papageienkuchen=dict(key='Papageienkuchen', suess=True, hook='Bunt wie das Feuerwerk:', titel=['PAPAGEIEN-','KUCHEN'], portion='pro Stück', anzahl=20, vs=300,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('4 Stück','Eier','eier','ei',st=4), Z('400 g','Skyr','skyr','skyr',400), Z('50 ml','Öl','oel','oel',45),
           Z('160 g','Erythrit','erythrit','erythrit',160), Z('2 Beutel','Götterspeise-Pulver (rot, grün)','goetterspeise','goetterspeise_beutel',st=2), Z('15 g','Backkakao','backkakao','kakao',15), Z('20 g','Bunte Zuckerstreusel','zuckerstreusel','zuckerstreusel',20)],
  ex=['100 ml Milch (1,5 %), 1 Päckchen Backpulver','1 TL Vanilleextrakt'], exnut=[],
  intro='Den Papageienkuchen kennt jeder vom Kindergeburtstag: rot, grün, braun und gelb gescheckt, und beim Anschneiden sieht jedes Stück anders aus. Die Farben kommen ganz einfach aus Götterspeise-Pulver. Zu Silvester ist er so bunt wie das Feuerwerk, und die Kinder dürfen beim Klecksen helfen: {k} kcal und {p} g Eiweiß pro Stück statt 300 für ein Stück mit Butter und Zuckerguss!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen. Die Eier mit 130 g Erythrit 3 Minuten schaumig schlagen, 250 g Skyr, Öl, Milch und Vanille unterrühren, Mehl und Backpulver kurz unterheben.',
            'Den Teig auf vier Schüsseln verteilen: eine Portion mit dem roten Götterspeise-Pulver verrühren, eine mit dem grünen, eine mit dem Kakao, eine bleibt hell.',
            'Die vier Teige abwechselnd in Klecksen auf das Blech setzen und mit einer Gabel leicht ineinanderziehen. 20 Minuten backen und auskühlen lassen.',
            'Den restlichen Skyr mit dem restlichen Erythrit glatt rühren, dünn auf dem Kuchen verstreichen und mit den Zuckerstreuseln bestreuen.'],
  frage='Papageienkuchen: Gab es den bei euch auch auf jedem Kindergeburtstag?', tags='#papageienkuchen #blechkuchen #silvester #kindergeburtstag #fitmitkev', name='Papageienkuchen vom Blech', menge='20 Stücke, Backblech 30 × 40 cm', emo='🦜',
  prompt="Six squares of a colorful German sheet cake arranged in two rows on a white rectangular serving platter"+FORM.replace('dish','platter')+"each square clearly showing a marbled crumb with bright red, green, light yellow and brown cake patches, the top covered with a thin white glaze and colorful sugar sprinkles, one square lying on its side on a small white plate in front showing the colorful marbled interior, a plain cake fork beside the small plate, no candles, no figurines, no gummy bears, no fruit."),
 FlammkuchenKartoffeln=dict(key='FlammkuchenKartoffeln', suess=False, hook='Ohne Teig, vom Blech:', titel=['FLAMMKUCHEN-','KARTOFFELN'], portion='pro Portion', anzahl=4, vs=750,
  zutaten=[Z('1 kg','Kartoffeln','kartoffeln','kartoffeln',1000), Z('150 g','Schmand light','schmand_light','schmand_light',150), Z('100 g','Skyr','skyr','skyr',100), Z('100 g','Schinkenwürfel (mager)','kochschinken','schinkenwuerfel',100),
           Z('2 Stück','Zwiebeln','zwiebeln','zwiebel',st=2), Z('60 g','Reibekäse light','reibekaese_light','reibekaese',60), Z('1 EL','Öl','oel','oel',10), Z('½ Bund','Schnittlauch','schnittlauch','schnittlauch',0)],
  ex=['Salz, Pfeffer, etwas Muskat'], exnut=[],
  intro='Knusprige Ofenkartoffeln, belegt wie ein Flammkuchen: eine helle Creme, Zwiebelringe, Schinkenwürfel und ein bisschen Käse. Kein Teig, kein Ausrollen, alles auf einem Blech, und jeder nimmt sich direkt davon: {k} kcal und {p} g Eiweiß pro Portion statt 750 für einen Flammkuchen aus dem Restaurant!',
  schritte=['Die Kartoffeln in 2 cm große Würfel schneiden, mit Öl, Salz und Pfeffer mischen und auf einem Backblech mit Backpapier bei 220 °C Ober-/Unterhitze 25 Minuten goldbraun backen, nach der Hälfte wenden.',
            'Schmand und Skyr mit Salz, Pfeffer und Muskat verrühren. Die Zwiebeln in feine Ringe schneiden.',
            'Die Kartoffeln auf dem Blech eng aneinanderschieben, die Creme in Klecksen darauf verteilen und mit Zwiebeln, Schinkenwürfeln und Käse belegen.',
            'Weitere 10 Minuten backen, bis die Zwiebeln Farbe haben. Mit Schnittlauch bestreuen.'],
  frage='Flammkuchen: klassisch mit Speck und Zwiebeln oder lieber anders belegt?', tags='#flammkuchen #kartoffeln #blechgericht #familienessen #fitmitkev', name='Flammkuchen-Kartoffeln vom Blech', menge='4 Portionen, 1 Backblech', emo='🥔',
  prompt="Close view of a baking tray lined with baking paper filled with many small golden brown crispy roasted potato cubes, the middle covered with white dollops of sour cream, thin golden onion rings, small pink browned ham cubes and a little golden melted cheese, crispy bare potato cubes clearly visible all around the edge, sprinkled with fresh chopped green chives. In front a white plate with one portion of crispy potato cubes with white cream, onion rings and ham cubes, a plain fork beside the plate, the whole baking tray fully visible with empty table space left and right of it, no pizza dough, no flatbread, no salad."),
 Partybroetchen=dict(key='Partybroetchen', suess=False, hook='Als Erstes weg:', titel=['SCHINKEN-KÄSE-','PARTYBRÖTCHEN'], portion='pro Hälfte', anzahl=12, vs=220,
  zutaten=[Z('6 Stück','Brötchen (vom Vortag)','broetchen_vom_vortag','broetchen_st',st=6), Z('150 g','Kochschinken','kochschinken','kochschinken',150), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('100 g','Skyr','skyr','skyr',100),
           Z('120 g','Reibekäse light','reibekaese_light','reibekaese',120), Z('½ Stange','Lauch','lauch','lauch',100), Z('1 TL','Senf','senf','senf',5), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Brötchen vom Vortag, Schinken, Käse und ein Blech: Mehr braucht es nicht für den Snack, der auf jeder Feier zuerst weg ist. Die Creme rührst du am Nachmittag an, und wenn die Gäste da sind, kommt das Blech für eine Viertelstunde in den Ofen. Bei mir mit Frischkäse und Skyr statt Sahne und Schmand: {k} kcal und {p} g Eiweiß pro Hälfte statt 220 für eine Hälfte nach dem alten Party-Rezept!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Die Brötchen halbieren und mit der Schnittfläche nach oben auf das Blech legen.',
            'Den Schinken klein würfeln, den Lauch in feine Ringe schneiden. Beides mit Frischkäse, Skyr, Senf, Paprikapulver und der Hälfte vom Käse verrühren und mit Salz und Pfeffer abschmecken.',
            'Die Mischung auf die Brötchenhälften streichen und mit dem restlichen Käse bestreuen.',
            '12–15 Minuten backen, bis der Käse goldbraun ist.'],
  frage='Partybrötchen: mit Schinken, mit Salami oder mit Thunfisch?', tags='#partybrötchen #silvester #fingerfood #partyrezepte #fitmitkev', name='Schinken-Käse-Partybrötchen vom Blech', menge='12 Hälften', emo='🥖',
  prompt="A baking tray lined with baking paper with nine baked open-faced bread roll halves"+FORM.replace('dish','baking tray')+"each half topped with a creamy ham and cheese mixture with small pink ham cubes and fine green leek rings, covered with bubbling golden brown melted cheese, three more halves lying on a small white plate in front, no salami, no tomato sauce, no pizza, no salad."),
 RacletteBuch=dict(key='RacletteBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['RACLETTE','IN LEICHT'], portion='pro Portion', anzahl=4, vs=1800, fix=(485,50,None,None),
  zutaten=[Z('720 g','Kleine Kartoffeln','kartoffeln','kartoffeln',720), Z('240 g','Käse light in Scheiben','kaesescheiben','kaesescheiben',240), Z('400 g','Putenbrust','haehnchenbrust','haehnchen',400), Z('400 g','Champignons','champignons','champignons',400),
           Z('2 Stück','Paprika (rot & gelb)','paprika','paprika_st',st=2), Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1), Z('200 g','Ananas (Dose)','ananas','ananas',200), Z('4 Stück','Gewürzgurken','gewuerzgurken','gurken',40)],
  ex=[], exnut=[],
  intro='Alles, was du für einen leichten Raclette-Abend brauchst: Pute statt Speck, viel Gemüse und Käse light, der trotzdem schön schmilzt.',
  schritte=['Kartoffeln mit Schale in Salzwasser 20 Minuten garen und warm halten.',
            'Putenbrust in dünne Streifen schneiden und mit Paprikapulver, Salz und Pfeffer würzen.',
            'Champignons in Scheiben, Paprika in Streifen, Zwiebel in Ringe und Gewürzgurken in Scheiben schneiden. Alles in Schälchen auf den Tisch stellen.',
            'Grillplatte nur hauchdünn mit Öl einpinseln. Fleisch und Gemüse oben grillen, Pfännchen mit Kartoffelscheiben, Gemüse und Ananas füllen und mit einer halben Scheibe Käse überbacken.'],
  frage='Raclette: Was kommt bei euch immer ins Pfännchen?', tags='#raclette #silvester #racletteideen #festtagsküche #fitmitkev', name='Raclette in leicht', menge='4 Personen', emo='🧀',
  prompt="Three small black raclette pans with wooden handles lying side by side on a light wooden board"+FORM.replace('dish','board')+"each pan filled with potato slices, red and yellow bell pepper strips, mushroom slices and a pineapple piece, covered with bubbling golden melted cheese, next to them on the same board a small white bowl with small boiled potatoes in their skin and a small white bowl with grilled turkey strips, no raclette grill, no bread, no bacon, no salami, no bottles."),
 GedeckterApfel=_rep('g121','GedeckterApfel', tags='#apfelkuchen #gedeckterapfelkuchen #omasrezepte #backen #fitmitkev', hook='Wie bei Oma, nur in leicht:', name='Gedeckter Apfelkuchen wie bei Oma, nur in leicht',
  intro='Gedeckter Apfelkuchen wie bei Oma, nur in leicht: ein mürber Teig aus Skyr und wenig Butter, darin ein dicker Berg Zimt-Äpfel, obendrauf der Teigdeckel mit Zitronenguss. 12 Stücke aus der Springform: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück vom Bäcker!',
  prompt="One wedge-shaped slice of German covered apple pie (gedeckter Apfelkuchen) lying on a small white plate in the front, clearly showing from the side a golden bottom crust, a very thick layer of soft cinnamon apple slices and a golden dough lid with a thin white lemon glaze, behind it the rest of the round pie with one slice missing standing on a round white cake plate"+FORM.replace('dish','cake plate')+"a plain cake fork beside the small plate, no lattice top, no crumble, no cream, no powdered sugar, no whole apples."),
 TresLeches=_rep('g125','TresLeches',
  prompt="Four squares of a German style Tres Leches cake on a white rectangular serving platter"+FORM.replace('dish','platter')+"each square with a very moist light golden milk-soaked sponge and a thick smooth white cream layer on top dusted with brown cinnamon, a little milk pooling around the squares, one square on a small white plate in front with a plain cake fork that has cut off the front corner showing the juicy sponge, no strawberries, no whipped cream rosettes, no cherries."),
 Quarkkeulchen=_rep('g124','Quarkkeulchen',
  intro='Quarkkeulchen wie bei Oma, nur in leicht: kleine, goldbraune Küchlein aus Kartoffeln und Quark mit Rosinen und Zimt, dazu Apfelmus. Bei mir mit nur einem Esslöffel Öl für die ganze Pfanne: {k} kcal und {p} g Eiweiß pro Portion (3 Keulchen mit Apfelmus) statt 520 für die Variante aus reichlich Butterschmalz mit Zimtzucker!',
  prompt="A white plate with five golden brown round German potato quark pancakes (Quarkkeulchen) lying overlapping like fallen dominoes with a few dark raisins visible in the crust"+FORM.replace('dish','plate')+"lightly dusted with cinnamon, a small white bowl of smooth light yellow apple sauce standing on the plate next to them, the front pancake cut in half showing the soft pale inside with raisins, a plain fork beside the plate, no powdered sugar, no whipped cream, no berries, no syrup."),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
import json as _j, re as _re
def _alt(mod,key):
    import glob as _g
    for f in [f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_posts.json']+sorted(_g.glob(f'/home/claude/fitmitkev-bilder/tools/{mod}/*posts*.json')):
        if not os.path.exists(f): continue
        for p in _j.load(open(f)):
            if isinstance(p,dict) and p.get('key')==key:
                m=_re.search(r'Zutaten \((.*?)\):',p.get('fc','')); z=p.get('text','').split('\n')[0]
                e=[t for t in z.split() if not _re.search(r'[0-9A-Za-zÄÖÜäöüß]',t) and t not in ('⤵️','–','-')]
                return dict(NAME=p.get('alt'),MENGE=(m.group(1).replace('Glasform','Auflaufform') if m else None),EMO=(e[0] if e else None))
    return {}
for _k,_r in ALLE.items():
    if _r.get('rep') and not all(_META.get(_k,{}).get(a) for a in ('NAME','MENGE','EMO')):
        _a=_alt(_r['rep'],_k)
        for a in ('NAME','MENGE','EMO'):
            if not _META.setdefault(_k,{}).get(a) and _a.get(a): _META[_k][a]=_a[a]
R=list(ALLE.values())
PLURAL={'Rosinenbroetchen','MiniFrikadellen','SchwarzwaelderSchnitten','FlammkuchenKartoffeln','Partybroetchen','Quarkkeulchen'}
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '').replace('Glasform','Auflaufform') for k,v in ALLE.items()}
ORDER={}
_ob=os.path.join(_D,'order_best.json')
if os.path.exists(_ob): ORDER.update({k:v for k,v in _j.load(open(_ob)).items() if v})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
for _r in ALLE.values():
    _w=[t for t in _r["tags"].split() if t!="#fitmitkev"][:4]
    if "#abnehmen" in _w: _w.remove("#abnehmen")
    _r["tags"]=" ".join(_w+["#fitmitkev"])
    assert 4<=len(_r["tags"].split())<=5, (_r["key"],_r["tags"])
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']+_r['hook']).lower()
    assert 'ohne zucker' not in _t, _r['key']
    assert 'zuckerfrei' not in _t and 'abnehm' not in _t and 'usa' not in _t.split() and 'gta' not in _t and 'konditor' not in _t, _r['key']
    assert 'weihnachtsmarkt' not in _t and 'advent' not in _t, _r['key']        # nach den Feiertagen nicht mehr
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm winter evening mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, no Christmas decoration, nothing else on the table, the left third of the table is completely empty, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace(P_END,'')
    _i=_r['prompt'].find(' Homemade, standing')
    if _i>=0: _r['prompt']=_r['prompt'][:_i]      # alte Endung (Weihnachts-Stimmung) immer abschneiden
    _r['prompt']=_r['prompt'].rstrip()+_SUF
    assert 'glass' not in _r['prompt'].lower().replace('no glasses','').replace('no glass',''), _k
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor','esn') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
