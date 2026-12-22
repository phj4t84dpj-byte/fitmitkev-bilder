# -*- coding: utf-8 -*-
# G134 – Do 24.12.2026 (Heiligabend), Hauptseite: 19 Rezept-Boards im NEUEN Raster ab 24.12. (16:50 = MW31 „Tausch-Tricks 6: Torten und Cremes“).
# Treffer-Kalender: Marmorkuchen-Bowl (10:30), Döner-Kartoffeln (11:55), Pudding-Streuselkuchen (09:05). Imbiss: Döner-Kartoffeln, Schaschlik (neu), Zwiebel-Sahne-Schnitzel.
# Zugesagt: Entenbrust mit Rotkohl und Kloß (12:35, bis 500 kcal). Buch 19:45: Würzfleisch überbacken (Festtagsküche in leicht).
# Neu: Maxi-King-Bowl, Skyr-Brot ohne Hefe, Himbeertraum, Becherkuchen, Sachertorte (TEST), Apfel im Schlafrock (USA-TEST: 3 Zutaten), Rehrücken-Kuchen, Schaschlik,
#   Cappuccino-Kuchen, Zupfkuchen-Bowl, Rosenkuchen, Nusstorte, Möhrenkuchen.
# Regeln: ab 24.12. kein Plätzchen, kein Diät-Ton 24.–26.12., Bowls/Imbiss/Herzhaftes nur bis 18:15 (außer Buch), lange Zeiten nie hervorheben.
import sys, os, importlib.util
sys.dont_write_bytecode=True
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
SERIE='G134'
NUT.setdefault('entenbrust',(130,19.5,0,5.5)); NUT.setdefault('blaetterteig_light',(358,5.9,36,21))
_META={}
def _rep(mod,key,hook=None,prompt=None,datei=None,**kw):
    f=datei or f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(f'{mod}_data_rep_{key}',f); m=importlib.util.module_from_spec(sp)
    sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=list(m.ALLE.values()) if hasattr(m,'ALLE') else (m.R if hasattr(m,'R') else list(m.NEU.values()))
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex'])
    for z in r['zutaten']: z.pop('_wahl',None)
    if hook: r['hook']=hook
    r['rep']=mod
    if prompt: r['prompt']=prompt+P_END
    r.update(kw); r.setdefault('kurz',['–','–','–'])
    for x in ('fb','n','hinweis'): r.pop(x,None)
    _META[key]={a:(getattr(m,a,{}) or {}).get(key) for a in ('NAME','MENGE','EMO')}
    for a,b in (('name','NAME'),('menge','MENGE'),('emo','EMO')):
        if r.get(a): _META[key][b]=r[a]
    return r
