# -*- coding: utf-8 -*-
# Probe-Reels Mi 23.12.2026 (Instagram fitmitkevclips): 5 neue Muse-Videos × 4 Fassungen (Kev 21.12., 20:05: „5x4 ist super“).
# Thema Silvester und „nur für dich“; jedes Video hat die Ofen-Szene vorn.
# Rezepte und Instagram-Texte, Nährwerte über die gemeinsame Tabelle (NUT). Danach können die Videos auf die Facebook-Hauptseite (nur nach Kevs Go):
#   Berliner, Käse-Puffs, Zupfbrot und Glücksschweinchen passen in die Tage vor Silvester (28.–31.12.).
# Regel (Kev 22.12., 08:03): lange Zeiten nicht hervorheben, in solchen Fällen die wenigen Kalorien.
import importlib.util, sys, os, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse
from g112_data import macros4, NUT, PIECE, Z
NUT.setdefault('quark',(70,12,4,0.3))
def get(mod,key):
    f=f'{T}{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    src=[]
    for a in ('NEU','ALLE','R'):
        v=getattr(m,a,None)
        if v: src+=list(v.values()) if isinstance(v,dict) else list(v)
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex']); return r
R={}
b=get('g116','Berliner'); b.update(titel='Berliner aus dem Ofen',menge='12 Stück',
  intro='Berliner, Krapfen, Kreppel oder Pfannkuchen: An Silvester gehören sie dazu. Bei mir kommen sie aus dem Ofen statt aus dem heißen Fett: fluffiger Hefeteig mit Skyr, gefüllt mit Erdbeer-Fruchtaufstrich und dick bestäubt. {k} kcal und {p} g Eiweiß pro Stück statt 300 für einen frittierten Berliner vom Bäcker!',
  hook='Berliner aus dem Ofen statt aus dem Fett 😍',frage='Berliner, Krapfen, Kreppel oder Pfannkuchen: Wie heißen die bei euch?',igtags='#berliner #krapfen #silvester #backen #fitmitkev',
  sprecher='Berliner aus dem Ofen statt aus dem Fett. Hefeteig teilen, Kugeln formen und goldbraun backen. Mit Marmelade füllen, Puder drauf. Ein Berliner hat nur {k} Kalorien.')
R['BerlinerOfen']=b
R['KaesePuffs']=dict(key='KaesePuffs',titel='Käse-Puffs aus 4 Zutaten',portion='pro Stück',anzahl=12,vs=120,menge='12 Stück, Muffinblech',
  zutaten=[Z('200 g','Körniger Frischkäse','','huettenkaese',200),Z('2 Stück','Eier','','ei',st=2),Z('120 g','Reibekäse light','','reibekaese',120),Z('80 g','Dinkelmehl','','dinkelmehl',80)],
  ex=['1 TL Backpulver','Salz, Pfeffer, ½ TL Paprikapulver','2 EL Schnittlauch'],exnut=[],
  intro='Der Snack für den Silvesterabend: außen goldbraun, innen luftig und mit Käsefäden. Körniger Frischkäse, Eier, Käse und Mehl in eine Schüssel, ab ins Muffinblech und in den Ofen. {k} kcal und {p} g Eiweiß pro Stück statt 120 für ein Stück klassisches Käsegebäck!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Muffinblech dünn fetten.',
            'Körnigen Frischkäse, Eier, zwei Drittel vom Käse, Mehl, Backpulver und Gewürze zu einem dicken Teig verrühren.',
            'In 12 Mulden füllen und den restlichen Käse darüberstreuen.',
            '18–20 Minuten goldbraun backen, 5 Minuten abkühlen lassen, aus der Form lösen und mit Schnittlauch bestreuen. Warm schmecken sie am besten.'],
  hook='Käse-Puffs aus 4 Zutaten, der Snack für Silvester 🧀',frage='Silvester-Buffet: lieber warm oder kalt?',igtags='#käsepuffs #fingerfood #silvester #partysnack #fitmitkev',
  sprecher='Käse-Puffs aus vier Zutaten, der Snack für Silvester. Körnigen Frischkäse, Eier, Käse und Mehl verrühren, ab ins Muffinblech und backen. Ein Stück hat nur {k} Kalorien.')
R['Zupfbrot']=dict(key='Zupfbrot',titel='Zupfbrot mit Käse und Kräutern',portion='pro Stück',anzahl=12,vs=240,menge='12 Stücke, runde Auflaufform 24 cm',
  zutaten=[Z('300 g','Dinkelmehl','','dinkelmehl',300),Z('250 g','Skyr','','skyr',250),Z('1 Stück','Ei','','ei',st=1),Z('40 g','Butter (weich)','','butter',40),Z('120 g','Reibekäse light','','reibekaese',120)],
  ex=['1 Päckchen Backpulver, 1 TL Salz','4 EL gehackte Kräuter (Petersilie, Schnittlauch)','1 Zehe Knoblauch'],exnut=[],
  intro='Zupfbrot kommt in die Mitte vom Tisch, und jeder zupft sich sein Stück heraus: fluffige Teigkugeln mit Kräuterbutter und geschmolzenem Käse. Passt zu Raclette, Suppe und Salat. Mit Skyr-Teig ohne Hefe: {k} kcal und {p} g Eiweiß pro Stück statt 240 für Kräuterbaguette mit viel Butter!',
  schritte=['Den Ofen auf 190 °C Ober-/Unterhitze vorheizen und eine runde Auflaufform (24 cm) fetten.',
            'Mehl, Backpulver, Salz, Skyr und Ei zu einem glatten Teig kneten, zu einer Rolle formen und in 24 kleine Stücke schneiden. Zu Kugeln rollen und dicht an dicht in die Form setzen.',
            'Weiche Butter mit Kräutern und gepresstem Knoblauch verrühren und auf die Kugeln streichen. Mit dem Käse bestreuen.',
            '22–25 Minuten goldbraun backen und warm servieren. Ein Stück sind 2 Kugeln.'],
  hook='Zupfbrot ohne Hefe, mit richtig viel Käse 🤤',frage='Zupfbrot: zum Raclette, zur Suppe oder einfach so?',igtags='#zupfbrot #kräuterbutter #raclette #silvester #fitmitkev',
  sprecher='Zupfbrot ohne Hefe, perfekt zum Raclette. Kugeln in die Form, Kräuterbutter und Käse drauf, goldbraun backen. Jeder zupft sich sein Stück. Ein Stück hat nur {k} Kalorien.')
