# -*- coding: utf-8 -*-
# G118 – Do 10.12.2026, 10 Rezepte + Buch-Rezept 20:15 (Mehrwert MW18 liegt fertig für Fr 17:15, Kev entscheidet, ob er auf Do rückt).
# Plan nach Kevs Einnahmen-Regeln vom 9.12. (claude/einnahmen-analyse-2026-12-09.md): 2–3 Bowls „nur für dich“, 3 herzhafte, Wiederholer der Top-20 frühestens nach 14 Tagen.
# Meta-Regeln (Kev 9.12., 07:14): kein Bildbeitrag 06:20–07:40 und 17:20–18:40, 4–5 Hashtags, Frage auch im Beitragstext.
#   06:10 Milchschnitte-Bowl          Wiederholer (g93n, zuletzt 18.11.), neues Foto
#   08:20 Döner-Kartoffeln            herzhaft, Wiederholer (g102, zuletzt 25.11.), neues Foto
#   09:40 Pudding-Streuselkuchen      Wiederholer (g93, zuletzt 22.11.), neues Foto
#   11:00 Schokomakronen aus 4 Zutaten   TEST 11:00, neu (kleine Zahl pro Stück)
#   11:40 Spekulatius-Käsekuchen-Bowl Wiederholer (g90, zuletzt 19.11.), neues Foto
#   12:20 Laugenbrezeln aus Skyr-Teig herzhaft, Wiederholer (g88, zuletzt 26.11.), neues Foto
#   13:00 Schoko-Knusperkuchen        USA-Test (Vorbild: Chocolate Crunch Sheet Cake), neu
#   14:20 Marmorkuchen-Bowl           Wiederholer (g91, zuletzt 21.11.), neues Foto
#   15:40 Flammkuchen aus Skyr-Teig   herzhaft, Wiederholer (g89, zuletzt 25.11.), neues Foto
#   16:40 Baumkuchen in leicht        aus dem Archiv (g80, Werte neu gerechnet), neues Foto
# Buch-Rezept 20:15: Gefüllte Paprika mit Hack und Reis (1 von 36 aus „Wohlfühlküche in leicht“, Omas Klassiker; Werte 365 kcal / 38 g wie im Buch,
#   von Kev am 25.11. gegen sein PDF bestätigt; Rezepttext aus der Archiv-Vorlage G51GefuelltePaprika, aus der das Buch gesetzt wurde).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BLECH, BRETT, TELLER
SERIE='G118'
NUT.setdefault('nougatcreme',(530,6,57,31))
NUT.setdefault('marzipan',(450,8,50,25))
def _rep(mod,key,hook,prompt,**kw):
    """Rezept unverändert aus einem früheren Tagesbau holen; Schriftzug und Foto neu, auf Wunsch auch Intro/Tags (kw)."""
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]
    r['hook']=hook; r['prompt']=prompt+P_END; r['rep']=mod; r.update(kw); r.setdefault('kurz',['–','–','–'])
    return r
