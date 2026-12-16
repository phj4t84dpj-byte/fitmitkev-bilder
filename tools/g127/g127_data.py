# -*- coding: utf-8 -*-
# G127 – Do 17.12.2026, Hauptseite: 20 Beiträge im Raster 06:00–22:45 (18 Rezept-Boards + Buch + MW24).
# Kev 15.12., 20:46 „mach so wie du denkst, aber lass uns bei short form content bleiben“ → vier neue Rezepte aus der Mitbewerber-Analyse:
# TEST 11:10 Hähnchen-Tenders aus dem Airfryer, 11:55 Kartoffel-Bällchen aus dem Airfryer, USA-Platz 13:20 Bananenkuchen mit Zimt-Frischkäse,
# 16:10 Gebrannte Mandeln in leicht (Vergleich: fddb Durchschnitt, Tüte 125 g = 646 kcal). Buch 19:45 Crêpes mit Zimt (Weihnachtsbäckerei S. 34, wortgleich).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G127'
def _rep(mod,key,hook=None,prompt=None,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else m.R
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    if hook: r['hook']=hook
    r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n'): r.pop(x,None)
    return r
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BLECH=" seen from above at a 45 degree angle, the whole baking tray fully visible with empty table space left and right of it, "
PL=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
NEU=dict(
 DuploBowl=_rep('g107','DuploBowl'),
 Pide=_rep('g108','Pide'),
 ZimtstreuselSkyr=_rep('g110','ZimtstreuselSkyr'),
 StollenBowl=_rep('g110','StollenBowl'),
 Crinkles=_rep('g110','Crinkles'),
 ApfelPuddingStreusel=_rep('g110','ApfelPuddingStreusel'),
 BrownieKaesekuchen=_rep('g110','BrownieKaesekuchen'),
 Orangentaler=_rep('g110','Orangentaler'),
 ZimtsternBowl=_rep('g109','ZimtsternBowl'),
 SchokoOrange=_rep('g108','SchokoOrange'),
 Marzipan=_rep('g108','Marzipan'),
 Heidesand=_rep('g109','Heidesand'),
 ErdnussPlaetzchen=_rep('g110','ErdnussPlaetzchen'),
 Elisenlebkuchen=_rep('g95','Elisenlebkuchen'),
 # ---------------- NEU (Mitbewerber-Analyse 15.12.) ----------------
 Tenders=dict(key='Tenders', suess=False, hook='Knusprig ohne Fritteuse:', titel=['HÄHNCHEN-TENDERS','MIT KRÄUTER-DIP'], portion='pro Portion', anzahl=4, vs=780,
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600), Z('350 g','Skyr','skyr','skyr',350), Z('60 g','Cornflakes','cornflakes','cornflakes',60),
           Z('40 g','Semmelbrösel','semmelbroesel','semmelbroesel',40), Z('2 Stück','Eier','eier','ei',st=2), Z('2 TL','Paprikapulver','paprikapulver','paprikapulver',4),
           Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',20), Z('2 Zehen','Knoblauch','knoblauch','knoblauch',6)],
  ex=['1 TL Senf, Salz, Pfeffer','1 TL Öl für den Korb'], exnut=[(45,0,0,5)],
  intro='Chicken Tenders wie im Burger-Restaurant, nur aus dem Airfryer: zarte Hähnchenstreifen, über Nacht oder mindestens 30 Minuten in Skyr mariniert, mit einer knusprigen Panade aus Cornflakes und Semmelbröseln. Dazu ein frischer Kräuter-Dip aus Skyr, Schnittlauch und Knoblauch: {k} kcal und {p} g Eiweiß pro Portion statt 780 für eine Portion Tenders mit Dip im Restaurant!',
  schritte=['Die Hähnchenbrust in fingerdicke Streifen schneiden. Mit 150 g Skyr, 1 TL Paprikapulver, Salz und Pfeffer vermengen und mindestens 30 Minuten (gern über Nacht) im Kühlschrank ziehen lassen.',
            'Die Cornflakes in einem Gefrierbeutel fein zerdrücken und mit Semmelbröseln und dem restlichen Paprikapulver mischen. Die Eier in einem tiefen Teller verquirlen.',
            'Die Streifen erst durch das Ei ziehen, dann in der Panade wälzen und gut andrücken. Den Korb des Airfryers dünn mit Öl einpinseln, die Tenders nebeneinander hineinlegen und bei 200 °C 12–14 Minuten goldbraun backen, nach der Hälfte wenden.',
            'Für den Dip 200 g Skyr mit fein geschnittenem Schnittlauch, gepresstem Knoblauch, Senf, Salz und Pfeffer verrühren und zu den heißen Tenders servieren.'],
  frage='Tenders: mit Kräuter-Dip oder lieber mit Ketchup?', tags='#chickentenders #airfryer #hähnchen #rezept #fitmitkev',
  prompt="A white plate with crispy golden brown chicken tenders, long breaded chicken breast strips with a rough crunchy cornflake crust, stacked loosely,"+PL+"one tender in front broken in half showing tender juicy white chicken inside, a small round white ceramic bowl with thick white herb skyr dip with many fine green chives on the plate, no fries, no ketchup, no lemon, no salad, no air fryer, no paper."+P_END),
 KartoffelBaellchen=dict(key='KartoffelBaellchen', suess=False, hook='Knusprig ohne Fritteuse:', titel=['KARTOFFEL-','BÄLLCHEN'], portion='pro Portion', anzahl=4, vs=480,
  zutaten=[Z('800 g','Kartoffeln (mehlig)','kartoffeln','kartoffeln',800), Z('1 Stück','Ei','ei','ei',st=1), Z('40 g','Parmesan','parmesan','parmesan',40),
           Z('40 g','Speisestärke','speisestaerke','speisestaerke',40), Z('30 g','Semmelbrösel','semmelbroesel','semmelbroesel',30), Z('150 g','Skyr (Dip)','skyr','skyr',150),
           Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',20), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',2)],
  ex=['Salz, Pfeffer, 1 Prise Muskat','1 TL Öl'], exnut=[(45,0,0,5)],
  intro='Knusprige Kartoffel-Bällchen wie Kroketten, nur ohne Fritteuse: außen goldbraun und kross, innen weich wie Kartoffelpüree, mit Parmesan und Schnittlauch im Teig. Dazu ein schneller Skyr-Dip: {k} kcal und {p} g Eiweiß pro Portion statt 480 für eine Portion frittierte Kroketten!',
  schritte=['Die Kartoffeln schälen, in Salzwasser 20 Minuten weich kochen, abgießen, gut ausdampfen lassen und fein zerstampfen. Etwas abkühlen lassen.',
            'Ei, Parmesan, Speisestärke, die Hälfte des Schnittlauchs, Salz, Pfeffer und Muskat unterkneten. Mit feuchten Händen etwa 24 Bällchen formen und in den Semmelbröseln wälzen.',
            'Den Korb des Airfryers dünn mit Öl einpinseln, die Bällchen nebeneinander hineinlegen und bei 200 °C 15–18 Minuten goldbraun backen, nach der Hälfte schütteln. Mit Paprikapulver bestäuben.',
            'Skyr mit dem restlichen Schnittlauch, Salz und Pfeffer verrühren und als Dip dazu reichen.'],
  frage='Kartoffel-Bällchen: als Beilage oder als Snack zum Film?', tags='#kartoffeln #airfryer #snack #rezept #fitmitkev',
  prompt="A white plate piled with round crispy golden brown potato croquette balls, each about 4 cm, with a crunchy breadcrumb crust and a light dusting of red paprika powder,"+PL+"one ball in front broken in half showing a soft fluffy pale yellow mashed potato inside with tiny green chive flecks, a small round white ceramic bowl with thick white skyr dip topped with chives beside the balls on the plate, no fries, no ketchup, no lemon, no air fryer, no salad."+P_END),
 Bananenkuchen=dict(key='Bananenkuchen', suess=True, hook='Saftig wie im Café:', titel=['BANANENKUCHEN','MIT ZIMT-CREME'], portion='pro Stück', anzahl=15, vs=420,
  zutaten=[Z('4 Stück','Reife Bananen','banane','banane',st=4), Z('3 Stück','Eier','eier','ei',st=3), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200),
           Z('200 g','Skyr','skyr','skyr',200), Z('80 g','Erythrit (60 g Teig, 20 g Creme)','erythrit','erythrit',80), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('2 TL','Zimt','zimt','zimt',4), Z('30 ml','Neutrales Öl','oel','oel',30)],
  ex=['1 Päckchen Backpulver, 1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[],
  intro='Ein saftiger Bananenkuchen vom Blech, wie man ihn aus dem Café kennt: ein weicher Teig aus sehr reifen Bananen, obendrauf eine dicke Zimt-Frischkäse-Creme und ein Hauch Zimt. Mit Skyr im Teig und leichtem Frischkäse: {k} kcal und {p} g Eiweiß pro Stück statt 420 für ein Stück Bananenkuchen mit Frosting aus dem Café!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) mit Backpapier auslegen.',
            'Die Bananen mit einer Gabel fein zerdrücken. Eier, Skyr, Öl, 60 g Erythrit und Vanille unterrühren. Mehl, Backpulver, 1 TL Zimt und Salz kurz unterheben.',
            'Den Teig in die Form streichen und 25–30 Minuten backen (Stäbchenprobe). Ganz auskühlen lassen.',
            'Frischkäse mit dem restlichen Erythrit und ½ TL Zimt glatt rühren, auf den Kuchen streichen, mit dem restlichen Zimt bestäuben und in 15 Stücke schneiden.'],
  frage='Bananenkuchen: mit Zimt-Creme oder lieber mit Schokolade?', tags='#bananenkuchen #blechkuchen #zimt #backen #fitmitkev',
  prompt="A rectangular banana sheet cake in a white ceramic baking dish"+FORM+"a moist golden brown banana cake base covered with a thick smooth layer of white cinnamon cream cheese frosting, lightly dusted with ground cinnamon in a fine pattern, cut into neat squares, one square on a small white plate in front clearly showing the soft moist banana crumb and the thick white frosting from the side, a fork beside the plate, no whole bananas, no banana slices on top, no nuts, no chocolate, no glass."+P_END),
 GebrannteMandeln=dict(key='GebrannteMandeln', suess=True, hook='Wie vom Weihnachtsmarkt:', titel=['GEBRANNTE','MANDELN'], portion='pro Tüte', anzahl=4, vs=646,
  zutaten=[Z('280 g','Mandeln (ganz, mit Haut)','mandeln','mandeln',280), Z('100 g','Erythrit','erythrit','erythrit',100), Z('80 ml','Wasser','wasser','wasser',80),
           Z('2 TL','Zimt','zimt','zimt',4), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',5)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Gebrannte Mandeln wie vom Weihnachtsmarkt: außen eine knackige, glänzende Zimt-Kruste, innen die geröstete Mandel, und die ganze Küche duftet nach Weihnachtsmarkt. Mit Erythrit statt Zucker: {k} kcal pro Tüte statt 646 für eine Tüte (125 g) vom Weihnachtsmarkt!',
  schritte=['Wasser, Erythrit, Zimt, Vanille und Salz in einer großen beschichteten Pfanne aufkochen.',
            'Die Mandeln hineingeben und bei mittlerer bis hoher Hitze ständig rühren, bis das Wasser verdampft ist und die Masse trocken und krümelig wird (ca. 8 Minuten).',
            'Weiter rühren, bis die Kruste leicht schmilzt und die Mandeln glänzen (2–3 Minuten). Sofort auf ein Backpapier geben, mit zwei Gabeln auseinanderziehen und abkühlen lassen.',
            'In 4 kleine Tüten verteilen. Luftdicht verpackt bleiben sie etwa eine Woche knackig.'],
  frage='Gebrannte Mandeln: warm vom Stand oder lieber selbst gemacht?', tags='#gebranntemandeln #weihnachtsmarkt #mandeln #selbstgemacht #fitmitkev',
  prompt="A white plate piled with German candied burnt almonds, whole almonds with a crunchy irregular shiny caramel-brown cinnamon sugar crust,"+PL+"a small open cone-shaped bag made of plain white paper filled with more burnt almonds lying next to the plate, one almond in front broken in half showing the light roasted almond inside under the crust, no text on the paper, no logo, no packaging print, no sugar cubes, no cinnamon sticks, no glass."+P_END),
 CrepesBuch=dict(key='CrepesBuch', suess=True, hook='1 von 36 aus meinem Buch:', titel=['CRÊPES','MIT ZIMT'], portion='pro Crêpe', anzahl=8, vs=250, fix=(130,7,None,None),
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('300 ml','Milch (1,5 %)','milch','milch',300), Z('3 Stück','Eier','eier','ei',st=3),
           Z('100 g','Skyr','skyr','skyr',100), Z('50 g','Erythrit','erythrit','erythrit',50), Z('2 TL','Zimt','zimt','zimt',4),
           Z('10 g','Butter','butter','butter',10), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',5)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Hauchdünn und warm, mit Zimt und Erythrit statt Zucker. Mit Skyr im Teig.',
  schritte=['Mehl, Milch, Eier, Skyr, 30 g Erythrit, Vanille und eine Prise Salz zu einem dünnflüssigen Teig rühren. 20 Minuten ruhen lassen.',
            'Eine beschichtete Pfanne (24–26 cm) mit ganz wenig Butter erhitzen, eine kleine Kelle Teig hineingeben und durch Schwenken hauchdünn verteilen.',
            'Je 1–2 Minuten pro Seite backen, bis die Crêpes goldbraune Stellen haben.',
            '20 g gemahlenes Erythrit mit Zimt mischen, die warmen Crêpes damit bestreuen und zu Dreiecken falten.'],
  frage='Crêpes vom Weihnachtsmarkt: mit Zimt oder mit Nutella?', tags='#crepes #weihnachtsmarkt #zimt #rezeptbuch #fitmitkev',
  prompt="A white plate with four thin golden crêpes folded into triangles, slightly overlapping, with light golden brown spots, generously dusted with a mixture of fine white powdered sweetener and ground cinnamon,"+PL+"a fork beside the plate, no chocolate, no fruit, no whipped cream, no ice cream, no syrup, no paper."+P_END),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
for _k in ('StollenBowl','Crinkles','Bananenkuchen'):      # Aufteilung steht in den Schritten; Zutat kurz, damit die Zucker-Wahl greift
    for _z in ALLE[_k]['zutaten']:
        if _z['item']=='erythrit': _z['name']='Erythrit'
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
R=list(ALLE.values())
PLURAL=set()
NAME={k:v.get('name',k) for k,v in ALLE.items()}
NAME.update({'Tenders':'Knusprige Hähnchen-Tenders aus dem Airfryer mit Kräuter-Dip','KartoffelBaellchen':'Knusprige Kartoffel-Bällchen aus dem Airfryer',
             'Bananenkuchen':'Bananenkuchen vom Blech mit Zimt-Frischkäse-Creme','GebrannteMandeln':'Gebrannte Mandeln in leicht','CrepesBuch':'Crêpes mit Zimt',
             'DuploBowl':'Duplo-Bowl nur für dich','Pide':'Pide mit Hack und Ei','ZimtstreuselSkyr':'Skyr-Kuchen mit Zimt-Streuseln','StollenBowl':'Stollen-Bowl nur für dich',
             'Crinkles':'Schoko-Crinkles','ApfelPuddingStreusel':'Apfel-Pudding-Streuselkuchen vom Blech','BrownieKaesekuchen':'Brownie-Käsekuchen','Orangentaler':'Orangen-Schoko-Taler',
             'ZimtsternBowl':'Zimtstern-Bowl nur für dich','SchokoOrange':'Schoko-Orangen-Kuchen','Marzipan':'Marzipan-Skyr-Kuchen','Heidesand':'Heidesand mit brauner Butter',
             'ErdnussPlaetzchen':'Erdnuss-Plätzchen mit Schokotupfen','Elisenlebkuchen':'Elisenlebkuchen ohne Mehl'})
EMO={'Tenders':'🍗','KartoffelBaellchen':'🥔','Bananenkuchen':'🍌','GebrannteMandeln':'🌰','CrepesBuch':'🥞','DuploBowl':'🍫','Pide':'🥚','ZimtstreuselSkyr':'🤎',
     'StollenBowl':'🎄','Crinkles':'🍫','ApfelPuddingStreusel':'🍎','BrownieKaesekuchen':'😍','Orangentaler':'🍊','ZimtsternBowl':'⭐','SchokoOrange':'🍊',
     'Marzipan':'🎄','Heidesand':'🍪','ErdnussPlaetzchen':'🥜','Elisenlebkuchen':'🤎'}
ORDER={}
MENGE={'Tenders':'4 Portionen','KartoffelBaellchen':'4 Portionen, ca. 24 Bällchen','Bananenkuchen':'15 Stücke, Auflaufform 20 × 30 cm','GebrannteMandeln':'4 Tüten',
       'CrepesBuch':'8 Crêpes','DuploBowl':'1 Bowl, Auflaufform 15 × 10 cm','Pide':'4 Stück, Backblech','ZimtstreuselSkyr':'12 Stücke, Springform 26 cm',
       'StollenBowl':'1 Bowl, Auflaufform 15 × 10 cm','Crinkles':'ca. 24 Stück','ApfelPuddingStreusel':'20 Stücke, Backblech','BrownieKaesekuchen':'12 Stücke, Springform 26 cm',
       'Orangentaler':'ca. 30 Taler','ZimtsternBowl':'1 Bowl, Auflaufform 15 × 10 cm','SchokoOrange':'12 Stücke, Springform 24 cm','Marzipan':'12 Stücke, Springform 26 cm',
       'Heidesand':'ca. 40 Stück','ErdnussPlaetzchen':'24 Plätzchen','Elisenlebkuchen':'20 Stück'}
for _k,_r in ALLE.items():
    _r['name']=NAME[_k]
    if 'prompt' in _r: _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace('small glass','small white ceramic').replace(' glass ',' white ceramic ')
# --- Bowls: Keramikform statt Glas (Kev: kein Glas) ---
_BF="A small rectangular white ceramic baking dish about 15 by 10 cm with two small handles"+FORM
ALLE['DuploBowl']['prompt']=_BF+"inside a golden oat cake topped with glossy melted dark chocolate, small dollops of nut nougat cream and crumbled pieces of a hazelnut wafer, one spoonful scooped out showing a soft light inside, a plain metal teaspoon beside the dish, no wrapper, no logo, no glass."+P_END
ALLE['StollenBowl']['prompt']=_BF+"inside a golden baked Christmas stollen cake with raisins and chopped almonds, the top thickly dusted with fine white powdered sweetener, one spoonful scooped out showing a soft crumb with raisins and a small marzipan core, a plain metal teaspoon beside the dish, no glass, no whole stollen loaf."+P_END
ALLE['ZimtsternBowl']['prompt']=_BF+"inside a cinnamon almond oat cake covered with a smooth white meringue topping with lightly golden peaks, dusted with a little cinnamon, one spoonful scooped out showing the brown cinnamon cake under the white meringue, a plain metal teaspoon beside the dish, no glass, no cookies."+P_END
# --- Texte nach den Regeln (kein „ohne Zucker“, 4–5 Hashtags) ---
ALLE['BrownieKaesekuchen']['intro']=ALLE['BrownieKaesekuchen']['intro'].replace('ohne Butter und ohne Zucker','ohne Butter')
for _k,_t in dict(DuploBowl='#duplo #bowl #nurfürdich #fitmitkev', Pide='#pide #türkisch #herzhaft #rezept #fitmitkev', BrownieKaesekuchen='#brownie #käsekuchen #backen #fitmitkev',
    ZimtsternBowl='#zimtsterne #bowl #nurfürdich #fitmitkev', SchokoOrange='#schokokuchen #orange #weihnachtsbäckerei #fitmitkev',
    StollenBowl='#stollen #bowl #nurfürdich #fitmitkev').items():
    ALLE[_k]['tags']=_t
ALLE['Elisenlebkuchen']['prompt']="A round white plate with several round German Elisen gingerbread cookies (Elisenlebkuchen), each a thick domed round nut gingerbread about 7 cm wide on a thin white wafer base, the top coated with glossy dark chocolate,"+PL+"one cookie broken in half in front showing the moist light brown nutty inside, nothing beside the plate, no cinnamon sticks, no oranges, no almonds, no stars."+P_END
# ordnen.py 16.12. (Pfeil-/Spalten-Warnungen beseitigt)
import json as _json, os as _os
ORDER.update(_json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'order_best.json'))))
