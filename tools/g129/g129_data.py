# -*- coding: utf-8 -*-
# G129 – Sa 19.12.2026, Hauptseite: 19 neue Beiträge im 20er-Raster (12:35 ist mit dem Glühkirsch-Käsekuchen belegt; 16:50 = Mehrwert MW26 extra).
# 4 herzhafte Klassiker (07:40 Käse-Laugenstangen, 11:55 Jägerschnitzel-Auflauf, 15:25 Gebratene Nudeln mit Hack, 18:15 Party-Pizzabrötchen),
# 3 Bowls (06:00 Himbeer, 09:05 Pingui-Kokos, 17:35 Mandarine), 4 Plätzchen (Zimtsterne, Stollenkonfekt, Schoko-Wölkchen, Schneeflöckchen).
# TEST 11:10 Fürst-Pückler-Schnitten (Eis-Klassiker als Schnitte), 13:20 Brownie-Pudding aus dem Ofen. Varianten von Treffern (frühestens 10 Tage danach):
# Pingui-Kokos-Bowl (Pingui-Bowl 9.12.), Party-Pizzabrötchen (Protein-Pizzabrötchen 9.12.). Buch 19:45: Cremiger Hähnchen-Nudelauflauf
# (Wohlfühlküche in leicht, Lasagne & Aufläufe · 8, wortgleich). Wiederholer: letzter Lauf am oder vor dem 5.12. (tools/laeufe.py), neues Foto.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G129'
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
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BLECH=" seen from above at a 45 degree angle, the whole baking tray fully visible with empty table space left and right of it, "
PL=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
BRETT=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
_X2811='/home/claude/fitmitkev-bilder/tools/g106/extra2811.py'
_BF="A small rectangular white ceramic baking dish about 15 by 10 cm with two small handles"+FORM
NEU=dict(
 HimbeerBowl=_rep('g111','HimbeerBowl',prompt=_BF+"inside a creamy pale baked cheesecake with many bright red raspberries pressed into the top, a few slightly burst with pink juice, one spoonful scooped out at the front showing the creamy cheesecake and a thin golden biscuit base, a plain metal teaspoon beside the dish, no mint leaves, no powdered sugar, no glass."),
 MohnkuchenBlech=_rep('g108','MohnkuchenBlech'),
 Zimtsterne=_rep('g89','Zimtsterne',prompt="A white plate piled with homemade German cinnamon star cookies (Zimtsterne),"+PL+"brown six-pointed star-shaped cookies made of ground oats, each covered with a smooth white meringue icing glaze on top, three stars lying on the wooden table in front of the plate, one of them broken in half showing a light brown inside, two cinnamon sticks beside the plate, no almonds, no nuts, no powdered sugar, no glass."),
 SchwarzwaelderSkyr=_rep('g110','SchwarzwaelderSkyr'),
 HackNudeln=_rep('g100','HackNudeln',prompt="A black wok seen from above at a 45 degree angle, the whole wok fully visible with empty table space left and right of it, filled with Chinese stir-fried egg noodles mixed with plenty of browned crumbled minced beef, thin orange carrot strips, red bell pepper strips and pale green cabbage strips, glossy with soy sauce, sprinkled with green spring onion rings, one portion served in a white bowl in front with wooden chopsticks resting on it, no egg, no shrimp, no broccoli, no sesame seeds, no glass."),
 Schulkuchen=_rep('g112','Schulkuchen'),
 MandarinBowl=_rep('g111','MandarinBowl',prompt=_BF+"inside a creamy pale baked cheesecake, the top fully covered with shiny orange mandarin segments, one spoonful scooped out at the front showing the creamy cheesecake and a thin golden biscuit base, a plain metal teaspoon beside the dish, no mint leaves, no powdered sugar, no glass."),
 Spiegeleikuchen=_rep('g112','Spiegeleikuchen'),
 Stollenkonfekt=_rep('g112','Stollenkonfekt'),
 SchokoWoelkchen=_rep('g106','SchokoWoelkchen',datei=_X2811,hook='Ohne Butter, ohne Mehl:',prompt="A white plate piled high with many small round dark cocoa-brown soft chocolate cookies,"+PL+"each cookie a slightly domed mound with fine cracks, thickly dusted with white powdered sweetener so that the dark brown cracks show through, three whole cookies lying on the table in front of the plate, one of them broken in half showing a soft dark brown inside, nothing else beside the plate, no chocolate pieces, no nuts, no sieve, no glass."),
 Schneefloeckchen=_rep('g107','Schneefloeckchen'),
 # ---------------- NEU ----------------
 LaugenStangen=dict(key='LaugenStangen', suess=False, hook='Wie vom Bäcker:', titel=['KÄSE-LAUGENSTANGEN','AUS SKYR-TEIG'], portion='pro Stange', anzahl=6, vs=280,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('300 g','Skyr','skyr','skyr',300), Z('2 TL','Backpulver','backpulver','backpulver',0),
           Z('3 EL','Natron (für die Lauge)','natron','natron',0), Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80), Z('1 TL','Salz','salz','salz',0)],
  ex=['1 l Wasser für die Lauge'], exnut=[],
  intro='Käse-Laugenstangen wie vom Bäcker, aber ohne Hefe und ohne Gehzeit: Skyr-Teig, kurz in Natronlauge gebadet, mit Käse bestreut und goldbraun gebacken. Außen die typische Laugenkruste mit Käsehaube, innen weich: {k} kcal und {p} g Eiweiß pro Stange statt rund 280 für eine gleich große Käse-Laugenstange vom Bäcker!',
  schritte=['Mehl, Skyr, Backpulver und Salz zu einem glatten Teig kneten (bei Bedarf 1–2 EL Wasser dazu), in 6 Stücke teilen und zu etwa 15 cm langen Stangen rollen.',
            '1 Liter Wasser aufkochen und das Natron vorsichtig einrühren (schäumt kurz auf). Die Stangen einzeln 30 Sekunden darin baden und mit einer Schaumkelle auf ein Blech mit Backpapier heben.',
            'Jede Stange oben zwei- bis dreimal schräg einschneiden, mit dem Käse bestreuen und bei 200 °C Ober-/Unterhitze 18–20 Minuten goldbraun backen.'],
  frage='Laugenstange: mit Käse überbacken oder pur mit Butter?', tags='#laugenstange #laugengebäck #käse #backen #fitmitkev',
  prompt="Six elongated German pretzel sticks (Laugenstangen), each about 15 cm long, on a light wooden board"+BRETT+"each stick with a glossy golden chestnut-brown pretzel crust, warm bakery color, not dark, two or three diagonal slashes on top and a golden melted cheese crust baked on top, one stick cut in half in front showing the soft fluffy white crumb, no coarse salt crystals, no seeds, no butter, no ham, no dip, no glass."+P_END),
 PinguiKokosBowl=dict(key='PinguiKokosBowl', suess=True, hook='Nur für dich:', titel=['PINGUI-KOKOS-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=570,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('10 g','Backkakao','backkakao','kakao',10),
           Z('25 g','Erythrit','erythrit','erythrit',25), Z('200 g','Skyr','skyr','skyr',200), Z('10 g','Kokosraspel','kokosraspel','kokosraspel',10),
           Z('15 g','Zartbitterschokolade','zartbitterschokolade','schokolade',15), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['½ TL Backpulver'], exnut=[],
  intro='Pingui Kokos aus dem Kühlregal als Bowl nur für dich: unten ein saftiger Schoko-Biskuit, darauf eine dicke weiße Kokos-Milchcreme aus Skyr, obendrauf eine knackige Schokoschicht mit Kokosraspeln. Kalt am besten: {k} kcal und {p} g Eiweiß die ganze Bowl statt rund 570 für 4 Pingui Kokos!',
  schritte=['Ei, Mehl, Kakao, 15 g Erythrit, 50 g Skyr und Backpulver glatt rühren, in eine gefettete Auflaufform (15 × 10 cm) geben und bei 180 °C Ober-/Unterhitze 12 Minuten backen. Abkühlen lassen.',
            '150 g Skyr mit Vanille, 10 g Erythrit und 7 g Kokosraspeln glatt rühren und dick auf den Biskuit streichen.',
            'Die Schokolade schmelzen, dünn über die Creme streichen, mit den restlichen Kokosraspeln bestreuen und 30 Minuten kalt stellen, bis sie fest ist.'],
  frage='Pingui: klassisch oder mit Kokos?', tags='#pingui #kokos #bowl #nurfürdich #fitmitkev',
  prompt=_BF+"inside a dark chocolate sponge layer at the bottom, a thick smooth snow-white coconut milk cream layer in the middle and a thin glossy dark chocolate layer on top sprinkled with fine white desiccated coconut, one spoonful scooped out at the front corner showing the three layers from the side: dark sponge, thick white cream and the thin dark chocolate top, a plain metal teaspoon beside the dish, no coconut halves, no chocolate bars, no packaging, no glass."+P_END),
 FuerstPueckler=dict(key='FuerstPueckler', suess=True, hook='Wie das Eis von früher:', titel=['FÜRST-PÜCKLER-','SCHNITTEN'], portion='pro Schnitte', anzahl=12, vs=270,
  zutaten=[Z('3 Stück','Eier','eier','ei',st=3), Z('120 g','Erythrit','erythrit','erythrit',120), Z('60 g','Dinkelmehl','dinkelmehl','dinkelmehl',60),
           Z('750 g','Skyr','skyr','skyr',750), Z('8 Blatt','Gelatine','gelatine','gelatine',14), Z('20 g','Backkakao','backkakao','kakao',20),
           Z('150 g','Erdbeeren (TK)','erdbeeren','erdbeeren',150), Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Fürst Pückler wie das Eis von früher, nur als Schnitte: lockerer Biskuit, darauf drei Schichten in Schoko, Vanille und Erdbeere. Die Creme ist aus Skyr statt aus Sahne: {k} kcal und {p} g Eiweiß pro Schnitte statt rund 270 für die gleiche Schnitte mit Sahne und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Eier mit 60 g Erythrit und einer Prise Salz 5 Minuten dick schaumig schlagen, Mehl und Backpulver unterheben. In einer mit Backpapier ausgelegten Form (20 × 30 cm) 12–15 Minuten backen und auskühlen lassen.',
            'Die Gelatine 5 Minuten in kaltem Wasser einweichen, ausdrücken und bei kleiner Hitze auflösen. Erst 3 EL Skyr einrühren, dann zügig unter den restlichen Skyr mit 60 g Erythrit rühren. Die Creme auf 3 Schüsseln verteilen.',
            'Eine Portion mit dem Kakao verrühren, eine mit der Vanille und eine mit den aufgetauten, pürierten Erdbeeren.',
            'Erst die Schoko-Creme auf den Boden streichen und 10 Minuten kalt stellen, dann die Vanille-Creme, zum Schluss die Erdbeer-Creme. Mindestens 3 Stunden kalt stellen und in 12 Schnitten schneiden.'],
  frage='Fürst Pückler: Welche Sorte hast du früher zuerst gegessen – Schoko, Vanille oder Erdbeere?', tags='#fürstpückler #schnitten #kindheit #backen #fitmitkev',
  prompt="A white rectangular serving platter with six rectangular layered cake slices about 10 by 5 cm"+PL.replace('plate','platter')+"each slice clearly showing four even horizontal layers from the side: a thin golden sponge cake base at the bottom, then a chocolate brown cream layer, then a white vanilla cream layer and a pastel pink strawberry cream layer on top, smooth flat top, clean cut edges, one slice lying on a small white plate in front with a fork beside it, no whole strawberries, no chocolate pieces, no whipped cream, no ice cream scoops, no wafers, no glass."+P_END),
 JaegerAuflauf=dict(key='JaegerAuflauf', suess=False, hook='Jägerschnitzel aus der Form:', titel=['JÄGERSCHNITZEL-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=900,
  zutaten=[Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('600 g','Kartoffeln','kartoffeln','kartoffeln',600), Z('400 g','Champignons','champignons','champignons',400),
           Z('150 ml','Kochsahne (15 %)','kochsahne','kochsahne',150), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80),
           Z('1 EL','Tomatenmark','tomatenmark','tomatenmark',15), Z('½ Bund','Petersilie','petersilie','petersilie',10)],
  ex=['1 EL Öl', '200 ml Gemüsebrühe', 'Paprikapulver, Salz, Pfeffer'], exnut=[(90,0,0,10)],
  intro='Jägerschnitzel aus der Form: dünne Hähnchenschnitzel ohne Panade auf Kartoffelscheiben, darüber eine Champignon-Rahmsoße und eine Käsekruste aus dem Ofen. Alles aus einer Form: {k} kcal und {p} g Eiweiß pro Portion statt rund 900 für Jägerschnitzel mit Pommes!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln in dünne Scheiben schneiden, 8 Minuten vorkochen und in eine Auflaufform (20 × 30 cm) schichten.',
            'Die Hähnchenbrust in 8 dünne Schnitzel schneiden, salzen, pfeffern und im Öl von jeder Seite 1 Minute scharf anbraten. Auf die Kartoffeln legen.',
            'Die Zwiebel würfeln, die Champignons in Scheiben schneiden und beides in derselben Pfanne 5 Minuten braten. Das Tomatenmark kurz mitrösten, mit Brühe und Kochsahne ablöschen, mit Paprikapulver, Salz und Pfeffer würzen und 3 Minuten einkochen lassen.',
            'Die Soße über die Schnitzel gießen, den Käse darüberstreuen und 20–25 Minuten goldbraun überbacken. Mit gehackter Petersilie bestreuen.'],
  frage='Jägerschnitzel: Ist das für dich das Schnitzel mit Pilzsoße oder die Jagdwurst mit Nudeln und Tomatensoße?', tags='#jägerschnitzel #auflauf #champignons #familienessen #fitmitkev',
  prompt="A white ceramic rectangular baking dish"+FORM+"with a casserole of thin sliced potatoes and thin unbreaded chicken schnitzel pieces covered with a creamy light brown mushroom sauce with many sliced brown champignon mushrooms and a golden bubbly melted cheese crust, sprinkled with finely chopped green parsley, one portion already served on a white plate in front showing potato slices, chicken and mushroom sauce, a fork beside the plate, no fries, no spaetzle, no breadcrumbs, no lemon, no salad, no glass."+P_END),
 BrowniePudding=dict(key='BrowniePudding', suess=True, hook='Außen Brownie, innen Pudding:', titel=['BROWNIE-','PUDDING'], portion='pro Portion', anzahl=6, vs=650,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('120 g','Erythrit','erythrit','erythrit',120), Z('50 g','Backkakao','backkakao','kakao',50),
           Z('40 g','Dinkelmehl','dinkelmehl','dinkelmehl',40), Z('60 g','Butter','butter','butter',60), Z('250 g','Skyr','skyr','skyr',250),
           Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Brownie-Pudding aus dem Ofen: oben eine dünne Brownie-Kruste, darunter weich und cremig wie warmer Schokopudding. Er backt im Wasserbad und wird warm aus der Form gelöffelt. Bei mir mit Skyr und einem Viertel der Butter: {k} kcal und {p} g Eiweiß pro Portion statt rund 650 für das Original mit 225 g Butter und 400 g Zucker!',
  schritte=['Den Ofen auf 160 °C Ober-/Unterhitze vorheizen. Butter und Schokolade zusammen schmelzen und kurz abkühlen lassen.',
            'Die Eier mit dem Erythrit 5 Minuten dick und hell aufschlagen. Skyr, Vanille und eine Prise Salz unterrühren, dann Kakao und Mehl daraufsieben und unterheben. Zum Schluss die Schoko-Butter einrühren.',
            'Den Teig in eine gefettete Auflaufform (ca. 20 × 20 cm) füllen. Die Form in eine größere Form oder ein tiefes Blech stellen und so viel heißes Wasser angießen, dass sie halb im Wasser steht.',
            '35–40 Minuten backen: Oben bildet sich eine dünne Kruste, innen bleibt er weich wie Pudding. 10 Minuten stehen lassen und warm löffeln.'],
  frage='Brownie oder Schokopudding: Was davon ist für dich die größere Versuchung?', tags='#brownie #schokopudding #dessert #backen #fitmitkev',
  prompt="A white ceramic square baking dish about 20 by 20 cm"+FORM+"filled with a dark chocolate brownie pudding with a thin shiny crackly crust on top, one large spoonful scooped out at the front showing a soft gooey molten dark chocolate pudding center under the crust, a plain metal spoon with a scoop of the gooey chocolate pudding resting on a small white plate in front, no ice cream, no whipped cream, no berries, no nuts, no powdered sugar, no glass."+P_END),
 PartyPizzabroetchen=dict(key='PartyPizzabroetchen', suess=False, hook='Wie früher auf jeder Party:', titel=['PARTY-','PIZZABRÖTCHEN'], portion='pro Portion', anzahl=4, vs=700,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('250 g','Skyr','skyr','skyr',250), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('100 g','Kochschinken','kochschinken','kochschinken',100), Z('50 g','Salami','salami','salami',50),
           Z('1 Stück','Rote Paprika','rote_paprika','paprika_st',st=1), Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100)],
  ex=['1 TL Pizza-Kräuter, ½ TL Paprikapulver', '½ TL Salz'], exnut=[],
  intro='Party-Pizzabrötchen wie früher auf jeder Feier: Brötchenhälften mit einer cremigen Mischung aus Schinken, Salami, Paprika und Käse, heiß aus dem Ofen. Bei mir mit Skyr-Brötchen aus zwei Teig-Zutaten und Frischkäse statt Sahne und Schmand. 4 Hälften: {k} kcal und {p} g Eiweiß statt rund 700 nach dem Party-Rezept von früher!',
  schritte=['Mehl, Skyr, Backpulver und Salz zu einem glatten Teig kneten, in 8 Stücke teilen, zu Brötchen formen und auf ein Blech mit Backpapier setzen. Bei 200 °C Ober-/Unterhitze 15 Minuten backen und kurz abkühlen lassen.',
            'Schinken, Salami und Paprika klein würfeln und mit dem Frischkäse, der Hälfte vom Käse, den Pizza-Kräutern und dem Paprikapulver verrühren.',
            'Die Brötchen halbieren, die Mischung auf die Schnittflächen streichen und mit dem restlichen Käse bestreuen.',
            'Weitere 10–12 Minuten backen, bis der Käse goldbraun ist.'],
  frage='Party-Pizzabrötchen: Gab es die bei euch früher auch auf jeder Feier?', tags='#pizzabrötchen #partyrezepte #fingerfood #silvester #fitmitkev',
  prompt="A light wooden board"+BRETT+"with eight halved fluffy golden bread rolls, each half topped with a creamy pale mixture of finely diced pink ham, diced salami and small red bell pepper cubes under bubbling golden brown melted cheese with a few dried herbs, close-up of the two front halves clearly showing the fluffy white crumb at the cut edge and the creamy topping, no fresh basil leaves, no whole pizza, no tomato sauce, no mushrooms, no corn, no olives, no glass."+P_END),
 HaehnchenNudelauflaufBuch=dict(key='HaehnchenNudelauflaufBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['CREMIGER HÄHNCHEN-','NUDELAUFLAUF'], portion='pro Portion', anzahl=4, vs=780, fix=(470,49,None,None),
  zutaten=[Z('200 g','Nudeln (roh)','penne','nudeln',200), Z('400 g','Hähnchenbrust','haehnchenbrust','haehnchen',400), Z('300 g','Brokkoli (TK)','brokkoli','brokkoli',300),
           Z('250 g','Skyr','skyr','skyr',250), Z('150 ml','Milch (1,5 %)','milch','milch',150), Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100),
           Z('100 g','Reibekäse light','reibekaese_light','reibekaese',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1)],
  ex=['Salz, Pfeffer, Paprikapulver, Knoblauch'], exnut=[],
  intro='Nudeln, Hähnchen und Brokkoli in einer cremigen Soße aus Skyr, Milch und Frischkäse, mit Käse überbacken.',
  schritte=['Nudeln 2 Minuten kürzer als auf der Packung kochen, Brokkoli die letzten 3 Minuten mitkochen, abgießen.',
            'Hähnchen würfeln, mit Zwiebel anbraten, mit Salz, Pfeffer, Paprika und Knoblauch würzen.',
            'Skyr, Milch und Frischkäse verrühren und salzen, mit Nudeln, Brokkoli und Hähnchen mischen, in eine Auflaufform geben und Käse darüberstreuen.',
            'Bei 200 °C Ober-/Unterhitze 20 Minuten überbacken.'],
  frage='Nudelauflauf: mit Brokkoli oder lieber mit Erbsen?', tags='#nudelauflauf #hähnchen #auflauf #rezeptbuch #fitmitkev',
  prompt="A white ceramic rectangular baking dish"+FORM+"with a creamy pasta bake of penne pasta, tender chicken breast cubes and green broccoli florets in a creamy white sauce, covered with a golden bubbly melted cheese crust, one portion already served on a white plate in front showing penne, chicken and broccoli in creamy sauce, a fork beside the plate, no tomatoes, no ham, no peas, no herbs on top, no glass."+P_END),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
