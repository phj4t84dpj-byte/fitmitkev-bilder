import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G155"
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
# G155 – Di 12.1.2027: 23 Rezeptbilder im 24er-Raster (dazu MW44 „7 Brotdosen“ 14:00). Fotos: halb Seedream 5.5 (C), halb GPT Image (A).
# Bundle 19:35 = Jägerschnitzel mit Rahmsoße (Wohlfühlküche S. 22).
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5))
NEU=dict(
 MohnkuchenBowl=_rep('g133','MohnkuchenBowl', hook='Warm mit Streuseln:', tags='#mohnkuchen #streuselkuchen #bowl #nurfürdich #fitmitkev', z="poppy seed crumble bowl"),
 Gewuerzkuchen=_rep('g137','Gewuerzkuchen', hook='Duftet nach Winter:', tags='#gewürzkuchen #blechkuchen #schokoguss #backen #fitmitkev', z="spice sheet cake"),
 KoernerBroetchen=_rep('g96','KoernerBroetchen', hook='Ohne Hefe, ohne Warten:', tags='#körnerbrötchen #brötchenbacken #ohnehefe #frühstück #fitmitkev', frage='Körnerbrötchen: mit Frischkäse oder mit Käse und Gurke?', z="seeded rolls"),
 Rosinenbroetchen=_rep('g139','Rosinenbroetchen', hook='Weich wie vom Bäcker:', tags='#rosinenbrötchen #ohnehefe #frühstück #backen #fitmitkev', z="raisin buns"),
 Tassenkuchen=_rep('g123','Tassenkuchen', hook='Nur eine Tasse nötig:', tags='#tassenkuchen #schokokuchen #mikrowelle #nurfürdich #fitmitkev', frage='Tassenkuchen: schon mal gemacht oder noch nie?', z="chocolate mug cake"),
 Rotweinkuchen=_rep('g139','Rotweinkuchen', hook='Saftig bis zum letzten Stück:', tags='#rotweinkuchen #rührkuchen #omasrezepte #backen #fitmitkev', z="red wine loaf cake"),
 SchokoLasagne=_rep('g139','SchokoLasagne', hook='Vier Schichten, kein Ofen:', tags='#schokolasagne #ohnebacken #kühlschrankkuchen #dessert #fitmitkev', z="no bake chocolate layer dessert"),
 PinguiBowl=_rep('g138','PinguiBowl', hook='Knackig, cremig, kalt:', tags='#pingui #bowl #schokolade #nurfürdich #fitmitkev', z="chocolate milk cream bowl"),
 HaehnchenTaschen=_rep('g138','HaehnchenTaschen', hook='Schmecken auch kalt:', tags='#brotdose #hähnchen #hähnchentaschen #mealprep #fitmitkev', frage='Mittagspause: lieber etwas Warmes oder etwas aus der Brotdose?', z="chicken cheese pockets"),
 Langos=_rep('g128','Langos', hook='Mit viel Knoblauch:', tags='#langos #ohnefritteuse #imbiss #knoblauch #fitmitkev', z="hungarian flatbread with cheese"),
 Ofenkartoffel=_rep('g136','Ofenkartoffel', hook='Außen knusprig, innen weich:', tags='#ofenkartoffel #kräuterquark #imbiss #kartoffeln #fitmitkev', z="loaded baked potatoes"),
 ApfelOhneMehl=_rep('g137','ApfelOhneMehl', hook='Alles in einer Schüssel:', tags='#apfelkuchen #ohnemehl #mandeln #backen #fitmitkev', z="almond apple cake"),
 TortelliniAuflauf=_rep('g123','TortelliniAuflauf', hook='Nichts vorkochen:', tags='#tortellini #auflauf #ofengericht #familienessen #fitmitkev', z="tortellini bake"),
 Stracciatella=_rep('g138','Stracciatella', hook='Wie aus der Eisdiele:', tags='#stracciatella #blechkuchen #kuchen #backen #fitmitkev', z="stracciatella sheet cake"),
 CremeBruleeBuch=_rep('g110','CremeBruleeBuch', hook='Knack, und dann cremig:', tags='#cremebrulee #dessert #nachtisch #vanille #fitmitkev', frage='Crème brûlée: schon mal selbst gemacht?', z="creme brulee"),
 SpaghettieisBowl=_rep('g139','SpaghettieisBowl', hook='Eisdiele für zu Hause:', tags='#spaghettieis #bowl #nurfürdich #erdbeeren #fitmitkev', frage='Spaghettieis: was war eure Lieblingssorte in der Eisdiele?', z="spaghetti ice cream style bowl"),
 Papageienkuchen=_rep('g139','Papageienkuchen', hook='Den kennt jedes Kind:', tags='#papageienkuchen #blechkuchen #kindergeburtstag #backen #fitmitkev', z="colorful sheet cake"),
 Doener=_rep('g139','Doener', hook='Mit alles, bitte:', tags='#döner #imbiss #fladenbrot #hähnchen #fitmitkev', frage='Döner: mit Knoblauchsoße oder mit scharfer Soße?', z="chicken doner"),
 WrapAuflauf=_rep('g139','WrapAuflauf', hook='Geschichtet statt gerollt:', tags='#wrap #auflauf #hackfleisch #familienessen #fitmitkev', z="tortilla bake"),
 CheeseburgerAuflauf=_rep('g138','CheeseburgerAuflauf', hook='Burger zum Löffeln:', tags='#cheeseburger #auflauf #nudelauflauf #hackfleisch #fitmitkev', z="cheeseburger pasta bake"),
 Jaegerschnitzel=dict(key='Jaegerschnitzel', suess=False, hook='Wie im Gasthaus:', titel=['JÄGERSCHNITZEL','MIT RAHMSOSSE'], portion='pro Portion', anzahl=4, vs=650, fix=(465,48,None,None),
  zutaten=[Z('4 Stück','Hähnchenschnitzel (600 g)','haehnchenbrust','haehnchen',600),Z('400 g','Champignons','champignons','champignons',400),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),Z('100 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',100),Z('100 g','Skyr','skyr','skyr',100),Z('30 g','Dinkelmehl','dinkelmehl','mehl',30),Z('200 g','Bandnudeln (roh)','nudeln','nudeln',200)],
  ex=['200 ml Gemüsebrühe, 1 EL Olivenöl','Salz, Pfeffer, Petersilie'],
  intro='Jägerschnitzel mit cremiger Pilz-Rahmsoße und Bandnudeln, ohne Panade und ohne Sahne. Mit Hähnchen statt Schwein und Skyr in der Soße: {k} kcal und {p} g Eiweiß pro Portion statt 650!',
  schritte=['Die Schnitzel salzen, pfeffern, dünn in Mehl wenden und in einer Pfanne mit dem Öl 3–4 Minuten pro Seite goldbraun braten. Herausnehmen und warm halten.','Champignons vierteln, Zwiebel würfeln und in derselben Pfanne 5 Minuten kräftig anbraten.','Mit Brühe ablöschen und 3 Minuten köcheln. Kochcreme einrühren, die Pfanne vom Herd nehmen und den Skyr unterrühren (nicht mehr kochen). Mit Salz, Pfeffer und Petersilie abschmecken.','Bandnudeln nach Packung kochen und mit den Schnitzeln und der Soße servieren.'],
  frage='Jägerschnitzel: mit Nudeln oder mit Pommes?', tags='#jägerschnitzel #rahmsoße #champignons #hausmannskost #fitmitkev', name='Jägerschnitzel mit Rahmsoße und Bandnudeln', menge='4 Portionen', emo='😋', z="chicken schnitzel with mushroom cream sauce"),
 Maulwurfkuchen=_rep('g135','Maulwurfkuchen', hook='Darunter steckt Banane:', tags='#maulwurfkuchen #schokokuchen #banane #backen #fitmitkev', z="mole cake"),
 Nusstorte=_rep('g134','Nusstorte', hook='Für die Kaffeetafel:', tags='#nusstorte #haselnuss #omasrezepte #torte #fitmitkev', z="hazelnut cream torte"),
)
def _t(k,a,b,f='intro'):
    r=NEU[k]
    if f=='schritte': alt=list(r['schritte']); r['schritte']=[x.replace(a,b) for x in alt]; assert r['schritte']!=alt,(k,a)
    else: alt=r[f]; r[f]=alt.replace(a,b); assert r[f]!=alt,(k,a)
