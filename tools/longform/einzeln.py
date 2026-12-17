# -*- coding: utf-8 -*-
# Rechnet EIN Rezept in einem frischen Python-Prozess (nur das eigene Modul geladen), damit spätere Module die gemeinsame
# Nährwert-Tabelle nicht verändern. Ausgabe: JSON. Aufruf: python3 einzeln.py <modul> <key> [zucker_kcal,ew,kh,fett]
import importlib, io, contextlib, copy, json, sys
import suesse
mod,key=sys.argv[1],sys.argv[2]
with contextlib.redirect_stdout(io.StringIO()):
    m=importlib.import_module(mod)
erg=False
if 'zucker' not in m.NUT:
    m.NUT['zucker']=tuple(float(x) for x in sys.argv[3].split(',')); erg=True     # nur ein zusätzlicher Eintrag für die Zuckerzeile
R=getattr(m,'ALLE',None) or getattr(m,'NEU',None) or {r['key']:r for r in m.R}
r0=R[key]; vor=m.macros4(r0) if not r0.get('fix') else r0.get('fix')
r=copy.deepcopy(r0)
with contextlib.redirect_stdout(io.StringIO()):
    suesse.wahl({key:r})
k,p,c,f=m.macros4(r) if not r.get('fix') else r['fix']
try: zus=suesse.zeile(r,m.macros4)
except Exception as e: zus='FEHLER '+repr(e)
print(json.dumps(dict(k=k,p=p,c=c,f=f,vor_wahl=list(vor),zutaten=[f"{z['menge']} {z['name']}" for z in r['zutaten']]+list(r.get('ex',[])),schritte=list(r['schritte']),zucker=zus,
                      portion=r['portion'],anzahl=r.get('anzahl'),vs=r.get('vs'),fix=bool(r.get('fix')),zucker_ergaenzt=erg,name=r.get('name') or getattr(m,'NAME',{}).get(key),menge=r.get('menge') or getattr(m,'MENGE',{}).get(key)),ensure_ascii=False))
