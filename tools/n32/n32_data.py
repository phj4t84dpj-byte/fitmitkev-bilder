# -*- coding: utf-8 -*-
# N32 – Nischenseiten Mo 28.12.2026. Kuchenherz 2 Bilder (12:00, 20:00), Heißluftheld und Omas Kochtopf je 1 Bild um 12:00. Kein Kuchenherz-Reel (Pause seit 24.12.).
# Stil wie N4: Kuchenherz + Omas Kochtopf im Zettel-Stil, Heißluftheld im Board-Look mit gut sichtbarem Airfryer.
# Keine kcal, kein Abnehm-Bezug, kein Fitmitkev. Fotos über Higgsfield (gpt_image_2_6), Airfryer ohne Logo/Schrift. Nicht wiederholt aus N1–N31 (Liste: python3 tools/einplanen/nischen_gelaufen.py).
# Silvester und Neujahr: Neujahrsbrezel und Nuss-Sahne-Torte (Kuchenherz), Nudelsalat mit Fleischwurst (Omas Kochtopf; Kevs Wunsch vom 24.12.: Nudelsalate), Zwiebelringe (Heißluftheld).
def Z(menge,name,tile): return dict(menge=menge,name=name,tile=tile)
ZEITEN=['12:00','20:00']
TAGE=['2026-12-28']
SEITEN={'KH':dict(name='Kuchenherz',blog='7766090',tag='#kuchenherz'),'HH':dict(name='Heißluftheld',blog='7766068',tag='#heißluftheld'),'OK':dict(name='Omas Kochtopf',blog='7766077',tag='#omaskochtopf')}
ST=(" Homemade, on a rustic dark brown wooden table with a beige linen cloth with a thin red stripe, cozy German winter kitchen mood, warm soft natural light, shallow depth of field, "
    "professional food photography, realistic, appetizing, already served, no hands, no people, no text, no labels, no logos, no fir branches, no Christmas decoration. The food sits completely in the lower half of the image with its whole top visible, seen from a slightly elevated angle; "
    "the upper half of the image is only a softly blurred warm brown kitchen background.")
AF=(" The basket is the square pull-out drawer basket of a modern matte black air fryer: the drawer has been pulled out and stands on the table on the right, and the plain unbranded black air fryer itself with its round control dial stands directly behind it on the right and is clearly recognizable; "
    "the air fryer has no logo, no brand name and no lettering at all. All food and the air fryer are placed in the right three quarters of the image, the left quarter of the table is completely empty. Homemade, on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, "
    "cozy warm winter evening mood, natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, no hands, no people, no text, no logos, no candles, no Christmas decoration, the upper third of the image is plain warm beige background with a few bokeh lights.")
R=[]
def P(seite,tag,slot,key,name,ptitel,herz,zl,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite=seite,tag=tag,slot=slot,key=key,name=name,ptitel=ptitel,herz=herz,zl=zl,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+ST,stil='zettel'))
def H(tag,slot,key,name,hook,titel,zutaten,ex,aus,zeit,intro,schritte,frage,tags,prompt=''):
    R.append(dict(seite='HH',tag=tag,slot=slot,key=key,name=name,hook=hook,titel=titel,zutaten=zutaten,ex=ex,aus=aus,zeit=zeit,intro=intro,schritte=schritte,frage=frage,tags=tags,prompt=prompt+AF,stil='board'))

# =============================== KUCHENHERZ (Mo 28.12.) ===============================
P('KH',0,0,'KHNeujahrsbrezel','Omas Neujahrsbrezel','Neujahrsbrezel',['Bringt Glück!','Weicher Hefeteig!','Mit Hagelzucker!'],
 ['500 g Mehl','1 Würfel Hefe','200 ml Milch','80 g Zucker','100 g Butter','2 Eier','1 Eigelb','Hagelzucker'],
 ['1 Pck. Vanillezucker, 1 Prise Salz','2 EL Milch zum Bestreichen'],
 '1 große Brezel, ca. 12 Stücke','ca. 40 Minuten + Gehzeit',
 'Omas Neujahrsbrezel: ein weicher, buttriger Hefeteig, zur großen Brezel gelegt, mit einem geflochtenen Zopf verziert und mit Hagelzucker bestreut. Sie soll Glück für das neue Jahr bringen, und bei uns stand sie am Neujahrsmorgen mit Butter und Marmelade auf dem Frühstückstisch.',
 ['Die Milch lauwarm erwärmen und die Hefe mit 1 TL Zucker darin auflösen. Mehl, restlichen Zucker, Vanillezucker, Salz, weiche Butter und die 2 Eier dazugeben und 8 Minuten zu einem glatten Teig kneten. Zugedeckt 1 Stunde an einem warmen Ort gehen lassen.',
  'Ein Viertel vom Teig beiseitelegen. Den großen Teil zu einem etwa 1 m langen Strang rollen, die Enden dünner als die Mitte, und auf einem Blech mit Backpapier zu einer Brezel legen.',
  'Den restlichen Teig zu drei dünnen Strängen rollen, zu einem Zopf flechten und auf den dicken Bogen der Brezel legen. Zugedeckt weitere 20 Minuten gehen lassen. Den Ofen auf 180 °C Ober-/Unterhitze vorheizen.',
  'Das Eigelb mit 2 EL Milch verquirlen, die Brezel damit bestreichen und mit Hagelzucker bestreuen. 25–30 Minuten goldbraun backen.'],
 'Neujahrsbrezel: Gibt es die bei euch auch am 1. Januar?','#neujahrsbrezel #neujahr #hefeteig #backen #omasrezepte',
 'One large homemade German New Year pretzel (Neujahrsbrezel) made of soft sweet yeast dough, golden brown and shiny, shaped as one big pretzel with a braided plait laid on its thick lower curve, sprinkled with white pearl sugar, lying on a large round wooden board, one piece broken off and lying in front showing the fluffy pale yellow crumb, a small vintage dish of butter beside the board, no coarse salt, no icing, no candles, no sparklers, no champagne.')
