# -*- coding: utf-8 -*-
# Reels Fr 25.12.2026: Rezepte und Texte für die Probe-Reels T071 ff. (Instagram fitmitkevclips) und die drei öffentlichen Reels (07:00 Stollen, 14:00 Milchreiskuchen, 19:00 Braten-Burger).
# Alles Muse-Rohvideos (15 s, 6 Szenen). Thema: Reste vom Fest. Aufbau überall: kurze Frage oben, Stimme, Untertitel.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g).
# Regel (Kev 22.12., 08:03): lange Zeiten nicht hervorheben, in solchen Fällen die wenigen Kalorien.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'pueree':(85,2,14,2.3),'vollmilchschoko':(535,7.5,57,30),'nudeln_gekocht':(150,5.3,30,0.7),'stollen':(390,6,50,18),'milchreis':(350,7,78,0.6),'burgerbroetchen':(275,9,47,5),
            'braten':(165,28,0,6),'bratensosse':(50,1,5,3),'bauernbrot':(230,7.5,45,1.2)}.items(): NUT.setdefault(k,v)
R={}
R['PufferWaffeln']=dict(key='PufferWaffeln',titel='Kartoffelpuffer aus dem Waffeleisen',portion='pro Waffel',anzahl=8,vs=240,menge='8 Waffeln',
  zutaten=[Z('800 g','Kartoffeln','','kartoffeln',800),Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('2 Stück','Eier','','ei',st=2),Z('40 g','Zarte Haferflocken','','haferflocken',40),Z('2 TL','Öl','','oel',9),Z('200 g','Apfelmus','','apfelmus',200)],
  ex=['1 TL Salz, etwas Muskat'],exnut=[],
  intro='Kartoffelpuffer wie vom Weihnachtsmarkt, nur ohne Fettbad und ohne Spritzer auf dem Herd: Das Waffeleisen macht sie von beiden Seiten gleichzeitig knusprig, und du musst nichts wenden. {k} kcal und {p} g Eiweiß pro Waffel mit Apfelmus statt 240 für einen Kartoffelpuffer aus der Pfanne!',
  schritte=['Kartoffeln und Zwiebel fein reiben, in ein sauberes Tuch geben und kräftig ausdrücken. Je trockener, desto knuspriger.',
            'Mit Eiern, Haferflocken, Salz und Muskat verrühren und 5 Minuten quellen lassen.',
            'Das Waffeleisen gut vorheizen und dünn mit Öl einpinseln. Je einen großen Löffel Teig hineingeben, den Deckel zudrücken und 8 Minuten goldbraun backen.',
            'Heiß mit einem Klecks Apfelmus servieren.'],
  hook='Kartoffelpuffer aus dem Waffeleisen 😍',frage='Kartoffelpuffer: mit Apfelmus oder herzhaft?',igtags='#kartoffelpuffer #reibekuchen #waffeleisen #apfelmus #fitmitkev',
  sprecher='Kartoffelpuffer ohne Fettspritzer. Kartoffeln reiben, Ei und Haferflocken dazu, ab ins Waffeleisen. Außen knusprig, innen weich, dazu Apfelmus. Eine Waffel hat nur {k} Kalorien.')
R['PuereeTaler']=dict(key='PuereeTaler',titel='Püree-Taler mit Käsekern',portion='pro Taler',anzahl=8,vs=220,menge='8 Taler',
  zutaten=[Z('500 g','Kartoffelpüree vom Vortag','','pueree',500),Z('1 Stück','Ei','','ei',st=1),Z('60 g','Dinkelmehl','','dinkelmehl',60),Z('100 g','Mozzarella light','','mozzarella',100),Z('2 TL','Öl','','oel',9)],
  ex=['½ Bund Schnittlauch','Salz, Pfeffer, etwas Muskat'],exnut=[],
  intro='Kartoffelpüree bleibt fast immer übrig, und aufgewärmt will es keiner mehr. So wird es zum neuen Lieblingsessen: Ei und Mehl unterkneten, in jeden Taler ein Stück Mozzarella stecken und in der Pfanne knusprig braten. Beim Aufbrechen zieht der Käse Fäden: {k} kcal und {p} g Eiweiß pro Taler statt 220 aus der Fritteuse!',
  schritte=['Das kalte Püree mit Ei, Mehl, der Hälfte vom Schnittlauch, Salz, Pfeffer und Muskat zu einem weichen Teig verrühren. Ist er zu feucht, noch einen Löffel Mehl dazugeben.',
            'Den Mozzarella in 8 Würfel schneiden und trocken tupfen. Mit bemehlten Händen 8 Taler formen und in jeden einen Würfel einschließen.',
            'Das Öl in einer beschichteten Pfanne erhitzen und die Taler bei mittlerer Hitze von jeder Seite 4 Minuten goldbraun braten.',
            'Mit dem restlichen Schnittlauch bestreuen und heiß servieren.'],
  hook='Püree übrig? Mach Taler mit Käsekern daraus 🧀',frage='Was macht ihr mit übrigem Püree?',igtags='#kartoffelpüree #resteessen #mozzarella #käsefäden #fitmitkev',
  sprecher='Püree übrig? Ei und Mehl dazu, Mozzarella in die Mitte, ab in die Pfanne. Außen knusprig, innen zieht der Käse Fäden. Ein Taler hat nur {k} Kalorien.')
