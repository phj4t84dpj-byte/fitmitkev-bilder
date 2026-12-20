# -*- coding: utf-8 -*-
# G131 – Mo 21.12.2026, Hauptseite: 19 Rezept-Boards + MW27 (16:50, schon eingeplant) im 20er-Raster.
# Herzhaft: 11:10 TEST Zucchini-Hüttenkäse-Auflauf (neu), 11:55 Kartoffel-Hack-Auflauf, 15:25 Maultaschen-Auflauf, 18:15 Königsberger Klopse, 19:45 Buch Paprika-Rahmhähnchen, 21:15 Fladenbrot aus 2 Zutaten.
# Getauscht nach der Varianten-Liste im Arbeitsstand: Currywurst-Auflauf (frei ab 22.12.), Pizza-Kartoffeln (ab 23.12.), Gyros-Bowl (Gyros ab 26.12.), Cola-Kuchen (Fanta-Variante, ab 23.12.); Raffaello-Torte (zu nah am Kokos-Tiramisu).
# Bowls: 06:00 Schoko-Baked-Oats, 17:35 Kokos-Mandel-Tiramisu (Kaiserschmarrn aus dem Ofen lief 15.12. → getauscht). Buch 19:45: Wohlfühlküche in leicht, Schnell aus der Pfanne · 35, wortgleich (430 kcal / 40 g).
# Döner-Buch verworfen: Döner im Skyr-Fladenbrot lief am 15.12. (14-Tage-Regel).
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G131'
_META={}
def _rep(mod,key,hook=None,prompt=None,datei=None,**kw):
    f=datei or f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep_{key}',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else (m.R if hasattr(m,'R') else list(m.NEU.values()))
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
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
OEL=(45,0,0,5)
NEU=dict(
 BakedOats=_rep('g107','BakedOats'),
 KaesekuchenOhneBoden=_rep('g109','KaesekuchenOhneBoden'),
 Donuts=_rep('g113','Donuts'),
 Nussecken=_rep('g114','Nussecken',hook='Omas Klassiker:'),
 Puddingbrezel=_rep('g114','Puddingbrezel'),
 ZucchiniAuflauf=dict(key='ZucchiniAuflauf', suess=False, hook='Ofen an, fertig:', titel=['ZUCCHINI-HÜTTENKÄSE-','AUFLAUF'], portion='pro Portion', anzahl=2, vs=750,
  zutaten=[Z('600 g','Zucchini','zucchini','zucchini',600), Z('400 g','Hüttenkäse','huettenkaese','huettenkaese',400), Z('3 Stück','Eier','eier','ei',st=3),
           Z('50 g','Reibekäse light','reibekaese_light','reibekaese',50), Z('2 Stück','Tomaten','frische_tomaten','tomate',250), Z('1 Zehe','Knoblauch','knoblauch','knoblauch',0),
           Z('1 TL','Italienische Kräuter','italienische_kraeuter','oregano',0)],
  ex=['1 TL Öl','Salz, Pfeffer'], exnut=[OEL],
  intro='Zucchini, Tomaten und eine Eier-Hüttenkäse-Masse, obendrauf goldbraun überbackener Käse. Ohne Sahne und ohne Vorkochen: {k} kcal und {p} g Eiweiß pro Portion statt 750 für einen Gemüseauflauf mit Sahne!',
  schritte=['Die Zucchini in dünne Scheiben schneiden, mit 1 TL Salz mischen, 10 Minuten ziehen lassen und mit Küchenpapier gut trocken tupfen. Die Tomaten in Scheiben schneiden.',
            'Hüttenkäse, Eier, gepressten Knoblauch und Kräuter verrühren und mit Pfeffer und etwas Salz würzen.',
            'Eine Auflaufform (ca. 20 × 25 cm) mit dem Öl einfetten. Zucchini- und Tomatenscheiben dachziegelartig einschichten, die Eier-Hüttenkäse-Masse darübergießen und mit dem Käse bestreuen.',
            'Bei 200 °C Ober-/Unterhitze 30–35 Minuten backen, bis die Oberfläche goldbraun ist. 5 Minuten ruhen lassen, dann aufschneiden.'],
  frage='Zucchini: Lieblingsgemüse oder nur im Auflauf?', tags='#zucchini #auflauf #hüttenkäse #gemüseauflauf #fitmitkev', name='Zucchini-Hüttenkäse-Auflauf', menge='2 Portionen, Auflaufform ca. 20 × 25 cm', emo='😋',
  prompt="A white ceramic rectangular baking dish about 25 by 20 cm with a baked zucchini and cottage cheese casserole seen from above at a 45 degree angle, "
  "the whole dish fully visible with empty table space left and right of it: overlapping thin rows of green zucchini slices and red tomato slices set in a light golden egg and cottage cheese custard, "
  "topped with melted golden brown bubbly cheese and a sprinkle of dried Italian herbs, one portion cut out at the front corner showing the soft layers, a serving spatula beside the dish."+P_END),
 KartoffelHackAuflauf=_rep('g107','KartoffelHackAuflauf'),
 BlitzKaesekuchen=_rep('g113','BlitzKaesekuchen'),
 FrenchToast=_rep('gta','FrenchToast',hook='Frühstück wie im Diner:'),
 RocherKuchen=_rep('g114','RocherKuchen'),
 Maultaschen=_rep('g109','Maultaschen'),
 ApfelZimtMuffins=_rep('g112','ApfelZimtMuffins'),
 KokosMandelTiramisu=_rep('g96','KokosMandelTiramisu'),
 KoenigsbergerKlopse=_rep('g110','KoenigsbergerKlopse'),
 PaprikaRahmBuch=dict(key='PaprikaRahmBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['PAPRIKA-RAHMHÄHNCHEN','MIT REIS'], portion='pro Portion', anzahl=4, vs=700, fix=(430,40,None,None),
  zutaten=[Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('2 Stück','Paprika (rot und gelb)','paprika','paprika_st',st=2), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1),
           Z('200 g','Skyr','skyr','skyr',200), Z('100 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',100), Z('200 ml','Hühnerbrühe','bruehe','bruehe',0),
           Z('2 TL','Paprikapulver (edelsüß)','paprikapulver','paprikapulver',0), Z('240 g','Reis (roh)','reis','reis',240)],
  ex=['Salz, Pfeffer, 1 TL Speisestärke'], exnut=[],
  intro='Skyr und etwas Kochcreme machen die Paprikasoße cremig, dazu Reis.',
  schritte=['Reis nach Packung kochen. Hähnchen in Streifen schneiden, salzen, pfeffern und in einer Pfanne anbraten, herausnehmen.',
            'Zwiebel und Paprikastreifen in der Pfanne 5 Minuten anbraten, Paprikapulver zugeben, mit Brühe ablöschen und 5 Minuten köcheln.',
            'Kochcreme mit Stärke verrühren, einrühren, Hähnchen zugeben und kurz aufkochen. Vom Herd nehmen, Skyr unterrühren und abschmecken.'],
  frage='Rahmhähnchen: mit Reis, Nudeln oder Spätzle?', tags='#rahmhähnchen #paprika #schnellerezepte #rezeptbuch #fitmitkev', name='Paprika-Rahmhähnchen mit Reis', menge='4 Portionen', emo='🍗',
  prompt="A white deep plate"+FORM.replace('dish','plate')+"with creamy paprika chicken: tender strips of chicken breast and soft red and yellow bell pepper strips in a light creamy orange paprika sauce, "
  "next to a neat mound of white long grain rice, a little chopped parsley on top, a fork beside the plate, a pan with more paprika chicken in the background, no bread, no bowls of sauce, no glass."+P_END),
 Spritzkuchen=_rep('g114','Spritzkuchen'),
 KFFladen=_rep('g111','KFFladen'),
 LebkBrownies=_rep('g111','LebkBrownies'),
 Rumkugeln=_rep('g114','Rumkugeln'),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
