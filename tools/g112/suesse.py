# -*- coding: utf-8 -*-
# Süße nach Wahl (Kev 3.12.2026, 23:43: „… Alternativen zu Erythrit liefern …“; 4.12., 00:10: „Ok“ zur Zutatenzeile).
# In jeder Zutatenzeile steht neben Erythrit die Zucker-Menge („120 g Erythrit oder 90 g Zucker“), auf der Kachel und im 1. Kommentar.
# Im 1. Kommentar stehen die Nährwerte für beide Varianten. Die Kalorienzahl auf dem Bild bleibt die Erythrit-Zahl.
# NICHT: Xylit oder andere Zuckeralkohole nennen, etwas zu Studien schreiben, „ohne Zucker“ schreiben.
# Hintergrund, Quellen und die übrigen Möglichkeiten: Projekt-Doku claude/suessen-optionen.md.
# Benutzung im Datenmodul eines Tagesbaus:  import suesse; suesse.wahl(NEU)      (Buch-Rezepte mit 'fix' bleiben wortgleich wie im Buch)
# Benutzung im Plan-Skript:                 zus=suesse.zeile(r, G.macros4)       (Zeile direkt unter „Nährwerte …“, '' wenn kein Erythrit)
import re

def zucker_g(g):
    """Zucker-Menge für g Gramm Erythrit: drei Viertel, auf 5 g gerundet (bei genau der Hälfte abgerundet), mindestens 5 g."""
    q, rest = divmod(3 * int(round(g)), 20)
    return max(5, (q + (1 if rest > 10 else 0)) * 5)

def _ery(z): return z.get('item') == 'erythrit' and bool(z.get('g'))
def _puder(z): return z.get('item') == 'puderery' and bool(z.get('g'))

def wahl(rezepte, ausser=()):
    """Schreibt die Wahl in die Zutaten-Namen (wirkt auf Kachel und Kommentar). rezepte: dict key -> Rezept."""
    n = 0
    for key, r in rezepte.items():
        if key in ausser or r.get('fix'): continue
        for z in r['zutaten']:
            if z.get('_wahl'): continue
            if _ery(z) and z['name'] == 'Erythrit':
                z['name'] = f"Erythrit oder {zucker_g(z['g'])} g Zucker"; z['_wahl'] = True; n += 1
            elif _puder(z) and z['name'] == 'Puder-Erythrit':
                z['name'] = "Puder-Erythrit oder Puderzucker"; z['_wahl'] = True; n += 1
            elif _ery(z) or _puder(z):
                print('   suesse: Name nicht umgestellt, bitte ansehen:', key, z['name'])
            if z.get('_wahl'): assert len(z['name']) <= 32, z['name']
    return n

def mit_zucker(r):
    """Kopie des Rezepts mit Zucker statt Erythrit (nur für die Nährwerte der Zucker-Variante)."""
    r2 = dict(r); zs = []
    for z in r['zutaten']:
        z2 = dict(z)
        if _ery(z): z2['item'] = 'zucker'; z2['g'] = zucker_g(z['g'])
        elif _puder(z): z2['item'] = 'zucker'
        zs.append(z2)
    r2['zutaten'] = zs
    return r2

def mengen(r):
    """(Erythrit gesamt, Zucker dafür, Puder-Erythrit gesamt) in Gramm."""
    e = sum(z['g'] for z in r['zutaten'] if _ery(z))
    zg = sum(zucker_g(z['g']) for z in r['zutaten'] if _ery(z))
    p = sum(z['g'] for z in r['zutaten'] if _puder(z))
    return e, zg, p

def zeile(r, macros4):
    """Zusatzzeile für den 1. Kommentar, direkt unter den Nährwerten. '' wenn das Rezept kein Erythrit enthält oder ein Buch-Rezept ist."""
    e, zg, p = mengen(r)
    if r.get('fix') or not (e or p): return ''
    k, _, c, _ = macros4(mit_zucker(r))
    schritte = ' '.join(r['schritte']).lower()
    if e and p:
        wie = f"überall drei Viertel der Erythrit-Menge nehmen (insgesamt {zg} g) und statt Puder-Erythrit die gleiche Menge Puderzucker"
    elif e:
        wie = f"überall drei Viertel der Erythrit-Menge nehmen (insgesamt {zg} g)"
        if re.search(r'gemahlen\w* erythrit|erythrit[^.]{0,30}mahlen', schritte): wie += ", statt gemahlenem Erythrit Puderzucker"
    else:
        wie = "statt Puder-Erythrit die gleiche Menge Puderzucker nehmen"
    return f"Lieber mit Zucker? Dann {wie}: ca. {k} kcal und {c} g Kohlenhydrate {r['portion']}."

if __name__ == '__main__':
    for g in (20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 150, 160): print(g, '->', zucker_g(g))
