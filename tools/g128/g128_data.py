# -*- coding: utf-8 -*-
# G128 – Fr 18.12.2026, Hauptseite: 20 Beiträge im Raster 06:00–22:45 (18 Rezept-Boards + Buch + MW25).
# Erster Tagesbau nach Kevs Entscheidungen vom 16.12. (Dialog 20:53): 4 herzhafte Imbiss-Klassiker (Handbrot, Langos, Würstchen im Schlafrock,
# Smash-Burger-Wrap), dafür ein Plätzchen-Beitrag weniger; Mehrwert als Tricks (MW25 Tausch-Tricks Teil 2); Tests ohne unbekannte Kuchen:
# TEST 11:10 Yes-Törtchen selbst gemacht (Kindheits-Geschmack), 13:20 New York Cheesecake (bekannter Klassiker); 16:10 Nougat-Mousse aus 4 Zutaten
# (Variante zum Treffer Schokomousse vom 8.12., frei ab 18.12.). Buch 19:45 Käse-Tannenbaum zum Zupfen (Festtagsküche S. 35, wortgleich).
# Wiederholer: letzter Lauf am oder vor dem 4.12. (tools/laeufe.py), neues Foto.
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
NUT.setdefault('nougat',(540,6,57,31))
SERIE='G128'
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
    for x in ('fb','n'): r.pop(x,None)
    _META[key]={a:(getattr(m,a,{}) or {}).get(key) for a in ('NAME','MENGE','EMO')}
    for a,b in (('name','NAME'),('menge','MENGE'),('emo','EMO')):
        if r.get(a): _META[key][b]=r[a]
    return r
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BLECH=" seen from above at a 45 degree angle, the whole baking tray fully visible with empty table space left and right of it, "
PL=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
_X2811='/home/claude/fitmitkev-bilder/tools/g106/extra2811.py'
NEU=dict(
 KipferlBowl=_rep('g111','KipferlBowl',prompt="A small rectangular white ceramic baking dish about 15 by 10 cm with two small handles seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, inside a creamy pale yellow vanilla cheesecake covered with small golden brown crumbly butter streusel crumbs and thickly dusted with fine white powdered sweetener, one spoonful scooped out at the front showing the creamy vanilla filling, a plain metal teaspoon beside the dish, no almond flakes, no sliced almonds, no whole nuts, no cookies, no vanilla pods, no glass."+P_END),
 Handbrot=_rep('g109','Handbrot',hook='Ohne Hefe, ohne Wartezeit:',prompt="Six individual rectangular German Handbrot filled bread pockets, each about 12 cm long, on a light wooden board seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, each one a golden brown crusty folded bread with two diagonal slashes on top through which melted golden cheese and small diced ham cubes peek out, one piece torn open in front showing a soft inside with long stretchy melted cheese and ham cubes, a dollop of white sour cream sprinkled with finely chopped green chives on the torn piece, a small white bowl of white sour cream with chopped chives beside the board, no salad, no tomatoes, no sausages, no glass."+P_END),
 Apfelpfannkuchen=_rep('g107','Apfelpfannkuchen',hook='Ohne Wenden:'),
 ZitronenBowl=_rep('g110','ZitronenBowl'),
 Churros=_rep('g98','Churros',prompt="A pile of homemade golden brown baked churros on brown baking paper on a light wooden board seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, straight pastry sticks about ten centimeters long, piped through a star nozzle, each with deep parallel ridges running along its whole length, coated in fine cinnamon sugar, a small white bowl of glossy dark chocolate dipping sauce beside, one churro standing in the bowl dipped halfway into the chocolate sauce, no powdered sugar, no fruit, no glass."),
 Langos=_rep('g110','Langos'),
 HimbeerSkyr=_rep('g108','HimbeerSkyr'),
 Zebrakuchen=_rep('g106','Zebrakuchen',datei=_X2811),
 Schlafrock=_rep('g93','Schlafrock',prompt="A light wooden board with eight sausages wrapped in golden brown baked dough (German Würstchen im Schlafrock, pigs in a blanket) seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, the dough wrapped around the middle of each sausage with both sausage ends sticking out, glossy egg-washed and sprinkled with sesame seeds, one cut in half in front showing the sausage and a little melted cheese inside, a small white bowl of yellow mustard beside, no ketchup bottle, no fries, no salad, no glass."),
 BaumkuchenBowl=_rep('g110','BaumkuchenBowl'),
 SmashWrap=_rep('g108','SmashWrap'),
 QuarkWoelkchen=_rep('g99','QuarkWoelkchen',hook='Ohne Ausstechen:',prompt="A white plate piled high with many small round pale cream-colored soft melt-in-the-mouth cookies,"+PL+"each cookie a slightly flattened ball with fork tine marks pressed on top, thickly dusted with fine white powdered sweetener like snow, one cookie in front broken in half showing the soft tender pale crumb inside, nothing beside the plate, no sieve, no jam, no nuts, no chocolate."),
 Haselnussmakronen=_rep('g108','Haselnussmakronen',hook='Nur 4 Zutaten:'),
 Tannenbaum=_rep('g110','Tannenbaum'),
 SchokoKipferl=_rep('g111','SchokoKipferl'),
 # ---------------- NEU ----------------
 YesToertchen=dict(key='YesToertchen', suess=True, hook='Wie früher in der Pause:', titel=['YES-TÖRTCHEN','SELBST GEMACHT'], portion='pro Törtchen', anzahl=12, vs=150,
  zutaten=[Z('3 Stück','Eier','eier','ei',st=3), Z('80 g','Erythrit','erythrit','erythrit',80), Z('60 g','Dinkelmehl','dinkelmehl','dinkelmehl',60),
           Z('30 g','Backkakao','backkakao','kakao',30), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('150 g','Skyr','skyr','skyr',150),
           Z('60 g','Zartbitterschokolade','zartbitterschokolade','schokolade',60)],
  ex=['1 TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Yes-Törtchen wie früher in der Schulpause: zwei Lagen lockerer Schoko-Biskuit, dazwischen eine Kakaocreme, obendrauf eine knackige Schokodecke. Selbst gemacht mit Skyr und leichtem Frischkäse in der Creme: {k} kcal und {p} g Eiweiß pro Törtchen statt rund 150 für eins aus der Packung!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Die Eier mit 60 g Erythrit und einer Prise Salz 5 Minuten dick schaumig schlagen. Mehl, 20 g Kakao und Backpulver mischen, darübersieben und vorsichtig unterheben.',
            'Den Teig auf einem Blech mit Backpapier (30 × 40 cm) dünn verstreichen und 8–10 Minuten backen. Auf dem Backpapier auskühlen lassen und quer halbieren.',
            'Frischkäse, Skyr, den restlichen Kakao (10 g) und das restliche Erythrit (20 g) glatt rühren. Die Creme auf eine Biskuit-Hälfte streichen, die zweite darauflegen und 30 Minuten kalt stellen.',
            'Die Schokolade schmelzen, dünn auf der Oberseite verstreichen und fest werden lassen. Mit einem heißen Messer in 12 Riegel (ca. 5 × 10 cm) schneiden.'],
  frage='Yes-Törtchen: kennst du sie noch aus der Schulpause?', tags='#yestörtchen #kindheit #schokolade #backen #fitmitkev',
  prompt="A white plate with several small rectangular chocolate cake bars about 10 by 5 cm, each bar made of two thin layers of soft dark chocolate sponge cake with a light brown cocoa cream filling in between and a thin glossy dark chocolate coating on top,"+PL+"one bar cut in half in front clearly showing the two dark sponge layers and the light brown cream filling from the side, no wrapper, no packaging, no logo, no nuts, no caramel, no fruit, no powdered sugar."+P_END),
 NYCheesecake=dict(key='NYCheesecake', suess=True, hook='Wie im Café:', titel=['NEW YORK','CHEESECAKE'], portion='pro Stück', anzahl=12, vs=450,
  zutaten=[Z('120 g','Butterkekse','butterkekse','butterkeks',st=22), Z('40 g','Butter','butter','butter',40), Z('500 g','Magerquark','magerquark','quark',500),
           Z('300 g','Frischkäse light','frischkaese_light','frischkaese',300), Z('3 Stück','Eier','eier','ei',st=3), Z('90 g','Erythrit','erythrit','erythrit',90),
           Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('1 Stück','Zitrone','zitrone','zitrone',50)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[],
  intro='New York Cheesecake wie im Café: ein dünner knuspriger Keksboden, darauf eine hohe, dichte und cremige Käsemasse mit einem Hauch Zitrone. Bei mir mit Magerquark und leichtem Frischkäse statt Doppelrahm und Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 450 für ein Stück im Café!',
  schritte=['Den Ofen auf 160 °C Ober-/Unterhitze vorheizen. Die Butterkekse fein zerbröseln, mit der geschmolzenen Butter mischen und als Boden in eine Springform (26 cm) mit Backpapier drücken.',
            'Quark, Frischkäse, Eier, Erythrit, Puddingpulver, Vanille, Salz, den Saft und die abgeriebene Schale der Zitrone nur kurz glatt rühren (nicht schaumig schlagen) und auf den Boden gießen.',
            '50–55 Minuten backen, bis der Rand fest ist und die Mitte noch leicht wackelt. Im ausgeschalteten Ofen bei leicht geöffneter Tür 30 Minuten abkühlen lassen.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen und in 12 Stücke schneiden.'],
  frage='Cheesecake: pur oder mit Beeren obendrauf?', tags='#cheesecake #newyorkcheesecake #käsekuchen #backen #fitmitkev',
  prompt="A tall round New York style cheesecake on a round white cake plate"+PL+"a high dense creamy pale ivory cheesecake with a smooth flat top that is lightly golden at the edge and a thin golden brown biscuit crumb base, two slices cut out of the cake, one tall slice on a small white plate in front clearly showing the dense creamy pale filling and the thin biscuit base from the side, a fork beside the plate, no berries, no fruit, no sauce, no whipped cream, no powdered sugar, no glass."+P_END),
 NougatMousse=dict(key='NougatMousse', suess=True, hook='In 5 Minuten fertig:', titel=['NOUGAT-MOUSSE','AUS 4 ZUTATEN'], portion='pro Schälchen', anzahl=4, vs=380,
  zutaten=[Z('500 g','Skyr','skyr','skyr',500), Z('50 g','Nuss-Nougat-Creme','nuss_nougat_creme','nougat',50), Z('15 g','Backkakao','backkakao','kakao',15),
           Z('30 g','Erythrit','erythrit','erythrit',30)],
  ex=[], exnut=[],
  intro='Nougat-Mousse ohne Sahne und ohne Ei: Skyr, Nuss-Nougat-Creme, Kakao und Erythrit, 2 Minuten luftig aufgeschlagen. Schmeckt wie die Füllung von deinem liebsten Nougat-Riegel. In 5 Minuten fertig, 4 Schälchen: {k} kcal und {p} g Eiweiß pro Schälchen statt 380 für Mousse au Chocolat mit Sahne!',
  schritte=['Die Nuss-Nougat-Creme 20 Sekunden in der Mikrowelle oder im warmen Wasserbad weich werden lassen.',
            'Skyr, Kakao und Erythrit mit dem Mixer 2 Minuten luftig aufschlagen, dann 40 g der weichen Nougatcreme unterrühren.',
            'In 4 Schälchen füllen und je einen kleinen Klecks der restlichen Nougatcreme daraufsetzen. Sofort löffeln oder 1 Stunde kalt stellen, dann wird die Mousse noch fester.'],
  frage='Nougat oder Zartbitter: Welche Mousse löffelst du lieber?', tags='#nougat #mousse #dessert #schnellerezepte #fitmitkev',
  prompt="Two small round white ceramic bowls filled with thick airy light brown nougat mousse with a smooth swirled top and a small swirl of darker glossy nut nougat cream in the middle, seen from above at a 45 degree angle, both bowls fully visible with empty table space left and right of them, a teaspoon has taken one scoop out of the front bowl showing the airy light brown mousse, no whole nuts, no chopped nuts, no chocolate bar, no cookies, no glasses, no jars."+P_END),
 KaeseTannenbaumBuch=dict(key='KaeseTannenbaumBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['KÄSE-TANNENBAUM','ZUM ZUPFEN'], portion='pro Portion', anzahl=8, vs=300, fix=(205,11,None,None),
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('300 g','Skyr','skyr','skyr',300), Z('2 TL','Backpulver','backpulver','backpulver',8),
           Z('125 g','Mozzarella light','mozzarella_light','mozzarella',125), Z('30 g','Butter (geschmolzen)','butter','butter',30), Z('2 Zehen','Knoblauch','knoblauch','knoblauch',6),
           Z('1 Bund','Petersilie','petersilie','petersilie',20), Z('1 Scheibe','Käse light (für den Stern)','kaesescheiben','kaesescheiben',20)],
  ex=['1 TL Salz'], exnut=[],
  intro='26 Teigbällchen mit Mozzarella-Kern, zum Tannenbaum gestapelt und mit Kräuterbutter bestrichen. Warm zupfen, der Käse zieht Fäden.',
  schritte=['Mehl, Skyr, Backpulver und Salz zu einem glatten Teig kneten und in 26 Stücke teilen.',
            'Mozzarella in 26 Würfel schneiden. Jedes Teigstück flach drücken, einen Würfel hineinlegen und zu einer Kugel verschließen.',
            'Auf einem Blech mit Backpapier 12 Kugeln dicht als Kreis legen, darauf 8, dann 4 und oben 2 Kugeln stapeln – so entsteht ein Tannenbaum. Mit langen Holzspießen in der Mitte fixieren.',
            'Butter schmelzen, mit gepresstem Knoblauch und gehackter Petersilie mischen und die Kugeln damit bestreichen.',
            'Bei 190 °C Ober-/Unterhitze 25–30 Minuten goldbraun backen. Aus der Käsescheibe einen Stern ausstechen, oben aufsetzen und warm zupfen.'],
  frage='Zupfbrot: mit Käse gefüllt oder lieber mit Kräuterbutter pur?', tags='#zupfbrot #partyrezepte #fingerfood #rezeptbuch #fitmitkev',
  prompt="A Christmas tree made of about 26 small round golden brown baked dough balls stacked in tiers into a cone shaped tree on a round light wooden board, the tiers getting smaller towards the top, the balls glossy with melted garlic herb butter and sprinkled with finely chopped green parsley, a small yellow cheese star on the very top, seen from the front at a 30 degree angle, the whole tree fully visible with empty table space left and right of it, one dough ball pulled away in front showing a long stretchy string of melted mozzarella, no dip, no tomatoes, no rosemary, no fir branches, no candles."+P_END),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
for _k in ('KipferlBowl','Tannenbaum','SchokoKipferl'):      # Aufteilung steht in den Schritten; Zutat kurz, damit die Zucker-Wahl greift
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
PLURAL={'Churros','QuarkWoelkchen','Haselnussmakronen','Tannenbaum','SchokoKipferl','YesToertchen'}   # Board-Zeile „haben … nur“ statt „hat … nur“
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
NAME.update({'Apfelpfannkuchen':'Apfelpfannkuchen aus dem Ofen','Churros':'Churros aus dem Ofen','Schlafrock':'Würstchen im Schlafrock aus Skyr-Teig','QuarkWoelkchen':'Quark-Wölkchen','YesToertchen':'Yes-Törtchen selbst gemacht','NYCheesecake':'New York Cheesecake in leicht','NougatMousse':'Nougat-Mousse aus 4 Zutaten','KaeseTannenbaumBuch':'Käse-Tannenbaum zum Zupfen'})
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
EMO.update({'Apfelpfannkuchen':'🍎','Churros':'😍','Schlafrock':'🌭','QuarkWoelkchen':'☁️','YesToertchen':'🍫','NYCheesecake':'🍰','NougatMousse':'🤎','KaeseTannenbaumBuch':'🎄'})
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '') for k,v in ALLE.items()}
MENGE.update({'Apfelpfannkuchen':'4 Portionen, Auflaufform 20 × 30 cm','Churros':'4 Portionen, 20 Stück','Schlafrock':'8 Stück','QuarkWoelkchen':'40 Stück','YesToertchen':'12 Törtchen, Backblech 30 × 40 cm','NYCheesecake':'12 Stücke, Springform 26 cm','NougatMousse':'4 Schälchen','KaeseTannenbaumBuch':'8 Portionen',
              'KipferlBowl':'1 Bowl, Auflaufform 15 × 10 cm','ZitronenBowl':'1 Bowl, Auflaufform 15 × 10 cm','BaumkuchenBowl':'1 Bowl, Auflaufform 15 × 10 cm'})
