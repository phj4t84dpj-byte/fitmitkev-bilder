# Gibt für Beiträge n..m aus einer Posts-Datei Datum und info-JSON für createScheduledPost aus.
import json, sys
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
P = json.load(open(f))
for p in P[a-1:b]:
    info = {"autoPublish": True, "draft": False, "firstCommentText": p["fc"], "hasNotReadNotes": False, "media": [p["media"]],
            "mediaAltText": [p["alt"]], "providers": [{"network": "facebook"}],
            "publicationDate": {"dateTime": p["date"], "timezone": "Europe/Berlin"}, "shortener": False, "smartLinkData": {"ids": []},
            "text": p["text"], "facebookData": {"type": "POST"}}
    print(f"### n={p['n']} key={p['key']} date={p['date']}+01:00")
    print(json.dumps(info, ensure_ascii=False))
