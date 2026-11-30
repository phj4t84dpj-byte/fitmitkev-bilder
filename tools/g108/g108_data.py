# -*- coding: utf-8 -*-
# G108 – Weihnachtswoche (Kev 30.11., 00:40/00:48): Mo 30.11. ab 13 Uhr süße Plätze weihnachtlich tauschen (13:00, 15:40, 17:00),
# Di 1.12.: 16 süß (14 neue Plätze + 2 feste Protein-Rezepte) + 4 herzhafte Foodporn-Klassiker; Kuchen, Bowls, Plätzchen gleich oft, kein Dessert im Glas.
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g106_data import NUT, PIECE, nut, Z, macros4, P_END, KL, OEL
NUT.setdefault('orange',(47,0.9,9,0.1)); NUT.setdefault('gewuerz_',(0,0,0,0))
TAB='A rectangular baking tray'
BOWL=("A single portion in a small rectangular clear glass baking dish with handles and intact transparent glass walls, seen from the front at a 30 degree angle, "
      "the whole dish with both handles fully visible with empty table space left and right of it, ")
NEU=dict(
 # ---------- MONTAG 30.11. (Tausch ab 13 Uhr) ----------
 WeihnachtsMarmor=dict(key='WeihnachtsMarmor', suess=True, hook='Mit Lebkuchengewürz:', titel=['WEIHNACHTS-','MARMORKUCHEN'], portion='pro Scheibe', anzahl=12, vs=280,
  zutaten=[Z('220 g','Dinkelmehl','dinkelmehl','dinkelmehl',220), Z('3 Stück','Eier','eier','ei',st=3), Z('250 g','Skyr','skyr','skyr',250),
           Z('100 g','Erythrit','erythrit','erythrit',100), Z('50 g','Butter (weich)','butter','butter',50), Z('20 g','Backkakao','backkakao','kakao',20),
           Z('2 TL','Lebkuchengewürz','lebkuchengewuerz','gewuerz_',0), Z('40 g','Zartbitterschokolade','zartbitterschokolade','schokolade',40)],
  ex=['1 Päckchen Backpulver, 3 EL Milch (1,5 %)'], exnut=[(20,1,1.5,0.5)],
  intro='Marmorkuchen, wie ihn alle lieben, nur in der Weihnachtsversion: der helle Teig mit Lebkuchengewürz, der dunkle mit Kakao, obendrauf ein Schokoguss. Mit Skyr statt viel Butter: {k} kcal pro Scheibe statt 280 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Kastenform (25 cm) mit Backpapier auslegen. Butter, Erythrit und Eier schaumig schlagen, den Skyr unterrühren, Mehl, Backpulver und Lebkuchengewürz unterheben.',
            'Den Teig halbieren, unter eine Hälfte Kakao und Milch rühren. Hellen und dunklen Teig abwechselnd in die Form geben und mit einer Gabel spiralförmig durchziehen. 50–55 Minuten backen (Stäbchenprobe).',
            'Die Schokolade schmelzen, über den abgekühlten Kuchen ziehen, fest werden lassen und in 12 Scheiben schneiden.'],
  frage='Marmorkuchen: mit Schokoguss oder mit Puder?', tags='#marmorkuchen #weihnachtsbäckerei #backen #fitmitkev',
  prompt="A loaf of German marble cake on a light wooden board seen from the side at a 30 degree angle, the whole loaf fully visible with empty table space left and right of it, a thin glossy dark chocolate drizzle on top, the front end cut with two thick slices lying in front clearly showing a swirled light golden and dark cocoa brown marble pattern in a soft moist crumb. Nothing else beside the board."+P_END),
 SchokoOrange=dict(key='SchokoOrange', suess=True, hook='Wie Weihnachten:', titel=['SCHOKO-ORANGEN-','KUCHEN'], portion='pro Stück', anzahl=12, vs=350,
  zutaten=[Z('180 g','Dinkelmehl','dinkelmehl','dinkelmehl',180), Z('30 g','Backkakao','backkakao','kakao',30), Z('3 Stück','Eier','eier','ei',st=3),
           Z('200 g','Skyr','skyr','skyr',200), Z('100 g','Erythrit','erythrit','erythrit',100), Z('1 Stück','Bio-Orange (Saft und Abrieb)','orange','orange',150),
           Z('40 g','Butter (weich)','butter','butter',40), Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50)],
  ex=['1 Päckchen Backpulver, 1 Prise Salz'], exnut=[],
  intro='Schokolade und Orange: der Duft von Weihnachten in einem Kuchen. Ein saftiger Schokoteig mit frisch geriebener Orangenschale und Orangensaft, obendrauf Schokoguss und ein paar Zesten. {k} kcal pro Stück statt 350 für ein Stück Schoko-Orangen-Torte!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (24 cm) mit Backpapier auslegen. Die Orange heiß waschen, die Schale abreiben und den Saft auspressen.',
            'Butter, Erythrit und Eier schaumig schlagen, Skyr, Orangensaft und die Hälfte der Schale unterrühren. Mehl, Kakao, Backpulver und Salz unterheben, in die Form füllen und 35–40 Minuten backen.',
            'Die Schokolade schmelzen, auf dem abgekühlten Kuchen verstreichen, mit der restlichen Orangenschale bestreuen und in 12 Stücke schneiden.'],
  frage='Schokolade mit Orange: Liebe oder geht gar nicht?', tags='#schokokuchen #orange #weihnachtsbäckerei #fitmitkev',
  prompt="A round dark chocolate orange cake on a light wooden board seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, a glossy dark chocolate glaze on top sprinkled with fine orange zest, one slice cut out and lying in front showing a moist dark chocolate crumb, one fresh orange cut in half beside the board."+P_END),
 BratapfelBowl=dict(key='BratapfelBowl', suess=True, hook='Nur für dich:', titel=['BRATAPFEL-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=600,
  zutaten=[Z('1 Stück','Apfel','apfel','apfel',st=1), Z('40 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',40), Z('100 g','Skyr','skyr','skyr',100),
           Z('1 Stück','Ei','ei','ei',st=1), Z('10 g','Erythrit','erythrit','erythrit',10), Z('1 TL','Zimt','zimt','gewuerz_',0),
           Z('10 g','Rosinen','rosinen','rosinen',10), Z('10 g','Mandelblättchen','mandelblaettchen','mandelblaettchen',10)],
  ex=['½ TL Backpulver'], exnut=[],
  intro='Bratapfel als warme Bowl nur für dich: unten ein Haferflocken-Skyr-Kuchen, obendrauf Apfelspalten mit Zimt, Rosinen und gerösteten Mandelblättchen, alles zusammen im Ofen gebacken. Duftet wie auf dem Weihnachtsmarkt: {k} kcal und {p} g Eiweiß die ganze Bowl statt 600 für einen Bratapfel mit Vanillesoße!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, Skyr, Ei, Erythrit, Backpulver und die Hälfte vom Zimt verrühren und in eine kleine gefettete Glasform (15 × 10 cm) füllen.',
            'Den Apfel in dünne Spalten schneiden, auf den Teig legen, mit Rosinen, Mandelblättchen und dem restlichen Zimt bestreuen.',
            '20–22 Minuten backen, bis die Mandeln goldbraun sind, und warm löffeln.'],
  frage='Bratapfel: mit Rosinen oder ohne?', tags='#bratapfel #bowl #fitmitkev',
  prompt=BOWL+"a golden baked oat cake inside topped with soft baked apple wedges dusted with cinnamon, a few raisins and toasted golden flaked almonds, one front corner spooned out showing a soft light inside, exactly one plain teaspoon in the dish, a fresh red apple beside the dish."+P_END),
 # ---------- DIENSTAG 1.12. – NEU ----------
 MohnkuchenBlech=dict(key='MohnkuchenBlech', suess=True, hook='Saftig vom Blech:', titel=['MOHNKUCHEN','MIT SKYR'], portion='pro Stück', anzahl=20, vs=380,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('4 Stück','Eier','eier','ei',st=4), Z('1 kg','Skyr','skyr','skyr',1000),
           Z('150 g','Mohn (gemahlen)','mohn','mohn',150), Z('400 ml','Milch (1,5 %)','milch','milch',400), Z('2 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',74),
           Z('150 g','Erythrit','erythrit','erythrit',150), Z('40 g','Butter','butter','butter',40)],
  ex=['1 TL Backpulver'], exnut=[],
  intro='Mohnkuchen vom Blech wie aus der Bäckerei: ein dünner Mürbeteig, darauf eine dicke saftige Mohnschicht und obendrauf eine cremige Skyr-Schicht. Mit Skyr statt Quark und Sahne: {k} kcal pro Stück statt 380 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen. Mehl, Butter, 1 Ei, 30 g Erythrit und Backpulver verkneten und auf ein Blech (30 × 40 cm) mit Backpapier drücken.',
            'Milch mit Mohn und 40 g Erythrit aufkochen, 1 Päckchen Puddingpulver einrühren, kurz köcheln lassen und auf den Boden streichen.',
            'Skyr, 3 Eier, das zweite Puddingpulver und 80 g Erythrit glatt rühren, auf die Mohnschicht streichen und 40–45 Minuten backen. Abkühlen lassen und in 20 Stücke schneiden.'],
  frage='Mohnkuchen: Kindheit pur oder nicht dein Ding?', tags='#mohnkuchen #blechkuchen #backen #fitmitkev',
  prompt=TAB+" with a German poppy seed cheesecake sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, cut into square pieces, a smooth golden pale cream top, two pieces on a small white plate in front clearly showing three layers from the side: a thin golden shortcrust base, a thick dark grey-blue poppy seed layer and a creamy white top layer."+P_END),
 LebkuchenBowl=dict(key='LebkuchenBowl', suess=True, hook='Nur für dich:', titel=['LEBKUCHEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=650,
  zutaten=[Z('40 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',40), Z('100 g','Skyr','skyr','skyr',100), Z('1 Stück','Ei','ei','ei',st=1),
           Z('15 g','Erythrit','erythrit','erythrit',15), Z('1 TL','Lebkuchengewürz','lebkuchengewuerz','gewuerz_',0), Z('5 g','Backkakao','backkakao','kakao',5),
           Z('15 g','Zartbitterschokolade','zartbitterschokolade','schokolade',15), Z('5 Stück','Mandeln','mandeln','mandeln',6)],
  ex=['½ TL Backpulver'], exnut=[],
  intro='Lebkuchen als warme Bowl nur für dich: ein saftiger Haferflocken-Skyr-Kuchen mit Lebkuchengewürz und Kakao, obendrauf geschmolzene Zartbitterschokolade und Mandeln wie auf einem Elisenlebkuchen. {k} kcal und {p} g Eiweiß die ganze Bowl statt 650 für eine Tüte Lebkuchen vom Markt!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, Skyr, Ei, Erythrit, Lebkuchengewürz, Kakao und Backpulver verrühren und in eine kleine gefettete Glasform (15 × 10 cm) füllen.',
            '18–20 Minuten backen und 5 Minuten abkühlen lassen.',
            'Die Schokolade schmelzen, darüberziehen und die Mandeln daraufsetzen.'],
  frage='Lebkuchen: mit oder ohne Schokolade?', tags='#lebkuchen #bowl #fitmitkev',
  prompt=BOWL+"a dark brown spiced gingerbread oat cake inside covered with glossy melted dark chocolate and five whole blanched almonds arranged in a circle on top, one front corner spooned out showing a soft moist dark brown inside, exactly one plain teaspoon in the dish, nothing else beside the dish."+P_END),
 Pfeffernuesse=dict(key='Pfeffernuesse', suess=True, hook='Wie vom Weihnachtsmarkt:', titel=['PFEFFER-','NÜSSE'], portion='pro Stück', anzahl=30, vs=55,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('60 g','Honig','honig','honig',60), Z('1 Stück','Ei','ei','ei',st=1),
           Z('50 g','Erythrit','erythrit','erythrit',50), Z('20 g','Butter','butter','butter',20), Z('2 TL','Lebkuchengewürz','lebkuchengewuerz','gewuerz_',0),
           Z('10 g','Backkakao','backkakao','kakao',10), Z('40 g','Puder-Erythrit','puderzucker','puderery',40)],
  ex=['1 TL Natron, 2 EL Wasser'], exnut=[],
  intro='Pfeffernüsse wie vom Weihnachtsmarkt: kleine weiche Lebkuchenkugeln mit einem weißen Guss. Mit Honig und Erythrit statt viel Zucker: {k} kcal pro Stück statt 55 für eine Pfeffernuss aus der Tüte!',
  schritte=['Honig und Butter leicht erwärmen. Mehl, Erythrit, Kakao, Lebkuchengewürz und Natron mischen, Honigbutter und Ei dazugeben und zu einem glatten Teig kneten. 30 Minuten kalt stellen.',
            'Den Ofen auf 175 °C Ober-/Unterhitze vorheizen. Aus dem Teig 30 kleine Kugeln formen, auf ein Blech mit Backpapier setzen und 12–14 Minuten backen.',
            'Puder-Erythrit mit 2 EL Wasser glatt rühren, die abgekühlten Pfeffernüsse darin wenden und auf einem Gitter trocknen lassen.'],
  frage='Pfeffernüsse: mit weißem Guss oder mit Schokolade?', tags='#pfeffernüsse #weihnachtsplätzchen #weihnachtsbäckerei #fitmitkev',
  prompt="A round white plate piled with small round German Pfeffernüsse spice cookies, each about 3 cm, covered with a thin matte white sugar glaze, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one cookie in front broken open showing a soft dark brown gingerbread inside, a few loose cookies beside the plate."+P_END),
 Haselnussmakronen=dict(key='Haselnussmakronen', suess=True, hook='Wie bei Oma:', titel=['HASELNUSS-','MAKRONEN'], portion='pro Stück', anzahl=30, vs=80,
  zutaten=[Z('3 Stück','Eiweiß','eiweiss','eiweiss',99), Z('200 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',200), Z('80 g','Erythrit','erythrit','erythrit',80),
           Z('30 Stück','Haselnüsse (zum Verzieren)','haselnuesse','haselnuesse',36)],
  ex=['1 Prise Salz, ½ TL Zimt'], exnut=[],
  intro='Haselnussmakronen sind die Plätzchen, die auch die Kleinen mitbacken können: Eiweiß, gemahlene Haselnüsse und Erythrit, mehr braucht es nicht. Außen knusprig, innen weich, obendrauf eine ganze Haselnuss: {k} kcal pro Stück statt 80 für eine Makrone vom Bäcker!',
  schritte=['Den Ofen auf 150 °C Ober-/Unterhitze vorheizen. Das Eiweiß mit dem Salz steif schlagen, dabei das Erythrit einrieseln lassen.',
            'Die gemahlenen Haselnüsse und den Zimt vorsichtig unterheben. Mit zwei Teelöffeln 30 kleine Häufchen auf ein Blech mit Backpapier setzen und in jedes eine Haselnuss drücken.',
            '20–25 Minuten backen, bis sie leicht goldbraun sind, und auf dem Blech abkühlen lassen.'],
  frage='Makronen: Haselnuss oder Kokos?', tags='#makronen #weihnachtsplätzchen #fitmitkev',
  prompt="A round white plate with small golden brown German hazelnut macaroons, each a little rough round mound with one whole hazelnut pressed on top, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one macaroon in front broken in half showing a soft light brown nutty inside, a few whole hazelnuts beside the plate."+P_END),
 KokosSchneebaelle=dict(key='KokosSchneebaelle', suess=True, hook='Ohne Backen:', titel=['KOKOS-','SCHNEEBÄLLE'], portion='pro Stück', anzahl=25, vs=60,
  zutaten=[Z('100 g','Kokosraspel','kokosraspel','kokosraspel',100), Z('200 g','Skyr','skyr','skyr',200), Z('40 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',40),
           Z('30 g','Erythrit','erythrit','erythrit',30), Z('25 Stück','Mandeln','mandeln','mandeln',25)],
  ex=['1 TL Vanilleextrakt'], exnut=[],
  intro='Kokos-Schneebälle ohne Backen, wie die bekannten Pralinen mit der Mandel in der Mitte: Skyr, Kokos und gemahlene Mandeln verkneten, um eine ganze Mandel rollen, in Kokos wälzen, fertig. {k} kcal pro Stück statt 60 für eine Kokospraline aus dem Laden!',
  schritte=['80 g Kokosraspel, Skyr, gemahlene Mandeln, Erythrit und Vanille zu einer formbaren Masse verkneten und 30 Minuten kalt stellen.',
            'Mit feuchten Händen 25 kleine Kugeln formen und in jede eine ganze Mandel drücken.',
            'Die Kugeln in den restlichen Kokosraspeln wälzen und mindestens 1 Stunde kalt stellen. Im Kühlschrank 3 Tage haltbar.'],
  frage='Kokos: Liebling oder geht gar nicht?', tags='#kokos #ohnebacken #weihnachtsplätzchen #fitmitkev',
  prompt="A round white plate with snow white coconut balls about 3 cm, each fully rolled in fine shredded coconut, seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one ball in front cut in half showing a creamy white inside with a whole almond in the center, a few loose coconut flakes on the plate."+P_END),
)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
R=list(NEU.values())

