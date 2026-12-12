# -*- coding: utf-8 -*-
# Reels So 13.12.2026 (3. Advent) (Stunden-Raster: 07/14/19). Texte für FB (Beitrag + 1. Kommentar) und IG (alles im Text), mit Schutz gegen Rezept-Apps.
import importlib.util, sys, os, json, re
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/einplanen'); import schutz
from g112_data import macros4
import suesse
def get(mod,key):
    f=f'/home/claude/fitmitkev-bilder/tools/{mod}/{mod}_data.py'
    sp=importlib.util.spec_from_file_location(mod+'r',f); m=importlib.util.module_from_spec(sp); sys.path.insert(0,os.path.dirname(f)); sp.loader.exec_module(m)
    src=m.R if hasattr(m,'R') else list(m.ALLE.values())
    r=dict([x for x in src if x['key']==key][0]); r['zutaten']=[dict(z) for z in r['zutaten']]; return r
PHILA_PROMPT = ("Vertical 9:16 handheld smartphone food video filmed in a real home kitchen, bright natural daylight from a window, light wooden countertop, close-up shots, fresh natural colors, realistic, appetizing, authentic unpolished look, smooth slow camera moves. "
 "No people visible; kitchen tools enter from the edge of the frame, at most the tip of one hand at the very edge of the frame, short natural unpolished fingernails, no rings. "
 "0-3.5s HOOK: a round no-bake lemon cream cheese cake stands on a white cake plate, already cut into slices: a thin golden-brown crumbly biscuit base and on it a thick, firm, pale lemon-yellow cream layer with a smooth matte top, a few thin lemon slices on top; a metal cake server enters from the right edge of the frame and slowly lifts one slice out of the cake, the clean cross-section with crumb base and thick creamy layer faces the camera, close-up at 45 degrees. "
 "3.5-5.5s: extreme close-up, top-down view into a round springform pan lined with baking paper; fine golden-brown buttery biscuit crumbs rain down into the pan from above the top edge of the frame and pile up into an even crumb layer, nothing else in frame. "
 "5.5-8.5s: same springform from above, the crumb base is now pressed flat and even; a thick stream of smooth pale lemon-yellow cream flows down from above the top edge of the frame onto the middle of the biscuit base and slowly spreads out to the rim, no bowl and no hand in frame. "
 "8.5-10.5s: extreme close-up low along the surface of the filled springform: the pale yellow cream settles by itself into a mirror-smooth even surface up to the rim, slow sideways camera move, nothing touches it. "
 "10.5-15s: the finished cake without the springform ring stands whole and uncut on the white cake plate on the wooden countertop, firm pale lemon-yellow cream layer on the golden biscuit base, a few thin lemon slices on top, slow push-in; the cake fills only the lower half of the frame, the top third of the frame is plain softly blurred kitchen background. "
 "No text, no logos, no packaging, no brand names, no labels, no whipped cream, no berries, no mint leaves, no chocolate, no sauce, no separate jelly layer, no glass jars, no extra toppings.")
PHILA_SCHNITT = ("umschnitt.py (Commit 0c05a5b), Rohvideo 15,04 s, erkannte Schnitte 4,04 / 9,62 / 13,17 (der Schnitt Brösel → Creme bei rund 7,2 s wird nicht erkannt). "
 "Geliefert statt 0–3,5 / –5,5 / –8,5 / –10,5 / –15: 0–4,04 Anschnitt / –7,2 Brösel / –9,62 Creme / –13,17 Oberfläche / –15,04 fertige Torte (nur 1,87 s). "
 "teile [[0,3.5,null,[0.0,0.04,0.92,0.96]],[S1,6.04,null],[7.30,S2,2.90],[9.90,11.65,null],[S3,E,4.89]], groesse [720,1280]: "
 "Einstieg mit Ausschnitt (Fingerspitze am rechten Rand in den ersten 2 s weggeschnitten), Creme 1,25-fach gedehnt, Schlussbild 2,61-fach gedehnt (ruhige Kamerafahrt auf die fertige Torte unter der Folgen-Karte). "
 "Wortzeiten aus reel_untertitel.py: Unten@3.58, darauf@5.12, zitronige@5.77, die@8.49, Ein@10.25, Kalorien@12.11.")
