# Käsefondue im Brot, Fassung D, neu geschnitten für Facebook-Reel und Short (Gewinner der Probe-Reels, Sa 26.12.2026).
# Einziger Unterschied zu plan2512.py: Die Rühr-Szene (Rohvideo 5,3–7,6 s) ist rechts um 8 % beschnitten, weil dort für einzelne Bilder
# eine verwischte Fingerkuppe ins Bild ragt (Regel „Keine KI-Fehler“). Ziel-Ordner gewinner2612.
#   python3 plan2512_fondue.py > plan_2512_fondue.json
import json, plan2512 as P
RE8 = [0.0, 0.04, 0.92, 0.96]
j = P.jobs(["FondueBrot"])[0]; j["ziel"] = "gewinner2612"; j["fassungen"] = {"D": j["fassungen"]["D"]}
t = j["fassungen"]["D"]["teile"]; assert t[2]["q"] == [5.3, 7.6], t[2]; t[2]["crop"] = RE8
print(json.dumps([j], ensure_ascii=False))
