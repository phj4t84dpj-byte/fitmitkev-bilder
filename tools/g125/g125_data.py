# -*- coding: utf-8 -*-
# G125 – Di 15.12.2026, Hauptseite: 20 Bildbeiträge im gleichmäßigen Raster 06:00–22:45 (Kev 14.12. „Alle gleichmäßig neu“, ab Di weiter so).
# 06:00 Snickers-Bowl (Mo-Fehler, Kev „Auf einen anderen Tag“) wird nur verschoben. Hier 17 neue Boards:
# Wiederholer (letzter Lauf ≤ 1.12., neues Foto), Top-Einnahmen (Skyr-Kuchen mit Spekulatius, Rotweinkuchen), Variante zum Treffer Pizza Hawaii (Salami-Pizza),
# TEST 11:10 Ameisenkuchen (neu, Vorrat), USA-TEST 13:20 Tres-Leches-Kuchen mit Zimt (TikTok/Fox News „Eggnog Tres Leches“, Dez.), Buch 19:45 Hackfleisch-Schnecken (Festtagsküche S. 39).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G125'
def _rep(mod,key,hook,prompt=None,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    r['hook']=hook; r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n'): r.pop(x,None)
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BLECH=" seen from above at a 45 degree angle, the whole baking tray fully visible with empty table space left and right of it, "
BOWLFORM="A small rectangular white ceramic baking dish about 15 by 10 cm"+FORM
NEU=dict(
 Laugenbroetchen=_rep('g95','Laugenbroetchen','Frisch vom Bäcker:',
  "Six shiny dark brown German pretzel rolls (Laugenbrötchen) with a cross cut on top and coarse pretzel salt, on a light wooden board"+HOLZ+"one roll cut open showing the soft white inside, no butter, no other food, no jars.",
  tags='#laugenbrötchen #brötchen #frühstück #rezept #fitmitkev'),
 SpekOats=_rep('g87','SpekOats','Über Nacht fertig:',
  BOWLFORM+"inside creamy overnight oats with a light beige speculoos color, topped with coarsely grated fresh apple and crumbled thin flat rectangular speculoos cookies with relief and a light dusting of cinnamon, one spoonful scooped out showing the creamy oats, a plain metal teaspoon beside the dish, two whole speculoos cookies on the table, no glasses, no jars.",
  tags='#overnightoats #spekulatius #frühstück #nurfürdich #fitmitkev'),
 SpekSkyr=_rep('g93','SpekSkyr','Mein Lieblingskuchen:',
  "A round speculoos skyr cheesecake on a white cake stand seen from the front at a 30 degree angle, the whole cake stand fully visible with empty table space left and right of it, a thin brown speculoos crumb base, a thick creamy white skyr filling, the smooth golden baked top lightly dusted with cinnamon, one slice cut and placed on a small white plate in front showing the thin brown speculoos crumb base and the creamy pale filling with fine cinnamon specks, two thin flat rectangular speculoos cookies with relief on the table, a fork beside the plate, no cream rosettes.",
  tags='#spekulatius #skyrkuchen #käsekuchen #backen #fitmitkev'),
 KalterHundBowl=_rep('g97','KalterHundBowl','Nur für dich:',
  BOWLFORM+"inside alternating layers of rectangular butter biscuits and glossy dark chocolate cream, like a German Kalter Hund, the top covered with a smooth dark chocolate layer, one corner scooped out showing the biscuit and chocolate layers, a plain metal teaspoon beside the dish, two butter biscuits on the table, no glasses, no jars.",
  tags='#kalterhund #bowl #schokolade #nurfürdich #fitmitkev'),
 SalamiPizza=_rep('g95','SalamiPizza','Knusprig aus dem Ofen:',
  "A round homemade salami pizza on a light wooden board"+HOLZ+"a golden crispy skyr dough crust, tomato sauce, melted grated cheese with golden spots, round salami slices and thin red bell pepper strips, cut into eight slices with one slice slightly pulled out showing the melted cheese, no other food, no bottles, no pizza box.",
  tags='#pizza #salami #pizzateig #rezept #fitmitkev'),
 Rotweinkuchen=_rep('g92','Rotweinkuchen','Saftig wie bei Oma:',
  "A dark brown German red wine loaf cake (Rotweinkuchen) baked in a loaf pan shape on a light wooden board seen from the front at a 30 degree angle, the whole board fully visible with empty table space left and right of it, lightly dusted with powdered sweetener, small dark chocolate pieces visible in the crumb, one slice cut and placed on a small white plate in front showing the moist dark crumb with chocolate pieces, a fork beside the plate, no wine glass, no bottle, no cream.",
  tags='#rotweinkuchen #rührkuchen #omasrezepte #backen #fitmitkev'),
 JapanKaesekuchen=_rep('g103','JapanKaesekuchen','Wackelt wie eine Wolke:',
  "A tall round fluffy Japanese cotton cheesecake with a smooth golden brown top on a white plate"+PLATTE+"light powdered sweetener dusted on top, one slice cut and lying in front showing the very airy pale yellow jiggly inside, a fork beside the plate, no fruit, no sauce.",
  tags='#japanischerkäsekuchen #käsekuchen #fluffig #backen #fitmitkev'),
 Doener=_rep('g94','Doener','Wie vom Imbiss:',
  "Two halves of a homemade German doner kebab sandwich on a white plate"+PLATTE+"a fluffy golden skyr flatbread pocket filled with thin slices of seasoned grilled chicken, shredded iceberg lettuce, tomato slices, cucumber slices, red onion rings and white garlic skyr sauce, no paper wrap, no fries, no drinks, no packaging.",
  tags='#döner #imbiss #fladenbrot #rezept #fitmitkev'),
 Zimtschnecken=_rep('g89','Zimtschnecken','Ohne Hefe, ohne Warten:',
  "Twelve golden cinnamon rolls baked close together in a rectangular white ceramic baking dish"+FORM+"dark brown cinnamon swirls visible, thin zigzag lines of white cream cheese glaze on top, one roll lifted out and placed on a small white plate in front showing the soft swirl, no cinnamon sticks, no glasses.",
  tags='#zimtschnecken #ohnehefe #zimt #backen #fitmitkev'),
 BratapfelSkyrKuchen=_rep('g103','BratapfelSkyrKuchen','Duftet nach Bratapfel:',
  "A round baked apple skyr cheesecake on a white cake stand seen from the front at a 30 degree angle, the whole cake stand fully visible with empty table space left and right of it, a very thin golden biscuit crumb base, a creamy pale skyr filling studded with small soft apple cubes, cinnamon specks and a few raisins, the top covered with golden toasted sliced almonds, one slice cut and placed on a small white plate in front showing the apple cubes inside the creamy filling, a fork beside the plate, no apple slices on top, no cream, no glasses.",
  tags='#bratapfel #skyrkuchen #käsekuchen #backen #fitmitkev'),
 ChiliKartoffeln=_rep('g104','ChiliKartoffeln','Mit Käse überbacken:',
  "Four halved oven-baked potatoes on a white oval plate"+PLATTE+"each topped with spicy minced beef chili with red kidney beans and corn, melted golden cheese and a small dollop of white skyr dip and thin green spring onion rings, no tortilla chips, no bottles, no glasses.",
  tags='#chilicheese #ofenkartoffeln #herzhaft #rezept #fitmitkev'),
 ApfelkuchenBlech=_rep('g105','ApfelkuchenBlech','Wie bei Oma vom Blech:',
  "A rectangular German sunken apple sheet cake (versunkener Apfelkuchen) on a baking tray"+BLECH+"a golden sponge with rows of halved apples with fine cuts on top sunk into the cake, lightly dusted with powdered sweetener, cut into squares, one square on a small white plate in front showing the apple and the sponge, no cream, no streusel.",
  tags='#apfelkuchen #blechkuchen #omasrezepte #backen #fitmitkev'),
 Amerikaner=_rep('g105','Amerikaner','Wie vom Bäcker:',
  "Six round German Amerikaner pastries on a light wooden board"+HOLZ+"flat side up, each glazed half with white icing and half with dark chocolate glaze, one Amerikaner broken in half in front showing the soft fluffy inside, no other food, no paper bags.",
  tags='#amerikaner #bäcker #kindheit #backen #fitmitkev'),
 SchokoKaesekuchen=_rep('g89','SchokoKaesekuchen','Für Schokofans:',
  "A round chocolate cheesecake with a dark cookie crumb base on a white cake stand seen from the front at a 30 degree angle, the whole cake stand fully visible with empty table space left and right of it, a thick smooth chocolate cheesecake filling, the baked top sprinkled with small dark chocolate drops, one slice cut and placed on a small white plate in front showing the dark base and creamy filling, a fork beside the plate, no cream, no fruit.",
  tags='#schokokäsekuchen #käsekuchen #schokolade #backen #fitmitkev'),
 Kaiserschmarrn=_rep('g88','Kaiserschmarrn','Wie auf der Hütte:',
  "Fluffy golden torn Kaiserschmarrn pancake pieces with a few raisins in a rectangular white ceramic baking dish"+FORM+"lightly dusted with powdered sweetener, a small white bowl of light apple sauce beside the pan, a fork, no plums, no cream, no syrup.",
  tags='#kaiserschmarrn #österreich #süßeshauptgericht #rezept #fitmitkev'),
 # ---------------- NEU ----------------
 Ameisenkuchen=dict(key='Ameisenkuchen', suess=True, hook='Wie beim Kindergeburtstag:', titel=['AMEISENKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=300,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('4 Stück','Eier','eier','ei',st=4), Z('150 g','Erythrit','erythrit','erythrit',150),
           Z('250 g','Skyr','skyr','skyr',250), Z('150 ml','Milch (1,5 %)','milch','milch',150), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100)],
  ex=['60 ml neutrales Öl, 1 Päckchen Backpulver'], exnut=[(540,0,0,60)],
  intro='Ameisenkuchen wie beim Kindergeburtstag: ein lockerer, heller Rührkuchen vom Blech, durch und durch voller kleiner Schokoraspeln, obendrauf ein dünner Schokoguss mit noch mehr „Ameisen“. Mit Skyr im Teig und Öl statt Butter: {k} kcal und {p} g Eiweiß pro Stück statt 300 für ein Stück Ameisenkuchen mit Butter und Kuvertüre!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen. 70 g Schokolade fein raspeln.',
            'Die Eier mit dem Erythrit 3 Minuten schaumig schlagen. Skyr, Milch und Öl unterrühren, Mehl und Backpulver unterheben und zwei Drittel der Schokoraspeln unterrühren.',
            'Den Teig auf dem Blech verstreichen und 20–25 Minuten backen (Stäbchenprobe). Auskühlen lassen.',
            'Die restlichen 30 g Schokolade schmelzen, dünn über den Kuchen streichen, sofort mit den übrigen Raspeln bestreuen und in 20 Stücke schneiden.'],
  frage='Ameisenkuchen: Kennst du ihn noch vom Kindergeburtstag?', tags='#ameisenkuchen #blechkuchen #kindergeburtstag #backen #fitmitkev',
  prompt="A rectangular German Ameisenkuchen sheet cake on a baking tray"+BLECH+"a light golden fluffy sponge full of tiny dark chocolate shavings that look like little ants throughout the crumb, the top covered with a thin glossy dark chocolate glaze sprinkled with fine dark chocolate shavings, cut into neat squares, one square on a small white plate in front showing the speckled light crumb, no colorful sprinkles, no cream, no candles."+P_END),
 TresLeches=dict(key='TresLeches', suess=True, hook='Saftig wie nie:', titel=['TRES-LECHES-','KUCHEN MIT ZIMT'], portion='pro Stück', anzahl=12, vs=380,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('120 g','Erythrit','erythrit','erythrit',120), Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150),
           Z('400 ml','Milch (1,5 %)','milch','milch',400), Z('100 ml','Kochsahne (15 %)','kochsahne','kochsahne',100), Z('300 g','Skyr','skyr','skyr',300),
           Z('2 TL','Zimt','zimt','zimt',4)],
  ex=['1 TL Backpulver, 1 TL Vanilleextrakt'], exnut=[],
  intro='Tres Leches heißt „drei Milch“: ein luftiger Biskuit, der mit einer Mischung aus Milch, Kochsahne und Vanille getränkt wird und dadurch unglaublich saftig ist. Obendrauf eine Skyr-Creme mit Zimt. Bei mir ohne gezuckerte Kondensmilch und Sahnehaube: {k} kcal und {p} g Eiweiß pro Stück statt 380 für die klassische Variante!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) mit Backpapier auslegen.',
            'Die Eier mit 90 g Erythrit 5 Minuten hell und dick aufschlagen. Mehl und Backpulver vorsichtig unterheben, in die Form füllen und 20–25 Minuten goldbraun backen.',
            'Milch, Kochsahne, Vanille, 1 TL Zimt und 15 g Erythrit verrühren. Den warmen Kuchen mit einer Gabel rundherum einstechen, die Milch langsam darübergießen und abgedeckt mindestens 3 Stunden (am besten über Nacht) kalt stellen.',
            'Skyr mit 15 g Erythrit glatt rühren, auf den Kuchen streichen, mit dem restlichen Zimt bestäuben und in 12 Stücke schneiden.'],
  frage='Tres Leches: schon mal probiert oder ganz neu für dich?', tags='#tresleches #kuchen #zimt #backen #fitmitkev',
  prompt="A rectangular white ceramic baking dish with a German style Tres Leches cake"+FORM+"a light golden sponge visibly soaked with milk, topped with a smooth white skyr cream layer dusted with cinnamon in a fine pattern, cut into squares, one square on a small white plate in front showing the very moist milk-soaked sponge and a little milk pooling on the plate, a fork beside the plate, no strawberries, no whipped cream rosettes, no glasses."+P_END),
 HackSchneckenBuch=dict(key='HackSchneckenBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['HACKFLEISCH-','SCHNECKEN'], portion='pro Schnecke', anzahl=12, vs=300, fix=(160,13,None,None),
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('300 g','Skyr','skyr','skyr',300), Z('300 g','Rinderhack (5 % Fett)','rinderhack','hack',300),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('150 g','Passierte Tomaten','passierte_tomaten','tomaten',150), Z('1 Stück','Rote Paprika','rote_paprika','paprika_st',st=1),
           Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',2)],
  ex=['2 TL Backpulver','Salz, Pfeffer','1 TL Salz'], exnut=[],
  intro='Herzhafte Schnecken mit Hackfleisch, Paprika und Käse. Lassen sich gut vorbereiten und einfrieren.',
  schritte=['Hack mit der gewürfelten Zwiebel krümelig anbraten, passierte Tomaten dazugeben, mit Paprikapulver, Salz und Pfeffer würzen und 5 Minuten einköcheln lassen. Abkühlen lassen.',
            'Mehl, Skyr, Backpulver und 1 TL Salz zu einem glatten Teig kneten. Ist er zu klebrig, etwas Mehl dazugeben.',
            'Teig zu einem Rechteck (40 × 30 cm) ausrollen. Hackfüllung darauf verstreichen, Paprika fein würfeln und mit dem Käse darüberstreuen.',
            'Von der langen Seite aufrollen, in 12 Scheiben schneiden und auf ein Blech mit Backpapier legen.',
            'Bei 200 °C Ober-/Unterhitze 20 Minuten goldbraun backen.'],
  frage='Hackfleisch-Schnecken: fürs Buffet oder als Abendessen?', tags='#hackfleisch #schnecken #partyfood #rezeptbuch #fitmitkev',
  prompt="Twelve golden savory pinwheel rolls (Hackfleisch-Schnecken) made from a light skyr dough filled with a red tomato minced beef filling, small red bell pepper cubes and melted golden cheese, on a baking tray lined with baking paper"+BLECH+"two pinwheels on a small white plate in front showing the spiral of dough and filling, no dips, no bottles, no salad."+P_END),
)

