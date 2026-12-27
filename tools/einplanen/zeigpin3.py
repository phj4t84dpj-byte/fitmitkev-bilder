# -*- coding: utf-8 -*-
# Druckt Termin und info-JSON für createScheduledPost: Bild-Pins n=von..bis aus tools/pinterest/pins3.json bis pins5.json
# und Reel-Pins v=von..bis aus tools/pinterest/reelpins.json. Das Datum im Plan gilt unverändert.
# Aufruf: python3 tools/einplanen/zeigpin3.py n <von> <bis>   |   python3 tools/einplanen/zeigpin3.py v <von> <bis>
import json, sys, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
art, von, bis = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
PLAENE = ["pins3.json", "pins4.json", "pins5.json"] if art == "n" else ["reelpins.json"]      # Runde 3, 4 und 5 (Nummern laufen durch)
for p in [x for src in PLAENE for x in json.load(open(f"{R}/tools/pinterest/{src}"))]:
    if not von <= p['n'] <= bis or not p.get('date'): continue
    if art == "n":
        assert os.path.exists(f"{R}/pins/{p['file']}"), p['file']
        media = "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/pins/" + p['file']
    else:
        media = p['video']
    info = {"autoPublish": True, "draft": False, "firstCommentText": "", "hasNotReadNotes": False,
            "media": [media], "mediaAltText": [p['name']],
            "providers": [{"network": "pinterest"}], "publicationDate": {"dateTime": p['date'], "timezone": "Europe/Berlin"}, "shortener": False,
            "smartLinkData": {"ids": []}, "text": p['desc'],
            "pinterestData": {"boardId": p['boardId'], "pinTitle": p['title'], "pinLink": p['link'], "pinNewFormat": True, "isAiGenerated": True}}
    assert len(p['title']) <= 100 and len(p['desc']) <= 800, (p['n'], len(p['title']), len(p['desc']))
    print(f"== {art} {p['n']} | date {p['date']}+01:00\n{json.dumps(info, ensure_ascii=False)}")
