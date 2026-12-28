import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G150"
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
# G150 – Do 7.1.2027 (Tag 4 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster (dazu MW41 14:00). Fotos: GPT Image.
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5))
NEU=dict(
 EierlikoerBowl=_rep('g130','EierlikoerBowl', hook='Mit einem kleinen Schuss:', tags='#eierlikör #bowl #nurfürdich #backen #fitmitkev', z="egg liqueur bowl"),
 KFPancakes=_rep('g97','KFPancakes', hook='Ganz ohne Mehl:', tags='#pancakes #körnigerfrischkäse #frühstück #blaubeeren #fitmitkev', name='Pancakes aus körnigem Frischkäse', menge='2 Portionen, 8 Pancakes', emo='🥞', z="cottage cheese pancakes"),
 SchokoOhneMehl=_rep('g132','SchokoOhneMehl', hook='Nur eine Schüssel:', tags='#schokokuchen #ohnemehl #mandeln #backen #fitmitkev', z="flourless chocolate cake"),
 LaugenStangen=_rep('g129','LaugenStangen', hook='Mit knuspriger Käsehaube:', tags='#laugenstange #laugengebäck #käse #ohnehefe #fitmitkev', z="cheese pretzel sticks"),
 ApfelCrumble=_rep('g133','ApfelCrumble', hook='Knusprig und warm:', tags='#apfelcrumble #apfel #zimt #dessert #fitmitkev', z="apple crumble"),
 LPGKuchen=_rep('g133','LPGKuchen', hook='Ein Stück Kindheit:', tags='#lpgkuchen #blechkuchen #ddrrezepte #backen #fitmitkev', z="layered sheet cake with biscuits"),
 Spritzkuchen=_rep('g131','Spritzkuchen', hook='Mit Zitronenguss:', tags='#spritzkuchen #brandteig #ohnefritteuse #backen #fitmitkev', z="crullers"),
 SchwarzwaelderBowl=_rep('g126','SchwarzwaelderBowl', hook='Kirschen, Schoko, Creme:', tags='#schwarzwälderkirsch #bowl #nurfürdich #kirschen #fitmitkev', z="black forest bowl"),
 HaehnchenBrokkoliAuflauf=_rep('g130','HaehnchenBrokkoliAuflauf', hook='Cremig überbacken:', tags='#auflauf #hähnchen #brokkoli #familienessen #fitmitkev', z="chicken broccoli casserole"),
 DoenerKartoffeln=_rep('g134','DoenerKartoffeln', hook='Alles auf einem Blech:', tags='#döner #kartoffeln #vomblech #imbiss #fitmitkev', z="doner potatoes"),
 FrenchToast=_rep('g131','FrenchToast', hook='Zum Dippen:', tags='#frenchtoast #armeritter #frühstück #zimt #fitmitkev', z="french toast sticks"),
 Schmandkuchen=dict(key='Schmandkuchen', suess=True, hook='Cremig vom Blech:', titel=['SCHMANDKUCHEN','MIT ZIMT'], portion='pro Stück', anzahl=20, vs=300,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),Z('650 g','Skyr (150 g Teig, 500 g Creme)','skyr','skyr',650),Z('200 g','Schmand light','schmand_light','schmand_light',200),Z('400 ml','Milch (1,5 %)','milch','milch',400),Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),Z('2 Stück','Eier','eier','ei',st=2),Z('150 g','Erythrit oder 110 g Zucker','erythrit','erythrit',150),Z('2 TL','Zimt','zimt','zimt',5)],
  ex=['40 ml neutrales Öl, 1 Päckchen Backpulver','1 Prise Salz'], exnut=[(330,0,0,37),(15,0,4,0)],
  intro='Schmandkuchen vom Blech, der Klassiker für die Kaffeetafel: ein dünner weicher Boden, darauf eine dicke Vanillecreme und obendrauf Zimt und Süße. Bei mir mit Schmand light und Skyr statt vier Bechern Schmand: {k} kcal und {p} g Eiweiß pro Stück statt rund 300!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und ein tiefes Backblech (30 × 40 cm) mit Backpapier auslegen.','Mehl, Backpulver, 50 g Erythrit und Salz mischen. 150 g Skyr, 1 Ei und das Öl zugeben, zu einem glatten Teig kneten und auf dem Blech ausrollen, dabei einen kleinen Rand hochziehen.','Puddingpulver mit 80 g Erythrit und etwas Milch glatt rühren. Die übrige Milch aufkochen, das Pulver einrühren und 1 Minute köcheln. 10 Minuten abkühlen lassen, dann Schmand, 500 g Skyr und das zweite Ei unterrühren.','Die Creme auf den Teig streichen und 30–35 Minuten backen. Auskühlen lassen, 20 g Erythrit mit dem Zimt mischen, darüberstreuen und in 20 Stücke schneiden.'],
  frage='Schmandkuchen: mit Zimt oder mit Mandarinen?', tags='#schmandkuchen #blechkuchen #zimt #backen #fitmitkev', name='Schmandkuchen mit Zimt vom Blech', menge='20 Stücke, tiefes Blech 30 × 40 cm', emo='😍', z="sour cream sheet cake"),
 GebratenerReis=_rep('g133','GebratenerReis', hook='Alles aus einer Pfanne:', tags='#gebratenerreis #asiaimbiss #hähnchen #resteverwertung #fitmitkev', z="fried rice"),
 KokosSchneebaelle=_rep('g126','KokosSchneebaelle', hook='Mit Mandel in der Mitte:', tags='#kokos #ohnebacken #schneebälle #naschen #fitmitkev', z="coconut balls"),
 Vanillepudding=dict(key='Vanillepudding', suess=True, hook='Ganz ohne Tüte:', titel=['VANILLEPUDDING','SELBST GEKOCHT'], portion='pro Schälchen', anzahl=4, vs=330,
  zutaten=[Z('750 ml','Milch (1,5 %)','milch','milch',750),Z('150 g','Skyr','skyr','skyr',150),Z('200 g','Sauerkirschen (abgetropft)','sauerkirschen','sauerkirschen',200),Z('50 g','Speisestärke','speisestaerke','speisestaerke',50),Z('2 Stück','Eigelb','eigelb','eigelb',st=2),Z('50 g','Erythrit oder 40 g Zucker','erythrit','erythrit',50),Z('2 TL','Vanilleextrakt','vanilleextrakt','vanille',8)],
  ex=['1 Prise Salz'],
  intro='Vanillepudding selbst gekocht, dafür brauchst du kein Päckchen: Milch, Stärke, Eigelb und Vanille, und in 10 Minuten ist er fertig. Ein Löffel Skyr macht ihn am Ende besonders cremig, dazu gibt es Sauerkirschen: {k} kcal und {p} g Eiweiß pro Schälchen statt 330 für Pudding mit Vollmilch, Sahne und Zucker!',
  schritte=['Die Speisestärke mit Eigelb, Erythrit und 100 ml kalter Milch glatt rühren.','Die übrige Milch mit Vanille und Salz aufkochen. Den Topf vom Herd ziehen und die Stärke-Mischung mit dem Schneebesen einrühren.','Zurück auf den Herd stellen und unter Rühren 1–2 Minuten köcheln, bis der Pudding dick wird. 5 Minuten abkühlen lassen und den Skyr unterrühren.','In 4 Schälchen füllen, die Sauerkirschen darübergeben und warm oder kalt löffeln.'],
  frage='Vanillepudding: warm oder kalt?', tags='#vanillepudding #selbstgemacht #kindheit #nachtisch #fitmitkev', name='Vanillepudding selbst gekocht', menge='4 Schälchen', emo='🍮', z="vanilla pudding"),
 Marzipan=_rep('g127','Marzipan', hook='Mit gerösteten Mandeln:', tags='#marzipan #skyrkuchen #mandeln #backen #fitmitkev', menge='8 Stücke, Springform 20 cm', emo='😍', z="marzipan cheesecake"),
 PrinzenrolleBowl=dict(key='PrinzenrolleBowl', suess=True, hook='Doppelkeks zum Löffeln:', titel=['PRINZENROLLE-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=600,
  zutaten=[Z('40 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',40),Z('170 g','Skyr','skyr','skyr',170),Z('1 Stück','Ei','ei','ei',st=1),Z('20 g','Erythrit oder 15 g Zucker','erythrit','erythrit',20),Z('6 g','Backkakao','backkakao','kakao',6),Z('1 Stück','Doppelkeks mit Schokocreme (25 g)','doppelkekse_hell','doppelkekse',25)],
  ex=['½ TL Backpulver','1 Prise Salz'],
  intro='Der Doppelkeks aus der Schulpause als warme Bowl nur für dich: unten ein weicher heller Haferkuchen, darauf eine dicke Schokocreme und obendrauf der zerbrochene Keks. {k} kcal und {p} g Eiweiß die ganze Bowl statt 600 für fünf Doppelkekse!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, 90 g Skyr, Ei, 12 g Erythrit, Backpulver und Salz verrühren und in eine kleine gefettete Auflaufform (15 × 10 cm) füllen.','18–20 Minuten goldbraun backen und 10 Minuten abkühlen lassen.','80 g Skyr mit dem Kakao und 8 g Erythrit glatt rühren und dick auf den Kuchen streichen. Den Doppelkeks grob zerbrechen und darauf verteilen.'],
  frage='Doppelkeks: erst aufdrehen oder gleich reinbeißen?', tags='#prinzenrolle #bowl #nurfürdich #kindheit #fitmitkev', name='Prinzenrolle-Bowl nur für dich', menge='1 Bowl, Auflaufform 15 × 10 cm', emo='🍪', z="chocolate sandwich biscuit bowl"),
 OfenNachos=_rep('g132','OfenNachos', hook='Knusprig mit viel Käse:', tags='#nachos #fingerfood #hackfleisch #filmabend #fitmitkev', z="oven nachos"),
 Partyschnitzel=dict(key='Partyschnitzel', suess=False, hook='Knusprig ohne Fritteuse:', titel=['PARTYSCHNITZEL','AUS DEM OFEN'], portion='pro Portion', anzahl=4, vs=620,
  zutaten=[Z('500 g','Schweineschnitzel (mager)','schweineschnitzel','schweineschnitzel',500),Z('1 Stück','Ei','ei','ei',st=1),Z('70 g','Semmelbrösel','semmelbroesel','semmelbroesel',70),Z('30 g','Dinkelmehl','dinkelmehl','dinkelmehl',30),Z('2 EL','Öl','oel','oel',20),Z('250 g','Skyr','skyr','skyr',250),Z('1 Bund','Schnittlauch','schnittlauch','schnittlauch',20),Z('1 Stück','Bio-Zitrone','zitrone','zitrone',30)],
  ex=['1 TL Senf','Salz, Pfeffer, 1 TL Paprikapulver'],
  intro='Die kleinen Schnitzel vom Partybuffet, von denen immer zuerst alle weg sind. Meine backen im Ofen statt im Fett und werden trotzdem goldbraun und knusprig, dazu ein frischer Schnittlauch-Dip: {k} kcal und {p} g Eiweiß pro Portion statt 620 aus der Fritteuse mit Remoulade!',
  schritte=['Den Ofen mit Blech auf 210 °C Ober-/Unterhitze vorheizen. Die Schnitzel in etwa 16 kleine Stücke schneiden, flach klopfen und mit Salz, Pfeffer und Paprikapulver würzen.','Die Semmelbrösel mit dem Öl vermengen, bis alles leicht feucht ist. Das Ei verquirlen. Die Stücke erst in Mehl, dann in Ei, dann in den Bröseln wenden und die Brösel gut andrücken.','Auf das heiße Blech mit Backpapier legen und 15–18 Minuten backen, nach der Hälfte wenden.','Skyr mit Senf, Schnittlauchröllchen, Salz und Pfeffer verrühren. Die Schnitzel mit Zitronenspalten und Dip servieren.'],
  frage='Partyschnitzel: mit Dip oder nur mit Zitrone?', tags='#partyschnitzel #schnitzel #fingerfood #ausdemofen #fitmitkev', name='Partyschnitzel aus dem Ofen', menge='4 Portionen, etwa 16 Stück', emo='🍋', z="mini schnitzel"),
 BrowniePudding=_rep('g129','BrowniePudding', hook='Warm gelöffelt:', tags='#brownie #schokopudding #dessert #backen #fitmitkev', z="brownie pudding"),
 Cannelloni=dict(key='Cannelloni', suess=False, hook='Gerollt statt geschichtet:', titel=['CANNELLONI','HACK & SPINAT'], portion='pro Portion', anzahl=4, vs=700, fix=(425,42,None,None),
  zutaten=[Z('10 Stück','Lasagneplatten','lasagneplatten','lasagneplatten',180),Z('400 g','Rinderhack (5 % Fett)','rinderhack','rinderhack',400),Z('300 g','Blattspinat (TK)','blattspinat','spinat',300),Z('500 g','Passierte Tomaten','passierte_tomaten','passierte',500),Z('250 g','Skyr','skyr','skyr',250),Z('120 g','Mozzarella light','mozzarella_light','mozzarella',120),Z('2 kleine','Zwiebeln','zwiebel','zwiebel',st=1),Z('4 EL','Milch','milch','milch',40)],
  ex=['2 Zehen Knoblauch','Salz, Pfeffer, Muskat, Oregano'],
  intro='Gerollte Lasagneplatten mit einer Füllung aus Hack und Spinat, in Tomatensoße gebacken und mit Skyr-Creme und Mozzarella überbacken. Eine Form für alle: {k} kcal und {p} g Eiweiß pro Portion statt 700!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Lasagneplatten 3 Minuten in kochendem Salzwasser weich kochen, abgießen und einzeln auf ein Tuch legen. Den Spinat auftauen und gut ausdrücken.','Zwiebeln und Knoblauch würfeln und mit dem Hack krümelig anbraten. Den Spinat untermischen und mit Salz, Pfeffer und Muskat würzen.','Die passierten Tomaten mit Salz, Pfeffer und Oregano in eine Auflaufform gießen. Die Füllung auf die Platten verteilen, aufrollen und mit der Naht nach unten in die Soße setzen.','Skyr mit Milch, Salz und Muskat glatt rühren und über die Rollen streichen. Den Mozzarella in Stücke zupfen, darauf verteilen und 30 Minuten backen.'],
  frage='Cannelloni oder Lasagne: Was gibt es bei euch öfter?', tags='#cannelloni #hackfleisch #spinat #familienessen #fitmitkev', name='Cannelloni mit Hack und Spinat', menge='4 Portionen', emo='🍝', z="cannelloni"),
 CheeseburgerPfanne=dict(key='CheeseburgerPfanne', suess=False, hook='Burger ohne Brötchen:', titel=['CHEESEBURGER-','PFANNE'], portion='pro Portion', anzahl=4, vs=850, fix=(405,40,None,None),
  zutaten=[Z('500 g','Rinderhack (5 % Fett)','rinderhack','rinderhack',500),Z('600 g','Kartoffeln','kartoffeln','kartoffeln',600),Z('200 g','Passierte Tomaten','passierte_tomaten','passierte',200),Z('150 g','Skyr','skyr','skyr',150),Z('4 Stück','Schmelzkäse-Scheiben light','kaesescheiben','kaesescheiben',80),Z('3 Stück','Gewürzgurken','gewuerzgurken','gurken',90),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),Z('1 EL','Senf','senf','senf',15)],
  ex=['1 EL Öl, 1 TL Ketchup','Salz, Pfeffer, Paprikapulver'],
  intro='Alles vom Cheeseburger, nur ohne Brötchen und aus einer Pfanne: Hack, knusprige Kartoffeln, Gewürzgurken, Burgersoße aus Skyr und Senf und geschmolzener Käse. In 25 Minuten fertig: {k} kcal und {p} g Eiweiß pro Portion statt 850 für das Burger-Menü!',
  schritte=['Die Kartoffeln in etwa 1 cm kleine Würfel schneiden und in einer großen Pfanne mit dem Öl zugedeckt 12 Minuten goldbraun braten, ab und zu wenden, dann herausnehmen.','Das Hack mit der gewürfelten Zwiebel krümelig anbraten und mit Salz, Pfeffer und Paprikapulver würzen. Passierte Tomaten und Ketchup zugeben und 3 Minuten köcheln.','Kartoffeln und gewürfelte Gurken unterheben, die Käsescheiben auflegen und mit Deckel schmelzen lassen.','Den Skyr mit Senf, Salz und Pfeffer verrühren und als Burgersoße darübergeben.'],
  frage='Cheeseburger-Pfanne: mit Gurke oder ohne?', tags='#cheeseburger #pfannengericht #hackfleisch #abendessen #fitmitkev', name='Cheeseburger-Pfanne', menge='4 Portionen', emo='🍔', z="cheeseburger skillet"),
 Zwetschgenkuchen=_rep('g124','Zwetschgenkuchen', hook='Saftig mit Zimt:', tags='#zwetschgenkuchen #blechkuchen #zimt #backen #fitmitkev', z="plum sheet cake"),
)
def _t(k,a,b):
    r=NEU[k]; alt=r['intro']; r['intro']=alt.replace(a,b); assert r['intro']!=alt,(k,a)
