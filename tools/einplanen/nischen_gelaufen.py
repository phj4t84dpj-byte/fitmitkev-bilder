# -*- coding: utf-8 -*-
# Listet alle Gerichte, die auf den Nischenseiten schon liefen (Bildserien n1..nN und Reels), damit nichts doppelt gebaut wird.
# Aufruf: python3 tools/einplanen/nischen_gelaufen.py
import json, glob, sys, os, importlib.util
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
alle = {}
for f in sorted(glob.glob(f"{T}/n[0-9]*/n[0-9]*_data.py"), key=lambda p: int(os.path.basename(os.path.dirname(p))[1:])):
    n = os.path.basename(os.path.dirname(f))
    try:
        sys.path.insert(0, os.path.dirname(f))
        spec = importlib.util.spec_from_file_location(n + '_data', f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for r in m.R: alle.setdefault(r['seite'], []).append(r['name'])
    except Exception as e:
        print(n, 'nicht lesbar:', repr(e)[:80])
    finally:
        sys.path.pop(0)
for f in sorted(glob.glob(f"{T}/nischenreels/nischenreels_*.json")):
    if 'ids' in f: continue
    d = json.load(open(f))
    for x in (d if isinstance(d, list) else [d]):
        s = {'Kuchenherz': 'KH', 'Heißluftheld': 'HH', 'Heissluftheld': 'HH', 'Omas Kochtopf': 'OK'}.get(x.get('seite'), x.get('seite'))
        alle.setdefault(s, []).append('REEL ' + str(x.get('titel')))
for s, l in alle.items(): print(f"{s} ({len(l)}): " + ' · '.join(l))
