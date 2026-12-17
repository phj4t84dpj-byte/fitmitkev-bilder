# -*- coding: utf-8 -*-
# X2 – Einzel-Boards zu den drei Rezepten aus tools/r6/r6_data.py (vidIQ-Ideen, Kev 17.12., 15:06).
import sys, os, json
_D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_D)
sys.path.insert(0,'/home/claude/fitmitkev-bilder/tools/r6')
from g112_data import NUT, PIECE, nut, Z, P_END, macros4
import r6_data as _R6
SERIE='X2'
NEU={r['key']:dict(r,zutaten=[dict(z) for z in r['zutaten']],ex=list(r['ex'])) for r in _R6.R}
for _r in NEU.values(): _r.setdefault('kurz',['–','–','–'])
ALLE=dict(NEU)
import suesse; suesse.wahl(ALLE)
R=list(ALLE.values())
PLURAL={'KokosmakronenBlech'}
NAME={k:v['name'] for k,v in ALLE.items()}
EMO={k:v['emo'] for k,v in ALLE.items()}
MENGE={k:v['menge'] for k,v in ALLE.items()}
ORDER={}
_ob=os.path.join(_D,'order_best.json')
if os.path.exists(_ob): ORDER.update({k:v for k,v in json.load(open(_ob)).items() if v})
if __name__=='__main__':
    for r in R: print(r['key'],macros4(r),[z['name'] for z in r['zutaten']])