R['WeihnachtsmannKuchen']=dict(key='WeihnachtsmannKuchen',titel='Schokokuchen aus 2 Zutaten',portion='pro Stück',anzahl=8,vs=400,menge='8 Stücke, Springform 18 cm',
  zutaten=[Z('250 g','Schoko-Weihnachtsmänner (Vollmilch)','','vollmilchschoko',250),Z('4 Stück','Eier','','ei',st=4)],
  ex=['etwas Puderzucker oder Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Nach Weihnachten steht überall noch ein Schoko-Weihnachtsmann herum. Aus ihm und vier Eiern wird ein Kuchen, der so locker ist wie eine Wolke: kein Mehl, keine Butter, nur zwei Zutaten. {k} kcal und {p} g Eiweiß pro Stück statt 400 für ein Stück klassischen Schokokuchen!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und eine kleine Springform (18 cm) mit Backpapier auslegen, auch am Rand.',
            'Die Schokolade zerbrechen, über dem Wasserbad schmelzen und 5 Minuten abkühlen lassen. Die Eier trennen und das Eigelb unter die Schokolade rühren.',
            'Das Eiweiß steif schlagen. Erst ein Drittel kräftig unter die Schokolade rühren, dann den Rest vorsichtig unterheben.',
            'In die Form füllen und 35 Minuten backen. In der Form auskühlen lassen, dabei sinkt er etwas ein, das ist normal. Bestäuben und in 8 Stücke schneiden.'],
  hook='Schoko-Weihnachtsmann übrig? Back Kuchen daraus 🎅',frage='Wer isst bei euch den Schoko-Weihnachtsmann: sofort oder an Ostern?',igtags='#schokokuchen #2zutaten #weihnachtsmann #resteverwertung #fitmitkev',
  sprecher='Weihnachtsmann übrig? Daraus wird ein Kuchen aus nur zwei Zutaten. Schokolade schmelzen, Eier trennen, Eischnee unterheben und ab in den Ofen. Ein Stück hat nur {k} Kalorien.')
R['NudelPizza']=dict(key='NudelPizza',titel='Spaghetti-Pizza aus der Pfanne',portion='pro Stück',anzahl=4,vs=560,menge='4 Stücke, Pfanne 28 cm',
  zutaten=[Z('400 g','Gekochte Spaghetti vom Vortag','','nudeln_gekocht',400),Z('2 Stück','Eier','','ei',st=2),Z('120 g','Reibekäse light','','reibekaese',120),Z('150 g','Passierte Tomaten','','tomaten',150),Z('80 g','Kochschinken','','kochschinken',80),Z('2 TL','Öl','','oel',9)],
  ex=['1 TL Oregano','Salz, Pfeffer'],exnut=[],
  intro='Nudeln von gestern und Lust auf Pizza? Dann mach beides auf einmal: Spaghetti mit Ei und Käse mischen und in der Pfanne zu einem knusprigen Boden braten, oben drauf Tomate, Schinken und noch mehr Käse. Ganz ohne Teig: {k} kcal und {p} g Eiweiß pro Stück statt 560 für die gleiche Menge Pizza vom Lieferdienst!',
  schritte=['Die Spaghetti mit den Eiern, 50 g Käse, Salz und Pfeffer mischen.',
            'Das Öl in einer beschichteten Pfanne (28 cm) erhitzen, die Nudeln hineingeben, flach drücken und bei mittlerer Hitze 6 Minuten braten. Mit Hilfe eines Tellers wenden.',
            'Die passierten Tomaten mit Oregano, Salz und Pfeffer würzen und darauf verstreichen. Mit Schinken in Streifen und 70 g Käse belegen.',
            'Den Deckel auflegen und 5 Minuten bei kleiner Hitze weiterbraten, bis der Käse geschmolzen und der Boden knusprig ist. In 4 Stücke schneiden.'],
  hook='Nudeln übrig? Mach Pizza daraus 🍕',frage='Nudeln vom Vortag: aufwärmen, braten oder als Pizza?',igtags='#nudelpizza #spaghetti #resteessen #pfannengericht #fitmitkev',
  sprecher='Nudeln übrig? Mach Pizza draus. Spaghetti mit Ei und Käse mischen, ab in die Pfanne und knusprig braten. Tomatensoße, Schinken, Käse drauf. Ein Stück hat nur {k} Kalorien.')
