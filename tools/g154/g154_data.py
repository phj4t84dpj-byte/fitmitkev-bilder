import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G154"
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
# G154 – Mo 11.1.2027: 23 Rezeptbilder im 24er-Raster (dazu B6 14:00). Fotos: halb Seedream 5.5 (C), halb GPT Image (A).
# Brot-Bild 07:35 = Eiweißbrot (neues Foto). Bundle 19:35 = Bratwurst mit Sauerkraut & Püree (Wohlfühlküche S. 25).
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5))
NEU=dict(
 RaffaelloBowl=_rep('g137','RaffaelloBowl', hook='Kokos trifft Mandel:', tags='#raffaello #kokos #bowl #nurfürdich #fitmitkev', z="coconut almond bowl"),
 Zitronenkuchen=_rep('g138','Zitronenkuchen', hook='Eine Schüssel, 6 Zutaten:', tags='#zitronenkuchen #ohnemehl #saftigerkuchen #backen #fitmitkev', z="lemon cake"),
 Eiweissbrot=_rep('g138','Eiweissbrot', hook='Verrühren statt kneten:', tags='#eiweißbrot #brotbacken #frühstück #pausenbrot #fitmitkev', frage='Pausenbrot: süß oder herzhaft belegt?', z="cottage cheese bread"),
 FantaKuchen=_rep('g138','FantaKuchen', hook='Vom Kindergeburtstag:', tags='#fantakuchen #blechkuchen #mandarinen #backen #fitmitkev', z="orange soda sheet cake"),
 OmelettRoellchen=_rep('g104','OmelettRoellchen', hook='In 15 Minuten fertig:', tags='#omelett #spinat #feta #frühstück #fitmitkev', frage='Morgens lieber süß oder herzhaft?', z="spinach feta omelette rolls"),
 Butterkekskuchen=_rep('g135','Butterkekskuchen', hook='Schmeckt wie Kindheit:', tags='#butterkekskuchen #blechkuchen #kekskuchen #backen #fitmitkev', z="butter biscuit sheet cake"),
 PhiladelphiaTorte=_rep('g137','PhiladelphiaTorte', hook='Der Ofen bleibt aus:', tags='#philadelphiatorte #ohnebacken #kühlschranktorte #zitrone #fitmitkev', z="lemon cream cheese torte"),
 MonteBowl=_rep('g137','MonteBowl', hook='Wie aus dem Kühlregal:', tags='#monte #bowl #nurfürdich #schokolade #fitmitkev', z="chocolate hazelnut cream bowl"),
 PizzaMuffins=_rep('g96','PizzaMuffins', hook='Für die Brotdose:', tags='#pizzamuffins #brotdose #snack #mealprep #fitmitkev', frage='Brotdose: lieber belegtes Brot oder so etwas?', z="pizza muffins"),
 KartoffelBaellchen=_rep('g127','KartoffelBaellchen', hook='Knusprig ohne Fritteuse:', tags='#kartoffeln #airfryer #heißluftfritteuse #snack #fitmitkev', frage='Kartoffel-Bällchen: als Beilage oder einfach so?', z="crispy potato balls"),
 Bolognese=_rep('g145','Bolognese', hook='Mit richtig viel Soße:', tags='#bolognese #spaghetti #pasta #familienessen #fitmitkev', z="spaghetti bolognese"),
 Moehrenkuchen=_rep('g134','Moehrenkuchen', hook='Auch nach Tagen saftig:', tags='#möhrenkuchen #rüblikuchen #blechkuchen #backen #fitmitkev', z="carrot sheet cake"),
 PaprikaRahmBuch=_rep('g131','PaprikaRahmBuch', hook='Eine Pfanne, cremige Soße:', tags='#rahmhähnchen #paprika #hähnchen #schnelleküche #fitmitkev', z="paprika cream chicken"),
 Bananenbrot=_rep('g107','Bananenbrot', hook='Reife Bananen?', titel=['BANANENBROT','WIE IM CAFÉ'], tags='#bananenbrot #reifebananen #resteverwertung #backen #fitmitkev', frage='Bananen mit braunen Punkten: essen oder backen?', z="banana bread"),
 Puddingschnecken=_rep('g120','Puddingschnecken', hook='Ohne Hefe, ohne Warten:', tags='#puddingschnecken #ohnehefe #bäcker #backen #fitmitkev', z="custard raisin rolls"),
 Rosenkuchen=_rep('g134','Rosenkuchen', hook='Aufgerollt und gebacken:', tags='#rosenkuchen #nusskuchen #ohnehefe #backen #fitmitkev', z="nut rose cake"),
 BrownieBowl=_rep('g145','BrownieBowl', hook='Warm aus dem Ofen:', tags='#brownie #bowl #schokolade #nurfürdich #fitmitkev', z="brownie bowl"),
 CordonBleu=_rep('g103','CordonBleu', hook='Außen knusprig, innen Käse:', tags='#cordonbleu #hähnchen #ofengericht #abendessen #fitmitkev', z="chicken cordon bleu"),
 Champignons=_rep('g137','Champignons', hook='Wie von der Kirmes:', tags='#champignons #knoblauch #pfannengericht #imbiss #fitmitkev', z="garlic mushrooms"),
 BratwurstKraut=dict(key='BratwurstKraut', suess=False, hook='Hausmannskost in leicht:', titel=['BRATWURST','MIT KRAUT & PÜREE'], portion='pro Portion', anzahl=4, vs=850, fix=(440,25,None,None),
  zutaten=[Z('4 Stück','Geflügel-Bratwürste (400 g)','bratwurst','bratwurst',400),Z('500 g','Sauerkraut','sauerkraut','sauerkraut',500),Z('1 kg','Kartoffeln (mehlig)','kartoffeln','kartoffeln',1000),Z('200 ml','Milch (1,5 %)','milch','milch',200),Z('10 g','Butter','butter','butter',10),Z('1 Stück','Rote Zwiebel','rote_zwiebel','zwiebel',st=1)],
  ex=['1 Lorbeerblatt','Salz, Pfeffer, Muskat'],
  intro='Bratwurst, Sauerkraut und cremiges Kartoffelpüree: ein Teller, der satt macht. Mit Geflügel-Bratwurst (höchstens 200 kcal pro 100 g) und Milch statt Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 850!',
  schritte=['Die Kartoffeln schälen, würfeln und in Salzwasser 20 Minuten weich kochen.','Die Zwiebel in Ringe schneiden und in einem Topf glasig dünsten. Sauerkraut und Lorbeerblatt dazugeben und mit 100 ml Wasser 15 Minuten köcheln lassen.','Die Bratwürste in einer beschichteten Pfanne ohne Fett rundum 10 Minuten braten.','Die Kartoffeln abgießen, mit warmer Milch und Butter stampfen und mit Salz, Pfeffer und Muskat abschmecken.','Das Lorbeerblatt entfernen und alles zusammen anrichten.'],
  frage='Bratwurst: mit Senf oder mit Ketchup?', tags='#bratwurst #sauerkraut #kartoffelpüree #hausmannskost #fitmitkev', name='Bratwurst mit Sauerkraut und Kartoffelpüree', menge='4 Portionen', emo='😋', z="bratwurst with sauerkraut and mash"),
 Schinkennudeln=_rep('g96','Schinkennudeln', hook='Schnell aus der Pfanne:', tags='#schinkennudeln #nudeln #schnelleküche #familienessen #fitmitkev', frage='Schinkennudeln: mit Ei oder mit Käse?', z="ham and egg noodles"),
 Obstboden=_rep('g136','Obstboden', hook='Bunt wie auf der Kaffeetafel:', titel=['OBSTBODEN','IN LEICHT'], tags='#obstboden #obstkuchen #tortenguss #kaffeezeit #fitmitkev', z="fruit flan"),
 Sachertorte=_rep('g134','Sachertorte', hook='Der Klassiker aus Wien:', tags='#sachertorte #schokotorte #aprikose #torte #fitmitkev', z="chocolate apricot torte"),
)
def _t(k,a,b,f='intro'):
    r=NEU[k]
    if f=='schritte': alt=list(r['schritte']); r['schritte']=[x.replace(a,b) for x in alt]; assert r['schritte']!=alt,(k,a)
    else: alt=r[f]; r[f]=alt.replace(a,b); assert r[f]!=alt,(k,a)
