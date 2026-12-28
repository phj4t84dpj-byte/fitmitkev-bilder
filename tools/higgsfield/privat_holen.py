# /// script
# dependencies = ["requests","pillow","huggingface_hub"]
# ///
# Holt private Bilder (env JOBS = [[Name, Link], …]) verkleinert und ohne Aufnahmedaten in einen NICHT öffentlichen Datensatz (env ZIEL = Datensatz:Ordner).
import os, io, json, requests
from PIL import Image, ImageOps
from huggingface_hub import HfApi
api = HfApi(token=os.environ["HF_TOKEN"]); R, O = os.environ["ZIEL"].split(":")
assert api.dataset_info(R).private, "Datensatz ist öffentlich"
for n, u in json.loads(os.environ["JOBS"]):
    im = ImageOps.exif_transpose(Image.open(io.BytesIO(requests.get(u, timeout=60).content))).convert("RGB")
    g = im.size; im.thumbnail((1100, 1400)); b = io.BytesIO(); im.save(b, "JPEG", quality=88)
    api.upload_file(path_or_fileobj=b.getvalue(), path_in_repo=f"{O}/{n}.jpg", repo_id=R, repo_type="dataset"); print(n, g, im.size)