R['FondueBrot']=dict(key='FondueBrot',titel='Käsefondue im Brot',portion='pro Portion',anzahl=6,vs=900,menge='6 Portionen, 1 rundes Brot',
  zutaten=[Z('500 g','Rundes Bauernbrot','','bauernbrot',500),Z('150 g','Frischkäse light','','frischkaese',150),Z('150 g','Reibekäse light','','reibekaese',150),Z('100 ml','Milch (1,5 %)','','milch',100),Z('1 EL','Speisestärke','','speisestaerke',8)],
  ex=['1 Zehe Knoblauch','½ Bund Schnittlauch','Salz, Pfeffer, etwas Muskat'],exnut=[],
  intro='Fondue ohne Topf, ohne Rechaud und ohne langes Schrubben danach: Der Käse schmilzt direkt im Brot, und die Schüssel wird am Ende einfach mitgegessen. In die Mitte vom Tisch stellen, und alle tunken: {k} kcal und {p} g Eiweiß pro Portion statt 900 für klassisches Käsefondue mit Brot!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Vom Brot einen Deckel abschneiden und das Innere herausholen, dabei einen Rand von 2 cm stehen lassen. Das Innere in Würfel schneiden.',
            'Frischkäse, 100 g Reibekäse, Milch, Stärke, gepressten Knoblauch, Salz, Pfeffer und Muskat verrühren und in das Brot füllen. Den restlichen Käse darüberstreuen.',
            'Das Brot auf ein Blech mit Backpapier setzen und die Brotwürfel rundherum verteilen. 25 Minuten backen, bis der Käse blubbert. Die Würfel nach 10 Minuten herausnehmen, wenn sie knusprig sind.',
            'Mit Schnittlauch bestreuen, die Brotwürfel eintunken und zum Schluss das Brot aufessen.'],
  hook='Käsefondue ohne Topf, direkt im Brot 🧀',frage='Fondue: lieber mit Käse oder mit Brühe?',igtags='#käsefondue #fondue #silvester #partysnack #fitmitkev',
  sprecher='Käsefondue ohne Topf. Brot aushöhlen, Frischkäse, Käse und Milch verrühren, hinein damit und ab in den Ofen. Brotwürfel eintunken, fertig. Eine Portion hat nur {k} Kalorien.')
# ---------------- öffentliche Reels ----------------
R['StollenRitter']=dict(key='StollenRitter',titel='Arme Ritter aus Stollen mit Vanillesoße',portion='pro Scheibe',anzahl=4,vs=520,menge='4 Scheiben',
  zutaten=[Z('4 Scheiben','Christstollen (à 45 g)','','stollen',180),Z('3 Stück','Eier','','ei',st=3),Z('400 ml','Milch (1,5 %)','','milch',400),Z('10 g','Butter','','butter',10),Z('15 g','Vanillepudding-Pulver','','puddingpulver',15),Z('15 g','Erythrit','','erythrit',15),Z('1 TL','Zimt','','zimt',2)],
  ex=[],exnut=[],
  intro='Der Stollen ist noch halb da, wird aber langsam trocken? Dann ab in die Pfanne damit: In Eiermilch getunkt und in etwas Butter gebraten wird er innen wieder weich und außen knusprig. Dazu eine warme Vanillesoße, die in fünf Minuten fertig ist: {k} kcal und {p} g Eiweiß pro Scheibe mit Soße statt 520 für Arme Ritter mit Zucker und Sahnesoße!',
  schritte=['Für die Soße das Puddingpulver mit 50 ml Milch und dem Erythrit glatt rühren. 200 ml Milch aufkochen, das Pulver einrühren, einmal aufkochen und warm halten.',
            'Eier, 150 ml Milch und Zimt in einem tiefen Teller verquirlen. Die Stollenscheiben darin von jeder Seite 1 Minute einweichen.',
            'Die Butter in einer beschichteten Pfanne schmelzen und die Scheiben bei mittlerer Hitze von jeder Seite 3 Minuten goldbraun braten.',
            'Heiß mit der Vanillesoße servieren.'],
  hook='Stollen übrig? Ab in die Pfanne damit 😍',frage='Stollen: mit Rosinen oder lieber ohne?',igtags='#stollen #armeritter #resteverwertung #weihnachten #fitmitkev',
  sprecher='Stollen übrig? Ab in die Pfanne. Scheiben in Eiermilch tunken, goldbraun braten, warme Vanillesoße darüber. Innen weich, außen knusprig. Eine Scheibe hat nur {k} Kalorien.')