_t('RaffaelloBowl','In 12 Minuten gebacken, und die Pralinenschachtel vom Fest kann zu bleiben:','In 12 Minuten gebacken, und die Pralinenschachtel kann zu bleiben:')
_t('FantaKuchen','Der Fanta-Kuchen vom Kindergeburtstag passt genauso gut auf das Silvester-Buffet: ein','Den Fanta-Kuchen vom Kindergeburtstag kennt jeder: ein')
_t('FantaKuchen','Ein ganzes Blech für alle, am Vortag gebacken.','Ein ganzes Blech für alle.')
_t('PhiladelphiaTorte','am Vortag gemacht und zu Silvester einfach aus dem Kühlschrank geholt.','am Vortag gemacht und einfach aus dem Kühlschrank geholt.')
_t('Moehrenkuchen','Möhrenkuchen ist der dankbarste Kuchen für die Feiertage: Er','Möhrenkuchen ist der dankbarste Kuchen überhaupt: Er')
_t('Champignons','nur gleich eine ganze Pfanne fürs Buffet:','nur gleich eine ganze Pfanne für alle:')
_t('Schinkennudeln','Schinkennudeln wie bei Oma: aus einer Pfanne,','Schinkennudeln aus einer Pfanne:')
NEU['CordonBleu']['ex']=list(NEU['CordonBleu']['ex'])+['etwas Petersilie für die Kartoffeln']
_t('Bananenbrot','Bananenbrot wie im Café: saftig, nach Zimt duftend, mit knackigen Haselnüssen obendrauf. Gesüßt wird nur mit drei sehr reifen Bananen, ganz ohne Haushaltszucker und ohne Butter:','Die Bananen haben schon braune Punkte? Genau dann schmeckt Bananenbrot am besten: saftig, nach Zimt duftend, mit knackigen Haselnüssen obendrauf. Drei sehr reife Bananen machen es süß, Butter braucht es keine:')
_t('Obstboden','braucht keine Sahne, und auf einmal sitzt man wieder bei Oma in der Küche:','und Sahne braucht es keine:')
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
_META['Bananenbrot'].update(NAME='Bananenbrot aus reifen Bananen',MENGE='12 Scheiben, Kastenform 25 cm')
_META['Schinkennudeln'].update(NAME='Schinkennudeln mit Ei und Käse'); _META['Obstboden'].update(NAME='Obstboden mit Pudding und Tortenguss'); _META['BrownieBowl'].update(MENGE='1 Bowl, kleine Auflaufform 15 × 10 cm'); _META['Bolognese'].update(EMO='🍝'); _META['PizzaMuffins'].update(EMO='🍕')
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
