# -*- coding: utf-8 -*-
# Reels Mo 14.12.2026 (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
# 14:00 = TEST „Fakt-Einstieg“ nach @ernahrungskueche (Kev 12.12., 12:11/12:24; claude/reel-learnings.md, oberster Abschnitt):
#   fakt=True → Einstieg ist ein belegter Fakt statt „X kcal statt Y“, Quelle im 1. Kommentar, mit Untertiteln, Frage „Team … oder Team …?“.
# Die Reels 07:00 und 19:00 kommen beim Morgen-Check So 13.12. in dieselbe Liste R (ohne fakt, wie in reels1312.py).
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
VP_AUFLAUF=("Vertical 9:16 handheld smartphone food video filmed in a real home kitchen, bright natural daylight from a window, light wooden countertop, close-up shots, fresh vibrant colors, realistic, appetizing, authentic unpolished look, smooth slow camera moves. "
 "No people visible; kitchen tools enter from the edge of the frame, at most the tip of one hand at the very edge of the frame, short natural unpolished fingernails, no rings. "
 "0-4s HOOK: a round springform pan lined with baking paper holds a freshly baked golden-brown potato and egg casserole, the top covered with melted golden cheese, pieces of red and green bell pepper, spinach leaves and halved cherry tomatoes, steam rising; a metal cake server enters from the right edge of the frame and lifts out one pre-cut wedge, the cut side shows a base of pressed potatoes, a set yellow egg layer with vegetables and long strings of melted cheese, close-up at 45 degrees. "
 "4-6s: low 45-degree close-up of the same round pan lined with baking paper, filled with boiled peeled potatoes; the flat bottom of a sturdy drinking glass comes down from the top edge of the frame and presses the potatoes flat into an even base, only the lower half of the glass is visible, the hand stays outside the frame. "
 "6-9s: top-down view, the flat potato base is now covered with diced red and green bell pepper, thin red onion rings, fresh spinach leaves and halved cherry tomatoes; beaten yellow egg is poured over the vegetables in a thin stream from a small glass jug at the top edge of the frame, the hand stays outside the frame. "
 "9-11s: top-down view, crumbled white feta cheese and grated yellow cheese rain down onto the egg and vegetables from above the top edge of the frame. "
 "11-15s: the finished golden-brown casserole in the springform pan on the wooden countertop, cheese bubbling, steam rising, slow push-in; the pan fills only the lower half of the frame, the top third of the frame is plain softly blurred kitchen background. "
 "No text, no logos, no packaging, no brand names, no labels, no meat, no bacon, no sausage, no sauce, no ketchup, no extra toppings.")
# Ergebnis 12.12.: Hook, Guss, Käse und Schlussbild ohne Hand. Trotz „the hand stays outside the frame“ hielt in der Glas-Szene eine Hand das Glas (Daumen und zwei Finger am oberen Rand)
# und beim Käse kamen Fingerspitzen am oberen Rand ins Bild → beides mit dem Ausschnitt-Zoom in umschnitt.py entfernt (keine Credits). Nächstes Mal: Glas-Szene gleich enger schreiben
# („extreme close-up, only the bottom third of the glass and the potatoes are in frame“).
R=[dict(key='KartoffelEiAuflaufReel',date='2026-12-14T14:00:00',mod='t1',rk='KartoffelEiAuflauf',titel='Kartoffel-Ei-Auflauf',menge='3 Portionen, Springform 24 cm',
        fakt=True,yt_titel='Kartoffel-Ei-Auflauf: Kartoffeln machen satter als Nudeln #shorts',yt_tags='#kartoffelauflauf #kartoffeln #eiweißreich',hook='Gekochte Kartoffeln machen satter als Nudeln oder Reis 🥔',frage='Team Kartoffel oder Team Nudeln?',
        quelle='Zum Fakt: In einer Sättigungs-Studie (Holt u. a., 1995) lagen gekochte Kartoffeln bei gleicher Kalorienmenge auf Platz 1 von 38 Lebensmitteln, weit vor Nudeln und Reis.',
        tags='#kartoffelauflauf #kartoffeln #auflauf #rezept #fitmitkev',igtags='#kartoffelauflauf #kartoffeln #auflauf #eiweißreich #rezeptideen #fitmitkev',
        video_job='540bdc0a-1935-43d8-bbc9-5120eb962363',voice_job='04e0759c-9228-4713-8e86-1bb82d2ca753',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung 3 von 3 (0,895 / 0,908 / 0,916), 11,15 s, Tempo 1,0 (erste Fassung mit Na-Hunger/Bleib-satt: 007392e9, 0,893, verworfen)',
        video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10 statt 0.22 (Kev 12.12., 12:56: „können wir die Musik bitte etwas leiser machen das stört“)',
        schnitt='umschnitt.py (Commit 9b1e7b1), teile [[0,S1,null],[4.6,5.7,null,[0.12,0.24,0.88,1.0]],[S2,S3,null],[S3,S4,null,[0.035,0.07,0.965,1.0]],[S4,E,4.7]]: Glas-Szene auf 1,1 s gekürzt und herangezoomt (Hand am Glas weg; kürzer, weil der Sprechertext ohne „Na, Hunger?“ 1,1 s früher dran ist), Käse-Szene leicht herangezoomt (Fingerspitzen weg), Schlussbild von 3,62 auf 4,7 s gedehnt',
        medien=dict(roh='reels1412/KartoffelEiAuflauf.mp4',schnitt='reels1412/KartoffelEiAuflauf3.mp4',ig='reels1412/KartoffelEiAuflauf4_untertitel.mp4',fb='reels1412/folgen/KartoffelEiAuflauf4_folgen.mp4'),
        video_prompt=VP_AUFLAUF,
        # Kev 12.12., 12:47 zur ersten Fassung (mit „Na, Hunger?“ vorn und „Bleib satt.“ hinten): „bitte ohne na hunger und bleib satt“ → Sprechertext ohne beides.
        sprecher='Gekochte Kartoffeln machen satter als Nudeln oder Reis. Flach drücken, Gemüse und Ei drauf, Käse drüber und ab in den Ofen. Eine Portion hat rund 390 Kalorien.')]