PLATTE=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
HOLZ=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
SCHALE=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
NEU=dict(
 # ---------------- WIEDERHOLER (Rezept gleich, neues Foto, neuer Schriftzug) ----------------
 MilchschnitteBowl=_rep('g93n','MilchschnitteBowl','Nur für dich:',
  "A small rectangular white ceramic baking dish"+SCHALE+"filled with a dark chocolate sponge layer at the bottom and a thick smooth snow-white milk cream layer on top, the top dusted with a little cocoa powder in a thin stripe, a spoon has taken one scoop out of the front corner showing the dark sponge and the thick white cream layer from the side, a small jar of golden honey and a few squares of dark chocolate beside the dish, no glasses, no packaging.",
  tags='#milchschnitte #bowl #nurfürdich #dessert #fitmitkev'),
 DoenerKartoffeln=_rep('g102','DoenerKartoffeln','Döner mal anders:',
  "A rectangular baking tray lined with baking paper"+SCHALE.replace('dish','tray')+"filled with crispy golden roasted potato wedges and spiced golden brown chicken strips, topped with fresh shredded iceberg lettuce, diced red tomatoes and thin red onion rings, a generous drizzle of thick white garlic yogurt sauce over the top, a small white bowl of garlic yogurt sauce beside the tray, no bread, no pita.",
  tags='#döner #kartoffeln #rezept #einfacherezepte #fitmitkev'),
 PuddingStreusel=_rep('g93','PuddingStreusel','Omas Kaffeetafel:',
  BLECH+"a German custard crumble sheet cake seen from above at a 45 degree angle, the whole tray fully visible with empty table space left and right of it, lots of big golden brown crumbles on top, cut into squares, two squares on a small white plate in front clearly showing from the side a thin pale dough base, a very thick creamy pale yellow vanilla custard layer and golden crumbles on top, no fruit.",
  tags='#streuselkuchen #puddingkuchen #rezept #backen #fitmitkev'),
 SpekKaeseBowl=_rep('g90','SpekKaeseBowl','Ganz für dich allein:',
  "A small round white ceramic baking dish"+SCHALE+"filled with a baked creamy pale yellow cheesecake with a light golden top, coarse crumbled brown speculoos cookie pieces sprinkled over the top, a spoon has taken one scoop out of the front showing the thin brown speculoos crumb base and the thick creamy cheesecake layer from the side, two whole rectangular brown speculoos cookies with an embossed pattern beside the dish, no glasses.",
  tags='#spekulatius #käsekuchen #bowl #nurfürdich #fitmitkev'),
 LaugenBrezeln=_rep('g88','LaugenBrezeln','Wie vom Bäcker:',
  "Five shiny dark brown German soft pretzels (Laugenbrezeln) with thick bellies and thin crossed arms, sprinkled with coarse white pretzel salt, arranged on a light wooden board"+HOLZ+"one pretzel broken open in front showing the soft white fluffy crumb, a small bowl of coarse salt beside the board, no butter, no cheese, no sesame.",
  tags='#brezeln #laugengebäck #rezept #einfacherezepte #fitmitkev'),
 MarmorBowl=_rep('g91','MarmorBowl','Wie bei Oma:',
  "A small rectangular white ceramic baking dish"+SCHALE+"filled with a fluffy warm baked marble cake with a golden domed top and visible dark chocolate swirls, a spoon has taken one scoop out of the front corner showing the light vanilla and dark chocolate marbled crumb from the side, a small bowl of cocoa powder beside the dish, no glasses.",
  intro='Marmorkuchen wie bei Oma, nur als warme Bowl für dich allein: hell und dunkel marmoriert, saftig aus Haferflocken und Skyr, in 5 Minuten gerührt und 20 Minuten im Ofen. Ganz ohne Butter: {k} kcal und {p} g Eiweiß die ganze Bowl statt 650 für zwei Stücke Marmorkuchen vom Bäcker!',
  tags='#marmorkuchen #bowl #nurfürdich #dessert #fitmitkev'),
 Flammkuchen=_rep('g89','Flammkuchen','In 20 Minuten:',
  "Two thin rectangular crispy Alsatian tarte flambée (Flammkuchen) with golden brown blistered edges on a light wooden board"+HOLZ+"thinly spread white creamy sauce, thin red onion rings, small pieces of ham and sliced mushrooms on top, one flammkuchen cut into squares with one piece lifted slightly in front showing the very thin crispy base, no herbs, no cheese strings, no tomato sauce.",
  tags='#flammkuchen #skyrteig #rezept #einfacherezepte #fitmitkev'),
 # ---------------- ARCHIV (g80, Werte neu gerechnet) ----------------
 Baumkuchen=dict(key='Baumkuchen', suess=True, hook='Wie aus der Konditorei:', titel=['BAUMKUCHEN','IN LEICHT'], portion='pro Scheibe', anzahl=18, vs=350,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('80 g','Butter (weich)','butter','butter',80), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('80 g','Dinkelmehl','dinkelmehl','dinkelmehl',80), Z('60 g','Speisestärke','speisestaerke','speisestaerke',60), Z('80 g','Marzipan-Rohmasse','marzipanrohmasse','marzipan',80),
           Z('100 g','Skyr','skyr','skyr',100), Z('100 g','Zartbitterschokolade','zartbitterschokolade','schokolade',100)],
  ex=['1 TL Vanilleextrakt','1 Prise Salz'], exnut=[],
  intro='Baumkuchen mit den typischen Schichten, Schicht für Schicht unter dem Grill gebacken, mit Marzipan im Teig und Zartbitter-Überzug. Klingt nach Konditorei, geht aber in jeder Kastenform: {k} kcal pro Scheibe statt 350 für eine Scheibe aus der Konditorei!',
  schritte=['Die Eier trennen. Butter, Erythrit, das fein geriebene Marzipan und Vanille schaumig rühren. Die Eigelbe einzeln unterrühren, dann den Skyr. Mehl und Speisestärke unterheben.',
            'Die Eiweiße mit einer Prise Salz steif schlagen und vorsichtig unterheben.',
            'Eine Kastenform (25 cm) mit Backpapier auslegen, 2–3 EL Teig dünn verstreichen und unter dem Backofengrill (250 °C) 2–3 Minuten goldbraun backen. So weitermachen, bis der Teig aufgebraucht ist (ca. 12–15 Schichten).',
            'Auskühlen lassen, stürzen, mit geschmolzener Schokolade überziehen und nach dem Festwerden in 18 Scheiben schneiden.'],
  frage='Baumkuchen: gekauft oder schon mal selbst gebacken?', tags='#baumkuchen #marzipan #rezept #backen #fitmitkev',
  prompt="A rectangular German layer cake (Baumkuchen) completely covered in a smooth glossy dark chocolate glaze on a light wooden board"+HOLZ+"several slices cut from the front end, the front slices lying flat clearly showing many thin golden yellow horizontal layers separated by thin darker golden brown lines like tree rings, framed by the dark chocolate coating, one slice standing on a small white plate in front, a few small pieces of marzipan beside the board, no cream, no fruit."),
 # ---------------- NEU ----------------
 Schokomakronen=dict(key='Schokomakronen', suess=True, hook='Nur 4 Zutaten:', titel=['SCHOKO-','MAKRONEN'], portion='pro Stück', anzahl=36, vs=75,
  zutaten=[Z('3 Stück','Eiweiß','eiweiss','eiweiss',100), Z('200 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',200),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('20 g','Backkakao','backkakao','kakao',20)],
  ex=['1 Prise Salz'], exnut=[],
  intro='Schokomakronen wie aus Omas Plätzchendose: außen knusprig, innen schön weich und schokoladig. Nur 4 Zutaten, ohne Mehl und ohne Butter, in 15 Minuten gerührt und 15 Minuten im Ofen: {k} kcal pro Makrone statt 75 für eine klassische mit Zucker!',
  schritte=['Den Ofen auf 150 °C Ober-/Unterhitze vorheizen und zwei Bleche mit Backpapier auslegen.',
            'Die Eiweiße mit einer Prise Salz steif schlagen, dabei das Erythrit langsam einrieseln lassen und weiterschlagen, bis der Eischnee glänzt.',
            'Gemahlene Haselnüsse und Backkakao mischen und vorsichtig unter den Eischnee heben.',
            'Mit zwei Teelöffeln 36 kleine Häufchen auf die Bleche setzen und 15–18 Minuten backen. Auf dem Blech auskühlen lassen, dann lösen sie sich leicht vom Papier.'],
  frage='Makronen: lieber Kokos oder Schoko?', tags='#makronen #plätzchen #rezept #backen #fitmitkev',
  prompt="Many small round dark brown chocolate hazelnut macaroons (German Schokomakronen), each a small domed mound with a slightly cracked crisp shiny surface, piled on a round white plate"+PLATTE+"one macaroon broken in half in front showing the soft moist dark chocolate nutty inside, a few whole hazelnuts and a small bowl of ground hazelnuts beside the plate, no wafer base, no chocolate glaze, no powdered sugar."),
 SchokoKnusper=dict(key='SchokoKnusper', suess=True, hook='Knusprig & saftig:', titel=['SCHOKO-','KNUSPERKUCHEN'], portion='pro Stück', anzahl=16, vs=380,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('40 g','Backkakao','backkakao','kakao',40), Z('3 Stück','Eier','eier','ei',st=3),
           Z('250 g','Skyr','skyr','skyr',250), Z('120 g','Erythrit','erythrit','erythrit',120), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80),
           Z('40 g','Nuss-Nougat-Creme','nuss_nougat_creme','nougatcreme',40), Z('40 g','Cornflakes','cornflakes','cornflakes',40)],
  ex=['80 ml Milch (1,5 %; 50 ml Teig, 30 ml Guss)','1 Päckchen Backpulver, Prise Salz'], exnut=[(38,2.7,3.9,1.2)],
  intro='Saftiger Schokokuchen aus einer Schüssel mit dickem Schokoguss und obendrauf knusprige Cornflakes in Nuss-Nougat. Bei jedem Bissen knackt es: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück Schokokuchen mit Guss vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Form (20 × 30 cm) mit Backpapier auslegen.',
            'Eier und Erythrit 3 Minuten schaumig schlagen, Skyr und 50 ml Milch unterrühren. Mehl, Kakao, Backpulver und eine Prise Salz mischen, unterheben und in die Form streichen. 25 Minuten backen und auskühlen lassen.',
            'Die Schokolade mit 30 ml Milch über dem Wasserbad schmelzen, glatt rühren und auf dem Kuchen verstreichen.',
            'Die Nuss-Nougat-Creme kurz erwärmen, mit den Cornflakes mischen und auf dem noch weichen Guss verteilen. 30 Minuten kalt stellen und in 16 Stücke schneiden.'],
  frage='Schokokuchen: lieber saftig oder mit Knusper obendrauf?', tags='#schokokuchen #blechkuchen #rezept #backen #fitmitkev',
  prompt="A rectangular chocolate sheet cake cut into neat squares on a light wooden board"+HOLZ+"a thick glossy dark chocolate glaze on top covered with golden crunchy cornflakes coated in chocolate hazelnut spread, one square on a small white plate in front clearly showing from the side a moist dark brown chocolate sponge, the dark glaze layer and the crunchy golden cornflake topping, a small bowl of golden cornflakes beside the board, no cream, no fruit, no packaging."),
 # ---------------- 20:15 BUCH-REZEPT („Wohlfühlküche in leicht“, Omas Klassiker; Werte fest wie im Buch) ----------------
 PaprikaBuch=dict(key='PaprikaBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['GEFÜLLTE','PAPRIKA'], portion='pro Portion', anzahl=4, vs=650, fix=(365,38,None,None),
  zutaten=[Z('4 Stück','Paprika','rote_paprika','paprika_st',st=4), Z('500 g','Rinderhack (5 %)','rinderhack','hack',500), Z('100 g','Reis (roh)','reis','reis',100),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('500 g','Passierte Tomaten','passierte_tomaten','tomaten',500), Z('100 g','Skyr','skyr','skyr',100),
           Z('60 g','Geriebener Käse light','reibekaese_light','reibekaese',60), Z('1 Bund','Petersilie','petersilie','petersilie',0)],
  ex=['Salz, Pfeffer, 1 TL Paprikapulver, 1 TL Erythrit'], exnut=[],
  intro='', schritte=[], frage='Gefüllte Paprika: mit Reis oder ohne?', tags='#gefülltepaprika #wiebeioma #rezept #rezeptbuch #fitmitkev',
  prompt="A rectangular white baking dish"+SCHALE+"with four whole upright red bell peppers with their tops cut off, filled with minced beef and rice and topped with golden melted grated cheese, sitting in a thick creamy orange-red tomato sauce, chopped green parsley sprinkled over, the cut-off pepper lids leaning against them, one stuffed pepper cut open in front on a white plate showing the filling of minced meat and rice, plain and simple."),
)
for _z in NEU['PuddingStreusel']['zutaten']:
    if _z['name'].startswith('Dinkelmehl ('): _z['name']='Dinkelmehl (Teig + Streusel)'
