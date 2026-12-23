# -*- coding: utf-8 -*-
# Zeitplan und Metricool-Daten der Probe-Reels ab T071 (Fr 25.12.2026), erst nach Kevs Go.
# Aufruf: python3 einplan2512.py   → testreels_2512.json
# 20 Plätze: 1–5 und 11–15 gehören den fünf fertigen Gerichten (erst eine Fassung, rund 9 Stunden später die andere), 6–10 und 16–20 bleiben für die zweite Hälfte frei
#   (fünf weitere Gerichte oder zwei weitere Schnitte je Gericht, je nach Kevs Antwort). Die Nummern T071–T090 hängen fest am Platz.
# Getestet wird nur der Anfang: D Handlung/Hitze zuerst, F fertiges Gericht zuerst. Wer zuerst läuft, wechselt, denn der erste Lauf bekommt fast alles.
# Jeder Platz liegt nicht früher als derselbe am Donnerstag (höchstens 20 in 24 Stunden) und mindestens 12 Minuten neben 07:00, 14:00 und 19:00.
import json, os, datetime as D
HIER = os.path.dirname(os.path.abspath(__file__)); TAG = "2026-12-25"
HF = "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/testreels2512/"
import plan2512
T = json.load(open(HIER + "/tr2512_texte.json", encoding="utf-8"))
ZEITEN = "08:42 09:34 10:27 11:20 12:13 13:05 13:48 14:51 15:44 16:37 17:22 18:32 19:42 20:48 21:09 21:37 22:07 22:37 23:07 23:37".split()
ERSTE = [("FondueBrot", "F"), ("WeihnachtsmannKuchen", "D"), ("NudelPizza", "F"), ("PuereeTaler", "D"), ("PufferWaffeln", "F")]   # Plätze 1–5, Plätze 11–15 mit der anderen Fassung
ALT = {"PufferWaffeln": "Kartoffelpuffer-Waffeln mit Apfelmus auf einem weißen Teller", "PuereeTaler": "Goldbraune Püree-Taler mit geschmolzenem Käsekern und Schnittlauch", "WeihnachtsmannKuchen": "Lockerer Schokokuchen aus Schoko-Weihnachtsmännern, angeschnitten",
       "NudelPizza": "Spaghetti-Pizza aus der Pfanne mit Schinken und Käsefäden", "FondueBrot": "Käsefondue im ausgehöhlten Brot mit Brotwürfeln"}
def eintrag(platz, n, f, texte=T, plan=plan2512, alt=ALT):
    t = D.datetime.fromisoformat(f"{TAG}T{ZEITEN[platz - 1]}")
    for h in (7, 14, 19): assert abs((t - t.replace(hour=h, minute=0)).total_seconds()) >= 720, t
    return dict(id=f"T{70 + platz:03d}", rezept=n, test="Anfang: D Handlung/Hitze zuerst gegen F fertiges Gericht zuerst, sonst alles gleich (Frage oben, Stimme, Untertitel)",
        variante=f"{f} {plan.ERST[n][f]} zuerst, Frage oben + Stimme „{plan.HOOK[n].replace('|', ' / ')}“", video=f"testreels2512/{n}_{f}.mp4", zeit=t.isoformat(),
        info=dict(autoPublish=True, draft=False, hasNotReadNotes=False, firstCommentText="", media=[HF + f"{n}_{f}.mp4"], mediaAltText=[alt[n]], providers=[{"network": "instagram"}],
            publicationDate=dict(dateTime=t.isoformat(), timezone="Europe/Berlin"), shortener=False, smartLinkData=dict(ids=[]), text=texte[n]["ig"], instagramData=dict(type="TRIAL_REEL", isAiGenerated=True)),
        metricool_id=None, status="wartet auf Go")
def bau():
    return [eintrag(i, n, f) for i, (n, f) in enumerate(ERSTE, 1)] + [eintrag(10 + i, n, "DF"["FD".index(f)]) for i, (n, f) in enumerate(ERSTE, 1)]
def pruefen(L):
    alt = [D.datetime.fromisoformat(x["zeit"]) for x in json.load(open(HIER + "/testreels_2412.json", encoding="utf-8"))]; L = sorted(L, key=lambda x: x["zeit"])
    zeiten = [D.datetime.fromisoformat(x["zeit"]) for x in L]; mx = 0
    for i, x in enumerate(L):
        t = zeiten[i]; n24 = sum(1 for y in alt + zeiten[:i + 1] if t - D.timedelta(hours=24) < y <= t); mx = max(mx, n24)
        vor = [zeiten[k] for k in range(i) if L[k]["rezept"] == x["rezept"]]; ab = (t - vor[-1]).total_seconds() / 3600 if vor else None
        assert ab is None or ab >= 4, x["id"]
        print(x["id"], x["zeit"][11:16], x["rezept"][:20].ljust(20), x["variante"], f"| Abstand {ab:.1f} h" if vor else "", f"| {n24} in 24 h | Text {len(x['info']['text'])}")
    assert len({x["video"] for x in L}) == len(L) and mx <= 20 and all(len(x["info"]["text"]) <= 2200 for x in L); print("höchstens in 24 h:", mx, "| Anzahl", len(L)); return L
if __name__ == "__main__":
    json.dump(pruefen(bau()), open(HIER + "/testreels_2512.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