NEU['EierlikoerBowl']['frage']='Eierlikör: im Kuchen oder lieber pur?'
_t('KFPancakes','kein Mehl, kein Zucker, und sie','ganz ohne Mehl, und sie')
_t('SchokoOhneMehl','Nach dem Zitronenkuchen ohne Mehl und Butter kommt jetzt die Schoko-Version: gemahlene Mandeln','Schokokuchen, der ohne Mehl und ohne Butter auskommt: gemahlene Mandeln')
_t('LPGKuchen','Den LPG-Kuchen kennen viele noch aus der Kindheit im Osten: ein','LPG-Kuchen, den viele noch aus dem Osten kennen: ein')
_t('OfenNachos','Nachos vom Blech für den Filmabend zwischen den Feiertagen:','Nachos vom Blech für den Filmabend:')
_t('Marzipan','die Marzipantorte vom Konditor','eine Marzipantorte aus dem Café')
_t('Zwetschgenkuchen','Zwetschgenkuchen vom Blech wie bei Oma: ein','Zwetschgenkuchen vom Blech in leicht: ein')
NEU['KokosSchneebaelle']['frage']='Kokos: liebst du es oder gar nicht deins?'
_t('KokosSchneebaelle','Kokos-Schneebälle ohne Backen, wie die bekannten Pralinen','Kokos-Schneebälle, wie die bekannten weißen Pralinen')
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
