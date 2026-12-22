# -*- coding: utf-8 -*-
# Zeile „Tauschen“ im Rezept-Kommentar (seit Do 24.12.2026): beantwortet die häufigsten Fragen nach Ersatz-Zutaten gleich mit.
# Nur sichere 1:1-Tausche, höchstens zwei je Rezept. Steht direkt unter den Zutaten.
# Im Plan-Skript VOR schutz.kommentar:  import tausch; fc = tausch.einsetzen(fc)
import re
PAARE = [(r'\bSkyr\b', 'Skyr', 'Magerquark', 'geht'), (r'\bMagerquark\b', 'Magerquark', 'Skyr', 'geht'),
         (r'\bDinkelmehl\b', 'Dinkelmehl', 'Weizenmehl Type 405', 'geht'),
         (r'pudding-?pulver', 'Puddingpulver', 'Speisestärke mit etwas Vanille', 'geht'),
         (r'\bRinderhack\b', 'Rinderhack', 'Geflügelhack', 'geht'),
         (r'Hähnchenbrust', 'Hähnchenbrust', 'Putenbrust', 'geht'),
         (r'(gemahlene Mandeln|Mandeln \(gemahlen\))', 'gemahlener Mandeln', 'gemahlene Haselnüsse', 'gehen')]
def zeile(zutaten, hoechstens=2):
    """zutaten = Text mit den Zutaten-Zeilen; liefert die fertige Zeile oder ''."""
    da = [(a, b, v) for rx, a, b, v in PAARE if re.search(rx, zutaten, re.I)]
    namen = {a for a, _, _ in da}; da = [x for x in da if not (x[1] in namen)][:hoechstens]      # nicht gegen eine Zutat tauschen, die schon drin ist
    if not da: return ''
    teile = [f"{'Statt' if i == 0 else 'statt'} {a} {v} {b}" for i, (a, b, v) in enumerate(da)]
    return '🔄 Tauschen: ' + ', '.join(teile) + (' (gleiche Menge).' if len(da) == 1 else ' (jeweils gleiche Menge).')
def einsetzen(fc, hoechstens=2):
    m = re.search(r'\nZutaten[^\n]*:\n((?:•[^\n]*\n?)+)', fc)
    if not m or '🔄 Tauschen' in fc: return fc
    z = zeile(m.group(1), hoechstens)
    if not z: return fc
    ende = m.end(1); block = fc[:ende].rstrip('\n')
    return block + '\n\n' + z + '\n' + ('\n' if not fc[ende:].startswith('\n') else '') + fc[ende:]
if __name__ == '__main__':
    import json, sys
    for p in json.load(open(sys.argv[1])):
        fc = p['fc'].replace('O g', '0 g'); n = einsetzen(p['fc'])
        print(p['key'], '→', next((l for l in n.split('\n') if l.startswith('🔄')), '(keine Zeile)'))
