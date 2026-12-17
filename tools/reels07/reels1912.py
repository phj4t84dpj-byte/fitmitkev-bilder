# Reels Sa 19.12. (07/14/19), gebaut Do 17.12. – Muse-Test T1: 07:00 mit Muse Video 2.0, 14:00 und 19:00 mit Seedance 2.5.
# Themen aus den Treffer-Familien: Blechkuchen mit Pudding und Streuseln (g112, zuletzt 5.12.), „aus 2 Zutaten“ (g111, zuletzt 4.12.), Bowl (g108, zuletzt 1.12.).
# Bei allen drei Reels steht der Kalorien-Satz so, dass die Stimme vor 13,0 s endet (Klick der Folgen-Karte bei 13,25 s).
# -*- coding: utf-8 -*-
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=(list(m.R) if hasattr(m,'R') else [])+(list(m.ALLE.values()) if hasattr(m,'ALLE') else [])
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
R=[dict(key='MandarinStreuselReel',date='2026-12-19T07:00:00',mod='g112',rk='MandarinStreusel',titel='Mandarinen-Streuselkuchen vom Blech',menge='20 Stücke, 1 Backblech',
        hook='Mandarinen-Streuselkuchen vom Blech wie bei Oma 🍊',frage='Streuselkuchen: Wer klaut auch immer zuerst die Streusel? 😄',
        tags='#streuselkuchen #mandarinenkuchen #puddingkuchen #blechkuchen #fitmitkev',igtags='#streuselkuchen #mandarinenkuchen #blechkuchen #kalorienarm #fitmitkev',
        yt_titel='Mandarinen-Streuselkuchen vom Blech – nur 125 kcal pro Stück #shorts',yt_tags='#streuselkuchen #blechkuchen #backen',
        video_job='d9d5f519-0b98-4e47-b749-1fe49e9a2df9',voice_job='13d2291b-fbd7-4513-a03b-dba9c6216cb8',untertitel=True,
        # Erster Sprechertext (27 Wörter, „… mit Pudding und dicken Streuseln. … goldbraun backen …“) war mit 13,3 s zu lang (Ende nach dem Klick) und lief dem Bild nach:
        # gekürzt auf 22 Wörter, neue Stimmen. Lehre: lange Wörter wie „Mandarinen-Streuselkuchen“ und „einhundertfünfundzwanzig“ kosten je über 1 s.
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,877 / 0,895 / 0,888)',video_einstellung='muse_video_2_0 (Meta), 9:16, 720p, 15 s, mit Originalton (15 Credits); kein Umschnitt nötig (keine Hand, keine Schrift im 60er-Bogen)',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1912/MandarinStreusel.mp4',ig='reels1912/MandarinStreusel2_untertitel.mp4',fb='reels1912/MandarinStreusel2_untertitel_folgen.mp4'),
        sprecher='Mandarinen-Streuselkuchen wie bei Oma. Pudding auf den Teig streichen, Mandarinen drauf, Streusel drüber und goldbraun backen. Ein Stück hat nur 125 Kalorien.'),
   # Kev 17.12., 09:37 (wörtlich): „Sieht aus wie ein herzhafter pancake, ist ok würd ich aber in herzhafter ofen pancake umbenennen“
   # → bis dahin „Fladenbrot aus nur 2 Zutaten“ (Schlüssel FladenbrotReel). Bild unverändert (reels1912/Fladenbrot2.mp4), Stimme, Untertitel und Texte neu.
   # Rezepttext ans Video angepasst: 2 runde Pancakes aufs Blech gegossen (statt 1 Rechteck, halbiert), Stabmixer, am Ende halbiert.
   dict(key='OfenPancakeReel',date='2026-12-19T14:00:00',mod='g111',rk='KFFladen',titel='Herzhafter Ofen-Pancake aus nur 2 Zutaten',menge='2 Pancakes',
        hook='Herzhafter Ofen-Pancake aus nur 2 Zutaten, ganz ohne Mehl 😍',frage='Pancake: lieber herzhaft oder süß?',
        tags='#ofenpancake #pancake #körnigerfrischkäse #ohnemehl #fitmitkev',igtags='#ofenpancake #körnigerfrischkäse #ohnemehl #proteinreich #fitmitkev',
        yt_titel='Herzhafter Ofen-Pancake aus nur 2 Zutaten – 33 g Eiweiß #shorts',yt_tags='#pancake #ohnemehl #proteinreich',
        r_portion='pro Pancake',
        r_intro='Der herzhafte Pancake aus dem Ofen: nur körniger Frischkäse und Eier, glatt püriert und aufs Blech gegossen. Kein Mehl, kein Wenden in der Pfanne. Gefüllt mit Putenschinken, Salat und Gurke und eingerollt: {k} kcal und {p} g Eiweiß pro Pancake statt 550 für den Wrap vom Bäcker!',
        r_schritte=['Den Ofen auf 200 °C Ober-/Unterhitze vorheizen. Körnigen Frischkäse, Eier, Kräuter, Salz und Paprikapulver mit dem Stabmixer oder im Mixer ganz glatt pürieren.',
                    'Die Masse als 2 runde Pancakes (je ca. 20 cm) auf ein Backblech mit Backpapier gießen und 30–35 Minuten backen, bis die Oberfläche goldbraun und fest ist. Kurz abkühlen lassen.',
                    'Jeden Pancake mit Frischkäse bestreichen, mit Putenschinken, Salat und Gurkenscheiben belegen, einrollen und halbieren.'],
        video_job='532416dc-61b7-4418-b4ae-46f060d44e9e',voice_job='41bcf072-cbcc-4396-b6fe-8541c3ce2f0e',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung c von 3 (0,869 / 0,863 / 0,875); Stimme 12,67 s, Ende im Video bei 12,7 s',
        video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits); umschnitt: herausgenommen 2,0–3,0 s (fallende Hälfte mit roten Stücken), 7,9–9,25 s (Hand am Teigschaber), 12,7–13,58 s (gesprenkelte Wurst statt Putenschinken); Mixer-Szene 5,5–6,5 s beschnitten [0,0.1,0.9,1.0] (Finger am rechten Rand); übrige Szenen bis 1,33-fach gedehnt',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1912/Fladenbrot.mp4',schnitt='reels1912/Fladenbrot2.mp4',ig='reels1912/OfenPancake_untertitel.mp4',fb='reels1912/OfenPancake_untertitel_folgen.mp4'),
        # Untertitel-Text mit Gedankenstrich nach „Ofen-Pancake“ (nur für den Schnitt der Stücke: „Herzhafter | Ofen-Pancake | ohne Mehl,“), Stimme = reels1912/OfenPancake_c_voiceover.mp4.
        # Nicht verwenden: reels1912/OfenPancake_a_*, OfenPancake_b_*, OfenPancake_c_untertitel* (Stücke „Ofen-Pancake ohne | Mehl,“), Fladenbrot2_untertitel* (alter Name).
        sprecher='Herzhafter Ofen-Pancake ohne Mehl, nur körniger Frischkäse und Eier. Mixen, aufs Blech gießen, backen. Ein Pancake hat nur 290 Kalorien. Füllen, rollen, fertig.'),
   dict(key='BiscoffBowlReel',date='2026-12-19T19:00:00',mod='g108',rk='BiscoffBowl',titel='Lotus-Biscoff-Bowl nur für dich',menge='1 Bowl, Auflaufform 15 × 10 cm',
        hook='Lotus-Biscoff-Bowl nur für dich, warm aus dem Ofen 🤤',frage='Karamellkekse: zum Kaffee oder pur?',
        tags='#lotus #biscoff #bowl #dessert #fitmitkev',igtags='#lotus #biscoff #bowl #kalorienarm #fitmitkev',
        yt_titel='Lotus-Biscoff-Bowl aus dem Ofen – die ganze Bowl 415 kcal #shorts',yt_tags='#lotus #biscoff #dessert',
        video_job='3e89b5d6-db13-426d-877e-0d4c8079e1e2',voice_job='f0a43385-c2d9-48f8-8930-763215fe3a37',untertitel=True,
        stimme='elevenlabs_v4, stability 0.75, similarity 0.85; Fassung b von 3 (0,890 / 0,918 / 0,898)',
        video_einstellung='seedance_2_5, 9:16, 720p, 15 s, generate_audio false (105 Credits); umschnitt: Schneebesen-Szene 5,0–6,25 s beschnitten [0,0.15,0.85,1.0] (Fingerspitzen am oberen Rand), sonst Originalgeschwindigkeit',
        musik='fmkreels/Mutzen_musik.mp4, musik_pegel 0.10',medien=dict(roh='reels1912/BiscoffBowl.mp4',schnitt='reels1912/BiscoffBowl2.mp4',ig='reels1912/BiscoffBowl2_untertitel.mp4',fb='reels1912/BiscoffBowl2_untertitel_folgen.mp4'),
        sprecher='Lotus-Biscoff-Bowl nur für dich, warm aus dem Ofen. Skyr, Ei, Zimt und Karamellkekse verrühren und backen. Die ganze Bowl hat nur 415 Kalorien. Karamellcreme drüber, fertig.')]