FORM=" seen from above at a 45 degree angle, the whole dish fully visible with empty table space left and right of it, "
_BOWL="A single portion in a small rectangular white ceramic baking dish with two small handles, seen from above at a 45 degree angle, the whole dish with both handles fully visible with empty table space left and right of it, "
_BL='Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech (30 × 40 cm) mit Backpapier auslegen.'
NEU=dict(
 MaxiKingBowl=dict(key='MaxiKingBowl', suess=True, hook='Nur für dich:', titel=['MAXI-KING-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=545,
  zutaten=[Z('25 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',25), Z('150 g','Skyr','skyr','skyr',150), Z('1 Stück','Ei','ei','ei',st=1), Z('30 g','Frischkäse light','frischkaese_light','frischkaese',30),
           Z('15 g','Datteln (weich)','datteln','datteln',15), Z('8 g','Zartbitterschokolade','zartbitterschokolade','schokolade',8), Z('6 g','Haselnüsse','haselnuesse','haselnuesse',6), Z('10 g','Erythrit','erythrit','erythrit',10)],
  ex=['½ TL Backpulver','1 EL Milch'], exnut=[[7,0.5,0.7,0.2]],
  intro='Karamell, Haselnuss und Milchcreme unter knackiger Schokolade: Den Riegel aus dem Kühlregal gibt es hier als Bowl nur für dich. Unten ein weicher Haferkuchen, darüber Karamell aus Datteln, dann die Milchcreme und obendrauf eine dünne Schokodecke mit Haselnüssen: {k} kcal und {p} g Eiweiß die ganze Bowl statt 545 für drei Riegel!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Haferflocken, 80 g Skyr, Ei, 5 g Erythrit und Backpulver verrühren, in eine kleine gefettete Auflaufform (15 × 10 cm) geben und 18 Minuten backen.',
            'Die Datteln 5 Minuten in heißem Wasser einweichen, abgießen, mit 1 EL Milch fein pürieren und auf den Kuchen streichen. Das schmeckt wie Karamell.',
            '70 g Skyr mit dem Frischkäse und 5 g Erythrit glatt rühren und darauf verteilen.',
            'Die Schokolade schmelzen, dünn darüberlaufen lassen und die gehackten Haselnüsse daraufstreuen. 10 Minuten kalt stellen, dann knackt die Decke beim Löffeln.'],
  frage='Maxi King, Milchschnitte oder Pingui: Was lag bei euch im Kühlschrank?', tags='#maxiking #bowl #nurfürdich #haselnuss #fitmitkev', name='Maxi-King-Bowl nur für dich', menge='1 Portion, Auflaufform 15 × 10 cm', emo='😍',
  prompt=_BOWL+"a golden baked oat cake inside, on top of it a thin layer of caramel brown date caramel, then a thick layer of smooth white milk cream, covered with a thin glossy brown chocolate shell sprinkled with chopped roasted hazelnuts, one front corner spooned out clearly showing the layers: light cake, caramel, thick white cream and the thin dark chocolate shell on top, exactly one plain teaspoon in the dish."),
 SkyrBrot=dict(key='SkyrBrot', suess=False, hook='Falls das Brot ausgeht:', titel=['SKYR-BROT','OHNE HEFE'], portion='pro Scheibe', anzahl=16, vs=190,
  zutaten=[Z('350 g','Dinkelmehl','dinkelmehl','dinkelmehl',350), Z('100 g','Zarte Haferflocken','zarte_haferflocken','haferflocken',100), Z('500 g','Skyr','skyr','skyr',500), Z('2 Stück','Eier','eier','ei',st=2),
           Z('30 g','Kürbiskerne','kuerbiskerne','kuerbiskerne',30), Z('1 Pck.','Backpulver','backpulver','backpulver',0), Z('2 TL','Salz','salz','salz',0)],
  ex=['1 TL Brotgewürz, wer mag'], exnut=[],
  intro='Drei Tage haben die Läden zu, und am zweiten Feiertag ist das Brot alle? Dann backst du dir dieses hier: Skyr, Mehl und Haferflocken verrühren, ab in die Kastenform, fertig. Keine Hefe, kein Kneten, keine Gehzeit. Außen knusprig, innen saftig: {k} kcal und {p} g Eiweiß pro Scheibe statt 190 für eine Scheibe Körnerbrot mit Butter, die nur 5 g Eiweiß hat!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Kastenform (30 cm) mit Backpapier auslegen.',
            'Mehl, Haferflocken, Backpulver und Salz mischen. Skyr und Eier zugeben und mit einem Löffel zu einem festen, klebrigen Teig verrühren.',
            'In die Form füllen, die Oberfläche mit nassen Händen glatt streichen, längs einschneiden und mit den Kürbiskernen bestreuen.',
            '50–55 Minuten backen. Klingt das Brot beim Klopfen auf den Boden hohl, ist es fertig. Vor dem Anschneiden auskühlen lassen.'],
  frage='Frühstück an den Feiertagen: Brot oder Brötchen?', tags='#brotbacken #ohnehefe #frühstück #skyr #fitmitkev', name='Skyr-Brot ohne Hefe', menge='16 Scheiben, Kastenform 30 cm', emo='🍞',
  prompt="A rustic golden brown loaf of bread baked in a loaf pan lying on a wooden cutting board"+FORM.replace('dish','board')+"crusty surface with one long split on top, sprinkled with green pumpkin seeds, three slices cut off and fanned out in front showing a moist soft light brown crumb with small oat flakes, a small white bowl with white cream cheese and a plain butter knife beside the board."),
 Himbeertraum=dict(key='Himbeertraum', suess=True, hook='Das Festtags-Dessert:', titel=['HIMBEER-','TRAUM'], portion='pro Portion', anzahl=8, vs=340,
  zutaten=[Z('400 g','Himbeeren (TK)','himbeeren','himbeeren',400), Z('500 g','Skyr','skyr','skyr',500), Z('250 g','Magerquark','magerquark','quark',250), Z('100 g','Schlagsahne','sahne','sahne',100),
           Z('50 g','Erythrit','erythrit','erythrit',50), Z('1 TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['2 EL brauner Zucker (30 g)'], exnut=[[120,0,30,0]],
  intro='Noch kein Dessert für heute Abend? Himbeertraum kennt fast jeder von Familienfeiern: unten gefrorene Himbeeren, darüber eine dicke Vanillecreme und obendrauf brauner Zucker, der beim Kaltstellen wie Karamell wird. In 10 Minuten geschichtet und ganz ohne Backen: {k} kcal und {p} g Eiweiß pro Portion statt 340 mit Mascarpone und viel Sahne!',
  schritte=['Skyr, Magerquark, Erythrit und Vanille glatt rühren. Die Sahne steif schlagen und unterheben.',
            'Die gefrorenen Himbeeren in einer Auflaufform (20 × 30 cm) verteilen. Auftauen ist nicht nötig, das passiert im Kühlschrank.',
            'Die Creme darauf glatt streichen und den braunen Zucker gleichmäßig darüberstreuen.',
            'Mindestens 4 Stunden kalt stellen. Der Zucker löst sich dabei zu kleinen Karamell-Seen auf, und die Himbeeren geben ihren Saft ab.'],
  frage='Nachtisch an Heiligabend: schon fertig oder noch keine Idee?', tags='#himbeertraum #dessert #weihnachtsdessert #ohnebacken #fitmitkev', name='Himbeertraum ohne Backen', menge='8 Portionen, Auflaufform 20 × 30 cm', emo='😍',
  prompt="A rectangular white ceramic baking dish with a layered no-bake raspberry quark dessert"+FORM+"the top is thick smooth white vanilla cream with small melted caramel brown sugar spots, a few whole red raspberries lying in the middle, one portion scooped out onto a small white plate in front clearly showing a layer of dark red juicy raspberries under the thick white cream, a plain spoon beside the plate, no glasses, no jars."),
 PuddingStreusel=_rep('g118','PuddingStreusel',hook='Wie vom Bäcker:'),
 Becherkuchen=dict(key='Becherkuchen', suess=True, hook='Ganz ohne Waage:', titel=['BECHERKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=270,
  zutaten=[Z('1 Becher','Skyr (150 g)','skyr','skyr',150), Z('3 Becher','Dinkelmehl (270 g)','dinkelmehl','dinkelmehl',270), dict(Z('1 Becher','Erythrit oder ¾ B. Zucker','erythrit','erythrit',130),_wahl=True), Z('½ Becher','Neutrales Öl (75 ml)','oel','oel',69),
           Z('½ Becher','Milch (plus 2 EL)','milch','milch',105), Z('4 Stück','Eier','eier','ei',st=4), Z('1 Becher','Mandelblättchen (65 g)','mandelblaettchen','mandelblaettchen',65), Z('2 EL','Honig','honig','honig',40)],
  ex=['2 EL Butter (30 g)','1 Päckchen Backpulver','1 TL Vanilleextrakt'], exnut=[[222,0.2,0.2,24.6]],
  intro='Becherkuchen ist der Kuchen für alle, die keine Waage haben: Der leere Skyr-Becher misst Mehl, Erythrit, Öl und Milch ab, mehr braucht es nicht. Unten fluffiger Rührteig, obendrauf Mandelblättchen mit Honig, die im Ofen knusprig werden: {k} kcal pro Stück statt 270 mit Sahne und viel Butter!',
  schritte=[_BL+' Den Skyr-Becher (150 g) leeren, ausspülen und abtrocknen: Er ist ab jetzt dein Messbecher. Kein kleiner Becher da? Eine Tasse mit 150 ml geht genauso.',
            'Eier mit Erythrit 3 Minuten schaumig schlagen. Skyr, Öl, Milch und Vanille unterrühren, dann Mehl und Backpulver kurz unterheben.',
            'Den Teig auf dem Blech glatt streichen und 10 Minuten vorbacken.',
            'Inzwischen Butter, Honig und 2 EL Milch aufkochen, die Mandelblättchen unterrühren, auf dem Kuchen verteilen und noch 12–15 Minuten goldbraun backen.'],
  frage='Backt ihr mit Waage oder nach Gefühl?', tags='#becherkuchen #blechkuchen #omasrezepte #mandelkuchen #fitmitkev', name='Becherkuchen vom Blech', menge='20 Stücke, Backblech', emo='🥰',
  prompt="A rectangular golden sheet cake cut into squares on a light wooden board"+FORM.replace('dish','board')+"fluffy pale yellow sponge with a crunchy shiny golden brown layer of flaked almonds on top, one square slice on a small white plate in front clearly showing the fluffy yellow crumb and the thin crunchy almond layer, one small plain white cup filled with flour beside the board."),
 MarmorBowl=_rep('g118','MarmorBowl'),
 Sachertorte=dict(key='Sachertorte', suess=True, hook='Der Klassiker aus Wien:', titel=['SACHERTORTE','IN LEICHT'], portion='pro Stück', anzahl=12, vs=420,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('120 g','Erythrit','erythrit','erythrit',120), Z('180 g','Zartbitterschokolade','zartbitterschokolade','schokolade',180), Z('120 g','Dinkelmehl','dinkelmehl','dinkelmehl',120),
           Z('20 g','Backkakao','backkakao','kakao',20), Z('30 g','Butter','butter','butter',30), Z('150 g','Aprikosenmarmelade','aprikosenmarmelade','aprikosenmarmelade',150), Z('100 g','Skyr','skyr','skyr',100)],
  ex=['60 ml Milch für den Guss','1 TL Backpulver, 1 TL Vanilleextrakt'], exnut=[[28,2,3,0.9]],
  intro='Dunkler Schokoladenkuchen, eine Schicht Aprikosenmarmelade und ein Guss, der glänzt wie im Café in Wien: Die Sachertorte macht auf jeder Kaffeetafel Eindruck. Am Vortag gebacken, ist sie sogar noch saftiger. Skyr ersetzt bei mir den größten Teil der Butter: {k} kcal und {p} g Eiweiß pro Stück statt 420 für das Original!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (24 cm) mit Backpapier auslegen. 80 g Schokolade mit der Butter schmelzen und etwas abkühlen lassen.',
            'Die Eier trennen. Das Eiweiß mit 60 g Erythrit steif schlagen. Eigelb, 60 g Erythrit und Vanille cremig rühren, Schokolade und Skyr unterrühren. Mehl, Kakao und Backpulver mischen und abwechselnd mit dem Eischnee unterheben.',
            'In die Form füllen, 35–40 Minuten backen (Stäbchenprobe) und auskühlen lassen. Einmal waagerecht durchschneiden, mit 100 g Marmelade füllen und die Torte außen mit der restlichen Marmelade dünn bestreichen.',
            '100 g Schokolade mit der Milch schmelzen, über die Torte gießen und glatt verstreichen. Mindestens 1 Stunde kalt stellen und in 12 Stücke schneiden.'],
  frage='Sachertorte: mit Schlagsahne oder pur?', tags='#sachertorte #schokotorte #weihnachtskaffee #torte #fitmitkev', name='Sachertorte in leicht', menge='12 Stücke, Springform 24 cm', emo='🤤',
  prompt="A whole round chocolate torte (Sachertorte style) on a round white cake plate"+FORM.replace('dish','plate')+"smooth glossy dark chocolate glaze all over, one slice cut out and lying on a small white plate in front clearly showing dark chocolate sponge with one thin bright orange apricot jam layer in the middle and the glossy glaze on top, a plain fork beside the small plate, no writing on the cake, no chocolate seal."),
 DoenerKartoffeln=_rep('g118','DoenerKartoffeln'),
 EntenbrustRotkohl=dict(key='EntenbrustRotkohl', suess=False, hook='Für den 1. Feiertag:', titel=['ENTENBRUST MIT','ROTKOHL & KLOSS'], portion='pro Portion', anzahl=4, vs=1000,
  zutaten=[Z('600 g','Entenbrust (ohne Haut)','entenbrust','entenbrust',600), Z('600 g','Kloßteig (Kühlregal)','kartoffelkloesse','kloesse',600), Z('500 g','Rotkohl (Glas)','rotkohl','rotkohl',500), Z('1 Stück','Apfel','apfel','apfel',st=1),
           Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('400 ml','Geflügelbrühe','huehnerbruehe','bruehe',400), Z('1 EL','Tomatenmark','tomatenmark','tomatenmark',20), Z('1 TL','Honig','honig','honig',10)],
  ex=['1 EL Speisestärke','1 TL Öl','Salz, Pfeffer, etwas Thymian, Petersilie zum Bestreuen'], exnut=[[35,0,8.6,0],[45,0,0,5]],
  intro='Am Sonntag habt ihr mir geschrieben, was bei euch an den Feiertagen auf den Tisch kommt, und Ente war weit vorne dabei. Hier ist mein Teller dazu: saftige Entenbrust, Rotkohl mit Apfel, zwei Klöße und eine dunkle Soße. {k} kcal und {p} g Eiweiß pro Portion statt rund 1.000 mit Haut, Gänseschmalz und Sahnesoße!',
  schritte=['Den Rotkohl mit dem geriebenen Apfel erwärmen und 15 Minuten leise köcheln lassen. Aus dem Kloßteig 8 kleine Klöße formen und in siedendem Salzwasser 20 Minuten ziehen lassen, nicht kochen.',
            'Den Ofen auf 160 °C Ober-/Unterhitze vorheizen. Die Entenbrust salzen und pfeffern, im heißen Öl von jeder Seite 3 Minuten anbraten und im Ofen 12–15 Minuten fertig garen (Kerntemperatur mindestens 70 °C).',
            'In der Pfanne die gewürfelte Zwiebel anbraten, Tomatenmark und Honig kurz mitrösten, mit der Brühe ablöschen, Thymian zugeben und 5 Minuten köcheln. Die Stärke in 2 EL kaltem Wasser anrühren und die Soße damit binden.',
            'Das Fleisch 5 Minuten ruhen lassen, in Scheiben schneiden und mit Rotkohl, Klößen und Soße anrichten.'],
  frage='Klöße: aus dem Kühlregal oder selbst gemacht?', tags='#entenbrust #rotkohl #klöße #weihnachtsessen #fitmitkev', name='Entenbrust mit Rotkohl und Kloß', menge='4 Portionen', emo='🎄',
  prompt="A large round white plate"+FORM.replace('dish','plate')+"with thick slices of juicy roasted duck breast without skin, browned outside and slightly pink inside, two round shiny pale potato dumplings, a generous portion of dark purple braised red cabbage, glossy dark brown gravy poured over the meat and around the dumplings, a small white jug with more dark gravy beside the plate."),
 ApfelSchlafrock=dict(key='ApfelSchlafrock', suess=True, hook='Aus nur 3 Zutaten:', titel=['APFEL IM','SCHLAFROCK'], portion='pro Stück', anzahl=4, vs=490,
  zutaten=[Z('4 Stück','Äpfel (klein)','aepfel','apfel',480), Z('1 Rolle','Blätterteig light (275 g)','blaetterteig','blaetterteig_light',275), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=['etwas Milch zum Bestreichen','etwas Puder-Erythrit oder Puderzucker zum Bestäuben'], exnut=[],
  intro='Ein ganzer Apfel, eingepackt in goldbraunen Blätterteig: Apfel im Schlafrock gab es bei Oma, wenn es im Haus nach Zimt duften sollte. Du brauchst nur Äpfel, Blätterteig und Zimt. Innen wird der Apfel weich wie ein Bratapfel, außen bleibt der Teig knusprig: {k} kcal pro Stück statt 490 mit Butter-Blätterteig, Marzipan und Vanillesoße!',
  schritte=['Den Ofen auf 190 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
            'Die Äpfel schälen und das Kerngehäuse mit einem Apfelausstecher entfernen. Außen und innen mit Zimt bestreuen.',
            'Den Blätterteig in 4 Rechtecke schneiden. Je einen Apfel in die Mitte setzen, die Ecken nach oben ziehen und über dem Apfel fest zusammendrücken.',
            'Mit etwas Milch bestreichen und 30 Minuten goldbraun backen. Kurz abkühlen lassen, bestäuben und warm essen.'],
  frage='Apfel im Schlafrock: Kennt ihr den noch von früher?', tags='#apfelimschlafrock #blätterteig #3zutaten #omasrezepte #fitmitkev', name='Apfel im Schlafrock aus 3 Zutaten', menge='4 Stück', emo='🍎',
  prompt="A round white plate"+FORM.replace('dish','plate')+"with three whole apples baked in golden brown crispy puff pastry, the pastry corners gathered and pinched together on top of each apple like a little parcel, dusted with a little powdered sugar, one of them cut open in front clearly showing the soft baked apple with brown cinnamon inside the crispy pastry, two cinnamon sticks beside the plate."),
 Rehruecken=dict(key='Rehruecken', suess=True, hook='Wer hat die Form noch?', titel=['REHRÜCKEN-','KUCHEN'], portion='pro Scheibe', anzahl=14, vs=340,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('100 g','Erythrit','erythrit','erythrit',100), Z('100 g','Gemahlene Mandeln','gemahlene_mandeln','mandeln',100), Z('100 g','Dinkelmehl','dinkelmehl','dinkelmehl',100),
           Z('20 g','Backkakao','backkakao','kakao',20), Z('150 g','Skyr','skyr','skyr',150), Z('80 g','Zartbitterschokolade','zartbitterschokolade','schokolade',80), Z('25 g','Mandelstifte','mandeln','mandeln',25)],
  ex=['40 ml neutrales Öl','3 EL Milch für den Guss','1 TL Backpulver, 1 TL Zimt'], exnut=[[330,0,0,36.7],[21,1.5,2.2,0.7]],
  intro='Rehrücken ist hier kein Braten, sondern einer der schönsten Kuchen aus Omas Backbuch: saftiger Schoko-Mandel-Teig aus der geriffelten Form, glänzender Guss und Mandelstifte in Reihen obendrauf. Skyr statt Butter hält ihn saftig: {k} kcal und {p} g Eiweiß pro Scheibe statt 340 nach altem Rezept!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen. Eine Rehrückenform (30 cm) fetten und mit Mehl ausstäuben. Eine Kastenform geht genauso.',
            'Eier mit Erythrit 4 Minuten schaumig schlagen, Skyr und Öl unterrühren. Mehl, gemahlene Mandeln, Kakao, Zimt und Backpulver mischen und unterheben.',
            'In die Form füllen und 35–40 Minuten backen (Stäbchenprobe). 10 Minuten ruhen lassen, stürzen und auskühlen lassen.',
            'Die Schokolade mit der Milch schmelzen, über den Kuchen gießen und die Mandelstifte in Reihen hineinstecken.'],
  frage='Rehrücken-Form: Habt ihr noch eine im Schrank?', tags='#rehrücken #schokokuchen #omasrezepte #weihnachtskaffee #fitmitkev', name='Rehrücken-Kuchen mit Mandeln', menge='14 Scheiben, Rehrückenform 30 cm', emo='🤎',
  prompt="A long half-cylinder shaped ribbed chocolate almond loaf cake (German Rehrücken cake) on a long white serving plate"+FORM.replace('dish','plate')+"covered with smooth glossy dark chocolate glaze, with neat rows of pale slivered almonds sticking out of the top, the front end cut off showing a moist dark brown chocolate almond crumb, one arched slice lying flat in front on the plate."),
 Schaschlik=dict(key='Schaschlik', suess=False, hook='Wie von der Bude:', titel=['SCHASCHLIK','MIT POMMES'], portion='pro Portion', anzahl=4, vs=950,
  zutaten=[Z('600 g','Schweinefilet','schweinefilet','schweinefilet',600), Z('800 g','Kartoffeln','kartoffeln','kartoffeln',800), Z('2 Stück','Rote Paprika','rote_paprika','paprika_st',st=2), Z('2 Stück','Zwiebeln','zwiebeln','zwiebel',st=2),
           Z('400 g','Passierte Tomaten','passierte_tomaten','tomaten',400), Z('2 EL','Tomatenmark','tomatenmark','tomatenmark',40), Z('1 EL','Honig','honig','honig',20), Z('1 EL','Currypulver','currypulver','curry',0)],
  ex=['2 EL Öl','2 EL Essig, 1 EL Paprikapulver, Chili nach Geschmack','Salz, Pfeffer, 8 Holzspieße'], exnut=[[180,0,0,20]],
  intro='Schaschlik in würziger Soße, dazu knusprige Pommes: Dafür hat man früher gern an der Bude angehalten. Zu Hause nehme ich mageres Schweinefilet statt Nacken und Speck, und die Pommes kommen aus dem Ofen. Die Soße schmeckt trotzdem wie vom Imbiss: {k} kcal und {p} g Eiweiß pro Portion statt 950 an der Bude!',
  schritte=['Den Ofen auf 220 °C Ober-/Unterhitze vorheizen. Die Kartoffeln in Stifte schneiden, mit 1 EL Öl und Salz mischen und auf einem Blech mit Backpapier 30–35 Minuten knusprig backen, einmal wenden.',
            'Das Filet in 3 cm große Würfel schneiden, Paprika und Zwiebeln in Stücke. Abwechselnd auf 8 Spieße stecken, salzen und pfeffern.',
            'Die Spieße in 1 EL Öl rundum 5 Minuten scharf anbraten und herausnehmen. Tomatenmark, Curry- und Paprikapulver in der Pfanne kurz anrösten, passierte Tomaten, Essig, Honig und 150 ml Wasser einrühren.',
            'Die Spieße zurück in die Soße legen und zugedeckt 10–12 Minuten leise köcheln lassen. Mit den Pommes servieren.'],
  frage='Schaschlik: lieber mild oder richtig scharf?', tags='#schaschlik #imbiss #ofenpommes #einfacherezepte #fitmitkev', name='Schaschlik mit Ofen-Pommes', menge='4 Portionen, 8 Spieße', emo='😋',
  prompt="A large oval white plate"+FORM.replace('dish','plate')+"with three wooden skewers of browned pork cubes, red bell pepper pieces and onion pieces covered in thick glossy dark red-brown curry tomato sauce, beside them a big pile of golden crispy oven-baked french fries, some of the sauce pooling on the plate, a small white bowl with more of the red-brown sauce beside the plate."),
 CappuccinoKuchen=dict(key='CappuccinoKuchen', suess=True, hook='Zum Festtagskaffee:', titel=['CAPPUCCINO-','KUCHEN'], portion='pro Stück', anzahl=20, vs=290,
  zutaten=[Z('4 Stück','Eier','eier','ei',st=4), Z('160 g','Erythrit','erythrit','erythrit',160), Z('200 g','Dinkelmehl','dinkelmehl','dinkelmehl',200), Z('150 ml','Starker Kaffee','espresso','espresso',150),
           Z('650 g','Skyr','skyr','skyr',650), Z('250 g','Magerquark','magerquark','quark',250), Z('20 g','Backkakao','backkakao','kakao',20), Z('45 ml','Neutrales Öl','oel','oel',41)],
  ex=['1 Päckchen Backpulver','1 Päckchen Sofort-Gelatine'], exnut=[],
  intro='Für alle, die zum Kaffee am liebsten noch mehr Kaffee mögen: ein saftiger Boden mit starkem Kaffee, darauf eine dicke helle Creme wie Milchschaum und etwas Kakao darübergestäubt. Ein ganzes Blech für die Kaffeetafel an den Feiertagen: {k} kcal und {p} g Eiweiß pro Stück statt 290 mit Sahne!',
  schritte=[_BL,
            'Eier mit 110 g Erythrit 3 Minuten schaumig schlagen. 150 g Skyr, Öl und den abgekühlten Kaffee unterrühren. Mehl, 15 g Kakao und Backpulver kurz unterheben, auf das Blech streichen und 18 Minuten backen. Auskühlen lassen.',
            '500 g Skyr, Magerquark und 50 g Erythrit glatt rühren, die Sofort-Gelatine einrühren und die Creme auf den Boden streichen.',
            '1 Stunde kalt stellen, mit 5 g Kakao bestäuben und in 20 Stücke schneiden.'],
  frage='Kaffee: schwarz, mit Milch oder Cappuccino?', tags='#cappuccino #blechkuchen #kaffeekuchen #weihnachtskaffee #fitmitkev', name='Cappuccino-Kuchen vom Blech', menge='20 Stücke, Backblech', emo='☕',
  prompt="A rectangular sheet cake cut into squares on a light wooden board"+FORM.replace('dish','board')+"a moist medium brown coffee sponge base with a thick smooth white cream layer on top, evenly dusted with fine brown cocoa powder, one square slice on a small white plate in front clearly showing the brown sponge and the thick white cream, a few roasted coffee beans beside the board."),
 ZupfkuchenBowl=dict(key='ZupfkuchenBowl', suess=True, hook='Nur für dich:', titel=['ZUPFKUCHEN-','BOWL'], portion='die ganze Bowl', anzahl=1, vs=700,
  zutaten=[Z('160 g','Skyr','skyr','skyr',160), Z('1 Stück','Ei','ei','ei',st=1), Z('25 g','Dinkelmehl','dinkelmehl','dinkelmehl',25), Z('8 g','Backkakao','backkakao','kakao',8),
           Z('8 g','Butter (weich)','butter','butter',8), Z('10 g','Vanillepudding-Pulver','vanillepudding_pulver','puddingpulver',10), Z('20 g','Erythrit','erythrit','erythrit',20), Z('½ TL','Vanilleextrakt','vanilleextrakt','vanille',0)],
  ex=['1 Prise Backpulver'], exnut=[],
  intro='Russischer Zupfkuchen als kleine Form nur für dich: unten dunkler Schokoteig, darüber cremige Käsekuchen-Masse und obendrauf die gezupften Schokostückchen, an denen ihn jeder erkennt. Warm gelöffelt oder kalt aus dem Kühlschrank: {k} kcal und {p} g Eiweiß die ganze Bowl statt 700 für zwei Stücke vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Mehl, Kakao, Butter, 10 g Erythrit, 10 g Skyr und Backpulver mit den Fingern zu einem krümeligen Teig verkneten. Zwei Drittel davon als Boden in eine kleine gefettete Auflaufform (15 × 10 cm) drücken.',
            '150 g Skyr, Ei, Puddingpulver, 10 g Erythrit und Vanille glatt rühren und auf den Boden gießen.',
            'Den restlichen Schokoteig in kleinen Stücken darüberzupfen und 25 Minuten backen. 10 Minuten abkühlen lassen, dann wird die Masse fester.'],
  frage='Zupfkuchen: warm oder kalt aus dem Kühlschrank?', tags='#zupfkuchen #käsekuchen #bowl #nurfürdich #fitmitkev', name='Zupfkuchen-Bowl nur für dich', menge='1 Portion, Auflaufform 15 × 10 cm', emo='🤤',
  prompt=_BOWL+"a creamy pale yellow baked cheesecake filling inside on a thin dark chocolate crust, topped with irregular plucked pieces of dark brown chocolate dough, one front corner spooned out clearly showing the thin dark chocolate base and the thick creamy pale cheesecake layer, exactly one plain teaspoon in the dish."),
 ZwiebelSahne=_rep('g93','ZwiebelSahne',hook='Der Familien-Klassiker:',name='Zwiebel-Sahne-Schnitzel in leicht',menge='4 Portionen, Auflaufform 20 × 30 cm',emo='😋',
  prompt="A rectangular white ceramic baking dish"+FORM+"filled with thin golden brown breaded chicken schnitzel fillets baked in a thick creamy white onion sauce with many soft translucent golden onion rings and small pink ham cubes, the sauce lightly browned on top, one schnitzel with onion rings and creamy sauce already served on a white plate in front next to a portion of loose white rice, a plain fork beside the plate."),
 WuerzfleischBuch=dict(key='WuerzfleischBuch', suess=False, hook='1 von 37 aus meinem Buch:', titel=['WÜRZFLEISCH','ÜBERBACKEN'], portion='pro Portion', anzahl=4, vs=550, fix=(290,44,None,None),
  zutaten=[Z('600 g','Hähnchenbrust','haehnchenbrust','haehnchen',600), Z('250 g','Champignons','champignons','champignons',250), Z('1 Stück','Zwiebel','zwiebel','zwiebel',st=1), Z('250 ml','Gemüsebrühe','gemuesebruehe','bruehe',250),
           Z('200 ml','Kochcreme (7 % Fett)','kochsahne','kochsahne',200), Z('1 EL','Speisestärke','speisestaerke','speisestaerke',10), Z('1 Stück','Zitrone','zitrone','zitrone',0), Z('80 g','Reibekäse light','reibekaese_light','reibekaese',80)],
  ex=['1 TL Öl, Salz, Pfeffer, Paprikapulver','1 EL Worcestersauce'], exnut=[],
  intro='Zartes Hähnchen in cremiger Soße, mit Käse überbacken und mit einem Spritzer Zitrone. Mit Kochcreme statt Sahne.',
  schritte=['Hähnchenbrust in kleine Würfel schneiden. Zwiebel würfeln, Champignons in Scheiben schneiden.',
            'Hähnchen in einer Pfanne mit 1 TL Öl anbraten, Zwiebel und Champignons 5 Minuten mitbraten. Mit Brühe ablöschen, Kochcreme einrühren und 5 Minuten köcheln.',
            'Mit Stärke binden und mit Salz, Pfeffer, Paprikapulver, 1 EL Worcestersauce und 1 EL Zitronensaft abschmecken.',
            'In 4 Förmchen füllen, mit Käse bestreuen und bei 220 °C Oberhitze 8–10 Minuten goldbraun überbacken. Mit Zitronenspalten servieren.'],
  frage='Würzfleisch: Kennt ihr das noch aus der Gaststätte?', tags='#würzfleisch #überbacken #ostalgie #weihnachtsessen #fitmitkev', name='Würzfleisch überbacken', menge='4 Förmchen', emo='🧀',
  prompt="Four small round white ceramic ramekins standing close together, seen from above at a 45 degree angle, all four ramekins fully visible with empty table space left and right of them, filled with creamy chicken and mushroom ragout under a golden brown bubbling melted cheese crust, the front ramekin opened with a plain spoon clearly showing tender white chicken cubes and mushroom slices in a creamy light sauce, two fresh lemon wedges beside the ramekins."),
 Rosenkuchen=dict(key='Rosenkuchen', suess=True, hook='Mit Nussfüllung:', titel=['ROSENKUCHEN','OHNE HEFE'], portion='pro Stück', anzahl=12, vs=400,
  zutaten=[Z('350 g','Dinkelmehl','dinkelmehl','dinkelmehl',350), Z('250 g','Skyr','skyr','skyr',250), Z('1 Stück','Ei','ei','ei',st=1), Z('30 g','Butter (weich)','butter','butter',30),
           Z('100 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',100), Z('100 g','Apfelmus','apfelmus','apfelmus',100), Z('90 g','Erythrit','erythrit','erythrit',90), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=['1 Päckchen Backpulver','2 EL Milch','Guss: 50 g Puder-Erythrit oder Puderzucker und 1–2 TL Zitronensaft'], exnut=[[14,1,1.5,0.5]],
  intro='Ein Kuchen, der aussieht wie ein Strauß Rosen: Der Teig wird mit Nüssen und Zimt aufgerollt, in Scheiben geschnitten und dicht an dicht in die Springform gesetzt. Im Ofen geht jede Schnecke auf wie eine Blüte. Mit Skyr-Teig statt Hefeteig, also ohne Wartezeit: {k} kcal und {p} g Eiweiß pro Stück statt 400 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) fetten.',
            'Mehl, Backpulver und 40 g Erythrit mischen. Skyr, Ei und Butter zugeben, glatt kneten und auf etwas Mehl zu einem Rechteck (30 × 40 cm) ausrollen.',
            'Haselnüsse, Apfelmus, 50 g Erythrit, Zimt und Milch verrühren und auf den Teig streichen. Von der langen Seite aufrollen und in 12 Scheiben schneiden.',
            'Die Scheiben mit der Schnittfläche nach oben in die Form setzen, 30 Minuten goldbraun backen und noch warm mit dem Guss beträufeln.'],
  frage='Rosenkuchen: mit Nuss, Mohn oder Pudding?', tags='#rosenkuchen #nusskuchen #omasrezepte #backen #fitmitkev', name='Rosenkuchen ohne Hefe', menge='12 Stücke, Springform 26 cm', emo='🌹',
  prompt="A round golden brown German rose cake (Rosenkuchen) made of twelve spiral nut rolls baked close together like roses, on a round white cake plate"+FORM.replace('dish','plate')+"visible brown hazelnut cinnamon swirls in each rose, a little thin white icing drizzled over the top, one rose pulled out and lying on a small white plate in front showing the soft layers with brown nut filling."),
 Nusstorte=dict(key='Nusstorte', suess=True, hook='Von Omas Kaffeetafel:', titel=['NUSSTORTE','IN LEICHT'], portion='pro Stück', anzahl=12, vs=450,
  zutaten=[Z('5 Stück','Eier','eier','ei',st=5), Z('140 g','Erythrit','erythrit','erythrit',140), Z('150 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',150), Z('80 g','Dinkelmehl','dinkelmehl','dinkelmehl',80),
           Z('400 g','Skyr','skyr','skyr',400), Z('200 g','Frischkäse light','frischkaese_light','frischkaese',200), Z('12 Stück','Haselnüsse','haselnuesse','haselnuss_st',st=12), Z('20 g','Zartbitterschokolade','zartbitterschokolade','schokolade',20)],
  ex=['1 TL Backpulver','1 Päckchen Sofort-Gelatine','1 TL Vanilleextrakt'], exnut=[],
  intro='Lockerer Nussboden, dicke weiße Creme und auf jedem Stück eine ganze Haselnuss: So kennt man die Nusstorte von den Kaffeetafeln an den Feiertagen. In meiner Creme stecken Skyr und Frischkäse statt drei Becher Sahne: {k} kcal und {p} g Eiweiß pro Stück statt 450!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine Springform (26 cm) mit Backpapier auslegen.',
            'Eier mit 90 g Erythrit 5 Minuten sehr schaumig schlagen. Gemahlene Nüsse, Mehl und Backpulver mischen und vorsichtig unterheben. In die Form füllen, 25–30 Minuten backen und auskühlen lassen.',
            'Skyr, Frischkäse, 50 g Erythrit und Vanille glatt rühren und die Sofort-Gelatine einrühren. Den Boden waagerecht durchschneiden, mit der Hälfte der Creme füllen und mit dem Rest rundum einstreichen.',
            'Die Schokolade raspeln und auf die Mitte streuen, den Rand mit den Haselnüssen belegen. Mindestens 2 Stunden kalt stellen und in 12 Stücke schneiden.'],
  frage='Kaffeetafel: lieber Torte oder lieber Blechkuchen?', tags='#nusstorte #haselnuss #omasrezepte #torte #fitmitkev', name='Nusstorte in leicht', menge='12 Stücke, Springform 26 cm', emo='😍',
  prompt="A round hazelnut cream torte on a round white cake plate"+FORM.replace('dish','plate')+"covered all around in smooth white cream, dark chocolate shavings in the middle and a ring of twelve whole roasted hazelnuts on top near the edge, one slice cut out and lying on a small white plate in front clearly showing two light brown nut sponge layers with a thick white cream filling between them."),
 Moehrenkuchen=dict(key='Moehrenkuchen', suess=True, hook='Auch nach Tagen saftig:', titel=['MÖHRENKUCHEN','VOM BLECH'], portion='pro Stück', anzahl=20, vs=380,
  zutaten=[Z('400 g','Möhren','karotten','karotten',400), Z('4 Stück','Eier','eier','ei',st=4), Z('140 g','Erythrit','erythrit','erythrit',140), Z('250 g','Dinkelmehl','dinkelmehl','dinkelmehl',250),
           Z('100 g','Gemahlene Haselnüsse','gemahlene_haselnuesse','haselnuesse',100), Z('150 g','Skyr','skyr','skyr',150), Z('300 g','Frischkäse light','frischkaese_light','frischkaese',300), Z('2 TL','Zimt','zimt','zimt',0)],
  ex=['60 ml neutrales Öl','1 Päckchen Backpulver'], exnut=[[495,0,0,55]],
  intro='Möhrenkuchen ist der dankbarste Kuchen für die Feiertage: Er wird nicht trocken und schmeckt am nächsten Tag sogar noch besser. Genau richtig, wenn immer mal jemand zum Kaffee vorbeikommt. Viele Möhren und Nüsse im Teig, obendrauf eine Frischkäse-Creme: {k} kcal und {p} g Eiweiß pro Stück statt 380 mit Butter-Frosting!',
  schritte=[_BL+' Die Möhren fein raspeln.',
            'Eier mit 100 g Erythrit 3 Minuten schaumig schlagen, Skyr und Öl unterrühren. Mehl, Haselnüsse, Zimt und Backpulver mischen und mit den Möhren unterheben.',
            'Auf das Blech streichen, 25 Minuten backen und vollständig auskühlen lassen.',
            'Frischkäse mit 40 g Erythrit glatt rühren, auf den Kuchen streichen und in 20 Stücke schneiden.'],
  frage='Gemüse im Kuchen: ja gern oder lieber nicht?', tags='#möhrenkuchen #rüblikuchen #blechkuchen #backen #fitmitkev', name='Möhrenkuchen vom Blech', menge='20 Stücke, Backblech', emo='🥕',
  prompt="A rectangular carrot sheet cake cut into squares on a light wooden board"+FORM.replace('dish','board')+"moist orange-brown crumb with visible orange carrot shreds, a thick smooth white cream cheese topping with a little cinnamon dusted on top, one square slice on a small white plate in front clearly showing the moist carrot crumb and the white topping, two fresh small carrots beside the board."),
)
for _r in NEU.values():
    _r['schritte']=[s.replace('Glasform','Auflaufform').replace('glasform','Auflaufform') for s in _r['schritte']]
    _r['intro']=_r['intro'].replace('Glasform','Auflaufform')
    _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl({k:v for k,v in ALLE.items() if not v.get('fix')})
