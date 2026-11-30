# Rezept-Reels als YouTube Shorts (Kev 30.11., 15:14: „plan bitte auch alle Rezept Reels in youtube shorts ein, ab heute 19 Uhr“)
# Ergebnis: tools/ytshorts/shorts_posts.json (Metricool-Payloads, Marke 7765790, Netzwerk youtube)
import json
src={}
for f in ['tools/reels_fmk/reels_fmk.json','tools/reels_top/reels_top.json','tools/reels_top/reels_weihnachten.json','tools/reels_top/reels_bowls.json']:
    for r in json.load(open(f)): src[r['key']]=r
src['CheeseburgerKuchen']=json.load(open('tools/reels_top/cheeseburger_kuchen.json'))
HF='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
LANG={'kuchen':('3 Protein Kuchen zum Abnehmen','https://www.youtube.com/watch?v=w-dmnnDt7jw'),
      'markt':('Langos zum Abnehmen wie vom Weihnachtsmarkt','https://www.youtube.com/watch?v=_QwmE8IggaY'),
      'burger':('Cheeseburger Taschen mit nur 365 kcal','https://www.youtube.com/watch?v=-srhq33xMGY'),
      'story':('Ich habe 50 kg abgenommen – und trotzdem DAS gegessen','https://www.youtube.com/watch?v=gVKFErcJpCc')}
# (Schlüssel, Termin, Video, Titel, langes Video, Hashtags)
PLAN=[
 ('MarmorBowl','2026-11-30T19:00:00','fmkreels/MiniMarmorkuchen_Kev_untertitel.mp4','Marmorkuchen nur für dich – 330 kcal, ohne Zucker','kuchen','#marmorkuchen #kuchen #abnehmen'),
 ('Mutzen','2026-12-01T09:00:00','fmkreels/Mutzen_Kev_untertitel.mp4','Mutzen ohne Fritteuse – nur 60 kcal pro Stück','markt','#mutzen #weihnachtsmarkt #abnehmen'),
 ('SkyrKuchenSpekulatius','2026-12-01T19:00:00','topreels/SkyrKuchenSpekulatius_Kev_voiceover.mp4','Skyr-Kuchen mit Spekulatius – nur 130 kcal pro Stück','kuchen','#spekulatius #käsekuchen #abnehmen'),
 ('PuddingStreusel','2026-12-02T19:00:00','topreels/PuddingStreusel_voiceover.mp4','Pudding-Streuselkuchen vom Blech – nur 155 kcal','kuchen','#streuselkuchen #puddingkuchen #abnehmen'),
 ('SpekKaeseBowl','2026-12-02T09:00:00','topreels/SpekKaeseBowl_KevFood_voiceover.mp4','Spekulatius-Käsekuchen nur für dich – 37 g Eiweiß','kuchen','#spekulatius #käsekuchen #highprotein'),
 ('Vanillekipferl','2026-12-03T19:00:00','topreels/Vanillekipferl_voiceover.mp4','Vanillekipferl wie bei Oma – ohne Zucker, 70 kcal','kuchen','#vanillekipferl #plätzchen #weihnachtsbäckerei'),
 ('ZimtschneckenBowl','2026-12-03T09:00:00','topreels/ZimtschneckenBowl_KevFood_voiceover.mp4','Zimtschnecke als Bowl – 32 g Eiweiß, 5 Minuten','kuchen','#zimtschnecken #highprotein #abnehmen'),
 ('CheeseburgerKuchen','2026-12-04T19:00:00','topreels/CheeseburgerKuchen2_Kev_voiceover.mp4','Cheeseburger als Kuchen – 265 kcal und 25 g Eiweiß','burger','#cheeseburger #highprotein #abnehmen'),
 ('Quarkbaellchen','2026-12-05T19:00:00','topreels/Quarkbaellchen_Kev_voiceover.mp4','Quarkbällchen ohne Fritteuse – nur 65 kcal','markt','#quarkbällchen #weihnachtsmarkt #abnehmen'),
 ('Nussecken','2026-12-06T19:00:00','topreels/Nussecken2_Kev_voiceover.mp4','Nussecken in leicht – 125 statt 300 kcal','kuchen','#nussecken #plätzchen #weihnachtsbäckerei'),
 ('DoenerKartoffeln','2026-12-07T19:00:00','fmkreels/DoenerKartoffeln_Kev_untertitel.mp4','Döner vom Blech ohne Brot – 39 g Eiweiß','story','#döner #highprotein #abnehmen'),
]
out=[]
for key,dt,vid,titel,lang,tags in PLAN:
    r=src[key]; fc=r['fc']; first=r['text'].split('\n')[0]
    body=fc.split('\n',2)[2].replace('Schmeckt nach Sünde, zählt wie Salat 😉\n','')
    lt,lu=LANG[lang]
    desc=(f"{first}\n\n🎬 Das ganze Video: {lt}\n{lu}\n\n{body}\n\n"
          f"👉 Mehr Rezepte zum Abnehmen ohne Verzicht: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {tags}")
    t=titel+' #shorts'; assert len(t)<=100, t
    info=dict(autoPublish=True,descendants=[],draft=False,firstCommentText='',hasNotReadNotes=False,media=[HF+vid],mediaAltText=[],
              providers=[{'network':'youtube'}],publicationDate=dict(dateTime=dt,timezone='Europe/Berlin'),shortener=False,smartLinkData=dict(ids=[]),
              text=desc,youtubeData=dict(title=t,type='short',privacy='public',madeForKids=False,isAiGeneratedContent=True,category='HOWTO_STYLE',
              tags=list(dict.fromkeys(x.lstrip('#') for x in ('#rezept #abnehmen #kalorienarm '+tags).split()))))
    out.append(dict(key=key,date=dt,info=info))
json.dump(out,open('tools/ytshorts/shorts_posts.json','w'),ensure_ascii=False,indent=1)
print(len(out)); print(out[0]['info']['text'][:700]); print(max(len(o['info']['text']) for o in out))
