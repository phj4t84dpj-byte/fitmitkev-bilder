# -*- coding: utf-8 -*-
# Öffentliche Reels So 27.12.2026 (Facebook + Instagram): 16:50 Käse-Reis-Taler aus der Pfanne · 19:00 Omas Kirschenmichel in leicht (Titel am 24.12. geändert: „wie bei Oma“ nur mit „in leicht“; Beitragstext unter 200 Zeichen).
# Aufbau wie die Test-Reels (kurze Frage oben, Stimme, Untertitel), je Gericht EIN Muse-Rohvideo (15 s). Rezepte und Texte hier, Schnitt in plan2712r.py.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu zwei Lebensmittel nur hier (je 100 g).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'reis_gekocht':(130,2.7,28,0.3),'fruehlingszwiebeln':(30,2,4,0.5)}.items(): NUT.setdefault(k,v)
R={}
R['KaeseReisTaler']=dict(key='KaeseReisTaler',titel='Käse-Reis-Taler aus der Pfanne',portion='pro Portion',anzahl=3,vs=650,menge='3 Portionen = 12 Taler',
  zutaten=[Z('400 g','Gekochter Reis (vom Vortag)','','reis_gekocht',400),Z('3 Stück','Eier','','ei',st=3),Z('100 g','Reibekäse light','','reibekaese',100),
           Z('2 Stück','Frühlingszwiebeln','','fruehlingszwiebeln',40),Z('2 TL','Öl','','oel',8),Z('200 g','Skyr','','skyr',200)],
  ex=['1 TL Paprikapulver','½ Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Vom Mittagessen ist Reis übrig, und noch mal aufwärmen mag ihn keiner? Dann wird er zu Talern: Reis mit Eiern, Käse und Frühlingszwiebeln verrühren und löffelweise in der Pfanne braten. Außen werden sie knusprig, innen zieht der Käse Fäden. Dazu ein kühler Schnittlauch-Dip: {k} kcal und {p} g Eiweiß pro Portion mit Dip statt 650 für gebratenen Reis vom Imbiss!',
  schritte=['Den Reis mit Eiern, Käse, den Frühlingszwiebeln in feinen Ringen, Paprikapulver, Salz und Pfeffer zu einer klebrigen Masse verrühren.',
            '1 TL Öl in einer beschichteten Pfanne erhitzen. Je Taler 1 gehäuften Esslöffel Masse in die Pfanne setzen und mit dem Löffelrücken flach drücken.',
            'Bei mittlerer Hitze von jeder Seite 3–4 Minuten goldbraun braten. Erst wenden, wenn die Unterseite fest ist. Die zweite Hälfte im restlichen Öl braten.',
            'Den Skyr mit Schnittlauch, Salz und Pfeffer verrühren und zu den Talern servieren.'],
  schluss='Wichtig bei Resten: Nimm nur Reis, der nach dem Kochen schnell abgekühlt ist, im Kühlschrank stand und höchstens 1 Tag alt ist.',
  hook='Reis übrig? Mach Taler daraus 🧀',frage='Reis vom Vortag: braten oder Taler daraus machen?',igtags='#reis #resteessen #pfannengericht #käse #fitmitkev',
  oben=['Reis übrig?','Mach Taler draus!'],
  sprecher='Reis übrig? Mach Taler draus. Mit Eiern und Käse verrühren, löffelweise in die Pfanne setzen, goldbraun braten. Dazu Kräuter-Dip. Eine Portion hat nur {k} Kalorien.')
R['Kirschenmichel']=dict(key='Kirschenmichel',titel='Omas Kirschenmichel in leicht',portion='pro Portion',anzahl=4,vs=520,menge='4 Portionen, Auflaufform 20 × 30 cm',
  zutaten=[Z('4 Stück','Brötchen vom Vortag (oder ½ Baguette, ca. 200 g)','','broetchen',200),Z('350 g','Sauerkirschen (Glas, abgetropft)','','kirschen',350),Z('3 Stück','Eier','','ei',st=3),
           Z('300 ml','Milch (1,5 %)','','milch',300),Z('200 g','Skyr','','skyr',200),Z('40 g','Erythrit','','erythrit',40),Z('15 g','Mandelblättchen','','mandelblaettchen',15)],
  ex=['1 TL Zimt','1 TL Vanilleextrakt','1 Prise Salz','1 TL Butter für die Form'],exnut=[[37,0,0,4]],
  intro='Die Brötchen von gestern sind hart, und zum Wegwerfen sind sie zu schade? Oma hat daraus Kirschenmichel gemacht: Brötchen in Scheiben, Kirschen dazwischen, Eiermilch darüber und ab in den Ofen. Oben wird er knusprig, innen bleibt er weich wie Pudding. Bei mir mit Skyr statt Butter und Sahne: {k} kcal und {p} g Eiweiß pro Portion statt 520 für den klassischen mit Butter und Zucker!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) dünn mit Butter einfetten. Die Brötchen in fingerdicke Scheiben schneiden.',
            'Eier, Milch, Skyr, Erythrit, Zimt, Vanille und Salz verquirlen.',
            'Die Brötchenscheiben wie Dachziegel in die Form schichten und die Kirschen dazwischen verteilen. Die Eiermilch darübergießen und 10 Minuten einziehen lassen.',
            'Mit den Mandelblättchen bestreuen und 35–40 Minuten goldbraun backen. Warm servieren.'],
  schluss='',hook='Brötchen von gestern? Ab in den Ofen 🍒',frage='Kirschenmichel: kennt ihr den noch von früher?',igtags='#kirschenmichel #omasrezepte #auflauf #fitmitkev',
  oben=['Brötchen von gestern?','Ab in den Ofen!'],
  sprecher='Brötchen von gestern? Ab in den Ofen. In Scheiben schneiden, Kirschen dazu, Eiermilch drüber, goldbraun backen. Das ist Omas Kirschenmichel. Eine Portion hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','im glas','wie früher','höflich','gta'): assert w not in low,(key,w)
    assert not re.search(r'\busa\b',low), key
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k and k<=500, key
    assert all(len(z)<=24 for z in r['oben']), key
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'],oben=r['oben'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2712r_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
