# -*- coding: utf-8 -*-
# G119 – Fr 11.12.2026, 10 Rezepte + Buch-Rezept 20:15 (Mehrwert MW18 17:15 schon eingeplant).
# Menge wie an den Test-Tagen: Mo 7.12. (20 Beiträge) 932.888 Aufrufe, Mi 9.12. (12) 938.638 – mehr Beiträge brachten zuletzt nicht mehr Aufrufe.
# Regeln: 2–3 Bowls „nur für dich“, 3 herzhafte, Top-20-Wiederholer frühestens nach 14 Tagen, Varianten der Treffer vom Vortag
#   (Pingui-Bowl 51.284 = 8-fach, Pizzabrötchen 25.788). Meta: kein Bildbeitrag 06:20–07:40 und 17:20–18:40, 4–5 Hashtags, Frage im Text.
#   06:10 Zimtschnecken-Overnight-Oats   Bowl · Wiederholer Top 20 (g97, zuletzt 19.11.), neues Foto
#   08:20 Pizza-Schnecken aus Skyr-Teig  herzhaft · Variante zum Treffer Pizzabrötchen (g93, zuletzt 15.11.), neues Foto
#   09:40 Winter-Wölkchen                Wiederholer Top 20 (g102, zuletzt 25.11.), neues Foto
#   11:00 Lebkuchen-Skyr-Kuchen          TEST 11:00 · neu (Skyr-Kuchen-Familie = Geldmaschine)
#   11:40 Yogurette-Bowl                 Bowl · neu, Variante zum Treffer Pingui-Bowl
#   12:20 Champignons mit Knoblauchsoße  herzhaft · Weihnachtsmarkt (g91, zuletzt 13.11.), neues Foto
#   13:00 Cranberry-Schnitten            USA-Test (Vorbild Cranberry Crumb Bars) · neu
#   14:20 Raffaello-Bowl                 Bowl · neu, Variante zur Raffaello-Torte (6.12., 1,4-fach)
#   15:40 Gyros-Auflauf                  herzhaft · Wiederholer (g89, zuletzt 26.11.), neues Foto
#   16:40 Engelsaugen                    Wiederholer (g90, zuletzt 26.11.; Volltreffer im Oktober), neues Foto
# Buch-Rezept 20:15: Zimt-Schoko-Crossies (1 von 36 aus „Weihnachtsbäckerei in leicht“, im Buch aus G75; Werte 50 kcal / 1 g wie im Archiv und Buch).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G119'
NUT.setdefault('cranberries',(46,0.4,12,0.1))
NUT.setdefault('fruchtaufstrich',(160,0.3,38,0.1))
def _rep(mod,key,hook,prompt,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
SCHALE=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
NEU=dict(
 ZimtschneckenOats=_rep('g97','ZimtschneckenOats','Frühstück für dich:',
  "Two simple clear glass jars"+SCHALE.replace('dish','jars')+"filled with creamy beige cinnamon overnight oats, each topped with a thick white cream cheese frosting swirl and a light dusting of cinnamon, one jar in front with a spoon in it, a small bowl of ground cinnamon and two cinnamon sticks beside the jars, no cinnamon rolls, no nuts, no fruit.",
  tags='#overnightoats #zimtschnecken #frühstück #nurfürdich #fitmitkev', frage='Zimtschnecke: lieber im Glas zum Löffeln oder frisch vom Bäcker?'),
 PizzaSchnecken=_rep('g93','PizzaSchnecken','Ohne Hefe:',
  "Twelve golden baked pizza pinwheel rolls on a baking tray lined with baking paper"+SCHALE.replace('dish','tray')+"each roll showing a tight spiral of soft golden dough with red tomato sauce, small pieces of pink ham and golden melted cheese inside, one roll on a small white plate in front pulled slightly apart showing the soft spiral, a small bowl of dried oregano beside the tray, no salami, no olives, no basil leaves.",
  tags='#pizzaschnecken #pizza #skyrteig #rezept #fitmitkev'),
 WinterWoelkchen=_rep('g102','WinterWoelkchen','Ohne Butter, ohne Mehl:',
  "Many small round soft pale golden cookie clouds (German Wölkchen), each a small domed mound dusted with snow-white powdered sweetener and a light touch of cinnamon, piled on a round white plate"+PLATTE+"one cookie broken in half in front showing the soft moist pale inside, a small bowl of ground almonds and two cinnamon sticks beside the plate, no coconut, no chocolate, no jam.",
  tags='#wölkchen #plätzchen #zimt #backen #fitmitkev'),
 Champignons=_rep('g91','Champignons','Wie vom Weihnachtsmarkt:',
  "A shallow white bowl"+SCHALE.replace('dish','bowl')+"filled with golden brown pan-fried halved button mushrooms with soft onion pieces, topped with a thick dollop of white creamy garlic yogurt sauce and freshly chopped green parsley, a wooden skewer fork stuck into one mushroom, a garlic bulb and a small bowl of chopped parsley beside the bowl, no bread, no meat.",
  tags='#champignons #knoblauch #weihnachtsmarkt #rezept #fitmitkev'),
 GyrosAuflauf=_rep('g89','GyrosAuflauf','Wie vom Griechen:',
  "A rectangular white baking dish"+SCHALE+"filled with a baked casserole of sliced potatoes and spiced golden brown gyros-style chicken strips with red bell pepper pieces and onions, topped with golden melted cheese, a large spoon has taken one portion out of the front corner showing the layers of potato slices and gyros meat from the side, a small white bowl of tzatziki with cucumber beside the dish, no pita, no salad leaves.",
  tags='#gyros #auflauf #rezept #einfacherezepte #fitmitkev'),
 Engelsaugen=_rep('g90','Engelsaugen','Wie bei Oma:',
  "Many small round pale golden shortbread thumbprint cookies (German Engelsaugen), each with a glossy red raspberry jam filled dimple in the center, piled on a round white plate"+PLATTE+"one cookie broken in half in front showing the crumbly pale inside, a small glass bowl of red raspberry jam beside the plate, no powdered sugar, no nuts, no chocolate.",
  tags='#engelsaugen #plätzchen #weihnachtsbäckerei #wiebeioma #fitmitkev'),
 # ---------------- NEU ----------------
 LebkuchenSkyr=dict(key='LebkuchenSkyr', suess=True, hook='Neu im Advent:', titel=['LEBKUCHEN-','SKYR-KUCHEN'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('750 g','Skyr','skyr','skyr',750), Z('3 Stück','Eier','eier','ei',st=3), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('3 TL','Lebkuchengewürz','lebkuchengewuerz','lebkuchengewuerz',6), Z('10 g','Backkakao','backkakao','kakao',10),
           Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60), Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Der Skyr-Kuchen bekommt seine Weihnachtsversion: cremig wie Käsekuchen, gewürzt wie Elisenlebkuchen, mit dünner Schokodecke und gerösteten Mandeln obendrauf. Ohne Boden, ohne Mehl, aus einer Schüssel: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück Käsekuchen vom Bäcker!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Springform (20 cm) mit Backpapier auslegen.',
            'Skyr, Eier, Puddingpulver, Erythrit, Lebkuchengewürz, Kakao und eine Prise Salz glatt rühren, in die Form füllen und 50 Minuten backen.',
            'Im Ofen bei leicht geöffneter Tür abkühlen lassen und mindestens 3 Stunden kalt stellen.',
            'Die Schokolade schmelzen und dünn auf dem Kuchen verstreichen. Die Mandelblättchen in einer Pfanne ohne Fett goldbraun rösten, darüberstreuen und den Kuchen in 8 Stücke schneiden.'],
  frage='Lebkuchen: lieber mit Schokolade oder mit Zuckerguss?', tags='#lebkuchen #skyrkuchen #käsekuchen #backen #fitmitkev',
  prompt="A round crustless baked cheesecake with a light warm brown spiced color, covered with a thin glossy dark chocolate layer and sprinkled with golden toasted sliced almonds, on a white cake plate"+PLATTE+"one slice cut out and lying on a small white plate in front clearly showing from the side the creamy smooth light brown spiced filling without any crust and the thin dark chocolate top with almonds, a small bowl of brown gingerbread spice powder and a few squares of dark chocolate beside the plate, no cookies, no star anise, no cream, no fruit."),
 YoguretteBowl=dict(key='YoguretteBowl', suess=True, hook='Nur für dich:', titel=['YOGURETTE-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=560,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('10 g','Backkakao','backkakao','kakao',10),
           Z('25 g','Erythrit','erythrit','erythrit',25), Z('200 g','Skyr','skyr','skyr',200), Z('80 g','Erdbeeren (TK)','erdbeeren','erdbeeren',80),
           Z('15 g','Zartbitterschokolade','zartbitterschokolade','schokolade',15), Z('½ TL','Backpulver','backpulver','backpulver',0)],
  ex=[], exnut=[],
  intro='Yogurette als Bowl nur für dich: unten ein saftiger Schoko-Biskuit, darauf eine dicke rosa Erdbeer-Joghurt-Creme aus Skyr, obendrauf Schokoraspeln. Schmeckt wie der Riegel aus der Kindheit: {k} kcal und {p} g Eiweiß die ganze Bowl statt 560 für eine Packung Yogurette!',
  schritte=['Ei, Mehl, Kakao, 15 g Erythrit, 50 g Skyr und Backpulver glatt rühren, in eine gefettete Glasform (15 × 10 cm) geben und bei 180 °C Ober-/Unterhitze 12 Minuten backen. Abkühlen lassen.',
            '60 g Erdbeeren auftauen lassen und fein pürieren. Mit 150 g Skyr und 10 g Erythrit glatt rühren und dick auf den Biskuit streichen.',
            'Die restlichen Erdbeeren klein schneiden und mit der geraspelten Schokolade darüberstreuen. 30 Minuten kalt stellen.'],
  frage='Yogurette: Wer hat früher auch zuerst die Füllung gegessen?', tags='#yogurette #bowl #erdbeeren #nurfürdich #fitmitkev',
  prompt="A small rectangular white ceramic baking dish"+SCHALE+"filled with a dark chocolate sponge layer at the bottom and a thick smooth pale pink strawberry yogurt cream layer on top, the top sprinkled with dark chocolate shavings and a few small pieces of red strawberry, a spoon has taken one scoop out of the front corner showing the dark sponge and the thick pink cream layer from the side, a few whole strawberries and squares of dark chocolate beside the dish, no glasses, no jars, no packaging."),
 CranberrySchnitten=dict(key='CranberrySchnitten', suess=True, hook='Saftig & knusprig:', titel=['CRANBERRY-','SCHNITTEN'], portion='pro Stück', anzahl=16, vs=290,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('60 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',60), Z('70 g','Butter (kalt)','butter','butter',70),
           Z('100 g','Skyr','skyr','skyr',100), Z('90 g','Erythrit','erythrit','erythrit',90), Z('300 g','Cranberries (TK)','preiselbeeren','cranberries',300),
           Z('1 Stück','Orange (Abrieb + Saft)','orange','orange',100), Z('15 g','Speisestärke','speisestaerke','speisestaerke',15)],
  ex=['1 TL Backpulver, 1 TL Zimt, 1 Prise Salz'], exnut=[],
  intro='Streuselschnitten mit fruchtig-säuerlichen Cranberries und einem Hauch Orange: unten ein knuspriger Boden, in der Mitte die rote Fruchtschicht, oben dicke Zimt-Streusel. Boden und Streusel sind derselbe Teig: {k} kcal pro Schnitte statt 290 für eine Streuselschnitte vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Form (20 × 30 cm) mit Backpapier auslegen.',
            'Mehl, Haferflocken, 70 g Erythrit, Backpulver, Zimt und Salz mischen. Kalte Butter in Stückchen und Skyr dazugeben und mit den Fingern zu Streuseln reiben. Zwei Drittel davon als Boden in die Form drücken und 10 Minuten vorbacken.',
            'Cranberries mit 20 g Erythrit, Orangenabrieb und -saft aufkochen. Die Speisestärke in 2 EL kaltem Wasser anrühren, einrühren und 1 Minute köcheln, bis es dick wird.',
            'Die Fruchtmasse auf dem Boden verteilen, die übrigen Streusel darüberstreuen und 30 Minuten goldbraun backen. Ganz abkühlen lassen und in 16 Schnitten schneiden.'],
  frage='Cranberries: kennst du sie schon frisch oder nur getrocknet?', tags='#cranberry #streuselkuchen #rezept #backen #fitmitkev',
  prompt="A rectangular crumb bar sheet cake cut into neat rectangular bars on a light wooden board"+HOLZ+"thick golden brown oat crumbles on top with glossy deep red cranberry filling peeking through, one bar on a small white plate in front clearly showing from the side a pale golden shortbread base, a thick glossy deep red cranberry layer and golden crumbles on top, a small bowl of fresh red cranberries and half an orange beside the board, no white chocolate, no icing, no cream."),
 RaffaelloBowl=dict(key='RaffaelloBowl', suess=True, hook='Ganz für dich allein:', titel=['RAFFAELLO-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=620,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('15 g','Kokosraspeln','kokosraspel','kokosraspel',15),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('150 g','Skyr','skyr','skyr',150), Z('30 g','Frischkäse light','frischkaese_light','frischkaese',30),
           Z('10 g','Mandeln (ganz)','mandeln','mandeln',10), Z('½ TL','Backpulver','backpulver','backpulver',0)],
  ex=['1 TL Vanilleextrakt'], exnut=[],
  intro='Raffaello als Bowl nur für dich: ein heller Kokos-Biskuit, darauf eine dicke weiße Vanille-Kokos-Creme, obendrauf Kokosraspeln und ganze Mandeln wie in der Praline. In 12 Minuten gebacken: {k} kcal und {p} g Eiweiß die ganze Bowl statt 620 für 10 Raffaello!',
  schritte=['Ei, Mehl, 10 g Kokosraspeln, 10 g Erythrit, 30 g Skyr und Backpulver glatt rühren, in eine gefettete Glasform (15 × 10 cm) geben und bei 180 °C Ober-/Unterhitze 12 Minuten backen. Abkühlen lassen.',
            '120 g Skyr mit Frischkäse, Vanille und 10 g Erythrit cremig rühren und dick auf den Biskuit streichen.',
            'Mit den übrigen Kokosraspeln bestreuen, die Mandeln darauflegen und 30 Minuten kalt stellen.'],
  frage='Raffaello oder Ferrero Rocher: Welche Praline nimmst du zuerst?', tags='#raffaello #kokos #bowl #nurfürdich #fitmitkev',
  prompt="A small rectangular white ceramic baking dish"+SCHALE+"filled with a pale golden coconut sponge layer at the bottom and a thick smooth snow-white vanilla coconut cream layer on top, the top generously sprinkled with white desiccated coconut and a few whole blanched almonds, a spoon has taken one scoop out of the front corner showing the pale sponge and the thick white cream layer from the side, a small bowl of desiccated coconut and a few whole almonds beside the dish, no glasses, no jars, no wafers, no packaging."),
 GriessBowl=dict(key='GriessBowl', suess=True, hook='Warm & cremig:', titel=['GRIESSBREI-BOWL','MIT KIRSCHEN'], portion='die ganze Bowl', anzahl=1, vs=480,
  zutaten=[Z('250 ml','Milch (1,5 %)','milch','milch',250), Z('35 g','Weichweizengrieß','griess','griess',35), Z('20 g','Erythrit','erythrit','erythrit',20),
           Z('100 g','Skyr','skyr','skyr',100), Z('120 g','Sauerkirschen (Glas)','sauerkirschen','sauerkirschen_glas',120), Z('5 g','Speisestärke','speisestaerke','speisestaerke',5),
           Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0), Z('1 Prise','Zimt','zimt','zimt',0)],
  ex=['1 Prise Salz','3 EL Kirschsaft aus dem Glas'], exnut=[],
  intro='Grießbrei wie bei Oma, nur cremiger und mit mehr Eiweiß: Der Skyr kommt zum Schluss unter den warmen Brei, obendrauf heiße Sauerkirschen mit einem Hauch Zimt. In 10 Minuten fertig: {k} kcal und {p} g Eiweiß die ganze Bowl statt 480 für eine Schüssel Grießbrei mit Zucker und Kirschen!',
  schritte=['Milch mit 15 g Erythrit, Vanille und einer Prise Salz aufkochen. Den Grieß einrieseln lassen und unter Rühren 3–4 Minuten dick quellen lassen. Vom Herd nehmen und den Skyr unterrühren.',
            'Die Kirschen mit 3 EL Kirschsaft, 5 g Erythrit und einer Prise Zimt erhitzen. Die Speisestärke in etwas kaltem Wasser glatt rühren, einrühren und kurz aufkochen.',
            'Den Grießbrei in eine Schüssel füllen und die heißen Kirschen darauf geben.'],
  frage='Grießbrei: warm mit Kirschen oder kalt mit Zimt und Zucker?', tags='#grießbrei #kirschen #wiebeioma #nurfürdich #fitmitkev',
  prompt="A wide shallow white ceramic bowl"+SCHALE.replace('dish','bowl')+"filled with thick creamy pale semolina pudding with a smooth glossy surface, topped with a generous heap of hot glossy dark red sour cherries in thick red cherry sauce with a light dusting of cinnamon, a spoon has taken one scoop out of the front showing the thick creamy semolina, a small bowl of whole red cherries and a cinnamon stick beside the bowl, no glass, no jars, no whipped cream, no mint."),
 # ---------------- 20:15 BUCH-REZEPT („Weihnachtsbäckerei in leicht“; Werte fest wie im Buch) ----------------
 CrossiesBuch=dict(key='CrossiesBuch', suess=True, hook='1 von 36 aus meinem Buch:', titel=['ZIMT-SCHOKO-','CROSSIES'], portion='pro Crossie', anzahl=20, vs=75, fix=(50,1,None,None),
  zutaten=[Z('80 g','Cornflakes','cornflakes','cornflakes',80), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100),
           Z('20 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',20), Z('1 TL','Zimt','zimt','zimt',0)],
  ex=['Prise Salz'], exnut=[],
  intro='', schritte=[], frage='Crossies: Kindheitserinnerung?', tags='#crossies #ohnebacken #weihnachtsbäckerei #rezeptbuch #fitmitkev',
  prompt="Twenty small rough chocolate cornflake clusters (German Schoko-Crossies) with golden toasted sliced almonds, glossy dark chocolate coating the golden cornflakes, arranged on a round white plate"+PLATTE+"one cluster broken in front showing the crunchy cornflakes inside, a small bowl of ground cinnamon and a cinnamon stick beside the plate, no coconut, no white chocolate, no sprinkles, no packaging."),
)
for _k,_r in NEU.items():
    _r.setdefault('kurz',['–','–','–'])
    if not _r['prompt'].endswith(P_END): _r['prompt']+=P_END
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar; das Buch-Rezept (fix) bleibt wie im Buch
R=list(ALLE.values())
PLURAL={'PizzaSchnecken','WinterWoelkchen','Champignons','CranberrySchnitten','Engelsaugen','CrossiesBuch'}
NAME={'ZimtschneckenOats':'Zimtschnecken-Overnight-Oats','PizzaSchnecken':'Pizza-Schnecken aus Skyr-Teig','WinterWoelkchen':'Winter-Wölkchen mit Zimt und Vanille',
      'LebkuchenSkyr':'Lebkuchen-Skyr-Kuchen','YoguretteBowl':'Yogurette-Bowl nur für dich','Champignons':'Champignons mit Knoblauchsoße wie vom Weihnachtsmarkt',
      'CranberrySchnitten':'Cranberry-Streusel-Schnitten','RaffaelloBowl':'Raffaello-Bowl nur für dich','GyrosAuflauf':'Gyros-Kartoffel-Auflauf mit Tzatziki',
      'Engelsaugen':'Engelsaugen wie bei Oma','GriessBowl':'Grießbrei-Bowl mit heißen Kirschen nur für dich','CrossiesBuch':'Zimt-Schoko-Crossies'}
