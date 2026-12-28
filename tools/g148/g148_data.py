import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G148"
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
# G148 – Di 5.1.2027 (Tag 2 im 30-Tage-Plan): 23 Rezeptbilder im 24er-Raster (dazu M2 14:00). Fotos: GPT Image.
NUT.setdefault('baguette',(260,8,54,1.5)); NUT.setdefault('rinderhack',(130,21,0,5))
NEU=dict(
 KokosWoelkchen=_rep('g132','KokosWoelkchen', hook='Aus nur 5 Zutaten:', tags='#kokoswölkchen #wölkchen #kokos #backen #fitmitkev', z="coconut clouds"),
 Quarkbroetchen=_rep('g87','Quarkbroetchen', hook='Zum Frühstück:', tags='#quarkbrötchen #frühstück #ohnehefe #backen #fitmitkev', z="quark rolls"),
 BlitzKaesekuchen=_rep('g131','BlitzKaesekuchen', hook='10 Minuten Arbeit:', tags='#käsekuchen #blitzrezept #keksboden #backen #fitmitkev', z="quick cheesecake"),
 ApfelstrudelBowl=_rep('g130','ApfelstrudelBowl', hook='Nur für dich:', tags='#apfelstrudel #bowl #nurfürdich #zimt #fitmitkev', z="apple strudel bowl"),
 LaugenBrezeln=_rep('g118','LaugenBrezeln', hook='Wie vom Bäcker:', tags='#brezeln #laugengebäck #wievombäcker #ohnehefe #fitmitkev', z="pretzels"),
 KFFladen=_rep('g131','KFFladen', hook='Aus nur 2 Zutaten:', tags='#körnigerfrischkäse #fladenbrot #wrap #ohnemehl #fitmitkev', z="cottage cheese flatbread wrap"),
 Butterkuchen=_rep('g132','Butterkuchen', hook='Knusprig mit Mandeln:', tags='#butterkuchen #blechkuchen #mandeln #backen #fitmitkev', z="butter sheet cake"),
 Schichtsalat=_rep('g132','Schichtsalat', hook='Am Abend vorbereitet:', tags='#schichtsalat #übernachtsalat #mealprep #salat #fitmitkev', z="layered salad"),
 CurrywurstAuflauf=_rep('g132','CurrywurstAuflauf', hook='Imbiss für alle:', tags='#currywurst #auflauf #kartoffeln #imbiss #fitmitkev', z="currywurst casserole"),
 Milchreis=_rep('g132','Milchreis', hook='Cremig und warm:', name='Milchreis mit Zimt und Kirschen', tags='#milchreis #zimt #kirschen #nachtisch #fitmitkev', z="rice pudding"),
 CheeseburgerBrot=dict(key='CheeseburgerBrot', suess=False, hook='Burger trifft Knoblauch:', titel=['CHEESEBURGER','KNOBLAUCHBROT'], portion='pro Portion', anzahl=4, vs=750,
  zutaten=[Z('4 Stück','Baguettebrötchen','broetchen_vom_vortag','baguette',240),Z('400 g','Rinderhack (mager)','rinderhack','rinderhack',400),Z('100 g','Käse light in Scheiben','kaesescheiben','kaesescheiben',100),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),Z('60 g','Gewürzgurken','gewuerzgurken','gurken',60),Z('2 EL','Ketchup','ketchup','ketchup',30),Z('1 EL','Senf','senf','senf',15),Z('20 g','Butter (weich)','butter','butter',20)],
  ex=['2 Zehen Knoblauch','1 EL gehackte Petersilie','Salz, Pfeffer, Paprikapulver'],
  intro='Cheeseburger und Knoblauchbrot in einem: Baguettebrötchen mit Knoblauchbutter, darauf würziges Hack mit Ketchup und Senf, geschmolzener Käse und Gewürzgurken. Zwei Hälften pro Person und nach 25 Minuten auf dem Tisch: {k} kcal und {p} g Eiweiß pro Portion statt 750 für einen Cheeseburger mit einem Stück Kräuterbaguette!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Baguettebrötchen aufschneiden. Die Butter mit gepresstem Knoblauch, Petersilie und einer Prise Salz verrühren, dünn auf die Schnittflächen streichen und 4 Minuten im Ofen anrösten.','Das Hack mit der gewürfelten Zwiebel in einer beschichteten Pfanne krümelig braten. Ketchup und Senf unterrühren und mit Salz, Pfeffer und Paprikapulver würzen.','Das Hack auf den 8 Hälften verteilen, die Käsescheiben zuschneiden und darauflegen. 8 Minuten überbacken, bis der Käse geschmolzen ist.','Die Gewürzgurken in Scheiben schneiden, darauf verteilen und sofort servieren.'],
  frage='Cheeseburger: mit Gurke oder ohne?', tags='#cheeseburger #knoblauchbrot #hackfleisch #abendessen #fitmitkev', name='Cheeseburger-Knoblauchbrot', menge='4 Portionen, 8 Hälften', emo='🍔', z="cheeseburger garlic bread"),
 Bananenkuchen=_rep('g127','Bananenkuchen', hook='Saftig mit Zimt-Creme:', tags='#bananenkuchen #blechkuchen #zimt #backen #fitmitkev', z="banana sheet cake"),
 KoenigsbergerKlopse=_rep('g131','KoenigsbergerKlopse', hook='Klassiker in leicht:', tags='#königsbergerklopse #kapern #klassiker #familienessen #fitmitkev', z="koenigsberger klopse"),
 Milchschnitten=_rep('g130','Milchschnitten', hook='Aus der Kindheit:', tags='#milchschnitte #selbstgemacht #kindheit #snack #fitmitkev', z="milk slices"),
 Selterskuchen=_rep('g132','Selterskuchen', hook='Fluffig dank Sprudel:', tags='#selterskuchen #blechkuchen #zitrone #backen #fitmitkev', z="sparkling water sheet cake"),
 SchokokussTorte=_rep('g122','SchokokussTorte', hook='Ganz ohne Backen:', tags='#schokokusstorte #ohnebacken #torte #kindergeburtstag #fitmitkev', z="chocolate kiss cake"),
 Nusskuchen=_rep('g126','Nusskuchen', hook='Mit knackiger Schokolade:', tags='#nusskuchen #blechkuchen #haselnuss #backen #fitmitkev', z="hazelnut sheet cake"),
 Waffeln=_rep('g132','Waffeln', hook='Innen weich, außen kross:', name='Waffeln mit Vanille aus dem Waffeleisen', tags='#waffeln #waffeleisen #vanille #backen #fitmitkev', z="waffles"),
 GnocchiAuflauf=_rep('g130','GnocchiAuflauf', hook='Für die ganze Familie:', tags='#gnocchi #auflauf #hackfleisch #familienessen #fitmitkev', z="gnocchi casserole"),
 Flammkuchen=_rep('g118','Flammkuchen', hook='In 20 Minuten fertig:', tags='#flammkuchen #skyrteig #abendessen #ohnehefe #fitmitkev', z="tarte flambee"),
 SchokokuchenBuch=dict(key='SchokokuchenBuch', suess=True, hook='Saftig und schokoladig:', titel=['SCHOKOKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=280, fix=(115,6,None,None),
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300),Z('300 g','Skyr','skyr','skyr',300),Z('4 Stück','Eier','eier','ei',st=4),Z('150 g','Erythrit oder 113 g Zucker','erythrit','erythrit',150),Z('40 g','Backkakao','backkakao','kakao',40),Z('150 ml','Milch (1,5 %)','milch','milch',150),Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100),Z('1 Päckchen','Backpulver','backpulver','backpulver',15)],
  ex=['1 Prise Salz'],
  intro='Saftiger Schokoladenkuchen mit dünner Schokoglasur, in 20 Quadrate geschnitten. Skyr macht den Teig saftig, darum braucht er weder Butter noch Öl: {k} kcal und {p} g Eiweiß pro Stück statt 280!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eier mit Erythrit (oder Zucker) 3 Minuten schaumig schlagen. Skyr und Milch unterrühren.','Mehl, Kakao, Backpulver und Salz mischen, darübersieben und kurz unterheben.','Den Teig auf ein Blech (30 × 40 cm) mit Backpapier streichen und 20–22 Minuten backen. Auskühlen lassen.','Die Schokolade schmelzen, dünn auf dem Kuchen verstreichen und fest werden lassen. In 20 Quadrate schneiden.'],
  frage='Schokokuchen: mit Kaffee oder mit einem Glas Milch?', tags='#schokokuchen #blechkuchen #schokolade #backen #fitmitkev', name='Schokokuchen vom Blech', menge='20 Stücke, Blech 30 × 40 cm', emo='🍫', z="chocolate sheet cake"),
 Traenenkuchen=_rep('g132','Traenenkuchen', hook='Mit goldenen Tropfen:', tags='#tränenkuchen #goldtröpfchentorte #käsekuchen #baiser #fitmitkev', z="teardrop cheesecake"),
 RocherKuchen=_rep('g131','RocherKuchen', hook='Mit Nougat und Nuss:', tags='#rocher #nougat #blechkuchen #backen #fitmitkev', z="hazelnut nougat cake"),
)
def _t(k,a,b):
    r=NEU[k]; alt=r['intro']; r['intro']=alt.replace(a,b); assert r['intro']!=alt,(k,a)
