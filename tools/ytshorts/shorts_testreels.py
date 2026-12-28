# YouTube Shorts aus Probe-Reels: Text aus dem Instagram-Text (ohne Zeichenschutz), Video = Fassung ohne Folgen-Karte
# Aufruf: python3 shorts_testreels.py  ->  shorts_testreels.json + Textdatei zum Zeigen (env TXT)
import json,os,re
B=os.path.dirname(os.path.abspath(__file__)); HF='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
# (Rezept, Textdatei, Video, Termin, Titel, Hashtags)
PLAN=[
 ('KlossWaffeln','tr2212_texte.json','testreels2212/KlossWaffeln_D.mp4','2026-12-25T19:00:00','Klöße übrig? Ab ins Waffeleisen! Nur {k} kcal pro Teller','#klöße #resteessen #waffeln'),
 ('Zimtschnecken','tr2212_texte.json','testreels2212/ZimtschneckenNeu_A.mp4','2026-12-26T19:00:00','Zimtschnecken ohne Hefe – nur {k} kcal pro Stück','#zimtschnecken #ohnehefe #backen'),
 ('KaesespaetzlePfaennchen','tr2212_texte.json','reels2712/KaesespaetzlePfaennchen_D_sauber.mp4','2026-12-27T19:00:00','Käsespätzle im Raclette-Pfännchen: Wieso macht das nicht jeder? Nur {k} kcal','#raclette #käsespätzle #silvester'),
 ('KaesePuffs','tr2312_texte.json','testreels2312/KaesePuffs_C.mp4','2026-12-28T19:00:00','Fingerfood für Silvester: Käse-Puffs aus 4 Zutaten – nur {k} kcal pro Stück','#käsepuffs #fingerfood #silvester'),
 # Dauerregel (Kev Sa 26.12.2026, 01:25 „Ja kannst du“): Gewinner der Probe-Reels ohne Nachfrage als Short um 19:00, höchstens einer am Tag; Kev bekommt nur Bescheid.
 ('Gluecksschweinchen','tr2312_texte.json','testreels2312/Gluecksschweinchen_A.mp4','2026-12-29T19:00:00','Glücksschweinchen für Silvester: ohne Hefe, nur {k} kcal pro Stück','#glücksschwein #silvester #neujahr'),
 ('FondueBrot','tr2512_texte.json','gewinner2612/FondueBrot_D.mp4','2026-12-30T19:00:00','Käsefondue ohne Topf: direkt im Brot gebacken – nur {k} kcal pro Portion','#käsefondue #silvester #partysnack'),
 # Reel-Plan bis Di 5.1. (Kev Sa 26.12.2026, 16:44 „Ja go“): Fr 1.1. der Milchreiskuchen (öffentliches Reel vom 25.12., Instagram-Fassung ohne Folgen-Karte), Sa 2.1. der Cordon-Bleu-Auflauf (Probe-Reel T055, Fassung D). Do 31.12. bleibt frei (Silvesterabend).
 ('MilchreisKuchen','../reels07/reels_2512.json','testreels2512/MilchreisKuchen_A.mp4','2027-01-01T19:00:00','Milchreis als Kuchen? Ja, das geht! Nur {k} kcal pro Stück','#milchreis #milchreiskuchen #kindheit'),
 ('CordonBleuAuflauf','tr2412_texte.json','testreels2412/CordonBleuAuflauf_D.mp4','2027-01-02T19:00:00','Cordon bleu als Auflauf: ohne Panieren, ohne Fritteuse – nur {k} kcal pro Portion','#cordonbleu #auflauf #abendessen'),
 # Morgen-Check So 27.12.2026 (Dauerregel): neue Gewinner der Probe-Reels, das Stärkste zuerst, jeweils zwei Tage nach dem Facebook-Reel um 07:00. Videos neu geschnitten (tools/testreels/plan2712_gewinner.py, Ordner gewinner2712).
 ('BananenPancakes','tr2612_texte.json','gewinner2712/BananenPancakes_D.mp4','2027-01-03T19:00:00','Bananen zu braun? Ab in die Pfanne! Pancakes aus 3 Zutaten – nur {k} kcal pro Stück','#bananenpancakes #pancakes #frühstück'),
 ('ToastMuffins','tr2612_texte.json','gewinner2712/ToastMuffins_F.mp4','2027-01-04T19:00:00','Toast übrig? Ab ins Muffinblech! Mit Ei und Schinken – nur {k} kcal pro Stück','#toastmuffins #frühstück #resteessen'),
 ('NudelPizza','tr2512_texte.json','gewinner2712/NudelPizza_D.mp4','2027-01-05T19:00:00','Nudeln übrig? Mach Pizza daraus! Spaghetti-Pizza aus der Pfanne – nur {k} kcal pro Stück','#resteessen #spaghetti #pfannengericht'),
  # Morgen-Check Mo 28.12.2026: neue Gewinner vom So 27.12. (Blumenkohl-Wings nicht: kommen in Kevs langem Video am Mi 30.12.). Texte ohne Silvester.
 ('BlechFrikadellen','tr2712_texte.json','testreels2712/BlechFrikadellen_D.mp4','2027-01-04T09:00:00','Frikadellen für alle? Ab aufs Blech! Ohne Fettspritzer – nur {k} kcal pro Stück','#frikadellen #ofengericht #hackfleisch'),
 ('Apfelringe','tr2712_texte.json','testreels2712/Apfelringe_F.mp4','2027-01-04T13:00:00','Äpfel übrig? Ab in den Teig! Apfelringe wie von der Kirmes – nur {k} kcal','#apfelringe #omasrezepte #äpfel'),
]
ERSATZ=[('Für das Silvester-Buffet stehst du nicht eine Stunde am Herd und wendest Frikadellen:','Für eine große Runde musst du keine Stunde am Herd stehen und Frikadellen wenden:')]
null=lambda t: re.sub(r'\d[\dO.,]*',lambda m:m.group().replace('O','0'),t)
out=[]; txt=[]
for key,quelle,video,termin,titel,tags in PLAN:
    Q=json.load(open(f'{B}/../testreels/{quelle}',encoding='utf-8'))
    if isinstance(Q,list): Q={x['key']:x for x in Q}                                     # Reel-Dateien (tools/reels07) sind Listen
    r=Q[key]; t=null(r['ig'])
    for a,b in ERSATZ: t=t.replace(a,b)
    k=str(r['kcal'])
    t=re.sub(r'\n\n#.*\Z','',t,flags=re.S)
    for weg in ('Rezept von Fitmitkev 💪\n','📌 Speicher dir das Rezept hier gern ab, dann findest du es jederzeit wieder.\n\n','Bleib satt! 💪\n\n'): assert weg in t,weg; t=t.replace(weg,'')
    text=f"{t}\n\n👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {tags}"; T=titel.format(k=k)+' #shorts'
    low=(text+T).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','esn','kommentier','usa','konditor'): assert w not in low,(key,w)
    assert len(T)<=100 and not re.search(r'\dO',text) and k in text
    info=dict(autoPublish=True,descendants=[],draft=False,firstCommentText='',hasNotReadNotes=False,media=[HF+video],mediaAltText=[],providers=[dict(network='youtube')],
      publicationDate=dict(dateTime=termin,timezone='Europe/Berlin'),shortener=False,smartLinkData=dict(ids=[]),text=text,
      youtubeData=dict(title=T,type='short',privacy='public',madeForKids=False,isAiGeneratedContent=True,category='HOWTO_STYLE',tags=['rezept','kalorienarm']+[x.lstrip('#') for x in tags.split()]))
    out.append(dict(key=key,date=termin,metricool_id=None,info=info)); txt.append(f"===== {termin[8:10]}.{termin[5:7]}. um {termin[11:16]} · YouTube Short · {r['titel']}\n\nTITEL:\n{T}\n\nBESCHREIBUNG:\n{text}\n")
# schon eingeplante Shorts behalten ihre Metricool-Nummer (merke.py trägt sie in dieselbe Datei ein)
if os.path.exists(f'{B}/shorts_testreels.json'):
    ALT={x['key']:x for x in json.load(open(f'{B}/shorts_testreels.json',encoding='utf-8'))}
    for o in out:
        a=ALT.get(o['key'])
        if a and a.get('metricool_id'):
            assert a['info']==o['info'],(o['key'],'Text oder Termin weicht vom Eingeplanten ab')
            o['metricool_id']=a['metricool_id']
            if a.get('uuid'): o['uuid']=a['uuid']
json.dump(out,open(f'{B}/shorts_testreels.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
if os.environ.get('TXT'): open(os.environ['TXT'],'w',encoding='utf-8').write('\n\n'.join(txt))
print('\n\n'.join(txt))
