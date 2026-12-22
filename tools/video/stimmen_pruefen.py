# /// script
# dependencies = ["speechbrain==1.0.3", "torch==2.5.1", "torchaudio==2.5.1", "requests", "imageio-ffmpeg", "huggingface_hub==0.25.2",
#                 "soundfile", "numpy<2.2", "num2words", "pillow", "faster-whisper==1.1.1"]
# [[tool.uv.index]]
# name = "pytorch-cpu"
# url = "https://download.pytorch.org/whl/cpu"
# explicit = true
# [tool.uv.sources]
# torch = { index = "pytorch-cpu" }
# torchaudio = { index = "pytorch-cpu" }
# ///
# Mehrere Stimm-Fassungen je Sprechertext auf einmal prüfen (Probe-Reels ab 22.12.2026, fünf Texte × 3 Fassungen am Tag):
#   1. Ähnlichkeit zu Kevs freigegebener Probe (wie stimme_vergleich.py, ECAPA; mindestens 0.85)
#   2. Länge der gesäuberten Stimme (gleiche Kette wie reel_ton.py) und Wortzeiten (MMS_FA wie reel_untertitel.py)
#   3. was Whisper large-v3 versteht (falsch gesprochene Wörter fallen so auf; „medium“ hörte am 22.12. fälschlich „Firmchen“)
# env JOBS = JSON [{"name": "...", "text": "Sprechertext", "links": ["url a", "url b", "url c"]}]   (Links nur über env, nie ins Repo)
# env REF = Referenz (Standard: Datensatz stimme/Probe-A-ohne-Ploppen.mp3).
# Ausgabe je Fassung: Ähnlichkeit, Länge, Wortzeiten, erkannter Text; am Ende je Text die Wahl (höchste Ähnlichkeit, bei <0.01 Abstand die kürzere).
import os, sys, json, subprocess, re, requests, numpy as np, torch, torchaudio, imageio_ffmpeg
RAW = os.environ.get("RAW", "https://raw.githubusercontent.com/phj4t84dpj-byte/fitmitkev-bilder/main/tools/video/reel_untertitel.py")
open("reel_untertitel.py", "wb").write(requests.get(RAW, timeout=60).content)
sys.path.insert(0, os.getcwd())
from reel_untertitel import ausrichten, norm
from speechbrain.inference.speaker import EncoderClassifier
from faster_whisper import WhisperModel
FF = imageio_ffmpeg.get_ffmpeg_exe()
H = {"Authorization": f"Bearer {os.environ['HF_TOKEN']}"} if os.environ.get("HF_TOKEN") else {}
REF = os.environ.get("REF", "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/stimme/Probe-A-ohne-Ploppen.mp3")
PUTZEN = "aformat=sample_fmts=fltp:sample_rates=44100:channel_layouts=stereo,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,highpass=f=100:poles=2,adeclick,acompressor=threshold=-18dB:ratio=3:attack=2:release=60,afade=t=in:st=0:d=0.08"
def hole(url, p):
    r = requests.get(url, headers=H if "huggingface.co" in url else {}, timeout=300); r.raise_for_status(); open(p, "wb").write(r.content)
def ff(*a): subprocess.run([FF, "-y", "-loglevel", "error", *a], check=True)
def emb(p):
    ff("-i", p, "-vn", "-ac", "1", "-ar", "16000", "e.wav"); w, _ = torchaudio.load("e.wav")
    return torch.nn.functional.normalize(m.encode_batch(w).squeeze(), dim=0)
m = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="ecapa")
hole(REF, "ref.mp3"); ref = emb("ref.mp3"); wm = WhisperModel("large-v3", device="cpu", compute_type="int8")
wahl = {}
for j in json.loads(os.environ["JOBS"]):
    erg = []
    for i, u in enumerate(j["links"]):
        b = "abcdef"[i]; hole(u, "s.mp3"); a = float(torch.dot(ref, emb("s.mp3")))
        ff("-i", "s.mp3", "-af", PUTZEN, "-ar", "44100", "-ac", "2", "s.wav")
        d = torchaudio.info("s.wav"); dauer = d.num_frames / d.sample_rate
        w = ausrichten(j["text"], "s.wav")
        roh = subprocess.run([FF, "-loglevel", "error", "-i", "s.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
        # Feld statt Datei: die neue „av“-Version passt nicht zu faster-whisper 1.1
        seg, _ = wm.transcribe(np.frombuffer(roh, dtype=np.float32).copy(), language="de", beam_size=5)
        txt = " ".join(x.text.strip() for x in seg)
        soll = [norm(t) for t in j["text"].split()]; ist = [norm(t) for t in txt.split()]
        fehlt = [t for t in soll if t and t not in ist]
        erg.append((a, dauer, w[-1]["e"], b))
        print(f"== {j['name']} {b}: Ähnlichkeit {a:.3f} | Länge {dauer:.2f} s | letztes Wort endet {w[-1]['e']:.2f} s", flush=True)
        print("   Zeiten:", " ".join(f"{x['w']}@{x['s']:.2f}" for x in w), flush=True)
        print("   gehört:", txt, "| nicht wiedergefunden:", fehlt or "–", flush=True)
    top = max(e[0] for e in erg); kand = sorted([e for e in erg if top - e[0] < 0.01], key=lambda e: e[2]); wahl[j["name"]] = kand[0][3]
    print(f"-> {j['name']}: Vorschlag {kand[0][3]} ({kand[0][0]:.3f}, {kand[0][2]:.2f} s)", flush=True)
print("WAHL", json.dumps(wahl, ensure_ascii=False))