_t('Rotweinkuchen','Mit Skyr statt Butter, der Alkohol verfliegt beim Backen. Passt auch gut auf den Silvestertisch:','Mit Skyr statt Butter. Ein Rest Alkohol bleibt beim Backen drin, für Kinder nimmst du einfach roten Traubensaft:')
_t('SchokoLasagne','und am Silvesterabend stellst du nur noch die Form auf den Tisch:','und am nächsten Tag stellst du nur noch die Form auf den Tisch:')
_t('HaehnchenTaschen','also genau richtig für das Silvester-Buffet oder einen Filmabend:','also genau richtig für die Brotdose am nächsten Tag:')
_t('Langos','Langos wie vom Weihnachtsmarkt, nur ohne Fritteuse: der','Langos wie vom Jahrmarkt, nur ohne Fritteuse: Der')
_t('Ofenkartoffel','So eine dicke Ofenkartoffel hole ich mir sonst am Imbissstand.','So eine dicke Ofenkartoffel gibt es sonst am Imbissstand.')
_t('Papageienkuchen','Zu Silvester ist er so bunt wie das Feuerwerk, und die Kinder dürfen beim Klecksen helfen:','Die Kinder dürfen beim Klecksen helfen:')
_t('Nusstorte','So kennt man die Nusstorte von den Kaffeetafeln an den Feiertagen.','So kennt man die Nusstorte von der Kaffeetafel am Sonntag.')
_t('Nusstorte','Den Boden waagerecht durchschneiden, mit der Hälfte der Creme füllen und mit dem Rest rundum einstreichen.','Den Boden zweimal waagerecht durchschneiden, mit zwei Dritteln der Creme füllen und mit dem Rest oben und rundum einstreichen.','schritte')
_t('Gewuerzkuchen','Wer nach den Feiertagen noch Lebkuchengewürz im Schrank hat, weiß jetzt, wohin damit:','Wer noch Lebkuchengewürz im Schrank hat, weiß jetzt, wohin damit:')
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
PLURAL={'HaehnchenTaschen','KoernerBroetchen','Rosinenbroetchen','Kaesebroetchen','KFKaesenudeln','OfenTacos'}
_META['KoernerBroetchen'].update(NAME='Körnerbrötchen aus Skyr-Teig',MENGE='8 Stück, Backblech',EMO='😍')
_META['CremeBruleeBuch'].update(NAME='Crème brûlée ohne Sahne',MENGE='4 Förmchen',EMO='🍮')
_META['MohnkuchenBowl'].update(MENGE='1 Bowl, kleine Auflaufform 15 × 10 cm'); _META['SpaghettieisBowl'].update(EMO='🍓')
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
