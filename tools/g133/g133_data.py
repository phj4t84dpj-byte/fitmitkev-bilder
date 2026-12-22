# -*- coding: utf-8 -*-
# G133 – Mi 23.12.2026, Hauptseite: 19 Rezept-Boards im 20er-Raster (16:50 = MW30 „Tausch-Tricks 5: Raclette“).
# Freigabe A (Kev 22.12., 00:51): jeden Tag 3–4 Rezepte mit früherem Treffer → Lasagne (11:55), Pizza-Kartoffeln (18:15), Gebratener Reis (22:45), dazu Eiersalat ohne Mayo (15:25).
#   Getauscht gegen den Treffer-Kalender: Zitronenkuchen ohne Mehl lief schon am 14.12. (frei ab 28.12.), Protein-Pizzabrötchen: fast gleiche Party-Pizzabrötchen am 19.12.
# Lotus-Tiramisu 12:35: Kev hat es am 4. Advent selbst als Heiligabend-Dessert genannt (Reel lief am 6.12., als Bild neu).
# Neu statt „lief schon zweimal ohne Treffer“: Mohnkuchen-Bowl, Milchbrötchen, Last-Minute-Plätzchen, LPG-Kuchen, Weihnachtssalat (Trend-Radar: 5-Minuten-Salat für die Festtafel), Toast-Hawaii-Auflauf,
#   Spekulatius-Mousse, Baumstamm, Herrencreme, Apfel-Crumble, Eierlikörkuchen, Twix-Bowl.
# Zeiten: lange Zeiten nie hervorheben (Kev 22.12., 08:03), nur „In 5 Minuten“ beim Salat.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G133'
NUT.setdefault('spekulatiuscreme',(570,4,57,36)); NUT.setdefault('ananas_dose',(55,0.4,13,0.1)); NUT.setdefault('babyspinat',(23,3,1.5,0.4)); NUT.setdefault('orange_frucht',(47,0.9,9,0.2))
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
_BOWL="A single portion in a small rectangular white ceramic baking dish with two small handles, seen from above at a 45 degree angle, the whole dish with both handles fully visible with empty table space left and right of it, "
NEU=dict(
 MohnkuchenBowl=dict(key='MohnkuchenBowl', suess=True, hook='Nur für dich:', titel=['MOHNKUCHEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=650,
  zutaten=[Z('30 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',30), Z('150 g','Skyr','skyr','skyr',150), Z('1 Stück','Ei','ei','ei',st=1), Z('15 g','Mohn (gemahlen)','mohn','mohn',15),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('8 g','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',8), Z('12 g','Dinkelmehl','dinkelmehl','dinkelmehl',12), Z('5 g','Butter','butter','butter',5)],
  ex=['½ TL Backpulver'], exnut=[],
  intro='Mohn-Streuselkuchen als warme Bowl nur für dich: unten ein weicher Haferflocken-Skyr-Boden, darüber eine cremige Mohnschicht und obendrauf knusprige Streusel. Direkt aus der Auflaufform gelöffelt: {k} kcal und {p} g Eiweiß die ganze Bowl statt 650 für zwei Stücke Mohnstreusel vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, 80 g Skyr, Ei, 10 g Erythrit und Backpulver verrühren und in eine kleine gefettete Auflaufform (15 × 10 cm) geben.',
            '70 g Skyr mit Mohn, Puddingpulver und 5 g Erythrit glatt rühren und auf dem Teig verstreichen.',
            'Mehl, Butter und 5 g Erythrit mit den Fingern zu Streuseln reiben, darüberstreuen und 22 Minuten goldbraun backen. Warm löffeln.'],
  frage='Mohnkuchen: mit Streuseln oder mit Guss?', tags='#mohnkuchen #streuselkuchen #bowl #nurfürdich #fitmitkev', name='Mohnkuchen-Bowl nur für dich', menge='1 Portion, Auflaufform 15 × 10 cm', emo='😍',
  prompt=_BOWL+"a golden baked oat cake inside with a thick dark grey-black creamy poppy seed layer and golden crumble streusel on top, one front corner spooned out clearly showing the soft light cake layer and the dark poppy seed layer, exactly one plain teaspoon in the dish."),
 Milchbroetchen=dict(key='Milchbroetchen', suess=True, hook='Fürs Weihnachtsfrühstück:', titel=['MILCHBRÖTCHEN','OHNE HEFE'], portion='pro Stück', anzahl=8, vs=260,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('200 g','Skyr','skyr','skyr',200), Z('1 Stück','Ei','ei','ei',st=1), Z('60 ml','Milch (1,5 %)','milch','milch',60),
           Z('30 g','Butter (weich)','butter','butter',30), Z('40 g','Erythrit','erythrit','erythrit',40), Z('1 Pck.','Backpulver','backpulver','backpulver',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Weiche, leicht süße Milchbrötchen wie vom Bäcker, nur ohne Hefe und ohne langes Gehen: Der Teig aus Skyr und Dinkelmehl ist schnell geknetet und kommt gleich in den Ofen. {k} kcal und {p} g Eiweiß pro Stück statt 260 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
            'Mehl, Backpulver, Erythrit und Salz mischen. Skyr, Ei, 40 ml Milch, Butter und Vanille zugeben und zu einem glatten Teig kneten.',
            'In 8 Stücke teilen, mit leicht bemehlten Händen zu Brötchen formen und dicht nebeneinander auf das Blech setzen.',
            'Mit der restlichen Milch bestreichen und 18–20 Minuten goldbraun backen. Lauwarm schmecken sie am besten.'],
  frage='Milchbrötchen: mit Butter, mit Marmelade oder pur?', tags='#milchbrötchen #frühstück #ohnehefe #backen #fitmitkev', name='Milchbrötchen ohne Hefe', menge='8 Stück', emo='🥰',
  prompt="A round wooden board"+FORM.replace('dish','board')+"with eight soft round shiny golden brown German sweet milk rolls (Milchbrötchen) sitting close together, one roll torn open in front showing the soft fluffy pale crumb, a small white bowl of red strawberry jam and a small piece of butter on a tiny white plate beside the board."),
 ColaKuchen=_rep('g113','ColaKuchen',hook='Vom Kindergeburtstag:'),
 LastMinutePlaetzchen=dict(key='LastMinutePlaetzchen', suess=True, hook='Nur 4 Zutaten:', titel=['LAST-MINUTE-','PLÄTZCHEN'], portion='pro Stück', anzahl=24, vs=90,
  zutaten=[Z('200 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',200), Z('1 Stück','Ei','ei','ei',st=1), Z('60 g','Erythrit','erythrit','erythrit',60), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=[], exnut=[],
  intro='Die Plätzchendose ist schon leer? Diese Zimt-Mandel-Taler gehen auch einen Tag vor Heiligabend noch: vier Zutaten, eine Schüssel, kein Ausrollen und kein Ausstechen. Außen knusprig, innen weich wie Marzipan: {k} kcal und {p} g Eiweiß pro Stück statt 90 für ein klassisches Mandelplätzchen!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
            'Mandeln, Ei, Erythrit und Zimt mit den Händen zu einem festen Teig verkneten. Wer mag, hält etwas Erythrit zum Wälzen zurück.',
            '24 kleine Kugeln formen, auf das Blech setzen und mit einer Gabel flach drücken, sodass ein Muster entsteht.',
            '10–12 Minuten backen. Die Plätzchen sind frisch aus dem Ofen noch weich und werden beim Abkühlen fest.'],
  frage='Plätzchendose: noch voll oder schon leer? 😄', tags='#plätzchen #lastminute #mandelplätzchen #weihnachtsbäckerei #fitmitkev', name='Last-Minute-Plätzchen aus 4 Zutaten', menge='24 Stück', emo='🍪',
  prompt="A round white plate"+FORM.replace('dish','plate')+"with about sixteen small round golden brown almond cinnamon cookies, each cookie flattened with a clear criss-cross fork pattern on top, slightly cracked edges, dusted with a little cinnamon, one cookie broken in half in front showing the soft moist almond inside, two cinnamon sticks beside the plate."),
 LPGKuchen=dict(key='LPGKuchen', suess=True, hook='Kennt ihr den noch?', titel=['LPG-KUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=350,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('140 g','Erythrit','erythrit','erythrit',140), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('30 g','Backkakao','backkakao','kakao',30),
           Z('900 ml','Milch (1,5 %)','milch','milch',900), Z('2 Pck.','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',74), Z('30 Stück','Butterkekse','butterkekse','butterkeks',st=30), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80)],
  ex=['40 ml neutrales Öl, 1 Päckchen Backpulver','30 g Butter'], exnut=[[330,0,0,37],[222,0.2,0.2,25]],
  intro='Den LPG-Kuchen kennen viele noch aus der Kindheit im Osten: ein saftiger Schokoboden, eine dicke Schicht Vanillecreme, darauf Butterkekse und ein glänzender Schokoguss. Bei mir mit Pudding aus fettarmer Milch und nur 30 g Butter statt eines ganzen Stücks: {k} kcal und {p} g Eiweiß pro Stück statt 350 für das Original!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Eier mit 90 g Erythrit 3 Minuten schaumig schlagen, Öl und 100 ml Milch unterrühren. Mehl, Kakao und Backpulver kurz unterheben, auf das Blech streichen und 15 Minuten backen. Auskühlen lassen.',
            'Puddingpulver mit 50 g Erythrit und etwas Milch glatt rühren, die übrige Milch aufkochen (3 EL für den Guss zurückhalten), Pulver einrühren und 1 Minute köcheln. Die Butter unterrühren und die Creme lauwarm auf den Boden streichen.',
            'Die Butterkekse dicht an dicht auflegen. Schokolade mit 3 EL Milch schmelzen, darüberstreichen und den Kuchen am besten über Nacht kalt stellen, dann sind die Kekse weich. In 20 Stücke schneiden.'],
  frage='LPG-Kuchen: Wer hat den früher auch gegessen?', tags='#lpgkuchen #blechkuchen #ostalgie #backen #fitmitkev', name='LPG-Kuchen vom Blech', menge='20 Stücke, Backblech', emo='😍',
  prompt="A rectangular sheet cake cut into squares on a light wooden board"+FORM.replace('dish','board')+"clear layers visible from the side: a dark brown chocolate sponge base, a thick pale yellow vanilla custard cream layer, one layer of rectangular golden butter biscuits, and a thin glossy dark chocolate glaze on top, one square slice on a small white plate in front clearly showing all four layers."),
 Weihnachtssalat=dict(key='Weihnachtssalat', suess=False, hook='In 5 Minuten fertig:', titel=['WEIHNACHTS-','SALAT'], portion='pro Portion', anzahl=4, vs=450,
  zutaten=[Z('150 g','Babyspinat','blattspinat','babyspinat',150), Z('2 Stück','Orangen','orange','orange_frucht',300), Z('120 g','Feta light','feta_light','feta',120), Z('40 g','Haselnüsse','haselnuesse','haselnuesse',40),
           Z('½ Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=0.5), Z('2 EL','Preiselbeeren (Glas)','preiselbeeren','preiselbeeren',40), Z('1 TL','Senf','senf','senf',5), Z('2 EL','Olivenöl','olivenoel','oel',20)],
  ex=['Saft von ½ Zitrone','Salz, Pfeffer'], exnut=[[5,0,1,0]],
  intro='Ein Salat, der auf der Festtafel auffällt und kaum Arbeit macht: Babyspinat, saftige Orangen, cremiger Feta und geröstete Haselnüsse, dazu ein Dressing aus Preiselbeeren und Senf. In 5 Minuten steht die Schüssel auf dem Tisch: {k} kcal und {p} g Eiweiß pro Portion statt 450 für einen Waldorfsalat mit Mayo und Sahne!',
  schritte=['Die Haselnüsse in einer Pfanne ohne Fett kurz rösten und grob hacken.',
            'Die Orangen mit dem Messer schälen und in Scheiben schneiden, die Zwiebel in feine Ringe. Den Spinat waschen und trocken schleudern.',
            'Preiselbeeren, Senf, Olivenöl, Zitronensaft, Salz und Pfeffer verrühren.',
            'Spinat, Orangen und Zwiebel in eine Schüssel geben, Feta darüberbröseln, mit den Nüssen bestreuen und das Dressing erst am Tisch darübergeben.'],
  frage='Salat an Weihnachten: Vorspeise oder lieber zum Braten?', tags='#weihnachtssalat #salat #weihnachtsessen #schnellerezepte #fitmitkev', name='Weihnachtssalat in 5 Minuten', menge='4 Portionen', emo='🥗',
  prompt="A large round white ceramic salad bowl"+FORM.replace('dish','bowl')+"filled with a festive winter salad: fresh dark green baby spinach leaves, round bright orange slices without peel, crumbled white feta cheese, roughly chopped roasted hazelnuts, thin red onion rings and small red lingonberries drizzled over the top, a small white jug with red lingonberry dressing beside the bowl."),
 Lasagne=_rep('g97','Lasagne',hook='Für die ganze Familie:'),
 LotusTiramisu=dict(key='LotusTiramisu', suess=True, hook='Das Heiligabend-Dessert:', titel=['LOTUS-','TIRAMISU'], portion='pro Stück', anzahl=12, vs=450,
  zutaten=[Z('29 Stück','Karamellkekse (Lotus)','karamellkekse','karamellkeks',st=29), Z('500 g','Magerquark','magerquark','quark',500), Z('500 g','Skyr','skyr','skyr',500), Z('100 g','Karamellkeks-Creme (Lotus)','spekulatiuscreme','karamellkekscreme',100),
           Z('150 ml','Kalter Kaffee','espresso','espresso',150), Z('60 g','Erythrit','erythrit','erythrit',60), Z('2 EL','Milch (für den Guss)','milch','milch',30)],
  ex=[], exnut=[],
  intro='Am 4. Advent hab ich euch erzählt, dass ich an ein Lotus-Tiramisu für Heiligabend denke. Hier ist es: Karamellkekse, kurz in Kaffee getaucht, dazwischen dicke Creme und obendrauf ein glänzender Guss aus Lotus-Creme. Ohne Backen und am Vortag fertig, mit Quark und Skyr statt Mascarpone und Sahne: {k} kcal und {p} g Eiweiß pro Stück statt rund 450 für das klassische Lotus-Tiramisu!',
  schritte=['Quark, Skyr, 50 g Karamellkeks-Creme und Erythrit glatt rühren.',
            '12 Kekse nacheinander kurz in den kalten Kaffee tauchen und in eine Auflaufform (ca. 16 × 24 cm) legen. Die Hälfte der Creme darauf verstreichen.',
            'Noch einmal 12 getauchte Kekse darauflegen und mit der restlichen Creme bedecken.',
            'Die restlichen 50 g Karamellkeks-Creme mit 2 EL Milch kurz erwärmen, über die Creme gießen und die Form schwenken, bis die Oberfläche glatt ist.',
            '3 Kekse obenauf legen, 2 Kekse zerbröseln und als Rand darüberstreuen. Mindestens 4 Stunden, am besten über Nacht, kalt stellen und in 12 Stücke teilen.'],
  frage='Was gibt es bei euch an Heiligabend zum Nachtisch?', tags='#lotustiramisu #tiramisu #weihnachtsdessert #ohnebacken #fitmitkev', name='Lotus-Tiramisu aus der Form', menge='12 Stücke, Auflaufform ca. 16 × 24 cm', emo='🤤',
  prompt="A rectangular white ceramic baking dish with a layered no-bake tiramisu dessert"+FORM+"the top is a smooth glossy caramel brown glaze with three plain rectangular caramel biscuits lying in a row on it and a border of fine biscuit crumbs along the edges, one portion lifted out onto a small white plate in front clearly showing the layers of coffee-soaked brown biscuits and thick white cream under the glossy caramel top, a plain fork beside the plate."),
 ToastHawaiiAuflauf=dict(key='ToastHawaiiAuflauf', suess=False, hook='Kindheit aus dem Ofen:', titel=['TOAST-HAWAII-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=700,
  zutaten=[Z('8 Scheiben','Vollkorntoast','toastbrot','toast',200), Z('150 g','Kochschinken','kochschinken','kochschinken',150), Z('200 g','Ananas (Dose)','ananas','ananas_dose',200), Z('120 g','Reibekäse light','reibekaese_light','reibekaese',120),
           Z('3 Stück','Eier','eier','ei',st=3), Z('250 ml','Milch (1,5 %)','milch','milch',250), Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100), Z('8 Stück','Kirschen (Glas)','sauerkirschen','kirschen',40)],
  ex=['Salz, Pfeffer, Muskat, ½ TL Paprikapulver'], exnut=[],
  intro='Toast Hawaii gab es früher bei jedem Kindergeburtstag. Hier kommt er als Auflauf für alle auf einmal: Toast, Schinken und Ananas geschichtet, mit Eiermilch übergossen und mit Käse goldbraun überbacken. {k} kcal und {p} g Eiweiß pro Portion statt 700 für zwei klassische Toasts mit Butter und Gouda!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) leicht fetten.',
            'Die Ananas (im eigenen Saft) gut abtropfen lassen. Die Toastscheiben diagonal halbieren und mit Schinken und Ananas dachziegelartig in die Form schichten.',
            'Eier, Milch, Frischkäse, Muskat, Paprikapulver, Salz und Pfeffer verquirlen und gleichmäßig darübergießen. 10 Minuten ziehen lassen.',
            'Mit dem Käse bestreuen und 25 Minuten goldbraun backen. Zum Schluss die Kirschen daraufsetzen.'],
  frage='Toast Hawaii: Liebe oder gar nicht dein Fall?', tags='#toasthawaii #auflauf #kindheit #familienessen #fitmitkev', name='Toast-Hawaii-Auflauf', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍍',
  prompt="A rectangular white ceramic baking dish with a golden baked casserole made of overlapping toast triangles"+FORM+"between the toast slices pink cooked ham and yellow pineapple pieces are clearly visible, covered with golden brown bubbling melted cheese, eight dark red cherries on top, one portion already on a white plate in front with a fork, stretchy melted cheese."),
 SpekulatiusMousse=dict(key='SpekulatiusMousse', suess=True, hook='Aus nur 4 Zutaten:', titel=['SPEKULATIUS-','MOUSSE'], portion='pro Schälchen', anzahl=4, vs=420,
  zutaten=[Z('500 g','Skyr','skyr','skyr',500), Z('60 g','Spekulatiuscreme','spekulatiuscreme','spekulatiuscreme',60), Z('4 Stück','Spekulatius','spekulatius','spekulatius',st=4), Z('20 g','Erythrit','erythrit','erythrit',20)],
  ex=[], exnut=[],
  intro='Ein Dessert, das nach Weihnachten schmeckt und fast keine Arbeit macht: Skyr und Spekulatiuscreme, luftig aufgeschlagen, obendrauf knusprige Spekulatius-Brösel. Ohne Sahne, ohne Ei und gut am Vortag vorzubereiten: {k} kcal und {p} g Eiweiß pro Schälchen statt 420 mit Sahne und Mascarpone!',
  schritte=['Die Spekulatiuscreme 20 Sekunden in der Mikrowelle oder im warmen Wasserbad weich werden lassen.',
            'Skyr und Erythrit mit dem Mixer 2 Minuten luftig aufschlagen, dann 50 g der weichen Creme unterrühren.',
            'In 4 Schälchen füllen, die restliche Creme in dünnen Fäden darüberziehen und mindestens 1 Stunde kalt stellen.',
            'Die Spekulatius grob zerbröseln und erst kurz vor dem Essen darüberstreuen, dann bleiben sie knusprig.'],
  frage='Spekulatius: ins Dessert oder lieber pur zum Kaffee?', tags='#spekulatius #mousse #weihnachtsdessert #ohnebacken #fitmitkev', name='Spekulatius-Mousse aus 4 Zutaten', menge='4 Schälchen', emo='🤎',
  prompt="Two small round white ceramic bowls filled with thick airy light caramel-beige spiced mousse with a smooth swirled top, thin drizzles of caramel brown cookie cream and coarse brown spekulatius biscuit crumbs on top, seen from above at a 45 degree angle, both bowls fully visible with empty table space left and right of them, a teaspoon has taken one scoop out of the front bowl showing the airy mousse, two thin flat rectangular embossed spekulatius biscuits beside the bowls, no glasses, no jars."),
 Eiersalat=_rep('g93','Eiersalat',hook='Fürs Weihnachtsfrühstück:',frage='Eiersalat: aufs Brötchen oder pur aus der Schüssel?'),
 Baumstamm=dict(key='Baumstamm', suess=True, hook='Der Star am Kaffeetisch:', titel=['WEIHNACHTS-','BAUMSTAMM'], portion='pro Scheibe', anzahl=12, vs=350,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('110 g','Erythrit','erythrit','erythrit',110), Z('80 g','Dinkelmehl','dinkelmehl','dinkelmehl',80), Z('20 g','Backkakao','backkakao','kakao',20),
           Z('400 g','Skyr','skyr','skyr',400), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100), Z('50 ml','Milch (1,5 %)','milch','milch',50)],
  ex=['1 TL Backpulver','1 Päckchen Sofort-Gelatine','etwas Puder-Erythrit für den Schnee'], exnut=[],
  intro='Eine Biskuitrolle, die aussieht wie ein verschneiter Baumstamm: lockerer Schokoteig, weiße Creme und außen Schokolade mit Rinden-Muster, das du einfach mit der Gabel ziehst. Mit Skyr statt Buttercreme: {k} kcal und {p} g Eiweiß pro Scheibe statt 350 vom Bäcker!',
  schritte=['Den Ofen auf 190 °C Ober-/Unterhitze vorheizen. Eier mit 80 g Erythrit 5 Minuten sehr schaumig schlagen, Mehl, Kakao und Backpulver vorsichtig unterheben.',
            'Auf ein Blech mit Backpapier streichen (ca. 30 × 35 cm) und 9–10 Minuten backen. Sofort auf ein feuchtes Tuch stürzen, das Papier abziehen, mit dem Tuch aufrollen und auskühlen lassen.',
            'Skyr, Frischkäse und 30 g Erythrit glatt rühren, die Sofort-Gelatine einrühren. Den Biskuit abrollen, mit der Creme bestreichen, wieder aufrollen und 1 Stunde kalt stellen.',
            'Schokolade mit der Milch schmelzen, etwas abkühlen lassen und die Rolle damit bestreichen. Mit einer Gabel Rillen wie Baumrinde ziehen und mit Puder-Erythrit bestäuben. In 12 Scheiben schneiden.'],
  frage='Weihnachtskaffee: Kuchen, Torte oder Plätzchen?', tags='#baumstamm #biskuitrolle #weihnachtskuchen #schokolade #fitmitkev', name='Weihnachts-Baumstamm (Biskuitrolle)', menge='12 Scheiben', emo='🎄',
  prompt="A long white rectangular serving plate with a chocolate yule log cake (Biskuitrolle)"+FORM.replace('dish','plate')+"covered in dark chocolate with clear bark-like grooves made with a fork, dusted with a little powdered sugar like snow, the front end cut off showing a clean spiral of dark chocolate sponge and thick white cream, one round slice lying flat in front showing the spiral, no figurines, no decorations, no leaves."),
 Herrencreme=dict(key='Herrencreme', suess=True, hook='Das Festtags-Dessert:', titel=['HERRENCREME','WIE BEI OMA'], portion='pro Schälchen', anzahl=4, vs=390,
  zutaten=[Z('500 ml','Milch (1,5 %)','milch','milch',500), Z('1 Pck.','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('40 g','Erythrit','erythrit','erythrit',40), Z('250 g','Skyr','skyr','skyr',250),
           Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50)],
  ex=['2 EL Rum oder ein paar Tropfen Rum-Aroma'], exnut=[[65,0,0,0]],
  intro='Herrencreme durfte bei Oma an keinem Feiertag fehlen: feine Vanillecreme mit einem Schuss Rum und vielen Schokoladenstückchen. Bei mir macht Skyr sie cremig statt einem Becher Sahne: {k} kcal und {p} g Eiweiß pro Schälchen statt 390 für das Original! Für Kinder nimmst du einfach Rum-Aroma oder lässt es weg.',
  schritte=['Puddingpulver mit Erythrit und 5 EL kalter Milch glatt rühren. Die übrige Milch aufkochen, das Pulver einrühren und 1 Minute köcheln.',
            'Den Pudding mit Frischhaltefolie direkt auf der Oberfläche abkühlen lassen, so bildet sich keine Haut.',
            'Die Schokolade fein hacken. Den kalten Pudding mit dem Mixer cremig rühren, Skyr und Rum unterrühren.',
            'Drei Viertel der Schokolade unterheben, in 4 Schälchen füllen und mit der restlichen Schokolade bestreuen. Bis zum Servieren kalt stellen.'],
  frage='Herrencreme: Kennt ihr die noch von früher?', tags='#herrencreme #dessert #weihnachtsdessert #omasrezepte #fitmitkev', name='Herrencreme wie bei Oma', menge='4 Schälchen', emo='😋',
  prompt="Two small round white ceramic bowls filled with thick pale yellow vanilla cream dessert (German Herrencreme) with many small dark chocolate shavings and chopped chocolate pieces folded in and sprinkled on top, seen from above at a 45 degree angle, both bowls fully visible with empty table space left and right of them, a teaspoon has taken one scoop out of the front bowl showing the creamy inside with chocolate pieces, a few pieces of dark chocolate beside the bowls, no glasses, no jars."),
 PizzaKartoffeln=_rep('g99','PizzaKartoffeln'),
 SchweinefiletBuch=dict(key='SchweinefiletBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['SCHWEINEFILET','IM SPECKMANTEL'], portion='pro Portion', anzahl=4, vs=700, fix=(395,50,None,None),
  zutaten=[Z('800 g','Schweinefilet','schweinefilet','schweinefilet',800), Z('8 Scheiben','Frühstücksspeck','speck','speck_x',0), Z('600 g','Grüne Bohnen','gruene_bohnen','bohnen_gruen',600), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',200), Z('200 ml','Gemüsebrühe','gemuesebruehe','bruehe',200), Z('1 TL','Senf','senf','senf',5), Z('1 TL','Speisestärke','speisestaerke','speisestaerke',5)],
  ex=['1 EL grüner Pfeffer (eingelegt)','1 TL Öl','Salz, Pfeffer'], exnut=[],
  intro='Zartes Schweinefilet im knusprigen Speckmantel, dazu grüne Bohnen und eine Pfeffer-Rahmsoße mit Kochcreme.',
  schritte=['Schweinefilets salzen, pfeffern und jeweils mit 4 Scheiben Speck umwickeln.',
            'In einer Pfanne mit Öl rundum anbraten, dann bei 180 °C Ober-/Unterhitze 15–18 Minuten im Ofen garen (Kerntemperatur 60–63 °C). 5 Minuten ruhen lassen.',
            'Bohnen in Salzwasser 8–10 Minuten garen.',
            'In der Pfanne die gewürfelte Zwiebel glasig dünsten. Mit Brühe ablöschen, Kochcreme, grünen Pfeffer und Senf dazugeben und 5 Minuten köcheln. Stärke mit 2 EL Wasser verrühren und einrühren.',
            'Filet in Scheiben schneiden und mit Bohnen und Pfeffer-Rahmsoße servieren.'],
  frage='Weihnachtsessen: Braten, Ente oder Filet?', tags='#schweinefilet #speckmantel #weihnachtsessen #festessen #fitmitkev', name='Schweinefilet im Speckmantel mit Pfeffer-Rahmsoße', menge='4 Portionen', emo='🎄',
  prompt="A large oval white ceramic serving plate"+FORM.replace('dish','plate')+"with two roasted pork tenderloins wrapped in crispy golden brown bacon slices, one of them cut into thick round slices showing the tender slightly pink juicy meat, a pile of bright green cooked green beans beside the meat, creamy light beige pepper sauce with green peppercorns poured partly over the slices, a small white jug with more creamy pepper sauce beside the plate."),
 ApfelCrumble=dict(key='ApfelCrumble', suess=True, hook='Warm aus dem Ofen:', titel=['APFEL-CRUMBLE','AUS 5 ZUTATEN'], portion='pro Portion', anzahl=6, vs=400,
  zutaten=[Z('5 Stück','Äpfel','aepfel','apfel',st=5), Z('120 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',120), Z('50 g','Butter (kalt)','butter','butter',50), Z('50 g','Erythrit','erythrit','erythrit',50), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Wenn das ganze Haus nach Apfel und Zimt duftet: weiche Apfelstücke unter einer dicken Schicht knuspriger Haferstreusel. Fünf Zutaten, eine Form, und es klappt auch, wenn du sonst nie backst. {k} kcal pro Portion statt 400 für den Crumble mit viel Butter und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen.',
            'Die Äpfel entkernen, in kleine Stücke schneiden und mit 1 TL Zimt und 20 g Erythrit in einer Auflaufform (20 × 30 cm) mischen.',
            'Haferflocken, 30 g Erythrit, 1 TL Zimt und Salz mischen, die kalte Butter in Stückchen zugeben und mit den Fingern zu Streuseln reiben.',
            'Die Streusel über die Äpfel geben und 25–30 Minuten backen, bis sie goldbraun sind und die Äpfel am Rand blubbern.'],
  frage='Apfel-Crumble: pur, mit Vanillesoße oder mit Eis?', tags='#apfelcrumble #apfel #zimt #dessert #fitmitkev', name='Apfel-Crumble aus 5 Zutaten', menge='6 Portionen, Auflaufform 20 × 30 cm', emo='🍎',
  prompt="A rectangular white ceramic baking dish with a warm apple crumble"+FORM+"soft baked apple pieces with bubbling cinnamon juice visible at the edge, covered with a thick golden brown crunchy oat crumble topping, one portion scooped out onto a small white plate in front showing the soft apple pieces under the crumble, a plain spoon beside the plate, one fresh red apple and a cinnamon stick beside the dish."),
 Eierlikoerkuchen=dict(key='Eierlikoerkuchen', suess=True, hook='Wie bei Oma:', titel=['EIERLIKÖR-','KUCHEN'], portion='pro Stück', anzahl=16, vs=330,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('120 g','Erythrit','erythrit','erythrit',120), Z('200 ml','Eierlikör','eierlikoer','eierlikoer',200), Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),
           Z('200 g','Skyr','skyr','skyr',200), Z('60 ml','Neutrales Öl','oel','oel',55), Z('1 Pck.','Backpulver','backpulver','backpulver',0), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 EL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Der Eierlikörkuchen aus der Gugelhupfform gehört für viele zum Weihnachtskaffee dazu: saftig, goldgelb und am zweiten Tag sogar noch besser. Skyr ersetzt drei Viertel vom Öl, der Eierlikör bleibt: {k} kcal und {p} g Eiweiß pro Stück statt 330 für Omas Original!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Gugelhupfform fetten und mit Mehl ausstäuben.',
            'Eier mit Erythrit und Vanille 4 Minuten schaumig schlagen. Eierlikör, Skyr und Öl unterrühren.',
            'Mehl und Backpulver mischen und kurz unterheben, bis ein glatter Teig entsteht.',
            'In die Form füllen und 45 Minuten backen (Stäbchenprobe). 10 Minuten in der Form ruhen lassen, stürzen und nach dem Abkühlen mit Puder-Erythrit bestäuben.'],
  frage='Eierlikör: im Kuchen oder lieber pur?', tags='#eierlikörkuchen #gugelhupf #omasrezepte #weihnachtskaffee #fitmitkev', name='Eierlikörkuchen wie bei Oma', menge='16 Stücke, Gugelhupfform', emo='🥰',
  prompt="A round white cake plate with a golden yellow bundt cake (Gugelhupf)"+FORM.replace('dish','plate')+"evenly browned crust dusted with powdered sugar, two slices cut and slightly pulled forward showing the moist bright yellow fluffy crumb, one slice on a small white plate in front."),
 TwixBowl=dict(key='TwixBowl', suess=True, hook='Nur für dich:', titel=['TWIX-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=620,
  zutaten=[Z('35 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',35), Z('130 g','Skyr','skyr','skyr',130), Z('1 Stück','Ei','ei','ei',st=1), Z('10 g','Erythrit','erythrit','erythrit',10),
           Z('25 g','Datteln (weich)','datteln','datteln',25), Z('12 g','Zartbitterschokolade','zartbitterschokolade','schokolade',12), Z('1 Stück','Butterkeks','butterkekse','butterkeks',st=1)],
  ex=['½ TL Backpulver','1 Prise Salz'], exnut=[],
  intro='Keks, Karamell und Schokolade, nur eben als warme Bowl: unten ein weicher Haferkuchen, darüber eine Karamellcreme aus Datteln und Skyr, obendrauf geschmolzene Schokolade und knusprige Keksstücke. {k} kcal und {p} g Eiweiß die ganze Bowl statt 620 für zwei Stücke Karamell-Shortbread vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, 100 g Skyr, Ei, Erythrit und Backpulver verrühren, in eine kleine gefettete Auflaufform (15 × 10 cm) geben und 18 Minuten backen.',
            'Die Datteln 5 Minuten in heißem Wasser einweichen, abgießen und mit 30 g Skyr und einer Prise Salz fein pürieren. Das schmeckt wie Karamell.',
            'Die Karamellcreme auf den warmen Kuchen streichen, die Schokolade schmelzen und darüberlaufen lassen. Den Keks zerbrechen und darüberstreuen.'],
  frage='Twix: links oder rechts zuerst? 😄', tags='#twix #bowl #nurfürdich #karamell #fitmitkev', name='Twix-Bowl nur für dich', menge='1 Portion, Auflaufform 15 × 10 cm', emo='😋',
  prompt=_BOWL+"a golden baked oat cake inside with a thick smooth caramel brown cream layer on top, covered with glossy melted dark chocolate and a few broken golden butter biscuit pieces, one front corner spooned out clearly showing the soft light cake, the caramel layer and the dark chocolate on top, exactly one plain teaspoon in the dish."),
 GebratenerReis=_rep('g96','GebratenerReis'),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