_t('BlitzKaesekuchen',', und er schmeckt wie bei Oma:',':')
_t('KFFladen','Das Fladenbrot, das gerade überall im Netz auftaucht: nur','Fladenbrot aus nur zwei Zutaten:'); _t('KFFladen','Fladenbrot aus nur zwei Zutaten: körniger','Dieses Fladenbrot braucht nur zwei Zutaten: körniger')
_t('Milchreis','Milchreis wie bei Oma, cremig','Milchreis, cremig'); _t('Milchreis','für Omas Milchreis mit Vollmilch','für Milchreis mit Vollmilch und Zucker'); NEU['Milchreis']['titel']=['MILCHREIS','MIT ZIMT']
_t('Selterskuchen','Nach Fanta-Kuchen und Cola-Kuchen kommt der Dritte im Bunde: der Selterskuchen. Das','Selterskuchen vom Blech, der Klassiker vom Kindergeburtstag: Das'); _t('Selterskuchen','bunte Streusel wie früher','bunte Streusel'); _t('Selterskuchen','nach Omas Tassenrezept','nach dem klassischen Tassenrezept')
_t('SchokokussTorte','vom Konditor','aus dem Café')
_t('Nusskuchen','vom Blech wie bei Oma: richtig','vom Blech in leicht: richtig')
_t('Waffeln','Waffeln wie sonntags bei Oma: außen','Waffeln für den Nachmittag: außen'); _t('Waffeln','für eine Waffel vom Weihnachtsmarkt','für eine große Waffel mit viel Butter und Zucker'); NEU['Waffeln']['titel']=['WAFFELN','MIT VANILLE']
_t('Traenenkuchen','Tränenkuchen wie bei Oma: cremiger','Tränenkuchen in leicht: cremiger')
_t('RocherKuchen','Nach dem Bounty-Kuchen kommt die nächste Praline als Blechkuchen: unten','Die Praline mit der goldenen Folie als Blechkuchen: unten')
_t('Schichtsalat','Am Abend vorher schichten, über Nacht durchziehen lassen und am nächsten Tag nur noch auf den Tisch stellen','Am Abend vorher schichten, über Nacht durchziehen lassen, und das Mittagessen für morgen ist fertig')
NEU['Quarkbroetchen'].update(name='Quarkbrötchen ohne Hefe',menge='8 Brötchen',emo='🥯'); _META['Quarkbroetchen'].update(NAME='Quarkbrötchen ohne Hefe',MENGE='8 Brötchen',EMO='🥯')
_t('KoenigsbergerKlopse','Königsberger Klopse wie bei Oma: zarte','Königsberger Klopse in leicht: zarte')
for _z in NEU['SchokokussTorte']['zutaten']:
    if 'Schokok' in _z['name']: assert _z['st']==8; _z.update(menge='10 Stück',st=10)      # so viele zeigt das Foto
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
