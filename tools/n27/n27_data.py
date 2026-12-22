# -*- coding: utf-8 -*-
# N27 – Nischenseiten Mi 23.12.2026. Kev 4.12., 10:22: „Heißluftheld und Omas Kochtopf 1 Bild am Tag“ → Kuchenherz 2 Bilder (12:00, 20:00) + Reel 07:00,
# Heißluftheld und Omas Kochtopf je 1 Bild um 12:00.
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6, je 1 Credit), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N26 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
# Omas Kochtopf: Kartoffelsalat mit Würstchen lief am 28.11. (N3) mit Mayo, Gurke und Ei; hier die andere Variante mit warmer Brühe – für Heiligabend das meistgekochte Essen.
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-23']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt,stil='board'))

# =============================== KUCHENHERZ (Mi 23.12.) ===============================
P('KH',0,0,'KHHimmelstorte','Omas Himmelstorte mit Kirschen','Himmelstorte',['Wie bei Oma!','Luftig & knusprig!','Für die Kaffeetafel!'],
 ['125 g Butter','325 g Zucker','4 Eier','150 g Mehl','100 g Mandeln','1 Glas Kirschen','500 ml Sahne','25 g Stärke'],
 ['1 Pck. Vanillezucker, 2 TL Backpulver','3 EL Milch, 2 Pck. Sahnesteif','250 ml Kirschsaft (aus dem Glas)'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Stunde + Kühlzeit',
 'Omas Himmelstorte mit Kirschen: zwei zarte Böden mit knusprigem Mandel-Baiser, dazwischen Sauerkirschen und ganz viel Sahne. Sie sieht nach viel Arbeit aus, ist aber einfacher, als man denkt, und passt wunderbar zur Kaffeetafel an den Feiertagen.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Weiche Butter mit 125 g Zucker und Vanillezucker cremig rühren, die Eier trennen und die Eigelbe unterrühren. Mehl, Backpulver und Milch zugeben und den Teig auf zwei mit Backpapier ausgelegte Springformen verteilen (oder nacheinander backen).',
  'Eiweiß steif schlagen, 200 g Zucker einrieseln lassen und auf beide Teigböden streichen. Mit den Mandelblättchen bestreuen und 25 Minuten goldbraun backen. Einen Boden noch warm in 12 Stücke schneiden, beide auskühlen lassen.',
  'Die Kirschen abtropfen lassen. 250 ml Saft mit der Speisestärke verrühren, aufkochen, die Kirschen unterheben und auf den ganzen Boden streichen. Abkühlen lassen.',
  'Die Sahne mit Sahnesteif steif schlagen, auf die Kirschen streichen und die geschnittenen Stücke als Deckel auflegen. 2 Stunden kalt stellen.'],
 'Himmelstorte: mit Kirschen oder mit Stachelbeeren?','#himmelstorte #kirschtorte #torte #backen #omasrezepte')
P('KH',0,1,'KHMaulwurf','Omas Maulwurfkuchen mit Bananen','Maulwurfkuchen',['Kindheit pur!','Mit viel Sahne!','Immer schnell weg!'],
 ['200 g Butter','180 g Zucker','4 Eier','200 g Mehl','40 g Backkakao','3 Bananen','600 ml Sahne','100 g Schokoraspel'],
 ['1 Pck. Vanillezucker, 3 TL Backpulver','80 ml Milch, 2 EL Zitronensaft','3 Pck. Sahnesteif'],
 '1 Springform (26 cm), 12 Stücke','ca. 1 Stunde + Kühlzeit',
 'Omas Maulwurfkuchen kennt jeder noch vom Kindergeburtstag: ein ausgehöhlter Schokoboden, Bananen, ein Berg Sahne mit Schokoraspeln und obendrauf die Kuchenkrümel wie ein Maulwurfshügel. Den mögen Kinder und Großeltern gleich gern.',
 ['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) fetten. Weiche Butter, Zucker und Vanillezucker cremig rühren, die Eier einzeln unterrühren. Mehl, Kakao und Backpulver mischen und mit der Milch unterrühren. 35 Minuten backen und auskühlen lassen.',
  'Den Kuchen mit einem Löffel etwa 1 cm tief aushöhlen, dabei einen Rand von 1 cm stehen lassen. Die Krümel fein zerbröseln und aufheben.',
  'Die Bananen längs halbieren, mit Zitronensaft beträufeln und auf den Boden legen.',
  'Die Sahne mit Sahnesteif steif schlagen, die Schokoraspel unterheben und als Kuppel auf die Bananen streichen. Mit den Krümeln bestreuen und mindestens 1 Stunde kalt stellen.'],
 'Maulwurfkuchen: mit Bananen oder lieber mit Kirschen?','#maulwurfkuchen #schokokuchen #kindheit #backen #omasrezepte')

