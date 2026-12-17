# -*- coding: utf-8 -*-
# G122 – So 13.12.2026 (3. Advent), 6 zusätzliche Bildbeiträge (Kev 13.12., 02:34: „Kannst du auf 20 Bildbeiträge erhöhen ? Im gleichmäßige. Zeitfenster bis 22:45“;
#   Auswahl im Dialog „Alle gleichmäßig neu“). Wiederholer aus den stärksten Bild-Rezepten, frühestens nach 14 Tagen, jeweils neues Foto.
#   Eiweißbrot aus Frischkäse (g106, 29.11.) · Fanta-Kuchen (g105, 28.11.) · Quarkstollen (g106, 29.11.)
#   Quark-Gugelhupf (g104, 27.11.) · Donauwelle (g105, 28.11.) · Schokokuss-Torte (g104, 27.11.)
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G122'
def _rep(mod,key,hook,prompt,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n'): r.pop(x,None)
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
SEITE=" seen from the side at a 30 degree angle, the whole loaf fully visible with empty table space left and right of it, "
NEU=dict(
 Eiweissbrot=_rep('g106','Eiweissbrot','Ohne Mehl und ohne Kneten:',
  "A rectangular loaf of homemade protein bread on a light wooden cutting board"+SEITE+"a golden brown crust topped with green pumpkin seeds, the front end cut with three slices lying in front showing a moist light beige crumb with visible oat flakes, flax seeds and green pumpkin seeds, one slice topped with a thin layer of cream cheese and a few cucumber slices, a small bowl of pumpkin seeds beside the board, no butter dish, no jam, no ham, no glasses, no jars.",
  tags='#eiweißbrot #frühstück #brotbacken #rezept #fitmitkev', frage='Eiweißbrot: süß oder herzhaft belegt?'),
 FantaKuchen=_rep('g105','FantaKuchen','Wie vom Kindergeburtstag:',
  "A rectangular German Fanta sheet cake (Fantakuchen) on a light wooden board"+HOLZ+"cut into neat squares, a light golden sponge base, a thick smooth layer of white cream on top covered with many shiny orange mandarin segments and a light dusting of cinnamon, two squares lying on a small white plate in front clearly showing the golden sponge, the white cream layer and the mandarins from the side, a small bowl of mandarin segments beside the board, no bottles, no cans, no packaging, no logos, no glasses.",
  tags='#fantakuchen #blechkuchen #kindergeburtstag #backen #fitmitkev', frage='Fanta-Kuchen: Kindheitserinnerung oder kennst du gar nicht?'),
 Quarkstollen=_rep('g106','Quarkstollen','Zum 3. Advent:',
  "A German Christmas Quarkstollen loaf on a light wooden board"+SEITE+"a classic stollen shape thickly covered with white powdered sugar, the front end cut with two slices lying in front showing a light golden crumb with small dark shriveled raisins and small pale almond bits, a small bowl of raisins beside the board, no whole almonds, no marzipan core, no candles, no fir branches.",
  tags='#quarkstollen #stollen #advent #weihnachtsbäckerei #fitmitkev', frage='Stollen: mit Rosinen oder lieber ohne?'),
 QuarkGugelhupf=_rep('g104','QuarkGugelhupf','Saftig wie bei Oma:',
  "A classic German Gugelhupf bundt cake with a fluted ring shape on a white cake plate"+PLATTE+"golden brown outside, thickly dusted with white powdered sugar, one slice cut out and lying on a small white plate in front clearly showing the moist pale yellow crumb with a few small dark raisins, half a lemon and a small bowl of raisins beside the plate, no chocolate, no glaze, no icing drizzle, no cream.",
  tags='#gugelhupf #quarkkuchen #wiebeioma #backen #fitmitkev', frage='Gugelhupf: mit Rosinen oder ohne?'),
 Donauwelle=_rep('g105','Donauwelle','Omas Klassiker vom Blech:',
  "A rectangular German Donauwelle sheet cake on a light wooden board"+HOLZ+"cut into neat squares, the top a thin dark chocolate layer with the classic wavy fork pattern, two squares lying on a small white plate in front clearly showing the cut side: a marbled light and dark sponge with dark red sour cherries in wavy layers, a thick layer of pale yellow vanilla cream and the thin dark chocolate top, a small bowl of sour cherries beside the board, no whipped cream, no glasses, no jars.",
  tags='#donauwelle #omasrezepte #blechkuchen #backen #fitmitkev', frage='Donauwelle: Lieblingskuchen oder zu viel Arbeit?'),
 SchokokussTorte=_rep('g104','SchokokussTorte','Ohne Backen:',
  "A round no-bake German chocolate marshmallow kiss cake (Schokokusstorte) on a white cake plate"+PLATTE+"a thin dark chocolate biscuit crumb base, a high smooth white cream layer with many small dark chocolate chips, a thin glossy dark chocolate layer on top, and a ring of eight whole chocolate-coated marshmallow kisses (round domes on thin wafer bases) standing along the top edge, one slice cut out and lying on a small white plate in front clearly showing the dark crumb base, the white cream with chocolate chips and the thin chocolate top from the side, no packaging, no logos, no glasses, no candles, no whipped cream rosettes.",
  tags='#schokokusstorte #ohnebacken #torte #kindergeburtstag #fitmitkev'),
)
for _k,_r in NEU.items():
    _r.setdefault('kurz',['–','–','–'])
    if not _r['prompt'].endswith(P_END): _r['prompt']+=P_END
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)
R=list(ALLE.values())
PLURAL=set()
NAME={'Eiweissbrot':'Eiweißbrot aus Frischkäse','FantaKuchen':'Fanta-Kuchen vom Blech in leicht','Quarkstollen':'Quarkstollen ohne Hefe',
      'QuarkGugelhupf':'Quark-Gugelhupf wie bei Oma','Donauwelle':'Donauwelle vom Blech in leicht','SchokokussTorte':'Schokokuss-Torte ohne Backen'}
EMO={'Eiweissbrot':'🍞','FantaKuchen':'🍊','Quarkstollen':'🎄','QuarkGugelhupf':'🍋','Donauwelle':'🍒','SchokokussTorte':'🍫'}
ORDER={'FantaKuchen':[0,4,3,1,2,5,7,6],'QuarkGugelhupf':[0,1,2,3,4,6,5,7],'Donauwelle':[0,2,3,1,4,6,5,7]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'
MENGE={'Eiweissbrot':'12 Scheiben, Kastenform 25 cm','FantaKuchen':'20 Stücke, Backblech 30 × 40 cm','Quarkstollen':'16 Scheiben',
       'QuarkGugelhupf':'16 Stücke, Gugelhupfform 22 cm','Donauwelle':'20 Stücke, Backblech 30 × 40 cm','SchokokussTorte':'12 Stücke, Springform 24 cm'}
if __name__=='__main__':
    import re
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit','glasform','glasschale','im glas'): print('!! WORT',r['key'],w) if w in txt.lower() else None
        assert 4<=len(r['tags'].split())<=5 and '#abnehmen' not in r['tags'], (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
        print(f"{r['key']:16s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])} | {r.get('frage')}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
            print('    INTRO',r['intro']); print('    MENGE?', r.get('menge'), r.get('form'))
    assert len({r['hook'] for r in R})==len(R)
    print('ok',len(R))
