# Druckt die Metricool-Daten (info) für ein Reel: Facebook-REEL und Instagram-REEL.
# Aufruf: python3 zeigreel.py <reel.json|reels07.json:Key> <YYYY-MM-DDTHH:MM:SS> [fb_url ig_url]
import json, sys
quelle, datum = sys.argv[1], sys.argv[2]
if ':' in quelle and quelle.split(':')[0].endswith('.json'):
    pfad, key = quelle.split(':'); d = [r for r in json.load(open(pfad)) if r.get('key') == key][0]
else:
    d = json.load(open(quelle))
fb = sys.argv[3] if len(sys.argv) > 3 else d['fb_video']; ig = sys.argv[4] if len(sys.argv) > 4 else d['ig_video']
igtext = d['ig'] if d.get('tags_ig', '') in d['ig'] else d['ig'] + "\n\n" + d['tags_ig']
basis = lambda: {"autoPublish": True, "draft": False, "hasNotReadNotes": False, "mediaAltText": [d['titel']],
                 "publicationDate": {"dateTime": datum, "timezone": "Europe/Berlin"}, "shortener": False, "smartLinkData": {"ids": []}}
f = basis(); f.update({"firstCommentText": d['fc'], "media": [fb], "providers": [{"network": "facebook"}], "text": d['text'],
                       "facebookData": {"type": "REEL", "title": d['titel']}})
i = basis(); i.update({"firstCommentText": "", "media": [ig], "providers": [{"network": "instagram"}], "text": igtext,
                       "instagramData": {"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True}})
print(f"### {d['key']} FACEBOOK date={datum}+01:00"); print(json.dumps(f, ensure_ascii=False))
print(f"### {d['key']} INSTAGRAM date={datum}+01:00"); print(json.dumps(i, ensure_ascii=False))
