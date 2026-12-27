# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "numpy", "opencv-python-headless"]
# ///
# Kevs Schriftzug auf den Airfryer legen (Kev So 27.12.2026, 18:41: „Ich möchte auf JEDEM Airfryer Rezept oben in der Mitte vom Airfryer diesen Schriftzug sehen … Das ist quasi mein wasserzeichen“).
# Der Schriftzug klebt auf dem Glasfeld des Geräts: Das Feld wird Bild für Bild verfolgt (Merkmale vor und zurück, Ecken zwischen Anfang und Ende gemittelt), der Schriftzug wird mit Perspektive, Licht und Unschärfe eingerechnet.
# Kev 18:48: „nur auf dem Airfryer genau an der Stelle und nur wenn er zusehen ist , es soll sehr natürlich rüber kommen wie ein Markenlogo auf einem airfryer“ → „klein“ (Szenen ohne Gerät) bleibt aus.
# env LOGO = Umrisse als base64 (Kevs Datei liegt nicht im Repo) oder LOGO_HF = "besitzer/privater-datensatz:pfad" (Datei mit demselben Text)
# env JOBS = JSON [{"video": Link, "ziel": "airfryer/roh/R001_A_logo.mp4", "feld": [{"von": 0.0, "bis": 2.9, "start": [[x,y] × 4], "ende": [[x,y] × 4]}], "klein": [[3.0, 8.2], …], "breite": 0.88}]
#   start/ende = Ecken des Glasfelds (links oben, rechts oben, rechts unten, links unten) im ersten und letzten Bild des Abschnitts, auf ±6 px genau; das Programm rückt sie an die Kanten.
# Ergebnis: Video mit Originalton und <ziel>_logo_check.jpg
import os, io, re, json, zlib, base64, struct, subprocess, requests, numpy as np, cv2
def logo(b64, breite, rand=1.0):
    """→ RGBA (float, vormultipliziert nein) in der Breite „breite“ × 4"""
    r = zlib.decompress(base64.b64decode(b64)); w, h, F = struct.unpack("<HHB", r[:5]); p = 5; S = 4; f = breite * S / (w * F); H = int(h * F * f) + 1; W = breite * S; lagen = []
    for _ in range(2):
        n, = struct.unpack("<H", r[p:p + 2]); p += 2; T = []
        for _ in range(n):
            k, = struct.unpack("<H", r[p:p + 2]); p += 2; q = np.frombuffer(r[p:p + 4 * k], "<i2").reshape(-1, 2).cumsum(axis=0); p += 4 * k; T.append(np.round(q * f * 16).astype(np.int32))
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, T, 255, cv2.LINE_AA, 4); lagen.append(m)
    k = max(3, int(W * 0.0125 * rand)) | 1; dick = cv2.GaussianBlur(cv2.dilate(lagen[0], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * k + 1, 2 * k + 1))), (0, 0), 1.5)
    b, w2, d = [x.astype(np.float32) / 255 for x in (*lagen, dick)]; A = np.maximum(np.maximum(d, b), w2); C = b[..., None] * np.array([241, 178, 99.0]) + w2[..., None] * 255.0      # BGR
    return np.dstack([C, A * 255]).clip(0, 255).astype(np.float32)
def grau(f): return cv2.createCLAHE(3.0, (8, 8)).apply(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY))
def kante(g, E):
    """Wie gut liegen die vier Seiten auf einer Kante? (mittlere Helligkeitsänderung quer zur Seite, runde Ecken ausgelassen)"""
    s = 0.0
    for i in range(4):
        a, b = E[i], E[(i + 1) % 4]; t = np.linspace(0.16, 0.84, 40)[:, None]; p = a + (b - a) * t; n = np.array([-(b - a)[1], (b - a)[0]]) / (np.linalg.norm(b - a) + 1e-6)
        v = [cv2.remap(g, (p[:, 0] + n[0] * o).astype(np.float32)[None], (p[:, 1] + n[1] * o).astype(np.float32)[None], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)[0].astype(float) for o in (-2.5, 0, 2.5)]
        s += np.abs(v[1] - (v[0] + v[2]) / 2).mean() + 0.5 * np.abs(v[0] - v[2]).mean()
    return s / 4
