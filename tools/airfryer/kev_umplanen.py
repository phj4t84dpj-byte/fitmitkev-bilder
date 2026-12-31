# Schnittpläne 2–23 an Kevs echtes Sprechtempo anpassen (lokal; nutzt die privaten Wortzeiten nur zum Rechnen – im Plan stehen danach nur Sekunden und Wortnummern).
#   Regel (Kev 31.12.: alles in Echtzeit, nichts Abgehacktes): Szenen mit Händen höchstens 1,0-fach (Not: 1,05), ruhige Szenen (Teller, Korb ruhig) höchstens 1,12-fach (Not: 1,2),
#   keine Szene kürzer als 0,9 s. Schnitte bleiben auf den Wörtern, wo das passt; sonst wandern sie so wenig wie möglich („zeit“).
#   python3 -I kev_umplanen.py [Nummern] [-v]      ·      python3 -I kev_umplanen.py schreiben  → plan_airfryer_kev.json im Repo
import sys, json, re
sys.path.insert(0, "/home/claude/fitmitkev-bilder/tools/testreels"); sys.path.insert(0, "/home/claude/ws/airfryer99/skripte")
import plan_airfryer_2_20 as P0
from kev_planpruef import zeiten, B
from kev_hand import HAND, RUHIG_EXTRA
def loese(ideal, L, ruhig, fest, hart):
    """Grenzen b[0..n]; Szene i = b[i]..b[i+1]. ideal = Wunschgrenzen, fest = Indizes, die nicht wandern."""
    b = list(ideal); n = len(L)
    mx = [(1.2 if hart else 1.12) * L[i] if ruhig[i] else (1.05 if hart else 1.0) * L[i] for i in range(n)]; mx[0] = min(mx[0], 2.2); mn = [min(0.9, 0.95 * m) for m in mx]
    for runde in range(4000):
        ok = True
        for i in range(n):
            D = b[i + 1] - b[i]; e = D - mx[i] if D > mx[i] + 1e-3 else D - mn[i] if D < mn[i] - 1e-3 else 0
            if not e: continue
            ok = False; l, r = i not in fest, (i + 1) not in fest
            if l and r: b[i] += e / 2 * 0.5; b[i + 1] -= e / 2 * 0.5
            elif l: b[i] += e * 0.5
            elif r: b[i + 1] -= e * 0.5
        if ok: return b, True
    return b, False
def plan(n, zeig=True):
    j = P0.job(n); t = j["fassungen"]["D"]["teile"]; k = str(n); sw, T = zeiten(k, j["text"]); T = [x + 0.3 for x in T]; ende = B[k]["laenge"] + 0.3 - 0.25 + 1.2
    a5 = P0.P[n][1][4]
    if n not in P0.NUR: t[4]["q"] = [round(a5[0], 2), round(a5[1], 2)]
    for i, ch in HAND.get(n, {}).items():          # von Hand: längere/andere Ausschnitte (nach den Sichtungsnotizen), zusätzliche Szenen
        if isinstance(ch, list): t[i] = [t[i]] + ch
        else: t[i].update(ch)
    neu = []
    for p in t: neu += p if isinstance(p, list) else [p]
    t = neu; j["fassungen"]["D"]["teile"] = t; N = len(t)
    folge = max(i for i, p in enumerate(t) if isinstance(p.get("bis"), int))          # letzte Szene vor „Folge“
    ideal = [0.0]; x = 0
    for i, p in enumerate(t):
        x = x + p["d"] if "d" in p else p["zeit"] if "zeit" in p else ende if p["bis"] == "ende" else T[p["bis"]] - 0.10; ideal.append(x)
    L = [p["q"][1] - p["q"][0] for p in t]; ruhig = [i in (3, 4) or i == N - 1 or i in RUHIG_EXTRA.get(n, ()) for i in range(N)]; fest = {0, N}
    b, ok = loese(ideal, L, ruhig, fest, False); hart = False
    if not ok: b, ok = loese(ideal, L, ruhig, fest, True); hart = True
    z = []; m = []
    for i, p in enumerate(t):
        D = b[i + 1] - b[i]; f = D / L[i]; war = "d" if "d" in p else "zeit" if "zeit" in p else "bis %s %s" % (p["bis"], sw[p["bis"]] if isinstance(p["bis"], int) else "")
        versch = b[i + 1] - ideal[i + 1]
        if i < N - 1 and (abs(versch) > 0.03 or "d" in p or "zeit" in p):
            for q in ("bis", "d", "zeit"): p.pop(q, None)
            p["zeit"] = round(b[i + 1], 2)
        g = (1.2 if ruhig[i] else 1.05) + 0.005
        mark = " <<< ZU LANG" if f > g else " <<< zu kurz" if D < 0.85 else ""
        if mark: m.append(i)
        z.append("   %2d %s q %5.2f–%5.2f (%.2f) %-26s → %5.2f–%5.2f = %.2f s (x%.2f) %s%s" % (i, "r" if ruhig[i] else "h", p["q"][0], p["q"][1], L[i], war, b[i], b[i + 1], D, f, ("Schnitt %+.2f" % versch) if abs(versch) > 0.03 and i < N - 1 else "", mark))
    for p in t: p.setdefault("halt", "anfang")
    j["name"] = "Airfryer%03ds" % n; j["gesprochen"] = re.sub(r"\bvon 100:", "von hundert:", re.sub(r"^100 ", "Hundert ", j["text"])); j["stimme_fertig"] = True; j["stimme_pegel"] = 1.1
    if zeig:
        print("Airfryer%03d  %.1f s  %s%s  Probleme: %s" % (n, b[-1], "lösbar" if ok else "NICHT LÖSBAR", " (Not-Grenzen)" if hart else "", m))
        if m or not ok or hart or "-v" in sys.argv: print("\n".join(z))
    return j, m, ok
if __name__ == "__main__":
    nur = [int(a) for a in sys.argv[1:] if a.isdigit()]; J = []
    for n in P0.P:
        if str(n) in B and (not nur or n in nur): J.append(plan(n, "schreiben" not in sys.argv))
    if "schreiben" in sys.argv:
        assert all(ok and not m for _, m, ok in J), "noch Probleme"
        json.dump([j for j, _, _ in J], open("/home/claude/fitmitkev-bilder/tools/testreels/plan_airfryer_kev.json", "w"), ensure_ascii=False); print(len(J), "Pläne geschrieben")
