# -*- coding: utf-8 -*-
# G126 – Mi 16.12.2026, Hauptseite: 20 Bildbeiträge im Raster 06:00–22:45 (19 Boards + MW23), erstmals mit Instagram-Logo + „Fitmitkev“ mittig unter dem Vorher-Nachher-Foto (Kev 14.12.).
# 16 Wiederholer (letzter Lauf ≤ 2.12., neues Foto), TEST 11:10 Spaghettieis-Kuchen (neu), USA-TEST 13:20 Lebkuchen-Käsekuchen-Schnitten (Gingerbread Cheesecake Bars, neu),
# Buch 19:45 Butter Chicken mit Reis (Wohlfühlküche S. 35, wortgleich).
import sys, os, importlib.util
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G126'
def _rep(mod,key,hook=None,prompt=None,**kw):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    if hook: r['hook']=hook
    r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n'): r.pop(x,None)
    return r
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BLECH=" seen from above at a 45 degree angle, the whole baking tray fully visible with empty table space left and right of it, "
NEU=dict(
 LebkuchenBowl=_rep('g108','LebkuchenBowl'),
 BienenstichBowl=_rep('g87','BienenstichBowl'),
 SchwarzwaelderBowl=_rep('g109','SchwarzwaelderBowl'),
 GyrosLasagne=_rep('g94','GyrosLasagne'),
 Lahmacun=_rep('g93','Lahmacun'),
 CordonBleuAuflauf=_rep('g87','CordonBleuAuflauf'),
 WeihnachtsMarmor=_rep('g108','WeihnachtsMarmor'),
 LinzerTorte=_rep('g109','LinzerTorte'),
 Nusskuchen=_rep('g109','Nusskuchen'),
 Apfeltaschen=_rep('g88','Apfeltaschen'),
 Kirschmichel=_rep('g109','Kirschmichel'),
 SchwarzWeiss=_rep('g109','SchwarzWeiss'),
 Marzipankartoffeln=_rep('g109','Marzipankartoffeln'),
 Dominosteine=_rep('g92','Dominosteine'),
 Butterstollen=_rep('g92','Butterstollen'),
 KokosSchneebaelle=_rep('g108','KokosSchneebaelle'),
 # ---------------- NEU ----------------
 Spaghettieis=dict(key='Spaghettieis', suess=True, hook='Wie in der Eisdiele:', titel=['SPAGHETTIEIS-','KUCHEN'], portion='pro Stück', anzahl=20, vs=320,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('140 g','Erythrit','erythrit','erythrit',140), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200),
           Z('100 ml','Milch (1,5 %)','milch','milch',100), Z('500 g','Skyr','skyr','skyr',500), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('300 g','Erdbeeren (TK)','erdbeeren','erdbeeren',300), Z('20 g','Kokosraspel','kokosraspel','kokosraspel',20)],
  ex=['1 Päckchen Backpulver, 1 TL Vanilleextrakt'], exnut=[],
  intro='Spaghettieis als Kuchen vom Blech: ein heller, lockerer Boden, darauf eine kalte Vanille-Creme aus Skyr und Frischkäse, die wie Eis-Spaghetti aufgespritzt wird, dazu rote Erdbeersoße und weiße Kokosraspel als „Parmesan“. Schmeckt wie früher in der Eisdiele: {k} kcal und {p} g Eiweiß pro Stück statt 320 für ein Stück Spaghettieis-Torte mit Sahne!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Die Eier mit 100 g Erythrit 4 Minuten schaumig schlagen, Milch unterrühren, Mehl und Backpulver unterheben. Auf dem Blech verstreichen, 15 Minuten backen und ganz auskühlen lassen.',
            'Skyr, Frischkäse, 30 g Erythrit und Vanille glatt rühren und mit einem Spritzbeutel mit kleiner Lochtülle (oder durch eine Spätzlepresse) als dünne „Spaghetti“ auf den Boden spritzen.',
            'Die aufgetauten Erdbeeren mit dem restlichen Erythrit pürieren, über die Creme träufeln, mit Kokosraspeln bestreuen, 2 Stunden kalt stellen und in 20 Stücke schneiden.'],
  frage='Spaghettieis: Erdbeere klassisch oder lieber mit Schoko?', tags='#spaghettieis #blechkuchen #eisdiele #backen #fitmitkev',
  prompt="A rectangular German Spaghettieis sheet cake on a baking tray"+BLECH+"a thin light golden sponge base completely covered with thin white vanilla cream strands piped like spaghetti noodles, drizzled with bright red strawberry sauce and sprinkled with fine white shredded coconut like grated parmesan, cut into neat squares, one square on a small white plate in front showing the sponge base and the cream spaghetti, a fork beside the plate, no ice cream scoops, no wafers, no whole strawberries, no glass."+P_END),
 LebkuchenKaesekuchen=dict(key='LebkuchenKaesekuchen', suess=True, hook='Der US-Trend auf Deutsch:', titel=['LEBKUCHEN-','KÄSEKUCHEN-SCHNITTEN'], portion='pro Stück', anzahl=15, vs=380,
  zutaten=[Z('10 Stück','Butterkekse','butterkekse','butterkekse',50), Z('750 g','Skyr','skyr','skyr',750), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('3 Stück','Eier','eier','ei',st=3), Z('80 g','Erythrit','erythrit','erythrit',80), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),
           Z('2 TL','Lebkuchengewürz','lebkuchengewuerz','lebkuchengewuerz',5), Z('15 g','Backkakao','backkakao','kakao',15)],
  ex=['2 EL Milch für den Boden'], exnut=[(20,0.7,1,0.3)],
  intro='In den USA backt im Dezember gefühlt jeder „Gingerbread Cheesecake Bars“. Hier die leichte Version auf Deutsch: dünner Keksboden, cremige Skyr-Käsekuchen-Masse, zur Hälfte mit Kakao und Lebkuchengewürz und marmoriert. Schmeckt nach Lebkuchen und Käsekuchen zugleich: {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück Lebkuchen-Käsekuchen vom Konditor!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) mit Backpapier auslegen. Butterkekse fein zerbröseln, mit der Milch verkneten und als dünnen Boden in die Form drücken.',
            'Skyr, Frischkäse, Eier, Erythrit und Puddingpulver glatt rühren. Ein Drittel der Masse abnehmen und mit Kakao und Lebkuchengewürz verrühren.',
            'Die helle Masse auf den Boden gießen, die dunkle in Klecksen daraufsetzen und mit einer Gabel marmorieren.',
            '40–45 Minuten backen, im Ofen bei leicht geöffneter Tür abkühlen lassen, mindestens 3 Stunden kalt stellen und in 15 Schnitten schneiden.'],
  frage='Lebkuchen im Käsekuchen: genial oder zu viel des Guten?', tags='#lebkuchen #käsekuchen #weihnachtsbäckerei #backen #fitmitkev',
  prompt="Rectangular German gingerbread cheesecake bars in a white ceramic baking dish"+FORM+"a thin golden biscuit crumb base, a creamy pale cheesecake filling with dark brown cocoa gingerbread spice swirls marbled through the top, cut into neat bars, one bar on a small white plate in front showing the thin base and the marbled creamy inside, a fork beside the plate, a light dusting of cinnamon, no gingerbread cookies, no whipped cream, no frosting."+P_END),
 ButterChickenBuch=dict(key='ButterChickenBuch', suess=False, hook='1 von 36 aus meinem Buch:', titel=['BUTTER CHICKEN','MIT REIS'], portion='pro Portion', anzahl=3, vs=720, fix=(445,48,None,None),
  zutaten=[Z('500 g','Hähnchenbrust','haehnchenbrust','haehnchen',500), Z('150 g','Skyr','skyr','skyr',150), Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400),
           Z('100 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',100), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('3 Zehen','Knoblauch','knoblauch','knoblauch',9),
           Z('2 TL','Currypulver','currypulver','curry',4), Z('100 g','Reis (roh)','reis','reis',100)],
  ex=['10 g Butter','1 TL Paprikapulver, ½ TL Kreuzkümmel, Salz, Pfeffer, etwas Ingwer'], exnut=[],
  intro='Mit einem Zehntel der Butter: Skyr und leichte Kochcreme machen die Soße cremig, die Gewürze bleiben gleich.',
  schritte=['Reis nach Packung kochen. Hähnchen würfeln, mit Curry, Paprika, Kreuzkümmel, Salz und Pfeffer mischen und in der Butter scharf anbraten, herausnehmen.',
            'Zwiebel, Knoblauch und Ingwer in derselben Pfanne anschwitzen, passierte Tomaten zugeben und 5 Minuten köcheln.',
            'Kochcreme und Skyr einrühren, Hähnchen zurück in die Soße geben und 5 Minuten ziehen lassen. Mit dem Reis servieren.'],
  frage='Butter Chicken: mit Reis oder mit Naan?', tags='#butterchicken #curry #schnellerezepte #rezeptbuch #fitmitkev',
  prompt="A white plate with creamy orange-red butter chicken curry with tender chicken pieces next to a neat mound of white basmati rice"+" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "+"a few fresh coriander leaves on top, a fork beside the plate, no naan bread, no bowls of sauce, no lime."+P_END),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