for _k,_r in NEU.items():
    _r.setdefault('kurz',['–','–','–'])
    if not _r['prompt'].endswith(P_END): _r['prompt']+=P_END
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar; das Buch-Rezept (fix) bleibt wie im Buch
R=list(ALLE.values())
PLURAL={'DoenerKartoffeln','LaugenBrezeln','Schokomakronen'}
NAME={'MilchschnitteBowl':'Milchschnitte-Bowl nur für dich','DoenerKartoffeln':'Döner-Kartoffeln vom Blech','PuddingStreusel':'Pudding-Streuselkuchen wie vom Bäcker',
      'Schokomakronen':'Schokomakronen aus 4 Zutaten','SpekKaeseBowl':'Spekulatius-Käsekuchen-Bowl nur für dich','LaugenBrezeln':'Laugenbrezeln aus Skyr-Teig',
      'SchokoKnusper':'Schoko-Knusperkuchen','MarmorBowl':'Marmorkuchen-Bowl nur für dich','Flammkuchen':'Flammkuchen aus Skyr-Teig',
      'Baumkuchen':'Baumkuchen in leicht','PaprikaBuch':'Gefüllte Paprika mit Hack und Reis'}
MENGE={'MilchschnitteBowl':'1 Bowl, Glasform 15 × 10 cm','DoenerKartoffeln':'4 Portionen, Backblech','PuddingStreusel':'12 Stücke, Backblech',
       'Schokomakronen':'36 Stück','SpekKaeseBowl':'1 Bowl','LaugenBrezeln':'8 Brezeln','SchokoKnusper':'16 Stücke, Form 20 × 30 cm',
       'MarmorBowl':'1 Bowl, Glasform 15 × 10 cm','Flammkuchen':'2 Flammkuchen','Baumkuchen':'18 Scheiben, Kastenform 25 cm','PaprikaBuch':'4 Portionen'}
