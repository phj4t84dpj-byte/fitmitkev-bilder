# -*- coding: utf-8 -*-
# Reels Sa 26.12.2026 (2. Feiertag, Thema Reste): Rezepte und Texte der zwei neuen öffentlichen Reels und der fünf neuen Probe-Reel-Gerichte (T091 ff.).
#   14:00 Kartoffelsalat-Auflauf mit Würstchen (Ofen-Anfang, Test 5 von 5) · 19:00 Plätzchen-Crumble mit heißen Beeren
# Beide aus EINEM Muse-Rohvideo (15 s). Aufbau: kurze Frage oben, Stimme, Untertitel. Das 07:00-Reel (Zimtschnecken) ist der Gewinner der Probe-Reels vom 22.12.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g).
# Kartoffelsalat ohne Mayo: aus dem eigenen Rezept gerechnet (1 kg Kartoffeln, 250 g Skyr, Zwiebel, Gurken, Senf, 100 ml Brühe = rund 1.590 g, 985 kcal, 50 g Eiweiß → 62 kcal je 100 g).
#   Der Salat vom Vortag kann gehaltvoller sein (Öl, etwas Mayo): gerechnet wird mit 85 kcal, und im Text steht „ohne Mayo“.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'kartoffelsalat':(85,3,14,1.8),'plaetzchen':(480,6,60,24),'beeren':(45,1,8,0.5),'gefl_wiener':(190,13,1,15),'klossteig':(110,2,24,0.3)}.items(): NUT.setdefault(k,v)
R={}
R['KartoffelsalatAuflauf']=dict(key='KartoffelsalatAuflauf',titel='Kartoffelsalat-Auflauf mit Würstchen',portion='pro Portion',anzahl=4,vs=780,menge='4 Portionen, Auflaufform 20 × 30 cm',
  zutaten=[Z('800 g','Übriger Kartoffelsalat (ohne Mayo)','','kartoffelsalat',800),Z('4 Stück','Geflügelwürstchen','','gefl_wiener',200),Z('4 Stück','Eier','','ei',st=4),Z('150 g','Skyr','','skyr',150),Z('100 g','Reibekäse light','','reibekaese',100)],
  ex=['½ Bund Schnittlauch','1 TL Paprikapulver','Salz, Pfeffer'],exnut=[],
  intro='Von Heiligabend steht noch eine halbe Schüssel Kartoffelsalat im Kühlschrank, und die Würstchen sind auch nicht alle weg? Dann ab in die Form damit: Eier und Skyr darüber, Käse drauf, und im Ofen wird daraus ein ganz neues Essen. {k} kcal und {p} g Eiweiß pro Portion statt 780 für Kartoffelauflauf mit Sahne und Wiener!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) dünn einfetten.',
            'Den Kartoffelsalat in der Form verteilen. Die Würstchen in Scheiben schneiden und darüberstreuen.',
            'Eier, Skyr, Paprikapulver, Salz und Pfeffer verquirlen und gleichmäßig darübergießen. Mit dem Käse bestreuen.',
            '35 Minuten goldbraun backen, bis die Eiermasse fest ist und alles richtig heiß ist. Mit Schnittlauch bestreuen.'],
  schluss='Wichtig bei Resten: Nimm nur Kartoffelsalat, der durchgehend im Kühlschrank stand und höchstens 2 Tage alt ist.',
  hook='Kartoffelsalat übrig? Ab in den Ofen damit 🧀',frage='Kartoffelsalat aus dem Ofen: würdest du das probieren?',igtags='#kartoffelsalat #auflauf #resteessen #würstchen #fitmitkev',
  sprecher='Kartoffelsalat übrig? Ab in den Ofen. Würstchen in Scheiben dazu, Eier und Skyr drüber, Käse drauf. Goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['PlaetzchenCrumble']=dict(key='PlaetzchenCrumble',titel='Plätzchen-Crumble mit heißen Beeren',portion='pro Portion',anzahl=4,vs=560,menge='4 Portionen, runde Auflaufform 22 cm',
  zutaten=[Z('500 g','Beerenmischung (TK)','','beeren',500),Z('120 g','Plätzchen (übrig von Weihnachten)','','plaetzchen',120),Z('40 g','Zarte Haferflocken','','haferflocken',40),Z('15 g','Butter','','butter',15),Z('1 EL','Speisestärke','','speisestaerke',10),Z('250 g','Skyr','','skyr',250),Z('30 g','Erythrit','','erythrit',30)],
  ex=['1 TL Vanilleextrakt'],exnut=[],
  intro='Die letzten Plätzchen in der Dose sind trocken und zerbrochen, und essen mag sie keiner mehr? Als Streusel sind sie perfekt: Grob zerbröseln, mit Haferflocken mischen und auf gefrorene Beeren streuen. Im Ofen wird es oben knusprig, und unten kochen die Beeren zu einer dicken Soße ein. {k} kcal und {p} g Eiweiß pro Portion mit Vanille-Skyr statt 560 für Crumble mit Butterstreuseln und Vanilleeis!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die gefrorenen Beeren mit Speisestärke und 20 g Erythrit mischen und in eine runde Auflaufform (22 cm) geben.',
            'Die Plätzchen in einen Gefrierbeutel geben und mit dem Nudelholz grob zerbröseln. Die Butter schmelzen und mit Bröseln und Haferflocken mischen.',
            'Die Brösel auf den Beeren verteilen und 25 Minuten backen, bis es am Rand blubbert und oben goldbraun ist.',
            'Den Skyr mit Vanilleextrakt und 10 g Erythrit verrühren und zum heißen Crumble servieren.'],
  schluss='',
  hook='Plätzchen übrig? Ab auf die Beeren damit 😍',frage='Welche Plätzchen bleiben bei euch immer übrig?',igtags='#crumble #plätzchen #resteverwertung #beeren #fitmitkev',
  sprecher='Plätzchen übrig? Ab auf die Beeren. Grob zerbröseln, Haferflocken dazu, dick auf gefrorene Beeren streuen. Goldbraun backen, Vanille-Skyr drauf. Eine Portion hat nur {k} Kalorien.')