ORDER={}
for _k,_r in ALLE.items():
    _r['name']=NAME[_k]
    if 'prompt' in _r: _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace('small glass','small white ceramic').replace(' glass ',' white ceramic ')
# --- Bowls: Keramikform statt Glas (Kev: kein Glas) ---
_BF="A small rectangular white ceramic baking dish about 15 by 10 cm with two small handles"+FORM
ALLE['KipferlBowl']['prompt']=_BF+"inside a creamy pale yellow vanilla cheesecake covered with golden almond crumble streusel and thickly dusted with fine white powdered sweetener, one spoonful scooped out at the front showing the creamy vanilla filling, a plain metal teaspoon beside the dish, no cookies, no vanilla pods, no glass."+P_END
ALLE['ZitronenBowl']['prompt']=_BF+"inside a golden yellow fluffy lemon sponge cake covered with a thick white lemon icing glaze and a little fine yellow lemon zest, one spoonful scooped out at the front showing a soft yellow crumb, a plain metal teaspoon and half a lemon beside the dish, no glass."+P_END
ALLE['BaumkuchenBowl']['prompt']=_BF+"inside a German Baumkuchen layer cake covered with a smooth glossy dark chocolate glaze, one spoonful scooped out at the front clearly showing many thin alternating pale yellow and golden brown layers like tree rings, a plain metal teaspoon beside the dish, no glass."+P_END
# --- Texte nach den Regeln (kein „ohne Zucker“, 4–5 Hashtags, Einfach-Versprechen nur, wenn es stimmt) ---
ALLE['Churros']['intro']=ALLE['Churros']['intro'].replace('Der Teig kommt ganz ohne Zucker aus und ist in 10 Minuten gerührt.','Der Teig ist in 10 Minuten gerührt.')
for _k,_t in dict(Apfelpfannkuchen='#apfelpfannkuchen #ofenpfannkuchen #pfannkuchen #rezept #fitmitkev', ZitronenBowl='#zitronenkuchen #bowl #nurfürdich #fitmitkev',
    Langos='#langos #weihnachtsmarkt #ohnefritteuse #rezept #fitmitkev', Schlafrock='#würstchenimschlafrock #fingerfood #partysnack #rezept #fitmitkev',
    SmashWrap='#smashburger #wrap #burger #rezept #fitmitkev', Haselnussmakronen='#makronen #haselnuss #weihnachtsplätzchen #fitmitkev',
    QuarkWoelkchen='#wölkchen #plätzchen #weihnachtsbäckerei #fitmitkev', KipferlBowl='#vanillekipferl #bowl #nurfürdich #fitmitkev').items():
    ALLE[_k]['tags']=_t
import json as _json, os as _os
_ob=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'order_best.json')
if _os.path.exists(_ob): ORDER.update({k:v for k,v in _json.load(open(_ob)).items() if v})
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert not r['suess'] or m[0]<=500
