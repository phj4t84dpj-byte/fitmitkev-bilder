# -*- coding: utf-8 -*-
# Vier Test-Reels: „Aus X wird Brot“ und „ein Teig, zwei Ergebnisse“ (Kev Di 29.12.2026, 21:36). Aufbau wie trextra.py.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'passiert':(30,1.5,5,0.3),'baguette':(260,8.5,54,1.5),'lachsschinken':(115,22,1,3),'mienudeln':(350,12,70,1.5),'thunfisch':(105,24,0,1),'blumenkohl':(25,2,3,0.3),'kohlrabi':(25,2,4,0.1),'laugen':(275,9,52,3),'kasseler':(120,21,1,4),'blaubeeren':(45,0.7,8,0.5)}.items(): NUT.setdefault(k,v)
NUT.setdefault('bohnen_weiss',(95,6.5,12.5,0.6)); NUT.setdefault('sonnenblumenkerne',(600,22,12,51)); NUT.setdefault('sesam',(600,20,10,52))
R={}
R['BrokkoliBrot']=dict(key='BrokkoliBrot',titel='Brokkoli-Brot und Muffins aus einem Teig',portion='pro Scheibe',anzahl=16,vs=190,menge='8 Scheiben und 6 Muffins',
  zutaten=[Z('500 g','Brokkoli','','brokkoli',500),Z('200 g','zarte Haferflocken','','haferflocken',200),Z('4 Stück','Eier','','ei',st=4),Z('250 g','körniger Frischkäse','','huettenkaese',250),Z('60 g','geriebener Käse light (für obendrauf)','','reibekaese',60),Z('30 g','Kürbiskerne','','kuerbiskerne',30)],
  ex=['1 Päckchen Backpulver','1½ TL Salz, 1 Prise Muskat'],exnut=[],
  intro='Aus einem Brokkoli werden ein kleines Brot und sechs Muffins, ganz ohne Weizenmehl. Alles kommt in den Mixer, der Teig reicht für beide Formen. Das Brot schmeckt mild und bleibt saftig, die Muffins sind perfekt zum Mitnehmen: {k} kcal und {p} g Eiweiß pro Scheibe statt 190 für eine dicke Scheibe Körnerbrot mit Butter! Ein Muffin hat rund {m} kcal.',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen. Eine kleine Kastenform (20 cm) mit Backpapier und 6 Muffinmulden mit Förmchen auslegen.',
            'Den Brokkoli in Röschen teilen, 5 Minuten dämpfen, abkühlen lassen und in einem Tuch gut ausdrücken. Das ist wichtig, sonst wird das Brot nass.',
            'Brokkoli, Eier, körnigen Frischkäse, Haferflocken, Backpulver und Gewürze sehr fein mixen und 10 Minuten quellen lassen.',
            'Die Hälfte in die Kastenform, den Rest in die Mulden füllen. Käse und Kürbiskerne daraufstreuen.',
            'Muffins 25 Minuten, Brot 45–50 Minuten backen. Vor dem Schneiden ganz auskühlen lassen.'],
  schluss='',hook='Brokkoli übrig? Mach Brot draus, und Muffins gleich dazu 🥦',frage='Was nimmst du: das Brot oder die Muffins?',tags='#brokkolibrot #brotbacken #muffins #eiweißbrot #fitmitkev',
  oben=['Brokkoli übrig?','Mach Brot draus!'],anfang='F',
  sprecher='Brokkoli übrig? Mach Brot draus. Mit Eiern, Frischkäse und Haferflocken mixen, ab in die Form, Käse darauf und backen. Eine Scheibe hat nur {k} Kalorien.')
