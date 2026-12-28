import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G147"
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
# G147 – Mo 4.1.2027: 22 Rezeptbilder im 24er-Raster (dazu B5 06:00 und MW38 14:00). Fotos: GPT Image.
NUT.setdefault('mienudeln',(350,12,70,1.5)); NUT.setdefault('semmelbroesel',(350,10,70,2)); NUT.setdefault('weisskohl',(25,1.3,4,0.2)); NUT.setdefault('sojasauce',(60,8,6,0)); NUT.setdefault('karotten',(39,0.8,6.8,0.3))   # wie im Test-Reel (trextra.py)
NEU=dict(
 WinterWoelkchen=_rep('g119','WinterWoelkchen', hook='Ohne Butter, ohne Mehl:', tags='#wölkchen #zimt #quark #backen #fitmitkev', z="cinnamon almond clouds"),
 KaesekuchenOhneBoden=_rep('g131','KaesekuchenOhneBoden', hook='Alles in eine Schüssel:', tags='#käsekuchen #ohneboden #quark #backen #fitmitkev', name='Käsekuchen ohne Boden in leicht', z="crustless cheesecake"),
 Nussecken=_rep('g131','Nussecken', hook='Mit Schokospitzen:', tags='#nussecken #wievombäcker #haselnuss #backen #fitmitkev', z="nut triangles"),
 HimbeerBowl=_rep('g129','HimbeerBowl', hook='Nur für dich:', tags='#käsekuchen #himbeeren #bowl #nurfürdich #fitmitkev', z="raspberry cheesecake bowl"),
 Puddingbrezel=_rep('g131','Puddingbrezel', hook='Wie vom Bäcker:', tags='#puddingbrezel #wievombäcker #pudding #backen #fitmitkev', z="pudding pretzels"),
 HandbrotChampignon=_rep('g114','HandbrotChampignon', hook='Mit Pilzen und Käse:', tags='#handbrot #champignons #ohnehefe #überbacken #fitmitkev', z="stuffed bread with mushrooms"),
 Spiegeleikuchen=_rep('g129','Spiegeleikuchen', hook='Der Hingucker:', tags='#spiegeleikuchen #blechkuchen #aprikosen #backen #fitmitkev', z="fried egg cake"),
 Pide=_rep('g127','Pide', hook='Wie vom Imbiss:', tags='#pide #türkisch #imbiss #hackfleisch #fitmitkev', z="pide"),
 GebrateneNudeln=dict(key='GebrateneNudeln', suess=False, hook='Wie vom Asia-Imbiss:', titel=['GEBRATENE NUDELN','MIT BACKHÄHNCHEN'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('480 g','Hähnchenbrustfilet','haehnchenbrust','haehnchen',480),Z('3 Stück','Eier','eier','ei',st=3),Z('50 g','Semmelbrösel','semmelbroesel','semmelbroesel',50),Z('200 g','Mie-Nudeln','spaghetti','mienudeln',200),Z('2 Stück','Karotten','karotten','karotten',200),Z('200 g','Weißkohl','weisskohl','weisskohl',200),Z('5 EL','Sojasoße','sojasauce','sojasauce',75),Z('1 EL','Öl','oel','oel',12)],
  ex=['4 Frühlingszwiebeln','1 Zehe Knoblauch','1 TL Paprikapulver, Salz, Pfeffer'],
  intro='Gebratene Nudeln mit Backhähnchen, wie du sie vom Asia-Imbiss kennst. Der Unterschied: Das Hähnchen wird im Ofen knusprig statt in der Fritteuse, und für die Nudeln reicht ein Esslöffel Öl. Dazu viel Gemüse und Ei: {k} kcal und {p} g Eiweiß pro Portion statt 850 aus der Box!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Das Hähnchen flach drücken, würzen, in 1 verquirltem Ei und dann in den Semmelbröseln wenden. Auf Backpapier 20–25 Minuten knusprig und durch backen.','Die Nudeln nach Packung garen und abgießen. Karotten und Weißkohl in feine Streifen schneiden, Frühlingszwiebeln in Ringe.','Das Öl in einer großen Pfanne oder im Wok erhitzen, Gemüse und Knoblauch 4 Minuten scharf anbraten. Zur Seite schieben, 2 Eier hineinschlagen und stocken lassen.','Nudeln und Sojasoße dazugeben und 2 Minuten kräftig braten. Das Hähnchen in Streifen schneiden und darauflegen.'],
  frage='Gebratene Nudeln: mit Hähnchen oder nur mit Gemüse?', tags='#gebratenenudeln #asiatisch #hähnchen #imbiss #fitmitkev', name='Gebratene Nudeln mit Ofen-Backhähnchen', menge='4 Portionen', emo='🍜', z="fried noodles with chicken"),
 DuploBowl=_rep('g127','DuploBowl', hook='Waffel, Nougat, Schoko:', tags='#duplo #bowl #nougat #nurfürdich #fitmitkev', z="nougat bowl"),
 HackSchnecken=_rep('g125','HackSchneckenBuch', hook='Hackfleisch im Teig:', tags='#hackfleisch #schnecken #ohnehefe #abendessen #fitmitkev', name='Hackfleisch-Schnecken aus Skyr-Teig', emo='😋', z="savory rolls"),
 Tortellini=_rep('g93','Tortellini', hook='Cremig aus der Pfanne:', exnut=[(45,0,0,5)], name='Tortellini in Schinken-Soße ohne Sahne', menge='4 Portionen, 1 große Pfanne', emo='😋', tags='#tortellini #schinken #pasta #schnelleküche #fitmitkev', z="tortellini in ham cream sauce"),
 LinzerTorte=_rep('g126','LinzerTorte', hook='Vom Blech:', tags='#linzertorte #blechkuchen #haselnuss #backen #fitmitkev', z="linzer tart"),
 Schlafrock=_rep('g128','Schlafrock', hook='Knusprig verpackt:', tags='#würstchenimschlafrock #fingerfood #kinderessen #ohnehefe #fitmitkev', z="sausages in dough"),
 MohnStreuselkuchen=_rep('g88','MohnStreuselkuchen', hook='Mit knusprigen Streuseln:', name='Mohn-Streuselkuchen vom Blech', menge='12 Stücke, Blech 25 × 35 cm', emo='😍', tags='#mohnkuchen #streuselkuchen #blechkuchen #backen #fitmitkev', z="poppy seed crumble cake"),
 YesToertchen=_rep('g128','YesToertchen', hook='Aus der Schulpause:', tags='#yestörtchen #kindheit #schokolade #backen #fitmitkev', z="small chocolate cakes"),
 LoeffelCookie=_rep('us1','LoeffelCookie', hook='Warm aus dem Ofen:', tags='#cookie #löffelcookie #schokolade #backen #fitmitkev', z="spoon cookie"),
 ApfelPuddingStreusel=_rep('g127','ApfelPuddingStreusel', hook='Drei Schichten Glück:', menge='12 Stücke, Blech 25 × 35 cm', tags='#apfelkuchen #streuselkuchen #pudding #blechkuchen #fitmitkev', z="apple pudding crumble cake"),
 HaehnchenNudelauflauf=_rep('g129','HaehnchenNudelauflaufBuch', hook='Aus meinem Kochbuch:', tags='#nudelauflauf #hähnchen #brokkoli #auflauf #fitmitkev', z="chicken pasta casserole"),
 Samtkuchen=_rep('us1','Samtkuchen', hook='Zart wie Samt:', tags='#samtkuchen #vanillekuchen #frischkäsecreme #backen #fitmitkev', z="white velvet cake"),
 Donauwelle=_rep('g122','Donauwelle', hook='Klassiker vom Blech:', tags='#donauwelle #kirschen #blechkuchen #backen #fitmitkev', z="donauwelle"),
 BrownieKaesekuchen=_rep('g127','BrownieKaesekuchen', hook='Zwei Kuchen in einem:', tags='#brownie #käsekuchen #schokolade #backen #fitmitkev', z="brownie cheesecake"),
)
for _n in ('HackSchnecken','HaehnchenNudelauflauf'): _META[_n]=_META[_n+'Buch']; NEU[_n]['key']=_n
def _t(k,a,b):
    r=NEU[k]; alt=r['intro']; r['intro']=alt.replace(a,b); assert r['intro']!=alt,(k,a)