R+=[dict(key='ButterkuchenReel',date='2026-12-14T07:00:00',mod='g104',rk='Butterkuchen',titel='Butterkuchen vom Blech in leicht',menge='20 Stücke, Backblech 30 × 40 cm',
        hook='Butterkuchen wie vom Bäcker, nur ohne Hefe 😍',frage='Butterkuchen: mit Mandeln oder ganz klassisch nur mit Zucker?',
        tags='#butterkuchen #blechkuchen #bäcker #backen #fitmitkev',igtags='#butterkuchen #blechkuchen #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='fe289b91-2036-4447-b0a2-b5463fb6750b',voice_job='d6835785-72b7-4090-9474-3549553f36c3',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung 3 von 3 (0,885 / 0,899 / 0,906)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1412/Butterkuchen.mp4',ig='reels1412/Butterkuchen_untertitel.mp4',fb='reels1412/folgen/Butterkuchen_untertitel_folgen.mp4'),
        sprecher='Butterkuchen wie vom Bäcker, nur ohne Hefe. Skyr-Teig aufs Blech, Butterflöckchen in die Mulden, Mandeln und etwas Zucker drüber. Ein Stück hat nur 140 Kalorien.'),
   dict(key='FrankfurterKranzReel',date='2026-12-14T19:00:00',mod='g106',rk='FrankfurterKranz',titel='Frankfurter Kranz in leicht',menge='16 Stücke, Kranzform 24 cm',
        hook='Frankfurter Kranz wie bei Oma am Sonntag 🍒',frage='Frankfurter Kranz: Lieblingstorte oder zu mächtig?',
        tags='#frankfurterkranz #torte #wiebeioma #backen #fitmitkev',igtags='#frankfurterkranz #torte #wiebeioma #kalorienarm #rezeptideen #fitmitkev',
        video_job='4457afd5-d16a-4f93-a92c-f29700bda467',voice_job='7767ed77-3ab4-479e-9d17-8dae73e64eff',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung 2 von 3 (0,894 / 0,904 / 0,898)',video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits)',
        musik='Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1412/FrankfurterKranz.mp4',ig='reels1412/FrankfurterKranz_untertitel.mp4',fb='reels1412/folgen/FrankfurterKranz_untertitel_folgen.mp4'),
        sprecher='Frankfurter Kranz wie bei Oma am Sonntag. Kirschkonfitüre und Vanillecreme zwischen die Böden, rundherum geröstete Haselnüsse statt Krokant. Ein Stück hat nur 160 Kalorien.')]
W='/home/claude/ws/reels1412'
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
    k,p,c,f=macros4(r); lab=r['portion']
    assert str(k) in x['sprecher'], (x['key'],k)
    assert len(x['sprecher'].split())<=31 and '!' not in x['sprecher'], x['key']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,macros4); menge=x['menge'] or (f"{r['anzahl']} {'Scheiben' if 'Scheibe' in lab else 'Stücke'}")
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({menge}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
          f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ""))
    if x.get('fakt'):
        assert k<=500, (x['key'],k)
        vgl=f"{x['titel']} mit {k} kcal und {p} g Eiweiß {lab}."
        # Kev 12.12., 13:07 („ja lass das bleib satt weg“): bei den Test-Reels auch im 1. Kommentar und im Instagram-Text kein „Bleib satt! 💪“.
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\n{x['quelle']}\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\n{x['quelle']}\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
        yt=(f"{x['hook']} {vgl}\n\n{kern}\n\n{x['quelle']}\n\n{x['frage']}\n\n"
            f"👉 Mehr Rezepte zum Abnehmen ohne Verzicht: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
        assert len(x['yt_titel'])<=100 and x['yt_titel'].endswith('#shorts'), x['yt_titel']
        x=dict(x,yt=yt)
        for w in ('bleib satt','na, hunger'): assert w not in (x['sprecher']+fc+ig+yt).lower(),(x['key'],w)
    else:
        vgl=f"{k} kcal {lab} statt {r['vs']}."
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open(f'{W}/reels_1412.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Montag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== Mo {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open(f'{W}/Reels-Montag-Texte.txt').read()[:4500])
