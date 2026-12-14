# Pinterest-Video-Pins aus allen gelaufenen Fitmitkev-Reels (Kev 14.12., 13:36: „Du kannst auch gern alle Reels die wir hatten da hochladen und planen jeden Tag 2“)
# Instagram-Fassung (ohne Facebook-Folgen-Karte), Text aus Reel-Daten, bereinigt (kein „ohne Zucker“, kein „abnehm“, Schutz-O zurück zu 0).
import json, ast, re, glob, os
from datetime import datetime, timedelta
R='/home/claude/fitmitkev-bilder'; HF='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
BID={'Leichte Kuchen':'620863567320330673','Bowls':'620863567320330674','Herzhaft unter 500 kcal':'620863567320330675','Frühstück':'620863567320330676','Weihnachtsbäckerei':'620863567320330677'}
def unschutz(t):
    while re.search(r'(?<=\d)O',t): t=re.sub(r'(?<=\d)O','0',t)
    return re.sub(r'\bO(?=[,.]\d)','0',t)
def sauber(t):
    t=unschutz(t)
    t=re.sub(r'(,\s*|\s+und\s+|\s+&\s+)ohne (Zucker|Zuckerzusatz)','',t,flags=re.I)
    t=re.sub(r'\bohne (Zucker|Zuckerzusatz)[,:]?\s*','',t,flags=re.I)
    t=re.sub(r'\s*(zuckerfrei|kein Zucker)','',t,flags=re.I)
    return re.sub(r'  +',' ',t)
def beschreibung(text):
    zeilen=[]; zut=[]
    for l in sauber(text).split('\n'):
        l=l.strip()
        if not l or l.startswith(('#','🎬','http','Rezept von','📌','Bleib satt','Schmeckt nach','👉')) or 'abnehm' in l.lower() or 'youtube' in l.lower(): continue
        if l.startswith('•'): zut.append(l[1:].strip()); continue
        if l.startswith('Zutaten'): zeilen.append(l.rstrip(':')+':'); continue
        if l.startswith('Lieber mit Zucker'): continue
        zeilen.append(l)
    zeilen=[l if l[-1] in '.!?:)🤤😍🤗🥝' or l.startswith('Zutaten') else l+'.' for l in zeilen]
    zl=[l+' '+', '.join(zut)+'.' for l in zeilen if l.startswith('Zutaten')]
    rest=[l for l in zeilen if not l.startswith('Zutaten') and not re.match(r'^\d\. ',l) and not l.startswith(('Nährwerte','Zeit'))]
    nw=[l for l in zeilen if l.startswith('Nährwerte')]
    out=rest[:1]+zl[:1]+nw[:1]+rest[1:]
    s=' '.join(out); end=' Mehr Rezepte auf meinem YouTube-Kanal Fitmitkev.'
    while len(s)+len(end)>500:
        s=s[:s.rstrip(' .').rfind('. ',0,len(s)-2)+1] if '. ' in s[:-2] else s[:480-len(end)]
    return s.strip()+end
def board(name):
    if re.search(r'Döner|Cheeseburger|Käse-Sterne|Kartoffel',name): return 'Herzhaft unter 500 kcal'
    if 'Bowl' in name: return 'Bowls'
    if re.search(r'Plätzchen|Kipferl|Zimtstern|Makronen|Lebkuchen|Nussecken|1 Teig',name,re.I): return 'Weihnachtsbäckerei'
    return 'Leichte Kuchen'
rows=[]
# 1) YouTube-Shorts-Liste (enthält die älteren Reels mit Video-Link)
for p in json.load(open(f'{R}/tools/ytshorts/shorts_posts.json')):
    i=ast.literal_eval(p['info']) if isinstance(p['info'],str) else p['info']
    t=sauber(i['youtubeData']['title'].replace('#shorts','')).strip(' –-,')
    t=re.sub(r'\s*–\s*\d+ kcal.*$','',t)
    rows.append(dict(key=p['key'],name=t,video=i['media'][0],text=i['text'],lief=p['date']))
