# -*- coding: utf-8 -*-
# Reels Sa 26.12.2026 (2. Feiertag, Thema Reste): Rezepte und Texte der zwei neuen öffentlichen Reels.
#   14:00 Kartoffelsalat-Auflauf mit Würstchen (Ofen-Anfang, Test 5 von 5) · 19:00 Plätzchen-Crumble mit heißen Beeren
# Beide aus EINEM Muse-Rohvideo (15 s). Aufbau: kurze Frage oben, Stimme, Untertitel. Das 07:00-Reel (Zimtschnecken) ist der Gewinner der Probe-Reels vom 22.12.
# Nährwerte über die gemeinsame Tabelle (NUT), dazu ein paar Lebensmittel nur hier (je 100 g).
# Kartoffelsalat ohne Mayo: aus dem eigenen Rezept gerechnet (1 kg Kartoffeln, 250 g Skyr, Zwiebel, Gurken, Senf, 100 ml Brühe = rund 1.590 g, 985 kcal, 50 g Eiweiß → 62 kcal je 100 g).
#   Der Salat vom Vortag kann gehaltvoller sein (Öl, etwas Mayo): gerechnet wird mit 85 kcal, und im Text steht „ohne Mayo“.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'kartoffelsalat':(85,3,14,1.8),'plaetzchen':(480,6,60,24),'beeren':(45,1,8,0.5),'gefl_wiener':(190,13,1,15)}.items(): NUT.setdefault(k,v)
R={}
R['KartoffelsalatAuflauf']=dict(key='KartoffelsalatAuflauf',titel='Kartoffelsalat-Auflauf mit Würstchen',portion='pro Portion',anzahl=4,vs=780,menge='4 Portionen, Auflaufform 20 × 30 cm',
  zutaten=[Z('800 g','Übriger Kartoffelsalat (ohne Mayo)','','kartoffelsalat',800),Z('4 Stück','Geflügelwürstchen','','gefl_wiener',200),Z('4 Stück','Eier','','ei',st=4),Z('150 g','Skyr','','skyr',150),Z('100 g','Reibekäse light','','reibekaese',100)],
  ex=['½ Bund Schnittlauch','1 TL Paprikapulver','Salz, Pfeffer'],exnut=[],
  intro='Von Heiligabend steht noch eine halbe Schüssel Kartoffelsalat im Kühlschrank, und die Würstchen sind auch nicht alle weg? Dann ab in die Form damit: Eier und Skyr darüber, Käse drauf, und im Ofen wird daraus ein ganz neues Essen. {k} kcal und {p} g Eiweiß pro Portion statt 780 für Kartoffelauflauf mit Sahne und Wiener!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Auflaufform (20 × 30 cm) dünn einfetten.',
            'Den Kartoffelsalat in der Form verteilen. Die Würstchen in Scheiben schneiden und darüberstreuen.',
            'Eier, Skyr, Paprikapulver, Salz und Pfeffer verquirlen und gleichmäßig darübergießen. Mit dem Käse bestreuen.',
            '35 Minuten goldbraun backen, bis die Eiermasse fest ist und alles richtig heiß ist. Mit Schnittlauch bestreuen.'],
  schluss='Wichtig bei Resten: Nimm nur Kartoffelsalat, der durchgehend im Kühlschrank stand und höchstens 2 Tage alt ist.',
  hook='Kartoffelsalat übrig? Ab in den Ofen damit 🧀',frage='Kartoffelsalat aus dem Ofen: würdest du das probieren?',igtags='#kartoffelsalat #auflauf #resteessen #würstchen #fitmitkev',
  sprecher='Kartoffelsalat übrig? Ab in den Ofen. Würstchen in Scheiben dazu, Eier und Skyr drüber, Käse drauf. Goldbraun backen. Eine Portion hat nur {k} Kalorien.')
R['PlaetzchenCrumble']=dict(key='PlaetzchenCrumble',titel='Plätzchen-Crumble mit heißen Beeren',portion='pro Portion',anzahl=4,vs=560,menge='4 Portionen, runde Auflaufform 22 cm',
  zutaten=[Z('500 g','Beerenmischung (TK)','','beeren',500),Z('120 g','Plätzchen (übrig von Weihnachten)','','plaetzchen',120),Z('40 g','Zarte Haferflocken','','haferflocken',40),Z('15 g','Butter','','butter',15),Z('1 EL','Speisestärke','','speisestaerke',10),Z('250 g','Skyr','','skyr',250),Z('30 g','Erythrit','','erythrit',30)],
  ex=['1 TL Vanilleextrakt'],exnut=[],
  intro='Die letzten Plätzchen in der Dose sind trocken und zerbrochen, und essen mag sie keiner mehr? Als Streusel sind sie perfekt: Grob zerbröseln, mit Haferflocken mischen und auf gefrorene Beeren streuen. Im Ofen wird es oben knusprig, und unten kochen die Beeren zu einer dicken Soße ein. {k} kcal und {p} g Eiweiß pro Portion mit Vanille-Skyr statt 560 für Crumble mit Butterstreuseln und Vanilleeis!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Die gefrorenen Beeren mit Speisestärke und 20 g Erythrit mischen und in eine runde Auflaufform (22 cm) geben.',
            'Die Plätzchen in einen Gefrierbeutel geben und mit dem Nudelholz grob zerbröseln. Die Butter schmelzen und mit Bröseln und Haferflocken mischen.',
            'Die Brösel auf den Beeren verteilen und 25 Minuten backen, bis es am Rand blubbert und oben goldbraun ist.',
            'Den Skyr mit Vanilleextrakt und 10 g Erythrit verrühren und zum heißen Crumble servieren.'],
  schluss='',
  hook='Plätzchen übrig? Ab auf die Beeren damit 😍',frage='Welche Plätzchen bleiben bei euch immer übrig?',igtags='#crumble #plätzchen #resteverwertung #beeren #fitmitkev',
  sprecher='Plätzchen übrig? Ab auf die Beeren. Grob zerbröseln, Haferflocken dazu, dick auf gefrorene Beeren streuen. Goldbraun backen, Vanille-Skyr drauf. Eine Portion hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and len(sp.split())<=31, key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa','konditor'): assert w not in low,(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2612_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher']); print(v['fc']); print()
