# -*- coding: utf-8 -*-
# G123 – Mo 14.12.2026, Hauptseite im Stunden-Raster (Kev 10.12.): 12 Rezeptbilder + Buch 20:00 (MW 17:00 extra).
# Wiederholer (frühestens nach 14 Tagen, neues Foto), 3 neue: Currywurst-Pommes vom Blech (Variante zum Treffer Currywurst-Nudelauflauf, Sa 12.12.),
# TEST 11:00 Wiener Puddingplätzchen (Signal: zwei deutsche Mitbewerber am 12.12.), USA-TEST 13:00 Apfel-Zimtschnecken-Auflauf (Signal Allrecipes 12.12.).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
import g120_data   # gefl_wiener usw.
SERIE='G123'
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
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BOWLFORM="A small rectangular white ceramic baking dish about 15 by 10 cm"+FORM
NEU=dict(
 SnickersBowl=_rep('g107','SnickersBowl','Nur für dich:',
  BOWLFORM+"a golden oat cake inside, drizzled with light brown peanut butter and glossy melted dark chocolate, sprinkled with chopped salted peanuts, one spoonful scooped out showing the moist inside, a plain metal teaspoon beside the dish, a few peanuts on the table, no glasses, no jars, no packaging.",
  tags='#snickers #bowl #erdnuss #nurfürdich #fitmitkev'),
 Pfannkuchen=_rep('g107','Pfannkuchen','Herzhaft gefüllt:', tags='#pfannkuchen #herzhaft #frühstück #rezept #fitmitkev'),
 Zitronenkuchen=_rep('g94','Zitronenkuchen','Saftig & frisch:',
  "A round golden yellow lemon almond cake about 5 cm tall on a white cake stand seen from the front at a 30 degree angle, the whole cake stand fully visible with empty table space left and right of it, the top covered with a white lemon icing glaze dripping slightly over the edge and decorated with three thin lemon slices and fine yellow lemon zest, one slice cut and placed on a small white plate in front showing the moist golden crumb, half a lemon and a fork beside the plate.", tags='#zitronenkuchen #kuchen #ohnemehl #backen #fitmitkev'),
 ZimtBowl=_rep('g93','ZimtBowl','Wie vom Bäcker, nur kleiner:',
  BOWLFORM+"a golden oat cake with a dark brown cinnamon butter swirl baked into the top, topped with thin zigzag lines of white cream cheese glaze, one corner scooped out showing the moist cinnamon layers, a plain metal teaspoon beside the dish, a cinnamon stick on the table, no glasses, no jars.",
  tags='#zimtschnecken #bowl #zimt #nurfürdich #fitmitkev'),
 BountyKuchen=_rep('g107','BountyKuchen','Vom Blech:', tags='#bountykuchen #blechkuchen #kokos #backen #fitmitkev'),
 Tassenkuchen=_rep('g106','Tassenkuchen','In 3 Minuten:', tags='#tassenkuchen #schokokuchen #mikrowelle #nurfürdich #fitmitkev'),
 TortelliniAuflauf=_rep('g105','TortelliniAuflauf','Ofen an, fertig:', tags='#tortellini #auflauf #rezept #einfacherezepte #fitmitkev'),
 Spitzbuben=_rep('g106','Spitzbuben','Wie bei Oma:', tags='#spitzbuben #plätzchen #weihnachtsbäckerei #backen #fitmitkev'),
 PrinzenrolleBowl=_rep('g106','PrinzenrolleBowl','Zum Löffeln:',
  BOWLFORM+"inside: a dark chocolate sponge base, a thick smooth white vanilla cream layer, topped with coarse crumbs of dark chocolate sandwich cookies and one cookie half stuck upright in the cream, the cookies plain round dark sandwich cookies with a white vanilla filling and a blank surface, one spoonful scooped out showing the dark base and white cream, a plain metal teaspoon beside the dish, no glasses, no jars, no packaging, no logos.",
  tags='#prinzenrolle #bowl #schokolade #nurfürdich #fitmitkev'),
 # ---------------- NEU ----------------
 CurrywurstPommes=dict(key='CurrywurstPommes', suess=False, hook='Wie von der Bude:', titel=['CURRYWURST','MIT OFEN-POMMES'], portion='pro Portion', anzahl=4, vs=850,
  zutaten=[Z('1 kg','Kartoffeln (festkochend)','kartoffeln','kartoffeln',1000), Z('400 g','Geflügel-Wiener','gefluegel_wiener','gefl_wiener',400),
           Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',30),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('2 TL','Currypulver','currypulver','curry',4), Z('1 TL','Paprikapulver','paprikapulver','paprikapulver',2),
           Z('1 EL','Öl','oel','oel',10)],
  ex=['Salz, Pfeffer'], exnut=[],
  intro='Currywurst mit Pommes wie von der Bude, nur aus dem Ofen: Kartoffelstäbchen mit einem Esslöffel Öl knusprig gebacken, dazu Geflügelwürstchen in einer würzigen Currysoße aus passierten Tomaten. Ohne Fritteuse: {k} kcal und {p} g Eiweiß pro Portion statt 850 für Currywurst mit Pommes an der Bude!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Die Kartoffeln schälen, in Stäbchen schneiden, trocken tupfen, mit dem Öl, Salz und Paprikapulver mischen und auf einem Blech mit Backpapier verteilen. 30–35 Minuten goldbraun backen, nach der Hälfte wenden.',
            'Die Zwiebel fein würfeln und in einer beschichteten Pfanne ohne Fett glasig dünsten. Tomatenmark kurz mitrösten, passierte Tomaten und Currypulver einrühren und 10 Minuten köcheln lassen. Mit Salz und Pfeffer abschmecken.',
            'Die Würstchen in Scheiben schneiden, in der Soße 5 Minuten erhitzen und mit den Ofen-Pommes servieren. Nach Geschmack mit etwas Currypulver bestäuben.'],
  frage='Currywurst: mit Pommes, mit Brötchen oder pur?', tags='#currywurst #pommes #ohnefritteuse #rezept #fitmitkev',
  prompt="German currywurst with oven fries on a white oval plate"+PLATTE+"golden crispy homemade potato fries piled on one side, sliced sausage pieces covered with thick glossy red curry tomato sauce and a light dusting of curry powder on the other side, a small wooden fork stuck in a sausage piece, no paper tray, no mayonnaise, no ketchup bottle, no packaging, no glasses."+P_END),
 Puddingplaetzchen=dict(key='Puddingplaetzchen', suess=True, hook='Zergehen im Mund:', titel=['WIENER','PUDDINGPLÄTZCHEN'], portion='pro Stück', anzahl=30, vs=90,
  zutaten=[Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),
           Z('80 g','Butter (weich)','butter','butter',80), Z('100 g','Magerquark','magerquark','quark',100), Z('1 Stück','Ei','ei','ei',st=1),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('60 g','Aprikosenmarmelade','aprikosenmarmelade','aprikosenmarmelade',60)],
  ex=['½ TL Backpulver, 1 Prise Salz'], exnut=[],
  intro='Wiener Puddingplätzchen, die auf der Zunge zergehen: Mürbeteig mit Vanillepudding-Pulver, in der Mitte ein Klecks Aprikosenmarmelade. Mit Quark statt der Hälfte der Butter: {k} kcal pro Stück statt 90 für ein klassisches Puddingplätzchen!',
  schritte=['Mehl, Puddingpulver, Backpulver und Salz mischen. Butter, Quark, Ei und Erythrit dazugeben und schnell zu einem glatten Teig kneten. 30 Minuten kalt stellen.',
            'Den Teig zu 30 kleinen Kugeln formen, auf ein Blech mit Backpapier setzen und mit dem Kochlöffelstiel in jede Kugel eine Mulde drücken.',
            'Die Marmelade glatt rühren und mit einem Teelöffel in die Mulden füllen. Bei 180 °C Ober-/Unterhitze 12–14 Minuten hell backen und auf dem Blech auskühlen lassen.'],
  frage='Puddingplätzchen: mit Marmelade oder mit Schokolade?', tags='#puddingplätzchen #plätzchen #weihnachtsbäckerei #backen #fitmitkev',
  prompt="A white plate with round German Viennese pudding cookies"+PLATTE+"pale golden soft shortbread cookies with a smooth slightly cracked surface, each with a small round hollow in the middle filled with glossy orange apricot jam, about fifteen cookies on the plate, one cookie broken in half in front showing the soft fine crumb, a few cookies beside the plate, no powdered sugar, no chocolate, no glasses, no jars, no packaging."+P_END),
 ApfelZimtAuflauf=dict(key='ApfelZimtAuflauf', suess=True, hook='Fürs Weihnachtsfrühstück:', titel=['APFEL-ZIMTSCHNECKEN-','AUFLAUF'], portion='pro Portion', anzahl=8, vs=480,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('200 g','Magerquark','magerquark','quark',200), Z('3 Stück','Eier','eier','ei',st=3),
           Z('3 Stück','Äpfel','apfel','apfel',st=3), Z('250 ml','Milch (1,5 %)','milch','milch',250), Z('40 g','Haferflocken','haferflocken','haferflocken',40),
           Z('40 g','Butter','butter','butter',40), Z('80 g','Erythrit','erythrit','erythrit',80)],
  ex=['3 EL Öl (30 ml) für den Teig','3 TL Zimt, 1 Päckchen Backpulver, 1 Prise Salz','Für den Guss: 2 EL Skyr (30 g), 1 TL Puder-Erythrit'], exnut=[(270,0,0,30),(20,3,1,0)],
  intro='Zimtschnecken als Auflauf für das Weihnachtsfrühstück: Quark-Öl-Teig mit Zimt aufrollen, in Stücke schneiden, mit Apfelwürfeln in die Form, Eiermilch darüber und über Nacht in den Kühlschrank. Morgens Haferstreusel drauf und ab in den Ofen: {k} kcal und {p} g Eiweiß pro Portion statt 480 für den Auflauf aus fertigen Zimtschnecken mit Sahne!',
  schritte=['Mehl, Backpulver, Salz und 30 g Erythrit mischen. Quark, 1 Ei, 50 ml Milch und das Öl dazugeben und zu einem glatten Teig kneten. Auf etwas Mehl zu einem Rechteck (ca. 30 × 40 cm) ausrollen.',
            '20 g Butter schmelzen, auf den Teig streichen, mit 2 TL Zimt und 30 g Erythrit bestreuen und von der langen Seite her aufrollen. In 3 cm dicke Stücke schneiden.',
            'Die Äpfel in Würfel schneiden. Schneckenstücke und Apfelwürfel in einer Auflaufform (ca. 20 × 30 cm) verteilen. 2 Eier mit 200 ml Milch verquirlen, darübergießen, abdecken und über Nacht (mindestens 4 Stunden) kalt stellen.',
            'Haferflocken, 20 g weiche Butter, 1 TL Zimt und 20 g Erythrit zu Streuseln verkneten und darüberstreuen. Bei 180 °C Ober-/Unterhitze 35–40 Minuten goldbraun backen. Skyr mit Puder-Erythrit glatt rühren, in dünnen Linien über den warmen Auflauf ziehen und servieren.'],
  frage='Weihnachtsfrühstück: süß oder herzhaft?', tags='#zimtschnecken #apfel #weihnachtsfrühstück #backen #fitmitkev',
  prompt="A white rectangular ceramic baking dish"+FORM+"a golden brown baked cinnamon roll casserole: pieces of rolled cinnamon swirl dough nestled with soft baked apple cubes, crunchy golden oat crumble on top, lightly drizzled with a thin white glaze, one square portion lifted out and lying on a small white plate in front showing the soft layers with cinnamon swirls and apple pieces, a cinnamon stick and a red apple beside the dish, no cream, no glasses, no jars, no packaging."+P_END),
 # ---------------- 20:00 BUCH-REZEPT (wortgleich aus „Weihnachtsbäckerei in leicht“, Kuchen & Stollen · 26; Werte fest wie gedruckt) ----------------
 BiskuitrolleBuch=dict(key='BiskuitrolleBuch', suess=True, hook='1 von 36 aus meinem Buch:', titel=['SPEKULATIUS-','BISKUITROLLE'], portion='pro Stück', anzahl=12, vs=280, fix=(130,7,None,None),
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('120 g','Erythrit','erythrit','erythrit',120), Z('80 g','Dinkelmehl','dinkelmehl','dinkelmehl',80), Z('30 g','Speisestärke','speisestaerke','speisestaerke',30),
           Z('300 g','Skyr','skyr','skyr',300), Z('150 g','Frischkäse light','frischkaese_light','frischkaese',150), Z('6 Stück','Spekulatius','spekulatius','spekulatius',st=6),
           Z('40 g','Spekulatius-Creme','spekulatiuscreme','spekulatiuscreme',40)],
  ex=['½ TL Backpulver','1 Prise Salz'], exnut=[],
  intro='Die Biskuitrolle von Omas Kaffeetafel als Weihnachtsversion: luftiger Biskuit, Spekulatius-Creme und Keksbrösel.',
  schritte=['Eier trennen. Eigelb mit 60 g Erythrit 5 Minuten hell und dick aufschlagen. Mehl, Stärke und ½ TL Backpulver unterheben. Eiweiß mit einer Prise Salz steif schlagen und unterheben.',
            'Auf ein Blech (30 × 40 cm) mit Backpapier streichen und bei 200 °C Ober-/Unterhitze 10–12 Minuten backen. Sofort auf ein mit Erythrit bestreutes Küchentuch stürzen, Papier abziehen, mit dem Tuch aufrollen und auskühlen lassen.',
            'Skyr, Frischkäse, 60 g gemahlenes Erythrit und Spekulatius-Creme glatt rühren. 4 Spekulatius fein zerbröseln und unterrühren.',
            'Biskuit entrollen, mit der Creme bestreichen, wieder aufrollen und 2 Stunden kalt stellen. Die restlichen 2 Spekulatius zerbröseln, darüberstreuen und in 12 Stücke schneiden.'],
  frage='Biskuitrolle: mit Spekulatius oder klassisch mit Erdbeeren?', tags='#biskuitrolle #spekulatius #weihnachtsbäckerei #rezeptbuch #fitmitkev',
  prompt="A long German Christmas Swiss roll (Biskuitrolle) on a light wooden board"+HOLZ+"a light golden sponge rolled around a light beige speculoos cream, the top sprinkled with brown speculoos cookie crumbs, the front end cut with two slices lying in front showing the perfect spiral of sponge and cream, a few small rectangular plain spiced cookies with a blank surface beside the board, no whipped cream rosettes, no glasses, no packaging, no logos."+P_END),
)
# Wörter, die nicht mehr vorkommen dürfen (Kev): „zuckerfrei“, „Glasform“
NEU['Spitzbuben']['ex']=['1 TL Vanilleextrakt, 1 Prise Salz','20 g Puder-Erythrit zum Bestäuben']
NEU['SnickersBowl']['intro']=NEU['SnickersBowl']['intro'].replace('aus der kleinen Glasform','aus der kleinen Form')
NEU['Spitzbuben']['schritte']=[x.replace('Erythrit, Vanillezucker und Salz','Erythrit und Salz').replace('Skyr und Eigelb zugeben','Skyr, Eigelb und Vanilleextrakt zugeben') for x in NEU['Spitzbuben']['schritte']]
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
R=list(ALLE.values())
PLURAL=set()
NAME={'SnickersBowl':'Snickers-Bowl nur für dich','Pfannkuchen':'Herzhafte Pfannkuchen mit Schinken und Käse','Zitronenkuchen':'Zitronenkuchen ohne Mehl und Butter',
      'ZimtBowl':'Zimtschnecken-Bowl nur für dich','BountyKuchen':'Bounty-Kuchen vom Blech','Tassenkuchen':'Schoko-Tassenkuchen in 3 Minuten',
      'TortelliniAuflauf':'Tortellini-Auflauf','Spitzbuben':'Spitzbuben mit Marmelade','PrinzenrolleBowl':'Prinzenrolle-Bowl nur für dich',
      'CurrywurstPommes':'Currywurst mit Ofen-Pommes','Puddingplaetzchen':'Wiener Puddingplätzchen','ApfelZimtAuflauf':'Apfel-Zimtschnecken-Auflauf über Nacht',
      'BiskuitrolleBuch':'Spekulatius-Biskuitrolle'}