P('KH',0,1,'KHNussSahne','Omas Nuss-Sahne-Torte','Nuss-Sahne-Torte',['Lockerer Nussboden!','Viel Sahne!','Für die Festtafel!'],
 ['6 Eier','180 g Zucker','250 g gem. Haselnüsse','60 g Mehl','800 ml Sahne','3 Pck. Sahnesteif','50 g gehackte Haselnüsse','12 ganze Haselnüsse'],
 ['1 Pck. Vanillezucker, 1 TL Backpulver, 1 Prise Salz','2 EL Puderzucker'],
 '12 Stücke, Springform 26 cm','ca. 1 Stunde + Kühlzeit',
 'Omas Nuss-Sahne-Torte: ein lockerer Biskuit mit vielen gemahlenen Haselnüssen, zweimal durchgeschnitten und mit Nusssahne gefüllt. Am Rand geröstete Nüsse, obendrauf zwölf Sahnetupfen mit je einer Haselnuss. So eine Torte stand bei uns an den Feiertagen und zum Jahreswechsel auf der Kaffeetafel.',
 ['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und den Boden einer Springform (26 cm) mit Backpapier auslegen. Die Eier trennen. Das Eiweiß mit Salz steif schlagen und dabei 90 g Zucker einrieseln lassen.',
  'Die Eigelbe mit dem restlichen Zucker und dem Vanillezucker hell schaumig schlagen. 200 g gemahlene Nüsse, Mehl und Backpulver mischen und abwechselnd mit dem Eischnee unterheben. In die Form füllen und 30–35 Minuten backen. Ganz auskühlen lassen und zweimal waagerecht durchschneiden.',
  'Die gehackten Haselnüsse in einer Pfanne ohne Fett rösten. Die Sahne mit Sahnesteif und Puderzucker steif schlagen. Die Hälfte der Sahne mit den restlichen 50 g gemahlenen Nüssen verrühren und die Böden damit füllen.',
  'Die Torte rundherum mit der übrigen Sahne einstreichen, 12 Tupfen aufspritzen und je eine Haselnuss daraufsetzen. Den Rand mit den gerösteten Nüssen bestreuen und 2 Stunden kalt stellen.'],
 'Nusstorte: mit Haselnüssen oder mit Walnüssen?','#nusstorte #sahnetorte #haselnuss #backen #omasrezepte',
 'A homemade German hazelnut cream torte (Nuss-Sahne-Torte) on a vintage white cake stand: a round layered cake completely covered in white whipped cream, the side coated with chopped roasted hazelnuts, twelve piped cream rosettes around the top each with one whole hazelnut, one slice cut out and lying on its side on a small vintage plate in front clearly showing three light brown nut sponge layers and two layers of pale nut cream, a cake fork beside the plate, no chocolate, no cherries, no candles.')

