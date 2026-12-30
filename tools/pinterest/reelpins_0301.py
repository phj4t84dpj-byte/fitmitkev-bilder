# -*- coding: utf-8 -*-
# Reel-Pins So 3.1.2027: v39 und v40 (Vorlage reelpins_januar.py).
import json, os, re
H=os.path.dirname(os.path.abspath(__file__)); HF='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
src=open(H+'/build_reelpins.py',encoding='utf-8').read(); exec(src[:src.index('def board(name)')])
P=json.load(open(H+'/reelpins.json',encoding='utf-8')); have={p['n'] for p in P}
NEU=[(39,'reels_2912.json','KnusperTortellini','Herzhaft unter 500 kcal'),(40,'reels_0201.json','GermknoedelKuchen','Leichte Kuchen')]
for n,f,k,b in NEU:
    if n in have: continue
    x=next(r for r in json.load(open(H+'/../reels07/'+f,encoding='utf-8')) if r['key']==k)
    P.append(dict(n=n,key=k+'Reel',name=x['titel'],video=HF+x['medien']['ig'],board=b,boardId=BID[b],title=x['titel'],desc=beschreibung(x['fc']),link='https://www.youtube.com/@fitmitkev'))
T={39:'2027-01-03T10:05:00',40:'2027-01-03T16:15:00'}
for p in P:
    if p['n'] in T:
        p['date']=T[p['n']]; assert len(p['desc'])<=500 and not re.search('abnehm|ohne zucker|zuckerfrei|weihnacht|silvester|konditor',p['title']+p['desc'],re.I),p['n']
        print(p['n'],p['date'],p['board'],p['boardId'],len(p['desc'])); print(p['video']); print(p['title']); print(p['desc'])
json.dump(P,open(H+'/reelpins.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