for _k in ():      # Aufteilung steht in den Schritten; Zutat kurz, damit die Zucker-Wahl greift
    for _z in ALLE[_k]['zutaten']:
        if _z['item']=='erythrit': _z['name']='Erythrit'
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
# Name, Menge und Emoji der Wiederholer aus den Beitragsdaten des letzten Laufs (tools/<serie>/<serie>_posts.json)
import json as _j, re as _re
def _alt(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_posts.json'
    if not os.path.exists(f): return {}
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
PLURAL={'KFKaesenudeln','Milchschnitten','Florentiner','Nussmakronen','Haferplaetzchen'}
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '') for k,v in ALLE.items()}
ORDER={}
for _k,_r in ALLE.items():
    _r['name']=NAME[_k]
    if 'prompt' in _r: _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace('small glass','small white ceramic').replace(' glass ',' white ceramic ')
import json as _json, os as _os
_ob=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'order_best.json')
if _os.path.exists(_ob): ORDER.update({k:v for k,v in _json.load(open(_ob)).items() if v})
# --- G131: Feinschliff ---
NAME.update({'BakedOats':'Schoko-Baked-Oats','KartoffelHackAuflauf':'Kartoffel-Hack-Auflauf','KokosMandelTiramisu':'Kokos-Mandel-Tiramisu nur für dich'})
MENGE.update({'BakedOats':'1 Portion, kleine Ofenform','KartoffelHackAuflauf':'4 Portionen, Auflaufform 20 × 30 cm','KokosMandelTiramisu':'1 Bowl, Auflaufform 15 × 10 cm'})
EMO.update({'BakedOats':'🍫','KartoffelHackAuflauf':'😋','FrenchToast':'🍞','KokosMandelTiramisu':'🥥'})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
ALLE['KokosMandelTiramisu']['hook']='Tiramisu mal anders:'; ALLE['KartoffelHackAuflauf']['hook']='Für die ganze Familie:'
for _k,_t in dict(
                  BlitzKaesekuchen='#käsekuchen #blitzrezept #kuchen #backen #fitmitkev').items(): ALLE[_k]['tags']=_t
