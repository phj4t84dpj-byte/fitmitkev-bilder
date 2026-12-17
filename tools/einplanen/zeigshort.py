# Druckt die Metricool-Daten (info) für einen YouTube-Short aus einer Reel-JSON und hängt ihn an tools/ytshorts/shorts_posts.json an.
# Aufruf: python3 zeigshort.py <reel.json> <YYYY-MM-DDTHH:MM:SS> <video_url> <tag1,tag2,...>
import json, sys
pfad, datum, video, tags = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4].split(',')
d = json.load(open(pfad))
assert len(d['yt_titel']) <= 100 and d['yt_titel'].endswith('#shorts'), d['yt_titel']
for w in ('ohne zucker', 'zuckerfrei', 'xylit'):
    assert w not in (d['yt'] + d['yt_titel']).lower(), w
info = {"autoPublish": True, "descendants": [], "draft": False, "firstCommentText": "", "hasNotReadNotes": False, "media": [video], "mediaAltText": [],
        "providers": [{"network": "youtube"}], "publicationDate": {"dateTime": datum, "timezone": "Europe/Berlin"}, "shortener": False,
        "smartLinkData": {"ids": []}, "text": d['yt'],
        "youtubeData": {"title": d['yt_titel'], "type": "short", "privacy": "public", "madeForKids": False, "isAiGeneratedContent": True,
                        "category": "HOWTO_STYLE", "tags": ["rezept", "kalorienarm"] + tags}}   # ohne „abnehmen“ (Kevs Regel; seit den Shorts vom 17.12. so eingeplant)
P = '/home/claude/fitmitkev-bilder/tools/ytshorts/shorts_posts.json'
L = [x for x in json.load(open(P)) if x['key'] != d['key']]
L.append({"key": d['key'], "date": datum, "info": info}); json.dump(L, open(P, 'w'), ensure_ascii=False, indent=1)
print(f"### SHORT {d['key']} date={datum}+01:00 (Titel {len(d['yt_titel'])} Zeichen, Text {len(d['yt'])} Zeichen)"); print(json.dumps(info, ensure_ascii=False))
