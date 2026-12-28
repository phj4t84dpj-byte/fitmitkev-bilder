# -*- coding: utf-8 -*-
# G147 – Mo 4.1.2027 (Tag 1 im 30-Tage-Plan): 22 Rezeptbilder im 24er-Raster; 06:00 = B5 (Buch), 14:00 = MW38.
# 19:35 = Rezept aus der „Wohlfühlküche in leicht“ mit Bundle-Zeile. Frage-Test bis 6.1., Zeile „Tauschen“.
import json, os, re, sys
sys.dont_write_bytecode=True
import g147_data as G
import suesse
sys.path.insert(0,"/home/claude/fitmitkev-bilder/tools/einplanen"); import schutz, tausch, frage_test
D=os.path.dirname(os.path.abspath(__file__))
URL="https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/boards147/{}.jpg"
TAG='2027-01-04'
SO=[('06:30', 'WinterWoelkchen'), ('07:35', 'KaesekuchenOhneBoden'), ('08:10', 'Nussecken'), ('08:45', 'HimbeerBowl'), ('09:20', 'Puddingbrezel'), ('09:55', 'HandbrotChampignon'), ('10:30', 'Spiegeleikuchen'), ('11:05', 'Pide'), ('11:40', 'GebrateneNudeln'), ('12:32', 'DuploBowl'), ('13:00', 'HackSchnecken'), ('13:30', 'Tortellini'), ('14:35', 'LinzerTorte'), ('15:10', 'Schlafrock'), ('15:45', 'MohnStreuselkuchen'), ('16:20', 'YesToertchen'), ('17:20', 'LoeffelCookie'), ('17:45', 'ApfelPuddingStreusel'), ('18:35', 'Donauwelle'), ('19:35', 'HaehnchenNudelauflauf'), ('20:10', 'Samtkuchen'), ('20:45', 'BrownieKaesekuchen')]
def kopf(k,lab,emo,frage,tags): return f"{k} kcal {lab} {emo}\n\n{frage}\n\nRezept im 1. Kommentar ⤵️\n\n{tags}"
def build(key):
    r=G.ALLE[key]; k,p,c,f=G.macros4(r); lab=r['portion']
    zut="\n".join(f"• {z['menge']} {z['name']}" for z in r['zutaten'])
    if r['ex']: zut+="\n"+"\n".join(f"• {e}" for e in r['ex'])
    steps="\n".join(f"{j+1}. {s}" for j,s in enumerate(r['schritte']))
    zus=suesse.zeile(r,G.macros4)
    fc=(f"{G.NAME[key]}\n\n{r['intro'].format(k=k,p=p)}\n\nZutaten ({G.MENGE[key]}):\n{zut}\n\nSo geht's:\n{steps}\n\n"
        f"Nährwerte {lab}: ca. {k} kcal | {p} g Eiweiß"+(f" | {c} g Kohlenhydrate | {f} g Fett" if c is not None else "")+(f"\n{zus}" if zus else "")+f"\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{r['frage']}")
    return dict(text=kopf(k,lab,G.EMO[key],r['frage'],r['tags']),fc=fc,alt=G.NAME[key],kcal=k,suess=bool(r.get('suess')))
posts=[dict(tag='Mo',key=key,date=f'{TAG}T{zeit}:00',media=URL.format(f'G147-{key}-ohneBox'),**build(key)) for zeit,key in SO]
for p in posts:
    p['text']=schutz.beitrag(p['text']); p['fc']=schutz.kommentar(tausch.einsetzen(p['fc']))

BK='HaehnchenNudelauflauf'
BUNDLE="📖 36 herzhafte Klassiker wie Moussaka, Käsespätzle und Gulasch findest du in meinem Buch „Wohlfühlküche in leicht“.\n👉 Alle 3 Rezeptbücher im Bundle: https://fitmitkev.de/rezeptbuecher?v=2\n👉 Mein neuer 30-Tage-Plan „Satt durch den Januar“: https://fitmitkev.de/plan/\nBeides einmalig, kein Abo, sofort als PDF."
OB=posts; GR=frage_test.anwenden(OB,TAG); frage_test.pruefen(OB,TAG)
VERBOTEN=('esn','abnehm','höflich','melly','miracel','youtube','ohne zucker','zugesetzter zucker','zuckerfrei','kein zucker','gta','xylit','glasform','im glas','konditor','kommentiere','weihnachtsmarkt','advent','weihnacht','plätzchen','silvester')
for p in posts:
    assert '0' not in re.sub(r'https?://\S+|#\w+|30-Tage-Plan|ist Tag 20 in','',p['text']+p['fc']), p['key']
    assert schutz.NAME in p['fc'] and schutz.SPEICHERN in p['fc'], p['key']
    low=(p['text']+p['fc']).lower()
    for w in VERBOTEN: assert w not in low,(p['key'],w)
    assert not re.search(r'\bUSA\b|[Aa]merika(?!ner)', p['text']+p['fc']), (p['key'],'USA im Text')
    for m in re.finditer(r'wie früher|wie bei oma|wie sie früher',low): assert 'in leicht' in low[m.start():m.start()+120], (p['key'],'wie früher ohne „in leicht“')
    assert ('http' not in low and '📖' not in low), p['key']
    assert 'Eiweiß' not in p['text'], (p['key'],'Eiweiß-Zahl im Beitragstext')
    assert 'Rezept im 1. Kommentar' in p['text'] and p['kcal']<=500, p['key']
    assert 4<=len(p['text'].split('\n')[-1].split())<=5, p['key']
    assert p['text'].count('\n\n')==(3 if GR.get(p['key'],'ohne')=='mit' else 2), p['key']      # Frage-Test: Hälfte ohne Frage im Beitragstext
for p in posts:
    if p['key']==BK: p['fc']+='\n\n'+BUNDLE
posts.sort(key=lambda p:p['date'])
assert len(posts)==22 and len({p['date'] for p in posts})==22 and not any(p['date'][11:16] in ('06:00','14:00','12:15','16:50','18:05','07:00','19:00') for p in posts)
json.dump(posts,open(f"{D}/out/g147_posts.json","w"),ensure_ascii=False,indent=1)
with open(f"{D}/out/Texte-Mo.txt","w") as fh:
    for p in posts: fh.write(f"===== Mo 4.1. {p['date'][11:16]} · {p['alt']}\n\nBEITRAG:\n{p['text']}\n\n1. KOMMENTAR:\n{p['fc']}\n\n\n")
for p in posts: print(p['date'][11:16], p['key'], p['kcal'], GR.get(p['key'],'–'), p['media'].split('/')[-1])