for _k in ('PinguiKokosBowl','FuerstPueckler','Zimtsterne','Schneefloeckchen'):      # Aufteilung steht in den Schritten; Zutat kurz, damit die Zucker-Wahl greift
    for _z in ALLE[_k]['zutaten']:
        if _z['item']=='erythrit': _z['name']='Erythrit'
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
# Name, Menge und Emoji der Wiederholer aus den Beitragsdaten des letzten Laufs (tools/<serie>/<serie>_posts.json)
import json as _j, re as _re
def _alt(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_posts.json'
    if not os.path.exists(f): return {}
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
PLURAL={'Zimtsterne','HackNudeln','SchokoWoelkchen','Schneefloeckchen','LaugenStangen','FuerstPueckler','PartyPizzabroetchen'}   # Board-Zeile „haben … nur“ statt „hat … nur“
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
NAME.update({'Zimtsterne':'Zimtsterne aus Haferflocken','HackNudeln':'Gebratene Nudeln mit Hack','Schneefloeckchen':'Schneeflöckchen','LaugenStangen':'Käse-Laugenstangen aus Skyr-Teig','PinguiKokosBowl':'Pingui-Kokos-Bowl nur für dich','FuerstPueckler':'Fürst-Pückler-Schnitten',
             'JaegerAuflauf':'Jägerschnitzel-Auflauf','BrowniePudding':'Brownie-Pudding aus dem Ofen','PartyPizzabroetchen':'Party-Pizzabrötchen wie früher','HaehnchenNudelauflaufBuch':'Cremiger Hähnchen-Nudelauflauf'})
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
EMO.update({'Zimtsterne':'⭐','HackNudeln':'🍜','Schneefloeckchen':'❄️','LaugenStangen':'🥨','PinguiKokosBowl':'🥥','FuerstPueckler':'🍨','JaegerAuflauf':'🍄','BrowniePudding':'🍫','PartyPizzabroetchen':'🎉','HaehnchenNudelauflaufBuch':'🧀'})
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '') for k,v in ALLE.items()}
MENGE.update({'Zimtsterne':'30 Stück','HackNudeln':'4 Portionen','Schneefloeckchen':'40 Stück','LaugenStangen':'6 Stangen','PinguiKokosBowl':'1 Bowl, Auflaufform 15 × 10 cm','FuerstPueckler':'12 Schnitten, Form 20 × 30 cm','JaegerAuflauf':'4 Portionen, Auflaufform 20 × 30 cm',
              'BrowniePudding':'6 Portionen, Auflaufform 20 × 20 cm','PartyPizzabroetchen':'16 Hälften = 4 Portionen','HaehnchenNudelauflaufBuch':'4 Portionen, Auflaufform 20 × 30 cm',
              'HimbeerBowl':'1 Bowl, Auflaufform 15 × 10 cm','MandarinBowl':'1 Bowl, Auflaufform 15 × 10 cm'})