# ---------------- Probe-Reels, Gericht 1–5 (Instagram fitmitkevclips) ----------------
R['KlossteigGnocchi']=dict(key='KlossteigGnocchi',titel='Gnocchi aus Kloßteig',portion='pro Portion',anzahl=3,vs=650,menge='3 Portionen',
  zutaten=[Z('750 g','Kloßteig (Kühlregal)','','klossteig',750),Z('30 g','Dinkelmehl','','dinkelmehl',30),Z('20 g','Butter','','butter',20),Z('250 g','Kirschtomaten','','tomaten',250),Z('40 g','Parmesan','','parmesan',40)],
  ex=['ein paar Salbeiblätter','Salz, Pfeffer'],exnut=[],
  intro='Vom Kloßteig ist noch eine Packung da, aber auf Klöße hat keiner mehr Lust? Dann mach Gnocchi daraus, ganz ohne Kartoffeln zu kochen: Rolle formen, kleine Stücke schneiden und direkt in der Pfanne braten. Außen knusprig, innen weich: {k} kcal und {p} g Eiweiß pro Portion statt 650 für Gnocchi in Sahnesoße!',
  schritte=['Den Kloßteig auf einem bemehlten Brett zu fingerdicken Rollen formen und in 2 cm große Stücke schneiden. Mit einer Gabel leicht eindrücken.',
            'Die Butter mit dem Salbei in einer großen beschichteten Pfanne aufschäumen lassen und die Gnocchi nebeneinander hineingeben.',
            'Bei mittlerer Hitze 10 Minuten rundherum goldbraun braten, dabei öfter wenden.',
            'Die Tomaten halbieren und 2 Minuten mitbraten. Mit Salz und Pfeffer würzen und mit Parmesan bestreuen.'],
  schluss='',hook='Kloßteig übrig? Mach Gnocchi daraus 😍',frage='Kloßteig: für Klöße oder für Gnocchi?',igtags='#gnocchi #kloßteig #resteessen #pfannengericht #fitmitkev',
  sprecher='Kloßteig übrig? Mach Gnocchi draus. Rolle formen, kleine Stücke schneiden, in Butter goldbraun braten. Tomaten und Parmesan drüber. Eine Portion hat nur {k} Kalorien.')
