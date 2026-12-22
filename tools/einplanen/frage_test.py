# -*- coding: utf-8 -*-
# Frage-Test (Kev 22.12.2026, 12:05: „Go“): Do 24.12.2026 bis Mi 6.1.2027 bekommt nur die Hälfte der Rezeptbilder eine Frage im Beitragstext.
# Im 1. Kommentar bleibt die Frage bei allen. Nicht im Test: Buch-Beitrag, Mehrwert-Beitrag, Reels, Nischenseiten.
# Verteilung: süß und herzhaft getrennt, nach Uhrzeit abwechselnd; am nächsten Tag beginnt die andere Gruppe.
# Im Plan-Skript NACH schutz.beitrag/kommentar:  import frage_test; frage_test.anwenden(posts, TAG); frage_test.pruefen(posts, TAG)
import re
from datetime import date
START, ENDE = date(2026, 12, 24), date(2027, 1, 6)
def _d(tag): return tag if isinstance(tag, date) else date.fromisoformat(str(tag)[:10])
def aktiv(tag): return START <= _d(tag) <= ENDE
def im_test(p): return not p['key'].endswith('Buch') and not p['key'].startswith('MW')
def gruppen(posts, tag):
    """key -> 'mit' oder 'ohne' Frage"""
    n = (_d(tag) - START).days; out = {}
    for art, versatz in ((True, 0), (False, 1)):
        L = sorted((p for p in posts if im_test(p) and bool(p.get('suess')) == art), key=lambda p: p['date'])
        for i, p in enumerate(L): out[p['key']] = 'mit' if (i + n + versatz) % 2 == 0 else 'ohne'
    return out
def ohne_frage(text):
    """Absatz mit der Frage entfernen: Kalorien-Zeile, „Rezept im 1. Kommentar“ und Hashtags bleiben."""
    teile = text.split('\n\n'); return '\n\n'.join(t for i, t in enumerate(teile) if not (0 < i < len(teile) - 2 and '?' in t))
def anwenden(posts, tag):
    if not aktiv(tag): return {}
    g = gruppen(posts, tag)
    for p in posts:
        if g.get(p['key']) == 'ohne': p['text'] = ohne_frage(p['text'])
    return g
def pruefen(posts, tag):
    g = gruppen(posts, tag) if aktiv(tag) else {}
    for p in posts:
        kopf = p['text'].split('\n\n#')[0]; soll = g.get(p['key'], 'mit')
        assert ('?' in kopf) == (soll == 'mit'), (p['key'], soll)
        assert 'Rezept im 1. Kommentar' in kopf and re.search(r'\?', p['fc']), p['key']
    if g: assert abs(sum(v == 'mit' for v in g.values()) - sum(v == 'ohne' for v in g.values())) <= 1, g
    return g
if __name__ == '__main__':
    import json, sys
    P = json.load(open(sys.argv[1])); tag = sys.argv[2]; g = anwenden(P, tag); pruefen(P, tag)
    for p in P: print(p['date'][11:16], g.get(p['key'], '–'), 'süß' if p.get('suess') else 'herzhaft', len(p['text']), p['text'].split('\n\n#')[0].replace('\n', ' | '))