# 2) Dezember-Reels aus den Reel-Daten
EXTRA={'Gewuerzkuchen':'reels07/Gewuerzkuchen_voiceover.mp4','LavaCake':'reels07/LavaCake_voiceover.mp4','Donauwelle':'reels0812/Donauwelle_voiceover.mp4',
 'KaesekuchenOhneBoden':'reels0912/KaesekuchenOhneBoden_v4_untertitel.mp4','WeisserKalterHund':'reels0912/WeisserKalterHund_v4_untertitel.mp4','Zitronenkuchen':'reels0912/Zitronenkuchen_untertitel.mp4',
 'QuarkSchokokern':'reels1012/QuarkSchokokern_v4_voiceover.mp4','EinTeigDreiSorten':'reels1012/EinTeigDreiSorten_v4_voiceover.mp4','KaeseSterne':'reels1112/KaeseSterne_v4_untertitel.mp4',
 'PinguiBowlReel':'reels1112/PinguiBowl_untertitel.mp4','SpekZimtstern':'reels1112/SpekZimtstern_untertitel.mp4','MilchschnitteBowlReel':'reels1212/MilchschnitteBowl_untertitel.mp4',
 'KalterHundReel':'reels1212/KalterHund_untertitel.mp4','KaeseSahneReel':'reels1212/KaeseSahne_voiceover.mp4','BienenstichReel':'reels1312/Bienenstich_voiceover.mp4',
 'PhiladelphiaReel':'reels1312/PhiladelphiaTorte2_voiceover.mp4','TiramisuKuchenReel':'reels1312/TiramisuKuchen_voiceover.mp4','SpekSkyrReel':'reels1312/SpekSkyr_voiceover.mp4',
 'ButterkuchenReel':'reels1412/Butterkuchen_untertitel.mp4','FrankfurterKranzReel':'reels1412/FrankfurterKranz_untertitel.mp4'}
schon={r['key'] for r in rows}
def walk(o):
    if isinstance(o,dict):
        if o.get('key') in EXTRA and o.get('key') not in schon and ('ig' in o or 'fc' in o):
            schon.add(o['key']); rows.append(dict(key=o['key'],name=sauber(o.get('titel') or o['key']),video=HF+EXTRA[o['key']],text=o.get('fc') or o.get('ig'),lief=o.get('date'))); return
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for f in sorted(glob.glob(f'{R}/tools/reels07/*.json'))+sorted(glob.glob('/home/claude/ws/reels*/reels_*.json')):
    if 'metricool' not in f: walk(json.load(open(f)))
fehlt=set(EXTRA)-schon; print('fehlt:',fehlt)
heute='2026-12-14T23:59'
rows=[r for r in rows if r['lief'][:16]<=heute]
rows.sort(key=lambda r:r['lief'])
# abwechselnd süß/herzhaft verteilen ist nicht nötig; ältere zuerst
TIMES=['10:05','16:15']; d0=datetime(2026,12,15); out=[]
for i,r in enumerate(rows):
    b=board(r['name']); day=d0+timedelta(days=i//2)
    title=r['name'][:100]; desc=beschreibung(r['text'])
    for x in (title,desc): assert 'abnehm' not in x.lower() and not re.search(r'ohne Zucker|zuckerfrei|kein Zucker',x,re.I),(r['key'],x[:200])
    out.append(dict(n=i+1,key=r['key'],name=r['name'],video=r['video'],board=b,boardId=BID[b],title=title,desc=desc,link='https://www.youtube.com/@fitmitkev',date=f"{day:%Y-%m-%d}T{TIMES[i%2]}:00"))
json.dump(out,open(f'{R}/tools/pinterest/reelpins.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['n'],o['date'],o['board'][:12],'|',o['title'],'|',o['video'].split('/main/')[1])
