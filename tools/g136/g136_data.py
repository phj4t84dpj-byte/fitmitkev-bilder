# -*- coding: utf-8 -*-
# G136 – Sa 26.12.2026 (2. Weihnachtsfeiertag), Hauptseite: 19 Rezept-Boards (16:50 = MW33 Raclette-Pfännchen).
# Go B vom 22.12.: sechs herzhafte Hauptgerichte (Currywurst-Nudelauflauf, Ofenkartoffel, Kroketten-Auflauf, Gyros-Bowl, Raclette vom Blech, Buch Skyr-Spätzle), dazu Silvester-Häppchen (Waffeln, Käseigel, Nudelsalat).
# Bewährt mit neuem Foto: Milchschnitte-Bowl, Currywurst-Nudelauflauf, Ofenkartoffel, Gyros-Bowl, Käse-Schinken-Waffeln, Omas Nudelsalat.
# Neu: Pfannkuchen-Torte, Eisbombe, Schoko-Bananen-Pfännchen, Tiramisu-Bowl, Käseigel (TEST), Kroketten-Auflauf (USA-TEST), Windbeutel-Torte, Schoko-Fondue, Raclette vom Blech, Bananenschnitten, Obstboden, Nusszopf.
# Regeln: kein Plätzchen-Beitrag, kein Diät-Ton 24.–26.12., Bowls/Imbiss/Herzhaftes nur bis 18:15 (außer Buch), lange Zeiten nie hervorheben, kein Dessert im Glas.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G136'
NUT.setdefault('pfirsich_dose',(70,0.5,16,0.1)); NUT.setdefault('kroketten',(190,2.5,25,8.5)); NUT.setdefault('miniwindbeutel',(350,5.5,20,27)); NUT.setdefault('raclette',(345,24,0.5,27.5)); NUT.setdefault('krokant',(480,7,62,22)); NUT.setdefault('minztafel',(430,2.5,74,13)); NUT.setdefault('plaetzchen',(460,7,66,18))
_META={}
def _rep(mod,key,hook=None,prompt=None,datei=None,**kw):
    f=datei or f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep_{key}',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else (m.R if hasattr(m,'R') else list(m.NEU.values()))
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
_BL='Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.'
NEU=dict(
 MilchschnitteBowl=_rep('g118','MilchschnitteBowl',hook='Nur für dich:',vs=470,emo='🥛',menge='1 Bowl, kleine Auflaufform 15 × 10 cm',
  intro='Unten saftiger Schoko-Boden, oben kühle Milchcreme mit einem Hauch Honig: schmeckt wie die Milchschnitte aus dem Kühlregal, nur als ganze Bowl und frisch gemacht. Eine Schüssel, 12 Minuten im Ofen, und du musst mit niemandem teilen: {k} kcal und {p} g Eiweiß die ganze Bowl statt 470 für vier Milchschnitten!',
  frage='Milchschnitte: mit den Kindern teilen oder heimlich allein essen?',tags='#milchschnitte #bowl #nurfürdich #schokokuchen #fitmitkev',
  prompt=_BOWL+"filled with a dark moist chocolate sponge layer at the bottom and a very thick smooth snow-white milk cream layer on top, a thin golden drizzle of honey and a light dusting of cocoa powder on the white cream, a plain teaspoon has taken one scoop out of the front corner clearly showing the dark sponge and the thick white cream layer."),
 KaeseSchinkenWaffeln=_rep('g95','KaeseSchinkenWaffeln',hook='Für Brunch und Buffet:',vs=300,name='Käse-Schinken-Waffeln',menge='8 Waffeln',emo='🧇',
  intro='Nach drei Tagen Süßem endlich etwas Herzhaftes: fluffige Waffeln mit Käse, Schinken und Schnittlauch direkt im Teig. Außen knusprig, innen weich, warm zum Frühstück und kalt auf dem Silvester-Buffet: {k} kcal und {p} g Eiweiß pro Waffel statt 300 für ein belegtes Käsebrötchen!',
  frage='Waffeln: lieber süß oder herzhaft?',tags='#waffeln #herzhaft #brunch #fingerfood #fitmitkev',
  prompt="A white plate"+FORM.replace('dish','plate')+"with five golden brown savory heart-shaped waffles lying slightly overlapping, small pink ham cubes and golden melted cheese clearly visible in the waffle surface, sprinkled with fresh chopped green chives, one waffle broken in front showing the fluffy inside with ham and cheese."),
 PfannkuchenTorte=dict(key='PfannkuchenTorte', suess=True, hook='Wie aus dem Kinderbuch:', titel=['PFANNKUCHEN-','TORTE'], portion='pro Stück', anzahl=8, vs=480,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('4 Stück','Eier','eier','ei',st=4), Z('500 ml','Milch (1,5 %)','milch','milch',515), Z('500 g','Skyr','skyr','skyr',500),
           Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('60 g','Erythrit','erythrit','erythrit',60), Z('200 g','Himbeeren (TK)','himbeeren','himbeeren',200), Z('100 g','Erdbeer-Fruchtaufstrich','erdbeer_fruchtaufstrich','fruchtaufstrich',100)],
  ex=['4 TL Öl zum Backen','1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[[180,0,0,20]],
  intro='Pfannkuchen für alle, und keiner muss warten, bis der nächste fertig ist: Sie kommen einfach aufeinander, dazwischen dicke Vanillecreme, Fruchtaufstrich und Himbeeren. Dann wird angeschnitten wie bei einer richtigen Torte, und am Tisch wird es plötzlich still: {k} kcal und {p} g Eiweiß pro Stück statt 480 mit Sahne und Nuss-Nougat-Creme!',
  schritte=['Mehl, Eier, Milch und Salz glatt rühren und 10 Minuten quellen lassen.',
            'In einer beschichteten Pfanne (24 cm) mit etwas Öl nacheinander 10 dünne Pfannkuchen backen und auskühlen lassen.',
            'Skyr, Frischkäse, Erythrit und Vanille glatt rühren. Die Himbeeren auftauen und abtropfen lassen.',
            'Die Pfannkuchen stapeln: abwechselnd dünn mit Creme und mit Fruchtaufstrich bestreichen und ein paar Himbeeren dazwischen verteilen. Mit Creme und Himbeeren abschließen, 30 Minuten kalt stellen und in 8 Stücke schneiden.'],
  frage='Pfannkuchen: mit Marmelade, mit Zimt oder herzhaft?', tags='#pfannkuchen #pfannkuchentorte #himbeeren #brunch #fitmitkev', name='Pfannkuchen-Torte mit Himbeeren', menge='8 Stücke, Pfanne 24 cm', emo='🥞',
  prompt="A tall round pancake cake made of ten thin golden brown pancakes stacked on a round white plate"+FORM.replace('dish','plate')+"thick white vanilla cream and red strawberry jam and raspberries between the pancake layers, the top covered with white cream and a heap of red raspberries, one slice cut out and lying on a small white plate in front clearly showing the many thin pancake layers with white cream and red fruit, a plain fork beside the small plate."),
 Eisbombe=dict(key='Eisbombe', suess=True, hook='Ganz ohne Eismaschine:', titel=['EISBOMBE','IN LEICHT'], portion='pro Stück', anzahl=12, vs=320,
  zutaten=[Z('600 g','Skyr','skyr','skyr',600), Z('200 g','Schlagsahne','sahne','sahne',200), Z('300 g','Erdbeeren (TK)','erdbeeren','erdbeeren',300), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('20 g','Backkakao','backkakao','kakao',20), Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50), Z('20 Stück','Löffelbiskuits','loeffelbiskuit','loeffelbiskuit',st=20), Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['3 EL Milch'], exnut=[],
  intro='Licht aus, alle werden still, und dann kommt sie auf den Tisch: Bei uns gehörte die Eisbombe zu Silvester wie das Feuerwerk. Erdbeere, Vanille und Schokolade frieren einfach übereinander in einer runden Schüssel, dann wird gestürzt und Schokolade darübergegossen. Meine besteht vor allem aus Skyr: {k} kcal und {p} g Eiweiß pro Stück statt 320 mit viel Sahne und Zucker!',
  schritte=['Die Sahne steif schlagen. Skyr, 90 g fein gemahlenes Erythrit und Vanille glatt rühren, die Sahne unterheben und auf 3 Schüsseln verteilen. Die Erdbeeren leicht antauen, pürieren und unter den ersten Teil rühren, Kakao mit 30 g Erythrit und der Milch glatt rühren und unter den dritten Teil geben. Der zweite bleibt weiß.',
            'Eine runde Schüssel (2 l) mit Frischhaltefolie auslegen. Die Erdbeercreme einfüllen und anfrieren lassen, dann die weiße Creme und zuletzt die Schokocreme daraufgeben, dazwischen jeweils kurz anfrieren. Mit den Löffelbiskuits belegen und über Nacht in den Tiefkühler stellen.',
            'Auf einen Teller stürzen und die Folie abziehen. Die Schokolade schmelzen und darüberlaufen lassen.',
            '20 Minuten antauen lassen und mit einem heißen Messer in 12 Stücke schneiden.'],
  frage='Welche Schicht esst ihr zuerst: Erdbeere, Vanille oder Schokolade?', tags='#eisbombe #silvester #eis #dessert #fitmitkev', name='Eisbombe in leicht mit drei Schichten', menge='12 Stücke, runde Schüssel mit 2 Litern', emo='🍨',
  prompt="A big round dome-shaped ice cream bombe on a round white plate"+FORM.replace('dish','plate')+"glossy dark chocolate poured over the top running down the pink dome, one slice cut out and lying on a small white plate in front clearly showing three horizontal ice cream layers, pink strawberry on top, white vanilla in the middle and brown chocolate below, and a thin base of ladyfinger biscuits, a light frosty surface, a plain fork beside the small plate, no fireworks, no candles, no sparklers."),
 SchokoBananen=dict(key='SchokoBananen', suess=True, hook='Nachtisch beim Raclette:', titel=['SCHOKO-BANANEN-','PFÄNNCHEN'], portion='pro Pfännchen', anzahl=8, vs=280,
  zutaten=[Z('4 Stück','Bananen','banane','banane',st=4), Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60), Z('40 g','Haselnüsse','haselnuesse','haselnuesse',40), Z('200 g','Skyr','skyr','skyr',200),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0), Z('1 TL','Zimt','zimt','zimt',0)],
  ex=[], exnut=[],
  intro='Wenn beim Raclette alle satt sind, ist der Grill noch heiß. Dann kommen bei mir Bananen ins Pfännchen, gehackte Schokolade und Nüsse darüber, und fünf Minuten später blubbert der Nachtisch. Dazu ein kalter Klecks Vanille-Skyr: {k} kcal und {p} g Eiweiß pro Pfännchen statt 280 mit Sahne und Eis!',
  schritte=['Skyr, Erythrit und Vanille verrühren und kalt stellen. Die Haselnüsse grob hacken.',
            'Die Bananen in Scheiben schneiden und auf 8 Raclette-Pfännchen verteilen. Die Schokolade hacken und mit Zimt und Nüssen darüberstreuen.',
            'Unter dem heißen Raclette-Grill 5 Minuten garen, bis die Schokolade geschmolzen ist. Ohne Raclette geht es in einer kleinen Form im Ofen: 8 Minuten bei 200 °C.',
            'Mit einem Klecks Vanille-Skyr servieren und heiß essen.'],
  frage='Raclette: Macht ihr auch süße Pfännchen?', tags='#raclette #silvester #schokobanane #dessert #fitmitkev', name='Schoko-Bananen aus dem Raclette-Pfännchen', menge='8 Pfännchen', emo='🍌',
  prompt="Two small square black non-stick raclette pans with short handles standing side by side on a light wooden board"+FORM.replace('dish','board')+"filled with warm golden banana slices covered with melted glossy dark chocolate and chopped roasted hazelnuts, a small dollop of white cream on top in the middle of each pan, a light dusting of cinnamon, a plain teaspoon beside the pans."),
 TiramisuBowl=dict(key='TiramisuBowl', suess=True, hook='Nur für dich:', titel=['TIRAMISU-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=620,
  zutaten=[Z('8 Stück','Löffelbiskuits','loeffelbiskuit','loeffelbiskuit',st=8), Z('150 g','Skyr','skyr','skyr',150), Z('60 g','Frischkäse light','frischkaese_light','frischkaese',60), Z('80 ml','Espresso','espresso','espresso',80),
           Z('15 g','Erythrit','erythrit','erythrit',15), Z('1 TL','Backkakao','backkakao','kakao',5), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=[], exnut=[],
  intro='Ein ganzes Tiramisu nur für mich allein, das war früher höchstens ein Traum. Jetzt mache ich es in der kleinen Form: Löffelbiskuits in Espresso getunkt, dicke Creme aus Skyr und Frischkäse, viel Kakao darüber. Ohne rohes Ei, ohne Backen und in zehn Minuten geschichtet: {k} kcal und {p} g Eiweiß die ganze Bowl statt 620 mit Mascarpone!',
  schritte=['Skyr, Frischkäse, Erythrit und Vanille cremig rühren.',
            'Die Hälfte der Löffelbiskuits kurz in den abgekühlten Espresso tunken, eine kleine Auflaufform (15 × 10 cm) damit auslegen und die halbe Creme daraufstreichen.',
            'Die restlichen Löffelbiskuits tunken, darauflegen und mit der übrigen Creme bedecken.',
            'Mindestens 1 Stunde kalt stellen und kurz vor dem Essen dick mit Kakao bestäuben.'],
  frage='Tiramisu: klassisch mit Kaffee oder lieber fruchtig?', tags='#tiramisu #bowl #nurfürdich #ohnebacken #fitmitkev', name='Tiramisu-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='☕',
  prompt=_BOWL+"filled with tiramisu, layers of coffee-soaked ladyfinger biscuits and thick white cream, the top evenly dusted with dark cocoa powder, a plain teaspoon has taken one scoop out of the front corner clearly showing two brown biscuit layers and two thick white cream layers."),
 Kaeseigel=dict(key='Kaeseigel', suess=False, hook='Kennst du ihn noch?', titel=['KÄSEIGEL','IN LEICHT'], portion='pro Portion', anzahl=8, vs=260,
  zutaten=[Z('300 g','Käse light (am Stück)','kaese_light','kaesescheiben',300), Z('200 g','Ananas (Dose)','ananas','ananas',200), Z('150 g','Kleine Tomaten','frische_tomaten','tomate',150), Z('150 g','Gewürzgurken','gewuerzgurken','gurken',150),
           Z('½ Stück','Weißkohl (als Igel)','weisskohl','weisskohl',0)],
  ex=['40 Holzspieße, 2 Pfefferkörner für die Augen'], exnut=[],
  intro='Auf jeder Feier in den Siebzigern und Achtzigern stand er auf dem Tisch, und die Kinder haben zuerst die Ananas stibitzt: der Käseigel. Ich habe ihn für Silvester zurückgeholt, mit leichterem Käse und vielen Gürkchen dazwischen. In 20 Minuten ist er gesteckt, und alle holen ihr Handy raus: {k} kcal und {p} g Eiweiß pro Portion (5 Spieße) statt 260 mit Gouda und Salami!',
  schritte=['Den halben Kohlkopf waschen, trocken tupfen und mit der Schnittfläche nach unten auf einen Teller legen. Zwei Pfefferkörner als Augen und eine kleine Tomate als Nase feststecken.',
            'Den Käse in 40 Würfel schneiden. Die Ananas abtropfen lassen und in Stücke teilen, die Gurken in Scheiben schneiden, die Tomaten waschen.',
            'Auf jeden Holzspieß einen Käsewürfel und dazu Ananas, Tomate oder Gurke stecken.',
            'Die Spieße dicht an dicht in den Kohl stecken, nur das Gesicht bleibt frei. Bis zum Servieren kalt stellen. Aus dem Kohl wird am nächsten Tag Krautsalat.'],
  frage='Käseigel: mit Weintrauben, Ananas oder Gurke?', tags='#käseigel #silvester #fingerfood #partyrezepte #fitmitkev', name='Käseigel in leicht', menge='8 Portionen, 40 Spieße', emo='🦔',
  prompt="A retro party cheese hedgehog on a round white plate"+FORM.replace('dish','plate')+"half a round pale green cabbage lying flat side down as the body, completely covered with many wooden toothpicks, each holding a yellow cheese cube together with a yellow pineapple piece, a small red cherry tomato or a round green pickle slice, at the front a bare rounded snout with two black peppercorn eyes and one tiny red tomato as the nose, cute and tidy."),
 CurrywurstNudel=_rep('g120','CurrywurstNudel',hook='Pommesbude trifft Auflauf:',vs=850,emo='😋',
  intro='Nach Gans, Ente und Klößen darf es heute einfach mal Currywurst sein: Geflügelwürstchen und Nudeln in einer würzigen Currysoße, Käse darüber und ab in den Ofen. Eine Form, alle werden satt, und es schmeckt wie an der Bude: {k} kcal und {p} g Eiweiß pro Portion statt 850 für Currywurst mit Pommes!',
  frage='Currywurst: scharf oder mild?',tags='#currywurst #nudelauflauf #auflauf #familienessen #fitmitkev',
  prompt="A deep oval white ceramic baking dish with a baked currywurst pasta casserole"+FORM+"penne pasta in thick red curry tomato sauce with many golden brown sausage slices, bubbling melted golden cheese on top, a dusting of yellow curry powder and a little chopped green parsley, one generous portion already lifted out onto a small white plate in front showing penne, sausage slices and red sauce, a plain fork beside the small plate."),
 Ofenkartoffel=_rep('g120','Ofenkartoffel',hook='Mit viel Kräuterquark:',titel=['OFENKARTOFFEL','WIE VOM IMBISS'],vs=650,name='Ofenkartoffel wie vom Imbiss mit Kräuterquark',menge='4 Portionen',emo='🥔',
  intro='Außen knusprig, innen weich, aufgebrochen und mit einem ganzen Berg Kräuterquark gefüllt: So eine dicke Ofenkartoffel hole ich mir sonst am Imbissstand. Zu Hause kommen noch Gurke und Kochschinken dazu, dann ist es ein richtiges Mittagessen: {k} kcal und {p} g Eiweiß pro Portion statt 650 mit Sour Cream und Butter!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln waschen, mit einer Gabel einstechen, mit Öl, Salz und Paprikapulver einreiben und 50–60 Minuten backen, bis sie weich sind.',
            'Quark, Frischkäse und Milch glatt rühren. Kräuter fein hacken, Knoblauch pressen und unterrühren, mit Salz und Pfeffer abschmecken.',
            'Die Gurke klein würfeln, den Kochschinken in Streifen schneiden.',
            'Die Kartoffeln oben kreuzweise einschneiden, auseinanderdrücken, mit reichlich Kräuterquark füllen und Schinken und Gurke darübergeben.'],
  frage='Ofenkartoffel: Schale mitessen oder liegen lassen?',tags='#ofenkartoffel #kräuterquark #imbiss #kartoffeln #fitmitkev',
  prompt="A round white dinner plate"+FORM.replace('dish','plate')+"with one very large baked potato with crispy golden brown skin, cut crosswise on top and pushed open so the fluffy yellow inside shows, filled with a huge heap of white herb quark speckled with green chives and parsley, topped with thin strips of pink cooked ham and small green cucumber cubes, a plain fork on the right beside the plate."),
 KrokettenAuflauf=dict(key='KrokettenAuflauf', suess=False, hook='Kroketten mal anders:', titel=['KROKETTEN-','AUFLAUF'], portion='pro Portion', anzahl=5, vs=720,
  zutaten=[Z('500 g','Kroketten (TK)','kroketten','kroketten',500), Z('500 g','Rinderhack (mager)','rinderhack','hack',500), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80),
           Z('150 g','Mais','mais','mais',150), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('200 ml','Gemüsebrühe','gemuesebruehe','bruehe',200), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['Salz, Pfeffer','etwas Petersilie'], exnut=[],
  intro='Kroketten gab es bei uns immer nur an Feiertagen neben dem Braten, und es waren jedes Mal zu wenige. Hier sind sie die Hauptsache: unten cremiges Hackfleisch mit Mais, oben liegen sie dicht an dicht und werden im Ofen knusprig, dann noch Käse darüber: {k} kcal und {p} g Eiweiß pro Portion statt 720 mit Sahne und Gouda!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Zwiebel würfeln und mit dem Hackfleisch in einer beschichteten Pfanne krümelig braten. Mit Paprikapulver, Salz und Pfeffer würzen.',
            'Den Mais dazugeben, die Brühe angießen, den Frischkäse einrühren und 3 Minuten köcheln lassen. In eine Auflaufform (20 × 30 cm) füllen.',
            'Die gefrorenen Kroketten in Reihen dicht an dicht darauflegen und 20 Minuten backen.',
            'Den Käse darüberstreuen, weitere 10 Minuten goldbraun überbacken und mit Petersilie bestreuen.'],
  frage='Kroketten: aus dem Ofen oder aus der Fritteuse?', tags='#kroketten #auflauf #hackfleisch #familienessen #fitmitkev', name='Kroketten-Auflauf mit Hackfleisch', menge='5 Portionen, Auflaufform 20 × 30 cm', emo='🤤',
  prompt="A rectangular white ceramic baking dish with a croquette casserole"+FORM+"many golden brown crispy cylindrical potato croquettes lying tightly side by side in neat rows on top, melted bubbling golden cheese over them, a little chopped green parsley, underneath a creamy ground beef filling with yellow corn kernels, one square portion already lifted out onto a small white plate in front clearly showing the croquettes on top and the creamy meat layer below, a plain fork beside the small plate."),
 WindbeutelTorte=dict(key='WindbeutelTorte', suess=True, hook='Ganz ohne Backen:', titel=['WINDBEUTEL-','TORTE'], portion='pro Stück', anzahl=12, vs=390,
  zutaten=[Z('250 g','Mini-Windbeutel (TK)','miniwindbeutel','miniwindbeutel',250), Z('600 g','Skyr','skyr','skyr',600), Z('250 g','Magerquark','magerquark','quark',250), Z('120 g','Butterkekse','butterkekse','butterkekse',120),
           Z('40 g','Butter','butter','butter',40), Z('1 Glas','Sauerkirschen (350 g)','sauerkirschen','sauerkirschen_glas',350), Z('90 g','Erythrit','erythrit','erythrit',90), Z('2 EL','Speisestärke','speisestaerke','speisestaerke',20)],
  ex=['2 Päckchen Sofort-Gelatine','1 TL Vanilleextrakt'], exnut=[],
  intro='Wenn diese Torte auf dem Tisch steht, fragt garantiert jemand nach dem Rezept: ein Boden aus Butterkeksen, darauf kleine Windbeutel aus der Tiefkühltruhe, versteckt in einer dicken Creme, und obendrauf Kirschen. Der Ofen bleibt aus, und die Creme ist bei mir aus Skyr und Quark: {k} kcal und {p} g Eiweiß pro Stück statt 390 mit Sahne und Schmand!',
  schritte=['Die Butterkekse fein zerbröseln, mit der geschmolzenen Butter mischen und in eine mit Backpapier ausgelegte Springform (26 cm) drücken. Kalt stellen.',
            'Skyr, Quark, Erythrit und Vanille glatt rühren, die Sofort-Gelatine einrühren. Ein Drittel der Creme auf den Boden streichen, die gefrorenen Mini-Windbeutel dicht daraufsetzen und mit der restlichen Creme bedecken.',
            'Die Kirschen mit ihrem Saft aufkochen. Die Speisestärke mit 3 EL Wasser anrühren, einrühren, 1 Minute köcheln und abkühlen lassen.',
            'Die Kirschen auf der Torte verteilen, mindestens 3 Stunden kalt stellen und in 12 Stücke schneiden.'],
  frage='Windbeutel: mit Kirschen, mit Schokolade oder pur?', tags='#windbeuteltorte #torte #ohnebacken #kirschen #fitmitkev', name='Windbeutel-Torte ohne Backen', menge='12 Stücke, Springform 26 cm', emo='🍒',
  prompt="A whole round no-bake cream puff cake on a round white cake plate"+FORM.replace('dish','plate')+"a thin golden biscuit crumb base, a high layer of white cream with whole small golden cream puffs hidden inside, the top covered with a glossy dark red cherry topping with whole cherries, one slice cut out and lying on a small white plate in front clearly showing two round golden cream puffs cut in half inside the white cream, a plain fork beside the small plate."),
 NudelsalatNacht=_rep('g102','NudelsalatNacht',hook='Für die Silvesterfeier:',vs=700,name='Omas Nudelsalat über Nacht',menge='4 Portionen',emo='🥗',
  intro='Ohne Nudelsalat ist Silvester kein Silvester: mit Erbsen, Gewürzgurken, Paprika, Schinken und Ei, genau so stand er bei Oma in der großen Schüssel. Am Abend vorher gemacht schmeckt er am besten. Die Soße ist bei mir aus Skyr, Senf und Gurkenwasser statt aus Mayonnaise: {k} kcal und {p} g Eiweiß pro Portion statt 700 mit Mayo und Fleischwurst!',
  frage='Nudelsalat: mit Mayo oder mit Joghurt?',tags='#nudelsalat #silvester #partysalat #buffet #fitmitkev',
  prompt="A large round white ceramic salad bowl"+FORM.replace('dish','bowl')+"filled to the top with creamy pasta salad made of spiral fusilli pasta in a light white dressing, mixed with green peas, small red bell pepper cubes, small diced green pickles and small pink ham cubes, halved hard-boiled eggs with bright yellow yolks arranged on top, sprinkled with chopped green chives, a large plain serving spoon lying on the table right beside the bowl."),
 Schokofondue=dict(key='Schokofondue', suess=True, hook='Für den Silvesterabend:', titel=['SCHOKO-FONDUE','IN LEICHT'], portion='pro Portion', anzahl=6, vs=620,
  zutaten=[Z('150 g','Zartbitterschokolade','zartbitterschokolade','schokolade',150), Z('250 ml','Milch (1,5 %)','milch','milch',258), Z('20 g','Backkakao','backkakao','kakao',20), Z('1 EL','Speisestärke','speisestaerke','speisestaerke',10),
           Z('30 g','Erythrit','erythrit','erythrit',30), Z('2 Stück','Bananen','banane','banane',st=2), Z('1 Stück','Ananas','ananas','ananas',500), Z('2 Stück','Birnen','birne','birne',300)],
  ex=['1 Spritzer Zitronensaft'], exnut=[],
  intro='Alle sitzen um den Topf, jeder hat seine Gabel, und wer sein Obst verliert, muss abwaschen: So geht bei uns Schoko-Fondue. Meine Soße ist aus Zartbitterschokolade, Kakao und Milch statt aus Sahne, bleibt schön dick und glänzt trotzdem: {k} kcal und {p} g Eiweiß pro Portion mit Obst statt 620!',
  schritte=['Die Speisestärke mit Kakao, Erythrit und 50 ml Milch glatt rühren.',
            'Die restliche Milch aufkochen, die Mischung einrühren und 1 Minute köcheln lassen. Vom Herd nehmen und die gehackte Schokolade darin schmelzen.',
            'Bananen, Ananas und Birnen in mundgerechte Stücke schneiden. Bananen und Birnen mit etwas Zitronensaft beträufeln, dann bleiben sie hell.',
            'Die Soße in einen kleinen Fonduetopf füllen, auf kleiner Flamme warm halten und das Obst eintunken. Wird sie zu fest, einfach einen Schluck Milch einrühren.'],
  frage='Was tunkt ihr zuerst: Banane, Ananas oder Birne?', tags='#schokofondue #fondue #silvester #dessert #fitmitkev', name='Schoko-Fondue mit Obst', menge='6 Portionen', emo='🍫',
  prompt="A small round white ceramic fondue pot filled with thick glossy melted dark chocolate sauce standing on a large round white plate"+FORM.replace('dish','plate')+"around the pot on the plate fresh fruit pieces: thick banana slices, yellow pineapple cubes and pear wedges, one long plain fondue fork with a banana slice half dipped in chocolate dripping over the pot, no burner flame, no strawberries, no bottles."),
 GyrosBowl=_rep('g96','GyrosBowl',hook='Nur für dich:',vs=800,name='Gyros-Bowl nur für dich',menge='1 Bowl, kleine Auflaufform 15 × 10 cm',emo='🥙',
  zutaten=[Z('125 g','Hähnchenbrust','haehnchenbrust','haehnchen',125), Z('40 g','Reis (roh)','reis','reis',40), Z('1 EL','Gyrosgewürz','gyrosgewuerz','gyrosgewuerz',0), Z('½ Stück','Rote Paprika','rote_paprika','paprika_st',st=0.5),
           Z('½ Stück','Zwiebel','zwiebel','zwiebel',st=0.5), Z('100 g','Skyr','skyr','skyr',100), Z('¼ Stück','Salatgurke','salatgurke','gurke',80), Z('15 g','Reibekäse light','reibekaese_light','reibekaese',15)],
  intro='Gyros wie beim Griechen, aber in der kleinen Form und ganz allein für dich: unten Reis, darauf Hähnchen-Gyros mit Paprika und Zwiebeln, obendrauf eine Haube aus Skyr-Tzatziki und Käse, die im Ofen goldgelb wird: {k} kcal und {p} g Eiweiß die ganze Bowl statt 800 für den Gyros-Teller!',
  frage='Gyros: mit Pommes, mit Reis oder im Brot?',tags='#gyros #bowl #nurfürdich #tzatziki #fitmitkev',
  prompt=_BOWL+"filled with white rice at the bottom, juicy brown spiced chicken gyros strips with red bell pepper strips and onion strips piled on top, a thick white tzatziki cream layer with lightly browned melted golden cheese covering one half, a few thin cucumber slices on top, a plain fork beside the dish."),
 RacletteBlech=dict(key='RacletteBlech', suess=False, hook='Silvester ohne Warten:', titel=['RACLETTE','VOM BLECH'], portion='pro Portion', anzahl=4, vs=950,
  zutaten=[Z('800 g','Kleine Kartoffeln','kartoffeln','kartoffeln',800), Z('160 g','Raclettekäse','kaesescheiben','raclette',160), Z('200 g','Kochschinken','kochschinken','kochschinken',200), Z('250 g','Champignons','champignons','champignons',250),
           Z('2 Stück','Rote Paprika','rote_paprika','paprika_st',st=2), Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1), Z('150 g','Gewürzgurken','gewuerzgurken','gurken',150), Z('250 g','Skyr','skyr','skyr',250)],
  ex=['1 EL Öl, 1 TL Paprikapulver','½ Bund Schnittlauch, Salz, Pfeffer'], exnut=[[90,0,0,10]],
  intro='Raclette ist gemütlich, aber wenn zehn Leute auf acht Pfännchen warten, wird es laut am Tisch. Deshalb kommt bei mir alles auf ein Blech: Kartoffeln, Champignons, Paprika und Schinken, obendrauf der Raclettekäse, bis er zerläuft. Dazu Gurken und ein Kräuter-Dip: {k} kcal und {p} g Eiweiß pro Portion statt 950!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln waschen, halbieren, mit Öl, Salz und Paprikapulver auf einem Backblech mischen und 25 Minuten backen.',
            'Champignons, Paprika und Zwiebel in Stücke schneiden, dazugeben und weitere 15 Minuten backen.',
            'Den Schinken darüber verteilen, den Käse in Stücken auflegen und 5 Minuten überbacken, bis er zerläuft.',
            'Den Skyr mit Schnittlauch, Salz und Pfeffer verrühren und mit den Gewürzgurken dazu servieren.'],
  frage='Was muss bei euch unbedingt ins Raclette-Pfännchen?', tags='#raclette #silvester #ofengericht #kartoffeln #fitmitkev', name='Raclette vom Blech', menge='4 Portionen, 1 Backblech', emo='🧀',
  prompt="A dark metal baking sheet"+FORM.replace('dish','baking sheet')+"covered with golden brown roasted small halved potatoes, browned mushrooms, red bell pepper pieces, red onion wedges and pieces of pink ham, generously covered with melted stretchy pale yellow raclette cheese with a few golden brown spots, small green pickles and chopped chives on top, a small white bowl of white herb dip standing on the front right corner of the baking sheet."),
 SpaetzleBuch=dict(key='SpaetzleBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['SPÄTZLE MIT','PILZ-RAHMSOSSE'], portion='pro Portion', anzahl=4, vs=750, fix=(385,25,None,None),
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('350 g','Skyr','skyr','skyr',350), Z('2 Stück','Eier','eier','ei',st=2), Z('50 ml','Milch (1,5 %)','milch','milch',50),
           Z('400 g','Champignons','champignons','champignons',400), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('200 ml','Gemüsebrühe','gemuesebruehe','bruehe',200), Z('1 Bund','Petersilie','petersilie','petersilie',0)],
  ex=['Salz, Pfeffer','1 TL Öl'], exnut=[],
  intro='Selbst gemachte Spätzle mit Skyr im Teig, dazu eine cremige Champignon-Rahmsoße ganz ohne Sahne.',
  schritte=['Mehl, 200 g Skyr, Eier, Milch und 1 TL Salz zu einem zähen Teig schlagen und 10 Minuten ruhen lassen.',
            'Teig durch eine Spätzlepresse oder vom Brett in sprudelndes Salzwasser schaben, 2–3 Minuten kochen und abschöpfen.',
            'Champignons und Zwiebel in einer Pfanne mit 1 TL Öl anbraten, Brühe angießen, 5 Minuten köcheln, 150 g Skyr unterrühren, mit Salz, Pfeffer und Petersilie abschmecken und zu den Spätzle geben.'],
  frage='Spätzle: selbst gemacht oder aus der Packung?', tags='#spätzle #champignons #rahmsoße #vegetarisch #fitmitkev', name='Skyr-Spätzle mit Champignon-Rahmsoße', menge='4 Portionen', emo='🍄',
  prompt="A large deep round white plate"+FORM.replace('dish','plate')+"with a generous heap of homemade golden yellow German spaetzle noodles covered with a creamy light brown mushroom sauce with many browned mushroom slices, sprinkled with fresh chopped green parsley, a plain fork on the right beside the plate."),
 Bananenschnitten=dict(key='Bananenschnitten', suess=True, hook='Davon bleibt nichts übrig:', titel=['BANANEN-','SCHNITTEN'], portion='pro Stück', anzahl=16, vs=320,
  zutaten=[Z('3 Stück','Eier','eier','ei',st=3), Z('110 g','Erythrit','erythrit','erythrit',110), Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('5 Stück','Bananen','banane','banane',st=5),
           Z('500 g','Skyr','skyr','skyr',500), Z('250 g','Magerquark','magerquark','quark',250), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100), Z('80 g','Erdbeer-Fruchtaufstrich','erdbeer_fruchtaufstrich','fruchtaufstrich',80)],
  ex=['40 ml neutrales Öl, 2 TL Backpulver','1 Päckchen Sofort-Gelatine, 1 TL Vanilleextrakt','1 TL Öl für den Guss'], exnut=[[376,0,0,41.8]],
  intro='Wenn die Bananen in der Obstschale braune Punkte bekommen, freue ich mich: Dann gibt es Bananenschnitten. Lockerer Boden, ein bisschen Erdbeer-Fruchtaufstrich, ganze Bananen, dicke Vanillecreme und knackende Schokolade obendrauf. In der Creme steckt Skyr statt Buttercreme: {k} kcal und {p} g Eiweiß pro Stück statt 320!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine eckige Form (20 × 30 cm) mit Backpapier auslegen. Eier mit 60 g Erythrit 4 Minuten schaumig schlagen, das Öl unterrühren, Mehl und Backpulver unterheben. 15 Minuten backen und auskühlen lassen.',
            'Den Boden mit dem Fruchtaufstrich bestreichen. Die Bananen längs halbieren und dicht an dicht darauflegen.',
            'Skyr, Quark, 50 g Erythrit und Vanille glatt rühren, die Sofort-Gelatine einrühren und die Creme auf die Bananen streichen. Kalt stellen, bis sie fest ist.',
            'Die Schokolade mit 1 TL Öl schmelzen, dünn darüberstreichen, fest werden lassen und mit einem heißen Messer in 16 Stücke schneiden.'],
  frage='Banane im Kuchen: ja bitte oder lieber nicht?', tags='#bananenschnitten #bananenkuchen #blechkuchen #backen #fitmitkev', name='Bananenschnitten mit Vanillecreme', menge='16 Stücke, eckige Form 20 × 30 cm', emo='🍌',
  prompt="Rectangular banana cream slices on a light wooden board"+FORM.replace('dish','board')+"each slice with a thin golden sponge base, a thin red jam line, a layer of whole banana halves, a thick white vanilla cream layer and a thin shiny cracked dark chocolate topping, several slices standing close together and one slice lying in front clearly showing all layers from the side."),
 Obstboden=dict(key='Obstboden', suess=True, hook='Sonntags um drei:', titel=['OMAS','OBSTBODEN'], portion='pro Stück', anzahl=12, vs=250,
  zutaten=[Z('3 Stück','Eier','eier','ei',st=3), Z('80 g','Erythrit','erythrit','erythrit',80), Z('120 g','Dinkelmehl','dinkelmehl','dinkelmehl',120), Z('400 ml','Milch (1,5 %)','milch','milch',412),
           Z('35 g','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',35), Z('1 Dose','Mandarinen (175 g)','mandarinen','mandarinen',175), Z('1 Dose','Pfirsichhälften (250 g)','pfirsichhaelften','pfirsich_dose',250), Z('100 g','Himbeeren (TK)','himbeeren','himbeeren',100)],
  ex=['30 ml neutrales Öl, 2 TL Backpulver','1 Päckchen klarer Tortenguss'], exnut=[[248,0,0,27.6],[40,0,10,0]],
  intro='Sonntags um drei stand er auf der Kaffeetafel, und jeder wusste schon vorher, welches Stück er haben will: lockerer Boden, Vanillepudding, buntes Obst aus der Dose und glänzender Tortenguss. Geht schnell, braucht keine Sahne, und auf einmal sitzt man wieder bei Oma in der Küche: {k} kcal und {p} g Eiweiß pro Stück statt 250!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Obstbodenform (28 cm) gut einfetten. Eier mit 50 g Erythrit 4 Minuten schaumig schlagen, das Öl unterrühren, Mehl und Backpulver unterheben. 15 Minuten backen, stürzen und auskühlen lassen.',
            'Das Puddingpulver mit 30 g Erythrit und 50 ml Milch glatt rühren. Die restliche Milch aufkochen, das Pulver einrühren, 1 Minute köcheln, etwas abkühlen lassen und auf dem Boden verstreichen.',
            'Das Obst abtropfen lassen, die Pfirsiche in Spalten schneiden und alles im Kreis auf den Pudding legen.',
            'Den Tortenguss nach Packungsangabe zubereiten, über das Obst geben, kalt stellen und in 12 Stücke schneiden.'],
  frage='Obstboden: mit Mandarinen, Erdbeeren oder Kirschen?', tags='#obstboden #obstkuchen #omasrezepte #kaffeezeit #fitmitkev', name='Omas Obstboden mit Pudding und Tortenguss', menge='12 Stücke, Obstbodenform 28 cm', emo='🥰',
  prompt="A whole round German fruit flan cake (Obstboden) on a round white cake plate"+FORM.replace('dish','plate')+"a golden sponge flan base with a fluted rim, yellow vanilla pudding and neat colorful circles of orange mandarin segments, yellow peach slices and red raspberries on top, covered with a clear shiny glaze, one slice cut out and lying on a small white plate in front clearly showing the sponge, the yellow pudding layer and the glazed fruit, a plain fork beside the small plate."),
 Nusszopf=dict(key='Nusszopf', suess=True, hook='Wie vom Bäcker:', titel=['NUSSZOPF','OHNE HEFE'], portion='pro Scheibe', anzahl=16, vs=320,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('200 g','Magerquark','magerquark','quark',200), Z('1 Stück','Ei','ei','ei',st=1), Z('140 ml','Milch (1,5 %)','milch','milch',144),
           Z('150 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',150), Z('120 g','Erythrit','erythrit','erythrit',120), Z('50 ml','Neutrales Öl','oel','oel',46), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=['1 Päckchen Backpulver, 1 Prise Salz','40 g Puder-Erythrit oder Puderzucker für den Guss'], exnut=[],
  intro='Einen Nusszopf habe ich lange nur beim Bäcker gekauft, weil mir Hefeteig zu viel Arbeit war. Dieser hier braucht keine Hefe: Quark-Öl-Teig ausrollen, Nussfüllung darauf, einmal längs durchschneiden und die zwei Stränge umeinander drehen. Sieht nach großer Backkunst aus, ist es aber nicht: {k} kcal und {p} g Eiweiß pro Scheibe statt 320 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Quark, Öl, Ei, 40 ml Milch, 60 g Erythrit und Salz verrühren, Mehl und Backpulver unterkneten.',
            'Für die Füllung Haselnüsse, 60 g Erythrit, Zimt und 100 ml heiße Milch verrühren.',
            'Den Teig auf etwas Mehl zu einem Rechteck (30 × 40 cm) ausrollen, mit der Füllung bestreichen und von der langen Seite aufrollen. Die Rolle längs durchschneiden und die beiden Stränge mit der Schnittfläche nach oben umeinander drehen.',
            'Auf ein Backblech mit Backpapier legen und 30 Minuten goldbraun backen. Das Puder-Erythrit mit 1 EL Wasser glatt rühren und über den abgekühlten Zopf geben.'],
  frage='Nusszopf: mit Guss oder pur?', tags='#nusszopf #ohnehefe #quarkölteig #backen #fitmitkev', name='Nusszopf ohne Hefe', menge='16 Scheiben, 1 Backblech', emo='🌰',
  prompt="A long braided twisted golden brown hazelnut plait bread (Nusszopf) on a light wooden board"+FORM.replace('dish','board')+"the two twisted strands clearly showing dark brown nut filling between golden dough, a thin white sugar glaze drizzled over it, three slices cut off and lying in front clearly showing the swirls of brown nut filling inside the soft dough."),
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
PLURAL={'KaeseSchinkenWaffeln','SchokoBananen','Bananenschnitten'}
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
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, nothing else on the table, the left third of the table is completely empty, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace(P_END,'')
    if 'Homemade, standing' not in _r['prompt']: _r['prompt']=_r['prompt'].rstrip()+_SUF
    assert 'glass' not in _r['prompt'].lower().replace('no glasses','').replace('no glass',''), _k
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor','esn') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
