# YouTube-Shorts der Gewinner vom 1. und 2.1.2027 (Dauerregel Kev Sa 26.12.; ohne Nachfrage, danach Bescheid). Ausgabe shorts_0201.json
import json, re
T='/home/claude/fitmitkev-bilder/tools/'; H='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
def yt(ig):
    t=ig
    for a,b in (('Dann gibt es an Neujahr Käsenudeln:','Dann gibt es Käsenudeln:'),('Spinat-Feta-Puffs fürs Silvester-Buffet 🧀','Feta übrig? Mach Puffs daraus 🧀'),('Auf dem Silvester-Buffet schmecken sie warm und kalt:','Sie schmecken warm und kalt:'),
                ('Rezept von Fitmitkev 💪\n',''),('📌 Speicher dir das Rezept hier gern ab, dann findest du es jederzeit wieder.\n\n',''),(' #neujahr',''),(' #silvester','')): t=t.replace(a,b)
    t=re.sub(r'(?<=\d)O+|(?<![A-Za-zÄÖÜäöü])O(?=\d)',lambda m:'0'*len(m.group()),t)
    return t.rstrip()+' #shorts'
L=[('RacletteKaesenudeln','tr0101_texte','2027-01-06T19:00:00','gewinner0201/RacletteKaesenudeln_D.mp4','Käsenudeln aus Raclette-Käse – nur 445 kcal pro Portion #shorts',['käsenudeln','raclettekäse','resteessen','nudeln','kalorienarm','rezept']),
   ('SpinatFetaPuffs','tr3112_texte','2027-01-07T19:00:00','gewinner0101/SpinatFetaPuffs_D.mp4','Spinat-Feta-Puffs aus dem Muffinblech – nur 95 kcal pro Stück #shorts',['spinat','feta','fingerfood','muffinblech','kalorienarm','rezept']),
   ('BlumenkohlGanz','trextra_texte','2027-01-08T19:00:00','extra2812/BlumenkohlGanz_D.mp4',None,['blumenkohl','überbacken','ofengericht','gemüse','kalorienarm','rezept']),
   ('Kartoffelbroetchen','trextra_texte','2027-01-09T19:00:00','extra2812/Kartoffelbroetchen_D.mp4',None,['kartoffelbrötchen','ohnehefe','brötchen','frühstück','kalorienarm','rezept'])]
out=[]
for k,f,d,v,ti,tags in L:
    e=json.load(open(T+f'testreels/{f}.json'))[k]; text=e.get('yt') or yt(e['ig']); ti=ti or e['yt_titel']
    assert len(ti)<=100 and not re.search(r'silvester|neujahr|abnehm|\dO',text+ti,re.I),k
    out.append(dict(key=k,date=d,info=dict(autoPublish=True,draft=False,firstCommentText='',hasNotReadNotes=False,media=[H+v],mediaAltText=[],providers=[{'network':'youtube'}],publicationDate=dict(dateTime=d,timezone='Europe/Berlin'),shortener=False,text=text,
        youtubeData=dict(title=ti,type='short',privacy='public',tags=tags,category='HOWTO_STYLE',madeForKids=False,isAiGeneratedContent=True))))
json.dump(out,open(T+'ytshorts/shorts_0201.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['date'],json.dumps(o['info'],ensure_ascii=False)); print()
