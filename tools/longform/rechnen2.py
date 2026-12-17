# -*- coding: utf-8 -*-
# Januar-Plan (17.12.2026): Kohlenhydrate und Fett für Archiv-Rezepte nachrechnen und gegen die veröffentlichten kcal/Eiweiß prüfen.
import io, contextlib, json, importlib, glob, os, re
N={}; P={}; QUELLE={}
TOOLS=os.path.dirname(os.path.dirname(os.path.abspath(__file__))) if os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))=='tools' else '/home/claude/fitmitkev-bilder/tools'
mods=sorted(set(os.path.basename(p)[:-3] for p in glob.glob(TOOLS+'/g*/g*_data.py')), key=lambda s:(len(s),s))
for mn in mods:
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            m=importlib.import_module(mn)
    except Exception as e: continue
    for k,v in dict(getattr(m,'NUT',{})).items():
        if k in N and tuple(N[k])!=tuple(v): QUELLE.setdefault(k,[]).append((mn,tuple(v)))
        N[k]=tuple(v)
    for k,v in dict(getattr(m,'PIECE',{})).items(): P[k]=v
def s(*teile):
    k=p=c=f=0
    for item,gr in teile:
        if isinstance(gr,str):   # 'x2' = Stück
            gg,(a,b,cc,d)=P[item]; n=float(gr[1:]); k+=a*n; p+=b*n; c+=cc*n; f+=d*n
        else:
            a,b,cc,d=N[item]; k+=a*gr/100; p+=b*gr/100; c+=cc*gr/100; f+=d*gr/100
    return k,p,c,f
def r5(x): return int(round(x/5.0)*5)
def zeig(name,t,teiler,soll):
    k,p,c,f=[v/teiler for v in t]
    ok=(r5(k)==soll[0] and round(p)==soll[1])
    print(f"{name:36s} {k:6.1f} → {r5(k):4d} kcal (Archiv {soll[0]}) | {p:5.1f} → {round(p):3d} P (Archiv {soll[1]}) | {c:5.1f} → {round(c):3d} KH | {f:5.1f} → {round(f):3d} F | {'PASST' if ok else 'WEICHT AB'}")
    return dict(k=r5(k),p=round(p),c=round(c),f=round(f),roh=[round(k,1),round(p,1),round(c,1),round(f,1)],soll=list(soll),passt=ok)
if __name__=='__main__':
    for k in ['rind','lachs','zwiebel','zwiebeln','paprika','rote_paprika','putenschinken','kaesescheiben','kaese_light','oel','olivenoel','cornflakes','honig','senf','brokkoli','gurke','haehnchen','haehnchenkeule','haferflocken','skyr','kuerbiskerne','leinsamen','kartoffeln','tomatenmark','ei']:
        print(f"  {k:16s} NUT {N.get(k)} | PIECE {P.get(k)} | andere Werte: {QUELLE.get(k)}")