NUT.setdefault('speck_x',(0,0,0,0))
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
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
PLURAL={'Milchbroetchen','LastMinutePlaetzchen','PizzaKartoffeln'}
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '') for k,v in ALLE.items()}
ORDER={}
_ob=os.path.join(_D,'order_best.json')
if os.path.exists(_ob): ORDER.update({k:v for k,v in _j.load(open(_ob)).items() if v})
# --- G133: Feinschliff der Wiederholer ---
_l=ALLE['Lasagne']; _l['intro']='Lasagne schmeckt der ganzen Familie und lässt sich gut am Vortag vorbereiten: Bolognese aus magerem Hack, statt Béchamel eine Skyr-Ei-Creme, obendrauf Mozzarella light. Goldbraun überbacken und richtig sättigend: {k} kcal und {p} g Eiweiß pro Portion statt 750 für die Lasagne im Restaurant!'
_l['tags']='#lasagne #auflauf #familienessen #hackfleisch #fitmitkev'
_g=ALLE['GebratenerReis']; _g['intro']='Gebratener Reis wie vom Asia-Imbiss, nur ohne Fett-Schwimmbad: Reis vom Vortag mit Hähnchen, Ei, Erbsen und Karotten scharf anbraten, Sojasauce dazu, fertig. Alles aus einer Pfanne: {k} kcal und {p} g Eiweiß pro Portion statt 750 für die Box vom Imbiss!'
_g['tags']='#gebratenerreis #asiaimbiss #hähnchen #einfacherezepte #fitmitkev'
_e=ALLE['Eiersalat']; _e['intro']='Eiersalat fürs Frühstück an den Feiertagen, ganz ohne einen Löffel Mayonnaise: cremig durch Skyr und Frischkäse, würzig durch Senf, Gewürzgurken und Schnittlauch. Am Vorabend gemacht, schmeckt er morgens noch besser: {k} kcal und {p} g Eiweiß pro Portion statt 480 für die gleiche Portion mit Mayo!'
_e['tags']='#eiersalat #frühstück #brunch #ohnemayo #fitmitkev'
ALLE['ColaKuchen']['prompt']=ALLE['ColaKuchen']['prompt'].replace(', a small plain glass of dark cola without ice beside the board','')
NAME.update({'Lasagne':'Lasagne in leicht','PizzaKartoffeln':'Pizza-Kartoffeln aus dem Ofen','GebratenerReis':'Gebratener Reis mit Hähnchen','Eiersalat':'Eiersalat ohne Mayo','ColaKuchen':'Cola-Kuchen vom Blech'})
MENGE.update({'Lasagne':'6 Portionen, Auflaufform 20 × 30 cm','Eiersalat':'4 Portionen','PizzaKartoffeln':'4 Portionen, Auflaufform 20 × 30 cm','GebratenerReis':'4 Portionen'})
EMO.update({'Lasagne':'🤤','Eiersalat':'🥚','PizzaKartoffeln':'🍕','GebratenerReis':'😋'})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
for _r in ALLE.values():
    _w=[t for t in _r["tags"].split() if t!="#fitmitkev"][:4]
    if "#abnehmen" in _w: _w.remove("#abnehmen")
    _r["tags"]=" ".join(_w+["#fitmitkev"])
    assert 4<=len(_r["tags"].split())<=5, (_r["key"],_r["tags"])
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']+_r['hook']).lower()
    assert 'ohne zucker' not in _t and 'zuckerfrei' not in _t and 'abnehm' not in _t and 'usa' not in _t.split() and 'gta' not in _t and 'konditor' not in _t, _r['key']
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, nothing else on the table, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish')
    if 'Homemade, standing' not in _r['prompt']:
        _p=_r['prompt'].rstrip()
        if 'fully visible' not in _p: _p=_p.rstrip('.')+', the whole dish fully visible with empty table space left and right of it.'
        _r['prompt']=_p+_SUF
    assert 'glass' not in _r['prompt'].lower().replace('no glasses','').replace('no glass',''), _k
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor') if w in t]
        print(f"{k:22s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
