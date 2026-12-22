# -*- coding: utf-8 -*-
# Probe-Reels Do 24.12.2026 (Instagram fitmitkevclips), T051–T070: 5 Gerichte × 4 Fassungen (Kev 21.12., 20:05: „5x4 ist super“).
# Neu: je Gericht ZWEI Muse-Rohvideos mit 12 verschiedenen Szenen, damit sich die vier Fassungen wirklich unterscheiden (weniger „Wiederholung“ für Instagram).
# Rezepte und Instagram-Texte, Nährwerte über die gemeinsame Tabelle (NUT). Danach können die Videos auf die Facebook-Hauptseite (nur nach Kevs Go):
#   Quarkbällchen 31.12. · Butter Chicken und Cordon-Bleu-Auflauf ab 30.12. · Kalter Hund mit Kokos ab 28.12. · Donauwelle nur für dich ab 27.12. (jeweils 14 Tage nach dem letzten Lauf).
# Dazu das Reel 14:00 (Facebook + Instagram): Spekulatius-Käsekuchen nur für dich (Rezept G118 vom 10.12.).
# Regel (Kev 22.12., 08:03): lange Zeiten nicht hervorheben, in solchen Fällen die wenigen Kalorien.
import importlib.util, sys, os, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
NUT.setdefault('quark',(70,12,4,0.3)); NUT.setdefault('kokosraspel',(650,7,6,65))
def get(mod,key):
    f=f'{T}{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    src=[]
    for a in ('NEU','ALLE','R'):
        v=getattr(m,a,None)
        if v: src+=list(v.values()) if isinstance(v,dict) else list(v)
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex']); return r
R={}
R['Quarkbaellchen']=dict(key='Quarkbaellchen',titel='Quarkbällchen aus dem Ofen',portion='pro Bällchen',anzahl=12,vs=150,menge='12 Bällchen',
  zutaten=[Z('250 g','Magerquark','','quark',250),Z('1 Stück','Ei','','ei',st=1),Z('150 g','Dinkelmehl','','dinkelmehl',150),Z('60 g','Erythrit','','erythrit',60),Z('2 TL','Backpulver','','backpulver',8),Z('1 TL','Zimt','','zimt',3)],
  ex=[],exnut=[],
  intro='Quarkbällchen wie von der Kirmes, nur aus dem Ofen statt aus dem Fett: innen fluffig, außen in Zimt gewälzt. Sechs Zutaten, eine Schüssel, und perfekt für den Silvesterabend: {k} kcal und {p} g Eiweiß pro Bällchen statt 150 für eins von der Kirmes!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
            'Quark, Ei, Mehl, 40 g Erythrit und Backpulver zu einem weichen Teig verrühren.',
            'Mit zwei Löffeln 12 Bällchen formen, auf das Blech setzen und 15–18 Minuten goldbraun backen (Airfryer: 170 °C, 12 Minuten).',
            'Noch warm in Zimt und 20 g gemahlenem Erythrit wälzen.'],
  hook='Quarkbällchen wie von der Kirmes, nur aus dem Ofen 😍',frage='Quarkbällchen: lieber mit Zimt oder mit Puderzucker?',igtags='#quarkbällchen #silvester #kirmes #backen #fitmitkev',
  sprecher='Quarkbällchen wie von der Kirmes, nur aus dem Ofen. Quark, Ei und Mehl verrühren, Bällchen formen, backen und in Zimt wälzen. Ein Bällchen hat nur {k} Kalorien.')
