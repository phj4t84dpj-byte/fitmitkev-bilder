import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G144"
NUT.setdefault('camembert_light',(215,23,0.5,13)); NUT.setdefault('lebkuchen',(390,6,68,10)); NUT.setdefault('sekt',(75,0.2,1.5,0)); NUT.setdefault('raclette',(345,24,0.5,27.5))
NUT.setdefault('rinderhuefte',(115,22,0,3))
NUT.setdefault('schinkenwuerfel',(125,21,1,4))      # magere Schinkenwürfel
PIECE.setdefault('goetterspeise_beutel',(12,(40,9,0.5,0)))
NUT.setdefault('schweineschnitzel',(106,22.5,0,1.9)); NUT.setdefault('pfirsiche_dose',(55,0.5,12.5,0.1))
NUT.setdefault('nougat',(540,6,57,31)); NUT.setdefault('erdnuesse',(590,27,8,49)); NUT.setdefault('blumenkohl',(25,2,2.3,0.3)); NUT.setdefault('kasseler',(125,21,0.5,4.5)); NUT.setdefault('schupfnudeln',(165,4.5,34,1)); NUT.setdefault('pistazien',(580,20,18,46))
NUT.setdefault('karamellsosse',(300,1,68,2.5))
NUT.setdefault('banane',(90,1.1,20,0.2))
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
_RZ=" stands in the right two thirds of the picture"
NEU=dict(
 MaulwurfBowl=_rep('g121','MaulwurfBowl', hook='Kindheit zum Löffeln:', tags='#maulwurfkuchen #bowl #schokolade #nurfürdich #fitmitkev',
  z=_ZB+"a thin moist dark chocolate cake base, above it a row of fresh yellow banana slices, then a thick white cream layer shaped like a small round hill, completely covered with fine dark brown chocolate cake crumbs."+_HE),
 Kaesebroetchen=_rep('g89','Kaesebroetchen', hook='Ohne Hefe und Gehzeit:', tags='#käsebrötchen #brötchen #ohnehefe #frühstück #fitmitkev', name='Käsebrötchen aus Skyr-Teig', menge='8 Stück', emo='🧀',
  z="Six round homemade bread rolls with a golden brown crispy melted cheese crust on top lie close together on a light wooden board in the right two thirds of the picture. One roll in front is cut in half and shows the soft white crumb."+_HE),
 Orangenkuchen=_rep('g130','Orangenkuchen', hook='Saftig und fruchtig:', tags='#orangenkuchen #ohnemehl #backen #kuchen #fitmitkev', ex=['1 EL Mandelblättchen zum Bestreuen'],
  z="A round flat moist golden orange almond cake with a thin shiny white icing and thin fresh orange slices on top stands on a white plate. One piece is cut out and lies in front on a small white plate and shows the moist yellow crumb."+_HE),
 KaeseSahne=_rep('g130','KaeseSahne', hook='Leicht und cremig:', tags='#käsesahnetorte #torte #backen #kuchen #fitmitkev',
  z="A tall round cream cake on a white cake plate: a thin light yellow sponge base, a very thick smooth white cream layer with bright orange mandarin segments inside, a thin light yellow sponge lid dusted with white powdered sugar. One big piece is cut out and stands in front on a small white plate and shows the three clean layers."+_HE),
 Buttermilchkuchen=_rep('g114','Buttermilchkuchen', hook='Omas Tassenkuchen:', tags='#buttermilchkuchen #blechkuchen #kokos #backen #fitmitkev',
  z="Rectangular pieces of a flat fluffy yellow sheet cake with a golden brown toasted coconut flake crust on top lie on a flat white rectangular plate. One rectangular piece stands in front on a small white plate and shows the moist fluffy yellow crumb from the side."+_HE),
 MilkyWayBowl=dict(key='MilkyWayBowl', suess=True, hook='Luftig und schokoladig:', titel=['MILKY-WAY-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=680,
  zutaten=[Z('1 Stück','Ei','ei','ei',st=1), Z('15 g','Dinkelmehl','dinkelmehl','dinkelmehl',15), Z('12 g','Backkakao','backkakao','kakao',12), Z('28 g','Erythrit','erythrit','erythrit',28),
           Z('180 g','Skyr','skyr','skyr',180), Z('40 g','Frischkäse light','frischkaese_light','frischkaese',40), Z('15 g','Vollmilchschokolade','vollmilchschokolade','schokolade',15), Z('20 ml','Milch (1,5 %)','milch','milch',20)],
  ex=['1 TL Vanilleextrakt, ½ TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Milky Way zum Löffeln: unten ein weicher Schokoboden, darauf eine dicke, helle Kakaocreme und obendrauf eine dünne Schicht Vollmilchschokolade, die beim ersten Löffel knackt. Alles in einer kleinen Form gebacken und auch gleich daraus gelöffelt: {k} kcal und {p} g Eiweiß hat die ganze Bowl statt 680 für sieben Riegel!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, Milch, 6 g Kakao, 12 g Erythrit, Backpulver und Salz direkt in einer kleinen gefetteten Auflaufform (15 × 10 cm) glatt rühren.',
            '12 Minuten backen und ganz abkühlen lassen.',
            'Skyr, Frischkäse, Vanille, den restlichen Kakao und das restliche Erythrit cremig rühren und dick auf den Boden streichen.',
            'Die Schokolade schmelzen, dünn über die Creme streichen und 30 Minuten kalt stellen, bis sie fest ist.'],
  frage='Milky Way: gleich essen oder aus dem Kühlschrank?', tags='#milkyway #bowl #schokolade #nurfürdich #fitmitkev', name='Milky-Way-Bowl nur für dich', menge='1 Bowl', emo='🍫',
  z=_ZB+"a soft brown chocolate cake base, above it a very thick smooth light brown cocoa cream layer, on top a thin shiny layer of milk chocolate that is cracked at the opening."+_HE),
 KFKaesenudeln=_rep('g130','KFKaesenudeln', hook='Geheimzutat:', tags='#körnigerfrischkäse #käsenudeln #nudeln #familienessen #fitmitkev',
  z="A big round white bowl"+_RZ+", filled with short elbow macaroni pasta in a thick shiny golden yellow cheese sauce with small bright green broccoli florets. A fork lifts a bite with long melted cheese strings."+_HE),
 DoenerNudelauflauf=dict(key='DoenerNudelauflauf', suess=False, hook='Döner trifft Nudelauflauf:', titel=['DÖNER-','NUDELAUFLAUF'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('220 g','Nudeln (roh)','penne','nudeln',220), Z('400 g','Hähnchenbrust','haehnchenbrust','haehnchen',400), Z('200 g','Skyr','skyr','skyr',200), Z('100 g','Frischkäse light','frischkaese_light','frischkaese',100),
           Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80), Z('2 Stück','Tomaten','frische_tomaten','tomate',200), Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebeln',80), Z('80 g','Rotkohl (frisch)','rotkohl','rotkohl',80)],
  ex=['100 ml Gemüsebrühe, 1 TL Öl','2 TL Paprikapulver, 1 TL Kreuzkümmel, 1 TL Oregano, 1 Knoblauchzehe','Salz, Pfeffer, etwas Petersilie'], exnut=[(45,0,0,5)],
  intro='Alles, was an einem Döner gut ist, kommt hier in eine Form: würziges Hähnchen, Tomaten, Zwiebeln und eine cremige Knoblauchsoße, dazu Nudeln und eine Käsekruste. Der Rotkohl kommt erst nach dem Backen darüber, damit es knackt: {k} kcal und {p} g Eiweiß pro Portion statt 850 für einen Döner mit viel Soße!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Nudeln 2 Minuten kürzer kochen, als auf der Packung steht, und abgießen.',
            'Das Hähnchen in dünne Streifen schneiden, mit Paprikapulver, Kreuzkümmel, Oregano, Salz und Pfeffer würzen und im heißen Öl rundherum braun anbraten.',
            'Skyr, Frischkäse, Brühe und die gepresste Knoblauchzehe glatt rühren, mit Salz und Pfeffer würzen. Mit Nudeln, Hähnchen, der Hälfte der Zwiebel und den Tomatenwürfeln in eine Auflaufform (20 × 30 cm) geben.',
            'Mit dem Käse bestreuen und 15 Minuten goldbraun backen. Den Rotkohl fein hobeln und mit der restlichen Zwiebel und der Petersilie darüberstreuen.'],
  frage='Döner: mit Knoblauchsoße, Kräutersoße oder scharf?', tags='#döner #nudelauflauf #auflauf #familienessen #fitmitkev', name='Döner-Nudelauflauf', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🥙',
  z="A rectangular white ceramic baking dish"+_RZ+", filled with a baked penne pasta casserole in a creamy white sauce with many brown seasoned grilled chicken strips, red tomato pieces and a golden brown melted cheese crust, topped with fine strips of fresh purple cabbage, thin red onion rings and chopped parsley. A big spoon has taken out one portion at the front corner."+_HE),
 HaehnchenHaube=dict(key='HaehnchenHaube', suess=False, hook='Außen kross, innen cremig:', titel=['HÄHNCHEN-AUFLAUF','MIT KNUSPERHAUBE'], portion='pro Portion', anzahl=4, vs=620,
  zutaten=[Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('150 g','Erbsen (TK)','erbsen','erbsen',150), Z('2 Stück','Karotten','karotten','karotten',200), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150),
           Z('250 ml','Hühnerbrühe','huehnerbruehe','bruehe',250), Z('60 g','Reibekäse light','reibekaese_light','reibekaese',60), Z('60 g','Cornflakes','cornflakes','cornflakes',60), Z('15 g','Butter','butter','butter',15)],
  ex=['20 g Speisestärke','Salz, Pfeffer, 1 TL Paprikapulver, etwas Petersilie'], exnut=[(70,0,17,0)],
  intro='Unten zartes Hähnchen mit Erbsen und Karotten in einer cremigen Soße, obendrauf eine Haube, die beim Reinstechen richtig knackt. Das Geheimnis sind Cornflakes mit etwas Butter und Käse: {k} kcal und {p} g Eiweiß pro Portion statt 620 für Hähnchen-Auflauf mit Sahne!',
  schritte=['Den Ofen auf 190 °C Ober-/Unterhitze vorheizen. Das Hähnchen in Würfel und die Karotten in dünne Scheiben schneiden.',
            'Die Brühe aufkochen, die Karotten 5 Minuten darin garen. Die Stärke mit 3 EL kaltem Wasser anrühren und einrühren, bis die Soße dick wird. Vom Herd nehmen und den Frischkäse unterrühren.',
            'Hähnchen und Erbsen dazugeben, kräftig mit Salz, Pfeffer und Paprikapulver würzen und alles in eine Auflaufform (20 × 30 cm) füllen.',
            'Die Cornflakes grob zerdrücken, mit der geschmolzenen Butter und dem Käse mischen und darüberstreuen. 25 Minuten backen, bis die Haube goldbraun ist, und mit Petersilie bestreuen.'],
  frage='Was ist das Beste am Auflauf: die Kruste oder das Cremige darunter?', tags='#hähnchenauflauf #auflauf #hähnchen #familienessen #fitmitkev', name='Hähnchen-Auflauf mit Knusperhaube', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='😋',
  z="An oval white ceramic baking dish"+_RZ+", filled with a creamy white chicken casserole with tender chicken cubes, green peas and orange carrot slices, covered with a thick coarse golden brown crunchy cornflake and cheese crumb topping and a little chopped parsley. A big spoon lifts one portion at the front and shows the creamy filling under the crunchy crust."+_HE),
 ZimtschneckenSkyrKuchen=_rep('g130','ZimtschneckenSkyrKuchen', hook='Mein Topseller:', tags='#zimtschnecken #skyrkuchen #käsekuchen #backen #fitmitkev',
  z="A round creamy pale yellow baked cheesecake with a clearly visible dark brown cinnamon spiral swirl on top and thin white icing drizzled over it stands on a white cake plate. One big piece is cut out and stands in front on a small white plate and shows the creamy inside with brown cinnamon swirls."+_HE),
 SchinkenPilzPizza=_rep('g130','SchinkenPilzPizza', hook='Besser als vom Lieferdienst:', tags='#pizza #blechpizza #schinkenpizza #familienessen #fitmitkev',
  z="A big rectangular homemade sheet pan pizza with a thin crispy golden crust, red tomato sauce, golden melted cheese, many brown mushroom slices, strips of pink ham and thin onion rings lies on a light wooden board"+_RZ+". One rectangular piece in front is pulled away with long melted cheese strings."+_HE),
 ErdbeerQuark=dict(key='ErdbeerQuark', suess=True, hook='In 10 Minuten fertig:', titel=['ERDBEER-','QUARKSPEISE'], portion='pro Portion', anzahl=4, vs=290,
  zutaten=[Z('500 g','Magerquark','magerquark','quark',500), Z('300 g','Erdbeeren (TK)','erdbeeren','erdbeeren',300), Z('50 g','Schlagsahne','sahne','sahne',50), Z('50 g','Erythrit','erythrit','erythrit',50), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',4), Z('½ Stück','Zitrone (Saft)','zitrone','zitrone',30)],
  ex=['3 EL Milch (1,5 %)'], exnut=[(21,1.5,2.2,0.7)],
  intro='Quarkspeise mit Erdbeeren gab es früher sonntags nach dem Essen, und alle haben die Schüssel ausgekratzt. Hier ist sie in leicht: Magerquark mit einem kleinen Schuss Sahne luftig gerührt, dazu Erdbeersoße in Streifen. {k} kcal und {p} g Eiweiß pro Portion statt 290 für Quarkspeise mit viel Sahne!',
  schritte=['Die Erdbeeren auftauen lassen. Die Hälfte mit 15 g Erythrit fein pürieren, den Rest in Stücke schneiden.',
            'Quark, Milch, Zitronensaft, Vanille und das restliche Erythrit 2 Minuten mit dem Mixer cremig schlagen.',
            'Die Sahne steif schlagen und vorsichtig unterheben, so wird die Creme luftig.',
            'Erdbeersoße und Erdbeerstücke in Streifen unterziehen und auf 4 Schälchen verteilen. Bis zum Essen kalt stellen.'],
  frage='Quarkspeise: mit Erdbeeren, Kirschen oder Mandarinen?', tags='#quarkspeise #erdbeeren #nachtisch #quark #fitmitkev', name='Erdbeer-Quarkspeise in leicht', menge='4 Portionen', emo='🍓',
  z="A round white porcelain dessert bowl"+_RZ+", filled with thick fluffy white quark cream with swirls of bright red strawberry sauce and red strawberry pieces on top. A small spoon with one scoop of the cream rests in the bowl."+_HE),
 SmashWrap=_rep('g128','SmashWrap', hook='Der Burger zum Falten:', tags='#smashburger #wrap #burger #rezept #fitmitkev',
  z="Two folded crispy golden brown flour tortilla wraps filled with a thin dark brown seared ground beef patty, melted orange yellow cheddar cheese, pickle slices, onion rings, green lettuce and light pink burger sauce lie leaning on each other on a light wooden board"+_RZ+", the open side faces the camera and shows the filling."+_HE),
 SuessSauer=_rep('g98','SuessSauer', hook='Wie vom Asia-Imbiss:', tags='#süßsauer #hähnchen #asiatisch #familienessen #fitmitkev', name='Hähnchen süß-sauer mit Reis', menge='4 Portionen', emo='🍍',
  intro='Hähnchen süß-sauer wie vom Asia-Imbiss, nur ohne Frittierfett: Das Hähnchen wird in Stärke gewendet und im Ofen knusprig, die glänzende Soße kommt aus Ketchup, Essig, Ananas und Sojasoße. {k} kcal und {p} g Eiweiß pro Portion statt 900 für die Portion vom Imbiss!',
  frage='Beim Asia-Imbiss: bestellst du auch immer dasselbe?', ex=['2 EL Apfelessig, 2 EL Sojasoße','20 g Erythrit oder 15 g Zucker','1 TL Öl, Salz'],
  z="A round white plate"+_RZ+", with a mound of white rice and next to it crispy golden chicken pieces in a shiny bright orange red sweet and sour sauce with red bell pepper pieces, carrot slices, onion pieces and yellow pineapple chunks."+_HE),
 ToastHawaiiBuch=dict(key='ToastHawaiiBuch', suess=False, hook='Süß trifft herzhaft:', titel=['TOAST HAWAII','MIT SALAT'], portion='pro Portion', anzahl=2, vs=None, fix=(410,28,None,None),
  zutaten=[Z('4 Scheiben','Vollkorntoast','toastbrot','toast',100), Z('4 Scheiben','Putenschinken','putenschinken','putenschinken',80), Z('4 Ringe','Ananas (Dose)','ananas','ananas',160), Z('4 Scheiben','Käse light','kaesescheiben','kaesescheiben',80),
           Z('150 g','Blattsalat','eisbergsalat','eisbergsalat',150), Z('1 Stück','Tomate','frische_tomaten','tomate',100), Z('½ Stück','Salatgurke','salatgurke','gurke_fr',200), Z('2 TL','Öl','oel','oel',10)],
  ex=['1 EL Essig, Salz, Pfeffer'], exnut=[],
  intro='Der Klassiker aus dem Ofen, wie ihn viele von euch noch von früher kennen, nur in leicht: Vollkorntoast mit Schinken, Ananas und Käse, dazu ein knackiger Salat. Es gibt gleich zwei Toasts pro Person, und nach 10 Minuten im Ofen steht das Abendessen auf dem Tisch: {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Den Toast leicht antoasten und auf ein Blech mit Backpapier legen.',
            'Mit Schinken, je einem Ananasring und einer Scheibe Käse belegen. Die Ananas vorher trocken tupfen, sonst weicht der Toast durch.',
            '8–10 Minuten überbacken, bis der Käse goldbraun ist.',
            'Den Salat waschen, Tomate und Gurke in Stücke schneiden. Öl, Essig, Salz und Pfeffer verrühren und mit dem Salat mischen.'],
  frage='Toast Hawaii: mit Kirsche oben drauf oder ohne?', tags='#toasthawaii #abendessen #klassiker #ofengericht #fitmitkev', name='Toast Hawaii mit Salat', menge='2 Portionen', emo='🍍',
  z="A white plate"+_RZ+" with two baked open toasts: whole grain toast slices with pink ham, one yellow pineapple ring each and golden brown melted cheese on top that runs over the edge. Beside them on the same plate a small fresh salad of green lettuce, red tomato pieces and cucumber."+_HE),
 Spaghettieis=_rep('g126','Spaghettieis', hook='Wie in der Eisdiele:', tags='#spaghettieis #blechkuchen #eisdiele #backen #fitmitkev',
  z="Rectangular pieces of a sheet cake lie on a flat white rectangular plate: a light yellow sponge base, on top a thick layer of white vanilla cream piped as many thin spaghetti strands, bright red strawberry sauce poured over it and white coconut flakes on top like grated cheese. One rectangular piece stands in front on a small white plate and shows the layers from the side."+_HE),
 NYCheesecake=_rep('g128','NYCheesecake', hook='Wie im Café:', tags='#cheesecake #newyorkcheesecake #käsekuchen #backen #fitmitkev',
  z="A tall dense creamy pale yellow baked cheesecake with a smooth light golden top and a thin brown biscuit crumb base stands on a white cake plate. One tall clean piece is cut out and stands in front on a small white plate and shows the dense creamy inside."+_HE),
 OfenTacos=_rep('g98','OfenTacos', hook='Einfach in die Mitte stellen:', tags='#tacos #hackfleisch #familienessen #ofengericht #fitmitkev', name='Ofen-Tacos mit Hack', menge='4 Portionen, 8 kleine Tacos', emo='🌮',
  z="A rectangular white ceramic baking dish"+_RZ+", filled with one row of small folded soft tortilla tacos standing upright side by side with crispy golden edges, filled with browned minced beef in tomato sauce, yellow corn and golden melted cheese, topped with fresh green lettuce strips and small dollops of white cream."+_HE),
)
NEU['Orangenkuchen']['exnut']=list(NEU['Orangenkuchen'].get('exnut') or [])+[(48,1.7,0.4,4.2)]      # 8 g Mandelblättchen
NEU['Orangenkuchen']['schritte'][-1]=NEU['Orangenkuchen']['schritte'][-1].replace('über den Kuchen streichen.','über den Kuchen streichen. Mit den Mandelblättchen bestreuen.')
# Texte der Wiederholungen an die Regeln anpassen („wie früher/wie bei Oma“ nur mit „in leicht“)
for _k,_a,_b in (('Orangenkuchen','jetzt kommt die Winter-Version','hier ist die Winter-Version'),('Orangenkuchen','Sechs Zutaten, eine Schüssel:','Alles aus einer Schüssel:'),('KaeseSahne','wie bei Oma, nur ohne einen Tropfen Sahne','wie bei Oma, nur in leicht und ohne einen Tropfen Sahne'),('KaeseSahne','vom Konditor','aus dem Café'),
    ('SchinkenPilzPizza','wie früher beim Italiener','wie beim Italiener um die Ecke'),('Spaghettieis','Schmeckt wie früher in der Eisdiele','Schmeckt wie in der Eisdiele')):
    assert _a in NEU[_k]['intro'],(_k,_a); NEU[_k]['intro']=NEU[_k]['intro'].replace(_a,_b)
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
PLURAL={'Kaesebroetchen','KFKaesenudeln','OfenTacos'}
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