ORDER={}
for _k,_r in ALLE.items():
    _r['name']=NAME[_k]
    if 'prompt' in _r: _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace('small glass','small white ceramic').replace(' glass ',' white ceramic ')
# --- Texte nach den Regeln (4–5 Hashtags, kein „ohne Zucker“) ---
ALLE['SchwarzwaelderSkyr']['intro']=ALLE['SchwarzwaelderSkyr']['intro'].replace('12 Stücke ohne Zucker: ','12 Stücke: ')
assert 'ohne Zucker' not in ALLE['SchwarzwaelderSkyr']['intro']
ALLE['HackNudeln']['intro']='Gebratene Nudeln wie vom Asia-Imbiss, nur mit Hack: Mie-Nudeln, krümelig gebratenes Rinderhack, Karotten, Paprika und Weißkohl, dazu Sojasauce und Knoblauch. Alles aus einer Pfanne und in 20 Minuten fertig: {k} kcal und {p} g Eiweiß pro Portion statt 850 für die Box vom Imbiss!'
_s=ALLE['Schneefloeckchen']['schritte']
assert _s[0].startswith('Butter mit Erythrit und Vanille') and _s[2].endswith('mit Erythrit bestäuben.')
_s[0]=_s[0].replace('Butter mit Erythrit und Vanille','Butter mit dem fein gemahlenen Erythrit und Vanille'); _s[2]=_s[2].replace('mit Erythrit bestäuben.','mit 20 g fein gemahlenem Erythrit bestäuben.')
for _k,_t in dict(SchwarzwaelderSkyr='#schwarzwälderkirsch #skyrkuchen #kirschen #backen #fitmitkev', Zimtsterne='#zimtsterne #plätzchen #weihnachtsbäckerei #haferflocken #fitmitkev').items():
    ALLE[_k]['tags']=_t
import json as _json, os as _os
_ob=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'order_best.json')
if _os.path.exists(_ob): ORDER.update({k:v for k,v in _json.load(open(_ob)).items() if v})
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika') if w in t]
        print(f"{k:26s} {str(m):22s} vs={r['vs']} {r['portion']:15s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