EMO={'SnickersBowl':'🥜','Pfannkuchen':'🧀','Zitronenkuchen':'🍋','ZimtBowl':'🤎','BountyKuchen':'🥥','Tassenkuchen':'☕','TortelliniAuflauf':'😋','Spitzbuben':'⭐',
     'PrinzenrolleBowl':'🍪','CurrywurstPommes':'🍟','Puddingplaetzchen':'🍪','ApfelZimtAuflauf':'🍎','BiskuitrolleBuch':'🎄'}
ORDER={'ZimtBowl':[0,1,2,3,6,5,4,7],'Tassenkuchen':[0,1,2,3,4,6,5],'Puddingplaetzchen':[0,3,2,1,6,4,5]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'
MENGE={'SnickersBowl':'1 Bowl','Pfannkuchen':'4 Portionen','Zitronenkuchen':'8 Stücke, Springform 20 cm','ZimtBowl':'1 Bowl','BountyKuchen':'20 Stücke, Backblech',
       'Tassenkuchen':'1 Tasse','TortelliniAuflauf':'4 Portionen','Spitzbuben':'30 Stück','PrinzenrolleBowl':'1 Bowl','CurrywurstPommes':'4 Portionen',
       'Puddingplaetzchen':'30 Stück','ApfelZimtAuflauf':'8 Portionen, Auflaufform 20 × 30 cm','BiskuitrolleBuch':'12 Stücke, Blech 30 × 40 cm'}
if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and (k<=500), (r['key'],k,r['vs'])
        txt=(r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']+' '.join(r['ex'])+' '.join(z['name'] for z in r['zutaten'])).lower()
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit','glasform','glasschale','im glas'):
            if w in txt: print('!! WORT',r['key'],w)
        assert 4<=len(r['tags'].split())<=5 and '#abnehmen' not in r['tags'], (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
        print(f"{r['key']:18s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
    assert len({r['hook'] for r in R})==len(R), sorted(r['hook'] for r in R)
    print('ok',len(R))
