# Namen auf dem Cover (eine oder zwei Zeilen) und das Rohvideo mit den fertigen Gerichten je Rezept.
import json
N = {1:"Pesto-Hähnchen",2:"Glasnudel|Pad Thai",3:"Cremige Gnocchi|mit Hähnchen",4:"Pizza-Toasties",5:"Käse-Tortellini",6:"Schweinefilet|im Schinkenmantel",7:"Apfel-Pfannkuchen",8:"Cremige|Feta-Pasta",
9:"Gefüllte|Ofenkartoffel",10:"Halbes Hähnchen|mit Ofengemüse",11:"Kartoffelspalten|mit Hack und Käse",12:"Wrap-Auflauf|mit Hähnchen",13:"Senf-Hähnchen|mit Kartoffeln",14:"Zwetschgenkuchen",15:"Kebab-Spieße|im Wrap",
16:"Frühstückstoast",17:"Kartoffelgratin|mit Schinken",18:"Hähnchen-Burger",19:"Nudelauflauf|mit Schinken und Käse",20:"Kartoffel-Ei-Taler",21:"Schokokuchen|mit Quark",22:"Zitronen-Hähnchen|mit Kartoffeln",
23:"Omelett mit|Spinat und Tomate",24:"Zwiebel-Rahm-|Hähnchen",25:"Blumenkohl-|Käse-Taler",26:"Frikadellen|mit Möhren",27:"Hähnchen mit|Spinat-Spätzle",28:"Kaiserschmarrn",29:"Flammkuchen",30:"Bauernfrühstück",
31:"Hähnchenschenkel",32:"Hackbällchen|in Tomatensoße",33:"Kartoffelecken|mit Kräuterquark",34:"Hähnchen-|Reis-Pfanne",35:"Berliner",36:"Käse-Wrap|mit Paprika",37:"Feta-Happen",38:"Cordon bleu",39:"Pizza-Ecken|mit Dip",
40:"Hähnchen-Bites",41:"Fischstäbchen",42:"Gnocchi-Churros",43:"Kartoffel-Schinken-|Schiffchen",44:"Hackfleisch-|Brötchen",45:"Hähnchen mit|Spinat-Feta-Füllung",46:"Eier-Auflauf|mit Gemüse",47:"Süßkartoffel|mit Hack",
48:"Hähnchen in|Champignonsoße",49:"Quarkbällchen",50:"Pide mit|Spinat und Feta",51:"Spiral-Hotdog",52:"Hackbraten|mit Kartoffeln",53:"Salat mit|Kichererbsen",54:"Nudeln mit Brokkoli|und Hähnchen",55:"Bratkartoffeln|mit Spiegelei",
56:"Schokobrötchen",57:"Langos",58:"Hähnchenspieße",59:"Hähnchenschnitzel",60:"Wrap-Lasagne",61:"Champignons|mit Knoblauch-Dip",62:"Gnocchi-Auflauf",63:"Marmorkuchen",64:"Thunfisch-Pizza",65:"Pommes mit|Hähnchenstreifen",
66:"Hähnchenkeulen|mit Paprika",67:"Tortellini-Auflauf",68:"Feta-Frikadellen",69:"Gebratene Nudeln",70:"Vanille-Kuchen",71:"Garnelen|mit Gemüse",72:"Kebab-Tasche",73:"Kartoffel-Hack-|Auflauf",74:"Kartoffel-Brokkoli-|Gratin",
75:"Mini-Calzone",76:"Paprika mit|Ei und Feta",77:"Quark-Wölkchen",78:"Schinken-Käse-|Spieße",79:"Hähnchen-Röllchen",80:"Entenbrust mit|Rosmarinkartoffeln",81:"Zucchini-Taler",82:"Nachos mit Hack",83:"Kartoffelpfanne|mit Feta",
84:"Möhrenkuchen",85:"Lachs mit|Tomaten und Feta",86:"Backcamembert",87:"Putenbraten",88:"Eier im|Kartoffelnest",89:"Käsestangen|im Wrap",90:"Gemüse-Bolognese",91:"Beerenkuchen",92:"Hähnchen mit|Zucchini und Reis",
93:"Cheeseburger-|Brötchen",94:"Schweinefilet mit|Champignons",95:"Ei-Brötchen|mit Schinken",96:"Fächerkartoffeln",97:"Wrap-Taschen|mit Hähnchen",98:"Apfel-Crumble",99:"Knusprige|Hähnchenkeulen"}
V = {n: f"airfryer/roh/R{n:03d}k_A.mp4" for n in range(1, 100)}
V.update({4: "airfryer/roh/R004t_A.mp4", 5: "airfryer/roh/R005t_A.mp4", 16: "airfryer/roh/R016k_E.mp4", 22: "airfryer/roh/R004k_A.mp4", 23: "airfryer/roh/R005k_A.mp4", 27: "airfryer/roh/R027k_C.mp4"})
assert sorted(N) == list(range(1, 100))
def liste(nrn, zeiten): return [{"nr": n, "name": N[n].split("|"), "video": V[n], "t": (zeiten[n] if isinstance(zeiten, dict) else zeiten)} for n in nrn]
if __name__ == "__main__":
    import sys
    a, b = int(sys.argv[1]), int(sys.argv[2]); print(json.dumps(liste(range(a, b + 1), [4.5, 7.2, 9.7, 14.0]), ensure_ascii=False))
