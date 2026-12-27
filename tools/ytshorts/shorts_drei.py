# -*- coding: utf-8 -*-
# YouTube: ab Mo 28.12.2026 drei Shorts am Tag (09:00, 13:00, 19:00). Kev So 27.12., 16:23: „Bitte ab sofort, jeden tag 3 Youtube Shorts / Rezepte, gern alles was viral gegangen ist bei Insta / Morgens Mittags Abends“.
# 19:00 steht bis Di 5.1. schon in shorts_testreels.py; hier kommen 09:00 und 13:00 dazu (Do 31.12. auch 17:00 statt 19:00, Silvesterabend).
# Auswahl: Instagram-Reels ab etwa 50.000 Aufrufen, die noch kein Short waren; Videos ohne Folgen-Karte, auf dem Sammelbogen geprüft (tools/testreels/sammelbogen.py).
# Nicht genommen: Philadelphia-Torte (Stück schwebt), Kirsch-Streusel-Bowl und Birne-Helene (Finger am Rand), Lava Cake (Schrift auf der Form), Schokoküchlein („für Heiligabend“).
# Kev So 27.12., 17:02: „bei youtube machen wir ja nur neue sachen nichts doppelt“ → Quarkbällchen (Short am 5.12.) am Do 31.12. gegen Butterkuchen getauscht. Gewürzkuchen nicht (Stück schwebt). Ebenso getauscht: Butter Chicken (Kevs eigenes Video im Herbst) gegen Hähnchen in Milch, Weißer Kalter Hund (dritter Kalter Hund) gegen Mozzarella-Sticks.
# Aufruf: python3 shorts_drei.py → shorts_drei.json, dazu Texte (env TXT)
import json, os, re
B = os.path.dirname(os.path.abspath(__file__)); HF = 'https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
T, R = '../testreels/', '../reels07/'
# (Schlüssel, Textdatei, Schlüssel dort, Video, Termin, kcal, Titel, Hashtags, Ersetzungen im Text)
PLAN = [
 ('StollenRitter', T+'tr2512_texte.json', 'StollenRitter', 'testreels2512/StollenRitter_A.mp4', '2026-12-28T09:00:00', 320, 'Stollen übrig? Ab in die Pfanne! Arme Ritter mit Vanillesoße – nur {k} kcal', '#stollen #armeritter #resteessen', []),
 ('KartoffelsalatAuflauf', T+'tr2612_texte.json', 'KartoffelsalatAuflauf', 'testreels2612/KartoffelsalatAuflauf_A.mp4', '2026-12-28T13:00:00', 445, 'Kartoffelsalat übrig? Ab in den Ofen! Nur {k} kcal pro Portion', '#kartoffelsalat #resteessen #auflauf', [('Von Heiligabend steht noch', 'Von den Feiertagen steht noch')]),
 ('Quarkauflauf', R+'reels_2112.json', 'QuarkauflaufReel', 'reels2112/QuarkauflaufKirsch_untertitel.mp4', '2026-12-29T09:00:00', 315, 'Omas Quarkauflauf mit Kirschen – nur {k} kcal pro Portion', '#quarkauflauf #kirschen #omasrezepte', []),
 ('WeihnachtsmannKuchen', T+'tr2512_texte.json', 'WeihnachtsmannKuchen', 'testreels2512/WeihnachtsmannKuchen_F.mp4', '2026-12-29T13:00:00', 210, 'Schoko-Weihnachtsmann übrig? Kuchen aus nur 2 Zutaten – {k} kcal pro Stück', '#schokokuchen #resteessen #backen', []),
 ('PufferWaffeln', T+'tr2512_texte.json', 'PufferWaffeln', 'testreels2512/PufferWaffeln_F.mp4', '2026-12-30T09:00:00', 140, 'Kartoffelpuffer aus dem Waffeleisen: ohne Fettspritzer, nur {k} kcal pro Waffel', '#kartoffelpuffer #reibekuchen #waffeleisen', [('Kartoffelpuffer wie vom Weihnachtsmarkt, nur ohne Fettbad', 'Kartoffelpuffer ohne Fettbad')]),
 ('KaesekuchenOhneBoden', R+'kaesekuchenohneboden_0912.json', None, 'reels0912/KaesekuchenOhneBoden_v4_untertitel.mp4', '2026-12-30T13:00:00', 110, 'Käsekuchen ohne Boden wie bei Oma – nur {k} kcal pro Stück', '#käsekuchen #ohneboden #backen', []),
 ('BerlinerOfen', T+'tr2312_texte.json', 'BerlinerOfen', 'testreels2312/BerlinerOfen_B.mp4', '2026-12-31T09:00:00', 160, 'Berliner für Silvester: aus dem Ofen statt aus dem Fett – nur {k} kcal pro Stück', '#berliner #krapfen #silvester', []),
 ('MozzarellaSticks', T+'tr2612_texte.json', 'MozzarellaSticks', 'testreels2612/MozzarellaSticks_F.mp4', '2026-12-31T13:00:00', 100, 'Mozzarella-Sticks für Silvester: ohne Fritteuse, nur {k} kcal pro Stick', '#mozzarellasticks #silvester #fingerfood', []),
 ('Butterkuchen', 'butterkuchen_ig.json', 'ButterkuchenReel', 'reels1412/Butterkuchen_untertitel.mp4', '2026-12-31T17:00:00', 140, 'Butterkuchen wie vom Bäcker, nur ohne Hefe – {k} kcal pro Stück', '#butterkuchen #blechkuchen #backen', []),
 ('PuereeTaler', T+'tr2512_texte.json', 'PuereeTaler', 'testreels2512/PuereeTaler_D.mp4', '2027-01-01T09:00:00', 120, 'Püree übrig? Mach Käse-Taler draus! Nur {k} kcal pro Taler', '#kartoffelpüree #resteessen #käse', []),
 ('TiramisuKuchen', R+'reels_1312.json', 'TiramisuKuchenReel', 'reels1312/TiramisuKuchen_voiceover.mp4', '2027-01-01T13:00:00', 135, 'Tiramisu als Kuchen, ganz ohne Mascarpone – nur {k} kcal pro Stück', '#tiramisu #skyrkuchen #backen', [('statt 400 für die Tiramisu-Torte vom Konditor', 'statt 400 für eine klassische Tiramisu-Torte')]),
 ('MilchschnitteBowl', R+'reels_1212.json', 'MilchschnitteBowlReel', 'reels1212/MilchschnitteBowl_untertitel.mp4', '2027-01-02T09:00:00', 335, 'Milchschnitte als Bowl nur für dich – {k} kcal die ganze Bowl', '#milchschnitte #bowl #kindheit', []),
 ('HaehnchenMilch', R+'reels_2412.json', 'HaehnchenMilchWusstestReel', 'reels_wd345/HaehnchenMilch_untertitel.mp4', '2027-01-02T13:00:00', 470, 'Hähnchen in Milch geschmort: So entsteht die goldene Soße – {k} kcal', '#hähnchen #schmorgericht #familienessen', []),
 ('DonauwelleFuerDich', T+'tr2412_texte.json', 'DonauwelleFuerDich', 'testreels2412/DonauwelleFuerDich_E.mp4', '2027-01-03T09:00:00', 450, 'Donauwelle nur für dich: kein ganzes Blech, nur eine Form – {k} kcal', '#donauwelle #kuchen #backen', []),
 ('Germknoedel', R+'reels_2212.json', 'GermknoedelReel', 'reels2212/Germknoedel_untertitel.mp4', '2027-01-03T13:00:00', 425, 'Germknödel mit Vanillesoße wie auf der Hütte – nur {k} kcal', '#germknödel #vanillesoße #hüttenzauber', []),
]
null = lambda t: re.sub(r'\d[\dO.,]*', lambda m: m.group().replace('O', '0'), t)
WEG = ('Rezept von Fitmitkev 💪\n', '📌 Speicher dir das Rezept hier gern ab, dann findest du es jederzeit wieder.\n\n', 'Bleib satt! 💪\n\n')
out, txt = [], []
for key, quelle, qk, video, termin, k, titel, tags, tausch in PLAN:
    Q = json.load(open(f'{B}/{quelle}', encoding='utf-8'))
    if isinstance(Q, list): Q = {x['key']: x for x in Q}
    r = Q[qk] if qk else (Q if 'ig' in Q else list(Q.values())[0])
    t = null(r['ig']); t = re.sub(r'\n\n#[^\n]*\Z', '', t.rstrip())
    for w in WEG: t = t.replace(w, '')
    for a, b in tausch: assert t.count(a) == 1, (key, a); t = t.replace(a, b)
    text = f"{t}\n\n👉 Mehr leichte Rezepte: https://www.youtube.com/@fitmitkev\n\n#shorts #rezept {tags}"; Ti = titel.format(k=k) + ' #shorts'
    low = (text + Ti).lower()
    for w in ('abnehm', 'ohne zucker', 'zuckerfrei', 'kein zucker', 'esn', 'kommentier', ' usa', 'konditor', 'im glas', 'glasform', 'weihnachtsmarkt', 'heiligabend'): assert w not in low, (key, w)
    if termin >= '2027': assert not re.search('weihnacht|advent|silvester|plätzchen', low), key
    assert len(Ti) <= 100, (key, len(Ti)); assert not re.search(r'\dO', text), key; assert str(k) in text, key
    info = dict(autoPublish=True, descendants=[], draft=False, firstCommentText='', hasNotReadNotes=False, media=[HF + video], mediaAltText=[], providers=[dict(network='youtube')],
        publicationDate=dict(dateTime=termin, timezone='Europe/Berlin'), shortener=False, smartLinkData=dict(ids=[]), text=text,
        youtubeData=dict(title=Ti, type='short', privacy='public', madeForKids=False, isAiGeneratedContent=True, category='HOWTO_STYLE', tags=['rezept', 'kalorienarm'] + [x.lstrip('#') for x in tags.split()]))
    out.append(dict(key=key, date=termin, info=info)); txt.append(f"===== {termin[8:10]}.{termin[5:7]}. um {termin[11:16]} · {key} · {len(Ti)} Zeichen\n\nTITEL:\n{Ti}\n\nBESCHREIBUNG:\n{text}\n")
json.dump(out, open(f'{B}/shorts_drei.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if os.environ.get('TXT'): open(os.environ['TXT'], 'w', encoding='utf-8').write('\n\n'.join(txt))
print('\n'.join(x.split('\n\nBESCHREIBUNG')[0] for x in txt))
