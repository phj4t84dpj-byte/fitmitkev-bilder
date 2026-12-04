# -*- coding: utf-8 -*-
# US1 – USA-Tests (US-Trend-Radar, Kev 3.12.2026, 20:51 und 21:06: „Ja immer automatisch direkt als test bauen !“).
# Rezepte, die in den USA viral oder Dauerbrenner sind und die es bei uns noch nicht gibt, „in leicht“ nachgebaut.
# Laufen als einer der zwei täglichen Test-Plätze (USA-Platz 13:00). Quellen und Kandidaten: claude/us-trend-radar.md.
# Vergleichswert = dieselbe Portion nach dem klassischen US-Rezept (Butter + Zucker), siehe Intro.
# AUF DEM BILD KEIN HINWEIS AUF DIE USA (Kev 3.12., 21:44: „Bei den Bildern bitte nicht oben ‚trend aus den USA‘ schreiben“): Schreibschrift-Zeile wie bei allen Rezepten.
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4, BRETT, TELLER
NEU=dict(
 # Scoopable cookie dough / scoop cookies: Crumbl 2.–7.11.2026 „TikTok viral“, Spoon University 9.2.2026. Klassisch (115 g Butter, 220 g Zucker, 150 g Schokolade) rund 490 kcal je Sechstel.
 LoeffelCookie=dict(key='LoeffelCookie', suess=True, hook='Warm aus dem Ofen:', titel=['LÖFFEL-COOKIE','AUS DER FORM'], portion='pro Portion', anzahl=6, vs=450,
  zutaten=[Z('150 g','Dinkelmehl','dinkelmehl','dinkelmehl',150), Z('150 g','Skyr','skyr','skyr',150), Z('40 g','Butter (geschmolzen)','butter','butter',40),
           Z('80 g','Erythrit','erythrit','erythrit',80), Z('1 Stück','Ei','ei','ei',st=1), Z('60 g','Zartbitter-Schokodrops','zartbitter_schokodrops','schokodrops',60),
           Z('1 TL','Backpulver','backpulver','backpulver',5), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',5)],
  ex=['Prise Salz'], exnut=[],
  intro='Ein großer Cookie, in der Auflaufform gebacken: am Rand knusprig, innen weich. Gegessen wird er warm mit dem Löffel, direkt aus der Form. Mit Skyr im Teig und Erythrit statt Zucker: {k} kcal und {p} g Eiweiß pro Portion statt rund 450 nach klassischem Rezept!',
  schritte=['Butter schmelzen und kurz abkühlen lassen. Mit Skyr, Ei, Erythrit und Vanille glatt rühren.',
            'Mehl, Backpulver und eine Prise Salz mischen und kurz unterrühren. 40 g Schokodrops unterheben.',
            'Den Teig in eine leicht gefettete Auflaufform (ca. 20 × 20 cm) streichen und die restlichen Schokodrops darauf verteilen.',
            'Bei 180 °C Ober-/Unterhitze 16–18 Minuten backen: Der Rand ist goldbraun, die Mitte noch weich. 5 Minuten stehen lassen und warm aus der Form löffeln. Wer mag, setzt noch eine Kugel Vanilleeis obendrauf.'],
  frage='Cookie knusprig vom Blech oder warm aus der Form gelöffelt?', tags='#cookie #löffelcookie #schokolade #trendrezept #fitmitkev',
  prompt="A square white ceramic baking dish filled with one big thick chocolate chip cookie baked in the dish, golden brown and crisp at the edges, soft in the middle with many melted dark chocolate chips on top, one large spoonful already scooped out of one corner so the soft warm inside with melted chocolate is clearly visible, a single plain metal spoon resting in the dish, seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, in front of the dish a small white plate with one scooped portion of the soft warm cookie, plain and simple."+P_END),
 # Amish Apple Fritter Bread: Allrecipes „5 most-saved recipes last week“ (12.12.2025). Original (113 g Butter, rund 250 g Zucker, Puderzucker-Guss) rund 260 kcal je Scheibe (12 Scheiben).
 ApfelZimtAmish=dict(key='ApfelZimtAmish', suess=True, hook='Schmeckt wie Apfelkrapfen:', titel=['APFEL-ZIMT-KUCHEN','NACH AMISH-ART'], portion='pro Scheibe', anzahl=12, vs=260,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('250 g','Skyr','skyr','skyr',250), Z('2 Stück','Eier','eier','ei',st=2),
           Z('40 g','Butter (weich)','butter','butter',40), Z('110 g','Erythrit','erythrit','erythrit',110), Z('2 Stück','Äpfel','aepfel','apfel',st=2),
           Z('2 TL','Zimt','zimt','zimt',6), Z('40 g','Puder-Erythrit','puderzucker','puderery',40)],
  ex=['1 Päckchen Backpulver','4 EL Milch (1,5 %)','1 TL Vanilleextrakt','Prise Salz'], exnut=[(28,2,3,1)],
  intro='Apfel-Zimt-Kuchen nach Amish-Art: ein Kastenkuchen mit zwei Schichten Zimt-Äpfeln und einem Guss obendrauf. Er schmeckt wie Apfelkrapfen, nur ohne Frittieren. Mit Skyr im Teig und Erythrit statt Zucker: {k} kcal und {p} g Eiweiß pro Scheibe statt rund 260 nach dem Original-Rezept!',
  schritte=['Äpfel schälen, klein würfeln und mit 30 g Erythrit und dem Zimt mischen.',
            'Butter mit 80 g Erythrit cremig rühren. Eier, Skyr, 3 EL Milch und Vanille unterrühren. Mehl, Backpulver und eine Prise Salz mischen und kurz unterrühren.',
            'Die Hälfte des Teigs in eine Kastenform (25 cm) mit Backpapier füllen, die Hälfte der Zimt-Äpfel darauf verteilen und leicht eindrücken. Restlichen Teig und restliche Äpfel daraufgeben.',
            'Bei 175 °C Ober-/Unterhitze 55–60 Minuten backen (Stäbchenprobe) und auskühlen lassen. Puder-Erythrit mit 1 EL Milch glatt rühren und über den Kuchen ziehen. In 12 Scheiben schneiden.'],
  frage='Apfelkuchen aus der Kastenform: Kanntet ihr den schon?', tags='#apfelkuchen #zimt #kastenkuchen #apfelzimt #fitmitkev',
  prompt="A homemade apple cinnamon loaf cake"+BRETT+"golden brown crust with small cinnamon apple pieces baked into the top and a thin white icing drizzled over it, three thick slices cut off at the front showing two layers of small cinnamon apple pieces inside the light fluffy crumb, one of the slices lying on a small white plate in front of the board, one cinnamon stick next to the plate, plain and simple, nothing else on the board."+P_END),
 # White Velvet Cake: Taste of Home bei Facebook, Woche 27.11.–3.12.2026, einer der stärksten Beiträge der Seite (Zahlen: claude/us-trend-radar.md). Deutsche Suche 3.12.: nur Red Velvet, „White Velvet“ nur auf US-Seiten.
 # Klassisch (rund 170 g Butter, 350 g Zucker, Buttercreme) rund 450 kcal je Zwölftel. Samtig wird er durch Eischnee und Buttermilch; nur Eiweiß, deshalb bleibt die Krume weiß.
 # Foto: Creme liegt oben UND am Rand → so steht es auch in Schritt 4. Prompt sinngemäß (der Wortlaut vom 4.12., 08:26 ist nicht gesichert, das Foto liegt in raw/Samtkuchen_s2.jpg).
 Samtkuchen=dict(key='Samtkuchen', suess=True, hook='Zart wie Samt:', titel=['WEISSER','SAMTKUCHEN'], portion='pro Stück', anzahl=12, vs=450,
  zutaten=[Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('4 Stück','Eiweiß','eiweiss','eiweiss',132), Z('250 g','Skyr (Teig und Creme)','skyr','skyr',250),
           Z('150 ml','Buttermilch','milch','buttermilch',150), Z('50 g','Butter (weich)','butter','butter',50), Z('120 g','Erythrit','erythrit','erythrit',120),
           Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('30 g','Puder-Erythrit','puderzucker','puderery',30)],
  ex=['2 TL Vanilleextrakt','1 Päckchen Backpulver','Prise Salz'], exnut=[],
  intro='Weißer Samtkuchen: ein heller, ganz feiner Rührkuchen mit Vanille und einer weißen Frischkäse-Creme. Eischnee und Buttermilch machen ihn so zart, dass er auf der Zunge zergeht. Mit Skyr und Erythrit statt Zucker: {k} kcal und {p} g Eiweiß pro Stück statt rund 450 nach klassischem Rezept!',
  schritte=['Eine Springform (24 cm) mit Backpapier auslegen. Die 4 Eiweiß mit einer Prise Salz steif schlagen.',
            'Butter mit 120 g Erythrit cremig rühren. 150 g Skyr, die Buttermilch und 1 TL Vanilleextrakt unterrühren. Mehl und Backpulver mischen und kurz unterrühren, dann den Eischnee in zwei Portionen unterheben.',
            'Den Teig in die Form füllen und bei 170 °C Ober-/Unterhitze 35–40 Minuten backen (Stäbchenprobe). Vollständig auskühlen lassen.',
            'Frischkäse, 100 g Skyr, Puder-Erythrit und 1 TL Vanilleextrakt glatt rühren. Die Creme oben und am Rand auf dem kalten Kuchen verstreichen und bis zum Servieren kalt stellen.'],
  frage='Kuchen mit Creme obendrauf oder lieber ganz pur?', tags='#samtkuchen #vanillekuchen #rührkuchen #frischkäsecreme #fitmitkev',
  prompt="A round single-layer white velvet cake completely covered with a thin layer of smooth white cream cheese frosting, standing on a white cake plate"+TELLER+"one slice cut out showing the very white fine fluffy crumb inside, the slice lying on a small white plate in front of the cake plate, plain and simple, nothing else on the table."+P_END),
)
NUT.setdefault('buttermilch',(37,3.3,4,0.5))   # Buttermilch je 100 ml (Kachel: Schale Milch)
for _k,_r in NEU.items(): _r['kurz']=['–','–','–']
import suesse; suesse.wahl(NEU)   # „Erythrit oder … g Zucker“ auf Kachel und im Kommentar (Kev 4.12., 00:10 „Ok“), Modul liegt in tools/g112/
R=list(NEU.values())
ALLE=dict(NEU)
PLURAL=set()
NAME={'LoeffelCookie':'Löffel-Cookie aus der Form','ApfelZimtAmish':'Apfel-Zimt-Kuchen nach Amish-Art','Samtkuchen':'Weißer Samtkuchen'}
MENGE={'LoeffelCookie':'6 Portionen, Auflaufform ca. 20 × 20 cm','ApfelZimtAmish':'12 Scheiben, Kastenform 25 cm','Samtkuchen':'12 Stücke, Springform 24 cm'}
EMO={'LoeffelCookie':'🤤','ApfelZimtAmish':'😍','Samtkuchen':'🤍'}
USNAME={'LoeffelCookie':'scoopable cookie dough / scoop cookies','ApfelZimtAmish':'Amish Apple Fritter Bread','Samtkuchen':'White Velvet Cake'}
TILES='/home/claude/fitmitkev-bilder/tools/tiles_orig'