R['KalterHundKokos']=dict(key='KalterHundKokos',titel='Kalter Hund mit Kokos',portion='pro Scheibe',anzahl=14,vs=320,menge='14 Scheiben, Kastenform 25 cm',
  zutaten=[Z('200 g','Butterkekse','','butterkekse',200),Z('350 g','Skyr','','skyr',350),Z('100 g','Frischkäse light','','frischkaese',100),Z('80 g','Zartbitterschokolade','','schokolade',80),Z('50 g','Kokosraspel','','kokosraspel',50),
           Z('25 g','Backkakao','','kakao',25),Z('60 g','Erythrit','','erythrit',60),Z('50 ml','Milch (1,5 %)','','milch',50)],
  ex=[],exnut=[],
  intro='Kalter Hund kennt jeder vom Kindergeburtstag, hier kommt er mit Kokos: Butterkekse, dunkle Schokocreme und helle Kokoscreme, Schicht für Schicht in der Kastenform. Ganz ohne Backen und mit Skyr statt Kokosfett: {k} kcal und {p} g Eiweiß pro Scheibe statt 320 für das Original!',
  schritte=['Die Schokolade mit der Milch über dem Wasserbad schmelzen und kurz abkühlen lassen. 200 g Skyr, Kakao und 40 g Erythrit glatt rühren und die Schokolade zügig unterrühren.',
            '150 g Skyr, Frischkäse, 40 g Kokosraspel und 20 g Erythrit zur Kokoscreme verrühren.',
            'Eine Kastenform (25 cm) mit Backpapier auslegen. Abwechselnd dünn Creme und eine Lage Kekse einschichten, dabei zwischen Schokocreme und Kokoscreme wechseln. Mit Schokocreme anfangen und aufhören.',
            'Mindestens 4 Stunden, am besten über Nacht, kalt stellen. Stürzen, mit 10 g Kokosraspeln bestreuen und in 14 Scheiben schneiden.'],
  hook='Kalter Hund mit Kokos, ganz ohne Backen 🥥',frage='Kalter Hund: klassisch oder mit Kokos?',igtags='#kalterhund #ohnebacken #kokos #kindheit #fitmitkev',
  sprecher='Kalter Hund mit Kokos, ganz ohne Backen. Kekse, Schokocreme und Kokoscreme abwechselnd in die Form schichten, kalt stellen, fertig. Eine Scheibe hat nur {k} Kalorien.')
R['ButterChicken']=dict(key='ButterChicken',titel='Butter Chicken mit Reis',portion='pro Portion',anzahl=3,vs=720,menge='3 Portionen',
  zutaten=[Z('500 g','Hähnchenbrust','','haehnchen',500),Z('150 g','Skyr','','skyr',150),Z('400 g','Passierte Tomaten','','tomaten',400),Z('100 ml','Kochcreme (7 % Fett)','','kochsahne',100),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('3 Zehen','Knoblauch','','knoblauch',9),Z('2 TL','Currypulver','','curry',5),Z('100 g','Reis (roh)','','reis',100)],
  ex=['10 g Butter','1 TL Paprikapulver, ½ TL Kreuzkümmel','Salz, Pfeffer, etwas Ingwer','etwas Koriander oder Petersilie, wer mag'],exnut=[[74,0.1,0.1,8.2]],soll=(445,48),
  intro='Butter Chicken wie vom Inder, nur viel leichter: Mit einem Zehntel der Butter, dafür mit Skyr und leichter Kochcreme wird die Soße genauso cremig, und die Gewürze bleiben gleich. {k} kcal und {p} g Eiweiß pro Portion mit Reis statt 720 im Restaurant!',
  schritte=['Den Reis nach Packung kochen. Das Hähnchen würfeln, mit Curry, Paprika, Kreuzkümmel, Salz und Pfeffer mischen, in der Butter scharf anbraten und herausnehmen.',
            'Zwiebel, Knoblauch und Ingwer in derselben Pfanne anschwitzen, passierte Tomaten zugeben und 5 Minuten köcheln.',
            'Die Pfanne vom Herd ziehen, Kochcreme und Skyr einrühren, das Hähnchen zurück in die Soße geben und bei kleiner Hitze 5 Minuten ziehen lassen. Mit dem Reis servieren.'],
  hook='Butter Chicken wie vom Inder, nur viel leichter 🤤',frage='Butter Chicken: mit Reis oder mit Brot?',igtags='#butterchicken #hähnchen #curry #familienessen #fitmitkev',
  sprecher='Butter Chicken wie vom Inder, nur leichter. Hähnchen anbraten, Tomatensoße köcheln, Skyr und Kochcreme rein. Eine Portion mit Reis hat nur {k} Kalorien und {p} Gramm Eiweiß.')