PHILA_STIMME = "elevenlabs_v4, stability 0.75, similarity 0.85; Fassung 1 von 3 (0,905 / 0,886 / 0,901), 12,51 s, Tempo 1,0"
R=[dict(key='BienenstichReel',date='2026-12-13T07:00:00',mod='g112',rk='Bienenstich',titel='Bienenstich in leicht',menge='12 Stücke, Springform 26 cm',
        hook='Bienenstich wie vom Bäcker, nur ohne Hefe 😍',frage='Bienenstich: mit Pudding- oder mit Sahnecreme?',
        tags='#bienenstich #kuchen #bäcker #backen #fitmitkev',igtags='#bienenstich #kuchen #backen #kalorienarm #rezeptideen #fitmitkev',
        video_job='40c6509b-0e83-4399-8cac-5f343c2630e7',voice_job='624b44e5-1d57-4b0e-b4a9-6cca6cce17ff',untertitel=False,
        sprecher='Bienenstich wie vom Bäcker, nur ohne Hefe und ohne Buttercreme. Unten Skyr-Teig, in der Mitte Puddingcreme, obendrauf goldene Mandeln. Ein Stück hat nur 175 Kalorien.'),
   # 4. Reel am Tag (Kev Sa 12.12.2026, 15:58: „lass uns ab Sonntag auf 4 Reels am Tag erhöhen bei Facebook und Instagram“). So zusätzlich 10:30, weil jede volle Stunde belegt ist.
   # Erstes Hauptseiten-Reel in 480p (45 statt 105 Credits), mit umschnitt.py auf 720 × 1280 hochgerechnet. Rezept: Bildbeitrag vom Sa 28.11. (tools/g106/extra2811.py), Daten tools/r4/r4_data.py.
   dict(key='PhiladelphiaReel',date='2026-12-13T10:30:00',mod='r4',rk='PhiladelphiaTorte',titel='Philadelphia-Torte ohne Backen',menge='12 Stücke, Springform 26 cm',
        hook='Philadelphia-Torte wie früher, ganz ohne Backen 🤤',frage='Philadelphia-Torte: mit Zitrone oder mit Mandarinen, wie kennst du sie?',
        tags='#philadelphiatorte #ohnebacken #kühlschranktorte #torte #fitmitkev',igtags='#philadelphiatorte #ohnebacken #kühlschranktorte #kalorienarm #rezeptideen #fitmitkev',
        video_job='ea38ed8e-7c90-46b1-894b-6d83c482de73',voice_job='993932a2-7837-4f25-a083-5bed1d1aff05',untertitel=False,
        sprecher='Philadelphia-Torte wie früher, ganz ohne Backen. Unten Butterkeks-Boden, darauf eine zitronige Creme aus Frischkäse und Skyr, die im Kühlschrank fest wird. Ein Stück hat nur 165 Kalorien.',
        aufloesung='seedance_2_5 480p 15 s (45 Credits, aus Cashback bezahlt, Cashback-Rest 75), mit umschnitt.py (groesse [720,1280]) auf 720 × 1280 hochgerechnet',
        video_prompt=PHILA_PROMPT, schnitt=PHILA_SCHNITT, stimme=PHILA_STIMME, musik='Mutzen_musik.mp4, musik_pegel 0.10',
        medien=dict(roh='reels1312/PhiladelphiaTorte.mp4', schnitt='reels1312/PhiladelphiaTorte2.mp4', ig='reels1312/PhiladelphiaTorte2_voiceover.mp4', fb='reels1312/folgen/PhiladelphiaTorte2_folgen.mp4')),
   dict(key='TiramisuKuchenReel',date='2026-12-13T14:00:00',mod='g90',rk='TiramisuSkyrKuchen',titel='Tiramisu-Skyr-Kuchen',menge='8 Stücke, Springform 20 cm',
        hook='Tiramisu als Kuchen, ganz ohne Mascarpone 🤤',frage='Tiramisu: lieber als Kuchen oder klassisch aus der Form?',
        tags='#tiramisu #skyrkuchen #käsekuchen #backen #fitmitkev',igtags='#tiramisu #skyrkuchen #käsekuchen #kalorienarm #rezeptideen #fitmitkev',
        video_job='b8672eea-2856-4071-8315-c441bdc41596',voice_job='5d706524-f470-45ce-a547-556e5c8c5598',untertitel=False,
        sprecher='Tiramisu als Kuchen aus der Form. Unten Löffelbiskuits mit Espresso, darauf eine cremige Vanille-Skyr-Schicht und dick Kakao. Ganz ohne Mascarpone. Ein Stück hat nur 135 Kalorien.'),
   dict(key='SpekSkyrReel',date='2026-12-13T19:00:00',mod='g93',rk='SpekSkyr',titel='Skyr-Kuchen mit Spekulatius',menge='8 Stücke, Springform 20 cm',
        hook='Mein beliebtester Kuchen: Skyr-Kuchen mit Spekulatius 😍',frage='Spekulatius: im Kuchen oder lieber pur zum Kaffee?',
        tags='#spekulatius #skyrkuchen #käsekuchen #backen #fitmitkev',igtags='#spekulatius #skyrkuchen #käsekuchen #kalorienarm #rezeptideen #fitmitkev',
        video_job='7edf92a6-e2e5-4c65-ad5a-09ece9649413',voice_job='58c196ab-95dd-41cc-88f4-1cb30615619d',untertitel=False,
        sprecher='Mein beliebtester Kuchen: Skyr-Kuchen mit Spekulatius-Boden und Zimt. Nur fünf Zutaten, zehn Minuten Arbeit, den Rest macht der Ofen. Ein Stück hat nur 130 Kalorien.')]