W='/home/claude/ws/reels1912'
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    for feld in ('portion','intro','schritte'):   # Rezepttext je Reel ans Video anpassen (r_portion, r_intro, r_schritte)
        if x.get('r_'+feld): r[feld]=x['r_'+feld]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
    r['schritte']=[t.replace('gefettete Glasform','gefettete kleine Auflaufform') for t in r['schritte']]
    k,p,c,f=macros4(r); lab=r['portion']
    assert str(k) in x['sprecher'], (x['key'],k)
    if 'Gramm Eiweiß' in x['sprecher']: assert f'{p} Gramm Eiweiß' in x['sprecher'], (x['key'],p)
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
            f"👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
        assert len(x['yt_titel'])<=100 and x['yt_titel'].endswith('#shorts'), x['yt_titel']
        x=dict(x,yt=yt)
        for w in ('bleib satt','na, hunger'): assert w not in (x['sprecher']+fc+ig+yt).lower(),(x['key'],w)
    else:
        vgl=f"{k} kcal {lab} statt {r['vs']}."
        fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{x['frage']}")
        ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
        if x.get('yt_titel'):   # YouTube-Short: ohne Zeichenschutz (Regel: nicht in YouTube-Texten), Aufbau wie tools/ytshorts/zimtsterne_short.json
            yt=(f"{x['hook']} {vgl}\n\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}\n\n"
                f"👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {x['yt_tags']}")
            assert len(x['yt_titel'])<=100 and x['yt_titel'].endswith('#shorts'), x['yt_titel']
            for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','usa'): assert w not in (yt+x['yt_titel']).lower(),(x['key'],w)
            x=dict(x,yt=yt)
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn','kommentiere','glasform','im glas'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open(f'{W}/reels_1912.json','w'),ensure_ascii=False,indent=1)
with open(f'{W}/Reels-Samstag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== {o['date'][5:10]} {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel{', TEST Fakt-Einstieg' if o.get('fakt') else ''})\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n"+(f"YOUTUBE SHORT (Titel: {o['yt_titel']}):\n{o['yt']}\n\n" if o.get('yt') else '')+"\n")
print(open(f'{W}/Reels-Samstag-Texte.txt').read()[:4500])
