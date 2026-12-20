# -*- coding: utf-8 -*-
# R7 – drei neue Rezepte für die Reels Mo 21.12.2026 (Morgen-Check So 20.12.; Bau, Zeigen, Einplanen erst nach Kevs Go).
#   QuarkauflaufKirsch  Omas Quarkauflauf mit Kirschen (Reel 07:00)
#   LinsenBolognese     Spaghetti Bolognese, halb Hack, halb rote Linsen – „Wusstest du“-Reel (14:00), zweites Reel im neuen Format
#   BirneHeleneBlech    Birne-Helene-Kuchen vom Blech (Reel 19:00)
#   QuarkBroetchen      Quark-Brötchen ohne Hefe (Vorrats-Reel Di 22.12. 14:00, Entwurf tools/reels07/vorrat_2212_entwurf.json; Mini-Rezept auch in MW27)
# Regeln: nichts im Glas, Süße-Zeile über suesse.wahl, kein „ohne Zucker“, Vergleichswert über den eigenen Kalorien, Hauptgericht ≤ 500 kcal.
import sys, os, glob
for _d in sorted(glob.glob('/home/claude/fitmitkev-bilder/tools/g*')):
    if _d not in sys.path: sys.path.append(_d)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
NUT.setdefault('rote_linsen',(340,24,50,1.5))   # rote Linsen, trocken (fddb-Mittel)
R=[
 dict(key='QuarkauflaufKirsch', suess=True, hook='Wie bei Oma:', titel=['QUARKAUFLAUF','MIT KIRSCHEN'], portion='pro Portion', anzahl=4, vs=550,
  name='Omas Quarkauflauf mit Kirschen', menge='4 Portionen, Auflaufform 20 × 30 cm', emo='🍒',
  zutaten=[Z('500 g','Magerquark','magerquark','quark',500), Z('3 Stück','Eier','eier','ei',st=3), Z('60 g','Weichweizengrieß','griess','griess',60),
           Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37), Z('60 g','Erythrit','erythrit','erythrit',60),
           Z('1 Glas','Sauerkirschen (350 g abgetropft)','sauerkirschen','sauerkirschen_glas',350), Z('100 ml','Milch (1,5 %)','milch','milch',100)],
  ex=['1 TL Backpulver, 1 TL Zitronenabrieb'], exnut=[],
  intro='Omas Quarkauflauf mit Kirschen: außen goldbraun, innen cremig wie Käsekuchen, dazwischen saftige Sauerkirschen. Alles in eine Form, ab in den Ofen. Ohne Sahne und ohne Butter: {k} kcal und {p} g Eiweiß pro Portion statt 550 für Quarkauflauf nach Omas Rezept!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (ca. 20 × 30 cm) einfetten. Die Kirschen gut abtropfen lassen.',
            'Die Eier trennen und das Eiweiß steif schlagen. Quark, Eigelb, Milch, Grieß, Puddingpulver, Erythrit, Backpulver und Zitronenabrieb glatt rühren.',
            'Den Eischnee vorsichtig unterheben. Die Hälfte der Masse in die Form geben, die Kirschen darauf verteilen und die restliche Masse darüberstreichen.',
            '40–45 Minuten goldbraun backen. Kurz abkühlen lassen – warm oder kalt schmeckt er gleich gut.'],
  frage='Quarkauflauf: warm aus dem Ofen oder kalt am nächsten Tag?', tags='#quarkauflauf #kirschen #omasrezepte #frühstück #fitmitkev'),
 dict(key='LinsenBolognese', suess=False, hook='Wusstest du das?', titel=['BOLOGNESE MIT','ROTEN LINSEN'], portion='pro Teller', anzahl=4, vs=750,
  name='Spaghetti Bolognese mit roten Linsen', menge='4 Teller', emo='🍝',
  zutaten=[Z('250 g','Rinderhack (5 % Fett)','rinderhack','hack',250), Z('100 g','rote Linsen','rote_linsen','rote_linsen',100), Z('240 g','Spaghetti','spaghetti','nudeln',240),
           Z('700 g','Passierte Tomaten','passierte_tomaten','tomaten',700), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('1 Stück','Möhre','karotten','karotten',100),
           Z('1 EL','Tomatenmark','tomatenmark','tomatenmark',15), Z('30 g','Parmesan','parmesan','parmesan',30)],
  ex=['1 TL Öl, 200 ml Wasser','Salz, Pfeffer, Oregano, 1 Knoblauchzehe'], exnut=[(45,0,0,5)],
  intro='Der Trick: Rote Linsen zerfallen in der Tomatensoße und sehen aus wie Hack. So reicht das halbe Fleisch, und die Soße wird trotzdem dick und herzhaft – dazu Eiweiß und Ballaststoffe von den Linsen: {k} kcal und {p} g Eiweiß pro Teller statt 750 für Spaghetti Bolognese vom Italiener!',
  schritte=['Zwiebel, Möhre und Knoblauch fein würfeln. Das Hack im Öl krümelig braten, das Gemüse 3 Minuten mitbraten und das Tomatenmark kurz anrösten.',
            'Die Linsen in einem Sieb abspülen und mit den passierten Tomaten und 200 ml Wasser dazugeben. Mit Salz, Pfeffer und Oregano würzen und 15–20 Minuten köcheln, bis die Linsen zerfallen sind.',
            'Die Spaghetti nach Packungsangabe kochen, mit der Soße anrichten und mit Parmesan bestreuen.'],
  frage='Hättest du gemerkt, dass da Linsen drin sind? 😄', tags='#bolognese #spaghetti #rotelinsen #familienessen #fitmitkev'),
 dict(key='BirneHeleneBlech', suess=True, hook='Wie früher:', titel=['BIRNE-HELENE-','KUCHEN VOM BLECH'], portion='pro Stück', anzahl=20, vs=350,
  name='Birne-Helene-Kuchen vom Blech', menge='20 Stücke, Blech 30 × 40 cm', emo='🍐',
  zutaten=[Z('300 g','Dinkelmehl','dinkelmehl','dinkelmehl',300), Z('40 g','Backkakao','backkakao','kakao',40), Z('4 Stück','Eier','eier','ei',st=4),
           Z('150 g','Erythrit','erythrit','erythrit',150), Z('650 ml','Milch (150 ml Teig, 500 ml Pudding)','milch','milch',650),
           Z('2 Dosen','Birnenhälften (500 g abgetropft)','birne','birne',500), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),
           Z('50 g','Zartbitterschokolade','zartbitterschokolade','schokolade',50)],
  ex=['50 ml neutrales Öl, 1 Päckchen Backpulver'], exnut=[(450,0,0,50)],
  intro='Birne Helene als Blechkuchen: ein saftiger Schokoteig, darauf Vanillepudding und Birnenhälften, zum Schluss dünne Schokostreifen. Wie bei Oma zum Kaffee, nur ohne Butter und Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 350 für Birne-Helene-Kuchen vom Bäcker!',
  schritte=['Den Vanillepudding mit 500 ml Milch und 40 g Erythrit nach Packungsangabe kochen und mit Frischhaltefolie bedeckt abkühlen lassen. Die Birnen gut abtropfen lassen.',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eier und das restliche Erythrit (110 g) schaumig schlagen, Öl und 150 ml Milch unterrühren, Mehl, Kakao und Backpulver kurz unterrühren.',
            'Den Teig auf ein Blech (30 × 40 cm) mit Backpapier streichen. Den Pudding glatt rühren, in Klecksen daraufsetzen und die Birnenhälften mit der runden Seite nach oben hineinlegen.',
            '25–30 Minuten backen und auskühlen lassen. Die Schokolade schmelzen und in dünnen Streifen über den Kuchen ziehen.'],
  frage='Birne Helene: als Kuchen oder als Dessert mit Eis?', tags='#birnehelene #blechkuchen #schokokuchen #backen #fitmitkev'),
 dict(key='QuarkBroetchen', suess=False, hook='Aus dem Vorrat:', titel=['QUARK-BRÖTCHEN','OHNE HEFE'], portion='pro Stück', anzahl=6, vs=300,
  name='Quark-Brötchen ohne Hefe', menge='6 Stück', emo='🥖',
  zutaten=[Z('250 g','Magerquark','magerquark','quark',250), Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250), Z('1 Stück','Ei','ei','ei',st=1),
           Z('1 Päckchen','Backpulver','backpulver','backpulver',0), Z('1 TL','Salz','salz','salz',0)],
  ex=[], exnut=[],
  intro='Über die Feiertage sind die Läden zu? Diese Brötchen backst du aus dem, was im Vorrat ist: Quark, Mehl, Ei und Backpulver, ganz ohne Hefe und ohne Gehzeit. In 30 Minuten liegen sie warm auf dem Frühstückstisch: {k} kcal und {p} g Eiweiß pro Brötchen.',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Blech mit Backpapier auslegen.',
            'Magerquark, Ei und Salz verrühren. Mehl und Backpulver mischen, dazugeben und zügig zu einem glatten Teig verkneten.',
            'Mit bemehlten Händen 6 Brötchen formen, auf das Blech setzen und kreuzweise einschneiden.',
            '20–25 Minuten goldbraun backen und kurz abkühlen lassen.'],
  frage='Brötchen an den Feiertagen: selbst gebacken oder vom Vortag aufgebacken?', tags='#brötchen #ohnehefe #frühstück #vorrat #fitmitkev'),
]
ALLE={r['key']:r for r in R}
if __name__=='__main__':
    for r in R:
        m=macros4(r); print(r['key'],m,'vs',r['vs'],len(r['zutaten']),'Kacheln')
        assert len(r['zutaten'])<=8 and m[0]<r['vs'] and (r['suess'] or m[0]<=500)