out=[]
for x in R:
    r=get(x['mod'],x['rk']); A={r['key']:r}; suesse.wahl(A); r=A[r['key']]
    r['intro']=r['intro'].replace(' und ohne Zucker','')
    k,p,c,f=macros4(r); lab=r['portion']
    assert str(k) in x['sprecher'], (x['key'],k)
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])+("\n"+"\n".join(f"• {e}" for e in r['ex']) if r['ex'] else '')
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,macros4); menge=x['menge'] or (f"{r['anzahl']} {'Scheiben' if 'Scheibe' in lab else 'Stücke'}")
    kern=(f"{r['intro'].format(k=k,p=p)}\n\nZutaten ({menge}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
          f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß | {c} g Kohlenhydrate | {f} g Fett"+(f"\n{zus}" if zus else ""))
    fc=schutz.kommentar(f"{x['titel']}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{x['frage']}")
    vgl=f"{k} kcal {lab} statt {r['vs']}."
    text=schutz.beitrag(f"{x['hook']} {vgl}\n\n{x['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n{x['tags']}")
    ig=schutz.beitrag(f"{x['hook']} {vgl}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{x['frage']}")[0:]+f"\n\n{x['igtags']}"
    low=(text+fc+ig).lower()
    for w in ('abnehm','ohne zucker','zuckerfrei','zugesetzter zucker','xylit','esn'): assert w not in low,(x['key'],w)
    assert '0' not in re.sub(r'https?://\S+|#\w+','',text+fc), x['key']
    out.append(dict(x,kcal=k,text=text,fc=fc,ig=ig))
json.dump(out,open('/home/claude/ws/reels1312/reels_1312.json','w'),ensure_ascii=False,indent=1)
with open('/home/claude/ws/reels1312/Reels-Sonntag-Texte.txt','w') as fh:
    for o in out: fh.write(f"===== So {o['date'][11:16]} · Reel {o['titel']} ({'mit' if o['untertitel'] else 'ohne'} Untertitel)\n\nSPRECHER:\n{o['sprecher']}\n\nFACEBOOK BEITRAG:\n{o['text']}\n\nFACEBOOK 1. KOMMENTAR:\n{o['fc']}\n\nINSTAGRAM:\n{o['ig']}\n\n\n")
print(open('/home/claude/ws/reels1312/Reels-Sonntag-Texte.txt').read()[:3500])
