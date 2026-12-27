# Gewinner der Probe-Reels vom 25. und 26.12.2026, für Facebook-Reel und Short neu geschnitten (Morgen-Check So 27.12.2026, Regel „Keine KI-Fehler“).
# Der Ton (Stimme + Musik) kommt unverändert aus dem fertigen Probe-Reel ("ton_aus"), es ändern sich nur drei Stellen im Bild:
#   Bananen-Pancakes D: In der Gieß-Szene (Rohvideo 7,95–10,1 s) taucht die Kelle bei rund 9,0–9,1 s für zwei, drei Bilder durchscheinend wieder auf.
#     Neu: Gießen nur bis 8,9 s („klein und dick“), danach derselbe Pfannenboden ab 9,2 s ganz nah ohne das obere Drittel („ausbacken.“), die Kelle liegt dort über dem Bildrand.
#   Toast-Muffins F: In der Szene mit dem Ei (Rohvideo 5,32–7,7 s) ragen am linken Rand verwischte Finger unter der Schale ins Bild.
#     Neu: beide Teile der Szene links um 10 % beschnitten (gleicher Zuschnitt, damit es zwischen ihnen keinen Sprung gibt).
#   Spaghetti-Pizza D: Beim Schinken (Rohvideo 9,0–10,15 s) sind oben rechts für einzelne Bilder verwischte, fingerähnliche Formen zu sehen.
#     Neu: diese Szene ohne das obere Fünftel, näher heran.
# Ziel-Ordner gewinner2712.   python3 plan2712_gewinner.py > plan_2712_gewinner.json   (zweiter Lauf nur für zwei Gerichte: plan_2712_gewinner_b.json)
import json, sys, plan2612 as P, plan2512 as P25
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
OHNE_KELLE = [0.17, 0.34, 0.83, 1.00]
LINKS10 = [0.10, 0.06, 1.00, 0.96]
OHNE_OBEN = [0.11, 0.22, 0.89, 1.00]
OBEN6 = [0.03, 0.06, 0.97, 1.00]
out = []
j = P.jobs(["BananenPancakes"])[0]; j["ziel"] = "gewinner2712"; j["fassungen"] = {"D": j["fassungen"]["D"]}; j["ton_aus"] = HF + "testreels2612/BananenPancakes_D.mp4"; j["bogen_name"] = "BananenPancakes_D"
t = j["fassungen"]["D"]["teile"]; assert t[3]["q"] == [7.95, 10.1] and t[3]["bis"] == 16, t[3]
t[3:4] = [{"q": [7.95, 8.9], "bis": 15, "halt": "ganz"}, {"q": [9.2, 10.1], "bis": 16, "halt": "ganz", "crop": OHNE_KELLE}]
# Anfang: Das heutige Werkzeug dehnt das Wenden (schnelle Szene) nicht mehr und würde deshalb schon bei 2,5 s zur Banane schneiden, während die Stimme noch „Ab in die Pfanne.“ sagt.
#   Deshalb: Wenden in Originaltempo (2,0 s), danach liegt der Pancake ruhig in der Pfanne (Rohvideo 2,05–2,45 s, ruhige Szene, darf gedehnt werden) bis zum Wort „Zerdrücken“.
assert t[0]["q"] == [0.05, 2.45] and t[0]["bis"] == 7, t[0]
t[0:1] = [{"q": [0.05, 2.05], "d": 2.0, "halt": "ganz"}, {"q": [2.05, 2.45], "bis": 7, "halt": "ganz"}]
out.append(j)
j = P.jobs(["ToastMuffins"])[0]; j["ziel"] = "gewinner2712"; j["fassungen"] = {"F": j["fassungen"]["F"]}; j["ton_aus"] = HF + "testreels2612/ToastMuffins_F.mp4"; j["bogen_name"] = "ToastMuffins_F"
t = j["fassungen"]["F"]["teile"]; assert t[3]["q"] == [5.32, 6.45] and t[4]["q"] == [6.5, 7.7], (t[3], t[4])
t[3]["crop"] = LINKS10; t[4]["crop"] = LINKS10
# Anfang (Anschnitt mit dem Messer): am oberen Rand ragt für einzelne Bilder eine kleine hautfarbene Stelle neben dem Messergriff ins Bild → oben 6 % weg.
assert t[0]["q"] == [12.62, 14.97], t[0]
t[0]["crop"] = OBEN6
out.append(j)
j = P25.jobs(["NudelPizza"])[0]; j["ziel"] = "gewinner2712"; j["fassungen"] = {"D": j["fassungen"]["D"]}; j["ton_aus"] = HF + "testreels2512/NudelPizza_D.mp4"; j["bogen_name"] = "NudelPizza_D"
t = j["fassungen"]["D"]["teile"]; assert t[4]["q"] == [9.0, 10.15], t[4]
t[4]["crop"] = OHNE_OBEN
out.append(j)
if len(sys.argv) > 1: out = [j for j in out if j["name"] in sys.argv[1].split(",")]   # nur einzelne Gerichte: python3 plan2712_gewinner.py BananenPancakes,ToastMuffins
print(json.dumps(out, ensure_ascii=False))
