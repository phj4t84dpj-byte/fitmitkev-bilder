# /// script
# dependencies = ["huggingface_hub>=0.30", "requests", "imageio-ffmpeg", "pillow", "numpy"]
# ///
# Kev So 27.12.2026, 21:36: „Statt „Link“ einfach schreiben: Plan im 1. Kommentar“.
# Tauscht in einem fertigen Promo-Reel (Schluss aus promo_fb_ende.py) nur den Knopf, Bild und Ton bleiben sonst gleich.
# env FERTIG = Reel im Datensatz · RAW · ZIEL
import os, re, subprocess, io, struct, requests, numpy as np, imageio_ffmpeg
from PIL import Image, ImageDraw
FF = imageio_ffmpeg.get_ffmpeg_exe(); REPO = "kevrsztorm/fitmitkev-bilder"; HF = f"https://huggingface.co/datasets/{REPO}/resolve/main/"
W, H, F = 1080, 1920, 24; ZIEL = os.environ["ZIEL"]; NAME = os.path.basename(os.environ["FERTIG"])[:-4]
r = requests.get(HF + os.environ["FERTIG"], timeout=300); r.raise_for_status(); open("alt.mp4", "wb").write(r.content)
kn = Image.open(io.BytesIO(requests.get(f"{os.environ['RAW']}/buchkarten/promo/knopf_plan.png", timeout=60).content)).convert("RGBA")
a = np.array(kn); y, x = np.where((a[..., 3] == 255) & (a[..., 0] > 170)); m = Image.new("L", (kn.width * 4, kn.height * 4)); x0, y0, x1, y1 = x.min(), y.min(), x.max() + 1, y.max() + 1
ImageDraw.Draw(m).rounded_rectangle((x0 * 4, y0 * 4, x1 * 4 - 1, y1 * 4 - 1), (y1 - y0) * 2, fill=255); m = m.resize(kn.size, Image.LANCZOS); kn.putalpha(m)   # nur die Pille, der Schatten ist schon im Video
def bilder():
    p = subprocess.Popen([FF, "-loglevel", "error", "-i", "alt.mp4", "-vf", "scale=in_color_matrix=bt709", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while len(z := p.stdout.read(W * H * 3)) == W * H * 3: yield z
ROT = np.array(kn)[y0 + 12, kn.width // 2, :3].astype(int)
def rot(z): q = np.frombuffer(z, np.uint8).reshape(H, W, 3)[1440:1448, 420:660].astype(int); return (abs(q - ROT).sum(-1) < 60).mean()
R = [rot(z) for z in bilder()]; N = len(R); voll = next(i for i in range(N) if R[i] > .9 and min(R[i:]) > .9); print("Bilder", N, "Knopf voll ab", voll, [round(v, 2) for v in R[voll - 5:voll + 3]])
START = voll - int(os.environ.get("VOR", "2")); print("START", START, round(START / F, 3), "s")
w = subprocess.Popen([FF, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(F), "-i", "-", "-i", "alt.mp4", "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-maxrate", "16M", "-bufsize", "24M", "-c:a", "copy", "-movflags", "+faststart", "out.mp4"], stdin=subprocess.PIPE)
TH = []
for i, z in enumerate(bilder()):
    n = i - START
    if n >= 0:
        c = Image.frombytes("RGB", (W, H), z); vor = c.copy() if n in (0, 1, 2, 3, 4, 12, 20, 25, 30, 40) else None
        s = .82 * [.6, .85, 1.06, 1.03, 1.0][min(n, 4)] * (1 + .028 * max(0, np.sin((n - 14) / F * 2 * np.pi * 1.1)) if n > 14 else 1); al = min(1, (n + 1) / 3)
        im = kn.resize((round(kn.width * s), round(kn.height * s)), Image.LANCZOS)
        if al < 1: im.putalpha(im.getchannel("A").point(lambda v: int(v * al)))
        c.paste(im, (round(540 - im.width / 2), round(1490 - im.height / 2)), im); z = c.tobytes()
        if vor: TH += [vor.crop((60, 1360, 1020, 1620)), c.crop((60, 1360, 1020, 1620))]
    w.stdin.write(z)
w.stdin.close(); assert w.wait() == 0
X = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/">'
     '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType></rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode()
open("out.mp4", "ab").write(struct.pack(">I", 24 + len(X)) + b"uuid" + bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC") + X)
for q in ("alt.mp4", "out.mp4"):
    e = subprocess.run([FF, "-i", q, "-f", "null", "-"], capture_output=True, text=True).stderr; print(q, " | ".join(x.strip()[:110] for x in e.splitlines() if re.search("Duration|Stream.*(Video|Audio)|frame=", x))[:600])
s = Image.new("RGB", (4 * 970, -(-len(TH) // 4) * 270 + 1000), "white")
for j, im in enumerate(TH): s.paste(im, (j % 4 * 970, j // 4 * 270))
subprocess.run([FF, "-y", "-loglevel", "error", "-ss", str((N - 12) / F), "-i", "out.mp4", "-frames:v", "1", "e.png"]); subprocess.run([FF, "-y", "-loglevel", "error", "-ss", "1", "-i", "out.mp4", "-frames:v", "1", "e1.png"]); subprocess.run([FF, "-y", "-loglevel", "error", "-ss", "1", "-i", "alt.mp4", "-frames:v", "1", "e2.png"])
for j, k in enumerate(("e.png", "e1.png", "e2.png")): s.paste(Image.open(k).convert("RGB").resize((557, 990), Image.LANCZOS), (j * 580, s.height - 995))
s.save("g.jpg", quality=88)
from huggingface_hub import HfApi
api = HfApi(token=os.environ["HF_TOKEN"])
for x, y in (("out.mp4", f"{NAME}.mp4"), ("g.jpg", f"{NAME}_knopf.jpg")): api.upload_file(path_or_fileobj=x, path_in_repo=f"{ZIEL}/{y}", repo_id=REPO, repo_type="dataset"); print("OK", f"{ZIEL}/{y}", flush=True)