EMO={'MilchschnitteBowl':'🥛','DoenerKartoffeln':'😋','PuddingStreusel':'🥰','Schokomakronen':'🍫','SpekKaeseBowl':'😍','LaugenBrezeln':'🥨',
     'SchokoKnusper':'🤤','MarmorBowl':'🥰','Flammkuchen':'😋','Baumkuchen':'🎄','PaprikaBuch':'🫑'}
ORDER={'MilchschnitteBowl':[0,1,2,3,4,6,5],'Flammkuchen':[1,2,3,4,6,0,5],'SchokoKnusper':[0,1,2,3,5,6,7,4],'PaprikaBuch':[0,1,2,3,4,5,7,6],'Baumkuchen':[0,1,3,4,5,7,6,2]}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    import re
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','zugesetzter zucker','zuckerfrei','#gesundbacken','höflich','xylit'): assert w not in txt.lower(), (r['key'],w)
        assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        assert 4<=len(r['tags'].split())<=5 and '#abnehmen' not in r['tags'], (r['key'],r['tags'])
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        assert r['key'] in NAME and r['key'] in MENGE and r['key'] in EMO, r['key']
        print(f"{r['key']:20s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>4}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
        if '-v' in sys.argv:
            for z in r['zutaten']: print('    ',z['menge'],z['name'])
    assert len({r['hook'] for r in R})==len(R), 'Schriftzug doppelt'
    print('ok', len(R))
