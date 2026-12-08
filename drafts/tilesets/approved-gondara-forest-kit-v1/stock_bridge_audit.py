from pathlib import Path
from PIL import Image,ImageDraw
import re,sys,json,numpy as np
h=Path(sys.argv[1]); source=' '.join((h/p).read_text() for p in ('src/data/tilesets/graphics.h','src/graphics.c'))
defs={k:h/Path(v).parent for k,v in re.findall(r'gTilesetTiles_(\w+)\[\].*?INCBIN_U32\("([^"]+/tiles\.4bpp(?:\.lz)?)"\)',source)}
layouts={Path(x['blockdata_filepath']).parent.name:x for x in json.loads((h/'data/layouts/layouts.json').read_text())['layouts']}
chosen=[]
for name in ['Route47','Route48','Route42','Route44','Route32','IlexForest','EcruteakCity']:
 v=layouts[name];banks=[defs[v[k].removeprefix('gTileset_')] for k in ('primary_tileset','secondary_tileset')]
 a=np.fromfile(h/v['blockdata_filepath'],'<u2').reshape(v['height'],v['width'])&1023
 art=[np.fromfile(s/'metatiles.bin','<u2').reshape(-1,8) for s in banks]
 attrs=[np.fromfile(s/'metatile_attributes.bin','<u2') for s in banks]
 hit=[]
 for i in list(map(int,np.unique(a))):
  attr=int(attrs[int(i>=640)][i%640])&0x1ff
  if 0x70<=attr<=0x7f:hit.append(i)
 print(name,[hex(i) for i in hit])
 if not hit:continue
 t=np.zeros((1024,8,8),np.uint8)
 for off,s in zip((0,640),banks):
  pic=np.array(Image.open(s/'tiles.png'));ts=pic.reshape(-1,8,16,8).transpose(0,2,1,3).reshape(-1,8,8)[:384 if off else 640]
  t[off:off+len(ts)]=ts
 pal=[[list(map(int,c.split())) for c in (banks[j>=7]/'palettes'/f'{j:02}.pal').read_text().splitlines()[3:19]] for j in range(13)]
 for i in hit:
  d=np.zeros((16,16,3),np.uint8)
  for k,w in enumerate(art[int(i>=640)][i%640]):
   w=int(w);x=k%2*8;y=k//2%2*8
   f=t[w&1023][::-1 if w&2048 else 1,::-1 if w&1024 else 1]
   src=np.array(pal[w>>12],np.uint8)[f];dst=d[y:y+8,x:x+8]
   if k<4:dst[:]=src
   else:dst[f!=0]=src[f!=0]
  chosen.append((name,i,d))
if chosen:
 out=Image.new('RGB',(450,80*((len(chosen)+5)//6)),'#26332b');d=ImageDraw.Draw(out)
 for k,(name,i,im) in enumerate(chosen):
  x=k%6*75;y=k//6*80
  out.paste(Image.fromarray(im).resize((48,48),Image.Resampling.NEAREST),(x,y))
  d.text((x,y+48),name,fill='white');d.text((x,y+60),hex(i),fill='white')
 out.save('stock-bridge-behaviors.png')