R['DonauwelleFuerDich']=dict(key='DonauwelleFuerDich',titel='Donauwelle nur für dich',portion='die ganze Form',anzahl=1,vs=760,menge='1 Portion, Auflaufform 15 × 10 cm',
  zutaten=[Z('30 g','Dinkelmehl','','dinkelmehl',30),Z('1 Stück','Ei','','ei',st=1),Z('130 g','Skyr','','skyr',130),Z('50 g','Sauerkirschen (Glas)','','sauerkirschen_glas',50),Z('95 ml','Milch (1,5 %)','','milch',95),
           Z('10 g','Vanillepudding-Pulver','','puddingpulver',10),Z('8 g','Zartbitterschokolade','','schokolade',8),Z('5 g','Backkakao','','kakao',5),Z('20 g','Erythrit','','erythrit',20)],
  ex=['½ TL Backpulver'],exnut=[],
  intro='Donauwelle, aber nur eine kleine Form für dich allein: heller und dunkler Teig, saftige Kirschen, dicke Vanillecreme und obendrauf Schokolade mit Wellen. Mit Pudding und Skyr statt Buttercreme: {k} kcal und {p} g Eiweiß die ganze Form statt 760 für zwei Stücke vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Ei, Mehl, 40 g Skyr, 10 g Erythrit und Backpulver verrühren. Die Hälfte in eine kleine gefettete Auflaufform (15 × 10 cm) geben, den Rest mit Kakao und 1 EL Milch verrühren und darauf verteilen.',
            'Die abgetropften Kirschen daraufgeben und 20 Minuten backen. Abkühlen lassen.',
            'Puddingpulver mit 80 ml Milch und 10 g Erythrit glatt rühren und unter Rühren aufkochen. Kurz abkühlen lassen, 90 g Skyr unterrühren und auf den Kuchen streichen.',
            'Die Schokolade schmelzen, dünn darüberlaufen lassen und mit einer Gabel Wellen ziehen. 30 Minuten kalt stellen.'],
  hook='Donauwelle nur für dich 😍',frage='Donauwelle: Wer hat sie bei euch immer gebacken?',igtags='#donauwelle #nurfürdich #kirschkuchen #omasrezepte #fitmitkev',
  sprecher='Donauwelle nur für dich. Heller und dunkler Teig, Kirschen drauf und backen. Vanillecreme darüber, dann flüssige Schokolade. Die ganze Form hat nur {k} Kalorien.')
b=get('g126','CordonBleuAuflauf'); b.update(titel='Cordon-Bleu-Auflauf',menge='4 Portionen, Auflaufform 20 × 30 cm',
  intro='Cordon bleu ohne Panade und ohne Fritteuse: Hähnchen und Kochschinken auf Kartoffelscheiben, darüber eine cremige Frischkäse-Senf-Soße und eine Käsekruste aus dem Ofen. Alles aus einer Form: {k} kcal und {p} g Eiweiß pro Portion statt 850 für Cordon bleu mit Pommes!',
  hook='Cordon bleu als Auflauf, ganz ohne Fritteuse 🧀',frage='Cordon bleu: Welche Beilage gehört für euch dazu?',igtags='#cordonbleu #auflauf #familienessen #ofengericht #fitmitkev',
  sprecher='Cordon bleu als Auflauf, ohne Fritteuse. Kartoffeln in die Form, Hähnchen und Schinken drauf, cremige Soße und viel Käse. Eine Portion hat nur {k} Kalorien.')
R['CordonBleuAuflauf']=b
s=get('g118','SpekKaeseBowl'); s.update(key='SpekKaeseReel',titel='Spekulatius-Käsekuchen nur für dich',portion='der ganze Kuchen',menge='1 Portion, Auflaufform 15 × 10 cm',vs=700,
  intro='Ein kleiner Spekulatius-Käsekuchen, der dir ganz allein gehört: Spekulatius-Boden, cremige Skyr-Masse und obendrauf noch mehr Brösel. Fünf Zutaten, ohne Sahne und ohne Butter: {k} kcal und {p} g Eiweiß der ganze Kuchen statt 700 für zwei Stücke Käsekuchen vom Bäcker!',
  hook='Spekulatius-Käsekuchen nur für dich 😍',frage='Würdest du teilen oder alles allein löffeln?',igtags='#spekulatius #käsekuchen #nurfürdich #weihnachten #fitmitkev',
  sprecher='Spekulatius-Käsekuchen nur für dich. Spekulatius zerbröseln, Skyr, Ei und Puddingpulver verrühren und backen. Brösel drüber, fertig. Der ganze Kuchen hat nur {k} Kalorien.')
R['SpekKaeseReel']=s
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    r['schritte']=[x.replace('Glasform','Auflaufform') for x in r['schritte']]
    k,p,c,f=macros4(r); lab=r['portion']
    if r.get('soll'): print('   gerechnet',key,k,p,c,f); assert abs(k-r['soll'][0])<=30,(key,k,r['soll']); k,p=r['soll']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and len(sp.split())<=31, key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte'])); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))   # für einen späteren Facebook-Lauf
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor'): assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig))
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2412_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
