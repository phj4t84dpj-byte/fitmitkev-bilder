import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G153"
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
# G153 – So 10.1.2027 (Vorkoch-Sonntag vor Woche 2): 23 Rezeptbilder im 24er-Raster (dazu MW43 14:00). Fotos: halb Seedream 5.5 (C), halb GPT Image (A).
# K12 ist der Kuchen der Woche 2 (Mandarinen-Schmand-Kuchen, Buch S. 95–97). Bundle 19:35 = Hühnerfrikassee (Wohlfühlküche S. 24).
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5))
NEU=dict(
 MaxiKingBowl=_rep('g134','MaxiKingBowl', hook='Karamell trifft Milchcreme:', tags='#maxiking #bowl #nurfürdich #haselnuss #fitmitkev', z="caramel milk cream bowl"),
 Eierschecke=_rep('g124','Eierschecke', hook='Drei Schichten, ein Kuchen:', tags='#eierschecke #sachsen #kuchen #backen #fitmitkev', frage='Eierschecke: mit Rosinen oder ohne?', z="three layer custard quark cake"),
 SkyrBrot=_rep('g134','SkyrBrot', hook='Verrühren, backen, fertig:', tags='#brotbacken #ohnehefe #frühstück #skyr #fitmitkev', frage='Sonntagsfrühstück: Brot oder Brötchen?', z="skyr bread"),
 HeisseLiebe=_rep('g135','HeisseLiebe', hook='Wie der Eisbecher:', tags='#heißeliebe #himbeeren #blechkuchen #backen #fitmitkev', z="raspberry vanilla sheet cake"),
 FruehstuecksAuflauf=_rep('g135','FruehstuecksAuflauf', hook='Brötchen von gestern?', tags='#frühstück #brunch #auflauf #resteessen #fitmitkev', frage='Sonntagsfrühstück: süß oder herzhaft?', z="breakfast casserole"),
 CappuccinoKuchen=_rep('g134','CappuccinoKuchen', hook='Zum Sonntagskaffee:', tags='#cappuccino #blechkuchen #kaffeekuchen #backen #fitmitkev', z="coffee sheet cake"),
 DaimTorte=_rep('g135','DaimTorte', hook='Wie im Möbelhaus:', tags='#daimtorte #mandeltorte #kaffeeklatsch #torte #fitmitkev', z="almond caramel chocolate cake"),
 MandarinenSchmand=dict(key='MandarinenSchmand', suess=True, hook='Frisch und fruchtig:', titel=['MANDARINEN-','SCHMAND-KUCHEN'], portion='pro Stück', anzahl=20, vs=280, fix=(100,5,None,None),
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),Z('3 Stück','Eier (Größe M)','eier','ei',st=3),Z('150 g','Erythrit oder 113 g Zucker','erythrit','erythrit',150),Z('150 ml','Orangensaft','orange','orangensaft',150),Z('1 Päckchen','Backpulver','backpulver','backpulver',16),Z('400 g','Schmand light','schmand_light','schmand',400),Z('350 g','Skyr','skyr','skyr',350),Z('2 Dosen','Mandarinen (je 175 g)','mandarinen','mandarinen',350)],
  ex=['1 TL Vanilleextrakt'],
  intro='Lockerer Boden mit Orangensaft, darauf eine Vanille-Schmand-Creme und Mandarinen. Ein ganzes Blech, das für alle am Tisch reicht: {k} kcal und {p} g Eiweiß pro Stück statt 280!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die Eier mit 120 g Erythrit (oder 90 g Zucker) 3 Minuten schaumig schlagen. 100 g Skyr und den Orangensaft unterrühren, das Mehl mit dem Backpulver darübersieben und kurz unterheben.','Den Teig auf ein Blech (30 × 40 cm) mit Backpapier streichen und 15–18 Minuten backen. Komplett auskühlen lassen.','Schmand, 250 g Skyr, 30 g Erythrit (oder 23 g Zucker) und Vanilleextrakt glatt rühren und auf den kalten Boden streichen.','Die Mandarinen gut abtropfen lassen, auf der Creme verteilen und den Kuchen 2 Stunden kalt stellen. In 20 Stücke schneiden.'],
  frage='Blechkuchen: lieber mit Mandarinen oder mit Kirschen?', tags='#mandarinenkuchen #schmandkuchen #blechkuchen #backen #fitmitkev', name='Mandarinen-Schmand-Kuchen vom Blech', menge='20 Stücke, Blech 30 × 40 cm', emo='🍊', z="mandarin sour cream sheet cake"),
 MiniCheeseburgerBuch=_rep('g132','MiniCheeseburgerBuch', hook='Kross in 15 Minuten:', tags='#cheeseburger #sliders #burger #hackfleisch #fitmitkev', titel=['MINI-','CHEESEBURGER'], frage='Burger: lieber ein großer oder drei kleine?', z="mini cheeseburgers"),
 KrokettenAuflauf=_rep('g136','KrokettenAuflauf', hook='Kroketten mal anders:', tags='#kroketten #auflauf #hackfleisch #familienessen #fitmitkev', z="croquette casserole"),
 Sonntagsbraten=_rep('g99','Sonntagsbraten', hook='Heute ist Sonntag:', tags='#sonntagsbraten #rinderbraten #rotkohl #hausmannskost #fitmitkev', z="sunday roast beef"),
 BirneHeleneBowl=_rep('g111','BirneHeleneBowl', hook='Der Eisbecher als Kuchen:', tags='#birnehelene #käsekuchen #bowl #nurfürdich #fitmitkev', z="pear chocolate cheesecake bowl"),
 PfirsichHaehnchen=_rep('g135','PfirsichHaehnchen', hook='80er-Klassiker in leicht:', tags='#überbacken #hähnchen #pfirsich #familienessen #fitmitkev', z="peach chicken gratin"),
 Becherkuchen=_rep('g134','Becherkuchen', hook='Ganz ohne Waage:', tags='#becherkuchen #blechkuchen #einfachbacken #mandelkuchen #fitmitkev', frage='Backt ihr mit Waage oder nach Gefühl?', z="almond honey sheet cake"),
 Schneewittchen=_rep('g137','Schneewittchen', hook='Kirschen unter Schokowellen:', tags='#schneewittchenkuchen #blechkuchen #kirschkuchen #backen #fitmitkev', frage='Schneewittchen oder Donauwelle: Welcher ist euer Blechkuchen?', z="cherry chocolate sheet cake"),
 PfannkuchenTorte=_rep('g136','PfannkuchenTorte', hook='Wie aus dem Kinderbuch:', tags='#pfannkuchen #pfannkuchentorte #himbeeren #brunch #fitmitkev', z="pancake cake"),
 TiramisuBowl=_rep('g136','TiramisuBowl', hook='In 10 Minuten geschichtet:', tags='#tiramisu #bowl #nurfürdich #ohnebacken #fitmitkev', z="tiramisu bowl"),
 Tortilla=_rep('g93','Tortilla', hook='In 10 Minuten knusprig:', tags='#tortilla #quesadilla #hähnchen #abendessen #fitmitkev', z="crispy chicken tortilla"),
 GyrosBowl=_rep('g136','GyrosBowl', hook='Griechisch für dich allein:', tags='#gyros #bowl #nurfürdich #tzatziki #fitmitkev', z="gyros bowl"),
 SpaetzleBuch=_rep('g136','SpaetzleBuch', hook='Selbst geschabt:', tags='#spätzle #champignons #rahmsoße #vegetarisch #fitmitkev', z="spaetzle with mushrooms"),
 Huehnerfrikassee=dict(key='Huehnerfrikassee', suess=False, hook='Cremig ohne Sahne:', titel=['HÜHNERFRIKASSEE','MIT REIS'], portion='pro Portion', anzahl=4, vs=None, fix=(465,48,None,None),
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600),Z('250 g','Champignons','champignons','champignons',250),Z('2 Stück','Karotten','karotten','karotte',st=2),Z('500 ml','Hühnerbrühe','huehnerbruehe','bruehe',500),Z('150 g','Skyr','skyr','skyr',150),Z('100 ml','Kochcreme (7 % Fett)','kochsahne','kochcreme',100),Z('200 g','Reis (roh)','reis','reis',200),Z('100 g','Erbsen (TK)','erbsen','erbsen',100)],
  ex=['20 g Dinkelmehl, ½ Zitrone','1 Lorbeerblatt, 1 TL Öl','Salz, Pfeffer, Muskat'],
  intro='Hühnerfrikassee mit Skyr und wenig Kochcreme statt Sahne und Butter-Mehlschwitze, aber genauso cremig. Dazu Erbsen, Champignons und Reis, der die Soße aufsaugt: {k} kcal und {p} g Eiweiß pro Portion.',
  schritte=['Das Hähnchen in der Brühe mit dem Lorbeerblatt 15 Minuten gar ziehen lassen, herausnehmen und würfeln. Die Brühe aufheben, das Lorbeerblatt entfernen.','Karotten würfeln, Champignons vierteln und im Öl 5 Minuten anbraten. Mit dem Mehl bestäuben, mit der Brühe ablöschen und 10 Minuten köcheln.','Kochcreme, Hähnchen und Erbsen zugeben und 5 Minuten köcheln. Den Reis nach Packung kochen.','Vom Herd nehmen, Skyr und Zitronensaft einrühren und mit Salz, Pfeffer und einer Prise Muskat abschmecken.'],
  frage='Frikassee: mit Reis oder mit Kartoffeln?', tags='#hühnerfrikassee #hähnchen #hausmannskost #familienessen #fitmitkev', name='Hühnerfrikassee mit Reis', menge='4 Portionen', emo='🍚', z="chicken fricassee with rice"),
 Zebrakuchen=_rep('g128','Zebrakuchen', hook='Die Streifen kommen von allein:', tags='#zebrakuchen #rührkuchen #kindergeburtstag #backen #fitmitkev', frage='Zebrakuchen oder Marmorkuchen: Was gab es bei euch?', z="zebra cake"),
 Karamellpudding=_rep('g135','Karamellpudding', hook='Aus nur 4 Zutaten:', tags='#karamellpudding #dessert #4zutaten #nachtisch #fitmitkev', z="caramel custard"),
)
def _t(k,a,b,f='intro'):
    r=NEU[k]
    if f=='schritte': alt=list(r['schritte']); r['schritte']=[x.replace(a,b) for x in alt]; assert r['schritte']!=alt,(k,a)
    else: alt=r[f]; r[f]=alt.replace(a,b); assert r[f]!=alt,(k,a)
