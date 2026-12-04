# Merkt eingeplante Beiträge: [HINWEIS='Kev 4.12. 13:59 …'] python3 merke.py <serie> <Key> <id> <uuid> [<Key> <id> <uuid> …]
# Schreibt tools/<serie>/metricool_ids.json und sagt, welche Keys aus tools/<serie>/<serie>_posts.json noch fehlen.
import json, os, sys, time
serie = sys.argv[1]; f = f'/home/claude/fitmitkev-bilder/tools/{serie}/metricool_ids.json'
P = {p['key']: p for p in json.load(open(f'/home/claude/fitmitkev-bilder/tools/{serie}/{serie}_posts.json'))}
d = json.load(open(f)) if os.path.exists(f) else {"blog": "7765790", "hinweis": os.environ.get("HINWEIS", "eingeplant ab " + time.strftime("%d.%m.%Y %H:%M")), "posts": {}}
a = sys.argv[2:]
for i in range(0, len(a), 3):
    k, pid, uuid = a[i], int(a[i+1]), a[i+2]; assert k in P, k
    d["posts"][k] = {"id": pid, "uuid": uuid, "zeit": P[k]["date"][:16]}
json.dump(d, open(f, 'w'), ensure_ascii=False, indent=1)
fehlen = [k for k in P if k not in d["posts"]]
print(serie, len(d["posts"]), 'von', len(P), 'gemerkt; fehlen:', fehlen)
