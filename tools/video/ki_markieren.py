# /// script
# dependencies = ["huggingface_hub>=0.30", "requests"]
# ///
# KI-Kennzeichnung in fertige Videos schreiben (Kev 21.12.2026: „A klingt gut“).
# Hängt an eine MP4-Datei eine XMP-Box mit IPTC DigitalSourceType = trainedAlgorithmicMedia an
# (gleiche Kennzeichnung wie in den Rezeptbildern; Meta liest IPTC/C2PA aus). Bild und Ton bleiben unverändert.
# Als HF-Job: env DATEIEN = JSON-Liste von Pfaden im Dataset; jede Datei wird geladen, markiert und unter demselben Pfad zurückgelegt.
# Als Funktion (in reel_untertitel.py / folgen_einbauen.py als Kopie eingebaut): ki_markieren(pfad)
import os, json, struct
XMP_UUID = bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC")
XMP = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
       '<rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" xmlns:dc="http://purl.org/dc/elements/1.1/">'
       '<Iptc4xmpExt:DigitalSourceType>http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia</Iptc4xmpExt:DigitalSourceType>'
       '<dc:creator><rdf:Seq><rdf:li>Fitmitkev</rdf:li></rdf:Seq></dc:creator>'
       '<dc:description><rdf:Alt><rdf:li xml:lang="x-default">Video mit KI erstellt</rdf:li></rdf:Alt></dc:description>'
       '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>').encode("utf-8")
def ki_markieren(p):
    b = open(p, "rb").read()
    if XMP_UUID in b and b"trainedAlgorithmicMedia" in b: return False      # schon markiert
    open(p, "ab").write(struct.pack(">I", 8 + 16 + len(XMP)) + b"uuid" + XMP_UUID + XMP)
    return True
if __name__ == "__main__":
    from huggingface_hub import HfApi, hf_hub_download
    api = HfApi(token=os.environ["HF_TOKEN"]); REPO = "kevrsztorm/fitmitkev-bilder"
    for pfad in json.loads(os.environ["DATEIEN"]):
        lokal = hf_hub_download(REPO, pfad, repo_type="dataset", token=os.environ["HF_TOKEN"])
        tmp = "x.mp4"; open(tmp, "wb").write(open(lokal, "rb").read())
        neu = ki_markieren(tmp)
        if neu: api.upload_file(path_or_fileobj=tmp, path_in_repo=pfad, repo_id=REPO, repo_type="dataset")
        print("markiert" if neu else "war schon markiert", pfad, os.path.getsize(tmp), flush=True)
