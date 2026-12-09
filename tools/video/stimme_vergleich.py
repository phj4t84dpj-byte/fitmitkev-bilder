# /// script
# dependencies = ["speechbrain==1.0.3", "torch==2.5.1", "torchaudio==2.5.1", "requests", "imageio-ffmpeg", "huggingface_hub==0.25.2", "soundfile", "numpy<2.2"]
# ///
# Wie nah ist eine Stimme an Kevs freigegebener Probe? (Kev 9.12.2026, 07:49: „mein VoiceOver verändert sich etwas von reel zu reel
# und wird immer fremder“). Sprecher-Fingerabdruck (ECAPA, speechbrain/spkrec-ecapa-voxceleb), Kosinus-Ähnlichkeit zur Referenz.
# env REF = URL der Referenz (Standard: Datensatz stimme/Probe-A-ohne-Ploppen.mp3, Kev wählte sie am 30.11.),
#     JOBS = JSON [[name, url], ...]  (mp3 oder mp4; bei mp4 wird nur die Tonspur genommen – Musik stört dann).
# Ausgabe: je Zeile „name  Ähnlichkeit“, höher = näher an Kev (gleiche Stimme meist > 0.75).
import os, json, subprocess, requests, torch, torchaudio, imageio_ffmpeg
from speechbrain.inference.speaker import EncoderClassifier
FF = imageio_ffmpeg.get_ffmpeg_exe()
H = {"Authorization": f"Bearer {os.environ['HF_TOKEN']}"} if os.environ.get("HF_TOKEN") else {}
REF = os.environ.get("REF", "https://huggingface.co/datasets/kevrsztorm/fitmitkev-bilder/resolve/main/stimme/Probe-A-ohne-Ploppen.mp3")
def wav(url, n):
    r = requests.get(url, headers=H if "huggingface.co" in url else {}, timeout=300); r.raise_for_status()
    open(f"{n}.in", "wb").write(r.content)
    subprocess.run([FF, "-y", "-loglevel", "error", "-i", f"{n}.in", "-vn", "-ac", "1", "-ar", "16000", f"{n}.wav"], check=True)
    w, sr = torchaudio.load(f"{n}.wav"); return w
m = EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb", savedir="ecapa")
emb = lambda w: torch.nn.functional.normalize(m.encode_batch(w).squeeze(), dim=0)
ref = emb(wav(REF, "ref"))
for i, (name, url) in enumerate(json.loads(os.environ["JOBS"])):
    try:
        print(f"{name:28s} {float(torch.dot(ref, emb(wav(url, f'c{i}')))):.3f}", flush=True)
    except Exception as e:
        print(f"{name:28s} FEHLER {e}", flush=True)
