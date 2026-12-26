# -*- coding: utf-8 -*-
# Buch-Reel K2 am Mi 30.12.2026, 16:50 (Facebook + Instagram): „Burger mit Käsefüllung“
#   wortgleich aus „Satt durch den Januar“ (Tag 13, Seiten 145–147: 410 kcal und 40 g Eiweiß je Portion, im Buch 410 statt 900 kcal, 2 Portionen).
#   Von Kev am 23./24.12. bejaht: Burger als Reel um 16:50 statt als Bild, das Buch nur in den letzten 5 Sekunden.
# Regeln für Buch-Beiträge (Launch-Plan, Abschnitt 8): Zahlen nur aus dem Buch · „statt“ nur im Bild (Frage oben im Video), nicht im Text ·
#   keine Eiweiß-Zahl im Beitragstext · Link nur im 1. Kommentar, auf Instagram „Link im Profil“ · keine Preise · nie „abnehm“, kein Kilo-Versprechen,
#   kein „verboten/sündigen/durchhalten/brav“, kein „wie bei Oma“, kein „ohne Zucker“ · keine Aufforderung zum Kommentieren, eine echte Frage am Ende.
#   Buch-Zeile wie bei K1 (tools/g138/plan138.py): am Ende des 1. Kommentars, der Name des Plans mit echten Nullen, deshalb erst nach schutz.kommentar angehängt.
# Drittes der vier längeren Reels (28.12.–3.1.): zwei Muse-Rohvideos (KaeseBurger + KaeseBurgerB = Verlängerung), Schnitt in plan3012r.py.
import sys, json, re
T='/home/claude/fitmitkev-bilder/tools/'
sys.path[:0]=[T+'einplanen']
import schutz, tausch
LINK_PLAN='https://fitmitkev.de/plan/'
KEY='KaeseBurger'; TITEL='Burger mit Käsefüllung'; K,P=410,40; TAG_IM_PLAN=13; SEITE=145
EINSTIEG='Juicy Lucy: Der Käse steckt im Patty und läuft beim Reinbeißen heraus. Mit Tomate, Gurke und Skyr-Senf-Soße.'
ZUTATEN=['250 g Rinderhack (5 % Fett)','2 Scheiben Cheddar light (ca. 40 g)','2 Burgerbrötchen','2 Blätter Eisbergsalat','1 kleine Tomate','1 Gewürzgurke',
         '1½ TL Senf','30 g Skyr','½ TL Paprikapulver, Salz, Pfeffer']
SCHRITTE=['Hack mit Paprikapulver, Salz und Pfeffer verkneten und zu 4 gleich großen, flachen Patties formen.',
          'Je 1 gefaltete Käsescheibe auf 2 Patties legen, die anderen 2 daraufsetzen und die Ränder sehr gut zusammendrücken.',
          'In einer heißen Pfanne pro Seite 4–5 Minuten braten. Nicht flach drücken.',
          'Skyr mit Senf und einer Prise Salz verrühren. Brötchen kurz anrösten und mit Soße, Salat, Tomate, Gurke und Patty belegen.']
TIPP='Drück die Ränder rundherum fest zusammen, sonst läuft der Käse in die Pfanne. Lass den Burger vor dem Reinbeißen 2 Minuten ruhen: Der Käse ist sehr heiß.'
HOOK='Burger mit Käsefüllung: Der Käse steckt im Patty 🍔'
FRAGE='Käse im Patty oder obendrauf: Was mögt ihr lieber?'
TAGS='#burger #käse #abendessen #fitmitkev'
OBEN=['Käse im Burger-Patty?','410 statt 900 kcal!']          # Frage oben im Video: nur hier steht „statt“
SPRECHER=('Burger mit Käsefüllung. Der Käse steckt im Patty: zwischen zwei dünne Scheiben Hack legen, Ränder fest andrücken. '
          'Von beiden Seiten braten, Brötchen kurz anrösten. Mit Senfsoße, Salat, Tomate und Gurke belegen. '
          f'Ein Burger hat nur {K} Kalorien. Das Rezept ist Tag {TAG_IM_PLAN} aus meinem 30-Tage-Plan.')
