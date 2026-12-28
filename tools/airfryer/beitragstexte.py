# -*- coding: utf-8 -*-
# Beitragstexte der Airfryer-Reihe (Facebook + 1. Kommentar, Instagram, YouTube) aus einem Datensatz je Rezept.
#   python3 beitragstexte.py [ordner]  → beitragstexte.json und Airfryer-Texte.txt
import sys, os, json, re
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER + "/../einplanen"); import schutz
R = {1: dict(gericht="Pesto-Hähnchen mit Tomate und Mozzarella", kurz="Pesto-Hähnchen mit Mozzarella", kcal=370, vs=640, ew=52, kh=5, fett=15, port="2 Portionen", je="pro Portion", emoji="🍗",
  intro="Außen Käse, der Fäden zieht, innen saftiges Hähnchen: Pesto, Tomate und Mozzarella machen aus zwei einfachen Filets ein richtiges Abendessen. Mit leichtem Mozzarella und nur einem Löffel Pesto pro Filet",
  vergleich="für das Pesto-Hähnchen mit normalem Mozzarella und viel Öl",
  zutaten=["2 Stück Hähnchenbrustfilets (je 160 g, etwa 2 cm dick)", "2 EL grünes Pesto (30 g)", "2 Stück kleine Tomaten", "125 g Mozzarella light", "1 TL Paprikapulver", "Salz, Pfeffer", "ein paar Blätter Basilikum"],
  schritte=["Den Airfryer auf 180 °C vorheizen. Die Filets trocken tupfen und mit Paprika, Salz und Pfeffer einreiben.", "Jedes Filet mit 1 EL Pesto bestreichen.", "Tomaten und Mozzarella in Scheiben schneiden und abwechselnd darauflegen.", "In den Korb legen und 16 Minuten garen, bis der Käse goldbraun ist. Innen soll das Fleisch mindestens 70 °C haben.", "Mit Basilikum bestreuen und sofort servieren."],
  ofen="Kein Airfryer? Im Backofen bei 200 °C Ober-/Unterhitze dauert es 22–25 Minuten.", dazu="Dazu passt ein großer Salat oder eine Scheibe Brot.", frage="Welches Gericht soll als Nächstes in den Airfryer?", tags=["pestohähnchen", "hähnchen", "mozzarella"])}
import rezepte_2_20; R.update(rezepte_2_20.R)
VERBOTEN = ("abnehm", "ohne zucker", "zuckerfrei", "xylit", "esn", "kommentiere", "konditor", "höflich", "im glas", "weihnacht", "silvester", "wie früher")
def reihe(t): return re.sub(r'(Nr\. |Rezept )(\d)O', r'\g<1>\g<2>0', t).replace('1OO Sattmacher', '100 Sattmacher').replace('von 1OO', 'von 100').replace('der 1OO', 'der 100')      # Reihenname und Nummer behalten echte Nullen
def texte(n):
    r = R[n]; z = "\n".join("• " + x for x in r["zutaten"]); s = "\n".join(f"{i}. {x}" for i, x in enumerate(r["schritte"], 1))
    naehr = f"Nährwerte {r['je']}: ca. {r['kcal']} kcal | {r['ew']} g Eiweiß | {r['kh']} g Kohlenhydrate | {r['fett']} g Fett"
    kern = f"{r['intro']}: {r['kcal']} kcal {r['je']} statt {r['vs']} {r['vergleich']}!"
    rezept = f"Zutaten ({r['port']}):\n{z}\n\nSo geht's:\n{s}\n\n{r['ofen']} {r['dazu']}\n\n{naehr}"
    fb = schutz.beitrag(f"100 Sattmacher Airfryer Rezepte, Nr. {n}: {r['kurz']} {r['emoji']} {r['kcal']} kcal {r['je']}.\n\n{r['frage']}\n\nRezept im 1. Kommentar ⤵️\n\n#airfryer #heißluftfritteuse #{r['tags'][0]} #{r['tags'][1]}")
    fc = schutz.kommentar(f"{r['gericht']}\n\n{kern}\n\n{rezept}\n\nBleib satt! 💪")
    ig = schutz.kommentar(f"100 Sattmacher Airfryer Rezepte ohne viel Schnickschnack. Rezept {n} von 100 {r['emoji']}\n\n{r['gericht']}: {r['kcal']} kcal {r['je']} statt {r['vs']}.\n\n{r['intro'].rsplit('. ', 1)[0]}.\n\n{rezept}\n\nFolge mir, dann verpasst du keins der 100 Rezepte.\n\n{r['frage']}\n\n#airfryer #airfryerrezepte #heißluftfritteuse #{r['tags'][0]} #fitmitkev")
    yt = f"Airfryer Rezepte ohne viel Schnickschnack, Rezept {n} von 100: {r['gericht']}. Nur {r['kcal']} kcal {r['je']}.\n\n{kern}\n\n{rezept}\n\nJeden Tag kommt ein neues Airfryer Rezept. Abonniere den Kanal, dann verpasst du keins.\n\n{r['frage']}\n\n#shorts #airfryer #heißluftfritteuse #rezept #{r['tags'][0]}"
    titel = f"Airfryer Rezepte {n}/100: {r['kurz']}, nur {r['kcal']} kcal #shorts"
    fb, fc, ig = reihe(fb), reihe(fc), reihe(ig)
    alles = (fb + fc + ig + yt + titel).lower()
    for w in VERBOTEN: assert w not in alles, (n, w)
    assert not re.search(r"\busa\b", alles); assert len(fb) < 255, len(fb); assert len(ig) <= 2200, len(ig); assert len(titel) <= 100, len(titel); assert "eiweiß" not in fb.lower() and r["kcal"] < 500 < 9999
    return dict(nr=n, facebook=fb, kommentar=fc, instagram=ig, youtube_titel=titel, youtube=yt, tags=["airfryer rezepte", "heißluftfritteuse rezepte", "airfryer", r["kurz"].lower(), "schnelle rezepte", "rezepte mit wenig kalorien"])
if __name__ == "__main__":
    o = sys.argv[1] if len(sys.argv) > 1 else "."; X = [texte(n) for n in R]; json.dump(X, open(o + "/beitragstexte.json", "w"), ensure_ascii=False, indent=1)
    L = []
    for x in X: L += [f"REZEPT {x['nr']} VON 100", "", "===== FACEBOOK BEITRAG", x["facebook"], "", "===== FACEBOOK 1. KOMMENTAR", x["kommentar"], "", "===== INSTAGRAM (fitmitkevclips)", x["instagram"], "", "===== YOUTUBE TITEL", x["youtube_titel"], "", "===== YOUTUBE BESCHREIBUNG", x["youtube"], "", ""]
    open(o + "/Airfryer-Rezept-1-bis-20-Texte.txt", "w").write("\n".join(L)); print(L[3], "\n----\n", L[6], "\n----\n", L[9][:500], "\n----\n", L[12]); print([len(X[0][k]) for k in ("facebook", "kommentar", "instagram", "youtube")])
