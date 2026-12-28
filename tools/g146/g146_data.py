import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G146"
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
# G146 – Di 29.12.2026 bis So 3.1.2027: 22 Zusatz-Bilder, 3–4 je Tag (Kev Mo 28.12., 13:41: bis Di 5.1. mehr Rezeptbilder). Fotos: GPT Image.
NEU=dict(
 Kaesespaetzle=_rep('g110','Kaesespaetzle', hook='Wie auf der Hütte:', tags='#käsespätzle #spätzle #hüttenzauber #überbacken #fitmitkev', name='Käsespätzle wie auf der Hütte', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🧀', z="cheese spaetzle"),
 QuarkGugelhupf=_rep('g122','QuarkGugelhupf', hook='Saftig und locker:', tags='#gugelhupf #quarkkuchen #kaffeezeit #backen #fitmitkev', name='Quark-Gugelhupf in leicht', z="bundt cake"),
 KinderBuenoBowl=_rep('g120','KinderBuenoBowl', hook='Haselnuss zum Löffeln:', tags='#kinderbueno #bowl #haselnuss #nurfürdich #fitmitkev', z="hazelnut bowl"),
 Enchiladas=_rep('g106','Enchiladas', hook='Überbacken aus dem Ofen:', tags='#enchiladas #tortilla #auflauf #familienessen #fitmitkev', name='Enchiladas mit Hähnchen aus dem Ofen', menge='4 Portionen, 8 Stück', emo='🌯', z="enchiladas"),
 CurrywurstPommes=_rep('g123','CurrywurstPommes', hook='Wie von der Bude:', tags='#currywurst #pommes #ohnefritteuse #imbiss #fitmitkev', z="currywurst with fries"),
 Pastitsio=_rep('g110','Pastitsio', hook='Wie in Griechenland:', tags='#pastitsio #griechisch #auflauf #nudelauflauf #fitmitkev', name='Pastitsio in leicht', menge='4 Portionen, Auflaufform', emo='😍', z="pastitsio"),
 Amerikaner=_rep('g125','Amerikaner', hook='Wie vom Bäcker:', tags='#amerikaner #bäcker #kindheit #backen #fitmitkev', z="amerikaner pastries"),
 GewuerzKaesekuchen=_rep('g116','GewuerzKaesekuchen', hook='Zwei Kuchen in einem:', tags='#gewürzkuchen #käsekuchen #blechkuchen #backen #fitmitkev', z="spice cake with cheesecake layer"),
 PizzaWrap=_rep('g100','PizzaWrap', hook='Aus körnigem Frischkäse:', tags='#pizzawrap #körnigerfrischkäse #ohnemehl #pizza #fitmitkev', name='Pizza-Wrap aus körnigem Frischkäse', menge='2 Wraps', emo='🍕', z="pizza wrap"),
 EierlikoerSkyrKuchen=_rep('g120','EierlikoerSkyrKuchen', hook='Für die Kaffeetafel:', tags='#eierlikör #skyrkuchen #käsekuchen #backen #fitmitkev', frage='Eierlikör: im Kuchen oder lieber pur dazu?', z="eggnog cheesecake"),
 Windbeutel=_rep('g110','Windbeutel', hook='Luftig gefüllt:', tags='#windbeutel #kirschen #vanillecreme #backen #fitmitkev', name='Windbeutel mit Kirschen', menge='8 Stück', emo='🍒', z="cream puffs"),
 Fruehstuecksbroetchen=_rep('g103','Fruehstuecksbroetchen', hook='Frisch aus dem Ofen:', tags='#brötchen #frühstück #ohnehefe #backen #fitmitkev', name='Frühstücksbrötchen ohne Hefe', menge='8 Brötchen', emo='🥖', z="bread rolls"),
 Poffertjes=_rep('g91','Poffertjes', hook='Klein und fluffig:', tags='#poffertjes #minipfannkuchen #pfannkuchen #frühstück #fitmitkev', name='Poffertjes mit Skyr', menge='4 Portionen', emo='🥞', z="poffertjes"),
 RaffaelloTorte=_rep('g113','RaffaelloTorte', hook='Ohne Backen:', tags='#raffaellotorte #ohnebacken #kokos #torte #fitmitkev', z="coconut cake"),
 LasagneSuppe=_rep('g103','LasagneSuppe', hook='Schmeckt wie Lasagne:', tags='#lasagnesuppe #onepot #suppe #familienessen #fitmitkev', name='Lasagne-Suppe aus einem Topf', menge='4 Teller', emo='🍅', z="lasagna soup"),
 PrinzenrolleBowl=_rep('g123','PrinzenrolleBowl', hook='Kekse zum Löffeln:', tags='#prinzenrolle #bowl #schokolade #nurfürdich #fitmitkev', z="cookie bowl"),
 GefuellteZucchini=_rep('g106','GefuellteZucchini', hook='Mit Hack und Käse:', tags='#gefülltezucchini #hackfleisch #überbacken #abendessen #fitmitkev', name='Gefüllte Zucchini mit Hack und Käse', menge='4 Portionen', emo='🧀', z="stuffed zucchini"),
 Hefezopf=_rep('g116','Hefezopf', hook='Fluffig zum Frühstück:', tags='#hefezopf #wievombäcker #frühstück #backen #fitmitkev', z="braided loaf"),
 BiscoffBowl=_rep('g108','BiscoffBowl', hook='Mit Karamellkeks:', tags='#lotusbiscoff #bowl #karamell #nurfürdich #fitmitkev', name='Lotus-Biscoff-Bowl nur für dich', menge='1 Bowl', emo='🍪', z="caramel cookie bowl"),
 Cevapcici=_rep('g98','Cevapcici', hook='Wie vom Balkan-Grill:', tags='#cevapcici #balkan #ofenpommes #abendessen #fitmitkev', name='Cevapcici mit Ofen-Pommes', menge='4 Portionen', emo='🔥', z="cevapcici"),
 Schuettkuchen=_rep('g120','Schuettkuchen', hook='Schütten statt rühren:', tags='#kirschkuchen #schüttkuchen #kirschen #backen #fitmitkev', z="cherry dump cake"),
 Eiweissbroetchen=_rep('g113','Eiweissbroetchen', hook='Ohne Mehl & ohne Hefe:', tags='#eiweißbrötchen #frühstück #körnigerfrischkäse #ohnemehl #fitmitkev', z="oat rolls"),
)
def _t(k,a,b):
    r=NEU[k]; alt=r['intro']; r['intro']=alt.replace(a,b); assert r['intro']!=alt,(k,a)
_t('PizzaWrap','Der Wrap aus körnigem Frischkäse war am Freitag euer zweitliebstes Rezept. Hier kommt er als Pizza: derselbe Teig aus nur zwei Zutaten','Pizza zum Aufrollen: ein Teig aus nur zwei Hauptzutaten')
_t('EierlikoerSkyrKuchen','die Eierlikörtorte vom Konditor','ein Stück klassische Eierlikörtorte')
_t('EierlikoerSkyrKuchen','auf dünnem Keksboden mit dem Geschmack, den die Kaffeetafel liebt','auf dünnem Keksboden und genau richtig für die Kaffeetafel')
_t('QuarkGugelhupf','Der Quark-Gugelhupf von Omas Kaffeetafel: saftig','Ein Gugelhupf für die Kaffeetafel: saftig')
_t('Windbeutel','wie aus der Konditorei: luftiger','zum Selbermachen: luftiger'); _t('Windbeutel','einen Sahne-Windbeutel vom Konditor','einen Windbeutel mit Sahne')
_t('Poffertjes','Poffertjes wie vom Weihnachtsmarkt, nur ohne Butterberg und Puderzucker-Lawine','Poffertjes ganz ohne Butterberg und Puderzucker-Lawine'); _t('Poffertjes','für eine Portion vom Stand','für eine Portion mit Butter und Puderzucker')
_t('GewuerzKaesekuchen','Omas Gewürzkuchen vom Blech gehört zu euren absoluten Lieblingen, Käsekuchen sowieso. Hier kommt beides zusammen','Gewürzkuchen oder Käsekuchen? Hier kommt beides zusammen')
_t('Eiweissbroetchen','Mein Eiweißbrot aus körnigem Frischkäse war einer eurer liebsten Beiträge, jetzt gibt es dasselbe als Brötchen fürs Sonntagsfrühstück: ohne','Eiweißbrot kennst du schon? Hier kommt dasselbe als Brötchen fürs Sonntagsfrühstück: ohne')
_t('Fruehstuecksbroetchen','für das Croissant vom Bäcker','für ein Buttercroissant vom Bäcker')
for _k in ('BiscoffBowl',): NEU[_k]['schritte']=[s.replace('Glasform','Auflaufform') for s in NEU[_k]['schritte']]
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
