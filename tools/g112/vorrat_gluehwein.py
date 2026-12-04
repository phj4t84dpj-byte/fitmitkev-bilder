# -*- coding: utf-8 -*-
# Vorrat für So 6.12.2026: Glühwein-Skyr-Käsekuchen mit Spekulatius-Boden.
# Kev 4.12.2026, 00:57: „Bitte plan am Wochenende noch ein: Glühwein Skyr Käsekuchen mit Spekulatius Boden, wenn er gut läuft bitte direkt 1 Tag später auch als reel“
# Kev 4.12.2026, 01:04: „Zusätzlich bitte“ → läuft ZUSÄTZLICH zum Glühkirsch-Skyr-Kuchen vom Sa 5.12., 17:00 (der bleibt, wie er eingeplant ist).
# Deshalb braucht dieser Beitrag ein NEUES Foto (kein Bild läuft zweimal). Titel, Schreibschrift, Rezept und Text hat Kev am 4.12. um 01:00 gesehen.
# Vorschlag: So 6.12., 09:00. Neues Board erst zeigen, nach Kevs Go einplanen. Läuft der Kuchen gut, am Tag darauf als Reel (bauen, zeigen, Go).
# Benutzung im Datenmodul des Sonntags (vor suesse.wahl(NEU)):
#   from vorrat_gluehwein import GLUEHWEIN_KAESE, GW_NAME, GW_MENGE, GW_EMO, GW_ORDER; NEU['GluehweinKaese']=GLUEHWEIN_KAESE
from g112_data import Z, BRETT, P_END   # g112_data kennt NUT['gluehwein'] (90 kcal je 100 ml)
GLUEHWEIN_KAESE=dict(key='GluehweinKaese', suess=True, hook='Mit Spekulatius-Boden:', titel=['GLÜHWEIN-SKYR-','KÄSEKUCHEN'], portion='pro Stück', anzahl=8, vs=380,
  zutaten=[Z('750 g','Skyr','skyr','skyr',750), Z('3 Stück','Eier','eier','ei',st=3), Z('1 Päckchen','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',37),
           Z('60 g','Erythrit','erythrit','erythrit',60), Z('1 Glas','Sauerkirschen (350 g abgetropft)','sauerkirschen','sauerkirschen_glas',350),
           Z('4 Stück','Spekulatius (Boden)','spekulatius','spekulatius',st=4), Z('200 ml','Glühwein (oder Kirschsaft)','rotwein','gluehwein',200), Z('20 g','Speisestärke','speisestaerke','speisestaerke',20)],
  ex=['1 TL Zimt','1 Sternanis'], exnut=[],
  intro='Glühwein trifft Käsekuchen: cremiger Skyr-Käsekuchen auf Spekulatius-Boden, obendrauf Kirschen in Glühwein mit Zimt. {k} kcal und {p} g Eiweiß pro Stück statt 380 für ein Stück Kirsch-Käsekuchen vom Bäcker! Ohne Alkohol geht es genauso mit Kirschsaft oder Kinderpunsch.',
  schritte=['4 Spekulatius fein zerbröseln, mit 1 EL Skyr verkneten und als dünnen Boden in eine Springform (20 cm) mit Backpapier drücken.',
            'Skyr, Eier, Puddingpulver und Erythrit glatt rühren und auf den Boden füllen. Bei 170 °C Ober-/Unterhitze 50 Minuten backen, im Ofen abkühlen lassen und mindestens 3 Stunden kalt stellen.',
            'Glühwein mit Zimt und Sternanis aufkochen, den Sternanis herausnehmen. Stärke mit 3 EL kaltem Wasser verrühren, einrühren und 1 Minute köcheln. Kirschen unterheben und abkühlen lassen.',
            'Die Glühwein-Kirschen kurz vor dem Servieren auf dem kalten Kuchen verteilen.'],
  frage='Glühwein: rot, weiß oder lieber Kinderpunsch?', tags='#käsekuchen #glühwein #skyrkuchen #spekulatius #fitmitkev',
  # Neues Foto, bewusst anders als das Sa-Foto (dort: weiße Tortenplatte): hier auf dem Holzbrett, Soße läuft am Rand herunter, Spekulatius daneben.
  # Im Bild darf nur liegen, was im Rezept steht: Spekulatius (dünn, flach, rechteckig, mit Relief), Zimtstange, Sternanis.
  prompt="A small tall round baked skyr cheesecake, about 20 cm wide,"+BRETT+"the top covered with a thick glossy layer of dark red sour cherries in dark red mulled wine sauce, a little sauce running down the side, one slice cut out and lying on a small white plate in front of the board clearly showing from the side the thin brown speculoos crust at the bottom and the creamy white filling, three thin flat rectangular speculoos biscuits with relief pattern, one cinnamon stick and one star anise lying next to the plate, plain and simple, nothing else on the board."+P_END)
GW_NAME='Glühwein-Skyr-Käsekuchen mit Spekulatius-Boden'; GW_MENGE='8 Stücke, Springform 20 cm'; GW_EMO='😍'
GW_ORDER=[0,5,7,4,2,3,1,6]   # Kachel-Reihenfolge fürs Board (4.12., 08:40 mit dem neuen Foto und der Zucker-Zeile geprüft): neben dem Titel nur kurze Etiketten, „Eier“ in der Pfeil-Reihe
# Gerechnet am 4.12.: 190 kcal und 14 g Eiweiß pro Stück, mit Zucker 210 kcal.