_t('WinterWoelkchen','Nach den Kokos-Wölkchen kommt die Wintersorte: mit Zimt, Vanille und gemahlenen Mandeln. Sie zergehen genauso auf der Zunge und kommen wieder ganz ohne Butter und Mehl aus','Kleine Wölkchen mit Zimt, Vanille und gemahlenen Mandeln: Sie zergehen auf der Zunge und kommen ganz ohne Butter und Mehl aus'); _t('WinterWoelkchen','für ein Butterplätzchen','für einen Butterkeks mit Mandeln')
_t('KaesekuchenOhneBoden','Käsekuchen ohne Boden, so wie Oma ihn gebacken hat: hoch','Käsekuchen ohne Boden, hoch')
_t('HandbrotChampignon','Das Handbrot vom Weihnachtsmarkt kam bei euch richtig gut an, deshalb gibt es jetzt die zweite Sorte, die es an jedem Stand gibt: Champignons und Käse. Außen','Handbrot mit Champignons und Käse: außen'); _t('HandbrotChampignon','für ein Handbrot vom Stand','für ein Handbrot mit Hefeteig und Sahnesoße')
_t('YesToertchen','wie früher in der Schulpause','aus der Schulpause, jetzt in leicht')
_t('Schlafrock','wie früher auf jeder Party','für Groß und Klein')
_t('MohnStreuselkuchen','vom Blech wie bei Oma: Skyr-Boden','vom Blech in leicht: Skyr-Boden'); _t('MohnStreuselkuchen','Ohne Zucker, ohne fertige Mohnback-Mischung, 12 Stücke','Ganz ohne fertige Mohnback-Mischung')
_t('Donauwelle','wie bei Oma: heller','in leicht: heller')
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
