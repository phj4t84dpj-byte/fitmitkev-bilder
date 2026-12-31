# Schnittplan der vier Test-Reels vom Do 31.12.2026 (drei Trend-Ideen, Gyros-Nudelsalat neu). Szene 1 unter 2,2 s mit Handlung.
import json
HF="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/"
def s(a,b,bis,halt="anfang",crop=None):
    p={"q":[a,b],"bis":bis,"halt":halt}
    if crop: p["crop"]=crop
    return p
E="ende"; NAH=[0.10,0.16,0.90,0.96]
P={"NudelnRoh":[s(.05,2.2,5,"ganz"),s(12.9,14.3,8,"anfang",NAH),s(2.55,4.6,12),s(5.4,7.6,15,"ganz"),s(7.85,9.2,17),s(10.05,12.4,22,"ganz"),s(12.52,14.98,E)],
"PizzaBowl":[s(.05,2.4,3,"ganz"),s(13.2,14.9,6),s(2.6,3.9,10),s(4.1,4.95,11),s(6.55,7.4,12),s(7.6,8.7,13),s(10.0,10.75,15),s(10.6,11.7,17),s(12.6,14.9,21,"ende"),s(.05,2.48,E,"ganz",NAH)],
"PuereeHack":[s(.05,1.7,2,"ganz"),s(13.0,14.4,6,"anfang",NAH),s(2.55,4.95,10),s(5.33,7.45,12,"ganz"),s(7.55,9.0,15),s(10.05,12.35,19,"ganz"),s(12.5,14.98,E)],
"GyrosNudelsalat":[s(.05,2.1,3,"ganz"),s(12.9,14.6,7,"anfang",NAH),s(2.55,5.0,11),s(5.4,7.1,15),s(7.6,8.6,16),s(.25,2.1,18,"ganz",NAH),s(10.6,12.2,21),s(12.55,14.95,E)]}
T=json.load(open('trtrend_texte.json')); G=json.load(open('tr3012_texte.json'))['GyrosNudelsalat']
G=dict(G,oben=['Nudelsalat mit Gyros?','Schmeckt wie beim Griechen!']); T['GyrosNudelsalat']=G
json.dump([dict(name=n,titel=f"{T[n]['titel']} · {T[n]['kcal']} kcal {T[n]['portion']}",roh=HF+f"trtrend/roh/{n}.mp4",text=T[n]['sprecher'],ziel="trtrend/fertig",fassungen={"D":{"teile":t,"hook":"|".join(T[n]['oben'])}}) for n,t in P.items()],open('plan_trend.json','w'),ensure_ascii=False,indent=1)
