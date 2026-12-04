# -*- coding: utf-8 -*-
# Vorrat: Lotus-Tiramisu aus der Form (in leicht) – Rezept für Reel und späteren Bildbeitrag.
# Kev 4.12.2026, 13:09: „bei Reels sind so Lotus Tiramisu Weihnachts Desserts sehr beliebt aktuelk, also zb wie in der Form beim
# Kalten Hund und man schichtet dann quasi alles“; 13:20: drei Bildschirmaufnahmen dazu („Studiere diese 3 reels …“).
# Auswertung der drei Reels und Bauweise des Reels: claude/reel-learnings.md, Abschnitt „Trend-Reels Schichtdessert“.
# Vergleich: klassisches Lotus-Tiramisu für dieselbe Form (500 g Mascarpone, 400 g Sahne, 200 g Lotus-Creme, 80 g Zucker, Kekse)
#   = rund 5.600 kcal, bei 12 Stücken rund 465 → „statt rund 450“.
# Im Bild/Video: Kekse ohne Schrift, keine Packung, kein Glas mit Etikett (Marken-Regel). Nie im Glas servieren.
import sys, os
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, Z, P_END
NUT.setdefault('karamellkekscreme',(584,2.9,57,38)); PIECE.setdefault('karamellkeks',(7.8,(38,0.4,5.7,1.5)))
LT_NAME='Lotus-Tiramisu aus der Form'; LT_MENGE='12 Stücke, Auflaufform ca. 16 × 24 cm'; LT_EMO='😍'
LOTUS_TIRAMISU=dict(key='LotusTiramisu', suess=True, hook='Weihnachtsdessert ohne Backen:', titel=['LOTUS-','TIRAMISU'], portion='pro Stück', anzahl=12, vs=450,
  zutaten=[Z('29 Stück','Karamellkekse (Lotus)','karamellkekse','karamellkeks',st=29), Z('500 g','Magerquark','magerquark','quark',500),
           Z('500 g','Skyr','skyr','skyr',500), Z('100 g','Karamellkeks-Creme (Lotus)','spekulatiuscreme','karamellkekscreme',100),
           Z('150 ml','kalter Kaffee','espresso','espresso',150), Z('60 g','Erythrit','erythrit','erythrit',60)],
  ex=['2 EL Milch (für den Guss)'], exnut=[(14,1,1.5,0.5)],
  intro='Karamellkekse, kurz in Kaffee getaucht, dazwischen dicke Creme und obendrauf ein glänzender Guss aus Lotus-Creme: geschichtet in der Auflaufform, ohne Backen und am Vortag fertig. Mit Quark und Skyr statt Mascarpone und Sahne: {k} kcal und {p} g Eiweiß pro Stück statt rund 450 für das klassische Lotus-Tiramisu!',
  schritte=['Quark, Skyr, 50 g Karamellkeks-Creme und Erythrit glatt rühren.',
            '12 Kekse nacheinander kurz in den kalten Kaffee tauchen und in eine Auflaufform (ca. 16 × 24 cm) legen. Die Hälfte der Creme darauf verstreichen.',
            'Noch einmal 12 getauchte Kekse darauflegen und mit der restlichen Creme bedecken.',
            'Die restlichen 50 g Karamellkeks-Creme mit 2 EL Milch kurz erwärmen, über die Creme gießen und die Form schwenken, bis die Oberfläche glatt ist.',
            '3 Kekse obenauf legen, 2 Kekse zerbröseln und als Rand darüberstreuen. Mindestens 4 Stunden, am besten über Nacht, kalt stellen und in 12 Stücke teilen.'],
  frage='Tiramisu: lieber mit Lotus-Keksen oder klassisch mit Löffelbiskuits?', tags='#lotustiramisu #tiramisu #weihnachtsdessert #lotus #fitmitkev',
  prompt="A white rectangular ceramic baking dish filled to the rim with a layered no-bake dessert, the top is a smooth glossy caramel-brown glaze of melted speculoos cookie butter, three whole plain rectangular caramelized biscuits with a smooth surface without any lettering or logo lie on the glaze, a border of fine golden-brown biscuit crumbs runs along the edges, one corner portion has been lifted out with a large spoon so the cut side shows clear layers of soaked brown biscuits and thick white cream, the lifted portion lies on a small white plate in front of the dish"+P_END,
  kurz=['–','–','–'])
