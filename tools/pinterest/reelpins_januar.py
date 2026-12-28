# -*- coding: utf-8 -*-
# Reel-Pins ab Fr 1.1.2027: v35 (Vorrat) und v36–v38 aus den Reels vom 27.–29.12. (Instagram-Fassung ohne Facebook-Schlusskarte).
import json, os, re
H=os.path.dirname(os.path.abspath(__file__)); HF='https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/'
src=open(H+'/build_reelpins.py',encoding='utf-8').read(); exec(src[:src.index('def board(name)')])
P=json.load(open(H+'/reelpins.json',encoding='utf-8')); have={p['n'] for p in P}
NEU=[(36,'reels_2712.json','Kirschenmichel','Leichte Kuchen'),(37,'reels_2912.json','FaecherKartoffeln','Herzhaft unter 500 kcal'),(38,'reels_2812.json','HackMuffins','Herzhaft unter 500 kcal')]
for n,f,k,b in NEU:
    if n in have: continue
    x=next(r for r in json.load(open(H+'/../reels07/'+f,encoding='utf-8')) if r['key']==k)
    P.append(dict(n=n,key=k+'Reel',name=x['titel'],video=HF+x['medien']['ig'],board=b,boardId=BID[b],title=x['titel'],desc=beschreibung(x['fc']),link='https://www.youtube.com/@fitmitkev'))
T={35:'2027-01-01T10:05:00',36:'2027-01-01T16:15:00',37:'2027-01-02T10:05:00',38:'2027-01-02T16:15:00'}
for p in P:
    if p['n'] in T:
        p['date']=T[p['n']]; assert len(p['desc'])<=500 and not re.search('abnehm|ohne zucker|zuckerfrei|weihnacht|silvester|konditor',p['title']+p['desc'],re.I),p['n']
        print(p['n'],p['date'],p['board'],p['boardId'],len(p['desc'])); print(p['video']); print(p['title']); print(p['desc'])
json.dump(P,open(H+'/reelpins.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