def _rep(mod,key,hook,prompt):
    import importlib.util
    sp=importlib.util.spec_from_file_location(f'{mod}_data',f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,f'/home/claude/fitmitkev-bilder/tools/{mod}'); sp.loader.exec_module(m)
    r=dict([x for x in m.R if x['key']==key][0]); r['hook']=hook; r['prompt']=prompt; r['rep']=mod; r.setdefault('kurz',['–','–','–'])
    return r
REP={
 'Butterstollen':_rep('g92','Butterstollen','Wie aus Dresden:',
   'A German Christmas stollen loaf on a light wooden board seen from the side at a 30 degree angle, the whole loaf fully visible with empty table space left and right of it, thickly dusted with white powdered sweetener, the front end cut with two slices lying in front showing a soft pale yellow crumb studded with dark raisins and chopped almonds. Nothing else beside the board. Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, no text, no packaging, no logos, no fir branches, nothing else on the table, the upper third of the image is plain warm beige background with a few bokeh lights.'),
 'ApfelQuarkbaellchen':_rep('g87','ApfelQuarkbaellchen','Wie vom Weihnachtsmarkt:',
   'A pile of homemade golden-brown baked quark balls rolled in cinnamon sugar on a white plate seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, one ball in front broken in half showing a fluffy pale dough with small soft apple pieces inside. Nothing else beside the plate. Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, no text, no packaging, no logos, no fir branches, nothing else on the table, the upper third of the image is plain warm beige background with a few bokeh lights.'),
 'LebkuchenBlech':_rep('g91','LebkuchenBlech','Saftig wie vom Bäcker:',
   TAB+" with soft German gingerbread (Lebkuchen) sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, a glossy dark chocolate glaze on top and a few chopped almond bits, cut into square pieces, three squares on a small white plate in front, one broken open showing a soft dark brown spiced crumb."+P_END),
 'Marzipan':_rep('g92','Marzipan','Mit Mandelkruste:',
   "A round marzipan cheesecake on a light wooden board seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top golden brown and fully covered with toasted flaked almonds, one slice cut out and lying in front showing a creamy pale filling and a thin golden cookie crumb base."+P_END),
 'HimbeerSkyr':_rep('g91','HimbeerSkyr','Rot wie Weihnachten:',
   "A round vanilla cheesecake on a light wooden board seen from above at a 45 degree angle, the whole cake fully visible with empty table space left and right of it, the top fully covered with a glossy bright red raspberry glaze and a few whole raspberries, one slice cut out and lying in front showing a thick creamy white filling and a thin golden cookie crumb base."+P_END),
 'ApfelStreusel':_rep('g94','ApfelStreusel','Mit Zimtstreuseln:',
   TAB+" with apple crumble cheesecake sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, cut into square pieces, golden cinnamon crumble streusel on top, two pieces on a small white plate in front clearly showing from the side a thin golden base, a thick creamy white cheesecake layer and soft apple slices under the streusel."+P_END),
 'ApfelkuchenBowl':_rep('g91','ApfelkuchenBowl','Warm aus dem Ofen:',
   BOWL+"a golden baked oat cake inside topped with thin fanned apple slices dusted with cinnamon and toasted flaked almonds, one front corner spooned out showing a soft light inside, exactly one plain teaspoon in the dish."+P_END),
 'NougatBowl':_rep('g92','NougatBowl','Mit flüssigem Kern:',
   BOWL+"a dark chocolate hazelnut oat cake inside, the center spooned open showing a molten dark chocolate core running out, a few chopped hazelnuts on top, exactly one plain teaspoon in the dish."+P_END),
 'BiscoffBowl':_rep('g93n','BiscoffBowl','Mit Karamellkeks:',
   BOWL+"a golden cinnamon cake inside with a glossy caramel cookie spread swirl on top and two crumbled caramelized spiced cookies, one front corner spooned out showing a soft light inside, exactly one plain teaspoon in the dish, no wrapper, no logo."+P_END),
 'KirschStreuselBowl':_rep('g95','KirschStreuselBowl','Mit Kirschen und Streuseln:',
   BOWL+"a golden oat cake inside with a layer of dark red sour cherries and golden crumble streusel on top, one front corner spooned out showing the cherry layer and a soft light inside, exactly one plain teaspoon in the dish."+P_END),
 'Dominosteine':_rep('g92','Dominosteine','Selbst gemacht:',
   "A light wooden board with homemade German Dominosteine, small square cubes with a glossy dark chocolate coating arranged in a neat row, seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, two cubes in front cut in half clearly showing three layers from the side: a soft brown gingerbread base, a dark red fruit jelly layer and a pale yellow marzipan layer."+P_END),
 'SmashWrap':_rep('g91','SmashWrap','Der Burger-Trend:',
   "A light wooden board with two folded smash burger tortillas seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, golden crispy toasted wheat tortillas with a thin seared minced beef patty, melted orange cheddar, thin onion rings, pickle slices and a creamy pink burger sauce, one cut in half showing the juicy layers, a small bowl of pickles beside."+P_END),
 'GyrosLasagne':_rep('g94','GyrosLasagne','Die Kombi, die süchtig macht:',
   "A rectangular white ceramic baking dish with gyros lasagne under a bubbly golden brown melted cheese crust, seen from above at a 45 degree angle, both handles fully visible with empty table space left and right of it, one square portion lifted out onto a white plate in front clearly showing layers of pasta sheets, gyros-seasoned chicken strips with onions in red tomato sauce and a thick white creamy layer."+P_END),
 'MacCheese':_rep('g94','MacCheese','Cremig wie im Diner:',
   "A black cast iron pan with creamy macaroni and cheese with small browned chicken pieces under a golden bubbly cheese crust, seen from above at a 45 degree angle, the whole pan with handle fully visible with empty table space left and right of it, one spoonful lifted out with long stretchy melted cheese strings."+P_END),
 'Pide':_rep('g91','Pide','Wie vom Türken:',
   "A long boat-shaped Turkish pide flatbread on a light wooden board seen from above at a 45 degree angle, the whole pide fully visible with empty table space left and right of it, golden crispy folded dough edges brushed shiny, filled with browned minced beef, diced red bell pepper and onion and crumbled white feta, a baked egg with a runny bright yellow yolk in the middle, one piece cut off in front."+P_END),
}
ALLE={**NEU,**REP}

if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']
        for w in ('abnehm','esn ','melly','gta','miracel'): assert w not in txt.lower(), (r['key'],w)
        for z in r['zutaten']: assert os.path.exists(f"/home/claude/fitmitkev-bilder/tools/tiles_orig/{z['tile']}.png"), (r['key'],z['tile'])
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {c:3d}K {f:2d}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
    for k,r in REP.items(): print('REP',k,r['hook'],macros4(r)[0])
    print('ok', len(R), len(REP))
