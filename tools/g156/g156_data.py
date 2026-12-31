import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE="G156"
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
# G156 – Mi 13.1.2027: 23 Rezeptbilder im 24er-Raster (dazu MW45 14:00). Fotos: halb Seedream 5.5 (C), halb GPT Image (A).
# 12:32 = K-Rezept Currywurst mit Pommes (Satt durch den Januar, Tag 5, S. 73–75) mit Plan-Zeile. Bundle 19:35 = Gefüllte Paprika (Wohlfühlküche S. 26).
NUT.setdefault('passierte',(24,1.4,3.5,0.2)); NUT.setdefault('rinderhack',(130,21,0,5))
NEU=dict(
 FruchtzwergeBowl=_rep('g139','FruchtzwergeBowl', hook='Einer war nie genug:', z="pink strawberry quark bowl"),
 BountyKuchen=_rep('g138','BountyKuchen', hook='Schmeckt wie der Riegel:', z="coconut chocolate sheet cake"),
 Laugenbroetchen=_rep('g140','Laugenbroetchen', hook='In fünf Minuten geknetet:', z="pretzel rolls"),
 Streuseltaler=_rep('g140','Streuseltaler', hook='Dick mit Streuseln:', z="round crumble pastries"),
 QuarkGugelhupf=_rep('g146','QuarkGugelhupf', hook='Bleibt tagelang saftig:', z="bundt cake with raisins"),
 JapanKaesekuchen=_rep('g140','JapanKaesekuchen', hook='Luftig wie eine Wolke:', z="fluffy japanese cheesecake"),
 Rotkaeppchen=_rep('g138','Rotkaeppchen', hook='Mit rotem Käppchen:', z="cherry quark cake with red glaze"),
 KinderBuenoBowl=_rep('g146','KinderBuenoBowl', hook='Haselnuss zum Löffeln:', z="hazelnut cream bowl"),
 Reissalat=_rep('g140','Reissalat', hook='Für die Brotdose:', tags='#reissalat #brotdose #mealprep #büroessen #fitmitkev', z="colorful rice salad"),
 SalamiPizza=_rep('g139','SalamiPizza', hook='Eine ganze für dich:', tags='#pizza #salamipizza #pizzateig #ohnehefe #fitmitkev', z="salami pizza"),
 CurrywurstPlan=dict(key='CurrywurstPlan', suess=False, hook='Imbiss-Klassiker für zu Hause:', titel=['CURRYWURST','MIT POMMES'], portion='pro Portion', anzahl=4, vs=None, fix=(465,21,None,None),
  zutaten=[Z('4 Stück','Geflügel-Bratwürste','bratwurst','bratwurst',400),Z('1 kg','Kartoffeln','kartoffeln','kartoffeln',1000),Z('400 g','Passierte Tomaten','passierte_tomaten','passierte',400),Z('1 EL','Currypulver','currypulver','currypulver',8),Z('1 EL + 1 TL','Honig','honig','honig',28),Z('1 kleine','Zwiebel','zwiebel','zwiebel',st=1),Z('1 EL + 1 TL','Öl','oel','oel',14)],
  ex=['Salz, 1 Spritzer Essig'],
  intro='Geflügel-Bratwurst mit selbst gemachter Currysoße und knusprigen Pommes aus Airfryer oder Ofen, also Imbiss für zu Hause, ganz ohne Fritteuse: {k} kcal und {p} g Eiweiß pro Portion!',
  schritte=['Die Kartoffeln in Pommes schneiden, 10 Minuten in kaltes Wasser legen und gut abtrocknen. Mit Öl und Salz mischen. Im Airfryer bei 200 °C etwa 20 Minuten knusprig backen und zwischendurch schütteln. Im Ofen: bei 200 °C Umluft etwa 30 Minuten auf Backpapier, einmal wenden.','Die Würste in einer Pfanne rundum braun braten und in Scheiben schneiden.','Die Zwiebel fein würfeln und in der Pfanne anschwitzen, zwei Drittel vom Curry kurz mitrösten. Passierte Tomaten und Honig dazugeben, 5 Minuten köcheln lassen und mit Salz und Essig abschmecken.','Die Wurst mit der Soße übergießen, mit dem restlichen Curry bestäuben und mit den Pommes servieren.'],
  frage='Currywurst: mit Pommes oder mit Brötchen?', tags='#currywurst #pommes #ohnefritteuse #imbiss #fitmitkev', name='Currywurst mit Pommes', menge='4 Portionen', emo='🍟', z="currywurst with fries"),
 Amerikaner=_rep('g146','Amerikaner', hook='Schwarz oder weiß?', frage='Amerikaner: zuerst die weiße oder die dunkle Seite?', z="black and white cookies"),
 ButterChicken=_rep('g140','ButterChicken', hook='Wie beim Inder:', z="butter chicken with rice"),
 GedeckterApfel=_rep('g139','GedeckterApfel', hook='Dicke Schicht Äpfel:', tags='#apfelkuchen #gedeckterapfelkuchen #omasrezepte #backen #fitmitkev', z="covered apple pie"),
 Liebesknochen=_rep('g140','Liebesknochen', hook='Kennst du die noch?', z="eclairs"),
 MozzarellaSticks=_rep('gta','MozzarellaSticks', hook='Snack fürs Handball-Spiel:', titel=['MOZZARELLA-','STICKS'], tags='#mozzarellasticks #handball #fingerfood #snack #fitmitkev', name='Mozzarella-Sticks aus dem Ofen', menge='2 Portionen, 12 Sticks', emo='🤾',
  intro='Handball-Abend, und auf dem Tisch fehlt noch etwas zum Knabbern? Diese Mozzarella-Sticks sind außen knusprig, und innen zieht der Käse Fäden. Sie kommen aus dem Ofen statt aus der Fritteuse, dazu gibt es einen schnellen Tomaten-Dip: {k} kcal und {p} g Eiweiß pro Portion statt 550 für die frittierten vom Lieferdienst!', z="mozzarella sticks"),
 KnoppersBowl=_rep('g140','KnoppersBowl', hook='Knusper trifft Creme:', z="hazelnut wafer cream bowl"),
 TomateMozzaHaehnchen=_rep('g140','TomateMozzaHaehnchen', hook='Saftig überbacken:', z="chicken with tomato and mozzarella"),
 Zwiebelkuchen=_rep('g92','Zwiebelkuchen', hook='Herzhaft vom Blech:', titel=['ZWIEBELKUCHEN','MIT SKYR-TEIG'], tags='#zwiebelkuchen #herzhaft #abendessen #skyrteig #fitmitkev', name='Zwiebelkuchen vom Blech', menge='12 Stücke, Backblech 30 × 40 cm', emo='🧅', z="onion tart squares"),
 Kartoffelgratin=_rep('g94','Kartoffelgratin', hook='Cremig ohne Sahne-Berg:', titel=['KARTOFFELGRATIN','IN LEICHT'], z="potato gratin"),
 PaprikaBuch=dict(key='PaprikaBuch', suess=False, hook='Alles in einer Form:', titel=['GEFÜLLTE PAPRIKA','MIT HACK & REIS'], portion='pro Portion', anzahl=4, vs=650, fix=(365,38,None,None),
  zutaten=[Z('4 Stück','Paprika','paprika_bunt','paprika',st=4),Z('500 g','Rinderhack (5 % Fett)','rinderhack','rinderhack',500),Z('100 g','Reis (roh)','reis','reis',100),Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),Z('500 g','Passierte Tomaten','passierte_tomaten','passierte',500),Z('100 g','Skyr','skyr','skyr',100),Z('60 g','Reibekäse light','reibekaese','reibekaese',60),Z('1 Bund','Petersilie','petersilie','petersilie',10)],
  ex=['Salz, Pfeffer, 1 TL Paprikapulver','1 TL Erythrit oder 1 Prise Zucker'],
  intro='Gefüllte Paprika wie früher bei Oma, nur in leicht: Hack, Reis und Tomatensoße, mit magerem Hack und mit Skyr in der Soße statt Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 650!',
  schritte=['Den Reis nach Packung kochen. Die Zwiebel würfeln und mit dem Hack krümelig anbraten, mit Salz, Pfeffer und Paprikapulver würzen. Reis und gehackte Petersilie untermischen.','Von den Paprika oben einen Deckel abschneiden, die Kerne entfernen und mit der Hackmasse füllen.','Passierte Tomaten mit Skyr, Salz, Pfeffer und Erythrit verrühren und in eine Auflaufform (20 × 30 cm) gießen. Die Paprika hineinsetzen und den Käse daraufstreuen.','Abgedeckt bei 180 °C Ober-/Unterhitze 40 Minuten backen, dann 10 Minuten ohne Deckel, bis der Käse goldbraun ist.'],
  frage='Gefüllte Paprika: mit Reis oder ohne?', tags='#gefülltepaprika #paprika #hackfleisch #hausmannskost #fitmitkev', name='Gefüllte Paprika mit Hack und Reis', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='😋', z="stuffed bell peppers"),
 Ameisenkuchen=_rep('g140','Ameisenkuchen', hook='Der mit den Schokopunkten:', frage='Ameisenkuchen: Kennst du ihn noch vom Kindergeburtstag?', z="chocolate sprinkle sheet cake"),
 Cremeschnitten=_rep('g140','Cremeschnitten', hook='Knusper, Creme, Knusper:', z="vanilla cream slices"),
)
def _t(k,a,b,f='intro'):
    r=NEU[k]
    if f=='schritte': alt=list(r['schritte']); r['schritte']=[x.replace(a,b) for x in alt]; assert r['schritte']!=alt,(k,a)
    else: alt=r[f]; r[f]=alt.replace(a,b); assert r[f]!=alt,(k,a)
_t('Reissalat','Er lässt sich mittags für den Silvesterabend vorbereiten:','Er lässt sich abends vorbereiten und schmeckt am nächsten Tag kalt aus der Dose:')
_t('Reissalat','Auf dem Buffet nicht länger als 2 Stunden stehen lassen, den Rest wieder kalt stellen.','Bis zur Pause gut kühlen.','schritte')
_t('Kartoffelgratin','Kartoffelgratin wie bei Oma, nur ohne 400 ml Sahne:','Kartoffelgratin wie bei Oma, nur in leicht:')
_t('Streuseltaler','wie samstags in der Backstube','wie in der Backstube')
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
PLURAL={'Streuseltaler','Amerikaner','Liebesknochen','MozzarellaSticks','Laugenbroetchen','Cremeschnitten'}
_META['Reissalat'].update(EMO='🍚'); _META['Kartoffelgratin'].update(NAME='Kartoffelgratin in leicht',MENGE='4 Portionen, Auflaufform 20 × 30 cm',EMO='🥔')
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
