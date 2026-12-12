# -*- coding: utf-8 -*-
# G121 – So 13.12.2026 (3. Advent), Stunden-Raster (Kev 10.12., 10:54/10:57): 11 Rezepte + Buch-Rezept 20:00; Mehrwert 17:00 (MW20), YouTube-Hinweis 15:00 (Frosta, steht),
#   Reels 07/14/19, Short 19:00 (steht). Regeln: 2–3 Bowls „nur für dich“, 3 herzhafte, Top-Wiederholer frühestens nach 14 Tagen, Varianten der Treffer.
#   06:00 Toffifee-Bowl                     Bowl · Wiederholer (g104, zuletzt 27.11.)
#   08:00 Pizza Hawaii aus Skyr-Teig        herzhaft · Variante zum Treffer Pizza-Schnecken (Fr 46.355), Wiederholer (g98, 21.11.; im Okt. 191.000)
#   09:00 Omas Gewürzkuchen vom Blech       verlässlicher Treffer · Wiederholer (g102/g104, zuletzt 27.11.)
#   10:00 Brownie-Bowl                      Bowl · Wiederholer (g95/g101, zuletzt 24.11.)
#   11:00 Gedeckter Apfelkuchen wie bei Oma TEST 11:00 · neu (Klassiker)
#   12:00 Gefüllte Champignons              herzhaft · neu, Variante zum Treffer Champignons (Fr 26.714)
#   13:00 Gestürzter Ananaskuchen           USA-Test („Pineapple Upside-Down Cake“, Radar 3.12.) · neu
#   16:00 Mandarinen-Schmand-Kuchen         Wiederholer (g103, zuletzt 26.11.)
#   18:00 Cheeseburger-Auflauf              herzhaft · Wiederholer (g94/g100, zuletzt 23.11.)
#   21:00 Mutzen ohne Fritteuse             verlässlicher Treffer · Wiederholer (g96/g105, zuletzt 28.11.)
#   22:00 Maulwurfkuchen-Bowl               Bowl · Wiederholer (g97, zuletzt 19.11.)
# Buch-Rezept 20:00: Käsespätzle in leicht (wortgleich aus „Wohlfühlküche in leicht“, Lasagne & Aufläufe · 14; Werte fest).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G121'
def _rep(mod,key,hook,prompt,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n'): r.pop(x,None)
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
SCHALE=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
WEISS="A small rectangular white ceramic baking dish"+SCHALE
NEU=dict(
 ToffifeeBowl=_rep('g104','ToffifeeBowl','Ganz für dich allein:',
  WEISS+"filled with one moist baked golden hazelnut cake, the top covered with a glossy smooth layer of dark brown caramel, five whole hazelnuts pressed into the caramel each with a small dot of dark chocolate on top, a spoon has taken one scoop out of the front corner showing the moist golden crumb and the caramel layer from the side, a few whole hazelnuts and a small bowl of soft dates beside the dish, no cream, no glasses, no jars, no packaging, no logos.",
  tags='#toffifee #bowl #haselnuss #nurfürdich #fitmitkev', frage='Toffifee: Nuss zuerst oder alles auf einmal?'),
 PizzaHawaii=_rep('g98','PizzaHawaii','Wie vom Italiener:',
  "A round homemade thin crust pizza Hawaii on a light wooden pizza board"+HOLZ+"golden crispy edge, red tomato sauce, melted golden cheese, pink ham pieces and yellow pineapple chunks, sprinkled with dried oregano, one slice cut and pulled out slightly with stretchy melted cheese, a small bowl of pineapple chunks beside the board, no second pizza, no basil leaves, no olives.",
  tags='#pizzahawaii #pizza #skyrteig #rezept #fitmitkev', frage='Pizza Hawaii: Ananas auf Pizza, ja oder nein?'),
 Gewuerzkuchen=_rep('g102','Gewuerzkuchen','Duftet nach Advent:',
  "A rectangular German spice sheet cake (Gewürzkuchen) on a light wooden board"+HOLZ+"cut into neat squares, moist dark brown spiced sponge covered with a thin glossy dark chocolate glaze, two squares lying on a small white plate in front clearly showing the moist dark brown crumb from the side, two cinnamon sticks and a star anise beside the board, no nuts on top, no sprinkles, no icing sugar, no cream.",
  tags='#gewürzkuchen #blechkuchen #wiebeioma #backen #fitmitkev', frage='Gewürzkuchen: mit Schokoguss oder mit Zuckerguss?'),
 BrownieBowl=_rep('g95','BrownieBowl','Für den Sonntag:',
  WEISS+"filled with one baked fudgy chocolate brownie with a shiny crackly top and melted dark chocolate chunks, a spoon has taken one scoop out of the front corner showing the very moist fudgy dark chocolate inside from the side, a few squares of dark chocolate beside the dish, no cream, no ice cream, no nuts, no glasses, no jars, no packaging, no logos.",
  tags='#brownie #bowl #schokolade #nurfürdich #fitmitkev', frage='Brownie: warm aus der Form oder am nächsten Tag kalt?'),
 MandarinenSchmand=_rep('g103','MandarinenSchmand','Omas Blechkuchen, leicht:',
  "A rectangular German mandarin sour cream sheet cake (Mandarinen-Schmand-Kuchen) on a light wooden board"+HOLZ+"cut into neat squares, a golden sponge base, a thick smooth pale yellow baked sour cream custard layer with many glossy orange mandarin segments visible on top, two squares lying on a small white plate in front clearly showing the golden base, the mandarin segments and the creamy custard layer from the side, a small bowl of mandarin segments beside the board, no cream, no glaze, no sprinkles.",
  tags='#mandarinenkuchen #schmandkuchen #blechkuchen #backen #fitmitkev', frage='Mandarinen-Schmand-Kuchen: kennst du ihn noch von Omas Kaffeetafel?'),
 CheeseburgerAuflauf=_rep('g94','CheeseburgerAuflauf','Für die ganze Familie:',
  "A rectangular white baking dish"+SCHALE+"filled with a baked cheeseburger pasta casserole: short pasta in a red minced beef tomato sauce under a golden melted cheese crust, topped with sliced pickles and thin drizzles of a light burger sauce, a large spoon has taken one portion out of the front corner showing the pasta and minced beef sauce from the side, a small bowl of sliced pickles beside the dish, no burger buns, no fries, no lettuce.",
  tags='#cheeseburger #auflauf #rezept #einfacherezepte #fitmitkev', frage='Cheeseburger: mit Gurke oder ohne?'),
 Mutzen=_rep('g96','Mutzen','Wie von der Kirmes:',
  "Many small golden brown German Mutzen pastries (puffy irregular pillows) dusted with white powdered sugar piled on a round white plate"+PLATTE+"one in front broken open showing the fluffy pale yellow crumb inside, a small bowl of powdered sugar and two cinnamon sticks beside the plate, no paper bag, no chocolate, no jam, no doughnut holes with filling.",
  tags='#mutzen #kirmes #ohnefritteuse #backen #fitmitkev', frage='Mutzen oder Quarkbällchen: Was holst du dir auf der Kirmes?'),
 MaulwurfBowl=_rep('g97','MaulwurfBowl','Für den Abend:',
  WEISS+"filled with a moist dark chocolate sponge base, a layer of banana slices and a high dome of white cream on top completely covered with dark chocolate sponge crumbs like a molehill, a spoon has taken one scoop out of the front corner showing the dark sponge, the banana slices and the white cream from the side, one banana and a few squares of dark chocolate beside the dish, no glasses, no jars, no packaging, no logos.",
  tags='#maulwurfkuchen #bowl #schokolade #nurfürdich #fitmitkev', frage='Maulwurfkuchen: kennst du ihn noch vom Kindergeburtstag?'),
 # ---------------- NEU ----------------
 GedeckterApfel=dict(key='GedeckterApfel', suess=True, hook='Wie bei Oma:', titel=['GEDECKTER','APFELKUCHEN'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('150 g','Skyr','skyr','skyr',150), Z('80 g','Butter (weich)','butter','butter',80),
           Z('1 Stück','Ei','ei','ei',st=1), Z('140 g','Erythrit','erythrit','erythrit',140), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('1,2 kg','Säuerliche Äpfel','saeuerliche_aepfel','apfel',1050), Z('1 TL','Zimt','zimt','zimt',0)],
  ex=['3 EL Zitronensaft'], exnut=[],
  intro='Gedeckter Apfelkuchen wie bei Oma: ein mürber Teig aus Skyr und wenig Butter, darin ein dicker Berg Zimt-Äpfel, obendrauf der Teigdeckel mit Zitronenguss. 12 Stücke aus der Springform: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück vom Bäcker!',
  schritte=['Mehl, Skyr, Butter, Ei, 60 g Erythrit und Backpulver zu einem glatten Teig kneten. Zwei Drittel davon in eine Springform (26 cm) mit Backpapier drücken und dabei einen 3 cm hohen Rand formen.',
            'Die Äpfel schälen, in Spalten schneiden, mit 2 EL Zitronensaft, Zimt und 40 g Erythrit mischen und auf den Boden geben.',
            'Den restlichen Teig zwischen Backpapier rund ausrollen, als Deckel auf die Äpfel legen, am Rand andrücken und ein paarmal einstechen. Bei 180 °C Ober-/Unterhitze 50 Minuten goldbraun backen.',
            'Die restlichen 40 g Erythrit fein mahlen, mit 1 EL Zitronensaft glatt rühren, auf den noch warmen Kuchen streichen und auskühlen lassen.'],
  frage='Apfelkuchen: gedeckt, mit Streuseln oder mit Gitter?', tags='#apfelkuchen #gedeckterapfelkuchen #wiebeioma #backen #fitmitkev',
  prompt="A round German covered apple pie (gedeckter Apfelkuchen) on a white cake plate"+PLATTE+"a high golden shortcrust rim and a golden dough lid on top brushed with a thin white lemon glaze, one slice cut out and lying on a small white plate in front clearly showing a thick layer of soft cinnamon apple slices between the golden bottom crust and the golden lid from the side, two red apples and a cinnamon stick beside the plate, no lattice top, no crumble, no cream, no powdered sugar."),
 GefuellteChampignons=dict(key='GefuellteChampignons', suess=False, hook='Wie vom Weihnachtsmarkt:', titel=['GEFÜLLTE','CHAMPIGNONS'], portion='pro Portion', anzahl=4, vs=480,
  zutaten=[Z('800 g','Große Champignons (ca. 16 Stück)','champignons','champignons',800), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('100 g','Kochschinken','kochschinken','kochschinken',100), Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80),
           Z('1 Zehe','Knoblauch','knoblauch','knoblauch',4), Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',10), Z('1 TL','Öl','oel','oel',5)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Champignons wie vom Weihnachtsmarkt, nur gefüllt und aus dem Ofen: große Pilzköpfe mit einer Füllung aus Frischkäse, Schinken, Knoblauch und Schnittlauch, obendrauf goldener Käse. Ohne Fett aus der Pfanne: {k} kcal und {p} g Eiweiß pro Portion statt 480 für Champignons mit Knoblauchsoße am Stand!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Stiele aus den Champignons drehen und fein hacken, die Köpfe mit der Öffnung nach oben auf ein Blech mit Backpapier setzen und dünn mit Öl bepinseln.',
            'Kochschinken klein würfeln, Knoblauch pressen, Schnittlauch fein schneiden. Mit dem Frischkäse, den gehackten Stielen, Salz und Pfeffer verrühren.',
            'Die Füllung in die Pilzköpfe geben, mit dem Käse bestreuen und 18–20 Minuten goldbraun backen. Mit etwas Schnittlauch servieren.'],
  frage='Champignons: gefüllt aus dem Ofen oder in Knoblauchsoße?', tags='#champignons #gefülltechampignons #weihnachtsmarkt #rezept #fitmitkev',
  prompt="A round white dinner plate"+PLATTE+"with about twelve large baked white mushroom caps filled with a creamy white cream cheese filling with small pink ham cubes and green chives, topped with golden brown melted cheese, one mushroom in front cut in half showing the creamy filling inside the mushroom cap, a small bowl of chopped chives and a garlic bulb beside the plate, no sauce pool, no bread, no bacon."),
 AnanasGestuerzt=dict(key='AnanasGestuerzt', suess=True, hook='Kuchen von früher:', titel=['GESTÜRZTER','ANANASKUCHEN'], portion='pro Stück', anzahl=12, vs=320,
  zutaten=[Z('1 Dose','Ananasringe (340 g abgetropft)','ananas','ananas',340), Z('12 Stück','Sauerkirschen (Glas)','sauerkirschen','sauerkirschen_glas',40),
           Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('200 g','Skyr','skyr','skyr',200), Z('3 Stück','Eier','eier','ei',st=3),
           Z('110 g','Erythrit','erythrit','erythrit',110), Z('70 g','Butter','butter','butter',70), Z('1 Päckchen','Backpulver','backpulver','backpulver',0)],
  ex=['1 TL Vanilleextrakt','1 Prise Salz'], exnut=[],
  intro='Der gestürzte Ananaskuchen von früher: Ananasringe mit einer Kirsche in der Mitte liegen unten in einer Karamellschicht, darauf kommt ein saftiger Rührteig aus Skyr. Nach dem Backen wird er gestürzt, und die Ananas glänzt obendrauf. 12 Stücke: {k} kcal und {p} g Eiweiß pro Stück statt 320 für den Klassiker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. 30 g Butter schmelzen, mit 30 g Erythrit mischen und auf dem Boden einer Springform (26 cm) mit Backpapier verteilen.',
            'Die Ananasringe darauflegen und in jede Mitte eine Kirsche setzen.',
            'Die restliche Butter schmelzen und mit Eiern, Skyr, 80 g Erythrit, Vanille und Salz verrühren. Mehl und Backpulver unterheben und den Teig vorsichtig über die Ananas streichen.',
            '40–45 Minuten backen, 10 Minuten abkühlen lassen, den Rand lösen und den Kuchen auf eine Platte stürzen.'],
  frage='Gestürzter Ananaskuchen: Gab es den bei euch früher auch?', tags='#ananaskuchen #kuchenvonfrüher #wiebeioma #backen #fitmitkev',
  prompt="A round pineapple upside-down cake on a white cake plate"+PLATTE+"the top covered with glossy golden caramelized pineapple rings each with one dark red cherry in the center, golden caramel glaze running slightly down the sides, one slice cut out and lying on a small white plate in front clearly showing the pineapple ring on top and the moist golden yellow sponge from the side, a small bowl of pineapple chunks beside the plate, no cream, no powdered sugar, no nuts."),
 # ---------------- 20:00 BUCH-REZEPT (wortgleich aus „Wohlfühlküche in leicht“, Lasagne & Aufläufe · 14; Werte fest wie gedruckt) ----------------
 KaesespaetzleBuch=dict(key='KaesespaetzleBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['KÄSESPÄTZLE','IN LEICHT'], portion='pro Portion', anzahl=4, vs=850, fix=(405,28,None,None),
  zutaten=[Z('500 g','Spätzle (Kühlregal)','spaetzle','spaetzle',500), Z('2 Stück','Zwiebeln','zwiebeln','zwiebeln',st=2), Z('150 g','Reibekäse light','reibekaese_light','reibekaese',150),
           Z('150 g','Skyr','skyr','skyr',150), Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('150 g','Hüttenkäse','huettenkaese','huettenkaese',150),
           Z('1 EL','Öl','oel','oel',10), Z('2 EL','Schnittlauch','schnittlauch','schnittlauch',5)],
  ex=['Salz, Pfeffer, Muskat'], exnut=[],
  intro='', schritte=[], frage='Käsespätzle: mit Röstzwiebeln oder ohne?', tags='#käsespätzle #wohlfühlküche #hüttengaudi #rezeptbuch #fitmitkev',
  prompt="A rectangular white baking dish"+SCHALE+"filled with baked German cheese spaetzle (Käsespätzle) with a golden bubbling melted cheese crust, topped with a generous pile of crispy golden roasted onion rings and fresh green chives, a large spoon has lifted one portion out of the front corner showing the creamy cheesy spaetzle with long stretchy cheese strings, a small bowl of chives beside the dish, no bacon, no meat, no salad."),
)
# Anpassungen an Regeln
for _k in ('MandarinenSchmand','Gewuerzkuchen'):
    NEU[_k]['intro']=NEU[_k]['intro'].replace('Ohne Zucker und ohne Sahne, 12 Stücke','Ohne Sahne, 12 Stücke').replace(', ohne Butter und ohne Zucker im Teig',', ohne Butter im Teig')
