# /// script
# dependencies = ["huggingface_hub>=0.30", "requests"]
# ///
# Dateien aus einem (auch privaten) Hugging-Face-Datensatz zu Higgsfield hochladen.
# Ablauf: Higgsfield `media_upload` liefert je Datei eine Upload-Adresse (gilt 24 Stunden) -> dieses Skript als HF-Job starten -> `media_confirm`.
# Der HF-Token wird NUR für den Download bei Hugging Face benutzt und nie an die Upload-Adresse geschickt.
# JOBS (als Secret übergeben) = JSON [["<datensatz>", "<pfad im datensatz>", "<upload_url>", "image/jpeg"], ...]
import os, json, requests
from huggingface_hub import hf_hub_download
TOK = os.environ["HF_TOKEN"]
for repo, pfad, put_url, ct in json.loads(os.environ["JOBS"]):
    data = open(hf_hub_download(repo_id=repo, filename=pfad, repo_type="dataset", token=TOK), "rb").read()
    r = requests.put(put_url, data=data, headers={"Content-Type": ct}, timeout=300)
    if r.status_code == 403:                                   # manche Adressen verlangen zusätzlich diese Kopfzeile
        r = requests.put(put_url, data=data, headers={"Content-Type": ct, "If-None-Match": "*"}, timeout=300)
    print("PUT", pfad, len(data), "Bytes ->", r.status_code, r.text[:300].replace("\n", " "), flush=True)
    r.raise_for_status()
print("fertig")