# Korrekturen an den Wiederholern (Kev-Regeln: kein Glas, nie „ohne Zucker“ / „kein Zucker“)
NEU['SpekOats'].update(portion='pro Portion', intro=NEU['SpekOats']['intro'].replace(' Kein Zucker, in 5 Minuten vorbereitet:',' In 5 Minuten vorbereitet:').replace('pro Glas','pro Portion'),
  schritte=[x.replace('auf 2 Gläser verteilen','auf 2 Schälchen verteilen') for x in NEU['SpekOats']['schritte']])
NEU['BratapfelSkyrKuchen']['intro']=NEU['BratapfelSkyrKuchen']['intro'].replace(' Kein Zucker, 12 Stücke:',' 12 Stücke:')
for z in NEU['BratapfelSkyrKuchen']['zutaten']:
    if z['tile']=='puddingpulver': z['tile']='vanillepudding_pulver'
NEU['SpekSkyr']['frage']='Skyr-Kuchen mit Spekulatius: Hast du ihn schon nachgebacken?'
NEU['KalterHundBowl']['frage']='Kalter Hund: mit Butterkeksen oder mit Spekulatius?'
NEU['Kaiserschmarrn']['intro']=NEU['Kaiserschmarrn']['intro'].replace('ohne Zuckerbombe','mit wenig Fett')
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
R=list(ALLE.values())
PLURAL=set()
NAME={'Laugenbroetchen':'Laugenbrötchen aus Skyr-Teig','SpekOats':'Spekulatius-Overnight-Oats','SpekSkyr':'Skyr-Kuchen mit Spekulatius','KalterHundBowl':'Kalter-Hund-Bowl nur für dich',
      'SalamiPizza':'Salami-Pizza aus Skyr-Teig','Rotweinkuchen':'Rotweinkuchen in leicht','JapanKaesekuchen':'Japanischer Käsekuchen mit Skyr','Doener':'Döner im Skyr-Fladenbrot',
      'Zimtschnecken':'Zimtschnecken ohne Hefe','BratapfelSkyrKuchen':'Bratapfel-Skyr-Kuchen','ChiliKartoffeln':'Chili-Cheese-Kartoffeln vom Blech',
      'ApfelkuchenBlech':'Versunkener Apfelkuchen vom Blech','Amerikaner':'Amerikaner ohne Butter','SchokoKaesekuchen':'Schoko-Käsekuchen mit Keksboden',
      'Kaiserschmarrn':'Kaiserschmarrn aus dem Ofen','Ameisenkuchen':'Ameisenkuchen vom Blech','TresLeches':'Tres-Leches-Kuchen mit Zimt',
      'HackSchneckenBuch':'Hackfleisch-Schnecken aus Skyr-Teig'}