R['ToastMuffins']=dict(key='ToastMuffins',titel='Toast-Muffins mit Ei und Schinken',portion='pro Stück',anzahl=6,vs=330,menge='6 Stück',
  zutaten=[Z('6 Scheiben','Toastbrot','','toast',180),Z('6 Stück','Eier (Größe M)','','ei',st=6),Z('6 Scheiben','Kochschinken (à 15 g)','','kochschinken',90),Z('50 g','Reibekäse light','','reibekaese',50),Z('1 TL','Öl','','oel',4)],
  ex=['½ Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Toast, Schinken und Ei kennst du vom Frühstück. Im Muffinblech wird daraus ein kleines Törtchen, das man aus der Hand essen kann: Der Toast wird knusprig wie eine Schale, und in der Mitte bleibt das Eigelb cremig. Für den Brunch oder fürs Buffet: {k} kcal und {p} g Eiweiß pro Stück statt 330 für ein Croissant mit Schinken und Käse!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und 6 Mulden eines Muffinblechs dünn mit Öl einpinseln.',
            'Den Toast mit dem Nudelholz platt rollen und in die Mulden drücken, am besten mit dem Boden eines Glases.',
            'In jede Mulde eine Scheibe Schinken legen und ein Ei hineinschlagen. Mit Salz, Pfeffer und Käse bestreuen.',
            '15 Minuten backen, bis das Eiweiß fest ist. Wer das Eigelb ganz durch mag, backt 4 Minuten länger. Mit Schnittlauch bestreuen.'],
  schluss='',hook='Toast übrig? Ab ins Muffinblech damit 🍳',frage='Eigelb: cremig oder ganz durch?',igtags='#toastmuffins #brunch #frühstück #fingerfood #fitmitkev',
  sprecher='Toast übrig? Ab ins Muffinblech. Platt rollen, in die Form drücken, Schinken und ein Ei hinein, Käse drauf. Goldbraun backen. Ein Stück hat nur {k} Kalorien.')
R['MozzarellaSticks']=dict(key='MozzarellaSticks',titel='Mozzarella-Sticks aus dem Ofen',portion='pro Stick',anzahl=12,vs=160,menge='12 Sticks',
  zutaten=[Z('300 g','Mozzarella light (am Stück)','','mozzarella',300),Z('2 Stück','Eier','','ei',st=2),Z('40 g','Dinkelmehl','','dinkelmehl',40),Z('80 g','Cornflakes','','cornflakes',80),Z('200 g','Passierte Tomaten','','tomaten',200),Z('1 TL','Öl','','oel',4)],
  ex=['1 TL Paprikapulver','1 TL Oregano','Salz, Pfeffer'],exnut=[],
  intro='Mozzarella-Sticks gibt es sonst nur aus der Fritteuse. Mit zerdrückten Cornflakes werden sie im Ofen genauso knusprig, und beim Auseinanderziehen zieht der Käse lange Fäden. Der Snack für den Silvesterabend: {k} kcal und {p} g Eiweiß pro Stick mit Tomatendip statt 160 aus der Fritteuse!',
  schritte=['Den Mozzarella trocken tupfen und in 12 Sticks schneiden. Die Cornflakes fein zerdrücken und mit Paprikapulver und Salz mischen.',
            'Die Sticks erst in Mehl, dann in verquirltem Ei und zum Schluss in den Cornflakes wälzen. Ei und Cornflakes wiederholen, damit kein Käse ausläuft.',
            'Mindestens 1 Stunde einfrieren. Das ist der wichtigste Schritt, sonst ist der Käse geschmolzen, bevor die Hülle knusprig ist.',
            'Mit Öl besprühen und bei 220 °C Ober-/Unterhitze 10 Minuten backen. Die passierten Tomaten mit Oregano, Salz und Pfeffer erwärmen und dazu servieren.'],
  schluss='',hook='Mozzarella-Sticks ohne Fritteuse 🧀',frage='Mozzarella-Sticks: mit Tomatendip oder Knoblauchsoße?',igtags='#mozzarellasticks #silvester #fingerfood #käsefäden #fitmitkev',
  sprecher='Mozzarella-Sticks ohne Fritteuse. Käse in Streifen schneiden, erst in Ei, dann in Cornflakes wälzen. Einfrieren und knusprig backen. Ein Stick hat nur {k} Kalorien.')
