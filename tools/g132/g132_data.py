# -*- coding: utf-8 -*-
# G132 – Di 22.12.2026, Hauptseite: 19 Rezept-Boards im 20er-Raster (16:50 Mehrwert separat).
# Neue Regel ab heute (Kev 20.12., 17:52 „beides ja“): 22:00 Bowl „nur für dich“, 22:45 herzhafter Auflauf statt Plätzchen.
# Herzhaft: 11:10 TEST-Platz Kartoffelsalat mit Würstchen ohne Mayo (bekannter Klassiker, 2 Tage vor Heiligabend) · 11:55 Currywurst-Auflauf (frei ab 22.12.) · 13:20 Ofen-Nachos (USA-Platz, bewährt) · 18:15 Schichtsalat über Nacht · 19:45 Buch Mini-Cheeseburger (Festtagsküche, Fingerfood fürs Buffet · 43, 185 kcal / 18 g pro Slider) · 22:45 Gefüllte Pfannkuchen mit Hack überbacken.
# Bowls: 06:00 Kirsch-Streusel-Bowl, 17:35 Milchreis mit Zimt, 22:00 Bratapfel-Bowl. Plätzchen nur noch tagsüber (Kokos-Wölkchen 09:05).
# Geprüft gegen „Varianten frei ab“ und laeufe (letzter Lauf ≤ 08.12.): Marmor-Bowl (10.12.), Crossies (11.12.), Donauwelle (13.12.), Amerikaner (15.12.), Kinder-Bueno-Bowl (12.12.) gestrichen.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G132'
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
 KirschStreuselBowl=_rep('g108','KirschStreuselBowl'),
 SchokoMousse=_rep('g115','SchokoMousse'),
 Butterkuchen=_rep('g104','Butterkuchen',prompt="A rectangular baking tray with thin golden German butter cake (Butterkuchen) cut into squares"+FORM+"a soft yeast-like sheet cake with many small dimples filled with melted butter, a crisp golden caramelized layer of flaked almonds and sugar on top, two squares slightly lifted out, a cake server beside the tray."),
 KokosWoelkchen=_rep('g114','KokosWoelkchen'),
 Selterskuchen=_rep('g114','Selterskuchen'),
 Kartoffelsalat=_rep('g92','Kartoffelsalat',hook='Wie an Heiligabend:'),
 CurrywurstAuflauf=_rep('g109','CurrywurstAuflauf'),
 Schwimmbadtorte=_rep('g112','Schwimmbadtorte'),
 OfenNachos=_rep('gta','OfenNachos',hook='Für den Filmabend:'),
 SpekSahnetorte=_rep('g111','SpekSahnetorte'),
 Traenenkuchen=_rep('g111','Traenenkuchen'),
 SchokoOhneMehl=_rep('g114','SchokoOhneMehl'),
 Waffeln=_rep('g93','Waffeln',hook='Frisch aus dem Waffeleisen:'),
 FrankfurterKranz=_rep('g106','FrankfurterKranz'),
 Milchreis=_rep('g115','Milchreis'),
 Schichtsalat=_rep('g100','Schichtsalat'),
 BratapfelBowl=_rep('g108','BratapfelBowl'),
 HackPfannkuchen=_rep('g111','HackPfannkuchen'),
 MiniCheeseburgerBuch=dict(key='MiniCheeseburgerBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['MINI-CHEESEBURGER','(SLIDERS)'], portion='pro Slider', anzahl=6, vs=300, fix=(185,18,None,None),
  zutaten=[Z('300 g','Rinderhack (5 % Fett)','rinderhack','rinderhack_mager',300), Z('6 Stück','Mini-Burgerbrötchen','broetchen','burgerbroetchen',st=6),
           Z('3 Scheiben','Cheddar light','cheddar_light','cheddar_light',60), Z('2 Stück','Gewürzgurken','gewuerzgurken','gewuerzgurke',80), Z('½ Stück','rote Zwiebel','rote_zwiebel','zwiebel',st=0.5),
           Z('100 g','Skyr (Soße & Dip)','skyr','skyr',100), Z('1 EL','Ketchup light','ketchup','ketchup',15), Z('1 TL','Senf','senf','senf',5)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Krosse Mini-Patties, geschmolzener Käse und eine cremige Burgersoße aus Skyr.',
  schritte=['Für die Soße Skyr, Ketchup, Senf, 1 TL gehackte Gewürzgurke und etwas Gurkenwasser verrühren.',
            'Hack in 6 Kugeln à 50 g teilen.',
            'Eine Pfanne ohne Öl sehr heiß werden lassen, Kugeln hineinlegen und mit einem Pfannenwender flach drücken (Smash!). Salzen und pfeffern.',
            'Nach 2 Minuten wenden, je ½ Scheibe Cheddar auflegen und 1 Minute weiterbraten, bis der Käse schmilzt.',
            'Brötchen kurz in der Pfanne anrösten.',
            'Mit etwas Soße, Patty, Gurkenscheiben und roten Zwiebelringen belegen, in der Mitte durchschneiden und mit der restlichen Soße zum Dippen servieren.'],
  frage='Silvester: Fingerfood oder lieber Raclette?', tags='#cheeseburger #sliders #fingerfood #silvester #fitmitkev', name='Mini-Cheeseburger (Sliders)', menge='6 Sliders, 15 Min.', emo='🍔',
  prompt="A wooden serving board"+FORM.replace('dish','board')+"with six small homemade mini cheeseburgers (sliders): soft golden mini buns with sesame, thin crispy smashed beef patties with melted orange cheddar, pickle slices and thin red onion rings, a light creamy pinkish burger sauce, two sliders cut in half showing the layers, a small white bowl with more creamy pink dip on the board, no fries, no drinks, no glass."+P_END),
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
PLURAL={'KokosWoelkchen','Waffeln'}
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
# --- G132: Feinschliff ---
ALLE['OfenNachos']['tags']='#nachos #filmabend #fingerfood #ofen #fitmitkev'
ALLE['OfenNachos']['frage']='Nachos: mit Käse überbacken oder lieber mit Dip?'
_n=ALLE['OfenNachos']; _n['intro']='Nachos vom Blech für den Filmabend zwischen den Feiertagen: Tortilla-Ecken knusprig gebacken, darauf Hack, Paprika, Mais und Käse, dazu Salsa und ein Skyr-Dip. {k} kcal und {p} g Eiweiß pro Portion statt 700 für Nachos mit Käsesoße!'
_s=ALLE['SpekSahnetorte']; _s['intro']=_s['intro'].replace('aus der Konditorei','Sahnetorte vom Bäcker'); _s['hook']='Ganz ohne Backen:'
_w=ALLE['Waffeln']; _w['intro']='Waffeln wie sonntags bei Oma: außen goldbraun, innen weich, und die ganze Küche duftet nach Vanille. Skyr im Teig ersetzt fast die ganze Butter: {k} kcal und {p} g Eiweiß pro Waffel statt 300 für eine Waffel vom Weihnachtsmarkt!'
_w['frage']='Waffeln: mit Puderzucker, Kirschen oder Apfelmus?'
_w['tags']='#waffeln #omasrezepte #waffeleisen #backen #fitmitkev'
_w['prompt']="A round white plate with four golden brown homemade heart-shaped waffles (German Waffeln wie bei Oma) stacked slightly overlapping"+FORM+"dusted with a little powdered sugar, a small white bowl of warm dark red sour cherries and a small white bowl of apple sauce beside the plate, one waffle heart broken off showing the soft fluffy inside."+P_END
ALLE['BratapfelBowl']['tags']='#bratapfel #bowl #nurfürdich #zimt #fitmitkev'
ALLE['HackPfannkuchen']['tags']='#pfannkuchen #hackfleisch #überbacken #omasrezepte #fitmitkev'

NAME.update({'Waffeln':'Waffeln wie bei Oma','MiniCheeseburgerBuch':'Mini-Cheeseburger (Sliders)','Butterkuchen':'Butterkuchen vom Blech','Kartoffelsalat':'Kartoffelsalat mit Würstchen ohne Mayo','OfenNachos':'Ofen-Nachos vom Blech','FrankfurterKranz':'Frankfurter Kranz in leicht','Schichtsalat':'Schichtsalat über Nacht'})
MENGE.update({'Waffeln':'8 Waffeln','Butterkuchen':'20 Stücke, Backblech','Kartoffelsalat':'4 Portionen','FrankfurterKranz':'16 Stücke, Kranzform 24 cm','Schichtsalat':'6 Portionen, große Auflaufform'})
EMO.update({'Waffeln':'🧇','OfenNachos':'🧀','Kartoffelsalat':'🎄','Schichtsalat':'🥗'})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
for _r in ALLE.values():
    _w=[t for t in _r["tags"].split() if t!="#fitmitkev"][:4]
    if "#abnehmen" in _w: _w.remove("#abnehmen")
    _r["tags"]=" ".join(_w+["#fitmitkev"])
    assert 4<=len(_r["tags"].split())<=5, (_r["key"],_r["tags"])
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']+_r['hook']).lower()
    assert 'ohne zucker' not in _t and 'zuckerfrei' not in _t and 'abnehm' not in _t and 'usa' not in _t.split() and 'gta' not in _t and 'konditor' not in _t, _r['key']
_BOWL="A single portion in a small rectangular white ceramic baking dish with two small handles, seen from above at a 45 degree angle, the whole dish with both handles fully visible with empty table space left and right of it, "
ALLE['KirschStreuselBowl']['prompt']=_BOWL+"a golden oat cake inside with a layer of dark red sour cherries and golden crumble streusel on top, one front corner spooned out showing the cherry layer and a soft light inside, exactly one plain teaspoon in the dish, a few sour cherries beside the dish."
ALLE['BratapfelBowl']['prompt']=_BOWL+"a golden baked oat cake inside topped with soft baked apple wedges dusted with cinnamon, a few raisins and toasted golden flaked almonds, one front corner spooned out showing a soft light inside, exactly one plain teaspoon in the dish, a fresh red apple beside the dish."
ALLE['Selterskuchen']['prompt']=ALLE['Selterskuchen']['prompt'].replace(', half a lemon and a small plain white ceramic of sparkling water beside the board',', half a lemon beside the board')
ALLE['Schichtsalat']['prompt']=("A large rectangular white ceramic casserole dish with German layered salad (Schichtsalat) seen from above at a 45 degree angle, one portion already scooped out at the front corner so the clearly separated layers are visible from the side: "
 "finely shredded pale green iceberg lettuce at the bottom, thin leek rings, yellow sweet corn, small diced apple, pink diced cooked ham and slices of hard-boiled egg, on top a smooth white creamy dressing layer covered with finely grated pale yellow cheese, "
 "a large serving spoon in the dish, the whole dish fully visible with empty table space left and right of it.")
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
