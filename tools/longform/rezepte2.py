# -*- coding: utf-8 -*-
# Januar-Plan (Auftrag Kev 17.12.2026, 18:06): holt die Rezepte für Video 11–20 wortgleich aus den Datenmodulen
# (Süße nach Wahl, vier Nährwerte) und aus dem Archiv (veröffentlichte kcal/Eiweiß; Kohlenhydrate/Fett nachgerechnet, siehe rechnen2.py).
# Aufruf aus einem Arbeitsordner außerhalb des Repos, mit allen tools/g*, tools/r5 und tools/longform im PYTHONPATH:  python3 <repo>/tools/longform/rezepte2.py
import importlib, io, contextlib, copy, json, sys, subprocess, os
HIER=os.path.dirname(os.path.abspath(__file__))
import suesse
import rechnen2 as RE
# key → (Quelle, Anzeigename, Menge)
W={ # Video 11
   'Haferbrot':('G51Haferbrot','Haferbrot ohne Mehl und Hefe','16 Scheiben, Kastenform 25 cm'),
   'Eiweissbroetchen':('g113_data:Eiweissbroetchen','Eiweißbrötchen aus körnigem Frischkäse','8 Brötchen'),
   'HaferSkyrBroetchen':('G78HaferQuarkBroetchen','Hafer-Skyr-Brötchen mit 4 Zutaten','8 Brötchen'),
   # Video 12
   'Bauerntopf':('g105_data:Bauerntopf','Bauerntopf mit Hack','4 Portionen, 1 großer Topf'),
   'Curry':('g92_data:Curry','Hähnchen-Curry mit Reis','4 Portionen, 1 große Pfanne'),
   'HaehnchenBrokkoli':('g104_data:HaehnchenBrokkoliAuflauf','Hähnchen-Brokkoli-Auflauf','4 Portionen, Auflaufform ca. 30 × 20 cm'),
   # Video 13
   'Huehnersuppe':('g105_data:Huehnersuppe','Hühnersuppe mit Nudeln','4 Teller'),
   'Kartoffelsuppe':('g106_data:Kartoffelsuppe','Kartoffelsuppe mit Würstchen','4 Teller'),
   'Gulaschsuppe':('G40Gulaschsuppe','Omas Gulaschsuppe','6 Portionen'),
   # Video 14
   'Lachs':('G79AirfryerLachs','Honig-Senf-Lachs aus dem Airfryer','4 Portionen'),
   'Tandoori':('G64Tandoori','Tandoori Chicken aus dem Airfryer mit Gurken-Raita','4 Portionen'),
   'CordonBleu':('G47CordonBleu','Hähnchen-Cordon-bleu aus dem Airfryer','4 Portionen'),
   # Video 15
   'Carbonara':('g105_data:Carbonara','Spaghetti Carbonara','4 Portionen'),
   'Bolognese':('g107_data:Bolognese','Spaghetti Bolognese','4 Portionen'),
   'OnePot':('g92_data:KaeseNudeln','Schinken-Käse-Nudeln aus einem Topf','4 Portionen, 1 großer Topf'),
   # Video 16
   'Frikadellen':('g124_data:Frikadellen','Frikadellen aus dem Ofen mit Rahmsoße','4 Portionen, 8 Frikadellen'),
   'KartoffelHack':('g107_data:KartoffelHackAuflauf','Kartoffel-Hack-Auflauf','4 Portionen, Auflaufform 20 × 30 cm'),
   'ZimtBowl':('g123_data:ZimtBowl','Zimtschnecken-Bowl nur für dich','1 Portion, kleine Auflaufform 15 × 10 cm'),
   # Video 17
   'KalterHund':('g93_data:KalterHund','Kalter Hund mit Skyr','14 Scheiben, Kastenform 25 cm'),
   'KalterHundKirsch':('r5_data:KalterHundKirsch','Kalter Hund mit Kirschen','14 Scheiben, Kastenform 25 cm'),
   'KalterHundNougat':('g116_data:KalterHundNougat','Kalter Hund mit Nougat','14 Scheiben, Kastenform 25 cm'),
   # Video 18
   'PizzaWrap':('g100_data:PizzaWrap','Pizza-Wrap ohne Mehl','2 Wraps'),
   'Pancakes':('g97_data:KFPancakes','Fluffige Pancakes aus körnigem Frischkäse','2 Portionen, 8 kleine Pancakes'),
   'SchokoEis':('gesn_data:SchokoEisESN','Schoko-Eis aus Hüttenkäse','4 Portionen'),
   # Video 19
   'MarmorBowl':('g118_data:MarmorBowl','Marmorkuchen nur für dich','1 Portion, kleine Auflaufform 15 × 10 cm'),
   'BrownieBowl':('g121_data:BrownieBowl','Brownie nur für dich','1 Portion, kleine Auflaufform 15 × 10 cm'),
   'ZitronenBowl':('g110_data:ZitronenBowl','Zitronenkuchen nur für dich','1 Portion, kleine Auflaufform 15 × 10 cm'),
   # Video 20
   'Germknoedel':('g104_data:Germknoedel','Germknödel mit Vanillesoße','4 Knödel'),
   'Kaiserschmarrn':('g125_data:Kaiserschmarrn','Kaiserschmarrn aus dem Ofen','3 Portionen, Auflaufform 20 × 30 cm'),
   'Milchreis':('g115_data:Milchreis','Milchreis mit Zimt wie bei Oma','3 Portionen'),
   # weitere Suppe als Ausweich-Rezept
   'Linsensuppe':('g107_data:Linsensuppe','Linsensuppe mit Würstchen','4 Teller')}