R=list(ALLE.values())
PLURAL=set()
NAME={k:v.get('name',k) for k,v in ALLE.items()}
NAME.update({'Spaghettieis':'Spaghettieis-Kuchen vom Blech','LebkuchenKaesekuchen':'Lebkuchen-Käsekuchen-Schnitten','ButterChickenBuch':'Butter Chicken mit Reis'})
EMO={}
ORDER={}
MENGE={'Spaghettieis':'20 Stücke, Backblech 30 × 40 cm','LebkuchenKaesekuchen':'15 Stücke, Auflaufform 20 × 30 cm','ButterChickenBuch':'3 Portionen'}

# --- Namen, Mengen, Emojis, Korrekturen ---
NAME.update({'LebkuchenBowl': 'Lebkuchen-Bowl nur für dich', 'BienenstichBowl': 'Bienenstich-Bowl nur für dich', 'SchwarzwaelderBowl': 'Schwarzwälder-Kirsch-Bowl nur für dich', 'GyrosLasagne': 'Gyros-Lasagne in leicht', 'Lahmacun': 'Lahmacun aus Skyr-Teig', 'CordonBleuAuflauf': 'Cordon-Bleu-Auflauf', 'WeihnachtsMarmor': 'Weihnachts-Marmorkuchen', 'LinzerTorte': 'Linzer Torte vom Blech', 'Nusskuchen': 'Nusskuchen vom Blech', 'Apfeltaschen': 'Apfeltaschen aus Skyr-Teig', 'Kirschmichel': 'Kirschmichel wie bei Oma', 'SchwarzWeiss': 'Schwarz-Weiß-Gebäck aus einem Teig', 'Marzipankartoffeln': 'Marzipankartoffeln ohne Backen', 'Dominosteine': 'Dominosteine selbst gemacht', 'Butterstollen': 'Butterstollen ohne Hefe', 'KokosSchneebaelle': 'Kokos-Schneebälle ohne Backen'})
MENGE.update({'LebkuchenBowl': '1 Bowl, Auflaufform 15 × 10 cm', 'BienenstichBowl': '1 Portion, Auflaufform 15 × 10 cm', 'SchwarzwaelderBowl': '1 Bowl, Auflaufform 15 × 10 cm', 'GyrosLasagne': '4 Portionen, Auflaufform 20 × 30 cm', 'Lahmacun': '4 Stück, Backblech', 'CordonBleuAuflauf': '4 Portionen', 'WeihnachtsMarmor': '12 Scheiben, Kastenform 25 cm', 'LinzerTorte': '20 Stücke, Blech 30 × 25 cm', 'Nusskuchen': '20 Stücke, Blech 30 × 25 cm', 'Apfeltaschen': '8 Stück, Backblech', 'Kirschmichel': '4 Portionen, Auflaufform 20 × 30 cm', 'SchwarzWeiss': '40 Stück', 'Marzipankartoffeln': '30 Stück', 'Dominosteine': '24 Stück, Blech 20 × 20 cm', 'Butterstollen': '1 Stollen, 16 Scheiben, Backblech', 'KokosSchneebaelle': '25 Stück'})
EMO.update({'LebkuchenBowl': '🤎', 'BienenstichBowl': '🐝', 'SchwarzwaelderBowl': '🍒', 'GyrosLasagne': '😋', 'Lahmacun': '🌯', 'CordonBleuAuflauf': '🧀', 'WeihnachtsMarmor': '🎄', 'LinzerTorte': '❤️', 'Nusskuchen': '🌰', 'Apfeltaschen': '🍎', 'Kirschmichel': '🍒', 'SchwarzWeiss': '🍪', 'Marzipankartoffeln': '🥔', 'Dominosteine': '🍫', 'Butterstollen': '🎄', 'KokosSchneebaelle': '❄️', 'Spaghettieis': '🍝', 'LebkuchenKaesekuchen': '🇺🇸', 'ButterChickenBuch': '🍛'})
ALLE['Apfeltaschen']['intro']=ALLE['Apfeltaschen']['intro'].replace('ohne Blätterteig und ohne Zucker','ohne Blätterteig')
ALLE['LebkuchenKaesekuchen']['schritte'][1]=ALLE['LebkuchenKaesekuchen']['schritte'][1].replace('Ein Drittel der Masse abnehmen und','Ein Drittel der Masse in eine zweite Schüssel geben und')
for _k,_r in ALLE.items():
    _r['name']=NAME[_k]
    if 'prompt' in _r: _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish').replace('small glass','small white ceramic').replace(' glass ',' white ceramic ')