R['BananenPancakes']=dict(key='BananenPancakes',titel='Bananen-Pancakes aus 3 Zutaten',portion='pro Stück',anzahl=8,vs=180,menge='8 Stück',
  zutaten=[Z('2½ Stück','Sehr reife Bananen (½ für obendrauf)','','banane',st=2.5),Z('3 Stück','Eier','','ei',st=3),Z('50 g','Zarte Haferflocken','','haferflocken',50),Z('1 TL','Öl','','oel',4),Z('100 g','Himbeeren (TK)','','himbeeren',100),Z('2 TL','Honig','','honig',14)],
  ex=['1 Prise Zimt'],exnut=[],
  intro='Je brauner die Banane, desto besser: Dann ist sie so süß, dass der Teig sonst nichts mehr braucht. Nur Banane, Ei und Haferflocken, einmal verrühren und klein und dick ausbacken. {k} kcal und {p} g Eiweiß pro Stück mit Himbeeren und Honig statt 180 für einen Pancake mit Butter und Sirup!',
  schritte=['2 Bananen mit einer Gabel fein zerdrücken. Eier, Haferflocken und Zimt unterrühren und den Teig 5 Minuten quellen lassen.',
            'Eine beschichtete Pfanne dünn mit Öl auspinseln und bei mittlerer Hitze heiß werden lassen.',
            'Je 2 Esslöffel Teig hineingeben. Erst wenden, wenn oben kleine Blasen zu sehen sind, dann noch 1–2 Minuten backen. Kleine Pancakes lassen sich am leichtesten wenden.',
            'Mit Bananenscheiben, aufgetauten Himbeeren und Honig servieren.'],
  schluss='',hook='Bananen zu braun? Ab in die Pfanne damit 🥞',frage='Was machst du mit braunen Bananen?',igtags='#bananenpancakes #pancakes #3zutaten #frühstück #fitmitkev',
  sprecher='Bananen zu braun? Ab in die Pfanne. Zerdrücken, Eier und Haferflocken dazu, klein und dick ausbacken. Himbeeren und Honig drauf. Ein Pancake hat nur {k} Kalorien.')
R['TassenKuchen']=dict(key='TassenKuchen',titel='Schoko-Tassenkuchen mit flüssigem Kern',portion='pro Tasse',anzahl=1,vs=560,menge='1 große Tasse',
  zutaten=[Z('25 g','Dinkelmehl','','dinkelmehl',25),Z('10 g','Backkakao','','kakao',10),Z('15 g','Erythrit','','erythrit',15),Z('1 Stück','Ei','','ei',st=1),Z('50 g','Skyr','','skyr',50),Z('15 g','Zartbitterschokolade','','schokolade',15)],
  ex=['½ TL Backpulver','2 EL Milch','etwas Puderzucker oder Puder-Erythrit'],exnut=[[14,1,1.5,0.5]],
  intro='Abends um neun, und auf einmal muss es Schokokuchen sein? Dafür brauchst du keinen Ofen und keine Rührschüssel: Alles direkt in der Tasse verrühren, ein Stück Schokolade in die Mitte drücken und ab in die Mikrowelle. {k} kcal und {p} g Eiweiß für die ganze Tasse statt 560 für ein Schokoküchlein mit Butter und Sahne!',
  schritte=['Mehl, Kakao, Erythrit und Backpulver in einer großen Tasse mischen.',
            'Ei, Skyr und Milch dazugeben und mit einer Gabel glatt rühren. Die Tasse darf höchstens halb voll sein, der Kuchen geht stark auf.',
            'Die Schokolade in die Mitte drücken und mit etwas Teig bedecken.',
            'Bei 800 Watt 90 Sekunden in die Mikrowelle stellen und 1 Minute ruhen lassen. Mit Puderzucker bestäuben und warm essen.'],
  schluss='',hook='Lust auf Kuchen? Ab in die Mikrowelle 😍',frage='Tassenkuchen: mit Schokolade oder mit Zimt?',igtags='#tassenkuchen #mugcake #schokokuchen #schnellerkuchen #fitmitkev',
  sprecher='Lust auf Kuchen? Ab in die Mikrowelle. Mehl, Kakao, Ei und Skyr verrühren, Schokolade in die Mitte, 90 Sekunden warten. Die ganze Tasse hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and len(sp.split())<=31, key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor'): assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2612_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher']); print(v['fc']); print()