def ruecken(g, E, weit=6):
    """Ecken an die Kanten des Glasfelds rücken (kleine Schritte, jede Seite für sich)."""
    E = np.array(E, float); g = cv2.GaussianBlur(g, (0, 0), 0.8)
    for schritt in (3, 1.5, 0.75):
        for _ in range(int(weit / schritt) + 2):
            best = kante(g, E); neu = None
            for i in range(4):                       # eine Seite parallel verschieben
                a, b = i, (i + 1) % 4; n = np.array([-(E[b] - E[a])[1], (E[b] - E[a])[0]]); n /= np.linalg.norm(n) + 1e-6
                for v in (-schritt, schritt):
                    F = E.copy(); F[a] += n * v; F[b] += n * v; k = kante(g, F)
                    if k > best + 0.02: best, neu = k, F
            if neu is None: break
            E = neu
    return E
def verfolgen(B, start, ende):
    """Ecken je Bild: von vorn und von hinten verfolgen, dann überblenden."""
    def lauf(bilder, E):
        aus = [E]; g0 = bilder[0]
        for g1 in bilder[1:]:
            x0, y0 = aus[-1].min(axis=0) - 40; x1, y1 = aus[-1].max(axis=0) + 40; m = np.zeros_like(g0); m[max(0, int(y0) - 70):max(0, int(y1) - 15), max(0, int(x0) - 60):max(0, int(x1) + 60)] = 255; mi = aus[-1].mean(axis=0); cv2.fillPoly(m, [(mi + (aus[-1] - mi) * 0.94).astype(np.int32)], 0); M = None      # Spiegelungen im Glas und den Korb darunter nicht mitverfolgen
            p = cv2.goodFeaturesToTrack(g0, 260, 0.004, 5, mask=m) if m.any() else None
            if p is not None and len(p) >= 12:
                q, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p, None, winSize=(25, 25), maxLevel=3); z, sz, _ = cv2.calcOpticalFlowPyrLK(g1, g0, q, None, winSize=(25, 25), maxLevel=3)
                gut = (st[:, 0] == 1) & (sz[:, 0] == 1) & (np.linalg.norm((p - z)[:, 0], axis=1) < 0.7)
                if gut.sum() >= 10: M, _ = cv2.estimateAffinePartial2D(p[gut], q[gut], method=cv2.RANSAC, ransacReprojThreshold=1.2)
            aus.append(aus[-1] if M is None else aus[-1] @ M[:, :2].T + M[:, 2]); g0 = g1
        return np.array(aus)
    G = [grau(f) for f in B]; s = ruecken(G[0], start); e = ruecken(G[-1], ende); v = lauf(G, s); h = lauf(G[::-1], e)[::-1]; n = len(B); t = np.linspace(0, 1, n)[:, None, None]
    E = v * (1 - t) + h * t; print("   Ecken gerückt: Start", np.abs(s - np.array(start)).max().round(1), "Ende", np.abs(e - np.array(ende)).max().round(1), "· Abweichung vor/zurück am Ende", np.abs(v[-1] - e).max().round(1), "am Anfang", np.abs(h[0] - s).max().round(1), flush=True)
    E = np.array([ruecken(g, q, 2) for g, q in zip(G, E)]) if n > 2 else E
    k = 7; P = np.pad(E, ((k // 2, k // 2), (0, 0), (0, 0)), mode="edge"); return np.array([P[i:i + k].mean(axis=0) for i in range(n)])      # leicht glätten
def einrechnen(f, L, E, breite=0.88, deck=0.97, S=2):
    """L auf das Feld E legen (Mitte des Felds, „breite“ als Anteil der Feldbreite)."""
    h, w = f.shape[:2]; lh, lw = L.shape[:2]; fw = (np.linalg.norm(E[1] - E[0]) + np.linalg.norm(E[2] - E[3])) / 2; fh = (np.linalg.norm(E[3] - E[0]) + np.linalg.norm(E[2] - E[1])) / 2
    bh = breite * fw * lh / lw / fh; u0, u1, v0, v1 = 0.5 - breite / 2, 0.5 + breite / 2, 0.5 - bh / 2, 0.5 + bh / 2
    H = cv2.getPerspectiveTransform(np.float32([[0, 0], [1, 0], [1, 1], [0, 1]]), np.float32(E * S)); A = np.array([[(u1 - u0) / lw, 0, u0], [0, (v1 - v0) / lh, v0], [0, 0, 1]]); P = L.copy(); P[..., :3] *= P[..., 3:] / 255
    g = cv2.warpPerspective(P, H @ A, (w * S, h * S), flags=cv2.INTER_AREA); g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 0.9), (w, h), interpolation=cv2.INTER_AREA); a = g[..., 3:] / 255 * deck; f = f.astype(np.float32)
    hell = cv2.GaussianBlur(f, (0, 0), 5).mean(axis=2, keepdims=True) / 255
    return (f * (1 - a) + g[..., :3] * deck * (0.90 + 0.5 * hell) + f * a * 0.30).clip(0, 255).astype(np.uint8)          # 0.30: Spiegelungen und Dampf bleiben auf dem Schriftzug sichtbar
def klein(f, L, breite=0.36, oben=0.045, deck=0.85):
    h, w = f.shape[:2]; b = int(w * breite); k = cv2.resize(L, (b, round(L.shape[0] * b / L.shape[1])), interpolation=cv2.INTER_AREA); x, y = (w - b) // 2, int(h * oben); a = k[..., 3:] / 255 * deck; r = f[y:y + k.shape[0], x:x + b].astype(np.float32)
    f = f.copy(); f[y:y + k.shape[0], x:x + b] = (r * (1 - a) + k[..., :3] * a).clip(0, 255); return f
if __name__ == "__main__":
    import imageio_ffmpeg
    from huggingface_hub import HfApi, hf_hub_download
    FF = imageio_ffmpeg.get_ffmpeg_exe(); TOK = os.environ.get("HF_TOKEN"); api = HfApi(token=TOK); txt = os.environ.get("LOGO")
    if not txt: rp, pf = os.environ["LOGO_HF"].split(":", 1); txt = open(hf_hub_download(rp, pf, repo_type="dataset", token=TOK)).read().strip()
    L = logo(txt, 420)
    for j in json.loads(os.environ["JOBS"]):
        open("v.mp4", "wb").write(requests.get(j["video"], timeout=300).content); c = cv2.VideoCapture("v.mp4"); fps = c.get(cv2.CAP_PROP_FPS); W, H = int(c.get(3)), int(c.get(4)); B = []
        while True:
            ok, f = c.read()
            if not ok: break
            B.append(f)
        print("=====", j["ziel"], len(B), "Bilder", fps, (W, H), flush=True); merk = []
        for s in j.get("feld", []):
            a, b = round(s["von"] * fps), min(len(B), round(s["bis"] * fps)); E = verfolgen(B[a:b], s["start"], s["ende"])
            for i in range(a, b): B[i] = einrechnen(B[i], L, E[i - a], float(j.get("breite", 0.88)))
            merk += [a, (a + b) // 2, b - 1]
        for a, b in j.get("klein", []):
            for i in range(round(a * fps), min(len(B), round(b * fps))): B[i] = klein(B[i], L)
            merk.append((round(a * fps) + min(len(B), round(b * fps))) // 2)
        p = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", f"{fps}", "-i", "-", "-i", "v.mp4", "-map", "0:v", "-map", "1:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "10", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", "a.mp4"], stdin=subprocess.PIPE)
        for f in B: p.stdin.write(f.tobytes())
        p.stdin.close(); p.wait(); api.upload_file(path_or_fileobj="a.mp4", path_in_repo=j["ziel"], repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset")
        S = np.hstack([cv2.resize(B[i], (360, 640), interpolation=cv2.INTER_AREA) for i in merk[:7]]); ok, b = cv2.imencode(".jpg", S, [1, 90]); api.upload_file(path_or_fileobj=b.tobytes(), path_in_repo=j["ziel"].replace(".mp4", "_check.jpg"), repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); print("OK", j["ziel"], flush=True)
