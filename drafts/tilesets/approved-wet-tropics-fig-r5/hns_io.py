from pathlib import Path
import numpy as np,json
from PIL import Image,ImageDraw
import os
P=Path(__file__).resolve().parent
H=Path(os.environ.get('HNS_SOURCE',next((p/'hns-reference' for p in P.parents if (p/'hns-reference').is_dir()),P.parent/'hns-reference'))).resolve()
D=H/'data/tilesets'
B=[D/'primary/johto_south',D/'secondary/ilex_forest']
L=H/'data/layouts/IlexForest'
l=np.fromfile(L/'map.bin','<u2').reshape(73,82); lv=l&1023
met=[np.fromfile(b/'metatiles.bin','<u2').reshape(-1,8) for b in B]
attrs=[np.fromfile(b/'metatile_attributes.bin','<u2') for b in B]
palette={j:np.array([[int(x) for x in z.split()] for z in (B[j>=7]/'palettes'/f'{j:02}.pal').read_text().splitlines()[3:19]],dtype=np.uint8) for j in range(13)}
T=np.zeros((1024,8,8),np.uint8)
for k,b in enumerate(B):
 a=np.asarray(Image.open(b/'tiles.png'))
 t=a.reshape(a.shape[0]//8,8,16,8).transpose(0,2,1,3).reshape(-1,8,8)
 T[k*640:k*640+len(t)]=t
def words(v):return met[v>=640][v%640]
def attribute(v):return int(attrs[v>=640][v%640])
def unpack(w,ts=T):
 n=int(w)&1023;a=ts[n]
 if w&1024:a=a[:,::-1]
 if w&2048:a=a[::-1,:]
 return a
def render(ws, pal=palette,ts=T):
 o=np.zeros((16,16,3),np.uint8)
 for j,w in enumerate(ws):
  a=unpack(w,ts);c=pal[int(w)>>12][a]
  x=j%2*8;y=j%4//2*8
  if j<4:o[y:y+8,x:x+8]=c
  else:o[y:y+8,x:x+8][a!=0]=c[a!=0]
 return o
def maprender(grid, fn):
 tiles={int(x):fn(int(x)) for x in np.unique(grid)}
 return Image.fromarray(np.concatenate([np.concatenate([tiles[int(x)] for x in r],axis=1) for r in grid],axis=0))
if __name__=='__main__':
 z=maprender(lv,lambda i:render(words(i)));z.save(P/'forest-stock-full.png')
 z.resize((656,584),Image.Resampling.NEAREST).save(P/'inspect-map.png')
 ids=list(map(int,np.unique(lv)));c=Image.new('RGB',(720,((len(ids)+14)//15)*52),'#26302f');d=ImageDraw.Draw(c)
 for i,k in enumerate(ids):
  x=i%15*48;y=i//15*52
  c.paste(Image.fromarray(render(words(k))).resize((32,32),Image.Resampling.NEAREST),(x,y))
  d.text((x,y+32),f'{k:03x}',fill='white')
 c.save(P/'inspect-tiles.png')