ALLE['KokosSchneebaelle']['frage']='Kokos-Schneebälle: für den Plätzchenteller oder direkt zum Naschen?'
# --- neue Foto-Prompts (Schalen statt Glas; ältere Prompts ohne Bildaufbau ergänzt) ---
_BF="A small rectangular white ceramic baking dish about 15 by 10 cm with two small handles"+FORM
_PL=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
_HO=" seen from above at a 45 degree angle, the whole board fully visible with empty table space left and right of it, "
ALLE['LebkuchenBowl']['prompt']=_BF+"inside a dark brown spiced gingerbread oat cake covered with a thin glossy dark chocolate layer, decorated with a few blanched almond halves, one spoonful scooped out showing the soft spiced crumb, a plain metal teaspoon beside the dish, no glass, no gingerbread cookies, no cream."+P_END
ALLE['BienenstichBowl']['prompt']=_BF+"inside a golden cake base, a thick pale yellow vanilla pudding cream layer and a crunchy caramelized honey almond flake topping, one spoonful scooped out showing the cake and cream layers, a plain metal teaspoon beside the dish, no glass, no whipped cream, no fruit."+P_END
ALLE['SchwarzwaelderBowl']['prompt']=_BF+"inside a dark chocolate cake base, a layer of dark red sour cherries, a white skyr cream layer and fine dark chocolate shavings on top with three dark red cherries, one spoonful scooped out showing chocolate cake, cherries and white cream, a plain metal teaspoon beside the dish, no glass, no whipped cream piping, no cocktail cherries."+P_END
ALLE['GyrosLasagne']['prompt']=ALLE['GyrosLasagne']['prompt'].replace('A rectangular white ceramic baking dish with a lasagne','A rectangular white ceramic baking dish'+FORM+'with a lasagne')+P_END
ALLE['Lahmacun']['prompt']=ALLE['Lahmacun']['prompt'].replace('lying flat on a wooden board,','lying flat on a light wooden board'+_HO)+P_END
ALLE['CordonBleuAuflauf']['prompt']=ALLE['CordonBleuAuflauf']['prompt'].replace('A white ceramic rectangular baking dish with','A white ceramic rectangular baking dish'+FORM+'with')+P_END
ALLE['Apfeltaschen']['prompt']=ALLE['Apfeltaschen']['prompt'].replace('on a light wooden board,','on a light wooden board'+_HO)+P_END
ALLE['Dominosteine']['prompt']=ALLE['Dominosteine']['prompt'].replace('on a white plate,','on a white plate'+_PL)+P_END
ALLE['Butterstollen']['prompt']=ALLE['Butterstollen']['prompt'].replace('on a wooden board,','on a light wooden board'+_HO)+P_END