RE.N['lachs_tab']=(208,20,0,13.5)   # üblicher Tabellenwert für Zuchtlachs (roh), steht nicht in der Projekt-Tabelle
NACH={'Haferbrot':(RE.s(('haferflocken',300),('skyr',300),('ei','x3'),('kuerbiskerne',50),('leinsamen',30)),16),
      'HaferSkyrBroetchen':(RE.s(('haferflocken',250),('skyr',300),('ei','x2')),8),
      'Gulaschsuppe':(RE.s(('rind',600),('zwiebel','x3'),('paprika_st','x2'),('kartoffeln',400),('tomatenmark',30),('oel',5)),6),
      'Lachs':(RE.s(('lachs_tab',500),('honig',20),('senf',30),('brokkoli',400)),4),
      'Tandoori':(RE.s(('haehnchenkeule',780),('skyr',400),('gurke',200)),4),
      'CordonBleu':(RE.s(('haehnchen',600),('putenschinken',80),('kaesescheiben',80),('ei','x1'),('cornflakes',60),('oel',10)),4)}
ARCH={x['key']:x for x in json.load(open(os.path.join(RE.TOOLS,'..','archiv','rezepte.json'),encoding='utf-8'))}
def hole():
    out={}
    for key,(spec,name,menge) in W.items():
        if ':' in spec:
            # Jedes Modul-Rezept in einem frischen Prozess rechnen (einzeln.py): Werden mehrere Module in einem Prozess geladen,
            # verändern spätere Module die gemeinsame Nährwert-Tabelle, und ältere Rezepte weichen von den veröffentlichten Werten ab
            # (17.12.: Kalter Hund, Schoko-Eis, Germknödel). Zucker-Eintrag für die Zuckerzeile: 400 kcal / 100 g Kohlenhydrate (wie in g128).
            mod,rk=spec.split(':')
            o=subprocess.run([sys.executable,os.path.join(HIER,'einzeln.py'),mod,rk,'400,0,100,0'],capture_output=True,text=True)
            assert o.returncode==0,(key,o.stderr[-500:])
            e=json.loads(o.stdout); assert not e['fix'] and not e['zucker'].startswith('FEHLER'),(key,e['zucker'])
            assert [e['k'],e['p'],e['c'],e['f']]==e['vor_wahl'],(key,e['vor_wahl'])     # Süße nach Wahl ändert die Nährwerte nicht
            out[key]=dict(quelle=spec,name=name,menge=menge,portion=e['portion'],k=e['k'],p=e['p'],c=e['c'],f=e['f'],zutaten=e['zutaten'],schritte=e['schritte'],zucker=e['zucker'],anzahl=e['anzahl'],vs=e['vs'],nachgerechnet=False)
        else:
            r=ARCH[spec]; t,teiler=NACH[key]; kk,pp,cc,ff=[v/teiler for v in t]
            assert abs(RE.r5(kk)-r['kcal'])<=10 and abs(round(pp)-r['protein'])<=1,(key,kk,pp,r['kcal'],r['protein'])
            assert teiler==r['anzahl'],(key,teiler,r['anzahl'])
            zut=[f"{z['menge']} {z['zutat']}" for z in r['zutaten']]+list(r.get('extra') or [])
            out[key]=dict(quelle='archiv:'+spec,name=name,menge=menge,portion='pro '+r['portion'],k=r['kcal'],p=r['protein'],c=round(cc),f=round(ff),zutaten=zut,schritte=list(r['zubereitung']),zucker='',anzahl=r['anzahl'],vs=r.get('vergleich_kcal'),
                          nachgerechnet=True,rechnung=dict(kcal=round(kk,1),eiweiss=round(pp,1),kh=round(cc,1),fett=round(ff,1)),titel_archiv=r['titel'])
    return out
if __name__=='__main__':
    o=hole(); json.dump(o,open('rezepte2.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)   # ins aktuelle Verzeichnis (Arbeitsordner, nicht ins Repo)
    for k,v in o.items():
        print(f"{k:19s} {v['name'][:42]:42s} | {v['portion']:22s} | {v['k']:3d} {v['p']:2d} {v['c']:2d} {v['f']:2d} | anz {v['anzahl']} | {'NACHGER. '+str(v['rechnung']) if v['nachgerechnet'] else v['zucker'][:95]}")
