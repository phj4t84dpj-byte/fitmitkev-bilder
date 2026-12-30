# Werbe-Wochenende Sa 2.1. und So 3.1.2027: sechs virale Rezept-Reels mit Smartphone-Ende (nur Facebook). Texte aus den Gewinner-Dateien, dazu Plan-Hinweis im 1. Kommentar.
import json, os
D = os.path.dirname(os.path.abspath(__file__))
Q = {x["key"]: x for f in ("gewinner_2712", "gewinner_2812", "gewinner_2812b") for x in json.load(open(f"{D}/{f}.json"))}
P = [("ToastMuffins", "2027-01-02T07:00:00"), ("BlechFrikadellen", "2027-01-02T12:15:00"), ("BlumenkohlWings", "2027-01-02T18:05:00"),
     ("NudelPizza", "2027-01-03T07:00:00"), ("PufferWaffeln", "2027-01-03T13:40:00"), ("Apfelringe", "2027-01-03T18:05:00")]
PLAN = "👉 Noch mehr Rezepte: Mein 30-Tage-Plan „Satt durch den Januar“ und meine 3 Rezeptbücher, zusammen 162 Rezepte: https://fitmitkev.de/plan/\nEinmalig, kein Abo, sofort als PDF."
out = []
for n, z in P:
    x = Q[n + "FB"]; t = x["text"].replace("Rezept im 1. Kommentar", "Rezept + Plan im 1. Kommentar"); k = x["fc"].split("\n\n")
    assert "Rezept + Plan" in t and k[-2].startswith("Schmeckt nach"); fc = "\n\n".join(k[:-2] + [PLAN] + k[-2:])
    if len(t) >= 200: t = " ".join(t.split(" ")[:-1])
    assert len(t) < 200, (n, len(t)); assert "abnehm" not in (t + fc).lower()
    out.append(dict(key=n + "FB", date=z, titel=x["titel"], text=t, fc=fc, medien={"fb": f"werbung0201/{n}_W_handyFB.mp4"})); print(n, z, len(t))
json.dump(out, open(f"{D}/werbung0201.json", "w"), ensure_ascii=False, indent=1)