if __name__=='__main__':
    for r in R:
        k,p,c,f=macros4(r); assert r['vs']>k and len(r['zutaten'])<=8 and k<=500, (r['key'],k,r['vs'])
        txt=r['intro']+' '.join(r['schritte'])+r['frage']+r['tags']
        for w in ('abnehm','esn ','melly','gta','miracel','ohne zucker','#gesundbacken','höflich'): assert w not in txt.lower(), (r['key'],w)
        for z in r['zutaten']:
            if not os.path.exists(f"{TILES}/{z['tile']}.png"): print('   KACHEL FEHLT:',r['key'],z['tile'])
            assert len(z['name'])<=32, z['name']
        assert 'usa' not in r['hook'].lower() and 'trend' not in r['hook'].lower(), r['hook']
        import re   # Kev 4.12., 00:54: „Ja raus diese info ist unnötig“ → auch im 1. Kommentar kein Hinweis auf die USA
        assert not re.search(r'\bUSA\b|[Aa]merika', txt), (r['key'],'USA im Text')
        print(f"{r['key']:16s} {k:4d} kcal {p:3d}P {str(c):>4}K {str(f):>3}F {r['portion']} × {r['anzahl']} vs {r['vs']} | {r['hook']} {' '.join(r['titel'])}")
    print('ok', len(R))
