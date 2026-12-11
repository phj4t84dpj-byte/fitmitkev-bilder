# -*- coding: utf-8 -*-
# G120 – Sa 12.12.2026, Stunden-Raster (Kev 10.12., 10:54/10:57): 11 Rezepte + Buch-Rezept 20:00; Mehrwert 17:00, YouTube-Hinweis 15:00 (Klöße, steht),
#   Reels 07/14/19, Short 19:00 (steht). Regeln: 2–3 Bowls „nur für dich“, 3 herzhafte, Top-20-Wiederholer frühestens nach 14 Tagen, Varianten der Treffer.
#   06:00 Hanuta-Bowl                    Bowl · Wiederholer (g93n/g99, zuletzt 22.11.), neues Foto
#   08:00 Döner-Kuchen aus Skyr-Teig     herzhaft · Variante zum Treffer Döner-Kartoffeln (Do 64.578), Wiederholer g99 (22.11.)
#   09:00 Quarkbällchen ohne Fritteuse   Top-60 Platz 2 der Einnahmen, Wiederholer (zuletzt 24.11.)
#   10:00 Nussecken-Bowl                 Bowl · Top-60 Platz 3 (Nussecken), Wiederholer (g97, zuletzt 19.11.)
#   11:00 Puddingschnecken ohne Hefe     TEST 11:00 · neu (Bäcker-Klassiker)
#   12:00 Currywurst-Nudelauflauf        herzhaft · neu, Variante zum Currywurst-Auflauf (Einnahmen 7 Tage Platz 1)
#   13:00 Kirsch-Schüttkuchen            USA-Test („Cherry Dump Cake“) · neu
#   16:00 Eierlikör-Skyr-Kuchen          Skyr-Kuchen-Familie · Wiederholer (g88/g102, zuletzt 25.11.)
#   18:00 Ofenkartoffeln mit Kräuterquark herzhaft · Wiederholer (g105, zuletzt 28.11.)
#   21:00 Schneewittchenkuchen           Klassiker · Wiederholer (g103, zuletzt 26.11.)
#   22:00 Kinder-Bueno-Bowl              Bowl · Wiederholer (g105, zuletzt 28.11.)
# Buch-Rezept 20:00: Windbeutel mit Kirschen und Vanillecreme (wortgleich aus „Festtagsküche in leicht“, Festtags-Desserts · 51; Werte fest).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G120'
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
 HanutaBowl=_rep('g93n','HanutaBowl','Ganz für dich allein:',
  WEISS+"filled with one moist baked dark chocolate hazelnut cake with a slightly soft glossy center, the top generously covered with roughly crumbled crispy light golden hazelnut wafer pieces, a spoon has taken one scoop out of the front corner showing the moist dark chocolate crumb from the side, a few whole hazelnuts and a small bowl of hazelnut butter beside the dish, no cream layer, no glasses, no jars, no packaging, no logos.",
  tags='#hanuta #bowl #haselnuss #nurfürdich #fitmitkev', frage='Hanuta oder Duplo: Was lag früher in deiner Brotdose?'),
 DoenerKuchen=_rep('g99','DoenerKuchen','Döner mal anders:',
  "A round savory pie standing on a light wooden board"+HOLZ+"baked in a springform with the ring removed: a golden brown bread dough crust with a high rim, filled with browned spiced chicken strips and golden melted cheese, the top covered with fresh shredded iceberg lettuce, diced red tomato and cucumber pieces, soft fried onion rings between the chicken strips, one wedge cut out and lying on a small white plate in front showing the layers from the side, a small bowl of white garlic yogurt sauce beside the board, no pita bread, no fries.",
  tags='#döner #dönerkuchen #skyrteig #rezept #fitmitkev', frage='Döner: mit Knoblauchsoße, Kräutersoße oder scharf?'),
 Quarkbaellchen=_rep('g94','Quarkbaellchen','Wie von der Kirmes:',
  "Many round golden brown German quark doughnut balls (Quarkbällchen) rolled in cinnamon sugar piled on a round white plate"+PLATTE+"one ball in front broken open showing the fluffy pale yellow crumb inside, a small bowl of cinnamon sugar and two cinnamon sticks beside the plate, no paper bag, no powdered sugar, no chocolate, no jam.",
  tags='#quarkbällchen #ohnefritteuse #kirmes #backen #fitmitkev', frage='Quarkbällchen: mit Zimt und Zucker oder mit Puderzucker?'),
 NusseckenBowl=_rep('g97','NusseckenBowl','Wie früher, nur für dich:',
  WEISS+"filled with a soft golden oat skyr base and a crunchy golden top layer of chopped hazelnuts and sliced almonds glazed with honey, thin drizzles of dark chocolate over the top, a spoon has taken one scoop out of the front corner showing the soft golden base and the crunchy nut layer from the side, a few whole hazelnuts and a small bowl of sliced almonds beside the dish, no jam visible, no glasses, no jars, no packaging, no logos.",
  tags='#nussecken #bowl #haselnuss #nurfürdich #fitmitkev', frage='Nussecken: die Ecke mit Schokolade zuerst oder zuletzt?'),
 EierlikoerSkyrKuchen=_rep('g88','EierlikoerSkyrKuchen','Für die Kaffeetafel:',
  "A round pale yellow crustless cheesecake on a white cake plate"+PLATTE+"the top covered with a thin glossy layer of yellow egg liqueur, one slice cut out and lying on a small white plate in front clearly showing the creamy smooth pale yellow filling from the side, a small glass of yellow egg liqueur and a vanilla pod beside the plate, no crust, no cream, no fruit.",
  tags='#eierlikör #skyrkuchen #käsekuchen #backen #fitmitkev', frage='Eierlikör: im Kuchen oder lieber im Glas?'),
 Ofenkartoffel=_rep('g105','Ofenkartoffel','Wie vom Weihnachtsmarkt:',
  "A round white dinner plate"+PLATTE+"with two large baked potatoes with crispy golden skin, cut open lengthwise and filled with a big swirl of white herb quark speckled with green chives and parsley, topped with small cubes of pink cooked ham, a few cucumber slices beside the potatoes on the plate, a small bowl of chopped chives and a garlic clove beside the plate, no sour cream bottle, no bacon, no cheese.",
  tags='#ofenkartoffel #kräuterquark #weihnachtsmarkt #rezept #fitmitkev', frage='Ofenkartoffel: mit Kräuterquark oder mit Lachs?'),
 Schneewittchen=_rep('g103','Schneewittchen','Von Omas Kaffeetafel:',
  "A rectangular German Schneewittchen sheet cake on a light wooden board"+HOLZ+"cut into neat squares, the top covered with a glossy dark chocolate layer with a light wavy pattern, two squares lying on a small white plate in front clearly showing from the side a marbled light and dark sponge base with dark red sour cherries, a thick layer of smooth pale yellow vanilla cream and the thin dark chocolate top, a small bowl of sour cherries beside the board, no whipped cream, no sprinkles.",
  tags='#schneewittchenkuchen #blechkuchen #wiebeioma #backen #fitmitkev', frage='Schneewittchen oder Donauwelle: Welcher ist dein Blechkuchen?'),
 KinderBuenoBowl=_rep('g105','KinderBuenoBowl','Für den Abend:',
  WEISS+"filled with a golden hazelnut sponge base and a thick smooth white milky cream layer on top, topped with a few broken pieces of one crispy hazelnut wafer and thin drizzles of dark chocolate, a spoon has taken one scoop out of the front corner showing the golden sponge and the thick white cream from the side, a few whole hazelnuts and squares of dark chocolate beside the dish, no glasses, no jars, no packaging, no logos.",
  tags='#kinderbueno #bowl #haselnuss #nurfürdich #fitmitkev', frage='Kinder Bueno: weiß oder klassisch?'),
 # ---------------- NEU ----------------
 Puddingschnecken=dict(key='Puddingschnecken', suess=True, hook='Wie vom Bäcker:', titel=['PUDDING-','SCHNECKEN'], portion='pro Stück', anzahl=12, vs=330,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('250 g','Skyr','skyr','skyr',250), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('300 ml','Milch (1,5 %)','milch','milch',300),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('50 g','Rosinen','rosinen','rosinen',50), Z('1 Stück','Ei (zum Bestreichen)','ei','ei',st=1)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Puddingschnecken wie vom Bäcker, aber ohne Hefe und ohne Wartezeit: ein weicher Skyr-Teig, aufgerollt mit dicker Vanillepudding-Füllung und Rosinen. Warm aus dem Ofen am besten: {k} kcal und {p} g Eiweiß pro Schnecke statt 330 für eine Puddingschnecke vom Bäcker!',
  schritte=['Milch mit Puddingpulver und 40 g Erythrit unter Rühren aufkochen, 1 Minute dick einkochen, mit Folie abdecken und abkühlen lassen.',
            'Mehl, Skyr, Backpulver, 20 g Erythrit und eine Prise Salz zu einem glatten Teig kneten und auf etwas Mehl zu einem Rechteck (ca. 30 × 40 cm) ausrollen.',
            'Den Pudding glatt rühren, auf den Teig streichen, die Rosinen darüberstreuen, von der langen Seite aufrollen und in 12 Scheiben schneiden.',
            'Die Schnecken auf ein Backblech mit Backpapier setzen, mit verquirltem Ei bestreichen und bei 180 °C Ober-/Unterhitze 20–22 Minuten goldbraun backen.'],
  frage='Puddingschnecke: mit Rosinen oder ohne?', tags='#puddingschnecken #ohnehefe #bäcker #backen #fitmitkev',
  prompt="Twelve golden round pinwheel pastries (German Puddingschnecken) on a baking tray lined with baking paper"+SCHALE.replace('dish','tray')+"each with a tight spiral of soft golden dough filled with thick bright yellow vanilla custard and a few dark raisins, glossy egg-washed golden tops, one pastry on a small white plate in front showing the yellow custard spiral clearly, a small bowl of raisins beside the tray, no icing, no glaze, no nuts, no powdered sugar."),
 CurrywurstNudel=dict(key='CurrywurstNudel', suess=False, hook='Wie von der Bude:', titel=['CURRYWURST-','NUDELAUFLAUF'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('200 g','Nudeln (Penne)','penne','nudeln',200), Z('300 g','Geflügel-Wiener','gefluegel_wiener','gefl_wiener',300),
           Z('500 g','Passierte Tomaten','passierte_tomaten','tomaten',500), Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',30),
           Z('2 TL','Currypulver','currypulver','curry',4), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',2)],
  ex=['Salz, Pfeffer','Etwas Petersilie'], exnut=[],
  intro='Currywurst mit Pommes trifft Nudelauflauf: Geflügelwürstchen in einer würzigen Currysoße aus passierten Tomaten, mit Nudeln in der Form, Käse obendrauf und ab in den Ofen. Schmeckt wie von der Bude: {k} kcal und {p} g Eiweiß pro Portion statt 850 für Currywurst mit Pommes!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Nudeln 2 Minuten kürzer als auf der Packung kochen und abgießen.',
            'Die Zwiebel würfeln und in einer beschichteten Pfanne glasig dünsten. Tomatenmark, Curry und Paprikapulver kurz mitrösten, passierte Tomaten dazugeben, 5 Minuten köcheln lassen und mit Salz und Pfeffer abschmecken.',
            'Die Würstchen in Scheiben schneiden. Nudeln, Würstchen und Currysoße in einer Auflaufform (20 × 30 cm) mischen und mit dem Käse bestreuen.',
            '20 Minuten goldbraun überbacken, mit etwas Curry bestäuben und mit Petersilie bestreuen.'],
  frage='Currywurst: mit Pommes, mit Brötchen oder als Auflauf?', tags='#currywurst #nudelauflauf #rezept #einfacherezepte #fitmitkev',
  prompt="A rectangular white baking dish"+SCHALE+"filled with a baked pasta casserole of penne in thick red curry tomato sauce with many sliced sausage rounds, topped with golden melted cheese, a light dusting of yellow curry powder and a little chopped green parsley, a large spoon has taken one portion out of the front corner showing the penne, sausage slices and red sauce from the side, a small bowl of yellow curry powder beside the dish, no fries, no bread, no ketchup bottle."),
 Schuettkuchen=dict(key='Schuettkuchen', suess=True, hook='Nur schütten, nicht rühren:', titel=['KIRSCH-','SCHÜTTKUCHEN'], portion='pro Stück', anzahl=12, vs=290,
  zutaten=[Z('700 g','Sauerkirschen (2 Gläser, abgetropft)','sauerkirschen','sauerkirschen_glas',700), Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150),
           Z('50 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',50), Z('80 g','Erythrit','erythrit','erythrit',80),
           Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('1 TL','Zimt','zimt','zimt',0),
           Z('60 g','Butter (geschmolzen)','butter','butter',60), Z('150 ml','Milch (1,5 %)','milch','milch',150)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Der Kuchen für Leute, die keine Lust auf Rühren haben: Kirschen in die Form, die trockenen Zutaten einfach darüberschütten, Butter und Milch darüberträufeln, fertig. Im Ofen wird oben eine goldene Kruste daraus und unten blubbern die Kirschen: {k} kcal pro Stück statt 290 für ein Stück Kirschstreusel vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) einfetten. Die Kirschen gut abtropfen lassen und in der Form verteilen.',
            'Mehl, Haferflocken, Erythrit, Backpulver, Zimt und eine Prise Salz mischen und gleichmäßig über die Kirschen schütten. Nicht umrühren.',
            'Die geschmolzene Butter mit der Milch verrühren und gleichmäßig darüberträufeln, bis fast alles befeuchtet ist.',
            '40 Minuten goldbraun backen, 15 Minuten ruhen lassen und lauwarm in 12 Stücke teilen.'],
  frage='Kirschkuchen: lieber warm aus der Form oder kalt vom Blech?', tags='#kirschkuchen #schüttkuchen #rezept #backen #fitmitkev',
  prompt="A rectangular white baking dish"+SCHALE+"filled with a baked cherry cobbler cake: a golden brown crumbly cakey crust on top with glossy deep red sour cherries and red juice bubbling up through cracks in the crust, a large spoon has scooped one portion out of the front corner showing juicy dark red cherries at the bottom and the golden cakey crumb on top, a small bowl of sour cherries and a cinnamon stick beside the dish, no ice cream, no cream, no powdered sugar, no streusel crumbs on the table."),
 # ---------------- 20:00 BUCH-REZEPT (wortgleich aus „Festtagsküche in leicht“, Festtags-Desserts · 51; Werte fest wie gedruckt) ----------------
 WindbeutelBuch=dict(key='WindbeutelBuch', suess=True, hook='1 von 37 aus meinem Buch:', titel=['WINDBEUTEL','MIT KIRSCHEN'], portion='pro Windbeutel', anzahl=10, vs=350, fix=(150,6,None,None),
  zutaten=[Z('40 g','Butter','butter','butter',40), Z('80 g','Dinkelmehl','dinkelmehl','dinkelmehl',80), Z('2 Stück','Eier','eier','ei',st=2),
           Z('300 g','Skyr','skyr','skyr',300), Z('100 ml','Sahne (30 %)','sahne','sahne',100), Z('30 g','Erythrit','erythrit','erythrit',30),
           Z('350 g','Sauerkirschen (Glas)','sauerkirschen','sauerkirschen_glas',350), Z('1 EL','Speisestärke','speisestaerke','speisestaerke',10)],
  ex=['125 ml Wasser','1 Prise Salz','1 TL Vanilleextrakt'], exnut=[],
  intro='', schritte=[], frage='Windbeutel: mit Kirschen oder lieber mit Sahne pur?', tags='#windbeutel #kirschen #festtagsküche #rezeptbuch #fitmitkev',
  prompt="Several round golden choux pastry cream puffs (German Windbeutel) on a round white plate"+PLATTE+"each cut open horizontally and filled with a thick swirl of white vanilla cream and glossy dark red sour cherries, the golden lid placed on top at a slight angle and lightly dusted with powdered sugar, one cream puff in front showing the cream and cherries clearly, a small bowl of sour cherries beside the plate, no chocolate, no strawberries, no glasses."),
)
# Anpassungen an Foto und Regeln
NEU['EierlikoerSkyrKuchen']['intro']=NEU['EierlikoerSkyrKuchen']['intro'].replace('auf dünnem Keksboden, ohne Zucker,','auf dünnem Keksboden')
NEU['EierlikoerSkyrKuchen']['prompt']=NEU['EierlikoerSkyrKuchen']['prompt'].replace('crustless cheesecake','cheesecake on a very thin golden biscuit crumb base').replace('pale yellow filling from the side','pale yellow filling and the thin biscuit base from the side').replace(', no crust,',',')
for _z in NEU['NusseckenBowl']['zutaten']:
    if _z['tile']=='schokolade': _z['tile']='zartbitterschokolade'
