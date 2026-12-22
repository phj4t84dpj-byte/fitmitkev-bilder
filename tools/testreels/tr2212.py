# -*- coding: utf-8 -*-
# Probe-Reels Di 22.12.2026 (Instagram fitmitkevclips): 5 neue Muse-Videos × 4 Fassungen (Kev 21.12., 20:05: „5x4 ist super“).
# Rezepte und Instagram-Texte. Kochgerichte mit Käse, Schokolade, Apfel, Klößen und Hefe-freiem Teig; Nährwerte über die gemeinsame Tabelle (NUT).
# Danach laufen die Gerichte als Reel auf der Facebook-Hauptseite (nur nach Kevs Go).
import importlib.util, sys, os, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse
from g112_data import macros4, NUT, PIECE, Z
NUT.setdefault('roestzwiebeln',(590,6,40,45)); NUT.setdefault('quark',(70,12,4,0.3))
def get(mod,key):
    f=f'{T}{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    src=[]
    for a in ('NEU','ALLE','R'):
        v=getattr(m,a,None)
        if v: src+=list(v.values()) if isinstance(v,dict) else list(v)
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; r['ex']=list(r['ex']); return r
R={}
R['KaesespaetzlePfaennchen']=dict(key='KaesespaetzlePfaennchen',titel='Käsespätzle im Raclette-Pfännchen',portion='pro Pfännchen',anzahl=8,vs=300,menge='8 Pfännchen',
  zutaten=[Z('400 g','Spätzle (Kühlregal)','','spaetzle',400),Z('80 g','Frischkäse light','','frischkaese',80),Z('160 g','Reibekäse light','','reibekaese',160),
           Z('30 g','Röstzwiebeln','','roestzwiebeln',30)],
  ex=['2 EL Schnittlauch','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Käsespätzle wie auf der Hütte, nur direkt aus dem Raclette-Pfännchen: außen knusprig überbacken, innen cremig. Mit Frischkäse light und Käse light: {k} kcal und {p} g Eiweiß pro Pfännchen statt 300 mit Bergkäse und Butter!',
  schritte=['Die Spätzle kurz in Salzwasser erwärmen, abgießen und mit dem Frischkäse, Salz, Pfeffer und Muskat mischen.',
            'In 8 Raclette-Pfännchen füllen und den geriebenen Käse darüberstreuen.',
            'Etwa 5 Minuten unter den Raclette-Grill schieben, bis der Käse Blasen wirft und goldbraun ist.',
            'Mit Röstzwiebeln und Schnittlauch bestreuen und direkt aus dem Pfännchen essen.'],
  hook='Käsespätzle direkt aus dem Raclette-Pfännchen 😍',frage='Was kommt bei euch immer ins Raclette-Pfännchen?',igtags='#raclette #käsespätzle #racletteideen #silvester #fitmitkev',
  sprecher='Käsespätzle direkt aus dem Raclette-Pfännchen. Spätzle rein, Käse drüber und fünf Minuten unter den Grill. Röstzwiebeln und Schnittlauch drauf. Ein Pfännchen hat nur {k} Kalorien.')
R['SchokoKuechlein']=dict(key='SchokoKuechlein',titel='Schokoküchlein mit flüssigem Kern',portion='pro Küchlein',anzahl=4,vs=450,menge='4 Förmchen, je ca. 150 ml',
  zutaten=[Z('100 g','Zartbitterschokolade','','schokolade',100),Z('2 Stück','Eier','','ei',st=2),Z('150 g','Skyr','','skyr',150),Z('40 g','Dinkelmehl','','dinkelmehl',40),
           Z('10 g','Backkakao','','kakao',10),Z('40 g','Erythrit','','erythrit',40),Z('50 ml','Milch (1,5 %)','','milch',50),Z('100 g','Himbeeren (TK)','','himbeeren',100)],
  ex=['1 Prise Salz','etwas Puder-Erythrit zum Bestäuben'],exnut=[],
  intro='Warmes Schokoküchlein, aus dem die Schokolade läuft, das Dessert für Heiligabend. Der Kern ist ein Stück Zartbitterschokolade, im Teig steckt Skyr statt Butter: {k} kcal und {p} g Eiweiß pro Küchlein statt 450 im Restaurant!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und 4 Förmchen fetten. 4 Stücke Schokolade (je 10 g) beiseitelegen.',
            'Die restlichen 60 g Schokolade mit der Milch schmelzen. Eier und Erythrit schaumig schlagen, Skyr und die Schokolade unterrühren, dann Mehl, Kakao und Salz unterheben.',
            'Den Teig in die Förmchen füllen und je 1 Stück Schokolade in die Mitte drücken.',
            '12 Minuten backen, kurz ruhen lassen und stürzen. Mit Puder-Erythrit bestäuben und sofort mit den Himbeeren servieren.'],
  hook='Schokoküchlein mit flüssigem Kern, das Dessert für Heiligabend 🍫',frage='Flüssiger Kern: Pflicht oder egal?',igtags='#schokoküchlein #lavacake #weihnachtsdessert #dessert #fitmitkev',
  sprecher='Schokoküchlein mit flüssigem Kern, das Dessert für Heiligabend. Teig rühren, ab in die Förmchen, ein Stück Schokolade in die Mitte und backen. Ein Küchlein hat nur {k} Kalorien.')
