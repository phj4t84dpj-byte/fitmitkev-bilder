# Schnittplan gegen Kevs echte Wortzeiten prüfen (lokal, Näherung ±0,15 s). python3 -I kev_planpruef.py <plan.json> [Nummern]
import sys, json, re, difflib
B = json.load(open("/home/claude/ws/airfryer99/privat/kev3112/schnitt/bericht.json"))
def nz(t): return re.sub(r"[^a-zäöüß0-9]", "", t.lower())
def zeiten(k, text):
    """Beginn jedes Skript-Worts in der geschnittenen Aufnahme (ohne Vorlauf)"""
    aw = B[k]["worte"]; ac = []; 
    for i, (w, t) in enumerate(aw):
        n = nz(w); t2 = aw[i + 1][1] if i + 1 < len(aw) else t + 0.5
        for j, c in enumerate(n): ac.append((c, t + (t2 - t) * j / max(1, len(n))))
    sw = [w for w in text.split() if nz(w)]; sc = []
    for i, w in enumerate(sw):
        for c in nz(w): sc.append((c, i))
    sm = difflib.SequenceMatcher(None, [c for c, _ in sc], [c for c, _ in ac], autojunk=False); T = [None] * len(sw)
    for a, b, n in sm.get_matching_blocks():
        for o in range(n):
            i = sc[a + o][1]
            if T[i] is None: T[i] = ac[b + o][1]
    for i in range(len(T)):          # Lücken füllen
        if T[i] is None: T[i] = T[i - 1] + 0.2 if i else 0.1
    return sw, T
if __name__ == "__main__":
    J = json.load(open(sys.argv[1])); nur = sys.argv[2:]
    for j in J:
        k = str(int(re.search(r"(\d+)", j["name"]).group(1)))
        if (nur and k not in nur) or k not in B: continue
        sw, T = zeiten(k, j["text"]); T = [t + 0.3 for t in T]; ende = B[k]["laenge"] + 0.3 - 0.25
        t = 0; m = []; zeilen = []
        for n, p in enumerate(j["fassungen"]["D"]["teile"]):
            e = t + p["d"] if "d" in p else p["zeit"] if "zeit" in p else ende + 1.2 if p["bis"] == "ende" else T[p["bis"]] - 0.10; D = e - t; L = p["q"][1] - p["q"][0]
            mark = " <<< zu lang" if D / L > 1.3 else " <<< zu kurz" if D < 0.5 else ""
            zeilen.append("   %2d q %5.2f–%5.2f (%.2f) %s → %.2f–%.2f = %.2f s (x%.2f)%s" % (n, p["q"][0], p["q"][1], L, ("d" if "d" in p else "zeit" if "zeit" in p else "bis %s %s" % (p["bis"], sw[p["bis"]] if isinstance(p["bis"], int) else "")), t, e, D, D / L, mark))
            if mark: m.append(n)
            t = e
        print(j["name"], "Länge %.1f s" % t, "| Probleme:", m)
        if "-v" in sys.argv or nur: print("\n".join(zeilen))