# =============================== OMAS KOCHTOPF (Mo 28.12.) ===============================
P('OK',0,0,'OKNudelsalat','Omas Nudelsalat mit Fleischwurst','Nudelsalat',['Für jedes Buffet!','Mit Fleischwurst!','Am besten vom Vortag!'],
 ['500 g Hörnchennudeln','300 g Fleischwurst','1 Glas Gewürzgurken','1 Dose Erbsen','4 Eier','250 g Mayonnaise','150 g Joghurt','1 kleine Zwiebel'],
 ['4 EL Gurkenwasser, 1 TL Senf','Salz, Pfeffer, Schnittlauch'],
 '8 Portionen','ca. 30 Minuten + Durchziehen',
 'Omas Nudelsalat mit Fleischwurst: Hörnchennudeln, Fleischwurst, Gewürzgurken, Erbsen und Ei in einer cremigen Soße mit einem guten Schuss Gurkenwasser. Die große Schüssel stand bei uns an Silvester neben den Würstchen, und am besten schmeckt er, wenn er über Nacht durchgezogen ist.',
 ['Die Nudeln in Salzwasser bissfest kochen, abgießen, kalt abschrecken und gut abtropfen lassen. Die Eier 10 Minuten hart kochen, abschrecken und pellen.',
  'Fleischwurst, Gewürzgurken und Eier in kleine Würfel schneiden, die Zwiebel sehr fein würfeln. Die Erbsen abtropfen lassen.',
  'Mayonnaise, Joghurt, Gurkenwasser und Senf glatt rühren und mit Salz und Pfeffer kräftig abschmecken.',
  'Alles in einer großen Schüssel mischen und mindestens 2 Stunden, am besten über Nacht, kalt stellen. Vor dem Servieren noch einmal abschmecken und mit Schnittlauch bestreuen.'],
 'Nudelsalat: mit Mayonnaise oder mit Essig und Öl?','#nudelsalat #silvester #partyrezepte #buffet #omasrezepte',
 'A large vintage white ceramic bowl with a thin blue rim filled with creamy German pasta salad: small elbow macaroni, pink cubes of Fleischwurst sausage, green peas, small green pickle cubes and chopped boiled egg in a creamy white dressing, sprinkled with chopped chives, a wooden salad spoon stuck in the salad, a small vintage plate with one portion in front, a plate with a few small wiener sausages softly blurred behind, no tomatoes, no corn, no lettuce, no candles.')

# =============================== HEISSLUFTHELD (Mo 28.12.) ===============================
H(0,0,'HHZwiebelringe','Knusprige Zwiebelringe aus dem Airfryer','Für die Silvester-Party:',['ZWIEBEL-','RINGE'],
 [Z('2 große','Gemüsezwiebeln','zwiebeln'),Z('80 g','Mehl','mehl'),Z('2 Stück','Eier','eier'),Z('120 g','Semmelbrösel','semmelbroesel'),Z('1 TL','Paprikapulver','paprikapulver')],['Salz, Pfeffer, etwas Öl zum Besprühen'],
 '4 Portionen','ca. 25 Minuten',
 'Knusprige Zwiebelringe aus dem Airfryer: dicke Zwiebelscheiben, in Mehl, Ei und Semmelbröseln gewendet, und nach 10 Minuten im Korb sind sie goldbraun und knusprig, ganz ohne Fritteuse. Auf dem Silvester-Buffet greift jeder zweimal zu.',
 ['Die Zwiebeln schälen, in 1 cm dicke Scheiben schneiden und in Ringe teilen. Die kleinen inneren Ringe für ein anderes Gericht aufheben.',
  'Drei Teller vorbereiten: Mehl mit Salz und Pfeffer, verquirlte Eier, Semmelbrösel mit Paprikapulver. Die Ringe erst im Mehl, dann im Ei und zuletzt in den Bröseln wenden und die Panade leicht andrücken.',
  'Den Airfryer auf 190 °C vorheizen. Die Ringe nebeneinander in den Korb legen (in zwei bis drei Durchgängen) und dünn mit Öl besprühen.',
  '8–10 Minuten backen und nach der Hälfte der Zeit wenden, bis sie rundum goldbraun sind. Sofort servieren.'],
 'Zwiebelringe: mit Kräuterdip, Ketchup oder pur?','#zwiebelringe #silvester #airfryer #heißluftfritteuse',
 'A wooden board on the right with a big pile of golden brown crispy breaded onion rings, a few of them stacked like a tower, more onion rings sitting in the air fryer basket behind, no dip, no ketchup, no fries, no lettuce, no lemon.')
for _r in R:
    if _r['stil']=='board': _r['zeile2']='aus nur 5 Zutaten'   # auf dem Bild statt der Zeit (lange Zeiten nicht hervorheben), im Kommentar steht sie weiter

ZT={'KHNeujahrsbrezel':['500 g Mehl (Type 550)','1 Würfel frische Hefe (42 g)','200 ml Milch','80 g Zucker','100 g Butter (weich)','2 Eier','1 Eigelb','Hagelzucker zum Bestreuen'],
    'KHNussSahne':['6 Eier','180 g Zucker','250 g gemahlene Haselnüsse','60 g Mehl','800 ml Sahne','3 Pck. Sahnesteif','50 g gehackte Haselnüsse','12 ganze Haselnüsse'],
    'OKNudelsalat':['500 g Hörnchennudeln','300 g Fleischwurst','1 Glas Gewürzgurken (ca. 350 g)','1 kleine Dose Erbsen (ca. 280 g)','4 Eier','250 g Mayonnaise','150 g Joghurt','1 kleine Zwiebel']}
for _r in R:
    if _r['key'] in ZT: assert len(ZT[_r['key']])==len(_r['zl']); _r['zt']=ZT[_r['key']]
