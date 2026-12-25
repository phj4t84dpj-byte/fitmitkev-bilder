# -*- coding: utf-8 -*-
# Öffentliche Reels Mo 28.12.2026 (Facebook + Instagram): 16:50 Hack-Muffins mit Käsekern (15 s) · 19:00 Mini-Langos ohne Fritteuse (erstes der vier Reels mit 20–22 s, 28.12.–3.1.;
#   Variante des Bild-Treffers „Langos ohne Fritteuse“, zuletzt 18.12.: klein fürs Silvester-Buffet, Teig mit Quark, weil die Stimme „Quark“ sagt).
# Aufbau wie die Test-Reels (kurze Frage oben, Stimme, Untertitel). Hack-Muffins: EIN Muse-Rohvideo (15 s). Mini-Langos: ZWEI Rohvideos (MiniLangos, MiniLangosB), Schnitt in plan2812r.py.
# Nährwerte über die gemeinsame Tabelle (NUT). WOERTER: erlaubte Länge des Sprechtexts je Reel (15 s: 22–26 Wörter, 20–22 s: 36–44 Wörter).
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
WOERTER={'HackMuffins':(22,26),'MiniLangos':(36,44)}
R={}
R['HackMuffins']=dict(key='HackMuffins',titel='Hack-Muffins mit Käsekern',portion='pro Stück',anzahl=12,vs=190,menge='12 Stück, Muffinblech',
  zutaten=[Z('500 g','Rinderhack (mager)','','hack',500),Z('120 g','Mozzarella light (in 12 Würfeln)','','mozzarella',120),Z('100 g','Magerquark','','quark',100),
           Z('40 g','Zarte Haferflocken','','haferflocken',40),Z('1 Stück','Ei','','ei',st=1),Z('1 Stück','Zwiebel','','zwiebel',st=1),
           Z('2 EL','Ketchup','','ketchup',30),Z('1 EL','Senf','','senf',15)],
  ex=['1 TL Paprikapulver','2 EL gehackte Petersilie','1 TL Salz, Pfeffer','1 TL Öl für die Form'],exnut=[[45,0,0,5]],
  intro='Hackbraten für das Silvester-Buffet, den man aus der Hand essen kann: würziges Hack, im Muffinblech gebacken, und in jedem Stück steckt ein Kern aus Mozzarella, der beim Aufschneiden herausläuft. Sie schmecken warm und kalt und lassen sich gut am Vortag backen: {k} kcal und {p} g Eiweiß pro Stück statt 190 für ein Stück klassischen Hackbraten mit Käse!',
  schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen und ein Muffinblech dünn mit Öl auspinseln. Die Zwiebel fein würfeln.',
            'Hack, Ei, Zwiebel, Haferflocken, Quark, Senf, Paprikapulver, Petersilie, Salz und Pfeffer gründlich vermengen.',
            'Die Hälfte der Masse in die 12 Mulden drücken und je einen Würfel Mozzarella in die Mitte setzen. Mit der restlichen Masse bedecken und die Ränder gut verschließen.',
            'Mit Ketchup bestreichen und 20–22 Minuten backen. 5 Minuten ruhen lassen und aus der Form heben.'],
  schluss='',hook='Hackbraten als Muffin, mit Käsekern 🧀',frage='Silvester-Buffet: Frikadellen oder Hack-Muffins?',igtags='#hackmuffins #fingerfood #silvester #partysnack #fitmitkev',
  oben=['Hackbraten als Muffin?','Mit flüssigem Käsekern!'],
  sprecher='Hackbraten als Muffin, mit Käsekern. Hack würzen, ins Muffinblech drücken, Käse in die Mitte, noch mal Hack darauf und backen. Ein Stück hat nur {k} Kalorien.')
R['MiniLangos']=dict(key='MiniLangos',titel='Mini-Langos ohne Fritteuse',portion='pro Stück',anzahl=8,vs=325,menge='8 Stück',
  zutaten=[Z('300 g','Dinkelmehl','','dinkelmehl',300),Z('250 g','Magerquark','','quark',250),Z('1 Päckchen','Backpulver','','backpulver',0),
           Z('2 Zehen','Knoblauch','','knoblauch',0),Z('80 g','Reibekäse light','','reibekaese',80),Z('1 EL','Olivenöl','','oel',10)],
  ex=['100 ml lauwarmes Wasser','1 TL Salz','½ Bund Schnittlauch'],exnut=[],
  intro='Langos kennst du von der Kirmes. Für das Silvester-Buffet gibt es ihn bei mir als Mini und ganz ohne Fritteuse: Der Teig aus Quark und Mehl wird in der Pfanne mit ganz wenig Öl knusprig, dann kommen Knoblauchwasser, Quark-Creme und Käse darauf. {k} kcal und {p} g Eiweiß pro Stück statt 325 für einen frittierten in dieser Größe!',
  schritte=['Mehl, 150 g Quark, Backpulver, ½ TL Salz und 100 ml lauwarmes Wasser zu einem glatten Teig kneten. In 8 Stücke teilen und jedes zu einem kleinen Fladen (ca. 10 cm) ausrollen.',
            'Eine beschichtete Pfanne dünn mit Öl auspinseln und stark erhitzen. Die Fladen je 2–3 Minuten pro Seite backen, bis sie Blasen werfen und goldbraun sind.',
            'Den Knoblauch pressen und mit 2 EL Wasser und ½ TL Salz verrühren. Die heißen Fladen damit bestreichen.',
            'Den restlichen Quark mit 1–2 EL Wasser glatt rühren, auf die Fladen streichen und mit Käse und Schnittlauch bestreuen.'],
  schluss='',hook='Langos ohne Fritteuse, als Mini für Silvester 🧄',frage='Langos: mit Käse oder nur mit Knoblauch?',igtags='#langos #silvester #fingerfood #ohnefritteuse #fitmitkev',
  oben=['Langos ohne Fritteuse?','Geht in der Pfanne!'],
  sprecher='Langos für Silvester, ganz ohne Fritteuse. Mehl, Quark und Backpulver verkneten, kleine Fladen ausrollen und in der Pfanne backen, bis sie Blasen werfen. Dann Knoblauchwasser drauf, mit Quark bestreichen und Käse darüber. Außen knusprig, innen weich. Ein Mini-Langos hat nur {k} Kalorien.')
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
    json.dump(out,open(T+'testreels/tr2812r_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