WOERTER=(40,48)
ZEILE_FB=f"\n\n📖 Dieses Rezept ist Tag {TAG_IM_PLAN} in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den ganzen Plan findest du hier: {LINK_PLAN}"
ZEILE_IG=f"\n\n📖 Dieses Rezept ist Tag {TAG_IM_PLAN} in meinem 30-Tage-Plan ‚Satt durch den Januar‘. Den Link findest du im Profil."

zut="\n".join(f"• {z}" for z in ZUTATEN); steps="\n".join(f"{j+1}. {x}" for j,x in enumerate(SCHRITTE))
kern=(f"{EINSTIEG}\n\nZutaten (2 Portionen):\n{zut}\n\nSo geht's:\n{steps}\n\nMein Tipp: {TIPP}\n\nNährwerte pro Portion: ca. {K} kcal | {P} g Eiweiß")
kopf=f"{HOOK} {K} kcal pro Burger."
# Tauschen-Zeile: nur der Tausch, der auch im Buch steht (Skyr → Magerquark), deshalb hoechstens=1 (sonst käme „Geflügelhack“ dazu).
fc=schutz.kommentar(tausch.einsetzen(f"{TITEL}\n\n{kern}\n\nSchmeckt nach Sünde, zählt wie Salat 😉\nBleib satt! 💪\n\n{FRAGE}",hoechstens=1))+ZEILE_FB
assert 'Statt Skyr geht Magerquark (gleiche Menge).' in fc and 'Geflügelhack' not in fc
ig=schutz.beitrag(f"{kopf}\n")+schutz.kommentar(f"\n{kern}\n\nBleib satt! 💪\n\n{FRAGE}")+ZEILE_IG+f"\n\n{TAGS}"
fbtext=schutz.beitrag(f"{kopf}\n\n{FRAGE}\n\nRezept im 1. Kommentar ⤵️\n\n{TAGS}")

# Prüfungen
sp=SPRECHER; n=len(sp.split())
assert '!' not in sp and WOERTER[0]<=n<=WOERTER[1], n
assert 'skyr' not in sp.lower() and 'erythrit' not in sp.lower()
for t,name in ((fc.replace(ZEILE_FB,''),'fc'),(ig.replace(ZEILE_IG,''),'ig'),(fbtext,'fbtext')):
    assert '0' not in re.sub(r'https?://\S+|#\w+','',t), name          # Schutz: 0 → O (außer in der Buch-Zeile)
assert '30-Tage-Plan' in fc and '30-Tage-Plan' in ig and LINK_PLAN in fc and 'http' not in ig and 'http' not in fbtext
low=(ig+fc+fbtext+sp).lower()
for w in ('abnehm','ohne zucker','zuckerfrei','xylit','esn','kommentiere','konditor','im glas','wie früher','wie bei oma','höflich','gta','weihnacht','advent',
          '€','euro','kilo','verboten','sündigen','durchhalten','brav','in 30 tagen','statt 9'): assert w not in low, w
assert not re.search(r'\busa\b',low)
assert 'eiweiß' not in fbtext.lower() and 'statt' not in fbtext.lower() and 'statt' not in kopf.lower()
assert len(fbtext)<200, len(fbtext); assert len(ig)<=2200, len(ig)
assert all(len(z)<=24 for z in OBEN) and len(SCHRITTE)==4 and len(TAGS.split())==4 and '#abnehm' not in TAGS
out={KEY:dict(titel=TITEL,kcal=K,eiweiss=P,sprecher=sp,ig=ig,fc=fc,fbtext=fbtext,vs=900,portion='pro Burger',hook=HOOK,frage=FRAGE,igtags=TAGS,oben=OBEN,
              buch=dict(tag=TAG_IM_PLAN,seite=SEITE,link=LINK_PLAN))}
if __name__=='__main__':
    json.dump(out,open(T+'testreels/tr3012r_texte.json','w'),ensure_ascii=False,indent=1)
    print(KEY,K,P,'| FB-Text',len(fbtext),'| IG',len(ig),'|',n,'Wörter |',sp)
    print('---- FB-Beitrag:\n'+fbtext+'\n---- 1. Kommentar:\n'+fc+'\n---- Instagram:\n'+ig)