R['Gluecksschweinchen']=dict(key='Gluecksschweinchen',titel='Glücksschweinchen aus Skyr-Teig',portion='pro Schweinchen',anzahl=10,vs=260,menge='10 Schweinchen',
  zutaten=[Z('300 g','Dinkelmehl','','dinkelmehl',300),Z('200 g','Skyr','','skyr',200),Z('1 Stück','Ei','','ei',st=1),Z('30 g','Butter (weich)','','butter',30),Z('40 g','Erythrit','','erythrit',40),
           Z('2 EL','Milch (zum Bestreichen)','','milch',30),Z('20 Stück','Rosinen','','rosinen',10)],
  ex=['1 Päckchen Backpulver','1 Prise Salz, etwas Vanille'],exnut=[],
  intro='Glücksschweinchen zum Verschenken oder fürs Neujahrsfrühstück: Der weiche Skyr-Teig braucht keine Hefe und kein Gehen, die Kinder können beim Ausstechen und Verzieren helfen. {k} kcal und {p} g Eiweiß pro Schweinchen statt 260 vom Bäcker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und ein Backblech mit Backpapier auslegen.',
            'Mehl, Backpulver, Salz, Erythrit, Skyr, Ei, Butter und Vanille zu einem glatten Teig kneten und auf wenig Mehl gut 1 cm dick ausrollen.',
            '10 Kreise (8 cm) ausstechen. Aus dem Rest 10 kleine Nasen und 20 Ohren formen, mit etwas Milch ankleben und mit einem Stäbchen zwei Nasenlöcher eindrücken.',
            'Rosinen als Augen fest eindrücken, mit Milch bestreichen und 14–16 Minuten goldbraun backen.'],
  hook='Glücksschweinchen für Silvester, ganz ohne Hefe 🐷🍀',frage='Wem würdest du so ein Schweinchen schenken?',igtags='#glücksschwein #silvester #neujahr #backenmitkindern #fitmitkev',
  sprecher='Glücksschweinchen für Silvester, ganz ohne Hefe. Teig ausstechen, Nase und Ohren drauf, Rosinen als Augen und ab in den Ofen. Ein Schweinchen hat nur {k} Kalorien.')
R['KaesekuchenFuerDich']=dict(key='KaesekuchenFuerDich',titel='Käsekuchen nur für dich',portion='der ganze Kuchen',anzahl=1,vs=700,menge='1 kleiner Kuchen, runde Form 14 cm',
  zutaten=[Z('250 g','Magerquark','','quark',250),Z('1 Stück','Ei','','ei',st=1),Z('15 g','Vanillepudding-Pulver','','puddingpulver',15),Z('20 g','Erythrit','','erythrit',20),Z('50 g','Blaubeeren','','blaubeeren',50)],
  ex=['1 TL Zitronensaft','etwas Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Ein ganzer Käsekuchen, der dir allein gehört: Quark, Ei und Puddingpulver verrühren, Blaubeeren dazu, ab in den Ofen. Cremig, warm und ohne Boden: {k} kcal und {p} g Eiweiß der ganze Kuchen statt 700 für zwei Stücke Käsekuchen vom Bäcker!',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen und eine kleine runde Auflaufform (14 cm) fetten.',
            'Quark, Ei, Puddingpulver, Erythrit und Zitronensaft glatt rühren und in die Form gießen.',
            'Die Blaubeeren daraufgeben und leicht eindrücken.',
            '25–28 Minuten goldbraun backen, kurz abkühlen lassen, mit Puder-Erythrit bestäuben und direkt aus der Form löffeln.'],
  hook='Ein ganzer Käsekuchen nur für dich 😍',frage='Würdest du teilen oder nicht?',igtags='#käsekuchen #nurfürdich #ohneboden #proteinreich #fitmitkev',
  sprecher='Ein ganzer Käsekuchen nur für dich. Quark, Ei und Puddingpulver verrühren, Blaubeeren rein und goldbraun backen. Der ganze Kuchen hat nur {k} Kalorien und {p} Gramm Eiweiß.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    r['schritte']=[s.replace('Glasform','Auflaufform') for s in r['schritte']]
    k,p,c,f=macros4(r); lab=r['portion']; sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and len(sp.split())<=31, key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte'])); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    low=ig.lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor'): assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig), key
    assert len(ig)<=2200,(key,len(ig))
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,vs=r['vs'],portion=lab)
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2312_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
