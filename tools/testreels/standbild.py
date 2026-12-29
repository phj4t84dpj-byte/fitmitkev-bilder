# /// script
# dependencies = ["requests", "imageio-ffmpeg", "huggingface_hub==0.25.2"]
# ///
# Einzelbilder aus Videos ziehen. env JOBS = [[video-url, sekunde, "ordner/Name.jpg"], …]
import os, json, subprocess, requests, imageio_ffmpeg
from huggingface_hub import HfApi
FF = imageio_ffmpeg.get_ffmpeg_exe(); api = HfApi(token=os.environ["HF_TOKEN"])
for u, t, z in json.loads(os.environ["JOBS"]):
    open("v.mp4", "wb").write(requests.get(u, timeout=120).content)
    subprocess.run([FF, "-y", "-loglevel", "error", "-ss", str(t), "-i", "v.mp4", "-frames:v", "1", "-q:v", "2", "s.jpg"], check=True)
    api.upload_file(path_or_fileobj="s.jpg", path_in_repo=z, repo_id="kevrsztorm/fitmitkev-bilder", repo_type="dataset"); print("OK", z, flush=True)
