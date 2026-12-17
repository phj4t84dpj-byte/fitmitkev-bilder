# -*- coding: utf-8 -*-
# G124 – Mo 14.12.2026, Aufstockung auf 20 Bildbeiträge (Kev 14.12., 00:05; Dialog „Alle gleichmäßig neu“): 5 zusätzliche Rezepte.
# Dazu kommt das Eiweißbrot aus G122 (So 07:40 verpasst). Wiederholer (frühestens nach 14 Tagen, neues Foto) + 2 neue.
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G124'
def _rep(mod,key,hook,prompt=None,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    r['hook']=hook; r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n'): r.pop(x,None)
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
FORM=" seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, "
NEU=dict(
 Eierschecke=_rep('g91','Eierschecke','Dreischichtig:',
  "A round German Eierschecke cake on a white cake stand seen from the front at a 30 degree angle, the whole cake stand fully visible with empty table space left and right of it, a thin golden shortcrust base, a thick white quark layer with a few raisins and a golden yellow custard top layer with a light brown baked surface, one slice cut and placed on a small white plate in front clearly showing the three layers from the side, a fork beside the plate, no cream, no fruit.",
  tags='#eierschecke #omasrezepte #kuchen #backen #fitmitkev'),
 Frikadellen=_rep('g89','Frikadellen','Aus dem Ofen:',
  "A white plate with two juicy browned oven-baked German meat patties (Frikadellen) covered with a creamy light brown mushroom sauce with sliced mushrooms and a little chopped parsley"+PLATTE+"a fork beside the plate, a baking tray with more meat patties blurred in the background, no potatoes, no bread, no salad.",
  tags='#frikadellen #hausmannskost #ofenrezept #rezept #fitmitkev'),
 Zwetschgenkuchen=_rep('g106','Zwetschgenkuchen','Auch im Winter:',
  "A rectangular German plum sheet cake (Zwetschgenkuchen) on a baking tray"+FORM+"a thin golden dough base densely covered with rows of halved purple plums standing on edge, glossy dark purple juices, sprinkled with cinnamon and a few sliced almonds, one square piece on a small white plate in front showing the dough and the plums, no cream, no crumble topping.",
  tags='#zwetschgenkuchen #blechkuchen #omasrezepte #backen #fitmitkev'),
 # ---------------- NEU ----------------
 Quarkkeulchen=dict(key='Quarkkeulchen', suess=True, hook='Aus Omas Pfanne:', titel=['QUARKKEULCHEN','MIT APFELMUS'], portion='pro Portion', anzahl=4, vs=520,
  zutaten=[Z('400 g','Kartoffeln (gekocht)','kartoffeln','kartoffeln',400), Z('250 g','Magerquark','magerquark','quark',250), Z('1 Stück','Ei','ei','ei',st=1),
           Z('80 g','Dinkelmehl','dinkelmehl','dinkelmehl',80), Z('40 g','Erythrit','erythrit','erythrit',40), Z('40 g','Rosinen','rosinen','rosinen',40),
           Z('1 EL','Öl','oel','oel',10), Z('200 g','Apfelmus (ungesüßt)','apfelmus','apfelmus',200)],
  ex=['1 TL Zimt, 1 Prise Salz'], exnut=[],
  intro='Quarkkeulchen wie bei Oma: kleine, goldbraune Küchlein aus Kartoffeln und Quark mit Rosinen und Zimt, dazu Apfelmus. Bei mir mit nur einem Esslöffel Öl für die ganze Pfanne: {k} kcal und {p} g Eiweiß pro Portion (3 Keulchen mit Apfelmus) statt 520 für die Variante aus reichlich Butterschmalz mit Zimtzucker!',
  schritte=['Die gekochten Kartoffeln (am besten vom Vortag) pellen und fein reiben oder durch die Presse drücken.',
            'Kartoffeln mit Quark, Ei, Mehl, Erythrit, Zimt und Salz zu einem glatten Teig verkneten und die Rosinen unterheben. Mit feuchten Händen 12 kleine flache Küchlein formen.',
            'Das Öl in einer großen beschichteten Pfanne erhitzen und die Keulchen bei mittlerer Hitze pro Seite 3–4 Minuten goldbraun braten.',
            'Mit Apfelmus servieren und nach Geschmack mit etwas Zimt bestäuben.'],
  frage='Quarkkeulchen: mit Apfelmus oder mit Zimt und Zucker?', tags='#quarkkeulchen #omasrezepte #pfannkuchen #rezept #fitmitkev',
  prompt="A white plate with three golden brown round German potato quark pancakes (Quarkkeulchen) with a few raisins visible in the crust"+PLATTE+"a small white bowl of smooth light apple sauce next to them, a light dusting of cinnamon on the pancakes, one pancake cut open in front showing the soft pale inside with raisins, a fork beside the plate, no powdered sugar, no whipped cream, no berries, no syrup."+P_END),
 Stracciatella=dict(key='Stracciatella', suess=True, hook='Frisch aus dem Kühlschrank:', titel=['STRACCIATELLA-','KUCHEN VOM BLECH'], portion='pro Stück', anzahl=20, vs=320,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('4 Stück','Eier','eier','ei',st=4), Z('150 g','Erythrit','erythrit','erythrit',150),
           Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('600 g','Skyr','skyr','skyr',600), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),
           Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80)],
  ex=['50 ml neutrales Öl, 1 Päckchen Backpulver','1 Päckchen Sofort-Gelatine (für die Creme)'], exnut=[(450,0,0,50)],
  intro='Stracciatella-Kuchen vom Blech: ein heller, luftiger Boden, darauf eine dicke Vanille-Skyr-Creme mit zarten Schokoraspeln und obendrauf noch mehr Schokolade. Schmeckt wie Stracciatella-Eis, nur als Kuchen: {k} kcal und {p} g Eiweiß pro Stück statt 320 für ein Stück Sahne-Blechkuchen vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Die Eier mit 100 g Erythrit 3 Minuten schaumig schlagen, Milch und Öl unterrühren, Mehl und Backpulver unterheben. Auf das Blech streichen, 15 Minuten backen und auskühlen lassen.',
            'Skyr, Puddingpulver und restliches Erythrit glatt rühren, die Sofort-Gelatine einrühren. 60 g Schokolade fein raspeln, unterheben und die Creme auf den Boden streichen.',
            'Die restliche Schokolade darüberraspeln, mindestens 2 Stunden kalt stellen und in 20 Stücke schneiden.'],
  frage='Stracciatella: lieber als Eis oder als Kuchen?', tags='#stracciatella #blechkuchen #kuchen #backen #fitmitkev',
  prompt="A rectangular German sheet cake on a baking tray"+FORM+"a thin light golden sponge base, a thick smooth white vanilla cream layer full of fine dark chocolate shavings like stracciatella ice cream, more fine dark chocolate shavings on top, cut into neat squares, two squares on a small white plate in front showing the speckled white cream layer on the sponge, no fruit, no whipped cream rosettes, no chocolate glaze."+P_END),
)
for _r in NEU.values(): _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
R=list(ALLE.values())
PLURAL=set()
NAME={'Eierschecke':'Eierschecke in leicht','Frikadellen':'Frikadellen aus dem Ofen mit Rahmsoße','Zwetschgenkuchen':'Zwetschgenkuchen vom Blech',
      'Quarkkeulchen':'Quarkkeulchen mit Apfelmus','Stracciatella':'Stracciatella-Kuchen vom Blech'}
EMO={'Eierschecke':'🥚','Frikadellen':'😋','Zwetschgenkuchen':'💜','Quarkkeulchen':'🍎','Stracciatella':'🍫'}
ORDER={'Zwetschgenkuchen':[0,1,2,3,4,6,5],'Stracciatella':[0,4,3,6,2,1,5]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'
MENGE={'Eierschecke':'12 Stücke, Springform 26 cm','Frikadellen':'4 Portionen','Zwetschgenkuchen':'20 Stücke, Backblech 30 × 40 cm','Quarkkeulchen':'4 Portionen, 12 Stück','Stracciatella':'20 Stücke, Backblech 30 × 40 cm'}
if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=(r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']+' '.join(r['ex'])+' '.join(z['name'] for z in r['zutaten'])).lower()
        for w in ('abnehm','ohne zucker','zugesetzter zucker','zuckerfrei','xylit','glasform','im glas'):
            if w in txt: print('!! WORT',r['key'],w)
        assert 4<=len(r['tags'].split())<=5, (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
        print(f"{r['key']:18s} {k:4d} kcal {p:3d}P {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
    print('ok',len(R))
