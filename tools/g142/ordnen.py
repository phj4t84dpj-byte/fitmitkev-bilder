# Sucht je Board eine Kachel-Reihenfolge ohne Warnung (kurze Etiketten neben Titel und in der Pfeil-Reihe).
import sys, os, io, contextlib, json, itertools, random
os.environ['OHNE_BOX']='1'
import render as RD, g142_data as G
def warn(k):
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf): RD.render([k])
    return '!!' in buf.getvalue()
best=json.load(open('order_best.json')) if os.path.exists('order_best.json') else {}   # vorhandene Reihenfolgen behalten
for k in sys.argv[1:]:
    n=len(G.ALLE[k]['zutaten']); names=[z['name'] for z in G.ALLE[k]['zutaten']]
    L=sorted(range(n),key=lambda i:len(names[i]))      # kurz → lang
    cands=[]
    # lange zuerst und zuletzt, kurze in die Mitte
    for sh in range(40):
        random.seed(sh); o=list(range(n)); random.shuffle(o); cands.append(o)
    ok=None
    for o in cands:
        RD.ORDER[k]=o
        if not warn(k): ok=o; break
    print(k, ok); best[k]=ok
json.dump(best,open('order_best.json','w'))
