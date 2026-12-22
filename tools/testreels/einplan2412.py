# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der 20 Probe-Reels T051–T070 (Do 24.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2412.py   → testreels_2412.json
# Höchstens 20 Probe-Reels in 24 Stunden (berichtete, nicht offizielle Instagram-Grenze): jedes neue kommt erst, wenn ein gestriges aus dem Fenster fällt.
# Reihum Video 1–5, dann von vorn. Die Fassungen laufen SPIEGELVERKEHRT zum 22.12. (A auf den Plätzen von D, B auf denen von C …), weil beide Tage dasselbe testen:
#   zusammengerechnet lief jede Fassung dann gleich oft früh und spät.
# Kev Di 22.12., 20:36 („Untertitel und stimme + direkt aus dem Ofen bzw diese zeitraffer funktioniert wahrscheinlich am besten“): Fassung C (nur Geräusche) ist durch E ersetzt (Ofen oder Zeitraffer zuerst, Stimme, Frage oben).
# Die öffentlichen Reel-Zeiten 07:00, 14:00 und 19:00 bleiben mindestens 12 Minuten frei.
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-24"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2412/"
V = ["Quarkbaellchen", "KalterHundKokos", "ButterChicken", "DonauwelleFuerDich", "CordonBleuAuflauf"]; F = "ABCD"
import plan2412
T = json.load(open(HIER + "/tr2412_texte.json", encoding="utf-8"))
ALT = {"Quarkbaellchen": "Quarkbällchen aus dem Ofen in Zimt gewälzt", "KalterHundKokos": "Kalter Hund mit heller Kokoscreme und Schokocreme", "ButterChicken": "Butter Chicken mit Reis auf einem weißen Teller",
       "DonauwelleFuerDich": "Kleine Donauwelle mit Kirschen, Vanillecreme und Schokolade in der Auflaufform", "CordonBleuAuflauf": "Cordon-Bleu-Auflauf mit Hähnchen, Schinken und Käsekruste"}
ZEITEN = "08:40 09:32 10:25 11:18 12:11 13:03 13:48 14:49 15:42 16:35 17:20 18:30 19:40 20:46 21:07 21:35 22:05 22:35 23:05 23:35".split()
def bau():
    out = []
    for i, z in enumerate(ZEITEN):
        t = D.datetime.fromisoformat(f"{TAG}T{z}"); block, pos = divmod(i, 5); n = V[pos]; x = 3 - (block + pos) % 4; f = F[x]
        for h in (7, 14, 19): assert abs((t - t.replace(hour=h, minute=0)).total_seconds()) >= 720, z
        hook = plan2412.HOOK[n][0].replace("|", " / ") if f == "D" else ""; erst, ton = plan2412.ERST[n][x].replace(" zuerst", ""), plan2412.TON[f]
        if f == "C": f, erst, ton, hook = "E", plan2412.E_ERST[n], "Frage oben + Stimme", plan2412.E_HOOK[n].replace("|", " / ")
        out.append(dict(id=f"T{51 + i:03d}", rezept=n, test="A fertiges Gericht / B Hitze / D Zubereitung + Text / E Ofen oder Zeitraffer + Frage, zwei Rohvideos je Gericht", variante=f"{f} {erst} zuerst, {ton}" + (f" „{hook}“" if hook else ""),
          video=f"testreels2412/{n}_{f}.mp4", zeit=t.isoformat(),
          info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[ALT[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=T[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
          metricool_id=None, status="wartet auf Go"))
    return out
if __name__ == "__main__":
    L = bau(); alt = [D.datetime.fromisoformat(x["zeit"]) for x in json.load(open(HIER + "/testreels_2312.json", encoding="utf-8"))]
    zeiten = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for i, x in enumerate(L):
        t = zeiten[i]; n24 = sum(1 for y in alt + zeiten[:i + 1] if t - D.timedelta(hours=24) < y <= t); mx = max(mx, n24)
        vor = [zeiten[k] for k in range(i) if L[k]["rezept"] == x["rezept"]]
        print(x["id"], x["zeit"][11:16], x["rezept"][:18].ljust(18), x["variante"], f"| Abstand {((t - vor[-1]).total_seconds() / 3600):.1f} h" if vor else "", f"| {n24} in 24 h")
    assert len({(x["rezept"], x["video"]) for x in L}) == 20 and mx <= 20
    print("höchstens in 24 h:", mx); json.dump(L, open(HIER + "/testreels_2412.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
