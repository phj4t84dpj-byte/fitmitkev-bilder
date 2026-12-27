import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G142"
NUT.setdefault('camembert_light',(215,23,0.5,13)); NUT.setdefault('lebkuchen',(390,6,68,10)); NUT.setdefault('sekt',(75,0.2,1.5,0)); NUT.setdefault('raclette',(345,24,0.5,27.5))
NUT.setdefault('rinderhuefte',(115,22,0,3))
NUT.setdefault('schinkenwuerfel',(125,21,1,4))      # magere Schinkenwürfel
PIECE.setdefault('goetterspeise_beutel',(12,(40,9,0.5,0)))
NUT.setdefault('schweineschnitzel',(106,22.5,0,1.9)); NUT.setdefault('pfirsiche_dose',(55,0.5,12.5,0.1))
NUT.setdefault('nougat',(540,6,57,31)); NUT.setdefault('erdnuesse',(590,27,8,49)); NUT.setdefault('blumenkohl',(25,2,2.3,0.3)); NUT.setdefault('kasseler',(125,21,0.5,4.5)); NUT.setdefault('schupfnudeln',(165,4.5,34,1)); NUT.setdefault('pistazien',(580,20,18,46))
NUT.setdefault('karamellsosse',(300,1,68,2.5))
_META={}
# Bildaufträge für Z-Image (tools/hfbild/hf_bild.py): nur beschreiben, was zu sehen ist, nie „no …“
_HE=(" The food stands in the lower right part of the picture and fills only the lower half of the picture. The whole upper half of the picture shows only a plain warm beige wall with a few very soft golden light spots. The left third of the picture shows only the empty light wooden table and the plain wall. "
 "Photographed from slightly above from about one and a half meters away, light natural wooden table, warm natural daylight, shallow depth of field, professional food photography, realistic, appetizing, homemade look.")
