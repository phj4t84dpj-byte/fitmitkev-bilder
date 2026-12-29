# Schnittplan der vier Brot-Test-Reels (Kev 29.12., 21:42/21:47): Szene 1 kurz und in Bewegung, Aufbau wie Käse-Puffs und Pancakes. Rohvideos roh2 (Muse, Muster vom 23.12.), Zeiten ab 15 = erstes Rohvideo.
import json
HF="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
def s(a,b,bis,halt="anfang",crop=None):
    p={"q":[a,b],"bis":bis,"halt":halt}
    if crop: p["crop"]=crop
    return p
E="ende"; NAH=[0.10,0.16,0.90,0.96]
P={"BrokkoliBrot":[s(.05,2.15,3,"ganz"),s(10.5,11.68,5,"ende"),s(2.3,3.75,8),s(4.12,4.95,11),s(5.0,7.4,15),s(7.5,9.4,17),s(.6,2.15,19,"ganz",NAH),s(10.0,11.68,22,"ende",NAH),s(15.3,17.6,24),s(12.75,14.95,E)],
"KartoffelBrot":[s(.05,2.4,3,"ganz"),s(11.4,12.62,5,"ende"),s(2.5,3.9,6),s(5.3,7.4,12),s(8.15,9.9,14),s(.6,2.4,17,"ganz",NAH),s(10.1,12.62,21,"ende",NAH),s(12.7,14.95,E)],
"BohnenBrot":[s(.05,2.4,4,"ganz"),s(11.5,12.45,6),s(2.6,3.8,10),s(4.0,4.9,11),s(5.2,7.4,13),s(8.1,9.9,15),s(.6,2.4,18,"ganz",NAH),s(11.5,12.45,20,"anfang",NAH),s(12.75,14.95,E)],
"MandarinenHafer":[s(.05,2.4,3,"ganz"),s(13.65,14.95,6),s(2.75,4.3,10),s(4.5,5.1,11),s(5.2,7.4,13),s(1.3,2.4,14,"ganz",NAH),s(7.6,9.9,17,"ganz"),s(10.2,11.85,19),s(8.4,9.95,22,"ende",NAH),s(16.0,18.6,24),s(13.3,14.95,E)]}
T=json.load(open('trbrot_texte.json'))
json.dump([dict(name=n,titel=f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}",roh=[HF+f"trbrot/roh2/{n}.mp4",HF+f"trbrot/roh/{n}.mp4"],text=T[n]['sprecher'],ziel="trbrot/fertig",fassungen={"D":{"teile":t,"hook":"|".join(T[n]['oben'])}}) for n,t in P.items()],open('plan_brot.json','w'),ensure_ascii=False,indent=1)
