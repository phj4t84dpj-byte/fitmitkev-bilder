# -*- coding: utf-8 -*-
# G130 – So 20.12.2026 (4. Advent), Hauptseite: 18 Rezept-Boards + MW28 (16:50) im 20er-Raster; 09:05 ist mit den Kokosmakronen belegt (473082350), 10:30 Geschenk-Beitrag (473661950).
# 4 herzhafte Aufläufe/Klassiker (07:40 Käsenudeln, 11:55 Gnocchi-Auflauf, 15:25 Hähnchen-Brokkoli-Auflauf, 18:15 Schinken-Pilz-Pizza), 2 Bowls (06:00 Eierlikör, 17:35 Apfelstrudel),
# 4 Plätzchen (1 Teig – 5 Sorten, Haferflocken, Florentiner, Nussmakronen). Test-Plätze heute mit bewährten Treffern (11:10 Skyr-Kuchen mit Spekulatius, 13:20 Lebkuchen vom Blech).
# Buch 19:45: Rindergulasch mit Spätzle (Wohlfühlküche in leicht, Omas Klassiker · 20, wortgleich; 460 kcal / 42 g). Wiederholer: letzter Lauf am oder vor dem 6.12. (pool.py), neues Foto.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G130'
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
NEU=dict(
 EierlikoerBowl=_rep('g109','EierlikoerBowl'),
 KFKaesenudeln=_rep('g97','KFKaesenudeln'),
 Orangenkuchen=_rep('g113','Orangenkuchen'),
 Milchschnitten=_rep('g112','Milchschnitten'),
 SpekSkyrNeu=_rep('g106','SpekSkyrNeu',datei='/home/claude/fitmitkev-bilder/tools/g106/extra2811.py',hook='Zum 4. Advent:'),
 GnocchiAuflauf=_rep('g90','GnocchiAuflauf'),
 KaeseSahne=_rep('g93','KaeseSahne'),
 LebkuchenBlech=_rep('g91','LebkuchenBlech'),
 ZimtschneckenSkyrKuchen=_rep('g88','ZimtschneckenSkyrKuchen'),
 HaehnchenBrokkoliAuflauf=_rep('g104','HaehnchenBrokkoliAuflauf'),
 StollenSkyr=_rep('g112','StollenSkyr'),
 ApfelstrudelBowl=_rep('g111','ApfelstrudelBowl'),
 SchinkenPilzPizza=_rep('g111','SchinkenPilzPizza'),
 EinTeig=_rep('g99','EinTeig'),
 Haferplaetzchen=_rep('g113','Haferplaetzchen'),
 Florentiner=_rep('g113','Florentiner'),
 Nussmakronen=_rep('g111','Nussmakronen'),
 GulaschBuch=dict(key='GulaschBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['RINDERGULASCH','MIT SPÄTZLE'], portion='pro Portion', anzahl=4, vs=950, fix=(460,42,None,None),
  zutaten=[Z('600 g','Rindergulasch (mager)','rindergulasch','rindergulasch',600), Z('3 Stück','Zwiebeln','zwiebel','zwiebeln',st=3), Z('2 Stück','rote Paprika','paprika','rote_paprika',st=2),
           Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',30), Z('2 EL','Paprikapulver','paprikapulver','paprikapulver',0), Z('600 ml','Rinderbrühe','bruehe','rinderbruehe',0),
           Z('200 g','Spätzle (getrocknet)','spaetzle','spaetzle',200), Z('100 g','Skyr','skyr','skyr',100)],
  ex=['1 TL Öl, 1 EL Speisestärke','Salz, Pfeffer, Kümmel, etwas Petersilie'], exnut=[],
  intro='Zartes Rindergulasch mit viel Paprika und Spätzle. Ohne Sahne, mit magerem Rind.',
  schritte=['Fleisch in einem Bräter mit Öl portionsweise scharf anbraten und herausnehmen.',
            'Zwiebeln würfeln und im Bräter goldbraun braten. Tomatenmark und Paprikapulver kurz mitrösten.',
            'Fleisch zurückgeben, mit Brühe ablöschen, mit Salz, Pfeffer und Kümmel würzen und zugedeckt bei kleiner Hitze 90 Minuten schmoren.',
            'Paprika in Streifen schneiden, dazugeben und 20 Minuten weiterschmoren. Stärke mit 2 EL Wasser verrühren und die Soße damit binden.',
            'Spätzle nach Packungsanweisung kochen und mit Gulasch und einem Klecks Skyr servieren.'],
  frage='Gulasch: mit Spätzle, Nudeln oder Kartoffeln?', tags='#gulasch #spätzle #sonntagsessen #rezeptbuch #fitmitkev', name='Rindergulasch mit Spätzle', menge='4 Portionen', emo='🍲',
  prompt="A white deep plate"+FORM.replace('dish','plate')+"with a generous portion of German beef goulash: tender dark brown beef cubes in a rich glossy paprika-red sauce with soft red bell pepper strips, next to a pile of golden German egg spaetzle noodles, a small dollop of white yogurt on the goulash, sprinkled with a little chopped parsley, a fork beside the plate, a small cast iron pot with more goulash in the background, no sour cream bowl, no bread, no potatoes, no glass."+P_END),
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
# --- G130: Namen, Mengen, Emojis, Tags und Texte nach den Regeln (4–5 Hashtags, kein „ohne Zucker“, keine „wie vom Konditor“-Torten) ---
NAME.update({'KFKaesenudeln':'Käsenudeln mit körnigem Frischkäse','SpekSkyrNeu':'Skyr-Kuchen mit Spekulatius','GnocchiAuflauf':'Gnocchi-Auflauf mit Hack','KaeseSahne':'Käse-Sahne-Torte ohne Sahne',
             'LebkuchenBlech':'Lebkuchen vom Blech','ZimtschneckenSkyrKuchen':'Zimtschnecken-Skyr-Kuchen','HaehnchenBrokkoliAuflauf':'Hähnchen-Brokkoli-Auflauf','EinTeig':'1 Teig – 5 Sorten Plätzchen'})
MENGE.update({'KFKaesenudeln':'4 Portionen','SpekSkyrNeu':'8 Stücke, Springform 20 cm','GnocchiAuflauf':'4 Portionen, Auflaufform 20 × 30 cm','KaeseSahne':'8 Stücke, Springform 20 cm',
              'LebkuchenBlech':'24 Stück, 1 Backblech','ZimtschneckenSkyrKuchen':'12 Stücke, Springform 26 cm','HaehnchenBrokkoliAuflauf':'4 Portionen, Auflaufform','EinTeig':'50 Stück'})
EMO.update({'KFKaesenudeln':'🧀','SpekSkyrNeu':'🎄','GnocchiAuflauf':'😋','KaeseSahne':'🥰','LebkuchenBlech':'🎄','ZimtschneckenSkyrKuchen':'🤎','HaehnchenBrokkoliAuflauf':'😋','EinTeig':'⭐'})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
for _k,_t in dict(SpekSkyrNeu='#skyrkuchen #spekulatius #kuchen #backen #fitmitkev', GnocchiAuflauf='#gnocchi #auflauf #hack #familienessen #fitmitkev',
                  LebkuchenBlech='#lebkuchen #weihnachtsbäckerei #blechkuchen #backen #fitmitkev', ZimtschneckenSkyrKuchen='#zimtschnecken #skyrkuchen #käsekuchen #backen #fitmitkev',
                  ApfelstrudelBowl='#apfelstrudel #bowl #nurfürdich #zimt #fitmitkev').items(): ALLE[_k]['tags']=_t
ALLE['KaeseSahne']['hook']='Wie bei Oma:'; ALLE['Florentiner']['hook']='Knusprig wie früher:'
ALLE['KaeseSahne']['intro']=ALLE['KaeseSahne']['intro'].replace('Käse-Sahne-Torte wie aus der Konditorei, nur','Käse-Sahne-Torte wie bei Oma, nur'); assert 'Konditorei' not in ALLE['KaeseSahne']['intro']
ALLE['ZimtschneckenSkyrKuchen']['intro']=ALLE['ZimtschneckenSkyrKuchen']['intro'].replace('Ohne Boden, ohne Zucker, 12 Stücke','Ohne Boden, 12 Stücke')
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']).lower()
    assert 'ohne zucker' not in _t and 'zuckerfrei' not in _t and 'abnehm' not in _t, _r['key']
    assert 4<=len(_r['tags'].split())<=5, (_r['key'],_r['tags'])

ALLE['HaehnchenBrokkoliAuflauf']['prompt']=("A white ceramic rectangular baking dish about 30 by 20 cm with a chicken broccoli potato casserole seen from above at a 45 degree angle, "
 "the whole dish fully visible with empty table space left and right of it: thin sliced potatoes, juicy diced chicken breast pieces and bright green broccoli florets "
 "in a light creamy white sauce, topped with melted golden brown bubbly cheese, one portion scooped out at the front corner showing the layers, a serving spoon beside the dish.")
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, nothing else on the table, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    if 'Homemade, standing' not in _r['prompt']:
        _p=_r['prompt'].rstrip()
        if 'fully visible' not in _p: _p=_p.rstrip('.')+', the whole dish fully visible with empty table space left and right of it.'
        _r['prompt']=_p+_SUF
    assert 'glass' not in _r['prompt'].lower() or 'no glass' in _r['prompt'].lower(), _k

ALLE['Nussmakronen']['hook']='Knusprig & nussig:'  # 5 Kacheln (gemahlene + ganze Haselnüsse), „Nur 4 Zutaten“ wäre missverständlich
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika') if w in t]
        print(f"{k:26s} {str(m):22s} vs={r['vs']} {r['portion']:15s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
