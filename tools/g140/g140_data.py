import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G140"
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
 KnoppersBowl=dict(key='KnoppersBowl', suess=True, hook='Knusper trifft Creme:', titel=['KNOPPERS-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=550,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Dinkelmehl','dinkelmehl','dinkelmehl',20), Z('30 ml','Milch (1,5 %)','milch','milch',30), Z('20 g','Erythrit','erythrit','erythrit',20),
           Z('150 g','Skyr','skyr','skyr',150), Z('40 g','Frischkäse light','frischkaese_light','frischkaese',40), Z('10 g','Haselnussmus','haselnussmus','haselnussmus',10), Z('10 g','Haselnusswaffeln','haselnusswaffeln','haselnusswaffeln',10)],
  ex=['1 TL Backkakao, ½ TL Backpulver, 1 TL Vanilleextrakt'], exnut=[(10,0.7,0.3,0.6)],
  intro='Das Frühstückchen aus der Schulpause als Bowl nur für dich: unten ein warmer Vanilleboden, darauf eine Haselnuss-Kakao-Creme, dann eine dicke Schicht helle Milchcreme und obendrauf knusprige Waffelstücke. Jeder Löffel knuspert: {k} kcal und {p} g Eiweiß die ganze Bowl statt 550 für vier Knoppers!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Milch, 10 g Erythrit, Backpulver und Vanille direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und 10 Minuten abkühlen lassen.',
            'Den Frischkäse mit 50 g Skyr, Haselnussmus und Kakao glatt rühren und auf dem Boden verstreichen. Den restlichen Skyr mit dem übrigen Erythrit verrühren und als helle Schicht darauf geben.',
            'Die Haselnusswaffeln grob zerbröseln, darüberstreuen und gleich löffeln, solange sie knusprig sind.'],
  frage='Knoppers: zum Frühstück, in der Pause oder abends auf dem Sofa?', tags='#knoppers #bowl #nurfürdich #haselnuss #fitmitkev', name='Knoppers-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='😍',
  prompt=_BOWL+"filled with three clear layers: a light golden vanilla sponge layer at the bottom, a light brown hazelnut nougat cream layer in the middle and a very thick smooth snow-white milk cream layer on top, the white cream generously covered with coarse crumbled crispy golden brown wafer pieces with hazelnut filling, a plain teaspoon has taken one scoop out of the front corner and rests inside the dish, the opening clearly showing the three layers, the white ceramic dish is completely intact with a clean unbroken rim all around, no whole nuts, no chocolate bar, no wrapper, no second spoon."),
 Laugenbroetchen=_rep('g125','Laugenbroetchen', hook='Ohne Hefe, ohne Warten:', tags='#laugenbrötchen #brötchen #frühstück #ohnehefe #fitmitkev',
  intro='Laugenbrötchen wie vom Bäcker, nur ohne Hefe und ohne Gehzeit: Der Teig aus Skyr und Mehl ist in fünf Minuten geknetet, das kurze Bad in Natronlauge macht die Kruste dunkel und glänzend. Außen knackig, innen weich: {k} kcal und {p} g Eiweiß pro Brötchen statt 280 beim Bäcker!',
  prompt="Six round shiny dark brown German pretzel rolls (Laugenbrötchen) with a cross-shaped pale cut on top sprinkled with coarse white salt lying in a round woven bread basket lined with a plain white cloth"+FORM.replace('dish','basket')+"one roll cut in half lying in front on the table, clearly showing the soft white crumb, no pretzels, no butter, no cream cheese, no knife, no beer, no mustard."),
 Streuseltaler=dict(key='Streuseltaler', suess=True, hook='Wie vom Bäcker:', titel=['STREUSELTALER','OHNE HEFE'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('330 g','Dinkelmehl','dinkelmehl','dinkelmehl',330), Z('200 g','Magerquark','magerquark','quark',200), Z('60 ml','Milch (1,5 %)','milch','milch',60), Z('2 EL','Öl','oel','oel',20),
           Z('40 g','Butter','butter','butter',40), Z('80 g','Erythrit','erythrit','erythrit',80), Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 Prise Salz','2 EL Puder-Erythrit und 1 TL Zitronensaft für den Guss'], exnut=[],
  intro='Streuseltaler wie vom Bäcker, nur ohne Hefe und ohne Gehzeit: ein weicher Teig aus Quark und wenig Öl, obendrauf ein dicker Berg Butterstreusel und ein paar Streifen Guss. In der Küche riecht es wie samstags in der Backstube: {k} kcal und {p} g Eiweiß pro Stück statt 380 für einen Streuseltaler vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. 250 g Mehl mit Backpulver, Quark, Milch, Öl, 40 g Erythrit, Vanille und Salz zu einem glatten Teig kneten.',
            'Den Teig in 8 Stücke teilen, zu Kugeln formen und auf dem Blech zu flachen Talern (10 cm) drücken.',
            'Das restliche Mehl mit der kalten Butter und dem übrigen Erythrit zu Streuseln verreiben, dick auf den Talern verteilen und leicht andrücken.',
            '18–20 Minuten goldbraun backen und abkühlen lassen. Puder-Erythrit mit Zitronensaft glatt rühren und in Streifen darüberziehen.'],
  frage='Streuseltaler: mit Guss oder ohne?', tags='#streuseltaler #ohnehefe #streusel #backen #fitmitkev', name='Streuseltaler ohne Hefe', menge='8 Stück', emo='😍',
  prompt="Six round flat German crumble pastries (Streuseltaler) lying next to each other on a light wooden board"+FORM.replace('dish','board')+"each one a golden soft round bun topped with a thick layer of coarse golden butter crumbles and thin stripes of white icing, one pastry in front broken in half clearly showing the soft light crumb under the crumbles, no fruit, no pudding, no powdered sugar, no fork, no cup."),
 Eiserkuchen=dict(key='Eiserkuchen', suess=True, hook='Knusprig gerollt:', titel=['NEUJAHRS-','HÖRNCHEN'], portion='pro Stück', anzahl=30, vs=100,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('80 g','Zucker','zucker','zucker',80), Z('2 Stück','Eier','eier','ei',st=2), Z('40 g','Butter','butter','butter',40),
           Z('300 ml','Milch (1,5 %)','milch','milch',300), Z('1 TL','Zimt','zimt','zimt',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 Prise Salz','etwas Öl für das Eisen'], exnut=[],
  intro='Neujahrshörnchen gehören im Norden und Westen zum Jahreswechsel wie das Feuerwerk: hauchdünne Waffeln aus dem Hörncheneisen, noch heiß zur Tüte gerollt. Hier bleibt echter Zucker drin, denn nur damit werden sie knusprig, dafür mit einem Drittel der Butter: {k} kcal pro Stück statt 100 nach dem alten Rezept!',
  schritte=['Die Butter schmelzen. Eier, Zucker, Vanille, Zimt und Salz verrühren, dann Milch und Butter unterrühren.',
            'Das Mehl nach und nach glatt einrühren und den dünnen Teig 20 Minuten quellen lassen.',
            'Das Hörncheneisen aufheizen und dünn mit Öl einpinseln. Je 1 großen Esslöffel Teig in die Mitte geben, zudrücken und 1–2 Minuten goldbraun backen.',
            'Die Waffel sofort zur Tüte oder zum Röllchen drehen, denn nach ein paar Sekunden ist sie fest. Auf einem Gitter auskühlen lassen und in einer Dose knusprig halten.'],
  frage='Wie heißen die bei euch: Eiserkuchen, Krüllkuchen oder Neujahrshörnchen?', tags='#neujahrshörnchen #eiserkuchen #silvester #backen #fitmitkev', name='Neujahrshörnchen (Eiserkuchen)', menge='30 Stück', emo='🥂',
  prompt="Many thin crispy golden brown rolled German New Year waffle cones (Neujahrshörnchen, Eiserkuchen) with a fine embossed waffle pattern, rolled into slim cones, piled up on a round white plate"+FORM.replace('dish','plate')+"three cones lying in front of the plate on the table, one of them broken showing the paper-thin crispy layers, no cream, no filling, no ice cream, no chocolate, no powdered sugar."),
 Quarkstrudel=dict(key='Quarkstrudel', suess=True, hook='Wie auf der Hütte:', titel=['QUARKSTRUDEL','AUS FILOTEIG'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('120 g','Filoteig','filoteig','filoteig',120), Z('500 g','Magerquark','magerquark','quark',500), Z('2 Stück','Eier','eier','ei',st=2), Z('60 g','Erythrit','erythrit','erythrit',60),
           Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('50 g','Rosinen','rosinen','rosinen',50), Z('20 g','Butter','butter','butter',20), Z('1 Stück','Zitrone (Abrieb und Saft)','zitrone','zitrone',0)],
  ex=['1 TL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Quarkstrudel wie auf der Hütte, nur in leicht: außen hauchdünner, knuspriger Teig, innen eine dicke, cremige Quarkfüllung mit Rosinen und Zitrone. Mit fertigem Filoteig musst du nichts ausziehen, nur füllen und rollen. Lauwarm schmeckt er am besten: {k} kcal und {p} g Eiweiß pro Stück statt 380 auf der Hütte!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Rosinen 5 Minuten in heißem Wasser einweichen und abgießen. Die Butter schmelzen.',
            'Quark, Eier, Erythrit, Puddingpulver, Zitronenabrieb und 1 EL Zitronensaft glatt rühren und die Rosinen unterheben.',
            'Die Filoteig-Blätter überlappend auf ein feuchtes Tuch legen und dünn mit Butter bestreichen. Die Füllung als Streifen auf das untere Drittel geben, die Seiten einschlagen und mit dem Tuch aufrollen.',
            'Mit der Naht nach unten auf ein Backblech mit Backpapier legen, mit der restlichen Butter bestreichen und 30–35 Minuten goldbraun backen. 10 Minuten ruhen lassen, bestäuben und in 8 Stücke schneiden.'],
  frage='Quarkstrudel: mit Rosinen oder lieber ohne?', tags='#quarkstrudel #topfenstrudel #strudel #backen #fitmitkev', name='Quarkstrudel wie auf der Hütte, nur in leicht', menge='1 Strudel, 8 Stücke', emo='😍',
  prompt="A long golden brown crispy curd cheese strudel (Quarkstrudel) with flaky paper-thin pastry dusted with white powdered sweetener lying on a light wooden board"+FORM.replace('dish','board')+"half of it cut into thick slices leaning against each other in front, clearly showing the very thick creamy pale yellow quark filling with dark raisins inside the thin crispy pastry, no apples, no sauce, no ice cream, no mint, no fork."),
 KaesekuchenBowl=dict(key='KaesekuchenBowl', suess=True, hook='Cremig und nur für dich:', titel=['KÄSEKUCHEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=480,
  zutaten=[Z('200 g','Skyr','skyr','skyr',200), Z('50 g','Frischkäse light','frischkaese_light','frischkaese',50), Z('1 Stück','Ei','ei','ei',st=1), Z('20 g','Erythrit','erythrit','erythrit',20),
           Z('10 g','Speisestärke','speisestaerke','speisestaerke',10), Z('80 g','Blaubeeren','blaubeeren','blaubeeren',80), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['Abrieb von ½ Zitrone, 1 Prise Salz'], exnut=[],
  intro='Ein ganzer Käsekuchen nur für dich: ohne Boden, direkt in der kleinen Form gebacken, innen richtig cremig und obendrauf warme Blaubeeren. Du rührst alles in einer Schüssel zusammen und löffelst ihn lauwarm aus der Form: {k} kcal und {p} g Eiweiß die ganze Bowl statt 480 für ein Stück Blaubeer-Käsekuchen aus dem Café!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen. Skyr, Frischkäse, Ei, Erythrit, Speisestärke, Vanille, Zitronenabrieb und Salz glatt rühren.',
            'Die Hälfte der Blaubeeren unterheben und alles in eine kleine Auflaufform (15 × 10 cm) füllen.',
            '25–30 Minuten backen, bis der Rand fest ist und die Mitte noch leicht wackelt. 15 Minuten abkühlen lassen.',
            'Die restlichen Blaubeeren mit 1 EL Wasser kurz erwärmen, bis sie platzen, und darüber verteilen.'],
  frage='Käsekuchen: lauwarm aus der Form oder richtig kalt?', tags='#käsekuchen #bowl #nurfürdich #blaubeeren #fitmitkev', name='Blaubeer-Käsekuchen-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🫐',
  prompt=_BOWL+"filled with a thick creamy pale yellow baked cheesecake with a lightly golden top, covered with warm glossy dark blue blueberries and a little of their purple juice, a plain teaspoon has taken one scoop out of the front corner and rests inside the dish, the opening clearly showing the very creamy cheesecake with a few blueberries inside, the white ceramic dish is completely intact with a clean unbroken rim all around, no crust, no crumble, no mint leaves, no powdered sugar, no second spoon."),
 BudapesterSalat=dict(key='BudapesterSalat', suess=False, hook='Vom Feinkost-Tresen:', titel=['BUDAPESTER','SALAT'], portion='pro Portion', anzahl=4, vs=600,
  zutaten=[Z('300 g','Geflügel-Wiener','gefluegel_wiener','gefl_wiener',300), Z('2 Stück','Rote Paprika','rote_paprika','paprika_st',st=2), Z('150 g','Gewürzgurken','gewuerzgurken','gurken',150), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('150 g','Skyr','skyr','skyr',150), Z('80 g','Schmand light','schmand_light','schmand_light',80), Z('1 EL','Tomatenmark','tomatenmark','tomatenmark',15), Z('2 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['3 EL Gurkenwasser, 1 TL Senf','Salz, Pfeffer'], exnut=[],
  intro='Den kennt ihr noch vom Feinkost-Tresen: Wurststreifen, Paprika und Gürkchen in einer würzigen, rötlichen Soße. Selbst gemacht dauert er nur ein paar Minuten, und die Soße kommt hier aus Skyr und Schmand light statt aus Mayonnaise. Passt aufs Silvester-Buffet und aufs Abendbrot: {k} kcal und {p} g Eiweiß pro Portion statt 600 aus dem Feinkostladen!',
  schritte=['Die Wiener, die Paprika und die Gewürzgurken in feine Streifen schneiden, die Zwiebel fein würfeln.',
            'Skyr, Schmand, Tomatenmark, Senf, Gurkenwasser und Paprikapulver glatt rühren und mit Salz und Pfeffer kräftig abschmecken.',
            'Alles mit der Soße mischen und mindestens 30 Minuten im Kühlschrank ziehen lassen. Vor dem Servieren noch einmal abschmecken.'],
  frage='Budapester Salat: aufs Brot oder einfach so mit der Gabel?', tags='#budapestersalat #feinkost #silvester #buffet #fitmitkev', name='Budapester Salat', menge='4 Portionen', emo='😋',
  prompt="A round white serving bowl filled with a German deli salad (Budapester Salat): thin strips of light sausage, thin strips of red bell pepper, thin strips of green pickled gherkins and small onion cubes in a thick creamy orange-pink paprika dressing"+FORM.replace('dish','bowl')+"the bowl is completely intact with a clean unbroken rim, a plain fork lying in front, no bread, no lettuce, no tomatoes, no cheese, no corn, no parsley."),
 ButterChicken=dict(key='ButterChicken', suess=False, hook='Wie vom Inder:', titel=['BUTTER','CHICKEN'], portion='pro Portion', anzahl=3, vs=720, fix=(445,48,37,11),
  zutaten=[Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('150 g','Skyr','skyr','skyr',150), Z('100 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',100),
           Z('100 g','Reis (roh)','reis','reis',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('3 Zehen','Knoblauch','knoblauch','knoblauch',0), Z('2 TL','Currypulver','currypulver','curry',0)],
  ex=['10 g Butter','1 TL Paprikapulver, ½ TL Kreuzkümmel','Salz, Pfeffer, etwas Ingwer','etwas Koriander oder Petersilie, wer mag'], exnut=[],
  intro='Butter Chicken wie vom Inder, nur viel leichter: zarte Hähnchenstücke in einer cremigen, würzigen Tomatensoße. Mit einem Zehntel der Butter, dafür mit Skyr und leichter Kochcreme wird sie genauso cremig, und die Gewürze bleiben gleich: {k} kcal und {p} g Eiweiß pro Portion mit Reis statt 720 im Restaurant!',
  schritte=['Den Reis nach Packung kochen. Das Hähnchen würfeln, mit Curry, Paprika, Kreuzkümmel, Salz und Pfeffer mischen, in der Butter scharf anbraten und herausnehmen.',
            'Zwiebel, Knoblauch und Ingwer in derselben Pfanne anschwitzen, passierte Tomaten zugeben und 5 Minuten köcheln.',
            'Die Pfanne vom Herd ziehen, Kochcreme und Skyr einrühren, das Hähnchen zurück in die Soße geben und bei kleiner Hitze 5 Minuten ziehen lassen. Mit dem Reis servieren.'],
  frage='Butter Chicken: mit Reis oder mit Fladenbrot?', tags='#butterchicken #hähnchen #curry #familienessen #fitmitkev', name='Butter Chicken mit Reis', menge='3 Portionen', emo='🤤',
  prompt="A wide white ceramic bowl plate with creamy orange Indian butter chicken: many tender chicken pieces in a thick velvety orange tomato cream sauce with a thin white swirl of cream on top and a little chopped fresh parsley, next to it on the same plate a mound of fluffy white basmati rice"+FORM.replace('dish','plate')+"a plain fork lying beside the plate, the plate is completely intact with a clean unbroken rim, no naan bread, no lemon, no chili, no second bowl."),
 Lahmacun=_rep('g126','Lahmacun', hook='Vom Türken um die Ecke:', tags='#lahmacun #türkischepizza #skyrteig #imbiss #fitmitkev',
  intro='Lahmacun wie vom Türken um die Ecke, nur aus dem eigenen Ofen: hauchdünner Teig, würziges Hack mit Paprika und Tomate, dazu Salat, Zwiebeln und Zitrone, dann rollen und reinbeißen. Der Teig aus Skyr braucht keine Hefe und keine Gehzeit: {k} kcal und {p} g Eiweiß pro Stück statt 550 für eine gefüllte Lahmacun vom Imbiss!',
  prompt="Two round thin crispy Turkish lahmacun flatbreads with a thin spiced red minced beef, bell pepper and parsley topping lying slightly overlapping on a light wooden board"+FORM.replace('dish','board')+"one lahmacun in front rolled up and filled with crisp green lettuce, tomato slices and red onion rings, cut in half to show the filling, one lemon wedge lying beside it, no cheese, no sauce, no wrapping paper, no foil."),
 GurkenDip=dict(key='GurkenDip', suess=False, hook='Als Erstes leer:', titel=['GEWÜRZGURKEN-','DIP'], portion='pro Portion', anzahl=8, vs=190,
  zutaten=[Z('200 g','Skyr','skyr','skyr',200), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('200 g','Gewürzgurken','gewuerzgurken','gurken',200), Z('30 g','Semmelbrösel','semmelbroesel','semmelbroesel',30),
           Z('1 TL','Öl','oel','oel',5), Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',0), Z('1 Zehe','Knoblauch','knoblauch','knoblauch',0), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['3 EL Gurkenwasser','Salz, Pfeffer','Gemüsesticks und Brot zum Dippen'], exnut=[],
  intro='Dieser Dip ist auf dem Buffet als Erstes leer: cremig, frisch, mit vielen kleinen Gurkenstückchen und obendrauf goldbraun geröstete Brösel, die beim Dippen knuspern. Skyr und Frischkäse light ersetzen die Mayonnaise, das Gurkenwasser bringt die Würze: {k} kcal und {p} g Eiweiß pro Portion statt 190 für einen Mayo-Dip!',
  schritte=['Die Semmelbrösel im Öl in einer Pfanne goldbraun rösten, das Paprikapulver unterrühren und abkühlen lassen.',
            'Die Gewürzgurken sehr fein würfeln und auf Küchenpapier gut abtropfen lassen. Den Schnittlauch in Röllchen schneiden, den Knoblauch pressen.',
            'Skyr, Frischkäse, Gurkenwasser und Knoblauch glatt rühren, Gurken und Schnittlauch unterheben und mit Salz und Pfeffer abschmecken.',
            'In eine Schale füllen und erst kurz vor dem Servieren mit den Bröseln bestreuen, dann bleiben sie knusprig.'],
  frage='Gewürzgurken: Team Gurke oder pult ihr sie vom Burger?', tags='#dip #gewürzgurken #silvester #fingerfood #fitmitkev', name='Gewürzgurken-Dip mit Knusper-Bröseln', menge='8 Portionen', emo='🥒',
  prompt="A round white ceramic bowl filled with a thick creamy white dip full of small green pickled gherkin cubes, the top sprinkled with golden brown toasted breadcrumbs, chopped chives and a few tiny pickle cubes"+FORM.replace('dish','bowl')+"the bowl is completely intact with a clean unbroken rim, next to the bowl on the same light wooden board a few cucumber sticks, red bell pepper sticks and small slices of baguette, one baguette slice in front topped with some of the dip, no chips, no crackers, no dill twigs, no spoon."),
 Liebesknochen=dict(key='Liebesknochen', suess=True, hook='Kennst du die noch?', titel=['LIEBESKNOCHEN','IN LEICHT'], portion='pro Stück', anzahl=10, vs=300,
  zutaten=[Z('100 g','Dinkelmehl','dinkelmehl','dinkelmehl',100), Z('3 Stück','Eier','eier','ei',st=3), Z('40 g','Butter','butter','butter',40), Z('250 ml','Milch (1,5 %)','milch','milch',250),
           Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('200 g','Skyr','skyr','skyr',200), Z('40 g','Erythrit','erythrit','erythrit',40), Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50)],
  ex=['150 ml Wasser, 1 Prise Salz'], exnut=[],
  intro='Liebesknochen gab es früher beim Bäcker um die Ecke, in Schokolade getaucht und dick mit Vanillecreme gefüllt. Hier kommen sie in leicht: lockerer Brandteig aus dem Ofen, die Füllung aus Vanillepudding und Skyr statt Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 300 vom Bäcker!',
  schritte=['Das Puddingpulver mit Milch und Erythrit nach Packung zu einem festen Pudding kochen, mit Folie abdecken und abkühlen lassen.',
            'Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Wasser, Butter und Salz aufkochen, das Mehl auf einmal hineingeben und rühren, bis sich ein Kloß löst. 5 Minuten abkühlen lassen und die Eier einzeln unterrühren.',
            'Den Teig mit einem Spritzbeutel in 10 Streifen (10 cm lang) auf ein Backblech mit Backpapier spritzen und 25 Minuten goldbraun backen. Die Ofentür dabei geschlossen lassen.',
            'Auskühlen lassen und längs aufschneiden. Den Pudding mit dem Skyr glatt rühren und die Böden füllen. Die Deckel in die geschmolzene Schokolade tauchen und aufsetzen.'],
  frage='Wie heißen die bei euch: Liebesknochen, Eclairs oder Kaffeestangen?', tags='#liebesknochen #eclairs #kuchenvonfrüher #backen #fitmitkev', name='Liebesknochen (Eclairs) in leicht', menge='10 Stück', emo='🥰',
  prompt="Six elongated German eclairs (Liebesknochen) lying side by side on a white rectangular serving platter"+FORM.replace('dish','platter')+"each one with a golden brown choux pastry, a glossy smooth dark chocolate glaze on top and a very thick layer of pale yellow vanilla cream visible between the two halves, one eclair lying on a small white plate in front cut in half clearly showing the airy choux pastry and the thick vanilla cream inside, no berries, no sprinkles, no powdered sugar, no fork."),
 Reissalat=dict(key='Reissalat', suess=False, hook='Auf jeder Party dabei:', titel=['BUNTER','REISSALAT'], portion='pro Portion', anzahl=6, vs=400,
  zutaten=[Z('200 g','Reis (roh)','reis','reis',200), Z('150 g','Kochschinken','kochschinken','kochschinken',150), Z('150 g','Erbsen (TK)','erbsen','erbsen',150), Z('140 g','Mais (Dose, abgetropft)','mais','mais',140),
           Z('1 Stück','Rote Paprika','rote_paprika','paprika_st',st=1), Z('100 g','Gewürzgurken','gewuerzgurken','gurken',100), Z('250 g','Skyr','skyr','skyr',250), Z('2 TL','Currypulver','currypulver','curry',0)],
  ex=['4 EL Gurkenwasser, 1 TL Senf','2 TL Öl','Salz, Pfeffer'], exnut=[(72,0,0,8)],
  intro='In den Achtzigern stand er auf jeder Feier: Reissalat mit Schinken, Erbsen und Mais. Die Soße kommt hier aus Skyr, Curry und einem Schuss Gurkenwasser statt aus einem ganzen Glas Mayonnaise. Er lässt sich mittags für den Silvesterabend vorbereiten: {k} kcal und {p} g Eiweiß pro Portion statt 400 mit Mayo!',
  schritte=['Den Reis nach Packungsangabe in Salzwasser kochen, abgießen und auf einem Blech ausbreiten, so kühlt er schnell ab. Die Erbsen 2 Minuten mit heißem Wasser übergießen und abtropfen lassen.',
            'Schinken, Paprika und Gewürzgurken klein würfeln.',
            'Skyr mit Gurkenwasser, Senf, Öl und Currypulver glatt rühren und mit Salz und Pfeffer kräftig abschmecken.',
            'Alles mischen und mindestens 30 Minuten im Kühlschrank ziehen lassen. Auf dem Buffet nicht länger als 2 Stunden stehen lassen, den Rest wieder kalt stellen.'],
  frage='Was kam bei euch in den Reissalat: Ananas oder Gurken?', tags='#reissalat #partysalat #silvester #buffet #fitmitkev', name='Bunter Reissalat', menge='6 Portionen', emo='🥳',
  prompt="A round white serving bowl generously filled with a colorful German rice salad (Reissalat): loose cooked white rice with small cubes of pink cooked ham, green peas, yellow sweetcorn, red bell pepper cubes and small green pickled gherkin cubes, everything lightly coated in a creamy pale yellow curry dressing"+FORM.replace('dish','bowl')+"the bowl is completely intact with a clean unbroken rim, a plain spoon lying in front, no pineapple, no mandarins, no lettuce, no parsley, no chicken, no eggs, no bread."),
 BayerischeCreme=dict(key='BayerischeCreme', suess=True, hook='Der Dessert-Klassiker:', titel=['BAYERISCHE','CREME'], portion='pro Portion', anzahl=6, vs=320,
  zutaten=[Z('300 ml','Milch (1,5 %)','milch','milch',300), Z('2 Stück','Eigelb','eigelb','eigelb',st=2), Z('6 Blatt','Gelatine','gelatine','gelatine',10), Z('60 g','Erythrit','erythrit','erythrit',60),
           Z('300 g','Skyr','skyr','skyr',300), Z('100 g','Sahne (30 %)','sahne','sahne',100), Z('250 g','Himbeeren (TK)','himbeeren','himbeeren',250), Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=[], exnut=[],
  intro='Bayerische Creme ist das Dessert für besondere Abende: zart, vanillig und mit fruchtiger Himbeersoße. Hier übernimmt Skyr den größten Teil der Sahne, und sie wird trotzdem schön luftig. Am Vortag gemacht, wird sie am Silvesterabend nur noch gestürzt: {k} kcal und {p} g Eiweiß pro Portion statt 320 mit einem halben Liter Sahne!',
  schritte=['Die Gelatine 5 Minuten in kaltem Wasser einweichen. Die Milch mit der Vanille erhitzen. Eigelb und 40 g Erythrit cremig schlagen, die heiße Milch langsam einrühren.',
            'Alles zurück in den Topf geben und bei kleiner Hitze rühren, bis es leicht andickt (nicht kochen). Die Gelatine ausdrücken und darin auflösen.',
            '20 Minuten abkühlen lassen, dann den Skyr einrühren. Die Sahne steif schlagen und unterheben. In 6 kalt ausgespülte Förmchen füllen und mindestens 4 Stunden kalt stellen.',
            'Die Himbeeren mit dem restlichen Erythrit erwärmen und durch ein Sieb streichen. Die Creme auf Teller stürzen und mit der Soße servieren.'],
  frage='Bayerische Creme: mit Himbeersoße oder mit Schokosoße?', tags='#bayerischecreme #dessert #nachtisch #silvester #fitmitkev', name='Bayerische Creme mit Himbeersoße', menge='6 Portionen', emo='🥰',
  prompt="One small dome-shaped creamy ivory white Bavarian cream dessert (Bayerische Creme) turned out onto a white dessert plate, glossy bright red raspberry sauce poured over the top and running down the sides onto the plate, a few whole raspberries beside it"+FORM.replace('dish','plate')+"a plain teaspoon has taken one small scoop out of the front side clearly showing the smooth airy cream inside, the plate is completely intact with a clean unbroken rim, no glass, no mint, no chocolate, no biscuits, no whipped cream."),
 DjuvecAuflauf=dict(key='DjuvecAuflauf', suess=False, hook='Wie vom Balkan-Grill:', titel=['DJUVEC-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=780,
  zutaten=[Z('400 g','Rinderhack (5 % Fett)','rinderhack','hack',400), Z('180 g','Reis (roh)','reis','reis',180), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('3 EL','Ajvar','ajvar','ajvar',60),
           Z('1 Stück','Rote Paprika','rote_paprika','paprika_st',st=1), Z('100 g','Erbsen (TK)','erbsen','erbsen',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('100 g','Feta light','feta_light','feta',100)],
  ex=['400 ml heiße Gemüsebrühe','2 Zehen Knoblauch, 1 TL Paprikapulver','Salz, Pfeffer'], exnut=[],
  intro='Djuvec-Reis und Hackfleisch gehörten früher zu jedem Besuch beim Balkan-Grill. Hier kommt beides in leicht aus einer Form: Der Reis gart roh in Tomaten und Ajvar mit, obendrauf schmilzt Feta. Du musst danach nur eine Pfanne und eine Form spülen: {k} kcal und {p} g Eiweiß pro Portion statt 780 für Cevapcici mit Djuvec-Reis im Restaurant!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Zwiebel, Paprika und Knoblauch würfeln.',
            'Das Hack in einer beschichteten Pfanne krümelig braten, Zwiebel und Knoblauch 3 Minuten mitbraten und mit Paprikapulver, Salz und Pfeffer würzen.',
            'Den rohen Reis mit Hack, Paprika, Erbsen, Ajvar, passierten Tomaten und der heißen Brühe in einer Auflaufform (20 × 30 cm) mischen und dicht mit Alufolie abdecken. 35 Minuten backen.',
            'Die Folie entfernen, einmal umrühren, den Feta darüberbröseln und 10 Minuten offen weiterbacken.'],
  frage='Was habt ihr beim Balkan-Grill immer bestellt?', tags='#djuvec #djuvecreis #auflauf #familienessen #fitmitkev', name='Djuvec-Auflauf mit Hack', menge='4 Portionen', emo='🤤',
  prompt="A rectangular white ceramic baking dish"+FORM+"filled with baked red Balkan djuvec rice with browned minced beef, green peas and red bell pepper cubes, the top covered with crumbled white feta cheese that is lightly golden, a scoop taken out of the front corner, one portion served on a white plate in front with a plain fork clearly showing the loose red rice, the minced beef, peas and feta, no sausages, no parsley, no salad, no bread."),
 TomateMozzaHaehnchen=dict(key='TomateMozzaHaehnchen', suess=False, hook='Saftig überbacken:', titel=['TOMATE-MOZZARELLA-','HÄHNCHEN'], portion='pro Portion', anzahl=4, vs=560,
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600), Z('4 Stück','Tomaten','frische_tomaten','tomate',320), Z('200 g','Mozzarella light','mozzarella_light','mozzarella',200), Z('200 g','Passierte Tomaten','passierte_tomaten','tomaten',200),
           Z('1 EL','Olivenöl','olivenoel','oel',10), Z('2 Zehen','Knoblauch','knoblauch','knoblauch',0), Z('1 EL','Italienische Kräuter','italienische_kraeuter','oregano',0), Z('1 Bund','Basilikum','basilikum','petersilie',0)],
  ex=['Salz, Pfeffer, 1 TL Paprikapulver'], exnut=[],
  intro='Hähnchen aus dem Ofen, das nicht trocken wird: Die Tomaten und der Mozzarella liegen wie eine Decke obendrauf, darunter bleibt das Fleisch saftig, und in der Form entsteht gleich die Soße. Zehn Minuten vorbereiten, den Rest macht der Ofen: {k} kcal und {p} g Eiweiß pro Portion statt 560 mit normalem Mozzarella und viel Öl!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Hähnchenbrust waagerecht halbieren und mit Salz, Pfeffer und Paprikapulver würzen.',
            'Die passierten Tomaten mit Öl, gepresstem Knoblauch und den Kräutern verrühren, salzen und in eine Auflaufform geben. Das Hähnchen darauflegen.',
            'Tomaten und Mozzarella in Scheiben schneiden, abwechselnd auf das Fleisch legen und leicht pfeffern.',
            '25–30 Minuten backen, bis der Käse goldene Flecken hat und das Fleisch innen durch ist. Mit Basilikum bestreuen.'],
  frage='Was gibt es bei euch dazu: Reis, Nudeln oder Brot?', tags='#hähnchen #tomatemozzarella #ofengericht #familienessen #fitmitkev', name='Tomate-Mozzarella-Hähnchen aus dem Ofen', menge='4 Portionen', emo='🍅',
  prompt="A rectangular white ceramic baking dish"+FORM+"with four chicken breast fillets in red tomato sauce, each fillet topped with overlapping slices of red tomato and melted white mozzarella with golden brown spots, sprinkled with small fresh green basil leaves, one fillet served on a white plate in front cut open clearly showing the juicy white chicken under the melted mozzarella and tomato, a plain fork beside it, no pasta, no rice, no olives, no salad."),
 # Ersatz für Tomate-Mozzarella-Hähnchen (Kev So 27.12., 21:40: ja; zu nah an Airfryer-Rezept 1), gebaut Mo 28.12.
 TortelliniAuflauf=_rep('g105','TortelliniAuflauf',hook='Ohne Nudeltopf:',vs=850,name='Tortellini-Auflauf mit Schinken',menge='4 Portionen, Auflaufform 20 × 30 cm',emo='🧀',
  intro='Zwischen den Feiertagen darf es schnell gehen: Tortellini, Schinken und Erbsen kommen direkt in die Form, eine cremige Tomatensoße darüber, Käse drauf und ab in den Ofen. Die Tortellini garen dort in der Soße, vorkochen musst du nichts, und Sahne braucht es auch keine: {k} kcal und {p} g Eiweiß pro Portion statt 850 für die Sahne-Version!',
  frage='Tortellini: mit Fleisch- oder mit Käsefüllung?',tags='#tortellini #auflauf #ofengericht #familienessen #fitmitkev',
  prompt="siehe NOTIZEN"),
 PizzaZupfbrotBuch=dict(key='PizzaZupfbrotBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['PIZZA-','ZUPFBROT'], portion='pro Stück', anzahl=8, vs=420, fix=(260,15,None,None),
  zutaten=[Z('400 g','Dinkelmehl','dinkelmehl','dinkelmehl',400), Z('250 g','Skyr','skyr','skyr',250), Z('2 EL','Olivenöl','olivenoel','oel',20), Z('1 Päckchen','Backpulver','backpulver','backpulver',0),
           Z('3 EL','Tomatenmark','tomatenmark','tomatenmark',45), Z('100 g','Putenschinken','putenschinken','putenschinken',100), Z('150 g','Mozzarella light','mozzarella_light','mozzarella',150), Z('2 Zehen','Knoblauch','knoblauch','knoblauch',0)],
  ex=['½ TL Salz','1 TL Oregano'], exnut=[],
  intro='Schicht für Schicht Pizza zum Abreißen, mit Skyr-Teig ohne Hefe.',
  schritte=['Mehl, Skyr, 1 EL Olivenöl, Backpulver, 5 EL Wasser und ½ TL Salz zu einem glatten Teig kneten. Dünn zu einem Rechteck ausrollen.',
            'Tomatenmark mit 1 EL Olivenöl, gepresstem Knoblauch und 1 TL Oregano verrühren und auf den Teig streichen. Schinken und Mozzarella fein hacken und darauf verteilen.',
            'Teig in ca. 8 × 8 cm große Quadrate schneiden, aufeinander stapeln und hochkant hintereinander in eine Kastenform mit Backpapier stellen.',
            'Bei 180 °C Ober-/Unterhitze 35–40 Minuten goldbraun backen. Warm zum Abzupfen servieren.'],
  frage='Zupfbrot: mit Schinken oder lieber nur mit Käse?', tags='#zupfbrot #fingerfood #silvester #festtagsküche #fitmitkev', name='Pizza-Zupfbrot', menge='8 Stücke', emo='🍕',
  prompt="A golden brown pull-apart pizza bread loaf made of many upright standing dough squares with red tomato paste, pink turkey ham pieces and melted white mozzarella between the layers, sprinkled with dried oregano, lying on a light wooden board"+FORM.replace('dish','board')+"two layers in front pulled away from the loaf with long melted cheese strings clearly showing the soft crumb and the filling, no salami, no olives, no fresh basil, no dip, no knife."),
 JapanKaesekuchen=_rep('g125','JapanKaesekuchen', hook='Fluffig wie eine Wolke:', tags='#japanischerkäsekuchen #käsekuchen #fluffig #ohneboden #fitmitkev',
  intro='Dieser Käsekuchen zittert, wenn du die Platte auf den Tisch stellst: so luftig wird er durch steif geschlagenes Eiweiß und ein Wasserbad im Ofen. Mit Skyr statt Sahnequark, ohne Butter und ohne Boden: {k} kcal und {p} g Eiweiß pro Stück statt 330 im Café!',
  prompt="A tall round fluffy Japanese cotton cheesecake with a smooth evenly golden brown top standing on a round white cake plate"+FORM.replace('dish','cake plate')+"one wedge-shaped slice cut out and lying on its side on a small white plate in front, clearly showing the very airy pale yellow soft crumb like a cloud, a plain cake fork beside the small plate, no fruit, no sauce, no powdered sugar, no cracks."),
 Cremeschnitten=_rep('g112','Cremeschnitten', hook='Knusper, Creme, Knusper:', ex=['1 TL Vanilleextrakt','1 TL Puder-Erythrit zum Bestäuben'],
  intro='Cremeschnitten wie vom Bäcker: zwei knusprige Platten, dazwischen richtig dick Vanillecreme, obendrauf ein Hauch Puder. Statt Blätterteig und viel Sahne nimmst du Filoteig, Pudding und Skyr: {k} kcal pro Schnitte statt 350!',
  tags='#cremeschnitten #vanillecreme #puddingschnitten #kuchen #fitmitkev',
  prompt="Four rectangular German vanilla cream slices (Cremeschnitten) standing in a row on a white rectangular serving platter"+FORM.replace('dish','platter')+"each slice with a thin crisp golden pastry base, a very thick firm layer of pale yellow vanilla cream and a thin crisp golden pastry lid dusted with white powdered sweetener, one slice in front on a small white plate clearly showing the three layers from the side, a plain cake fork beside it, no berries, no chocolate, no icing."),
 Ameisenkuchen=_rep('g125','Ameisenkuchen', hook='Der mit den Schokopunkten:',
  intro='Ameisenkuchen in leicht: ein heller, lockerer Rührkuchen vom Blech, der innen aussieht, als wären lauter kleine Ameisen hineingekrabbelt. Es sind natürlich Schokoraspeln, und davon richtig viele. Mit Skyr im Teig und Öl statt Butter: {k} kcal und {p} g Eiweiß pro Stück statt 300 für ein Stück mit Butter und Kuvertüre!',
  tags='#ameisenkuchen #blechkuchen #kindergeburtstag #rührkuchen #fitmitkev',
  prompt="Six neat squares of a light golden German sheet cake full of tiny dark chocolate flakes (Ameisenkuchen) arranged in two rows on a white rectangular serving platter"+FORM.replace('dish','platter')+"the top of each square covered with a thin glossy dark chocolate glaze sprinkled with fine dark chocolate shavings, one square lying on its side on a small white plate in front clearly showing the fluffy light crumb with many tiny dark chocolate specks, a plain cake fork beside it, no insects, no cream, no sprinkles, no candles."),
 JuicyLucy=dict(key='JuicyLucy', suess=False, hook='Der Käse steckt im Patty:', titel=['BURGER MIT','KÄSEFÜLLUNG'], portion='pro Burger', anzahl=2, vs=900, fix=(410,40,None,None),
  zutaten=[Z('250 g','Rinderhack (5 % Fett)','rinderhack','hack',250), Z('2 Scheiben','Cheddar light','cheddar_light','kaesescheiben',40), Z('2 Stück','Burgerbrötchen','broetchen','broetchen_st',st=2), Z('2 Blätter','Eisbergsalat','eisbergsalat','eisbergsalat',30),
           Z('1 kleine','Tomate','frische_tomaten','tomate',80), Z('1 Stück','Gewürzgurke','gewuerzgurken','gurken',40), Z('30 g','Skyr','skyr','skyr',30), Z('1½ TL','Senf','senf','senf',8)],
  ex=['½ TL Paprikapulver, Salz, Pfeffer'], exnut=[],
  intro='Juicy Lucy: Der Käse steckt im Patty und läuft beim Reinbeißen heraus. Mit Tomate, Gurke und Skyr-Senf-Soße.',
  schritte=['Hack mit Paprikapulver, Salz und Pfeffer verkneten und zu 4 gleich großen, flachen Patties formen.',
            'Je 1 gefaltete Käsescheibe auf 2 Patties legen, die anderen 2 daraufsetzen und die Ränder sehr gut zusammendrücken.',
            'In einer heißen Pfanne pro Seite 4–5 Minuten braten. Nicht flach drücken.',
            'Skyr mit Senf und einer Prise Salz verrühren. Brötchen kurz anrösten und mit Soße, Salat, Tomate, Gurke und Patty belegen.'],
  frage='Käse im Patty oder obendrauf: Was mögt ihr lieber?', tags='#burger #käse #abendessen #cheeseburger #fitmitkev', name='Burger mit Käsefüllung', menge='2 Portionen', emo='🍔',
  prompt="The same burger as in the reference image standing on a small round white plate, seen slightly from above at a 25 degree angle, the whole plate fully visible, standing slightly right of the center with empty table space on the left and on the right: a soft round golden brown burger bun without any seeds, two thin flat browned beef patties lying directly on top of each other with one slice of orange cheddar cheese melted between them and running down in the middle over the lower patty, below them slices of pickled gherkin, two thick red tomato slices, crisp curly green lettuce and a pale yellow sauce on the bottom half of the bun, no cheese on top of the upper patty, no bacon, no onions, no fries, no ketchup, no sesame seeds, no skewer."),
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
