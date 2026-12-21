# /// script
# dependencies = ["requests"]
# ///
# Prüft, ob Bilddateien die KI-Kennzeichnung (IPTC DigitalSourceType / C2PA) in den Dateiinformationen tragen.
# env URLS = JSON-Liste von Bild-Links. Ausgabe: Größe, Prüfsumme, gefundene Merkmale.
import os, json, hashlib, requests
for u in json.loads(os.environ["URLS"]):
    b = requests.get(u, timeout=120).content
    m = {k: (k.encode() in b) for k in ["trainedAlgorithmicMedia", "DigitalSourceType", "x:xmpmeta", "c2pa", "jumb", "Fitmitkev"]}
    print(u.split("/")[-1][:60], len(b), hashlib.sha256(b).hexdigest()[:16], m, flush=True)
