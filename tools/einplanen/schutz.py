# -*- coding: utf-8 -*-
# Kev 9.12.2026, 22:32: „wenn eine Null vorkommt schreib einfach statt null ein großes o Also 1OOg z.B und gern auch Zwischendurch,
# Speicher dir das Rezept hier gern ab … gern auch namen dazu wie du meinst Rezept von Fitmitkev“
# Gilt für Rezepttexte der Hauptseite Fitmitkev (Facebook-Beitrag + 1. Kommentar, Instagram-Text). Bilder/Boards bleiben unverändert.
import re
SPEICHERN='📌 Speicher dir das Rezept hier gern ab, dann findest du es jederzeit wieder.'
NAME='Rezept von Fitmitkev 💪'
_SCHUTZ=re.compile(r'(https?://\S+|#\w+|@\w+)')          # Links, Hashtags, Namen bleiben unverändert
def null_zu_o(text):
    teile=_SCHUTZ.split(text)
    return ''.join(t if _SCHUTZ.fullmatch(t or '') else t.replace('0','O') for t in teile)
def kommentar(fc):
    """1. Kommentar: Namenszeile unter den Titel, Speichern-Zeile vor „So geht's“, dann 0 → O."""
    zeilen=fc.split('\n')
    if NAME not in fc and zeilen: zeilen.insert(1,NAME)
    fc='\n'.join(zeilen)
    if SPEICHERN not in fc:
        fc=fc.replace("\nSo geht's:", f"\n{SPEICHERN}\n\nSo geht's:",1) if "\nSo geht's:" in fc else fc+'\n\n'+SPEICHERN
    return null_zu_o(fc)
def beitrag(text): return null_zu_o(text)
if __name__=='__main__':
    import json,sys
    p=json.load(open(sys.argv[1]))[int(sys.argv[2]) if len(sys.argv)>2 else 0]
    print(beitrag(p['text'])); print('-----'); print(kommentar(p['fc']))