for _z in NEU['CheeseburgerAuflauf']['zutaten']:
    _z['tile']={'hack':'rinderhack','tomaten':'passierte_tomaten','gurken':'gewuerzgurken'}.get(_z['tile'],_z['tile'])
NEU['BrownieBowl']['intro']=NEU['BrownieBowl']['intro'].replace('Glasform','Form')
for _k in ('ToffifeeBowl','BrownieBowl','MaulwurfBowl'):
    NEU[_k]['schritte']=[s.replace('Glasform','Auflaufform').replace('Glasschale','Auflaufform') for s in NEU[_k]['schritte']]
for _k,_r in NEU.items():
    _r.setdefault('kurz',['–','–','–'])
    if not _r['prompt'].endswith(P_END): _r['prompt']+=P_END
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)
R=list(ALLE.values())
PLURAL={'GefuellteChampignons','Mutzen','KaesespaetzleBuch'}
NAME={'ToffifeeBowl':'Toffifee-Bowl nur für dich','PizzaHawaii':'Pizza Hawaii aus Skyr-Teig','Gewuerzkuchen':'Omas Gewürzkuchen vom Blech',
      'BrownieBowl':'Brownie-Bowl nur für dich','GedeckterApfel':'Gedeckter Apfelkuchen wie bei Oma','GefuellteChampignons':'Gefüllte Champignons aus dem Ofen',
      'AnanasGestuerzt':'Gestürzter Ananaskuchen wie früher','MandarinenSchmand':'Mandarinen-Schmand-Kuchen vom Blech','CheeseburgerAuflauf':'Cheeseburger-Auflauf',
      'Mutzen':'Mutzen ohne Fritteuse','MaulwurfBowl':'Maulwurfkuchen-Bowl nur für dich','KaesespaetzleBuch':'Käsespätzle in leicht'}