MENGE={'ZimtschneckenOats':'2 Gläser','PizzaSchnecken':'12 Schnecken, Backblech','WinterWoelkchen':'30 Stück, Backblech','LebkuchenSkyr':'8 Stücke, Springform 20 cm',
       'YoguretteBowl':'1 Bowl, Glasform 15 × 10 cm','Champignons':'1 Portion','CranberrySchnitten':'16 Schnitten, Form 20 × 30 cm',
       'RaffaelloBowl':'1 Bowl, Glasform 15 × 10 cm','GyrosAuflauf':'4 Portionen, Auflaufform','Engelsaugen':'30 Stück, Backblech','GriessBowl':'1 Bowl','CrossiesBuch':'ca. 20 Stück'}
EMO={'ZimtschneckenOats':'🥰','PizzaSchnecken':'🍕','WinterWoelkchen':'☁️','LebkuchenSkyr':'🎄','YoguretteBowl':'🍓','Champignons':'😋',
     'CranberrySchnitten':'❤️','RaffaelloBowl':'🤍','GyrosAuflauf':'😋','Engelsaugen':'⭐','GriessBowl':'🍒','CrossiesBuch':'🍫'}
ORDER={'ZimtschneckenOats':[0,1,2,5,4,3,6],'PizzaSchnecken':[0,5,2,3,4,1,6],'Engelsaugen':[0,1,5,3,4,2,6],'LebkuchenSkyr':[0,2,5,4,3,7,1,6],
       'YoguretteBowl':[6,1,2,3,4,5,0,7],'CranberrySchnitten':[0,1,2,6,4,5,3,7],'RaffaelloBowl':[6,1,2,3,4,5,0,7],'GriessBowl':[0,1,2,3,4,5,7,6]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    import re
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit'): assert w not in txt.lower(), (r['key'],w)
        assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        assert 4<=len(r['tags'].split())<=5 and '#abnehmen' not in r['tags'], (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
