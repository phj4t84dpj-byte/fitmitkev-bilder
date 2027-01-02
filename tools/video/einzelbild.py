# /// script
# dependencies = ["huggingface_hub>=0.30", "imageio-ffmpeg"]
# ///
# Ganze Einzelbilder aus Rohvideos (Startbild für einen Nachdreh). env LISTE = JSON [["ziel.jpg","pfad.mp4",sekunde], ...]
import os,json,subprocess,imageio_ffmpeg
from huggingface_hub import HfApi,hf_hub_download,CommitOperationAdd as Op
T=os.environ["HF_TOKEN"]; R="kevrsztorm/fitmitkev-bilder"; ops=[]
for k,(z,p,t) in enumerate(json.loads(os.environ["LISTE"])):
    v=hf_hub_download(R,p,repo_type="dataset",token=T); o=f"/tmp/{k}.jpg"
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),"-v","error","-y","-ss",str(t),"-i",v,"-frames:v","1","-q:v","1",o],check=True); ops.append(Op(z,open(o,"rb").read()))
HfApi(token=T).create_commit(R,ops,commit_message="Startbilder",repo_type="dataset"); print("FERTIG",len(ops))