# ordnen.py 15.12. (Pfeil-/Spalten-Warnungen beseitigt)
import json as _json, os as _os
ORDER.update(_json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'order_best.json'))))

# Hashtags 4–5 je Beitrag (15.12.; Apfeltaschen ohne #zuckerfrei)
for _k,_t in dict(LebkuchenBowl='#lebkuchen #bowl #nurfürdich #fitmitkev', BienenstichBowl='#bienenstich #bowl #nurfürdich #fitmitkev',
    SchwarzwaelderBowl='#schwarzwälderkirschtorte #bowl #nurfürdich #fitmitkev', GyrosLasagne='#lasagne #gyros #auflauf #fitmitkev',
    CordonBleuAuflauf='#cordonbleu #auflauf #familienessen #fitmitkev', Apfeltaschen='#apfeltaschen #apfel #backen #fitmitkev',
    Dominosteine='#dominosteine #weihnachtsbäckerei #selbstgemacht #fitmitkev', Butterstollen='#stollen #butterstollen #weihnachtsbäckerei #fitmitkev').items():
    ALLE[_k]['tags']=_t
ALLE['BienenstichBowl']['intro']=ALLE['BienenstichBowl']['intro'].replace('Ohne Zucker, ohne Sahne:','Mit Skyr statt Sahne:')
ALLE['LebkuchenKaesekuchen']['intro']=ALLE['LebkuchenKaesekuchen']['intro'].replace('In den USA backt im Dezember gefühlt jeder „Gingerbread Cheesecake Bars“. Hier die leichte Version auf Deutsch:','Lebkuchen trifft Käsekuchen:')
