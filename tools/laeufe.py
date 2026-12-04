# -*- coding: utf-8 -*-
"""Wann lief ein Rezept zuletzt auf der Hauptseite? Sammelt alle Beitragsdaten der Tagesbauten (tools/g*/*_posts.json, us1, x1)
und sucht nach Key ODER Namensteil (Groß/Klein egal). Nur Key reicht nicht: Wiederholungen liefen teils unter neuem Key und neuem Namen.
Aufruf: python3 tools/laeufe.py Kokosmakronen "Crêpes|Crepes" Hefezopf      (jedes Argument ist ein regulärer Ausdruck)
        python3 tools/laeufe.py --seit 2026-11-22                            (alle Beiträge ab dem Tag, nach Datum)
Hinweis: enthält, was GEBAUT und mit Datum versehen wurde. Ob ein Beitrag wirklich lief, steht in Metricool (verschobene Beiträge: metricool_ids.json)."""
import json, glob, os, re, sys
R=os.path.dirname(os.path.abspath(__file__))
def alle():
    out=[]
    for f in sorted(glob.glob(f'{R}/g*/*_posts.json'))+glob.glob(f'{R}/us1/us1_posts.json')+glob.glob(f'{R}/x1/x1_posts.json'):
        try: ps=json.load(open(f))
        except Exception as e: print('   nicht lesbar:',f,e); continue
        for p in ps:
            if not isinstance(p,dict): continue
            d=p.get('date') or p.get('vorschlag') or ''
            if not d and 'gta' in f and p.get('zeit'): d='2026-11-19T'+p['zeit']      # GTA-VI-Tag (Do 19.11.2026), dort steht nur die Uhrzeit
            out.append((d[:16],p.get('key',''),p.get('alt',''),os.path.basename(os.path.dirname(f)),p.get('rep') or ''))
    mit={(a[3],a[1]) for a in out if a[0]}                                              # *_neu_posts.json sind Auszüge ohne Datum: weglassen, wenn derselbe Key im Ordner mit Datum steht
    return sorted(a for a in out if a[0] or (a[3],a[1]) not in mit)
if __name__=='__main__':
    A=alle(); args=sys.argv[1:]
    if args and args[0]=='--seit':
        for a in A:
            if a[0][:10]>=args[1]: print(*a,sep=' | ')
    else:
        for q in args:
            hits=[a for a in A if re.search(q,a[1]+' '+a[2],re.I)]
            print(f'== {q}: {len(hits)} Treffer'+(f', zuletzt {hits[-1][0][:10]}' if hits else ''))
            for a in hits[-6:]: print('   ',*a,sep=' | ')
