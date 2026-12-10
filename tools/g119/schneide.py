# Zerschneidet ein Mosaik (tools/higgsfield/mosaik.py: Bilder 1024x1280 nebeneinander) wieder in Einzelbilder unter raw/.
# Aufruf: python3 schneide.py <Blob-Kennung> Name1 Name2 ...   (Namen in der Reihenfolge von FILES, ohne .jpg)
import sys, os, glob
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
TR='/root/.claude/projects/-home-claude/62a14d94-6bfc-5e5c-b2da-15988fbe030e/tool-results'
D=os.path.dirname(os.path.abspath(__file__))
bid=sys.argv[1]; names=sys.argv[2:]
f=glob.glob(f'{TR}/mcp-Hugging_Face_Spaces-blob-*-{bid}.*'); assert len(f)==1,f
M=Image.open(f[0]); assert M.size==(1024*len(names),1280),(M.size,len(names))
for i,n in enumerate(names):
    M.crop((1024*i,0,1024*(i+1),1280)).save(f'{D}/raw/{n}.jpg',quality=95); print('raw',n)