_t('SkyrBrot','Drei Tage haben die Läden zu, und am zweiten Feiertag ist das Brot alle? Dann','Sonntagmorgen, und das Brot ist alle? Dann')
_t('HeisseLiebe',' Passender wird es heute nicht mehr:',' Das Blech reicht für die ganze Familie:')
_t('FruehstuecksAuflauf','und morgen früh sitzen wieder alle am Tisch?','und heute sitzen alle zusammen am Tisch?')
_t('CappuccinoKuchen','für die Kaffeetafel an den Feiertagen:','für die Kaffeetafel am Sonntag:')
_t('KrokettenAuflauf','Kroketten gab es bei uns immer nur an Feiertagen neben dem Braten, und es waren jedes Mal zu wenige.','Kroketten liegen sonst nur neben dem Braten, und es sind jedes Mal zu wenige.')
_t('TiramisuBowl','Ein ganzes Tiramisu nur für mich allein, das war früher höchstens ein Traum. Jetzt mache ich es in der kleinen Form:','Ein ganzes Tiramisu, und du musst mit niemandem teilen? Das geht in der kleinen Form:')
_t('Karamellpudding','Du machst ihn am Tag vorher und hast am Feiertag deine Ruhe:','Du machst ihn am Tag vorher und musst ihn nur noch stürzen:')
_t('Eierschecke','Eierschecke wie aus Sachsen, mit allen','Eierschecke kommt aus Sachsen, hier mit allen')
_t('Schneewittchen','Der Schneewittchenkuchen von Omas Kaffeetafel: saftiger','Schneewittchenkuchen für die Kaffeetafel: saftiger')
_t('Zebrakuchen','Zebrakuchen wie früher auf dem Kindergeburtstag:','Zebrakuchen kennt fast jeder vom Kindergeburtstag:')
_t('Sonntagsbraten','zwei Stunden im Ofen geschmort,','langsam im Ofen geschmort,')
_t('Tortilla','mit dem gesalzenen Skyr als Dip servieren','mit dem gesalzenen Skyr und etwas gehackter Petersilie als Dip servieren','schritte'); NEU['Tortilla']['ex']=list(NEU['Tortilla']['ex'])+['etwas Petersilie']   # Foto zeigt Kräuter im Dip
_t('BirneHeleneBowl','Glasform','Auflaufform','schritte')
for _z in NEU['BirneHeleneBowl']['zutaten']:
    if _z['name']=='Erythrit': _z['name']='Erythrit oder 10 g Zucker'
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