import json as _j, re as _re
def _alt(mod,key):
    import glob as _g
    for f in [f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_posts.json']+sorted(_g.glob(f'/home/claude/fitmitkev-bilder/tools/{mod}/*posts*.json')):
        if not os.path.exists(f): continue
        for p in _j.load(open(f)):
            if isinstance(p,dict) and p.get('key')==key:
                m=_re.search(r'Zutaten \((.*?)\):',p.get('fc','')); z=p.get('text','').split('\n')[0]
                e=[t for t in z.split() if not _re.search(r'[0-9A-Za-zÄÖÜäöüß]',t) and t not in ('⤵️','–','-')]
                return dict(NAME=p.get('alt'),MENGE=(m.group(1).replace('Glasform','Auflaufform') if m else None),EMO=(e[0] if e else None))
    return {}
for _k,_r in ALLE.items():
    if _r.get('rep') and not all(_META.get(_k,{}).get(a) for a in ('NAME','MENGE','EMO')):
        _a=_alt(_r['rep'],_k)
        for a in ('NAME','MENGE','EMO'):
            if not _META.setdefault(_k,{}).get(a) and _a.get(a): _META[_k][a]=_a[a]
R=list(ALLE.values())
PLURAL={'DoenerKartoffeln'}
NAME={k:(_META.get(k,{}).get('NAME') or v.get('name') or k) for k,v in ALLE.items()}
EMO={k:(_META.get(k,{}).get('EMO') or v.get('emo') or '😍') for k,v in ALLE.items()}
MENGE={k:(_META.get(k,{}).get('MENGE') or v.get('menge') or '') for k,v in ALLE.items()}
ORDER={}
_ob=os.path.join(_D,'order_best.json')
if os.path.exists(_ob): ORDER.update({k:v for k,v in _j.load(open(_ob)).items() if v})
# --- G134: Feinschliff der Wiederholer ---
_m=ALLE['MarmorBowl']; _m['intro']='Marmorkuchen wie bei Oma, nur als warme Bowl für dich allein: hell und dunkel marmoriert, saftig aus Haferflocken und Skyr, in 5 Minuten gerührt und dann ab in den Ofen. Ganz ohne Butter: {k} kcal und {p} g Eiweiß die ganze Bowl statt 650 für zwei Stücke Marmorkuchen vom Bäcker!'
_m['tags']='#marmorkuchen #bowl #nurfürdich #dessert #fitmitkev'
_d=ALLE['DoenerKartoffeln']; _d['tags']='#döner #kartoffeln #vomblech #einfacherezepte #fitmitkev'
_p=ALLE['PuddingStreusel']; _p['tags']='#streuselkuchen #puddingkuchen #blechkuchen #backen #fitmitkev'
_z=ALLE['ZwiebelSahne']; _z['tags']='#schnitzel #zwiebelsahneschnitzel #familienessen #auflauf #fitmitkev'
_z['frage']='Zwiebel-Sahne-Schnitzel: Gab es das bei euch auch auf jeder Feier?'
MENGE.update({'MarmorBowl':'1 Portion, Auflaufform 15 × 10 cm','PuddingStreusel':'12 Stücke, kleines Blech 25 × 35 cm'})
EMO.update({'ZwiebelSahne':'😋','MarmorBowl':'🥰','PuddingStreusel':'🥰','DoenerKartoffeln':'😋'})
for _k in NAME: ALLE[_k]['name']=NAME[_k]
for _r in ALLE.values():
    _w=[t for t in _r["tags"].split() if t!="#fitmitkev"][:4]
    if "#abnehmen" in _w: _w.remove("#abnehmen")
    _r["tags"]=" ".join(_w+["#fitmitkev"])
    assert 4<=len(_r["tags"].split())<=5, (_r["key"],_r["tags"])
for _r in ALLE.values():
    _t=(_r['intro']+' '.join(_r['schritte'])+_r['tags']+_r['hook']).lower()
    assert 'ohne zucker' not in _t and 'zuckerfrei' not in _t and 'abnehm' not in _t and 'usa' not in _t.split() and 'gta' not in _t and 'konditor' not in _t, _r['key']
# Wiederholtes Rezept G118: Satz in Schritt 3 geglättet (Wortlaut „schneiden“ stand dreimal)
_d=ALLE['DoenerKartoffeln']; _d['schritte']=[_s.replace('Den Salat in feine Streifen schneiden, die Tomaten in Spalten schneiden, die Zwiebel in dünne Ringe schneiden.','Den Salat in feine Streifen, die Tomaten in kleine Stücke und die Zwiebel in dünne Ringe schneiden.').replace('Die Kartoffeln in 2 cm große Würfel schneiden','Die Kartoffeln in schmale Spalten schneiden') for _s in _d['schritte']]
assert any('kleine Stücke und die Zwiebel' in _s for _s in _d['schritte']) and any('schmale Spalten' in _s for _s in _d['schritte'])
_SUF=(" Homemade, standing on a light wooden table, behind it a plain warm beige wall with soft golden bokeh fairy lights out of focus, cozy warm Christmas mood, "
 "natural soft warm light, shallow depth of field, professional food photography, realistic, appetizing, slightly imperfect like homemade, already served, no hands, no people, "
 "no text, no packaging, no logos, no fir branches, nothing else on the table, the upper third of the image is plain warm beige background with a few bokeh lights.")
for _k,_r in ALLE.items():
    _r['prompt']=_r['prompt'].replace('glass baking dish','white ceramic baking dish').replace('glass dish','white ceramic dish')
    if 'Homemade, standing' not in _r['prompt']:
        _q=_r['prompt'].rstrip()
        if 'fully visible' not in _q: _q=_q.rstrip('.')+', the whole dish fully visible with empty table space left and right of it.'
        _r['prompt']=_q+_SUF
    assert 'glass' not in _r['prompt'].lower().replace('no glasses','').replace('no glass',''), _k
if __name__=='__main__':
    for k,r in ALLE.items():
        m=macros4(r); t=(r['intro']+' '.join(r['schritte'])).lower()
        fl=[w for w in ('ohne zucker','zuckerfrei','kein zucker','abnehm','glasform','im glas','xylit','usa','amerika','gta','konditor') if w in t]
        print(f"{k:20s} {str(m):22s} vs={r['vs']} {r['portion']:14s} n={r['anzahl']:3} tiles={len(r['zutaten'])} | {NAME[k]} | {MENGE[k]} | {EMO[k]} | hook={r['hook']} | tags={len(r['tags'].split())} {fl or ''}")
        assert len(r['zutaten'])<=8 and (r.get('fix') or m[0]<r['vs']), k
        assert m[0]<=500, k
