# -*- coding: utf-8 -*-
# Test-Reel Sa 2.1.2027, 15:00 (T180 neu, Instagram fitmitkevclips): Käsespätzle-Waffeln statt Wackelpudding.
# Kev So 27.12.2026 im Dialog: „Ja, aber finde den Wackelpudding unnötig ehrlich gesagt gern da ein komplett neues“ und zu drei Vorschlägen
# (Käsespätzle-Waffeln, Käsestangen, Croissant-Waffeln): „bitte alle 3 mit einplanen, aber zeitlich darfst du natürlich bestimmen. Spätzle zuerst“.
# Muster: Reste-Frage + Waffeleisen (Kloß-Waffeln und Käsespätzle-Pfännchen waren Gewinner; beide als Test am 22.12., Variante ab 1.1.).
# 14-Tage-Prüfung So 27.12. (pruef14.py): Spätzle zuletzt 22./23.12. (Pfännchen) und Bild Skyr-Spätzle 26.12. (anderes Gericht); Waffeln 22.–26.12. (Kloß, Kartoffelpuffer, Käse-Schinken) → anderes Gericht.
# Bau-Teil unverändert aus tr0201.py.
import sys, json, re, glob
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen',T+'g112']+sorted(glob.glob(T+'g*'))
import schutz, suesse, tausch
from g112_data import macros4, NUT, PIECE, Z
for k,v in {'joghurt':(50,4,5,1.5),'haehnchen_gegart':(165,31,0,3.6),'jagdwurst_gefl':(150,15,1.5,9),'glasnudeln':(350,0.5,86,0.1),'goetterspeise':(340,84,1,0)}.items(): NUT.setdefault(k,v)
PIECE.setdefault('berliner',(70,(245,4.5,33,10)))
REIHE_ZAEHLT=True   # Kev Sa 26.12.2026, 20:16: Reihe weiterzählen, im Format „n von 10“ bis 10
R={}
R['KaesespaetzleWaffeln']=dict(key='KaesespaetzleWaffeln',titel='Käsespätzle-Waffeln',portion='pro Waffel',anzahl=4,vs=460,menge='4 Waffeln',
  zutaten=[Z('400 g','gekochte Spätzle (Reste oder Kühlregal)','','spaetzle',400),Z('2 Stück','Eier','','ei',st=2),Z('100 g','geriebener Käse light','','reibekaese',100),
           Z('1 Stück','Zwiebel','','zwiebel',st=1),Z('1 TL','Öl','','oel',5)],
  ex=['2 EL Schnittlauch (in Röllchen)','Salz, Pfeffer, Muskat'],exnut=[],
  intro='Käsespätzle vom Vortag werden in der Pfanne schnell trocken. Im Waffeleisen passiert das Gegenteil: Außen werden die Spätzle rundherum knusprig, innen schmilzt der Käse und zieht Fäden. Zwei Eier halten alles zusammen, obendrauf kommen selbst gebratene Röstzwiebeln: {k} kcal und {p} g Eiweiß pro Waffel statt 460 mit Butter, Bergkäse und fertigen Röstzwiebeln!',
  schritte=['Die Zwiebel in feine Ringe schneiden und in der Hälfte vom Öl bei mittlerer Hitze goldbraun braten.',
            'Die Eier mit Salz, Pfeffer und Muskat verquirlen. Spätzle und Käse dazugeben und alles gut vermengen.',
            'Das Waffeleisen vorheizen und dünn mit dem restlichen Öl einfetten. Ein Viertel der Masse hineingeben, den Deckel fest zudrücken und 5–6 Minuten backen, bis die Waffel goldbraun und knusprig ist. So alle 4 Waffeln backen.',
            'Mit Röstzwiebeln und Schnittlauch bestreuen. Dazu passt ein grüner Salat.'],
  schluss='Sind deine Käsespätzle schon fertig mit Käse? Dann reichen 50 g Käse extra.',hook='Käsespätzle übrig? Ab ins Waffeleisen 🧇',frage='Käsespätzle: mit Röstzwiebeln oder ohne?',igtags='#käsespätzle #waffeleisen #resteessen #spätzle #fitmitkev',
  oben=['Käsespätzle übrig?','Ab ins Waffeleisen!'],
  sprecher='Käsespätzle übrig? Ab ins Waffeleisen. Ei und Käse unterrühren, goldbraun backen, Röstzwiebeln darauf. Außen knusprig, innen zieht der Käse Fäden. Eine Waffel hat nur {k} Kalorien.')
