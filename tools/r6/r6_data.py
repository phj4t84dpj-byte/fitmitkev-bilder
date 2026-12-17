# -*- coding: utf-8 -*-
# R6 – drei neue Rezepte aus der vidIQ-Recherche vom Do 17.12.2026 (Kev im Dialog 15:06: bauen).
#   SpekTiramisuHimbeer  Himbeer-Spekulatius-Tiramisu aus der Auflaufform, ohne Backen, zwei Lagen Spekulatius (Reel So 20.12., Bild und Short Di 22.12. – nach Go)
#   GluehkirschKaesekuchen  Käsekuchen ohne Backen mit Spekulatiusboden und Kirschen mit Glühweingewürz, ohne Alkohol (Reel Mo 21.12., Bild Mi 23.12. – nach Go)
#   KokosmakronenBlech   Kokosmakronen als Schnitten vom Blech, Variante der Kokosmakronen aus g90 (Bild So 20.12. – nach Go)
# Regeln: nichts im Glas, Süße-Zeile über suesse.wahl, kein „ohne Zucker“, Vergleichswert über den eigenen Kalorien.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
BLECH=" seen from above at a 45 degree angle, the whole baking tray fully visible with empty table space left and right of it, "
PL=" seen from above at a 45 degree angle, the whole plate fully visible with empty table space left and right of it, "
R=[
 dict(key='SpekTiramisuHimbeer', suess=True, hook='Ohne Backen:', titel=['HIMBEER-SPEKULATIUS-','TIRAMISU'], portion='pro Portion', anzahl=12, vs=390,
  name='Himbeer-Spekulatius-Tiramisu in leicht', menge='12 Portionen, Auflaufform 20 × 30 cm', emo='🎄',
  # Schichtung nach dem Reel-Video (Seedance 0a972682): zwei Lagen Spekulatius, wenig Himbeeren in der Mitte, dicke rote Schicht obendrauf.
  zutaten=[Z('34 Stück','Gewürzspekulatius (ca. 270 g)','spekulatius','spekulatius',st=34), Z('500 g','Magerquark','magerquark','quark',500),
           Z('400 g','Skyr','skyr','skyr',400), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200),
           Z('90 g','Erythrit','erythrit','erythrit',90), Z('450 g','Himbeeren (TK)','himbeeren','himbeeren',450)],
  ex=['1 TL Vanilleextrakt, 4 EL Milch'], exnut=[(19,1.4,2,0.6)],
  intro='Himbeer-Spekulatius-Tiramisu, das Dessert für die Feiertage, bei dem der Ofen aus bleibt: zwei Lagen Spekulatius, eine Creme aus Quark, Skyr und Frischkäse und fruchtige Himbeeren. Am Vortag geschichtet, am Festtag kommen nur noch die Brösel darauf. Ohne Mascarpone und ohne Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 390 für eine Portion nach Originalrezept!',
  schritte=['Die Himbeeren auftauen lassen, mit 20 g Erythrit verrühren und mit einer Gabel grob zerdrücken.',
            'Magerquark, Skyr, Frischkäse, das restliche Erythrit (70 g) und Vanille 2 Minuten cremig rühren.',
            '15 Spekulatius in eine Auflaufform (ca. 20 × 30 cm) legen (3 Reihen mit je 5 Stück) und mit 2 EL Milch beträufeln. Die Hälfte der Creme darauf verstreichen und ein Drittel der Himbeeren darauf verteilen.',
            'Weitere 15 Spekulatius darauflegen, mit 2 EL Milch beträufeln, die restliche Creme darüberstreichen und die übrigen Himbeeren als rote Schicht obendrauf geben.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen. Vor dem Servieren die restlichen 4 Spekulatius zerbröseln, darüberstreuen und in 12 Portionen teilen.'],
  frage='Tiramisu an Weihnachten: klassisch mit Kaffee oder fruchtig mit Himbeeren?', tags='#spekulatiustiramisu #tiramisu #weihnachtsdessert #ohnebacken #fitmitkev',
  prompt="A rectangular white ceramic baking dish about 30 by 20 cm"+FORM+"filled with a layered tiramisu style dessert, the top is a thick glossy red layer of crushed raspberries generously sprinkled with coarse golden brown spiced biscuit crumbs, one rectangular portion has been taken out of the front corner and lies on a small white plate in front of the dish, the portion clearly showing five layers from the side: a row of thin brown spiced biscuits at the bottom, a thick white cream layer, in the middle a second row of thin brown spiced biscuits with a little red raspberry, another thick white cream layer and the thick red raspberry top with biscuit crumbs, a plain metal dessert spoon beside the plate, two whole thin flat rectangular brown spiced biscuits with a simple embossed windmill relief lying beside the dish, no lettering on the biscuits, no cocoa powder, no coffee, no mint leaves, no whole fresh raspberries as decoration, no chocolate, no powdered sugar, no glass."+P_END),
 dict(key='GluehkirschKaesekuchen', suess=True, hook='Am Vortag fertig:', titel=['GLÜHKIRSCH-','KÄSEKUCHEN'], portion='pro Stück', anzahl=12, vs=420,
  name='Glühkirsch-Käsekuchen mit Spekulatiusboden', menge='12 Stücke, Springform 24 cm', emo='🍒',
  zutaten=[Z('15 Stück','Gewürzspekulatius (ca. 120 g)','spekulatius','spekulatius',st=15), Z('40 g','Butter','butter','butter',40),
           Z('500 g','Magerquark','magerquark','quark',500), Z('400 g','Frischkäse light','frischkaese_light','frischkaese',400),
           Z('300 g','Skyr','skyr','skyr',300), Z('90 g','Erythrit','erythrit','erythrit',90),
           Z('8 Blatt','Gelatine','gelatine','gelatine',14), Z('1 Glas','Sauerkirschen (350 g abgetropft)','sauerkirschen','sauerkirschen_glas',350)],
  ex=['200 ml Kirschsaft aus dem Glas, 15 g Speisestärke','1 TL Zimt, 1 Prise gemahlene Nelken, Abrieb von ½ Bio-Orange, 1 TL Vanilleextrakt'], exnut=[(110,0.4,26,0),(52,0,13,0)],
  intro='Glühkirsch-Käsekuchen mit Spekulatiusboden: unten ein knuspriger Boden aus Spekulatius, darauf eine cremige Käsekuchen-Schicht und obendrauf Sauerkirschen mit Zimt, Nelken und Orange. Schmeckt nach Glühwein, kommt aber ohne Alkohol aus. Kein Backen, am Vortag fertig, an den Feiertagen nur noch anschneiden: {k} kcal und {p} g Eiweiß pro Stück statt 420 für ein Stück mit Doppelrahm-Frischkäse und Sahne!',
  schritte=['Die Spekulatius fein zerbröseln, mit der geschmolzenen Butter mischen und als Boden in eine Springform (24 cm) mit Backpapier drücken. Kalt stellen.',
            'Die Gelatine 5 Minuten in kaltem Wasser einweichen. Quark, Frischkäse, Skyr, 70 g Erythrit und Vanille glatt rühren. Die Gelatine ausdrücken und in einem kleinen Topf bei schwacher Hitze auflösen. Erst 3 EL Creme in die Gelatine rühren, dann alles zügig unter die restliche Creme rühren. Auf den Boden gießen und 3 Stunden kalt stellen.',
            'Die Kirschen abtropfen lassen und 200 ml Saft auffangen. Die Stärke mit 3 EL Saft glatt rühren. Den restlichen Saft mit dem restlichen Erythrit (20 g), Zimt, Nelken und Orangenabrieb aufkochen, die Stärke einrühren und 1 Minute köcheln lassen. Die Kirschen unterheben und lauwarm abkühlen lassen.',
            'Die Glühkirschen auf dem festen Käsekuchen verteilen und noch mindestens 1 Stunde, am besten über Nacht, kalt stellen. In 12 Stücke schneiden.'],
  frage='Käsekuchen an Weihnachten: mit Kirschen oder lieber pur?', tags='#käsekuchen #glühkirschen #spekulatius #ohnebacken #fitmitkev',
  prompt="A low flat round no-bake cheesecake on a round white cake plate"+PL+"the cake is wide and low, only about 4 centimeters high in total: a thin dark golden brown spiced biscuit crumb base, a white smooth cream cheese layer about 2.5 centimeters thick and on top a glossy layer of whole dark red sour cherries in thick shiny red cherry sauce covering the whole surface, one slice cut out and lying on a small white plate in front of the cake clearly showing the three layers from the side: thin brown crumb base, thick white creamy filling, red cherry topping, a fork beside the small plate, no whipped cream, no chocolate, no mint leaves, no powdered sugar, no cinnamon sticks, no star anise, no orange slices, no candles, no glass."+P_END),
 dict(key='KokosmakronenBlech', suess=True, hook='Streichen statt formen:', titel=['KOKOSMAKRONEN','VOM BLECH'], portion='pro Stück', anzahl=40, vs=110,
  name='Kokosmakronen vom Blech', menge='40 Stück, Backblech 30 × 40 cm', emo='🥥',
  zutaten=[Z('300 g','Kokosraspel','kokosraspel','kokosraspel',300), Z('3 Stück','Eier','eier','ei',st=3),
           Z('250 g','Magerquark','magerquark','quark',250), Z('120 g','Erythrit','erythrit','erythrit',120)],
  ex=['1 TL Vanilleextrakt, 1 Prise Salz'], exnut=[],
  intro='Kokosmakronen ohne Häufchen setzen und ohne Ausstechen: die Masse einfach aufs Blech streichen, backen und in Stücke schneiden. Außen goldbraun, innen saftig, 40 Stück auf einmal. Mit ganzen Eiern, es bleibt also kein Eigelb übrig: {k} kcal pro Stück statt 110 für eine Kokosmakrone vom Bäcker!',
  schritte=['Den Ofen auf 170 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.',
            'Eier, Erythrit, Vanille und Salz 2 Minuten schaumig schlagen. Den Quark unterrühren, dann die Kokosraspel unterheben.',
            'Die Masse knapp 1 cm dick auf dem Blech verstreichen und 22–25 Minuten backen, bis die Oberfläche goldbraun ist.',
            'Auf dem Blech vollständig auskühlen lassen und in 40 Stücke (ca. 5 × 6 cm) schneiden.'],
  frage='Kokosmakronen: mit Oblate, mit Schokolade oder pur?', tags='#kokosmakronen #vomblech #plätzchen #weihnachtsbäckerei #fitmitkev',
  prompt="A baking tray lined with white baking paper"+BLECH+"on it a thin flat golden brown baked coconut macaroon slab about one centimeter thick, cut with straight cuts into a grid of exactly 40 small pieces: 8 pieces along the long side of the tray and 5 pieces along the short side, each small piece about 5 by 6 centimeters, the surface rough with visible fine coconut shreds, golden brown on top and darker golden at the edges, on a small white plate in front of the tray five of these small thin flat coconut pieces loosely piled, each only one centimeter thick, the top piece broken in half showing the moist white coconut inside, no chocolate, no wafers, no powdered sugar, no almonds, no nuts, no icing, no glass."+P_END),
]
if __name__=='__main__':
    for r in R: print(r['key'], macros4(r), 'vs', r['vs'])
