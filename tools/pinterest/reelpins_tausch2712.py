# Reel-Pins nach Weihnachten umstellen (24.12.2026): keine Plätzchen-Pins mehr, dafür zwei Reels für Silvester.
#   v26 So 27.12., 16:15: Kokosmakronen  -> Käsespätzle im Raclette-Pfännchen (bereinigtes Video ohne Mischbild)
#   v28 Mo 28.12., 16:15: Bienenstich    -> Käse-Puffs aus 4 Zutaten
#   v34 Do 31.12., 16:15: Zimtsterne     -> Bienenstich (rückt von v28 hierher)
# Kokosmakronen und Zimtsterne fallen raus (Plätzchen, nächste Saison). Nur noch nicht eingeplante Pins werden angefasst (v25 aufwärts).
# Aufruf einmal: python3 reelpins_tausch2712.py   (ändert reelpins.json; ein zweiter Aufruf ändert nichts mehr)
import json, re
R='/home/claude/fitmitkev-bilder'; HF='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
BID={'Herzhaft unter 500 kcal':'620863567320330675'}; YT='https://www.youtube.com/@fitmitkev'
def unschutz(t):
    while re.search(r'(?<=\d)O',t): t=re.sub(r'(?<=\d)O','0',t)
    return re.sub(r'\bO(?=[,.]\d)','0',t)
def beschreibung(text):
    zeilen=[]; zut=[]
    for l in unschutz(text).split('\n'):
        l=l.strip()
        if not l or l.startswith(('#','🎬','http','Rezept von','📌','Bleib satt','Schmeckt nach','👉','🔄')) or 'abnehm' in l.lower() or 'youtube' in l.lower(): continue
        if l.startswith('•'): zut.append(l[1:].strip()); continue
        if l.startswith('Zutaten'): zeilen.append(l.rstrip(':')+':'); continue
        zeilen.append(l)
    zeilen=[l if l[-1] in '.!?:)🤤😍🤗🧀' or l.startswith('Zutaten') else l+'.' for l in zeilen]
    zl=[l+' '+', '.join(zut)+'.' for l in zeilen if l.startswith('Zutaten')]
    rest=[l for l in zeilen if not l.startswith('Zutaten') and not re.match(r'^\d\. ',l) and not l.startswith(('Nährwerte','Zeit','So geht'))]
    nw=[l for l in zeilen if l.startswith('Nährwerte')]
    out=rest[:1]+zl[:1]+nw[:1]+rest[1:2]
    s=' '.join(out); end=' Mehr Rezepte auf meinem YouTube-Kanal Fitmitkev.'
    while len(s)+len(end)>500:
        s=s[:s.rstrip(' .').rfind('. ',0,len(s)-2)+1] if '. ' in s[:-2] else s[:480-len(end)]
    return s.strip()+end
NEU={}
for key,datei,k,video,titel in (('KaesespaetzleRacletteReel','tr2212_texte.json','KaesespaetzlePfaennchen','reels2712/KaesespaetzlePfaennchen_D_sauber.mp4','Käsespätzle im Raclette-Pfännchen – nur {k} kcal pro Pfännchen'),
                                ('KaesePuffsReel','tr2312_texte.json','KaesePuffs','testreels2312/KaesePuffs_C.mp4','Käse-Puffs aus 4 Zutaten – nur {k} kcal pro Stück')):
    t=json.load(open(f'{R}/tools/testreels/{datei}',encoding='utf-8'))[k]; b='Herzhaft unter 500 kcal'
    NEU[key]=dict(key=key,name=t['titel'],video=HF+video,board=b,boardId=BID[b],title=titel.format(k=t['kcal']),desc=beschreibung(t['ig']),link=YT)
P=json.load(open(f'{R}/tools/pinterest/reelpins.json',encoding='utf-8')); N={str(p['n']):p for p in P}
if N['26']['key']=='Kokosmakronen':
    assert N['28']['key']=='BienenstichReel' and N['34']['key']=='Zimtsterne'
    bien={k:v for k,v in N['28'].items() if k not in ('n','date')}
    for n,neu in (('26',NEU['KaesespaetzleRacletteReel']),('28',NEU['KaesePuffsReel']),('34',bien)):
        alt=N[n]; alt_n,alt_d=alt['n'],alt['date']; alt.clear(); alt.update(n=alt_n,**neu,date=alt_d)
    json.dump(P,open(f'{R}/tools/pinterest/reelpins.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('umgestellt')
else: print('schon umgestellt')
for n in ('25','26','27','28','34'):
    p=N[n]
    for x in (p['title'],p['desc']): assert 'abnehm' not in x.lower() and not re.search(r'ohne Zucker|zuckerfrei|kein Zucker|\bUSA\b|Konditor|xylit|\bESN\b',x,re.I),(n,x[:200])
    assert len(p['title'])<=100 and len(p['desc'])<=500,(n,len(p['title']),len(p['desc']))
    print(n,p['date'],p['board'],'|',p['title'],'|',p['video'].split('/main/')[1]); print('   ',len(p['desc']),p['desc'])
assert len({str(p['n']) for p in P})==len(P)
