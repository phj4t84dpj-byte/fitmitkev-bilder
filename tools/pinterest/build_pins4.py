# Pinterest-Pins Runde 4 (ab Sa 26.12.2026, 18:20 = n140) – Rezepte aus G126–G134 ohne Pin; Basis: build_pins3.py. Kein Weihnachtsgebäck mehr, Silvester und Herzhaftes zuerst.
# Pinterest-Pins Runde 2 (Vorlage) (Kev 28.11., 21:45: „Plan unsere sachen bitte wieder bei Pinterest rein mit LINK zu unserem Youtube Kanal“)
# Rezepte aus G91–G106, die noch keinen Pin haben; gleicher Look wie Runde 1 (1000x1500); Link = YouTube-Kanal.
import json, re, os, glob, textwrap
from datetime import datetime, timedelta
from PIL import Image, ImageDraw, ImageFont
R='/home/claude/fitmitkev-bilder'; F=f'{R}/tools/fonts/gf/ofl' if os.path.isdir(f'{R}/tools/fonts/gf/ofl') else '/tmp/claude-0/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/scratchpad/fonts/gf/ofl'
NAVY=(18,33,63); RED=(193,32,43)
fP=lambda n: ImageFont.truetype(f'{F}/poppins/Poppins-Bold.ttf',n)
fS=lambda n: ImageFont.truetype(f'{F}/poppins/Poppins-SemiBold.ttf',n)
YT='https://www.youtube.com/@fitmitkev'
BID={'Leichte Kuchen':'620863567320330673','Bowls':'620863567320330674','Herzhaft unter 500 kcal':'620863567320330675','Frühstück':'620863567320330676','Weihnachtsbäckerei':'620863567320330677'}
TAGS={'Leichte Kuchen':'#leichtbacken #kalorienarm #kuchenrezepte','Bowls':'#kuchenbowl #kalorienarm #proteinreich','BowlH':'#mealprep #kalorienarm #proteinreich','Herzhaft unter 500 kcal':'#kalorienarmkochen #leichterezepte #familienessen','Frühstück':'#gesundesfrühstück #kalorienarm #proteinfrühstück','Weihnachtsbäckerei':'#weihnachtsbäckerei #plätzchen #kalorienarm'}
WEIH=re.compile(r'Plätzchen|Kipferl|Stollen|Lebkuchen|Dominostein|Spekulatius|Zimtstern|Makronen|Rumkugel|Crossies|Engelsaugen|Spritzgebäck|Printen|Pfeffernüss|Vanillekipferl|Elisen|Bethmännchen|Butterplätzchen|Weckmann|Christstollen|Florentiner|Spitzbuben|Heidesand',re.I)
AUS={'LotusTiramisu','GebrannteMandeln','Milchbroetchen','EntenbrustRotkohl'}   # Überschrift im Bild mit Heiligabend, Weihnachtsmarkt oder Feiertag
FEST={'KaeseTannenbaumBuch','Herrencreme','Himbeertraum','CappuccinoKuchen'}         # „Festtags…“: zuerst
NACHFEST=re.compile(r'Weihnacht|Advent|Nikolaus|Bratapfel|Glühwein|Heiligabend|Schnee|Zimtstern|Mutzen|Eierpunsch',re.I)
FRUEH=re.compile(r'Oats|Porridge|Pancake|Frühstück|Omelett|Waffel|Poffertjes|Brötchen|Crêpes|Overnight|Granola|Müsli|Toast|Strammer',re.I)
done={r['name'] for f in ('pins.json','pins2.json','pins3.json') for r in json.load(open(f'{R}/tools/pinterest/'+f))}
def unschutz(t):
    while re.search(r'(?<=\d)O',t): t=re.sub(r'(?<=\d)O','0',t)
    t=re.sub(r'\bO(?=[,.]\d)','0',t)
    return t.replace('Rezept von Fitmitkev 💪\n','')
def parse(fc):
    steps=re.findall(r'^\d\. (.+)$',fc,flags=re.M)
    nw=re.search(r'Nährwerte (pro [^:]+): ca\. (\d+) kcal \| (\d+) g Eiweiß',fc)
    return steps,nw
def board(name,suess):
    if 'Bowl' in name: return 'Bowls'
    if re.search(r'Pizza|Hawaii|Strammer',name): return 'Herzhaft unter 500 kcal'
    if WEIH.search(name): return 'Weihnachtsbäckerei'
    if FRUEH.search(name): return 'Frühstück'
    return 'Leichte Kuchen' if suess else 'Herzhaft unter 500 kcal'
def desc(fc,b,suess,name):
    steps,nw=parse(fc)
    if b=='Bowls' and not suess: b='BowlH'
    nwt=f" {'P'+nw.group(1)[1:]} ca. {nw.group(2)} kcal und {nw.group(3)} g Eiweiß." if nw else ''
    yt=' Mehr Rezepte auf meinem YouTube-Kanal Fitmitkev.'
    tags=' '+TAGS[b]; pre="Zutaten mit Mengen siehe Bild. So geht's: "
    S=lambda st:' '.join(f'{i}. {x}' for i,x in enumerate(st,1))
    clean=[re.sub(r'\s*\([^)]*\)','',x).replace(' Ober-/Unterhitze','') for x in steps]
    for c in [pre+S(steps)+nwt+yt+tags, pre+S(clean)+nwt+yt+tags, pre+S(clean)+nwt+yt]:
        if len(c)<=500: return c
    st=list(clean)
    while len(pre+S(st)+nwt+yt)>500:
        i=max(range(len(st)-1),key=lambda j:len(st[j])) if len(st)>1 else 0
        w=st[i].rstrip(' …').rsplit(' ',1)[0].rstrip(',;'); st[i]=w+' …'
    return pre+S(st)+nwt+yt
