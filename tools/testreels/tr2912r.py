# -*- coding: utf-8 -*-
# Öffentliche Reels Di 29.12.2026 (Facebook + Instagram): 16:50 Knusper-Tortellini aus dem Ofen (15 s) · 19:00 Fächerkartoffeln mit Käse vom Blech
#   (zweites der vier Reels mit 20–22 s, 28.12.–3.1.). Beide Silvester-Snacks (Kev 24.12., 12:16), beide beginnen mit dem Ofen-Zeitraffer (Kev 22.12., 20:36).
#   Keins der beiden Gerichte lief in den letzten 14 Tagen als Bild, Reel oder Probe-Reel (Fächerkartoffeln bisher nur beim Heißluftheld).
# Aufbau wie die Test-Reels (kurze Frage oben, Stimme, Untertitel). Tortellini: EIN Muse-Rohvideo (15 s). Fächerkartoffeln: ZWEI Rohvideos (A + Verlängerung B), Schnitt in plan2912r.py.
# Nährwerte über die gemeinsame Tabelle (NUT). WOERTER: erlaubte Länge des Sprechtexts je Reel (15 s: 22–26 Wörter, 20–22 s: 36–44 Wörter).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
WOERTER={'KnusperTortellini':(22,26),'FaecherKartoffeln':(36,44)}
R={}
R['KnusperTortellini']=dict(key='KnusperTortellini',titel='Knusper-Tortellini aus dem Ofen',portion='pro Portion',anzahl=8,vs=420,menge='8 Portionen als Snack',
  zutaten=[Z('500 g','Frische Tortellini (Kühlregal, Füllung nach Wahl)','','tortellini',500),Z('2 EL','Olivenöl','','oel',24),
           Z('30 g','Parmesan (fein gerieben)','','parmesan',30),Z('250 g','Magerquark','','quark',250)],
  ex=['1 EL Paprikapulver (edelsüß)','½ Bund Schnittlauch','Salz, Pfeffer'],exnut=[],
  intro='Der Snack für den Silvesterabend kommt aus dem Kühlregal: Frische Tortellini werden ungekocht mit etwas Öl, Paprika und Parmesan gemischt und im Ofen so knusprig wie Chips. Dazu gibt es einen schnellen Kräuter-Dip aus Quark. Eine große Schüssel für alle: {k} kcal und {p} g Eiweiß pro Portion statt 420 für die gleiche Portion aus der Fritteuse mit Mayo-Dip!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen und ein Backblech mit Backpapier auslegen.',
            'Die Tortellini ungekocht in einer Schüssel mit Öl, Paprikapulver und Parmesan mischen.',
            'Nebeneinander auf dem Blech verteilen und 12–15 Minuten backen, bis sie goldbraun und knusprig sind. Nach der Hälfte der Zeit einmal wenden.',
            'Den Quark mit 3 EL Wasser, Schnittlauch, Salz und Pfeffer glatt rühren und zu den Tortellini servieren.'],
  schluss='',hook='Tortellini als Snack? Knusprig aus dem Ofen 😍',frage='Silvester-Snack: lieber Chips oder Knusper-Tortellini?',igtags='#tortellini #silvester #fingerfood #partysnack #fitmitkev',
  oben=['Tortellini als Snack?','Knusprig aus dem Ofen!'],
  sprecher='Tortellini als Silvester-Snack, knusprig aus dem Ofen. Mit Öl, Paprika und Parmesan mischen und backen. Dazu ein Kräuter-Dip aus Quark. Eine Portion hat nur {k} Kalorien.')
R['FaecherKartoffeln']=dict(key='FaecherKartoffeln',titel='Fächerkartoffeln mit Käse vom Blech',portion='pro Stück',anzahl=8,vs=300,menge='8 Stück, 1 Backblech',
  zutaten=[Z('1 kg','Kartoffeln (8 mittelgroße, festkochend)','','kartoffeln',1000),Z('1 EL','Olivenöl','','oel',12),Z('2 Zehen','Knoblauch','','knoblauch',0),
           Z('80 g','Reibekäse light','','reibekaese',80),Z('250 g','Magerquark','','quark',250)],
  ex=['1 TL Paprikapulver (edelsüß)','½ Bund Schnittlauch','1 TL Salz, Pfeffer'],exnut=[],
  intro='Fächerkartoffeln sehen nach viel Arbeit aus und sind ganz einfach, wenn man den Trick kennt: Die Kartoffel liegt beim Schneiden zwischen zwei Kochlöffeln, so bleibt sie unten ganz und fächert im Ofen auf. Bei mir mit Knoblauchöl statt Butter, Käse in den Schlitzen und Kräuterquark dazu. Für das Silvester-Buffet oder als Beilage zum Raclette: {k} kcal und {p} g Eiweiß pro Stück mit Dip statt 300 für eine Kartoffel mit Butter und Schmand!',
  schritte=['Den Ofen auf 200 °C Umluft vorheizen. Die Kartoffeln waschen. Jede Kartoffel zwischen die Stiele von zwei Kochlöffeln legen und alle 3 mm einschneiden: Das Messer stoppt auf den Stielen, die Kartoffel bleibt unten ganz.',
            'Das Öl mit gepresstem Knoblauch, Paprikapulver, Salz und Pfeffer verrühren. Die Kartoffeln auf ein Blech mit Backpapier setzen, damit bestreichen und 40 Minuten backen.',
            'Den Käse in die Schlitze streuen und weitere 8–10 Minuten backen, bis er geschmolzen ist.',
            'Den Quark mit 3 EL Wasser, Schnittlauch, Salz und Pfeffer glatt rühren und zu den Kartoffeln servieren.'],
  schluss='',hook='Fächerkartoffeln: der Trick mit zwei Kochlöffeln 🥔',frage='Kanntest du den Trick mit den Kochlöffeln?',igtags='#fächerkartoffeln #kartoffeln #silvester #ofenkartoffeln #fitmitkev',
  oben=['Fächerkartoffeln?','Der Kochlöffel-Trick!'],
  sprecher='Fächerkartoffeln für Silvester. Der Trick: zwischen zwei Kochlöffeln einschneiden, so bleibt die Kartoffel unten ganz. Mit Knoblauchöl bestreichen und backen. Dann Käse in die Schlitze und noch mal kurz in den Ofen. Dazu ein schneller Kräuterquark. Eine Kartoffel hat nur {k} Kalorien.')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    lo,hi=WOERTER[key]; assert '!' not in sp and lo<=len(sp.split())<=hi, (key,len(sp.split()))
    assert 'skyr' not in sp.lower() and 'erythrit' not in sp.lower(), key
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','konditor','im glas','wie früher','höflich','gta','weihnachtsmarkt','advent'): assert w not in low,(key,w)
    assert not re.search(r'\busa\b',low), key
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k and k<=500, key
    assert all(len(z)<=24 for z in r['oben']), key
    out[key]=dict(titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=r['hook'],frage=r['frage'],igtags=r['igtags'],oben=r['oben'])
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr2912r_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
