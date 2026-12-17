# -*- coding: utf-8 -*-
# Holt die Rezepte für das Longform-Dokument wortgleich aus den Datenmodulen (mit Süße nach Wahl und allen vier Nährwerten).
import importlib, io, contextlib, copy, json, sys
import suesse
W={'KaesekuchenOhneBoden':('g109_data','Käsekuchen ohne Boden','12 Stücke, Springform 26 cm'),
   'SalamiPizza':('g125_data',None,'2 Pizzen, je ca. 22 cm'),
   'Quarkbaellchen':('g120_data',None,None),'Mutzen':('g121_data',None,None),'Berliner':('g116_data',None,None),
   'ZimtschneckenOats':('g119_data',None,'2 Portionen'),
   'OfenOmelett':('g91_data','Ofen-Omelett mit Schinken','4 Portionen, Auflaufform 20 × 30 cm'),
   'BakedOats':('g107_data','Schoko-Baked-Oats','1 Portion, kleine Ofenform'),
   'Bauernfruehstueck':('g96_data','Bauernfrühstück','2 Portionen'),
   'Fruehstuecksbroetchen':('g90_data','Frühstücksbrötchen aus Skyr-Teig','8 Stück'),
   'DoenerKartoffeln':('g118_data',None,None),'SmashWrap':('g128_data',None,None),
   'CrispyBurger':('g98_data','Crispy-Chicken-Burger','4 Burger'),
   'Reispfanne':('g92_data','Paprika-Hack-Reis-Pfanne','4 Portionen, 1 große Pfanne'),
   'MandarinBowl':('g111_data','Mandarinen-Käsekuchen-Bowl','1 Portion, kleine Auflaufform 15 × 10 cm'),
   'GyrosAuflauf':('g119_data',None,None),
   'BlitzKaesekuchen':('g96_data','Blitz-Käsekuchen','8 Stücke, Springform 20 cm'),
   'Tenders':('g127_data',None,None)}
def hole():
    out={}
    for key,(mod,name,menge) in W.items():
        with contextlib.redirect_stdout(io.StringIO()):
            m=importlib.import_module(mod)
        R=getattr(m,'ALLE',None) or getattr(m,'NEU',None) or {r['key']:r for r in m.R}
        r=copy.deepcopy(R[key]); assert not r.get('fix'), key
        with contextlib.redirect_stdout(io.StringIO()):
            suesse.wahl({key:r})
        k,p,c,f=m.macros4(r)
        nm=name or r.get('name') or getattr(m,'NAME',{}).get(key)
        mg=menge or r.get('menge') or getattr(m,'MENGE',{}).get(key)
        assert nm and mg,(key,nm,mg)
        zut=[f"{z['menge']} {z['name']}" for z in r['zutaten']]+list(r.get('ex',[]))
        try: zus=suesse.zeile(r,m.macros4)
        except Exception as e: zus=''
        out[key]=dict(name=nm,menge=mg,portion=r['portion'],k=k,p=p,c=c,f=f,zutaten=zut,schritte=list(r['schritte']),zucker=zus,anzahl=r.get('anzahl'),vs=r.get('vs'))
    return out
if __name__=='__main__':
    o=hole(); json.dump(o,open('rezepte.json','w'),ensure_ascii=False,indent=1)
    for k,v in o.items(): print(f"{k:22s} {v['name'][:40]:40s} | {v['menge'][:38]:38s} | {v['portion']:14s} | {v['k']} {v['p']} {v['c']} {v['f']} | anz {v['anzahl']} | {v['zucker'][:70]}")