MENGE={'ToffifeeBowl':'1 Bowl','PizzaHawaii':'2 Pizzen','Gewuerzkuchen':'16 Stücke, Backblech','BrownieBowl':'1 Bowl',
       'GedeckterApfel':'12 Stücke, Springform 26 cm','GefuellteChampignons':'4 Portionen','AnanasGestuerzt':'12 Stücke, Springform 26 cm',
       'MandarinenSchmand':'12 Stücke, Backblech','CheeseburgerAuflauf':'4 Portionen','Mutzen':'20 Stück','MaulwurfBowl':'1 Bowl','KaesespaetzleBuch':'4 Portionen'}
EMO={'ToffifeeBowl':'🤎','PizzaHawaii':'🍍','Gewuerzkuchen':'🎄','BrownieBowl':'🍫','GedeckterApfel':'🍎','GefuellteChampignons':'😋',
     'AnanasGestuerzt':'🍍','MandarinenSchmand':'🍊','CheeseburgerAuflauf':'🍔','Mutzen':'🎡','MaulwurfBowl':'🍌','KaesespaetzleBuch':'🧀'}
ORDER={'PizzaHawaii':[0,1,2,3,4,5,7,6],'Gewuerzkuchen':[0,1,2,3,6,5,4,7],'MandarinenSchmand':[0,1,2,3,6,4,5,7],
       'CheeseburgerAuflauf':[0,1,2,3,4,6,5],'MaulwurfBowl':[0,1,2,3,4,6,5,7]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    import re
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit','glasform','glasschale','im glas'): assert w not in txt.lower(), (r['key'],w)
        assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        assert 4<=len(r['tags'].split())<=5 and '#abnehmen' not in r['tags'], (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=40, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
            print('    ',r['intro'][:220])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