R['KartoffelBrot']=dict(key='KartoffelBrot',titel='Kartoffelbrot ohne Weizenmehl',portion='pro Scheibe',anzahl=12,vs=210,menge='12 Scheiben, Kastenform 25 cm',
  zutaten=[Z('500 g','Kartoffeln (mehligkochend)','','kartoffeln',500),Z('200 g','zarte Haferflocken','','haferflocken',200),Z('3 Stück','Eier','','ei',st=3),Z('150 g','Magerquark','','quark',150),Z('25 g','Sonnenblumenkerne','','sonnenblumenkerne',25)],
  ex=['1 Päckchen Backpulver','1½ TL Salz, 1 TL Brotgewürz','zum Belegen: Frischkäse und Schnittlauch'],exnut=[],
  intro='Kartoffeln vom Vortag übrig? Daraus wird ein ganzes Brot, ohne Weizenmehl, ohne Hefe und ohne Kneten. Die Kartoffeln halten es innen weich und saftig, die Kruste wird goldbraun: {k} kcal und {p} g Eiweiß pro Scheibe statt 210 für eine dicke Scheibe Kartoffelbrot mit Butter!',
  schritte=['Die Kartoffeln schälen, weich kochen, ausdampfen lassen und fein zerdrücken (oder gekochte vom Vortag nehmen).',
            'Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Kastenform (25 cm) mit Backpapier auslegen. Die Haferflocken fein mahlen.',
            'Kartoffeln, Eier, Quark, Haferflocken, Backpulver, Salz und Brotgewürz verrühren und 10 Minuten quellen lassen.',
            'In die Form füllen, glatt streichen und mit den Sonnenblumenkernen bestreuen.',
            '55–60 Minuten backen. Wird es oben zu dunkel, mit Backpapier abdecken. Ganz auskühlen lassen, dann in 12 Scheiben schneiden.'],
  schluss='Getoastet wird es außen richtig knusprig.',hook='Kartoffeln übrig? Mach Brot draus 🥔 ohne Hefe und ohne Kneten:',frage='Kartoffelbrot: mit Frischkäse oder mit Marmelade?',tags='#kartoffelbrot #brotbacken #ohnehefe #kartoffeln #fitmitkev',
  oben=['Kartoffeln übrig?','Mach Brot draus!'],anfang='F',
  sprecher='Kartoffeln übrig? Mach Brot draus. Zerdrücken, mit Eiern, Quark und Haferflocken verrühren, Kerne darauf und goldbraun backen. Eine Scheibe hat nur {k} Kalorien.')
R['BohnenBrot']=dict(key='BohnenBrot',titel='Brot aus weißen Bohnen',portion='pro Scheibe',anzahl=12,vs=190,menge='12 Scheiben, Kastenform 25 cm',
  zutaten=[Z('500 g','weiße Bohnen (Dose, abgetropft)','','bohnen_weiss',500),Z('4 Stück','Eier','','ei',st=4),Z('150 g','zarte Haferflocken','','haferflocken',150),Z('100 g','Magerquark','','quark',100),Z('20 g','Kürbiskerne','','kuerbiskerne',20),Z('10 g','Sesam','','sesam',10)],
  ex=['1 Päckchen Backpulver','1½ TL Salz, 1 TL Brotgewürz','zum Belegen: Frischkäse und Gurke'],exnut=[],
  intro='Zwei Dosen weiße Bohnen, ein Mixer, und am Ende steht ein helles, weiches Brot auf dem Tisch. Die Bohnen schmeckst du kaum heraus, sie machen den Teig cremig und bringen Eiweiß. Ohne Weizenmehl, ohne Hefe und ohne Kneten: {k} kcal und {p} g Eiweiß pro Scheibe statt 190 für eine dicke Scheibe Körnerbrot mit Butter!',
  schritte=['Den Ofen auf 180 °C Ober-/Unterhitze vorheizen und eine Kastenform (25 cm) mit Backpapier auslegen.',
            'Die Bohnen abgießen, gründlich abspülen und sehr gut abtropfen lassen.',
            'Bohnen, Eier und Quark ganz glatt mixen. Haferflocken, Backpulver, Salz und Brotgewürz dazugeben, noch einmal kurz mixen und 10 Minuten quellen lassen.',
            'In die Form füllen und mit Sesam und Kürbiskernen bestreuen.',
            '50–55 Minuten goldbraun backen, ganz auskühlen lassen und in 12 Scheiben schneiden.'],
  schluss='',hook='Bohnen im Schrank? Mach Brot draus 😳 ohne Hefe und ohne Kneten:',frage='Brot aus Bohnen: probierst du es oder eher nicht?',tags='#bohnenbrot #brotbacken #ohnehefe #eiweißbrot #fitmitkev',
  oben=['Bohnen im Schrank?','Mach Brot draus!'],anfang='F',
  sprecher='Bohnen im Schrank? Mach Brot draus. Mit Eiern und Quark mixen, Haferflocken dazu, Kerne darauf und goldbraun backen. Eine Scheibe hat nur {k} Kalorien.')
