# -*- coding: utf-8 -*-
# Werbe-Wochenende Sa 2.1. und So 3.1.2027 (Kev Mi 30.12.2026, 10:57): sechs virale Rezept-Reels (Gewinner der Test-Reels) mit Smartphone-Ende für 30-Tage-Plan + 3 Rezeptbücher.
#   Die Rezepte stehen nicht im Plan, darum nur „Noch mehr Ideen?“, nie „Das ist Tag …“. Schneiden mit AUSGLEICH=0, NACH=1.2, danach tools/buch/handy.py (Zielseite 24 = Wochenplan) und tools/video/handy_ende.py.
#   python3 plan_werbung0201.py > plan_werbung0201.json   (Stimmen nur über env STIMMEN)
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CTA = "Noch mehr Ideen? Mein 30-Tage-Plan sagt dir jeden Tag, was es gibt. Im Paket mit meinen 3 Rezeptbüchern bekommst du 162 Rezepte."
CTAG = CTA.replace("30-Tage", "Dreißig-Tage").replace("meinen 3", "meinen drei").replace("162", "hundertzweiundsechzig")
Z = {"210": "zweihundertzehn", "75": "fünfundsiebzig", "190": "hundertneunzig", "325": "dreihundertfünfundzwanzig", "140": "hundertvierzig"}
# (Plan-Datei, Name, Fassung, Hintergrund hinter dem Handy: drei weitere ruhige Ausschnitte; der letzte ist wieder der Anfang = Schleife)
R = [("plan_2712_gewinner_b.json", "ToastMuffins", "F", (5, 3, 0)), ("plan_2712.json", "BlechFrikadellen", "D", (3, 4, 0)), ("plan_2712.json", "BlumenkohlWings", "F", (3, 5, 0)),
     ("plan_2712_gewinner.json", "NudelPizza", "D", (5, 6, 0)), ("plan_2512.json", "PufferWaffeln", "F", (4, 5, 0)), ("plan_2712.json", "Apfelringe", "F", (3, 4, 0))]
def jobs():
    out = []
    for f, n, v, hinter in R:
        j = [x for x in json.load(open(f"{D}/{f}")) if x["name"] == n][0]; F = json.loads(json.dumps(j["fassungen"][v])); T = F["teile"]; c = len(j["text"].split()); g = j["text"]
        for a, b in Z.items(): g = " ".join(b if w == a else w for w in g.split())
        roh = [dict(q=T[i]["q"], halt="ganz", **({"crop": T[i]["crop"]} if "crop" in T[i] else {})) for i in hinter]
        T[-1]["bis"] = c + 4                                  # Schlussbild bis „30-Tage-Plan“, dann hinter dem Handy weiter
        for x, bis in zip(roh, (c + 12, c + 17, "ende")): T.append(dict(x, bis=bis))
        if n == "Apfelringe":                                 # Gabel springt im Rohvideo bei 13,36–13,72 s: Stelle herausschneiden, zwei Schnitte daraus machen
            i = [k for k, x in enumerate(T) if x["q"] == [12.55, 14.95]][0]
            T[i:i+1] = [dict(q=[12.55, 13.3], bis=c - 1, halt="ganz"), dict(q=[13.8, 14.95], bis=c + 1, halt="ganz")]; T[i+2]["bis"] = c + 9
        F["art"] = "Gewinner, neues Ende mit Smartphone"
        out.append({"name": n, "titel": j["titel"], "roh": j["roh"], "voice": None, "text": j["text"] + " " + CTA, "gesprochen": g + " " + CTAG, "ziel": "werbung0201", "fassungen": {"W": F}})
    return out
if __name__ == "__main__":
    J = jobs()
    for j in J: assert len(j["text"].split()) == len(j["gesprochen"].split()), j["name"]
    print(json.dumps(J, ensure_ascii=False))
