# /// script
# dependencies = ["requests", "imageio-ffmpeg", "numpy"]
# ///
# Prüft, ob Metricool beim Einplanen wirklich die aktuelle Fassung eines Videos kopiert hat (Metricool legt jedes Video sofort auf den eigenen Server; ein später geändertes Video läuft sonst in der alten Fassung).
# env PAARE = JSON [["Name", Metricool-Link, Hugging-Face-Link], …] · Ausgabe: gleich (Prüfsumme) oder Unterschied der Bilder (Länge, mittlere Abweichung)
import os, json, hashlib, re, subprocess, time, requests, numpy as np, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
def hole(u, p):
    for v in range(5):
        r = requests.get(u, timeout=300)
        if r.ok: open(p, "wb").write(r.content); return hashlib.sha256(r.content).hexdigest(), len(r.content)
        time.sleep(6 * (v + 1))
    return f"FEHLER {r.status_code}", 0
def bilder(p):
    x = subprocess.run([FF, "-loglevel", "error", "-i", p, "-vf", "fps=4,scale=90:160,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(x, np.uint8).reshape(-1, 160, 90).astype(np.int16)
gut = 0; alle = json.loads(os.environ["PAARE"])
for n, a, b in alle:
    (ha, la), (hb, lb) = hole(a, "a.mp4"), hole(b, "b.mp4")
    if ha == hb: gut += 1; print("GLEICH", n, la, "Bytes", flush=True); continue
    if not la or not lb: print("NICHT GELADEN", n, ha, hb, flush=True); continue
    A, B = bilder("a.mp4"), bilder("b.mp4"); k = min(len(A), len(B)); d = float(np.abs(A[:k] - B[:k]).mean()) if k else 99.0; ok = abs(len(A) - len(B)) <= 1 and d < 3; gut += ok
    print("GLEICHE BILDER" if ok else "ANDERS", n, la, lb, "Bytes, Bilder", len(A), len(B), f"Abweichung {d:.2f}", flush=True)
print(gut, "von", len(alle), "in Ordnung")