b=get('g112','BratapfelSosse'); b.update(titel='Bratapfel mit Vanillesoße',menge='4 Stück',
  hook='Bratapfel wie bei Oma, mit warmer Vanillesoße 🍎',frage='Bratapfel: mit Marzipan oder klassisch mit Rosinen?',igtags='#bratapfel #vanillesoße #wiebeioma #weihnachten #fitmitkev',
  sprecher='Bratapfel wie bei Oma. Mit Rosinen, Mandeln und Zimt füllen und dreißig Minuten backen. Dazu warme Vanillesoße. Ein Apfel mit Soße hat nur {k} Kalorien.')
R['Bratapfel']=b
R['KlossWaffeln']=dict(key='KlossWaffeln',titel='Kloß-Waffeln mit Kräuterquark',portion='pro Teller',anzahl=2,vs=580,menge='2 Teller, 4 Waffeln',
  zutaten=[Z('4 Stück','Kartoffelklöße vom Vortag (ca. 400 g)','','kloesse',400),Z('200 g','Magerquark','','quark',200),Z('200 g','Rotkohl (vom Vortag oder aus dem Glas)','','rotkohl',200),Z('1 TL','Öl','','oel',5)],
  ex=['2 EL Schnittlauch','Salz, Pfeffer, 1 Spritzer Zitronensaft'],exnut=[],
  intro='Vom Festessen sind Klöße übrig? Im heißen Waffeleisen werden sie außen knusprig und bleiben innen weich. Dazu Kräuterquark und der restliche Rotkohl: {k} kcal und {p} g Eiweiß pro Teller statt 580 für gebratene Klöße mit Butter und Speck!',
  schritte=['Das Waffeleisen gut vorheizen und dünn mit Öl einpinseln.',
            'Je 1 kalten Kloß in die Mitte setzen, den Deckel fest zudrücken und etwa 8 Minuten knusprig backen.',
            'Den Quark mit Schnittlauch, Zitronensaft, Salz und Pfeffer verrühren, den Rotkohl erwärmen.',
            'Je 2 Waffeln mit Kräuterquark und Rotkohl anrichten und sofort essen.'],
  hook='Wusstest du, dass übrige Klöße im Waffeleisen richtig knusprig werden? 🤯',frage='Was machst du mit übrigen Klößen?',igtags='#resteessen #klöße #waffeln #weihnachtsessen #fitmitkev',
  sprecher='Wusstest du, dass übrige Klöße im Waffeleisen richtig knusprig werden? Kloß rein, Deckel zu, acht Minuten warten. Dazu Kräuterquark und Rotkohl. Ein Teller hat nur {k} Kalorien.')
# Kev 22.12., 08:03: lange Zeiten („in 40 Minuten fertig“) nicht hervorheben, in solchen Fällen lieber die wenigen Kalorien.
z=get('g89','Zimtschnecken'); z.update(titel='Zimtschnecken ohne Hefe',menge='12 Stück',
  intro='Zimtschnecken ohne Hefe: Skyr-Teig ausrollen, Zimt-Butter darauf, aufrollen, schneiden, backen, Frischkäse-Guss drüber. Eine Schnecke hat nur {k} kcal und {p} g Eiweiß statt 350 kcal wie die Zimtschnecke vom Bäcker!',
  hook='Zimtschnecken ohne Hefe 😍 Nur',frage='Zimtschnecken: mit Guss oder ohne?',igtags='#zimtschnecken #ohnehefe #weihnachtsfrühstück #backen #fitmitkev',
  sprecher='Zimtschnecken ohne Hefe, nur {k} Kalorien. Teig ausrollen, Butter und Zimt drauf, aufrollen und schneiden. Goldbraun backen, Guss drüber. Eine vom Bäcker hat rund 350.')
R['Zimtschnecken']=z
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    r['schritte']=[s.replace('Glasform','Auflaufform') for s in r['schritte']]
    k,p,c,f=macros4(r); lab=r['portion']; sp=r['sprecher'].format(k=k)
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
    json.dump(out,open(T+'testreels/tr2212_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