for _r in ALLE.values(): assert 4<=len(_r['tags'].split())<=5, _r['key']
_ft=ALLE['FrenchToast']
_ft['intro']='French Toast wie im Diner, bei mir als Sticks zum Dippen: Toast in Ei-Zimt-Milch gewendet, goldbraun gebraten, dazu ein Vanille-Skyr-Dip. {k} kcal und {p} g Eiweiß pro Portion statt 550 für French Toast mit Butter und Sirup!'
_ft['tags']='#frenchtoast #armeritter #frühstück #zimt #fitmitkev'
NAME['FrenchToast']=_ft['name']='French-Toast-Sticks'
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']+_r['hook']).lower()
    assert 'ohne zucker' not in _t and 'zuckerfrei' not in _t and 'abnehm' not in _t and 'usa' not in _t.split() and 'gta' not in _t and 'konditor' not in _t, _r['key']
_BOWL="A single portion in a small rectangular white ceramic baking dish with two small handles, seen from above at a 45 degree angle, the whole dish with both handles fully visible with empty table space left and right of it, "
ALLE['KokosMandelTiramisu']['prompt']=_BOWL+("a coconut almond tiramisu inside: about one quarter spooned out at the front corner showing two layers of pale ladyfinger sponge biscuits alternating with thick white coconut cream, "
 "the top covered with toasted golden shredded coconut and a few whole almonds, one clean teaspoon resting in the dish, a few coconut flakes and two ladyfinger biscuits beside the dish.")
for _k,_r in ALLE.items():
    assert not any(w in _r['prompt'].lower() for w in ('transparent','clear white','through the','white ceramic of')), _k
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, nothing else on the table, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    if 'Homemade, standing' not in _r['prompt']:
        _p=_r['prompt'].rstrip()
        if 'fully visible' not in _p: _p=_p.rstrip('.')+', the whole dish fully visible with empty table space left and right of it.'
        _r['prompt']=_p+_SUF
    assert 'glass' not in _r['prompt'].lower().replace('no glass','') , _k
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor') if w in t]
        print(f"{k:22s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500 or r['suess'], k
