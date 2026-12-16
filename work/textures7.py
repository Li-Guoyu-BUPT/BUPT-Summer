"""Pack Poly Haven CC0 .hdr skies and tileable diffuse maps for offline WebGL."""
import sys, base64, json
from pathlib import Path
import cv2
import numpy as np

source=Path(sys.argv[1])
maps={}
def encode(key,pixels,q):
    data=cv2.imencode('.webp',pixels,[cv2.IMWRITE_WEBP_QUALITY,q])[1]
    maps[key]='data:image/webp;base64,'+base64.b64encode(data).decode()
for key,file in [('day','kloofendal_48d_partly_cloudy_puresky'),('dusk','evening_road_01_puresky')]:
    im=cv2.imread(str(source/(file+'.hdr')),-1)
    # Align the brightest patch to the directional light.
    x=np.argmax(im[:len(im)//2].sum(axis=2).max(axis=0))
    im=np.roll(im,int(.861*im.shape[1])-x,axis=1)
    im=im*(1.55 if key=='day' else [1.05,1.24,1.62])
    tone=(im*(2.51*im+.03))/(im*(2.43*im+.59)+.14)
    encode(key,np.uint8(255*np.clip(tone,0,1)**.4545),92)
channels=[]
for name in ['concrete_floor_03','asphalt_02','leafy_grass']:
    tile=cv2.imread(str(source/'pbr'/(name+'_Diffuse.jpg')),0)
    tile=cv2.resize(tile,(1024,1024),interpolation=cv2.INTER_AREA)
    channels.append(np.uint8(np.clip(128+(tile-tile.mean())*34/tile.std(),0,255)))
encode('detail',cv2.merge(channels[::-1]),90)
Path(__file__).with_name('materials7.json').write_text(json.dumps(maps,separators=(',',':')))