NR={'KaesespaetzleWaffeln':('T180','D')}
REIHE=()
VERBOTEN=('abnehm','ohne zucker','zuckerfrei','kein zucker','zugesetzter zucker','xylit','kommentiere','konditor','im glas','höfliche menschen','weihnacht','advent','skyr','erythrit')
out={}
for key,r in R.items():
    A={key:r}; suesse.wahl(A); r=A[key]
    k,p,c,f=macros4(r); lab=r['portion']
    sp=r['sprecher'].format(k=k,p=p)
    assert '!' not in sp and 22<=len(sp.split())<=26, (key,len(sp.split()))
    for w in ('skyr','erythrit'): assert w not in sp.lower(),(key,w)                # die Stimme spricht beide Wörter schlecht
    reihe=REIHE_ZAEHLT and key in REIHE
    oben=r['oben_reihe'] if reihe else r['oben']; hook=r.get('hook_reihe',r['hook']) if reihe else r['hook']
    zut="\n".join(f"• {x['menge']} {x['name']}" for x in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(r['schritte']))+(f"\n\n{r['schluss']}" if r['schluss'] else ''); zus=suesse.zeile(r,macros4)
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({r['menge']}):\n{zut}\n\nSo geht's:\n{steps}\n\nNährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ''))
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    ig=schutz.beitrag(f"{hook} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{r['frage']}")[0:]+f"\n\n{r['igtags']}"
    fc=schutz.kommentar(tausch.einsetzen(f"{r['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}"))
    low=(ig+fc+' '+r['titel']+' '+sp+' '+' '.join(r['oben']+r.get('oben_reihe',[]))+' '+r.get('hook_reihe','')).lower()
    for w in VERBOTEN[:-2]: assert w not in low,(key,w)
    for w in ('usa','esn','gta'): assert not re.search(rf'\b{w}\b',low),(key,w)    # als ganzes Wort
    assert not re.search(r'wie früher(?!(, nur in leicht|\? nur in leicht))',low),(key,'„wie früher“ nur mit „in leicht“')
    assert not re.search(r'wie bei oma(?!, nur in leicht)',low),(key,'„wie bei Oma“ nur mit „in leicht“')
    assert '0' not in re.sub(r'https?://\S+|#\w+','',ig+fc), key
    assert len(ig)<=2200,(key,len(ig)); assert r['vs']>k
    assert r['portion']!='pro Portion' or k<=500, key
    assert 4<=len(r['igtags'].split())<=5 and '#abnehmen' not in r['igtags']
    for o in (r['oben'],r.get('oben_reihe',r['oben'])): assert len(o)==2 and all(len(z)<=26 for z in o), (key,[len(z) for z in o])
    out[key]=dict(nr=NR[key][0],anfang=NR[key][1],reihe=reihe,titel=r['titel'],kcal=k,eiweiss=p,kh=c,fett=f,sprecher=sp,ig=ig,fc=fc,vs=r['vs'],portion=lab,hook=hook,frage=r['frage'],igtags=r['igtags'],oben=oben)
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr0201b_texte.json','w'),ensure_ascii=False,indent=1)
    for k,v in out.items(): print(v['nr'],k,v['kcal'],v['eiweiss'],v['kh'],v['fett'],'statt',v['vs'],'| IG',len(v['ig']),'|',len(v['sprecher'].split()),'Wörter |',v['sprecher'])