EMO={'Laugenbroetchen':'🥨','SpekOats':'🍪','SpekSkyr':'😍','KalterHundBowl':'🍫','SalamiPizza':'🍕','Rotweinkuchen':'🍷','JapanKaesekuchen':'☁️','Doener':'🥙',
     'Zimtschnecken':'🤎','BratapfelSkyrKuchen':'🍎','ChiliKartoffeln':'🌶️','ApfelkuchenBlech':'🍏','Amerikaner':'🍪','SchokoKaesekuchen':'🍫','Kaiserschmarrn':'🥞',
     'Ameisenkuchen':'🐜','TresLeches':'🥛','HackSchneckenBuch':'🎄'}
ORDER={"SpekOats": [4, 1, 5, 2, 0, 3, 7, 6], "SpekSkyr": [3, 5, 4, 0, 2, 1], "JapanKaesekuchen": [2, 3, 1, 4, 5, 0, 6], "BratapfelSkyrKuchen": [4, 1, 5, 2, 0, 3, 7, 6], "ChiliKartoffeln": [4, 1, 5, 2, 0, 3, 7, 6], "ApfelkuchenBlech": [3, 0, 5, 4, 1, 6, 2], "Amerikaner": [3, 6, 5, 2, 0, 4, 1], "SchokoKaesekuchen": [3, 6, 5, 2, 0, 4, 1], "TresLeches": [5, 4, 6, 3, 0, 2, 1], "HackSchneckenBuch": [3, 6, 1, 5, 7, 0, 4, 2]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'
MENGE={'Laugenbroetchen':'6 Brötchen','SpekOats':'2 Portionen','SpekSkyr':'8 Stücke, Springform 20 cm','KalterHundBowl':'1 Bowl','SalamiPizza':'2 Pizzen',
       'Rotweinkuchen':'12 Stücke, Kastenform 25 cm','JapanKaesekuchen':'10 Stücke, Springform 20 cm','Doener':'4 Stück','Zimtschnecken':'12 Stück, Auflaufform 20 × 30 cm',
       'BratapfelSkyrKuchen':'12 Stücke, Springform 26 cm','ChiliKartoffeln':'4 Portionen','ApfelkuchenBlech':'20 Stücke, Backblech 30 × 40 cm','Amerikaner':'12 Stück',
       'SchokoKaesekuchen':'8 Stücke, Springform 20 cm','Kaiserschmarrn':'3 Portionen, Auflaufform 20 × 30 cm','Ameisenkuchen':'20 Stücke, Backblech 30 × 40 cm','TresLeches':'12 Stücke, Auflaufform 20 × 30 cm','HackSchneckenBuch':'12 Schnecken'}
if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and (k<=500), (r['key'],k,r['vs'])
        txt=(r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']+' '.join(r['ex'])+' '.join(z['name'] for z in r['zutaten'])).lower()
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit','glasform','glasschale','im glas','usa','amerika '):
            if w in txt: print('!! WORT',r['key'],w)
        assert 4<=len(r['tags'].split())<=5 and '#abnehmen' not in r['tags'], (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
        print(f"{r['key']:18s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])} | {MENGE.get(r['key'],'?')}")
    assert len({r['hook'] for r in R})==len(R), sorted(r['hook'] for r in R)
    print('ok',len(R))