R['MilchreisKuchen']=dict(key='MilchreisKuchen',titel='Milchreiskuchen mit Zimt',portion='pro Stück',anzahl=12,vs=320,menge='12 Stücke, Springform 24 cm',
  zutaten=[Z('250 g','Milchreis','','milchreis',250),Z('1 l','Milch (1,5 %)','','milch',1030),Z('500 g','Skyr','','skyr',500),Z('3 Stück','Eier','','ei',st=3),Z('100 g','Erythrit','','erythrit',100),Z('2 TL','Zimt','','zimt',4)],
  ex=['1 Päckchen Vanillezucker oder 1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Milchreis kennst du aus dem tiefen Teller. Als Kuchen kannst du ihn sogar in Stücke schneiden: innen cremig, oben goldbraun und mit ganz viel Zimt. Ohne Boden und ohne Sahne, warm und kalt richtig gut: {k} kcal und {p} g Eiweiß pro Stück statt 320 für Milchreiskuchen mit Mürbeteig und Sahne!',
  schritte=['Milch, Salz und Vanille aufkochen, den Milchreis einrühren und bei kleiner Hitze 30 Minuten quellen lassen, dabei öfter umrühren. 20 Minuten abkühlen lassen.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (24 cm) mit Backpapier auslegen.',
            'Skyr, Eier und 90 g Erythrit glatt rühren, den Milchreis unterheben und in die Form füllen.',
            '45 Minuten goldbraun backen und in der Form auskühlen lassen, dann wird er schnittfest. Zimt mit 10 g Erythrit mischen, darüberstreuen und in 12 Stücke schneiden.'],
  hook='Milchreis als Kuchen? Ja, das geht 😍',frage='Milchreis: mit Zimt oder mit Kirschen?',igtags='#milchreis #milchreiskuchen #zimt #kindheit #fitmitkev',
  sprecher='Milchreis als Kuchen? Ja, das geht. Milchreis kochen, mit Skyr und Eiern verrühren, ab in die Form. Goldbraun backen, Zimt drüber. Ein Stück hat nur {k} Kalorien.')
R['BratenBurger']=dict(key='BratenBurger',titel='Braten-Burger mit Rotkohl',portion='pro Burger',anzahl=4,vs=750,menge='4 Burger',
  zutaten=[Z('4 Stück','Burgerbrötchen (à 70 g)','','burgerbroetchen',280),Z('400 g','Braten vom Vortag (mager)','','braten',400),Z('240 g','Rotkohl (gekocht)','','rotkohl',240),Z('160 g','Skyr','','skyr',160),Z('40 g','Senf','','senf',40),Z('120 ml','Bratensoße','','bratensosse',120)],
  ex=['1 TL Honig','Salz, Pfeffer'],exnut=[[21,0,5,0]],
  intro='Vom Festessen sind Braten und Rotkohl übrig? Im Brötchen schmecken beide fast noch besser als gestern: Das Fleisch wird mit zwei Gabeln zerzupft und in der Soße heiß gemacht, dazu kommen Rotkohl und eine Senfsoße aus Skyr. {k} kcal und {p} g Eiweiß pro Burger statt 750 aus dem Restaurant!',
  schritte=['Den Braten mit zwei Gabeln in feine Streifen zupfen und in der Bratensoße in einer Pfanne richtig heiß werden lassen, mindestens 70 °C.',
            'Skyr, Senf und Honig zu einer Soße verrühren und mit Salz und Pfeffer abschmecken. Den Rotkohl erwärmen.',
            'Die Burgerbrötchen aufschneiden und die Schnittflächen ohne Fett in der Pfanne anrösten.',
            'Rotkohl und Fleisch auf die unteren Hälften geben, die Senfsoße darüberlaufen lassen und den Deckel aufsetzen.'],
  hook='Braten übrig? Ab ins Brötchen damit 🍔',frage='Braten am nächsten Tag: aufwärmen oder Burger?',igtags='#burger #braten #resteessen #rotkohl #fitmitkev',
  sprecher='Braten übrig? Ab ins Brötchen. Fleisch zupfen, in der Soße erhitzen und auf den Rotkohl legen. Senfsoße mit Skyr drüber, Deckel drauf. Ein Burger hat nur {k} Kalorien.')
SOLL={'PufferWaffeln':140,'PuereeTaler':120,'WeihnachtsmannKuchen':210,'NudelPizza':325,'FondueBrot':305,'StollenRitter':320,'MilchreisKuchen':160,'BratenBurger':440}
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']; assert abs(k-SOLL[key])<=10,(key,k,SOLL[key])
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and len(sp.split())<=31, key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte'])); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor'): assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig))
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2512_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