def pin_image(fn,name,kcal,unit):
    src=Image.open(f"{R}/boards/{fn}").convert('RGB').resize((1000,1250),Image.LANCZOS)
    im=Image.new('RGB',(1000,1500),(233,219,199)); top=Image.new('RGB',(1000,250)); d=ImageDraw.Draw(top)
    for y in range(250):
        t=y/249; d.line([(0,y),(1000,y)],fill=(int(240-14*t),int(229-18*t),int(212-22*t)))
    im.paste(top,(0,0)); im.paste(src,(0,250)); d=ImageDraw.Draw(im); size=64
    while True:
        f=fP(size); lines=textwrap.wrap(name,width=max(8,int(1900/size)))
        if len(lines)<=2 and all(d.textlength(l,font=f)<=930 for l in lines): break
        size-=2
    lh=size*1.12; y0=(170-lh*len(lines))/2+12
    for i,l in enumerate(lines): d.text((500,y0+i*lh),l,font=f,fill=NAVY,anchor='mt')
    d.text((500,190),f"nur {kcal} kcal {unit} · leicht & lecker",font=fS(36),fill=RED,anchor='mt')
    return im
rec={}
for g in range(126,135):
    fs=sorted(glob.glob(f'{R}/tools/g{g}/*_posts.json'))+sorted(glob.glob(f'/home/claude/ws/g{g}/out/g{g}_posts.json'))
    for f in fs:
        for p in json.load(open(f)):
            if not isinstance(p,dict) or 'fc' not in p or 'media' not in p: continue
            if re.search(r'ohne Zucker|zuckerfrei|kein Zucker',p['fc']+p.get('text',''),re.I): continue  # Board könnte „ohne Zucker“ zeigen
            fc=unschutz(p['fc']); fc=re.sub(r'(,\s*|\s+und\s+)?\s*ohne Zucker','',fc); name=fc.split('\n')[0].strip(); fn=p['media'].split('/')[-1]
            if not os.path.exists(f'{R}/boards/{fn}'): continue
            if name in done or name.replace(' nur für dich','') in done: continue
            if p.get('key') in AUS: continue
            if WEIH.search(name) or NACHFEST.search(name): continue            # nach Weihnachten kein Weihnachtsgebäck mehr
            rec[name]=dict(serie=f'G{g}',key=p.get('key'),fn=fn,suess=bool(p.get('suess')),fc=fc)
rows=[]
for name,r in rec.items():
    steps,nw=parse(r['fc'])
    if not nw or len(steps)<2: continue
    unit=nw.group(1); kcal=int(nw.group(2)); short=name.replace(' nur für dich','')
    b=board(name,r['suess']); title=f"{short} – nur {kcal} kcal {unit}"
    if len(title)>100: title=title[:100]
    pf=f"PIN-{r['serie']}-{r['key']}.jpg"
    if not os.path.exists(f'{R}/pins/{pf}'): pin_image(r['fn'],short,kcal,unit).save(f'{R}/pins/{pf}',quality=90)
    d=desc(r['fc'],b,r['suess'],name); assert 'abnehm' not in (title+d).lower() and not re.search(r'ohne Zucker|zuckerfrei|kein Zucker',title+d,re.I)
    rows.append(dict(serie=r['serie'],key=r['key'],name=short,kcal=kcal,board=b,boardId=BID[b],title=title,desc=d,file=pf,link=YT))
# Reihenfolge: bis Silvester zuerst, was auf den Silvestertisch passt, sonst Pinnwände im Wechsel (herzhaft zuerst)
SILV=re.compile(r'Raclette|Fondue|Zupfbrot|Pizza|Döner|Burger|Hotdog|Currywurst|Käse-|Laugen|Berliner|Krapfen|Sekt|Party|Dip|Wrap|Nacho|Flammkuchen|Blätterteig|Schnecken|Tiramisu|Lasagne',re.I)
rows.sort(key=lambda r:0 if r['key'] in FEST else 1 if SILV.search(r['name']) else 2)
by={}
for r in rows: by.setdefault(r['board'],[]).append(r)
keys=['Herzhaft unter 500 kcal','Leichte Kuchen','Bowls','Leichte Kuchen','Frühstück']
order=[]
while any(by.get(k) for k in keys):
    for k in keys:
        if by.get(k): order.append(by[k].pop(0))
TIMES=['07:05','09:10','11:15','12:40','14:05','15:30','17:05','18:20','19:35','20:30','21:25','22:15']
d0=datetime(2026,12,15)
for i,r in enumerate(order):
    j=139+i; day=d0+timedelta(days=j//12); r['date']=f"{day:%Y-%m-%d}T{TIMES[j%12]}:00"; r['n']=j+1
json.dump(order,open(f'{R}/tools/pinterest/pins4.json','w'),ensure_ascii=False,indent=1)
from collections import Counter
print(len(order),Counter(r['board'] for r in order),'max desc',max(len(r['desc']) for r in order),'erster',order[0]['n'],order[0]['date'],'letzter',order[-1]['n'],order[-1]['date'])
for r in order: print(r['n'],r['date'][5:16],r['board'][:9],r['kcal'],r['name'],r['file'])
