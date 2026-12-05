# -*- coding: utf-8 -*-
# Druckt für die Pins n=von..bis (tools/pinterest/pins2.json) Termin und info-JSON für createScheduledPost.
# Das Datum im Plan gilt + TAGE Tage (seit 2.12.2026: 1). Aufruf: python3 tools/einplanen/zeigpin.py <von> <bis> [tage]
import json, sys, os, datetime
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
von, bis = int(sys.argv[1]), int(sys.argv[2]); tage = int(sys.argv[3]) if len(sys.argv) > 3 else 1
for p in json.load(open(f"{R}/tools/pinterest/pins2.json")):
    if not von <= p['n'] <= bis: continue
    assert os.path.exists(f"{R}/pins/{p['file']}"), p['file']
    d = (datetime.datetime.fromisoformat(p['date']) + datetime.timedelta(days=tage)).strftime('%Y-%m-%dT%H:%M:%S')
    info = {"autoPublish": True, "draft": False, "firstCommentText": "", "hasNotReadNotes": False,
            "media": ["https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/pins/" + p['file']], "mediaAltText": [p['name']],
            "providers": [{"network": "pinterest"}], "publicationDate": {"dateTime": d, "timezone": "Europe/Berlin"}, "shortener": False,
            "smartLinkData": {"ids": []}, "text": p['desc'],
            "pinterestData": {"boardId": p['boardId'], "pinTitle": p['title'], "pinLink": p['link'], "pinNewFormat": True, "isAiGenerated": True}}
    print(f"== n {p['n']} | date {d}+01:00\n{json.dumps(info, ensure_ascii=False)}")