# =============================== OMAS KOCHTOPF (Mi 23.12.) ===============================
P('OK',0,0,'OKKartoffelsalatBruehe','Omas Kartoffelsalat mit Brühe und Würstchen','Kartoffelsalat mit Brühe',['Für Heiligabend!','Ganz ohne Mayo!','Mit Wiener Würstchen!'],
 ['1,2 kg Kartoffeln','1 Zwiebel','300 ml Brühe','4 EL Essig','1 EL Senf','5 EL Öl','1 Bund Schnittlauch','8 Wiener'],
 ['Salz, Pfeffer, 1 Prise Zucker'],
 '4 Portionen','ca. 45 Minuten + Ziehzeit',
 'Omas Kartoffelsalat mit Brühe und Würstchen: Die warmen Kartoffelscheiben saugen die heiße Brühe auf und werden schön schlotzig, ganz ohne Mayonnaise. In vielen Familien gehört er an Heiligabend einfach auf den Tisch, und er lässt sich gut am Vortag vorbereiten.',
 ['Die Kartoffeln mit Schale in Salzwasser 20–25 Minuten gar kochen, abgießen, noch warm pellen und in dünne Scheiben schneiden.',
  'Die Zwiebel fein würfeln und in 1 EL Öl glasig dünsten. Mit der Brühe ablöschen, Essig, Senf, Salz, Pfeffer und Zucker einrühren und einmal aufkochen.',
  'Die heiße Brühe über die warmen Kartoffeln gießen, vorsichtig mischen und mindestens 30 Minuten ziehen lassen. Dann das restliche Öl und den Schnittlauch unterheben und noch einmal abschmecken.',
  'Die Würstchen in heißem, nicht kochendem Wasser 8 Minuten erwärmen und mit dem Salat und etwas Senf servieren.'],
 'Kartoffelsalat an Heiligabend: mit Brühe oder mit Mayo?','#kartoffelsalat #würstchen #heiligabend #weihnachtsessen #omasrezepte')

# =============================== HEISSLUFTHELD (Mi 23.12.) ===============================
H(0,0,'HHEntenbrust','Entenbrust aus dem Airfryer','Für die Festtage:',['KNUSPRIGE','ENTENBRUST'],
 [Z('2 Stück','Entenbrust (je 350 g)','entenbrust'),Z('1 Stück','Orange','orange'),Z('2 EL','Honig','honig'),Z('1 TL','Senf','senf'),Z('1 Zweig','Rosmarin','rosmarin'),Z('1 TL','Salz','salz')],['Pfeffer'],
 '4 Portionen','ca. 25 Minuten',
 'Entenbrust aus dem Airfryer: außen knusprig, innen zart und saftig. Die Haut brät im eigenen Fett, du brauchst keinen Tropfen Öl, und die Küche bleibt sauber. Zum Schluss kommt eine Glasur aus Orange und Honig darauf.',
 ['Die Haut mit einem scharfen Messer rautenförmig einschneiden, ohne ins Fleisch zu schneiden. Rundherum trocken tupfen, salzen und pfeffern.',
  'Mit der Haut nach oben in den Korb legen und bei 180 °C 14–16 Minuten garen. Das Fett sammelt sich unten im Korb und lässt sich zum Beispiel für Bratkartoffeln verwenden.',
  'Den Saft einer halben Orange mit Honig, Senf und fein gehacktem Rosmarin verrühren. Die Haut damit bestreichen und bei 200 °C weitere 2–3 Minuten knusprig bräunen.',
  '5 Minuten ruhen lassen und in Scheiben schneiden. Bei einer Kerntemperatur von 65 °C ist die Entenbrust innen noch zartrosa, wer sie durch mag, gart sie 3–4 Minuten länger.'],
 'Entenbrust: innen rosa oder lieber ganz durch?','#entenbrust #weihnachtsessen #airfryer #heißluftfritteuse')

ZT={'KHHimmelstorte':['125 g Butter (weich)','325 g Zucker','4 Eier','150 g Mehl','100 g Mandelblättchen','1 Glas Sauerkirschen (350 g abgetropft)','500 ml Sahne','25 g Speisestärke'],
    'KHMaulwurf':['200 g Butter (weich)','180 g Zucker','4 Eier','200 g Mehl','40 g Backkakao','3 Bananen','600 ml Sahne','100 g Zartbitter-Schokoraspel'],
    'OKKartoffelsalatBruehe':['1,2 kg festkochende Kartoffeln','1 Zwiebel','300 ml Fleisch- oder Gemüsebrühe','4 EL Weißweinessig','1 EL mittelscharfer Senf','5 EL Sonnenblumenöl','1 Bund Schnittlauch','8 Wiener Würstchen']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