for _z in NEU['Quarkbaellchen']['zutaten']:
    if _z['tile']=='quark': _z['tile']='magerquark'
NEU['Quarkbaellchen']['intro']=NEU['Quarkbaellchen']['intro'].replace(' Da darf es auch die ganze Tüte sein!','')
for _k in ('HanutaBowl','NusseckenBowl','KinderBuenoBowl'):
    NEU[_k]['ex']=[e.replace('Aprikosenmarmelade ohne Zucker','Aprikosen-Fruchtaufstrich') for e in NEU[_k]['ex']]
    NEU[_k]['schritte']=[s.replace('Glasform','Auflaufform').replace('Glasschale','Auflaufform') for s in NEU[_k]['schritte']]
    NEU[_k]['intro']=NEU[_k]['intro'].replace('Glasform','Form')
for _k,_r in NEU.items():
    _r.setdefault('kurz',['–','–','–'])
    if not _r['prompt'].endswith(P_END): _r['prompt']+=P_END
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)
R=list(ALLE.values())
PLURAL={'Quarkbaellchen','Puddingschnecken','Ofenkartoffel','WindbeutelBuch'}
NAME={'HanutaBowl':'Hanuta-Bowl nur für dich','DoenerKuchen':'Döner-Kuchen aus Skyr-Teig','Quarkbaellchen':'Quarkbällchen ohne Fritteuse',
      'NusseckenBowl':'Nussecken-Bowl nur für dich','Puddingschnecken':'Puddingschnecken ohne Hefe','CurrywurstNudel':'Currywurst-Nudelauflauf',
      'Schuettkuchen':'Kirsch-Schüttkuchen','EierlikoerSkyrKuchen':'Eierlikör-Skyr-Kuchen','Ofenkartoffel':'Ofenkartoffeln mit Kräuterquark wie vom Weihnachtsmarkt',
      'Schneewittchen':'Schneewittchenkuchen vom Blech','KinderBuenoBowl':'Kinder-Bueno-Bowl nur für dich','WindbeutelBuch':'Windbeutel mit Kirschen und Vanillecreme'}