_ZB="One single portion dessert in a small rectangular white ceramic baking dish with two small handles, the white rim is clean and intact all around. A plain teaspoon has taken one scoop out of the front corner and rests in the dish, the opening shows the layers inside: "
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
 ZitronenBowl=_rep('g110','ZitronenBowl', hook='Frisch ins neue Jahr:', tags='#zitronenkuchen #bowl #nurfürdich #zitrone #fitmitkev',
  intro='Saftiger Zitronenkuchen mit dickem Zitronenguss, nur für dich allein: außen goldgelb, innen weich, und obendrauf eine glatte weiße Schicht, die beim ersten Löffel knackt. Gerührt wird in einer einzigen Schüssel, nach 25 Minuten steht er vor dir: {k} kcal und {p} g Eiweiß die ganze Bowl statt 550 für zwei Stücke Zitronenkuchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Das Ei mit 15 g Erythrit schaumig schlagen, Skyr, Zitronenabrieb und 1 EL Zitronensaft unterrühren, dann Mehl, gemahlene Mandeln und Backpulver unterheben.',
            'In eine kleine gefettete Auflaufform (15 × 10 cm) füllen, 18–20 Minuten backen und abkühlen lassen.',
            '10 g Erythrit fein mahlen, mit 1–2 TL Zitronensaft zu einem dicken Guss rühren und über den Kuchen ziehen.'],
  z=_ZB+"a soft golden yellow lemon sponge cake covered with a thick shiny white lemon icing. Fine yellow lemon zest is sprinkled on top, half a lemon lies beside the dish."+_HE),
 KleeBroetchen=dict(key='KleeBroetchen', suess=True, hook='Fürs Neujahrsfrühstück:', titel=['GLÜCKSKLEE-','BRÖTCHEN'], portion='pro Stück', anzahl=8, vs=260,
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('250 g','Skyr','skyr','skyr',250), Z('1 Stück','Ei','ei','ei',st=1), Z('40 g','Erythrit','erythrit','erythrit',40),
           Z('30 g','Butter (weich)','butter','butter',30), Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('2 EL','Milch (1,5 %)','milch','milch',20)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[],
  intro='Ein bisschen Glück zum Frühstück: Vier kleine Teigkugeln backen zu einem Kleeblatt zusammen, außen goldbraun, innen weich wie ein Milchbrötchen. Sie brauchen keine Hefe und keine Gehzeit, und jeder zupft sich zuerst ein Blatt ab: {k} kcal und {p} g Eiweiß pro Stück statt 260 für ein Milchbrötchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen. Mehl, Backpulver, Erythrit und Salz mischen.',
            'Skyr, Ei, Butter und Vanille dazugeben und zu einem glatten Teig kneten. In 8 Stücke teilen und aus jedem mit bemehlten Händen 4 gleich große Kugeln formen.',
            'Je 4 Kugeln dicht aneinander als Kleeblatt auf das Blech setzen und mit Milch bestreichen.',
            '18–20 Minuten goldbraun backen und lauwarm servieren.'],
  frage='Was kommt bei euch aufs Neujahrsbrötchen: Butter, Marmelade oder Käse?', tags='#brötchen #neujahr #ohnehefe #frühstück #fitmitkev', name='Glücksklee-Brötchen ohne Hefe', menge='8 Stück', emo='🍀',
  z="Four homemade golden brown four-leaf clover rolls on a round white plate, seen from above. Every roll is a small square cluster of exactly four round shiny dough balls that touch each other and are baked together, so that it looks like a flower with four round petals and a deep cross-shaped fold in the middle. The rolls lie flat next to each other and fill the plate. One of the balls in front is pulled off and shows the soft fluffy white crumb."+_HE),
 HimbeerSkyr=_rep('g108','HimbeerSkyr', hook='Cremig mit Himbeerspiegel:', tags='#skyrkuchen #himbeeren #käsekuchen #backen #fitmitkev',
  intro='Cremiger Vanille-Skyr-Kuchen mit einem fruchtigen Himbeerspiegel auf einem dünnen Keksboden. Angerührt ist er in 10 Minuten, den Rest erledigen Ofen und Kühlschrank. Am besten backst du ihn heute und schneidest ihn morgen an: {k} kcal und {p} g Eiweiß pro Stück statt 400 für ein Stück Himbeer-Sahne-Torte!',
  z="A round homemade baked vanilla cheesecake on a flat white cake plate, its side is smooth, pale cream-colored and even. The whole top is covered with a smooth glossy bright red raspberry glaze, a few whole fresh raspberries lie in the middle. One wedge-shaped slice stands on a small white plate in front and shows a very thin golden biscuit crumb base, a high smooth creamy white filling and the glossy red raspberry layer on top. A fork lies on the plate."+_HE),
 BauernfruehstueckBuch=dict(key='BauernfruehstueckBuch', suess=False, hook='Alles aus einer Pfanne:', titel=['BAUERN-','FRÜHSTÜCK'], portion='pro Portion', anzahl=2, vs=None, fix=(470,33,None,None),
  zutaten=[Z('500 g','Kartoffeln (gekocht)','kartoffeln','kartoffeln',500), Z('5 Stück','Eier','eier','ei',st=5), Z('100 g','Putenschinken','putenschinken','putenschinken',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('1 TL','Öl','oel_zum_braten','oel',4), Z('½ Bund','Schnittlauch','schnittlauch','schnittlauch',0)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Bratkartoffeln mit Ei, Putenschinken und Zwiebel aus einer Pfanne.',
  schritte=['Kartoffeln in Scheiben schneiden und in einer großen beschichteten Pfanne im Öl goldbraun braten.',
            'Zwiebel und Schinken würfeln und 3 Minuten mitbraten.',
            'Eier mit Salz und Pfeffer verquirlen, darübergießen und bei mittlerer Hitze stocken lassen, dabei leicht umrühren.',
            'Mit Schnittlauchröllchen bestreuen.'],
  tipp='Mit kalten Kartoffeln vom Vortag werden die Scheiben knusprig. Wende sie erst, wenn die Unterseite braun ist.',
  frage='Bauernfrühstück: mit Gewürzgurke oder ohne?', tags='#bauernfrühstück #bratkartoffeln #neujahr #pfannengericht #fitmitkev', name='Bauernfrühstück', menge='2 Portionen', emo='🍳',
  z="A black round frying pan with a black handle stands in the right two thirds of the picture, filled with a German farmer's breakfast (Bauernfruehstueck): golden brown crispy fried potato slices are baked into softly set yellow egg like a thick rustic potato omelette, with small browned cubes of light pink ham and golden fried onion pieces between them, sprinkled with fresh chopped green chives. Potatoes and egg are one mixed dish. A wooden spatula lifts one portion at the front edge of the pan."+_HE),
 MozartBowl=dict(key='MozartBowl', suess=True, hook='Zum Neujahrskonzert:', titel=['MOZARTKUGEL-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=750,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('10 g','Dinkelmehl','dinkelmehl','dinkelmehl',10), Z('10 g','Backkakao','backkakao','kakao',10), Z('30 ml','Milch (1,5 %)','milch','milch',30),
           Z('20 g','Erythrit','erythrit','erythrit',20), Z('200 g','Skyr','skyr','skyr',200), Z('20 g','Marzipanrohmasse','marzipanrohmasse','marzipan',20), Z('10 g','Nuss-Nougat-Creme','nuss_nougat_creme','nougat',10)],
  ex=['1 TL gehackte Pistazien','1 TL Vanilleextrakt, ½ TL Backpulver, 1 Prise Salz'], exnut=[(29,1,0.9,2.3)],
  intro='Im Fernsehen läuft das Neujahrskonzert, und auf deinem Schoß steht die passende Bowl dazu: unten ein lauwarmer Schokoboden, darauf eine dicke Vanillecreme und obendrauf Marzipan, Nougat und Pistazien, genau wie in der Mozartkugel. {k} kcal und {p} g Eiweiß hat die ganze Bowl statt 750 für zwei Stücke Mozart-Torte!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Kakao, Milch, 10 g Erythrit, Backpulver und Salz direkt in einer kleinen Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und 10 Minuten abkühlen lassen.',
            'Skyr, das restliche Erythrit und Vanille cremig rühren und dick auf dem Boden verstreichen.',
            'Das Marzipan zu 6 kleinen Kugeln rollen und daraufsetzen. Die Nougatcreme kurz erwärmen, einen Teil der Kugeln damit überziehen und alles mit den Pistazien bestreuen.'],
  frage='Mozartkugel: im Ganzen oder Schicht für Schicht?', tags='#mozartkugel #bowl #nurfürdich #marzipan #fitmitkev', name='Mozartkugel-Bowl nur für dich', menge='1 Bowl, kleine Auflaufform 15 × 10 cm', emo='🎻',
  z=_ZB+"a dark brown chocolate sponge at the bottom and a very thick smooth white vanilla cream on top. On the cream lie five small round smooth pale beige marzipan balls, glossy brown nougat cream is drizzled over them and they are sprinkled with chopped green pistachios."+_HE),
 FruehstuecksPizza=dict(key='FruehstuecksPizza', suess=False, hook='Katerfrühstück vom Blech:', titel=['FRÜHSTÜCKS-','PIZZA'], portion='pro Portion', anzahl=4, vs=780,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('200 g','Skyr','skyr','skyr',200), Z('4 Stück','Eier','eier','ei',st=4), Z('100 g','Kochschinken (mager)','kochschinken','kochschinken',100),
           Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100), Z('80 g','Käse light (gerieben)','reibekaese_light','reibekaese',80), Z('150 g','Kleine Tomaten','frische_tomaten','tomate',150), Z('2 TL','Backpulver','backpulver','backpulver',0)],
  ex=['½ Bund Schnittlauch','Salz, Pfeffer'], exnut=[],
  intro='War die Nacht lang, darf das Frühstück ruhig später kommen: knuspriger Skyr-Teig, cremiger Frischkäse, Schinken, Tomaten und vier Eier, die direkt auf der Pizza backen. Du stehst zehn Minuten in der Küche, den Rest macht der Ofen: {k} kcal und {p} g Eiweiß pro Portion statt 780 für die Pizza vom Lieferdienst!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Mehl, Backpulver, ½ TL Salz und Skyr zu einem glatten Teig kneten und auf Backpapier zu einem Rechteck (30 × 25 cm) ausrollen.',
            'Mit Frischkäse bestreichen, mit Schinkenstreifen, halbierten Tomaten und Käse belegen und 8 Minuten vorbacken.',
            'Vier kleine Mulden in den Belag drücken, in jede ein Ei schlagen und weitere 8–10 Minuten backen, bis das Eiweiß fest ist.',
            'Mit Pfeffer und Schnittlauch bestreuen, in vier Stücke schneiden und heiß servieren.'],
  frage='Nach einer langen Nacht: herzhaft oder süß?', tags='#frühstückspizza #katerfrühstück #neujahr #skyrteig #fitmitkev', name='Frühstücks-Pizza mit Ei', menge='4 Portionen, 1 Blech', emo='🍳',
  z="A rectangular homemade breakfast pizza on a light wooden board: a golden brown crispy edge, a creamy white base with melted cheese, strips of pink boiled ham, halved small red tomatoes and four baked fried eggs with shiny golden yolks on top, sprinkled with chopped green chives. One square piece with an egg is cut off and lies on a small white plate in front."+_HE),
 RacletteAuflauf=dict(key='RacletteAuflauf', suess=False, hook='Raclette übrig?', titel=['RACLETTE-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=800,
  zutaten=[Z('800 g','Kartoffeln (gekocht)','kartoffeln','kartoffeln',800), Z('150 g','Raclette-Käse','kaesescheiben','raclette',150), Z('150 g','Kochschinken (mager)','kochschinken','kochschinken',150), Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',200),
           Z('1 Stück','Rote Paprika','rote_paprika','paprika',150), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('4 Stück','Gewürzgurken','gewuerzgurken','gurken',120), Z('100 ml','Milch (1,5 %)','milch','milch',100)],
  ex=['1 TL Paprikapulver, Muskat, Salz, Pfeffer','½ Bund Schnittlauch'], exnut=[],
  intro='Von gestern sind noch Käse, Kartoffeln und Schinken da? Ab in eine Form damit. Die Kartoffeln saugen die Soße auf, der Raclette-Käse zerläuft obendrauf, und die Gürkchen bringen den Biss. In fünf Minuten ist alles geschichtet: {k} kcal und {p} g Eiweiß pro Portion statt 800 für Raclette mit allem Drum und Dran!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Kartoffeln in dicke Scheiben, Paprika und Zwiebel in Streifen, den Schinken in Würfel und die Gurken in Scheiben schneiden.',
            'Kartoffeln, Paprika, Zwiebel und Schinken in eine Auflaufform (20 × 30 cm) geben und mischen.',
            'Kochcreme, Milch, Paprikapulver, Muskat, Salz und Pfeffer verrühren und darübergießen. Mit den Gurken und dem Raclette-Käse belegen.',
            '25 Minuten backen, bis der Käse goldbraun zerläuft. Mit Schnittlauch bestreuen.'],
  frage='Was bleibt bei euch nach dem Raclette immer übrig?', tags='#raclette #resteverwertung #auflauf #kartoffeln #fitmitkev', name='Raclette-Auflauf aus Resten', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🧀',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim stands in the right two thirds of the picture, filled with thick round slices of cooked potatoes, small cubes of pale pink boiled ham and red bell pepper strips in a creamy light sauce, covered with bubbling golden brown melted raclette cheese, a few round slices of green pickled gherkin and chopped green chives. A large silver serving spoon lifts one portion out of the front corner of the dish, long strings of melted cheese hang from the spoon."+_HE),
 Muschelnudeln=dict(key='Muschelnudeln', suess=False, hook='Cremig gefüllt, überbacken:', titel=['GEFÜLLTE','MUSCHELNUDELN'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('200 g','Große Muschelnudeln','muschelnudeln','nudeln',200), Z('300 g','Rinderhack (5 % Fett)','rinderhack','hack',300), Z('300 g','Körniger Frischkäse','huettenkaese','huettenkaese',300), Z('500 g','Passierte Tomaten','passierte_tomaten','tomaten',500),
           Z('200 g','Blattspinat (TK)','blattspinat','spinat',200), Z('125 g','Mozzarella light','mozzarella_light','mozzarella',125), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('30 g','Parmesan','parmesan','parmesan',30)],
  ex=['2 Zehen Knoblauch','1 EL Italienische Kräuter, Salz, Pfeffer'], exnut=[],
  intro='Große Muschelnudeln sind zum Füllen gemacht: innen Hackfleisch, körniger Frischkäse und Spinat, drumherum Tomatensoße, obendrauf zerlaufener Mozzarella. Sieht nach viel Arbeit aus, dabei füllst du sie in zehn Minuten mit dem Löffel: {k} kcal und {p} g Eiweiß pro Portion statt 850 mit Ricotta, Sahne und viel Käse!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Nudeln in Salzwasser bissfest kochen und abgießen. Den Spinat auftauen und gut ausdrücken.',
            'Hack und Zwiebelwürfel in einer beschichteten Pfanne krümelig braten, den Spinat kurz mitbraten. Körnigen Frischkäse unterheben und mit Salz und Pfeffer würzen.',
            'Tomaten mit gepresstem Knoblauch, Kräutern, Salz und Pfeffer verrühren und in eine Auflaufform (20 × 30 cm) geben. Die Nudeln füllen und mit der Öffnung nach oben hineinsetzen.',
            'Mit zerzupftem Mozzarella und Parmesan bestreuen und 20 Minuten goldbraun überbacken.'],
  frage='Muschelnudeln: mit Hack oder nur mit Spinat und Käse?', tags='#muschelnudeln #pasta #auflauf #abendessen #fitmitkev', name='Gefüllte Muschelnudeln aus dem Ofen', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='😋',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim stands in the right two thirds of the picture, filled with about twelve large jumbo pasta shells lying open side up in red tomato sauce. Every shell is generously filled with browned minced meat, white cottage cheese and green spinach and covered with golden brown melted mozzarella. One shell in front lies on a large silver serving spoon that rests on the rim of the dish."+_HE),
 SnickersKuchen=dict(key='SnickersKuchen', suess=True, hook='Der Riegel als Kuchen:', titel=['SNICKERS-KUCHEN','VOM BLECH'], portion='pro Stück', anzahl=16, vs=420,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('3 Stück','Eier','eier','ei',st=3), Z('110 g','Erythrit','erythrit','erythrit',110), Z('600 g','Skyr','skyr','skyr',600),
           Z('60 g','Erdnussmus','erdnussmus','erdnussmus',60), Z('60 g','Gesalzene Erdnüsse','erdnuesse','erdnuesse',60), Z('100 g','Karamellsoße','karamellsosse','karamellsosse',100), Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60)],
  ex=['200 g Frischkäse light','30 g Backkakao','6 Blatt Gelatine, 1 Päckchen Backpulver, 2 EL Öl'], exnut=[tuple(x*2 for x in NUT['frischkaese']),tuple(x*0.3 for x in NUT['kakao']),(34,8.5,0,0),(180,0,0,20)],
  intro='Snickers-Kuchen hat alles, was der Riegel auch hat: unten Schokoboden, darauf eine dicke Erdnusscreme, dann Karamell, gesalzene Erdnüsse und Schokolade. Nur liegt er nicht so schwer im Magen, denn die Creme ist fast nur Skyr: {k} kcal und {p} g Eiweiß pro Stück statt 420 für ein Stück Snickers-Torte!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eier mit 60 g Erythrit 3 Minuten schaumig schlagen, 100 g Skyr und das Öl unterrühren, Mehl, Kakao und Backpulver unterheben. In einer Backform (30 × 20 cm) 18 Minuten backen und auskühlen lassen.',
            'Die Gelatine einweichen. 500 g Skyr, Frischkäse, Erdnussmus und 50 g Erythrit glatt rühren. Die Gelatine auflösen, erst 3 EL Creme einrühren, dann alles vermischen.',
            'Auf dem Boden verstreichen und mindestens 2 Stunden kalt stellen.',
            'Die Karamellsoße darauf verteilen und mit den gehackten Erdnüssen bestreuen. Die Schokolade schmelzen, in dünnen Streifen darüberziehen und in 16 Stücke schneiden.'],
  frage='Snickers: pur, aus dem Kühlschrank oder als Kuchen?', tags='#snickerskuchen #erdnuss #blechkuchen #karamell #fitmitkev', name='Snickers-Kuchen vom Blech', menge='1 Form 30 × 20 cm, 16 Stücke', emo='🥜',
  z="Square pieces of a layered sheet cake: a dark brown moist chocolate sponge at the bottom, a very thick light beige peanut cream layer in the middle, on top a thin layer of golden caramel with chopped roasted peanuts and thin stripes of dark chocolate. One big square piece stands on a small white plate in the foreground and shows the clean layers from the side. Directly behind it four more pieces stand close together on a flat white rectangular plate. A fork lies on the front plate."+_HE),
 StachelbeerBaiser=dict(key='StachelbeerBaiser', suess=True, hook='Der vom Kaffeeklatsch:', titel=['STACHELBEER-','BAISER-KUCHEN'], portion='pro Stück', anzahl=16, vs=300,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('4 Stück','Eier','eier','ei',st=4), Z('60 g','Butter (weich)','butter','butter',60), Z('130 g','Erythrit','erythrit','erythrit',130),
           Z('100 g','Skyr','skyr','skyr',100), Z('390 g','Stachelbeeren (Glas)','stachelbeeren','stachelbeeren_glas',390), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('350 ml','Milch (1,5 %)','milch','milch',350)],
  ex=['2 TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Stachelbeer-Baiser stand früher auf jeder Kaffeetafel, dann hat ihn irgendwie jeder vergessen. Dabei passt alles zusammen: ein weicher Boden, Vanillepudding mit säuerlichen Stachelbeeren und obendrauf luftiges Baiser. Zeit, dass er wieder auf den Tisch kommt: {k} kcal und {p} g Eiweiß pro Stück statt 300 mit viel Butter und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. 3 Eier trennen. Butter und 40 g Erythrit cremig rühren, das ganze Ei, die Eigelbe und den Skyr unterrühren, dann Mehl, Backpulver und 50 ml Milch.',
            'In einer mit Backpapier ausgelegten Form (30 × 20 cm) verstreichen und 15 Minuten backen.',
            'Puddingpulver mit 300 ml Milch und 40 g Erythrit aufkochen, die abgetropften Stachelbeeren unterheben und auf dem Boden verteilen.',
            'Das Eiweiß mit Salz und 50 g Erythrit steif schlagen, wellig daraufstreichen und 12–15 Minuten goldbraun backen. Auskühlen lassen und in 16 Stücke schneiden.'],
  frage='Stachelbeeren: Liebt ihr sie, oder ziehen sie euch alles zusammen?', tags='#stachelbeerkuchen #baiser #blechkuchen #nostalgie #fitmitkev', name='Stachelbeer-Baiser vom Blech', menge='1 Form 30 × 20 cm, 16 Stücke', emo='😍',
  z="Square pieces of a layered German gooseberry sheet cake: a light yellow sponge at the bottom, a thick layer of creamy yellow vanilla pudding full of whole pale green gooseberries in the middle and a high wavy white meringue with golden brown toasted peaks on top. One big square piece stands on a small white plate in the foreground and shows the layers from the side. Directly behind it four more pieces stand close together on a flat white rectangular plate. A fork lies on the front plate."+_HE),
 Handbrot=_rep('g109','Handbrot', hook='Ohne Hefe, ohne Wartezeit:', tags='#handbrot #skyrteig #ohnehefe #snack #fitmitkev', name='Handbrot mit Käse und Schinken',
  intro='Außen knusprig, innen zerlaufener Käse und Schinken, obendrauf ein Klecks Schmand mit Schnittlauch: Handbrot schmeckt am besten, wenn es noch dampft. Der Teig besteht aus Skyr und Mehl, du kannst ihn sofort füllen: {k} kcal und {p} g Eiweiß pro Stück statt 520 für ein Handbrot vom Stand!',
  z="A light wooden board with five golden brown filled bread pockets (German Handbrot), each about twelve centimeters long with two diagonal cuts on top through which melted golden cheese and small pink ham cubes peek out. One piece in front is torn open and shows the soft inside with long strings of melted cheese and ham cubes, a dollop of white sour cream with chopped green chives lies on top of it."+_HE),
 NougatMousse=_rep('g128','NougatMousse', hook='In 5 Minuten fertig:', tags='#nougat #mousse #dessert #schnellerezepte #fitmitkev',
  zutaten=[Z('500 g','Skyr','skyr','skyr',500), Z('50 g','Nuss-Nougat-Creme','nuss_nougat_creme','nougat',50), Z('15 g','Backkakao','backkakao','kakao',15), Z('30 g','Erythrit','erythrit','erythrit',30)],
  z="Two small round white porcelain dessert bowls stand close together in the right half of the picture, filled with smooth velvety milk-chocolate brown nougat mousse with a softly swirled creamy surface, in the middle of each bowl lies a shiny dollop of dark brown nut nougat cream. In the front bowl a silver teaspoon with one scoop of creamy smooth mousse rests on the rim."+_HE),
 BlumenkohlAuflauf=dict(key='BlumenkohlAuflauf', suess=False, hook='Mit richtig viel Käse:', titel=['BLUMENKOHL-','HACK-AUFLAUF'], portion='pro Portion', anzahl=4, vs=700,
  zutaten=[Z('1 Stück','Blumenkohl (800 g)','blumenkohl','blumenkohl',800), Z('500 g','Rinderhack (5 % Fett)','rinderhack','hack',500), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150),
           Z('120 g','Käse light (gerieben)','reibekaese_light','reibekaese',120), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('2 Zehen','Knoblauch','knoblauch','knoblauch',0), Z('2 TL','Paprikapulver','paprikapulver','paprikapulver',0)],
  ex=['½ Bund Petersilie, Muskat, Salz, Pfeffer'], exnut=[],
  intro='Blumenkohl kann so viel mehr als Beilage: Hier versinkt er in einer cremigen Hacksoße mit Tomaten und Frischkäse, obendrauf eine dicke Käseschicht. Danach fragt keiner mehr nach Kartoffeln, und der Teller ist trotzdem richtig voll: {k} kcal und {p} g Eiweiß pro Portion statt 700 mit gemischtem Hack und Sahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Blumenkohl in Röschen teilen, 5 Minuten in Salzwasser kochen und gut abtropfen lassen.',
            'Hack und Zwiebelwürfel in einer beschichteten Pfanne krümelig braten. Gepressten Knoblauch und Paprikapulver kurz mitrösten.',
            'Tomaten und Frischkäse einrühren, 5 Minuten köcheln lassen und mit Muskat, Salz und Pfeffer würzen.',
            'Den Blumenkohl in eine Auflaufform (20 × 30 cm) geben, die Soße darauf verteilen, mit dem Käse bestreuen und 25 Minuten goldbraun überbacken. Mit Petersilie bestreuen.'],
  frage='Blumenkohl: überbacken oder mit Butter und Bröseln?', tags='#blumenkohl #hackfleisch #auflauf #abendessen #fitmitkev', name='Blumenkohl-Hack-Auflauf', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🤤',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim stands in the right two thirds of the picture, filled up to the rim with cauliflower florets in a thick creamy orange-red minced meat sauce, completely covered with a thick layer of bubbling golden brown melted cheese and a little chopped parsley. A large silver serving spoon lifts one portion out of the front corner of the dish: a white cauliflower floret with creamy minced meat sauce, long strings of melted cheese hang from the spoon."+_HE),
 SchupfnudelAuflauf=dict(key='SchupfnudelAuflauf', suess=False, hook='Bringt Glück im neuen Jahr:', titel=['SCHUPFNUDEL-','AUFLAUF'], portion='pro Portion', anzahl=4, vs=750,
  zutaten=[Z('500 g','Schupfnudeln (Kühlregal)','schupfnudeln','schupfnudeln',500), Z('500 g','Sauerkraut','sauerkraut','sauerkraut',500), Z('200 g','Kasseler (ohne Knochen)','kasseler','kasseler',200), Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',200),
           Z('100 g','Käse light (gerieben)','reibekaese_light','reibekaese',100), Z('1 Stück','Apfel','apfel','apfel',st=1), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('1 TL','Öl','oel_zum_braten','oel',4)],
  ex=['1 TL Paprikapulver, ½ TL Kümmel, Salz, Pfeffer','½ Bund Petersilie'], exnut=[],
  intro='Wer an Neujahr Sauerkraut isst, dem geht das Geld nicht aus: So heißt es in vielen Familien bis heute. Hier kommt es mit goldbraunen Schupfnudeln, Kasseler und einem Apfel in eine Form, obendrauf zerläuft der Käse. Glück hin oder her, satt werdet ihr auf jeden Fall: {k} kcal und {p} g Eiweiß pro Portion statt 750 mit Speck und Sahne!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Zwiebel, Kasseler und Apfel in Würfel schneiden.',
            'Die Schupfnudeln im Öl 5 Minuten goldbraun braten. Zwiebel und Kasseler dazugeben und 3 Minuten mitbraten.',
            'Das Sauerkraut ausdrücken, mit Apfel, Paprikapulver und Kümmel untermischen und alles in eine Auflaufform (20 × 30 cm) geben.',
            'Die Kochcreme mit Salz und Pfeffer würzen, darübergießen, mit dem Käse bestreuen und 25 Minuten goldbraun überbacken. Mit Petersilie bestreuen.'],
  frage='Was muss es bei euch an Neujahr unbedingt zu essen geben?', tags='#schupfnudeln #sauerkraut #neujahr #auflauf #fitmitkev', name='Schupfnudel-Auflauf mit Sauerkraut', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍀',
  z="One single large white rectangular ceramic casserole dish with a smooth complete white rim stands in the right two thirds of the picture, filled up to the rim with many small golden brown fried potato dumplings, each one as long as a little finger with two pointed ends (German Schupfnudeln), mixed with pale sauerkraut and small cubes of pink smoked pork, covered with bubbling golden brown melted cheese and a little chopped parsley. A large silver serving spoon lifts one portion out of the front corner of the dish, long strings of melted cheese hang from the spoon."+_HE),
 Curry=_rep('g98','Curry', hook='In 25 Minuten fertig:', tags='#hähnchencurry #curry #reis #abendessen #fitmitkev',
  z="A round deep white plate filled with chicken curry and rice: on the left side tender pieces of chicken breast, red bell pepper strips and green peas in plenty of smooth creamy bright golden orange curry sauce, on the right side a mound of fluffy white rice. A fork rests on the edge of the plate."+_HE),
 KirschVersunken=dict(key='KirschVersunken', suess=True, hook='Einer geht immer:', titel=['VERSUNKENER','KIRSCHKUCHEN'], portion='pro Stück', anzahl=16, vs=300,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('4 Stück','Eier','eier','ei',st=4), Z('60 g','Butter (weich)','butter','butter',60), Z('200 g','Skyr','skyr','skyr',200),
           Z('100 g','Erythrit','erythrit','erythrit',100), Z('350 g','Sauerkirschen (Glas)','sauerkirschen','sauerkirschen_glas',350), Z('40 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',40), Z('1 Päckchen','Backpulver','backpulver','backpulver',0)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz','1 TL Puder-Erythrit zum Bestäuben'], exnut=[],
  intro='Versunkener Kirschkuchen ist der Kuchen für alle Tage: Du verteilst die Kirschen auf dem Teig, und beim Backen verschwinden sie von ganz allein darin. Heraus kommt ein weicher, saftiger Blechkuchen, der auch am dritten Tag noch schmeckt: {k} kcal und {p} g Eiweiß pro Stück statt 300 für ein Stück vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Backform (30 × 20 cm) mit Backpapier auslegen. Die Kirschen gut abtropfen lassen.',
            'Butter und Erythrit cremig rühren, die Eier einzeln unterrühren, dann Skyr und Vanille.',
            'Mehl, Mandeln, Backpulver und Salz mischen, kurz unterheben und den Teig in der Form verstreichen.',
            'Die Kirschen darauf verteilen und 35 Minuten goldbraun backen. Auskühlen lassen, mit Puder-Erythrit bestäuben und in 16 Stücke schneiden.'],
  frage='Kirschkuchen: pur oder mit einem Klecks Sahne?', tags='#kirschkuchen #blechkuchen #kirschen #backen #fitmitkev', name='Versunkener Kirschkuchen vom Blech', menge='1 Form 30 × 20 cm, 16 Stücke', emo='🍒',
  z="A homemade German cherry sheet cake in a rectangular dark metal baking pan lined with white baking paper, the pan stands in the right half of the picture: a thick soft golden yellow sponge with many whole dark red sour cherries sunken into it, the golden brown top is lightly dusted with white powder. The cake is cut into big squares. One square piece is lifted out of the front right corner with a silver cake server and shows the fluffy yellow crumb with dark red cherries from the side."+_HE),
 Muesliriegel=dict(key='Muesliriegel', suess=True, hook='Für die erste Arbeitswoche:', titel=['MÜSLIRIEGEL','SELBST GEMACHT'], portion='pro Riegel', anzahl=12, vs=230,
  zutaten=[Z('200 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',200), Z('60 g','Honig','honig','honig',60), Z('60 g','Erdnussmus','erdnussmus','erdnussmus',60), Z('1 Stück','Ei','ei','ei',st=1),
           Z('40 g','Haselnüsse','haselnuesse','haselnuesse',40), Z('40 g','Rosinen','rosinen','rosinen',40), Z('30 g','Zartbitter-Schokodrops','zartbitter_schokodrops','schokodrops',30)],
  ex=['½ TL Zimt, 1 Prise Salz'], exnut=[],
  intro='Montag geht für viele die Arbeit wieder los, und um zehn meldet sich der kleine Hunger. Diese Riegel liegen dann schon in der Tasche: außen leicht knusprig, innen weich, mit Haselnüssen, Rosinen und Schokolade. Einmal backen, eine Woche lang zugreifen: {k} kcal und {p} g Eiweiß pro Riegel statt 230 für einen Riegel aus dem Supermarkt!',
  schritte=['Den Ofen auf 160 °C Ober-/Unterhitze vorheizen und eine Form (20 × 20 cm) mit Backpapier auslegen. Die Haselnüsse grob hacken.',
            'Honig und Erdnussmus in einem kleinen Topf leicht erwärmen und glatt rühren, kurz abkühlen lassen und das Ei unterrühren.',
            'Haferflocken, Nüsse, Rosinen, Schokodrops, Zimt und Salz unterheben. In die Form geben und mit nassen Händen fest andrücken.',
            '20 Minuten goldbraun backen, ganz auskühlen lassen und in 12 Riegel schneiden. In einer Dose bleiben sie eine Woche frisch.'],
  frage='Was ist euer Snack für zwischendurch?', tags='#müsliriegel #haferflocken #mealprep #snack #fitmitkev', name='Müsliriegel selbst gemacht', menge='12 Riegel', emo='😋',
  z="About ten homemade rectangular granola bars made of golden toasted oats, chopped hazelnuts, raisins and small dark chocolate chips, neatly stacked on a light wooden board. One bar in front is broken in half and shows the chewy oat inside with nuts, raisins and chocolate chips."+_HE),
 GnocchiPfanne=_rep('g107','GnocchiPfanne', hook='In 20 Minuten fertig:', tags='#gnocchi #hähnchen #spinat #abendessen #fitmitkev',
  z="A black frying pan stands in the right two thirds of the picture, filled with small potato gnocchi: solid soft oval dumplings made of pale yellow potato dough, each one about two centimeters long like a big olive, smooth with a few shallow fork marks, some of them lightly golden brown from frying. Between them lie browned chicken breast strips and green baby spinach leaves in a little creamy white sauce, sprinkled with grated parmesan and black pepper. A wooden spoon rests in the pan."+_HE),
)
ALLE=dict(NEU)
for _v in ALLE.values(): _v.setdefault('kurz',['–','–','–'])      # Kurzschritte zeigt nur die alte Board-Fassung mit Box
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
PLURAL={'KleeBroetchen','Muschelnudeln','Muesliriegel'}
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
for _k,_r in ALLE.items():
    assert _r.get('z'),_k; _r['prompt']=_r['z']
    _w=_r['prompt'].lower(); assert 'glass' not in _w and ' no ' not in _w and 'without' not in _w,(_k,'Prompt nur positiv beschreiben')
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor','esn') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r['vs'] is None or m[0]<r['vs']), k
        assert m[0]<=500, k