R['MandarinenHafer']=dict(key='MandarinenHafer',titel='Mandarinen-Haferkuchen und Muffins aus einem Teig',portion='pro Scheibe',anzahl=16,vs=290,menge='8 Scheiben und 6 Muffins',
  zutaten=[Z('300 g','Mandarinen (geschält, für den Teig)','','mandarinen',300),Z('250 g','zarte Haferflocken','','haferflocken',250),Z('3 Stück','Eier','','ei',st=3),Z('150 g','Magerquark','','quark',150),Z('90 g','Erythrit','','erythrit',90),Z('200 g','Skyr (für die Creme)','','skyr',200),Z('100 g','Mandarinen (für obendrauf)','','mandarinen',100)],
  ex=['1 Päckchen Backpulver','1 TL Vanilleextrakt','1 Prise Salz'],exnut=[],
  intro='Ein Teig, zwei Kuchen: Mandarinen, Haferflocken, Eier und Quark kommen zusammen in den Mixer. Eine Hälfte wird ein kleiner Kastenkuchen, die andere sechs Muffins, ganz ohne Weizenmehl und ohne Butter. Obendrauf eine dünne weiße Creme: {k} kcal und {p} g Eiweiß pro Scheibe statt 290 für ein Stück Rührkuchen mit Mandarinen! Ein Muffin hat rund {m} kcal.',
  schritte=['Den Ofen auf 175 °C Ober-/Unterhitze vorheizen. Eine kleine Kastenform (20 cm) mit Backpapier und 6 Muffinmulden mit Förmchen auslegen.',
            '300 g Mandarinen, Eier, Quark, 80 g Erythrit, Vanille und Salz fein mixen. Haferflocken und Backpulver dazugeben, glatt mixen und 10 Minuten quellen lassen.',
            'Die Hälfte in die Kastenform, den Rest in die Mulden füllen.',
            'Muffins 22–25 Minuten, Kuchen 40–45 Minuten backen und auskühlen lassen.',
            'Skyr mit dem restlichen Erythrit verrühren, daraufstreichen und mit Mandarinen belegen.'],
  schluss='',hook='Mandarinen übrig? Ab in den Teig 🍊',frage='Was nimmst du: Kuchen oder Muffin?',tags='#mandarinenkuchen #haferflocken #muffins #backen #fitmitkev',
  oben=['Mandarinen übrig?','Ab in den Teig!'],anfang='F',
  sprecher='Mandarinen übrig? Ab in den Teig. Mit Eiern und Quark mixen, Haferflocken dazu, backen, weiße Creme und Mandarinen darauf. Eine Scheibe hat nur {k} Kalorien.')
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','höfliche menschen','weihnacht','advent','plätzchen','silvester')
def klar(s): return s
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); m=round(macros4(dict(r,anzahl=12))[0]/5)*5; lab=r['portion']; sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)
    oben=[z.format(k=k) for z in r['oben']]
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p,m=m)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    t4=r['tags'].split(); tags4=' '.join(t4[:3]+t4[-1:])
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{r['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")+f"\n\n{r['tags']}"
    fb=schutz.beitrag(f"{r['hook']} {vgl}\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{tags4}")
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    yt_titel=f"{r['titel']} – nur {k} kcal {lab} #shorts"
    yt=f"{r['hook']} {vgl}\n\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}\n\n{r['tags']} #shorts"
    low=(ig+fc+fb+' '+yt+yt_titel+sp+' '.join(oben)).lower()
    for w in VERBOTEN: assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(rf'\b{w}\b',low),(key,w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc+fb), key
    assert len(ig)<=2200,(key,len(ig)); assert len(yt_titel)<=100,(key,len(yt_titel)); assert r['vs']>k and k<=500, key
    assert all(len(z)<=26 for z in oben),(key,oben)
    out[key]=dict(anfang=r['anfang'],titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,vs=r['vs'],portion=lab,sprecher=sp,oben=oben,hook=r['hook'],frage=r['frage'],tags=r['tags'],fb=fb,fc=fc,ig=ig,yt_titel=yt_titel,yt=yt)
if __name__=='__main__':
    json.dump(out,open('/home/claude/fitmitkev-bilder/tools/testreels/trbrot_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| FB',len(v['fb']),'IG',len(v['ig']),'YT',len(v['yt_titel']),'|',len(v['sprecher'].split()),'W |',v['sprecher'])