MENGE={'HanutaBowl':'1 Bowl','DoenerKuchen':'4 Stücke, Springform 24 cm','Quarkbaellchen':'12 Stück','NusseckenBowl':'1 Bowl',
       'Puddingschnecken':'12 Schnecken, Backblech','CurrywurstNudel':'4 Portionen, Auflaufform 20 × 30 cm','Schuettkuchen':'12 Stücke, Auflaufform 20 × 30 cm',
       'EierlikoerSkyrKuchen':'12 Stücke, Springform 26 cm','Ofenkartoffel':'4 Portionen','Schneewittchen':'20 Stücke, Backblech','KinderBuenoBowl':'1 Bowl',
       'WindbeutelBuch':'10 Windbeutel'}
EMO={'HanutaBowl':'🥰','DoenerKuchen':'😋','Quarkbaellchen':'🎡','NusseckenBowl':'🥜','Puddingschnecken':'🥐','CurrywurstNudel':'😋',
     'Schuettkuchen':'🍒','EierlikoerSkyrKuchen':'💛','Ofenkartoffel':'🥔','Schneewittchen':'🍒','KinderBuenoBowl':'🤎','WindbeutelBuch':'🍒'}
ORDER={'EierlikoerSkyrKuchen':[0,1,5,6,2,4,7,3],'CurrywurstNudel':[0,1,2,3,4,6,5,7],'KinderBuenoBowl':[0,1,2,3,6,5,4,7],
       'Schuettkuchen':[1,4,5,2,6,0,7,3],'WindbeutelBuch':[0,1,6,3,4,5,2,7],'Schneewittchen':[0,1,2,3,4,6,5,7]}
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
            assert len(z['name'])<=40, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
            print('    ',r['intro'][:200])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
