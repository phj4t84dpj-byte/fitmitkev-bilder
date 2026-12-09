# Umbau nach Metas 60-Tage-Analyse (Kev 9.12.2026, 07:14 „Ja“): Facebook-Beiträge bekommen
# (1) die Frage aus dem 1. Kommentar zusätzlich im Beitragstext direkt vor „Rezept im 1. Kommentar“ und
# (2) 4–5 Hashtags (#rezept, #kalorienarm, #backen bzw. #dessert/#einfacherezepte; nie #abnehmen), #fitmitkev bleibt am Ende.
# Aufruf: python3 meta_umbau.py <getScheduledPosts-data.json> <ausgabe.json>  → Liste {zeit,id,uuid,info,alt,neu}
import json, re, sys
HERZHAFT = ('reibekuchen', 'pizza', 'pide', 'airfryer', 'käsesterne', 'fingerfood', 'raclette', 'handbrot')
OHNE_OFEN = ('ohnebacken', 'bowl', 'nurfürdich')

def frage(fc):
    for absatz in reversed([a.strip() for a in (fc or '').split('\n\n')]):
        z = absatz.split('\n')[-1].strip()
        if z.endswith('?') and len(z) < 140 and 'http' not in z:
            return z
    return None

def tags(zeile, text):
    alt = zeile.split()
    if len(alt) >= 5:
        return zeile
    ohne = [t for t in alt if t != '#fitmitkev']
    low = ' '.join(alt).lower() + ' ' + text.lower()
    if any(h in low for h in HERZHAFT):
        pool = ['#rezept', '#kalorienarm', '#einfacherezepte']
    elif any(h in low for h in OHNE_OFEN):
        pool = ['#rezept', '#kalorienarm', '#dessert']
    else:
        pool = ['#rezept', '#backen', '#kalorienarm']
    for t in pool:
        if len(ohne) >= 4: break
        if t not in ohne: ohne.append(t)
    return ' '.join(ohne + ['#fitmitkev'])

def umbau(p):
    text = p['text']; fc = p.get('firstCommentText') or ''
    teile = text.rstrip().split('\n')
    if not teile[-1].startswith('#'):
        return None
    kopf = '\n'.join(teile[:-1]).rstrip(); hz = tags(teile[-1], text)
    f = frage(fc)
    if f and f not in kopf:
        m = re.search(r'\s*((Rezept|Link zum Video) im 1\. Kommentar ⤵️)\s*$', kopf)
        if m:
            kopf = kopf[:m.start()].rstrip() + '\n\n' + f + '\n\n' + m.group(1)
        else:
            kopf = kopf + '\n\n' + f
    neu = kopf + '\n\n' + hz
    if neu == text:
        return None
    info = dict(autoPublish=p.get('autoPublish', True), draft=p.get('draft', False), firstCommentText=fc,
                hasNotReadNotes=False, media=p['media'], mediaAltText=[a for a in (p.get('mediaAltText') or []) if a],
                providers=[{'network': x['network']} for x in p['providers']], publicationDate=p['publicationDate'],
                shortener=False, smartLinkData={'ids': []}, text=neu, facebookData=p.get('facebookData') or {'type': 'POST'})
    info['publicationDate'] = {'dateTime': p['publicationDate']['dateTime'], 'timezone': 'Europe/Berlin'}
    return dict(zeit=p['publicationDate']['dateTime'], id=p['id'], uuid=p['uuid'], info=info, alt=text, neu=neu)

if __name__ == '__main__':
    d = json.load(open(sys.argv[1]))
    out = [u for p in d if p['providers'][0]['network'] == 'facebook' for u in [umbau(p)] if u]
    out.sort(key=lambda u: u['zeit'])
    json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
    for u in out:
        print('==', u['zeit'][5:16], u['id']); print(u['neu'][-260:]); print()
